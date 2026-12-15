"""Resolve the explicit conda locks declared in ``conda/sources.yaml`` with micromamba."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from typing import NamedTuple

from ruamel.yaml import YAML

from hpcflow.sdk.environments.applications import canonical_name
from hpcflow.sdk.environments.provisioners.micromamba import (
    MICROMAMBA_VERSION,
    requirement_pins,
)

MARKERS = {
    "win-64": {
        "sys_platform": "win32",
        "platform_system": "Windows",
        "os_name": "nt",
        "platform_machine": "AMD64",
    },
    "linux-64": {
        "sys_platform": "linux",
        "platform_system": "Linux",
        "os_name": "posix",
        "platform_machine": "x86_64",
    },
    "osx-arm64": {
        "sys_platform": "darwin",
        "platform_system": "Darwin",
        "os_name": "posix",
        "platform_machine": "arm64",
    },
}


def paired_requirements(catalogue: Path) -> dict[str, set[Path]]:
    """Map each conda lock name to the Python locks installed on top of it."""
    pairs: dict[str, set[Path]] = {}

    def visit(node: object) -> None:
        if isinstance(node, dict):
            locks, requirements = node.get("locks"), node.get("requirements")
            if isinstance(locks, dict) and isinstance(requirements, str):
                for lock in locks.values():
                    pairs.setdefault(Path(lock).stem, set()).add(
                        catalogue.parent / requirements
                    )
            for value in node.values():
                visit(value)
        elif isinstance(node, list):
            for value in node:
                visit(value)

    visit(YAML(typ="safe").load(catalogue.read_text(encoding="utf-8")))
    return pairs


def requirement_versions(
    platform: str, python: str, requirements: set[Path]
) -> dict[str, dict[str, list[str]]]:
    """Map each pinned distribution to its versions and the Python locks using them."""
    versions: dict[str, dict[str, list[str]]] = {}
    for path in sorted(requirements):
        for package, version in requirement_pins(
            path.read_bytes(), python, MARKERS[platform]
        ).items():
            versions.setdefault(package, {}).setdefault(version, []).append(path.name)
    return versions


class LockRequest(NamedTuple):
    name: str
    platform: str
    channels: list[str]
    specs: list[str]
    python: str | None


def load_sources(path: Path) -> tuple[dict[str, str], list[LockRequest]]:
    """Read solver overrides and per-platform requests from ``sources.yaml``."""
    data = YAML(typ="safe").load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError(f"{path.name} must be a mapping with schema_version: 1.")
    overrides = data.get("overrides", {})
    if not isinstance(overrides, dict) or any(
        not isinstance(key, str)
        or not re.fullmatch(r"[a-z_]+", key)
        or not isinstance(value, str)
        for key, value in overrides.items()
    ):
        raise ValueError("overrides must map virtual package names to version strings.")
    locks = data.get("locks")
    if not isinstance(locks, dict) or not locks:
        raise ValueError(f"{path.name} must define at least one lock.")
    requests: list[LockRequest] = []
    for name, lock in locks.items():
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9._-]+", name):
            raise ValueError(f"Invalid lock name: {name!r}.")
        if not isinstance(lock, dict):
            raise ValueError(f"Lock {name!r} must be a mapping.")
        platforms = lock.get("platforms")
        if (
            not isinstance(platforms, list)
            or not platforms
            or any(platform not in MARKERS for platform in platforms)
        ):
            raise ValueError(f"Lock {name!r} platforms must be from {sorted(MARKERS)}.")
        environment = lock.get("environment")
        if not isinstance(environment, dict):
            raise ValueError(f"Lock {name!r} needs an environment.yml-style mapping.")
        channels = environment.get("channels")
        if not isinstance(channels, list) or not channels or any(
            not isinstance(channel, str) or not channel for channel in channels
        ):
            raise ValueError(f"Lock {name!r} needs a nonempty list of channels.")
        specs = environment.get("dependencies")
        if not isinstance(specs, list) or any(
            not isinstance(spec, str) or not spec for spec in specs
        ):
            raise ValueError(
                f"Lock {name!r} dependencies must be conda specs; put Python packages "
                "in the paired uv/ requirements export instead of pip entries."
            )
        pythons = [
            match[1]
            for spec in specs
            if (match := re.fullmatch(r"python\s*=+\s*(\d+\.\d+\.\d+)", spec))
        ]
        if len(pythons) > 1 or (
            not pythons
            and any(re.match(r"python(?![A-Za-z0-9_.-])", spec) for spec in specs)
        ):
            raise ValueError(
                f"Lock {name!r} must pin Python with one exact python=X.Y.Z, if at all."
            )
        requests.extend(
            LockRequest(
                f"{name}-{platform}",
                platform,
                channels,
                specs,
                pythons[0] if pythons else None,
            )
            for platform in platforms
        )
    return overrides, requests


def is_python_package(package: dict) -> bool:
    """Exclude same-named non-Python conda packages, such as IANA ``tzdata``."""
    return package.get("noarch") == "python" or any(
        str(dependency).split()[0] in {"python", "python_abi"}
        for dependency in package.get("depends", [])
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--micromamba", required=True, help="Pinned micromamba executable"
    )
    args = parser.parse_args()
    version = subprocess.check_output([args.micromamba, "--version"], text=True).strip()
    if version != MICROMAMBA_VERSION.split("-", 1)[0]:
        parser.error(f"Use micromamba {MICROMAMBA_VERSION} to regenerate the locks")

    output = Path(__file__).resolve().parents[1] / "matflow/data/environments/conda"
    overrides, requests = load_sources(output / "sources.yaml")
    pairs = paired_requirements(output.parent / "catalogue.yaml")
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith("CONDA_OVERRIDE_")
    }
    environment.update(
        {f"CONDA_OVERRIDE_{key.upper()}": value for key, value in overrides.items()}
    )
    rendered: dict[str, str] = {}
    with tempfile.TemporaryDirectory(prefix="matflow-conda-locks-") as directory:
        root = Path(directory)

        def solve(platform: str, channels: list[str], specs: list[str]) -> list[dict]:
            result = subprocess.run(
                [
                    args.micromamba,
                    "--no-rc",
                    "-r",
                    str(root / "root"),
                    "create",
                    "--dry-run",
                    "--json",
                    "--override-channels",
                    *(option for channel in channels for option in ("-c", channel)),
                    "--platform",
                    platform,
                    "-p",
                    str(root / "prefix"),
                    *specs,
                ],
                check=True,
                capture_output=True,
                text=True,
                env=environment,
            )
            return json.loads(result.stdout)["actions"]["LINK"]

        for name, platform, channels, specs, python in requests:
            if python is None:
                if pairs.get(name):
                    raise ValueError(
                        f"{name} has paired Python requirements but does not pin Python."
                    )
                pins = {}
            else:
                pins = requirement_versions(platform, python, pairs.get(name, set()))
            packages = solve(platform, channels, specs)
            # Conda package names approximate distribution names; HPCFlow checks
            # installed dist-info metadata before running pip.
            overlap = {}
            for package in packages:
                versions = pins.get(canonical_name(package["name"]))
                if versions is None or not is_python_package(package):
                    continue
                if len(versions) > 1:
                    raise ValueError(
                        f"{name} provides {package['name']}, which Python locks sharing "
                        f"it pin differently: {versions}."
                    )
                overlap[package["name"]] = next(iter(versions))
            if any(
                package["version"] != overlap[package["name"]]
                for package in packages
                if package["name"] in overlap
            ):
                packages = solve(
                    platform,
                    channels,
                    [*specs, *(f"{key}=={value}" for key, value in overlap.items())],
                )
            for package in packages:
                expected = overlap.get(package["name"])
                if expected is not None and package["version"] != expected:
                    raise ValueError(
                        f"{name}: the channels cannot provide {package['name']} "
                        f"{expected} pinned by the Python locks."
                    )
            lines = [f"# platform: {platform}", "@EXPLICIT"]
            for package in packages:
                url, digest = package["url"], package["md5"]
                if not url.startswith("https://") or not re.fullmatch(
                    r"[0-9a-f]{32}", digest
                ):
                    raise ValueError(f"Package in {name} has no HTTPS URL or MD5.")
                lines.append(f"{url}#{digest}")
            if not packages:
                raise ValueError(f"Empty conda solution for {name}.")
            rendered[name] = "\n".join(lines) + "\n"
            aligned = ", ".join(f"{k}=={v}" for k, v in sorted(overlap.items()))
            print(
                f"Resolved {name}: {len(packages)} packages"
                + (f" (aligned {aligned})" if overlap else "")
            )
    output.mkdir(parents=True, exist_ok=True)
    for name, contents in rendered.items():
        (output / f"{name}.lock").write_text(contents, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
