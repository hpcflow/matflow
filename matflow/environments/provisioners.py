"""MatFlow-specific environment provisioning policies."""

from __future__ import annotations

from dataclasses import asdict
from textwrap import dedent
from pathlib import Path
from packaging.version import InvalidVersion, Version
import hashlib
import os
import json
import platform
import re
import shlex
import subprocess
import tempfile

from typing import TYPE_CHECKING, Any, Mapping

import psutil

from hpcflow.sdk.environments import ProvisionPlan
from hpcflow.sdk.environments.binaries import (
    contained_path,
    install_binary,
    prepare_binary,
    verify_binary,
    tree_sha256,
)
from hpcflow.sdk.environments.provisioners import (
    EnvironmentProvisioner,
    DockerProvisioner,
    MicromambaProvisioner,
    UVProvisioner,
    InstallResult,
    ProvisioningError,
)
from hpcflow.sdk.environments.provisioners.base import run_command
from hpcflow.sdk.core.environment import Environment
from hpcflow.sdk.submission.shells import get_shell
from hpcflow.sdk.utils.files import remove_tree


_DAMASK_BANNER_FIELDS = {
    "Version": "version",
    "PETSc version": "petsc_version",
    "MPI standard": "mpi_standard",
}
_DAMASK_MPI_LIBRARY = re.compile(
    r"(?P<library>Open MPI|MPICH|Intel\(R\) MPI Library)"
    r"(?:\s+Version:?\s+|\s+v)(?P<version>\d+(?:\.\d+)+[^\s,]*)",
    re.IGNORECASE,
)


def _parse_damask_banner(text: str) -> dict[str, str]:
    # Kept independent of damask-parse so MatFlow does not depend on a task library.
    info: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        label, _, value = line.partition(":")
        if label in _DAMASK_BANNER_FIELDS and (value := value.strip()):
            info.setdefault(_DAMASK_BANNER_FIELDS[label], value)
        elif match := _DAMASK_MPI_LIBRARY.match(line):
            info.setdefault("mpi_library", match["library"])
            info.setdefault("mpi_version", match["version"])
    return info


def validate_damask_version(
    output: str, specifiers: Mapping[str, str]
) -> Mapping[str, Any]:
    """Compare the DAMASK_grid startup banner version with the selected solver.

    Without a ``version`` specifier, the reported version is recorded without
    comparison.
    """
    expected = specifiers.get("version")
    info = _parse_damask_banner(output)
    actual = info.get("version")
    if not actual:
        raise ValueError("DAMASK_grid --help did not report a DAMASK version.")
    try:
        matches = not expected or Version(actual) == Version(expected)
    except InvalidVersion as error:
        raise ValueError(
            f"Cannot compare DAMASK version {actual!r} with expected {expected!r}."
        ) from error
    if not matches:
        raise ValueError(
            f"Expected DAMASK {expected}, but DAMASK_grid reports {actual}."
        )
    return {
        "damask_version": actual,
        **{
            key: info[key]
            for key in ("mpi_library", "mpi_version", "mpi_standard", "petsc_version")
            if key in info
        },
    }


class DamaskDockerProvisioner(DockerProvisioner):
    """Run DAMASK with workflow thread allocation and deterministic defaults."""

    implementation_version = "3"

    def get_environment_variables(self) -> Mapping[str, str]:
        return {
            "OMP_NUM_THREADS": "1",
            **super().get_environment_variables(),
        }

    def get_runtime_environment_variables(self) -> Mapping[str, str]:
        if "OMP_NUM_THREADS" in self.definition.get("environment", {}):
            return {}
        return {"OMP_NUM_THREADS": "MATFLOW_RUN_NUM_THREADS"}

    def get_network(self) -> str | None:
        return self.definition.get("network", "none")


class DamaskMicromambaProvisioner(MicromambaProvisioner):
    """Run the native solver with the workflow's allocated thread count."""

    def get_environment(self, prefix: Path | None = None) -> Environment:
        environment = super().get_environment(prefix)
        if self.app.config.default_shell == "bash":
            threads = 'export OMP_NUM_THREADS="${MATFLOW_RUN_NUM_THREADS:-1}"'
        else:
            threads = (
                "if ($env:MATFLOW_RUN_NUM_THREADS) "
                "{ $env:OMP_NUM_THREADS = $env:MATFLOW_RUN_NUM_THREADS } "
                "else { $env:OMP_NUM_THREADS = '1' }"
            )
        return self.app.Environment(
            name=environment.name,
            specifiers=environment.specifiers,
            setup=[*(environment.setup or ()), threads],
            setup_label=environment.setup_label,
            executables=list(environment.executables),
        )


_JULIA_INSTANTIATE = "using Pkg; Pkg.offline(false); Pkg.instantiate(); Pkg.precompile()"


def _shell_quote(shell: str, value: str) -> str:
    return shlex.quote(value) if shell == "bash" else "'" + value.replace("'", "''") + "'"


def _read_julia_project(
    app: BaseApp,
    definition: Mapping[str, Any],
    specifiers: Mapping[str, str],
    source: str,
) -> dict[str, bytes]:
    """Read the pinned Pkg project; Manifest.toml git-tree hashes are verified by Pkg."""
    from hpcflow.sdk.environments import relative_source
    from hpcflow.sdk.environments.catalogue import read_bytes

    reference = definition.get("julia_project")
    if not isinstance(reference, str) or not reference:
        raise ValueError(
            "julia_project must be a directory containing Project.toml and Manifest.toml."
        )
    files = {}
    for name in ("Project.toml", "Manifest.toml"):
        path = reference.rstrip("/") + "/" + name
        files[name] = read_bytes(
            app,
            path if path.startswith("builtin://") else relative_source(source, path),
        )
    match = re.search(
        rb'^julia_version = "([^"]+)"$', files["Manifest.toml"], flags=re.MULTILINE
    )
    if match is None:
        raise ValueError("The Julia Manifest.toml must record its julia_version.")
    expected = specifiers.get("version")
    if expected is not None and match[1].decode() != expected:
        raise ValueError(
            f"The Julia Manifest.toml was resolved with Julia {match[1].decode()}, "
            f"not {expected}."
        )
    return files


def _julia_project_sha256(files: Mapping[str, bytes]) -> str:
    digest = hashlib.sha256()
    for name in sorted(files):
        digest.update(name.encode() + b"\0" + hashlib.sha256(files[name]).digest())
    return digest.hexdigest()


def _julia_setup(shell: str, prefix: Path) -> list[str]:
    """Isolate packages in the prefix depot, keeping Julia's bundled depots."""
    variables = {
        "JULIA_PROJECT": str(prefix / "julia-project"),
        # A trailing separator appends the bundled depots, excluding ~/.julia.
        "JULIA_DEPOT_PATH": str(prefix / "julia-depot") + os.pathsep,
        "JULIA_LOAD_PATH": os.pathsep.join(["@", "@stdlib"]),
        # Jobs use the installed project; provisioning re-enables Pkg's network use.
        "JULIA_PKG_OFFLINE": "true",
    }
    if shell == "bash":
        return [
            f"export {key}={_shell_quote(shell, value)}"
            for key, value in variables.items()
        ]
    return [
        f"$env:{key} = {_shell_quote(shell, value)}" for key, value in variables.items()
    ]


def _julia_executables(
    app: BaseApp, command: str, *, include_repl: bool = True
) -> list[Executable]:
    commands = [
        ("julia", " --startup-file=no"),
        ("julia_script", ' --startup-file=no "<<script_path>>" <<args>>'),
    ]
    if include_repl:
        commands.append(("repl", " --startup-file=no"))
    return [
        app.Executable(
            label=label,
            instances=[
                app.ExecutableInstance(
                    command=command + suffix,
                    num_cores=1,
                    parallel_mode=None,
                )
            ],
        )
        for label, suffix in commands
    ]


def _validate_check_commands(definition: Mapping[str, Any]) -> None:
    commands = definition.get("check_commands", [])
    if not isinstance(commands, list) or any(
        not isinstance(command, list)
        or not command
        or any(not isinstance(arg, str) or not arg for arg in command)
        for command in commands
    ):
        raise ValueError("check_commands must be a list of nonempty argument lists.")


def _install_julia_project(
    app: BaseApp,
    files: Mapping[str, bytes] | None,
    prefix: Path,
    setup: list[str],
    root: Path,
) -> None:
    if files is None:
        raise ProvisioningError("The Julia project was not prepared.")
    project = prefix / "julia-project"
    project.mkdir(parents=True, exist_ok=True)
    for name, contents in files.items():
        (project / name).write_bytes(contents)
    run_command(
        app, ["julia", "--startup-file=no", "-e", _JULIA_INSTANTIATE], setup, root
    )


class JuliaMicromambaProvisioner(MicromambaProvisioner):
    """Julia from a conda lock, with a Pkg-locked project in an isolated depot."""

    settings = MicromambaProvisioner.settings | {"julia_project"}
    julia_project: dict[str, bytes] | None = None

    def prepare(self, source: str, variables: Mapping[str, str]) -> bytes:
        self.definition.setdefault("python_environment", False)
        contents = super().prepare(source, variables)
        self.julia_project = _read_julia_project(
            self.app, self.definition, self.specifiers, source
        )
        return contents

    def identity_definition(self) -> dict[str, Any]:
        definition = super().identity_definition()
        if self.julia_project is not None:
            definition["julia_project_sha256"] = _julia_project_sha256(self.julia_project)
        return definition

    def get_environment(self, prefix: Path | None = None) -> Environment:
        environment = super().get_environment(prefix)
        assert prefix is not None
        return self.app.Environment(
            name=environment.name,
            specifiers=environment.specifiers,
            setup=[
                *(environment.setup or ()),
                *_julia_setup(self.app.config.default_shell, prefix),
            ],
            setup_label=environment.setup_label,
            executables=[
                *environment.executables,
                *_julia_executables(
                    self.app,
                    "julia",
                    include_repl="repl" not in environment.executables.list_attrs(),
                ),
            ],
        )

    def finish_prefix(self, prefix: Path, environment: Environment, root: Path) -> None:
        _install_julia_project(
            self.app, self.julia_project, prefix, list(environment.setup or ()), root
        )


class JuliaBinaryProvisioner(EnvironmentProvisioner):
    """Official checksum-pinned Julia binaries, with a Pkg-locked project."""

    method = "binary"
    settings = EnvironmentProvisioner.settings | {
        "distributions",
        "distribution",
        "julia_project",
        "check_commands",
    }
    julia_project: dict[str, bytes] | None = None

    @staticmethod
    def platform_key() -> str:
        machine = platform.machine().lower()
        machine = {"amd64": "x86_64", "arm64": "aarch64"}.get(machine, machine)
        return f"{platform.system().lower()}-{machine}"

    def prepare(self, source: str, variables: Mapping[str, str]) -> None:
        super().prepare(source, variables)
        distributions = self.definition.get("distributions")
        if not isinstance(distributions, dict) or not distributions:
            raise ValueError(
                "Julia binaries need distributions keyed by platform, e.g. windows-x86_64."
            )
        key = self.platform_key()
        if key not in distributions:
            raise ValueError(f"No Julia binary distribution for {key}.")
        self.definition["distribution"] = prepare_binary(distributions[key], source)
        _validate_check_commands(self.definition)
        self.julia_project = _read_julia_project(
            self.app, self.definition, self.specifiers, source
        )
        return None

    def identity_definition(self) -> dict[str, Any]:
        # Only the selected platform's archive affects this installation.
        definition = {
            key: value
            for key, value in super().identity_definition().items()
            if key != "distributions"
        }
        if self.julia_project is not None:
            definition["julia_project_sha256"] = _julia_project_sha256(self.julia_project)
        return definition

    def installation_prefix(self, root: Path, fingerprint: str) -> Path:
        return root / "envs" / f"julia-{fingerprint}"

    def _bin(self, prefix: Path) -> Path:
        payload = prefix / "julia" / "payload"
        return contained_path(payload, self.definition["distribution"]["subdir"]) / "bin"

    def get_environment(self, prefix: Path | None = None) -> Environment:
        if prefix is None:
            raise ProvisioningError("Julia binaries need an installation prefix.")
        shell = self.app.config.default_shell
        if shell not in ("bash", "powershell"):
            raise ProvisioningError("Julia provisioning supports Bash or PowerShell.")
        directory = _shell_quote(shell, str(self._bin(prefix)))
        path = (
            f'export PATH={directory}:"$PATH"'
            if shell == "bash"
            else f"$env:PATH = {directory} + [IO.Path]::PathSeparator + $env:PATH"
        )
        return self.app.Environment(
            name=self.name,
            specifiers=self.specifiers,
            setup=[*self.definition.get("setup", []), path, *_julia_setup(shell, prefix)],
            setup_label="julia",
            executables=_julia_executables(self.app, "julia"),
        )

    def _check_commands(self, environment: Environment, root: Path) -> None:
        for command in self.definition.get("check_commands", []):
            run_command(self.app, command, environment.setup or (), root)

    def install(
        self,
        plan: ProvisionPlan,
        environment: Environment,
        *,
        reuse_definition: bool,
        uv_executable: str | Path | None = None,
    ) -> InstallResult:
        if plan.prefix is None or plan.record_root is None:
            raise ProvisioningError("Incomplete Julia binary plan.")
        prefix, managed = plan.prefix, plan.record_root
        marker = prefix / ".hpcflow-provisioning.json"
        distribution = self.definition["distribution"]
        reuse = prefix.exists() or prefix.is_symlink()
        if reuse:
            try:
                data = json.loads(marker.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                data = None
            if (
                prefix.is_symlink()
                or not isinstance(data, dict)
                or data.get("fingerprint") != plan.fingerprint
                or data.get("method") != self.method
            ):
                raise ProvisioningError(
                    f"Unrecognised environment at {prefix}; refusing to overwrite it."
                )
            record = verify_binary(prefix / "julia", distribution)
        else:
            try:
                prefix.mkdir(parents=True)
                _, record = install_binary(prefix / "julia", distribution, managed)
                _install_julia_project(
                    self.app,
                    self.julia_project,
                    prefix,
                    list(environment.setup or ()),
                    managed,
                )
                self._check_commands(environment, managed)
                marker.write_text(
                    json.dumps({"fingerprint": plan.fingerprint, "method": self.method})
                    + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
            except BaseException:
                if (
                    prefix.exists()
                    and not prefix.is_symlink()
                    and prefix.resolve().parent == (managed / "envs").resolve()
                ):
                    remove_tree(prefix)
                raise
        if reuse:
            self._check_commands(environment, managed)
        return InstallResult(
            "reused" if reuse else "created",
            True,
            {"julia": record, "commands": self.definition.get("check_commands", [])},
        )

    def check(self, environment: Environment) -> dict[str, Any]:
        prefix = Path((environment.provisioning or {})["installation"]["prefix"])
        record = verify_binary(prefix / "julia", self.definition["distribution"])
        self._check_commands(environment, prefix.parent.parent)
        return {"julia": record, "commands": self.definition.get("check_commands", [])}


class Dream3DProvisioner(UVProvisioner):
    """A UV Python installation plus a checksum-pinned DREAM.3D distribution."""

    settings = UVProvisioner.settings | {
        "distribution",
        "runner_path",
        "windows_compatibility",
    }

    def prepare(self, source: str, variables: Mapping[str, str]) -> bytes:
        distribution = self.definition.get("distribution")
        if not isinstance(distribution, dict):
            raise ValueError(
                "DREAM.3D needs a distribution source (vendor URL, archive or directory)."
            )
        self.definition["distribution"] = prepare_binary(distribution, source)
        runner = self.definition.get(
            "runner_path",
            "PipelineRunner.exe" if os.name == "nt" else "bin/PipelineRunner",
        )
        if not isinstance(runner, str) or not runner:
            raise ValueError("DREAM.3D runner_path must be a relative path.")
        contained_path(Path(tempfile.gettempdir()), runner)
        self.definition["runner_path"] = runner
        if self.definition.get("windows_compatibility") not in (None, "WIN8RTM"):
            raise ValueError("windows_compatibility must be WIN8RTM or null.")
        # PipelineRunner is a Qt application, even though no GUI is needed.
        headless = (
            "$env:QT_QPA_PLATFORM='offscreen'"
            if self.app.config.default_shell == "powershell"
            else "export QT_QPA_PLATFORM=offscreen"
        )
        self.definition["setup"] = [headless, *self.definition.get("setup", [])]
        return super().prepare(source, variables)

    def installation_prefix(self, root: Path, fingerprint: str) -> Path:
        return root / "envs" / f"dream3d-{fingerprint}"

    def _runner(self, prefix: Path) -> Path:
        distribution = self.definition["distribution"]
        payload = (
            Path(distribution["source"])
            if distribution["kind"] == "directory"
            else prefix / "dream3d" / "payload"
        )
        folder = contained_path(payload, distribution["subdir"])
        return contained_path(folder, self.definition["runner_path"])

    def get_environment(self, prefix: Path | None = None) -> Environment:
        if prefix is None:
            raise ProvisioningError("DREAM.3D needs an installation prefix.")
        python = super().get_environment(prefix)
        runner = str(self._runner(prefix))
        arguments = [runner]
        if os.name == "nt" and self.definition.get("windows_compatibility"):
            # Set compatibility only for the native child, not Python or other jobs.
            launcher = (
                "import os,subprocess,sys;sys.exit(subprocess.call(sys.argv[1:],"
                "env={**os.environ,'__COMPAT_LAYER':'WIN8RTM'}))"
            )
            arguments = [str(prefix / "Scripts/python.exe"), "-c", launcher, runner]
        command = (
            "& " + " ".join("'" + arg.replace("'", "''") + "'" for arg in arguments)
            if self.app.config.default_shell == "powershell"
            else shlex.join(arguments)
        )
        return self.app.Environment(
            name=self.name,
            specifiers=self.specifiers,
            setup=python.setup,
            setup_label="dream3d",
            executables=[
                *python.executables,
                self.app.Executable(
                    label="dream_3D_runner",
                    instances=[
                        self.app.ExecutableInstance(
                            command=command,
                            num_cores=1,
                            parallel_mode=None,
                        )
                    ],
                ),
            ],
        )

    def _probe_runner(self, prefix: Path) -> dict[str, Any]:
        runner = self._runner(prefix)
        if not runner.is_file():
            raise ProvisioningError(f"DREAM.3D PipelineRunner was not found: {runner}")
        shell_name = self.app.config.default_shell
        environment = self.get_environment(prefix)
        command = (
            environment.executables.get(label="dream_3D_runner").instances[0].command
        )
        settings = self.app.config.shells.get(shell_name)
        shell = get_shell(shell_name, **(settings["defaults"] if settings else {}))
        with tempfile.TemporaryDirectory(prefix="matflow-dream3d-check-") as temporary:
            script = Path(temporary) / (
                "check.ps1" if shell_name == "powershell" else "check.sh"
            )
            pipeline = Path(temporary) / "pipeline.json"
            pipeline.write_text(
                json.dumps(
                    {
                        "PipelineBuilder": {
                            "Name": "MatFlow provisioning check",
                            "Number_Filters": 0,
                            "Version": 6,
                        }
                    }
                ),
                encoding="utf-8",
                newline="\n",
            )
            quoted = (
                "'" + str(pipeline).replace("'", "''") + "'"
                if shell_name == "powershell"
                else shlex.quote(str(pipeline))
            )
            command += " --pipeline " + quoted
            contents = (
                "$ErrorActionPreference='Stop'\n$LASTEXITCODE=0\n"
                if shell_name == "powershell"
                else "set -e\n"
            )
            separator = (
                "\nif ($LASTEXITCODE) {exit $LASTEXITCODE}\n"
                if shell_name == "powershell"
                else "\n"
            )
            contents += separator.join(environment.setup or ()) + separator + command
            if shell_name == "powershell":
                contents += "\nexit $LASTEXITCODE\n"
            script.write_text(contents, encoding="utf-8", newline="\n")
            with subprocess.Popen(
                shell.get_command_file_launch_command(str(script)),
                cwd=temporary,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            ) as process:
                try:
                    stdout, stderr = process.communicate(timeout=60)
                except subprocess.TimeoutExpired:
                    try:
                        descendants = psutil.Process(process.pid).children(recursive=True)
                    except psutil.NoSuchProcess:
                        descendants = []
                    for child in reversed(descendants):
                        try:
                            child.kill()
                        except psutil.NoSuchProcess:
                            pass
                    process.kill()
                    process.communicate()
                    raise ProvisioningError(
                        "DREAM.3D PipelineRunner check timed out after 60 seconds."
                    ) from None
                result = subprocess.CompletedProcess(
                    process.args, process.returncode, stdout, stderr
                )
        if result.returncode or "Pipeline Complete" not in result.stdout:
            raise ProvisioningError(
                f"DREAM.3D PipelineRunner readiness failed (exit {result.returncode}): "
                + (result.stderr or result.stdout).strip()[-2000:]
            )
        return {
            "runner": str(runner),
            "check": "empty-pipeline",
            "arguments": ["--pipeline", "<readiness-pipeline>"],
            "returncode": 0,
            "output": result.stdout[:2000],
        }

    def _verify_distribution(self, prefix: Path) -> dict[str, Any]:
        distribution = self.definition["distribution"]
        if distribution["kind"] != "directory":
            return {**verify_binary(prefix / "dream3d", distribution), "managed": True}
        source = Path(distribution["source"])
        if not source.is_dir() or tree_sha256(source) != distribution["sha256"]:
            raise ProvisioningError(
                "Existing DREAM.3D installation is missing or its contents have changed."
            )
        return {
            "source_sha256": distribution["sha256"],
            "tree_sha256": distribution["sha256"],
            "managed": False,
        }

    def install(
        self,
        plan: ProvisionPlan,
        environment: Environment,
        *,
        reuse_definition: bool,
        uv_executable: str | Path | None = None,
    ) -> InstallResult:
        python = super().install(
            plan,
            environment,
            reuse_definition=reuse_definition,
            uv_executable=uv_executable,
        )
        assert plan.prefix is not None and plan.record_root is not None
        status = "reused"
        if self.definition["distribution"]["kind"] != "directory":
            status, _ = install_binary(
                plan.prefix / "dream3d", self.definition["distribution"], plan.record_root
            )
        distribution = self._verify_distribution(plan.prefix)
        native = {**distribution, **self._probe_runner(plan.prefix)}
        return InstallResult(
            "reused" if python.status == "reused" and status == "reused" else "created",
            True,
            {"python": asdict(python.verification), "dream3d": native},
            python.application_packages,
        )

    def check(self, environment: Environment) -> dict[str, Any]:
        installation = (environment.provisioning or {})["installation"]
        prefix = Path(installation["prefix"])
        native = self._verify_distribution(prefix)
        saved = (environment.provisioning or {})["verification"]["dream3d"]
        if native["tree_sha256"] != saved["tree_sha256"]:
            raise ProvisioningError(
                "DREAM.3D contents differ from the saved provisioning record."
            )
        return {
            "python": super().check(environment),
            "dream3d": {**native, **self._probe_runner(prefix)},
        }


if TYPE_CHECKING:
    from hpcflow.sdk.app import BaseApp
    from hpcflow.sdk.core.environment import Executable


class MatlabProvisioner(EnvironmentProvisioner):
    """Connect MATLAB/MTEX or MATLAB Runtime without installing licensed software.

    Validation checks local paths only. No license checkout, MATLAB process or
    compiled program is run; submission checks report this environment unchecked.
    """

    method = "existing"
    managed = False
    settings = EnvironmentProvisioner.settings | {
        "matlab_path",
        "matlab_runtime_path",
        "mtex_path",
        "compiler_available",
    }

    def _validate_paths(self) -> None:
        shell = self.app.config.default_shell
        if shell not in ("bash", "powershell"):
            raise ValueError("MATLAB setup supports Bash or PowerShell.")
        for key in ("matlab_path", "matlab_runtime_path", "mtex_path"):
            value = self.definition.get(key)
            if value is not None and (not isinstance(value, str) or not value):
                raise ValueError(
                    f"{key} must be a nonempty directory path when supplied."
                )
            if value is not None and not Path(value).is_dir():
                raise ValueError(f"{key} is not a directory: {value}")
        matlab = self.definition.get("matlab_path")
        mtex = self.definition.get("mtex_path")
        runtime = self.definition.get("matlab_runtime_path")
        if bool(matlab) != bool(mtex):
            raise ValueError(
                "Supply matlab_path and mtex_path together, or only matlab_runtime_path."
            )
        if not matlab and not runtime:
            raise ValueError("Supply matlab_path with mtex_path, or matlab_runtime_path.")
        if matlab:
            binary = (
                Path(matlab)
                / "bin"
                / ("matlab.exe" if shell == "powershell" else "matlab")
            )
            if not binary.is_file():
                raise ValueError(f"MATLAB executable is missing: {binary}")
        if self.definition.get("compiler_available") and not self._compiler().is_file():
            raise ValueError(
                "The MATLAB compiler recorded during planning is missing; plan again."
            )

    def _compiler(self) -> Path:
        return (
            Path(self.definition.get("matlab_path") or ".")
            / "bin"
            / ("mcc.bat" if self.app.config.default_shell == "powershell" else "mcc")
        )

    def prepare(self, source: str, variables: Mapping[str, str]) -> None:
        super().prepare(source, variables)
        for key in ("matlab_path", "matlab_runtime_path", "mtex_path"):
            value = self.definition.get(key)
            if value == "" or value is None:
                self.definition.pop(key, None)
            elif isinstance(value, str):
                self.definition[key] = str(Path(value).expanduser().resolve())
            else:
                raise ValueError(f"{key} must be a directory path string.")
        if self.definition.get("matlab_path"):
            self.definition.setdefault(
                "matlab_runtime_path", self.definition["matlab_path"]
            )
        self.definition["compiler_available"] = bool(
            self.definition.get("matlab_path") and self._compiler().is_file()
        )
        self._validate_paths()

    def get_environment(self, prefix: Path | None = None) -> Environment:
        environment = _build_matlab_environment(
            self.app,
            self.app.config.default_shell,
            setup=self.definition.get("setup"),
            matlab_path=self.definition.get("matlab_path"),
            matlab_runtime_path=self.definition.get("matlab_runtime_path"),
            mtex_path=self.definition.get("mtex_path"),
            compiler_available=self.definition["compiler_available"],
        )
        environment.name = self.name
        environment.specifiers = self.specifiers
        return environment

    def install(
        self,
        plan: ProvisionPlan,
        environment: Environment,
        *,
        reuse_definition: bool,
        uv_executable: str | Path | None = None,
    ) -> InstallResult:
        self._validate_paths()
        return InstallResult(
            "reused" if reuse_definition else "connected",
            False,
            {
                "check": "paths-only",
                "runtime": "unchecked",
                "compiler_available": self.definition["compiler_available"],
            },
        )


def _build_matlab_environment(
    app: BaseApp,
    shell: str,
    setup: str | list[str] | None = None,
    matlab_path: str | Path | None = None,
    matlab_runtime_path: str | Path | None = None,
    mtex_path: str | Path | None = None,
    compiler_available: bool | None = None,
) -> Environment:
    """Command policy for existing MATLAB/MTEX installation recipes."""
    matlab_exe = None
    matlab_mcc = None

    if matlab_path:
        matlab_path_ = Path(matlab_path)

        mcc_ext = ".bat" if shell == "powershell" else ""
        exe_ext = ".exe" if shell == "powershell" else ""

        matlab_exe = matlab_path_.joinpath("bin", f"matlab{exe_ext}")
        matlab_mcc = matlab_path_.joinpath("bin", f"mcc{mcc_ext}")

        matlab_runtime_path = matlab_runtime_path or matlab_path

    def quote_ps(value: str | Path | None) -> str:
        return "'" + str(value).replace("'", "''") + "'"

    run_mtex_cmd_nt = (
        f"& {quote_ps(matlab_exe)} -batch \"addpath('<<script_dir>>'); "
        '<<script_name_no_ext>> <<args>>"'
    )
    run_mtex_cmd_posix = dedent(
        f"""\
        MTEX_DIR={shlex.quote(str(mtex_path))}
        while IFS= read -r -d '' dir; do
            MATLABPATH="${{dir}}:${{MATLABPATH:-}}"
        done < <(find "$MTEX_DIR" -type d ! -path '*/.git*' ! -path '*@*' ! -path '*private*' -print0)
        export MATLABPATH
        {shlex.quote(str(matlab_exe))} -softwareopengl -singleCompThread -batch "addpath('<<script_dir>>'); <<script_name_no_ext>> <<args>>"
        """
    )
    compile_mtex_cmd_nt = (
        f"$mtex_path = {quote_ps(mtex_path)}\n"
        f'& {quote_ps(matlab_mcc)} -R -singleCompThread -m "<<script_path>>" <<args>> -o matlab_exe -a "$mtex_path/data" -a "$mtex_path/plotting/plotting_tools/colors.mat"'
    )

    compile_mtex_cmd_posix = dedent(
        f"""\
        MTEX_DIR={shlex.quote(str(mtex_path))}
        MTEX_INCLUDE=()
        while IFS= read -r -d '' dir; do
            MTEX_INCLUDE+=(-I "$dir")
        done < <(find "$MTEX_DIR" -type d ! -path '*/.git*' ! -path '*@*' ! -path '*private*' ! -path '*data*' ! -path '*makeDoc*' ! -path '*templates*' ! -path '*nfft_openMP*' ! -path '*compatibility/*' -print0)
        {shlex.quote(str(matlab_mcc))} -R -singleCompThread -R -softwareopengl -m "<<script_path>>" <<args>> -o matlab_exe "${{MTEX_INCLUDE[@]}}" -a "$MTEX_DIR/data" -a "$MTEX_DIR/plotting/plotting_tools/colors.mat"
        """
    )

    run_compiled_mtex_nt = R".\matlab_exe.exe <<args>>"
    run_compiled_mtex_posix = dedent(
        f"""\
        export MATLAB_RUNTIME={shlex.quote(str(matlab_runtime_path))}
        ./run_matlab_exe.sh "$MATLAB_RUNTIME" <<args>>
        """
    )

    run_precompiled_mtex_nt = "& <<program_path>> <<args>>"
    run_precompiled_mtex_posix = dedent(
        f"""\
        export MATLAB_RUNTIME={shlex.quote(str(matlab_runtime_path))}
        "<<program_path>>" "$MATLAB_RUNTIME" <<args>>
        """
    )

    executables = []

    if matlab_path and mtex_path:

        executables.append(
            app.Executable(
                label="run_mtex",
                instances=[
                    app.ExecutableInstance(
                        command=(
                            run_mtex_cmd_nt
                            if shell == "powershell"
                            else run_mtex_cmd_posix
                        ),
                        num_cores=1,
                        parallel_mode=None,
                    ),
                ],
            )
        )

        if (
            compiler_available
            if compiler_available is not None
            else (matlab_mcc is not None and matlab_mcc.is_file())
        ):
            executables.extend(
                [
                    app.Executable(
                        label="compile_mtex",
                        instances=[
                            app.ExecutableInstance(
                                command=(
                                    compile_mtex_cmd_nt
                                    if shell == "powershell"
                                    else compile_mtex_cmd_posix
                                ),
                                num_cores=1,
                                parallel_mode=None,
                            ),
                        ],
                    ),
                    app.Executable(
                        label="run_compiled_mtex",
                        instances=[
                            app.ExecutableInstance(
                                command=(
                                    run_compiled_mtex_nt
                                    if shell == "powershell"
                                    else run_compiled_mtex_posix
                                ),
                                num_cores=1,
                                parallel_mode=None,
                            ),
                        ],
                    ),
                ]
            )
        else:
            print(
                f"Not defining the `compile_mtex` executable because the MATLAB compiler "
                f"was not found."
            )

    if matlab_runtime_path:
        executables.append(
            app.Executable(
                label="run_precompiled_mtex",
                instances=[
                    app.ExecutableInstance(
                        command=(
                            run_precompiled_mtex_nt
                            if shell == "powershell"
                            else run_precompiled_mtex_posix
                        ),
                        num_cores=1,
                        parallel_mode=None,
                    ),
                ],
            )
        )

    new_env = app.Environment(
        name="matlab",
        setup=setup,
        executables=executables,
        setup_label="matlab",
    )
    return new_env
