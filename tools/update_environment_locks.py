"""Refresh dependency-only provisioning locks from installed application metadata.

Run after installing the MatFlow and HPCFlow versions whose dependencies are being
reviewed. Application wheels themselves are deliberately omitted from these locks.
"""

from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import re
import subprocess

from packaging.requirements import Requirement
from hpcflow.sdk.environments.provisioners.uv import UV_VERSION


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uv", default="uv", help=f"Pinned uv {UV_VERSION} executable")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "matflow/data/environments/uv"
    version = subprocess.check_output([args.uv, "--version"], text=True).split()
    if version[:2] != ["uv", UV_VERSION]:
        parser.error(f"Use uv {UV_VERSION} to regenerate the locks")
    requirements = set()
    for package in ("matflow", "hpcflow"):
        for item in metadata.requires(package) or ():
            requirement = Requirement(item)
            name = re.sub(r"[-_.]+", "-", requirement.name).lower()
            if name in {"matflow", "hpcflow"}:
                continue
            # Optional test/dev extras are not part of the execution environment.
            if requirement.marker and re.search(r"\bextra\b", str(requirement.marker)):
                continue
            requirements.add(str(requirement))
    project = root / "pyproject.toml"
    text = project.read_text(encoding="utf-8")
    start = text.index("dependencies = [")
    end = text.index("\n]", start) + 2
    replacement = (
        "dependencies = [\n"
        + "".join("    " + json.dumps(item) + ",\n" for item in sorted(requirements))
        + "]"
    )
    project.write_text(
        text[:start] + replacement + text[end:], encoding="utf-8", newline="\n"
    )
    subprocess.run([args.uv, "lock", "--python", "3.12.12"], cwd=root, check=True)
    exports = {
        "python.txt": None,
        "formable.txt": "formable",
        "defdap.txt": "defdap",
        "mtex.txt": "mtex",
        "gmsh.txt": "gmsh",
        "moose-processing.txt": "moose-processing",
        "damask-3.1.0.txt": "damask-3-1-0",
        "damask-3.0.0a7.txt": "damask-a7",
        "damask-3.0.0a3.txt": "damask-a3",
    }
    for filename, extra in exports.items():
        command = [
            args.uv,
            "export",
            "--frozen",
            "--no-dev",
            "--no-emit-project",
            "--format",
            "requirements-txt",
            "--output-file",
            filename,
        ]
        if extra:
            command.extend(["--extra", extra])
        subprocess.run(command, cwd=root, check=True, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
