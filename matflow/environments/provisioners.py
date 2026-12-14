"""MatFlow-specific environment provisioning policies."""

from __future__ import annotations

from dataclasses import asdict
from textwrap import dedent
from pathlib import Path
import os
import json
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
    UVProvisioner,
    InstallResult,
    ProvisioningError,
)
from hpcflow.sdk.core.environment import Environment
from hpcflow.sdk.submission.shells import get_shell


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


class MatlabProvisioner(EnvironmentProvisioner):
    """Connect MATLAB/MTEX or MATLAB Runtime without installing licensed software.

    Validation checks local paths only. No license checkout, MATLAB process or
    compiled program is run; submission checks report this environment unchecked.
    """

    method = "existing"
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
    run_mtex_cmd_posix = dedent(f"""\
        MTEX_DIR={shlex.quote(str(mtex_path))}
        while IFS= read -r -d '' dir; do
            MATLABPATH="${{dir}}:${{MATLABPATH:-}}"
        done < <(find "$MTEX_DIR" -type d ! -path '*/.git*' ! -path '*@*' ! -path '*private*' -print0)
        export MATLABPATH
        {shlex.quote(str(matlab_exe))} -softwareopengl -singleCompThread -batch "addpath('<<script_dir>>'); <<script_name_no_ext>> <<args>>"
        """)
    compile_mtex_cmd_nt = (
        f"$mtex_path = {quote_ps(mtex_path)}\n"
        f'& {quote_ps(matlab_mcc)} -R -singleCompThread -m "<<script_path>>" <<args>> -o matlab_exe -a "$mtex_path/data" -a "$mtex_path/plotting/plotting_tools/colors.mat"'
    )

    compile_mtex_cmd_posix = dedent(f"""\
        MTEX_DIR={shlex.quote(str(mtex_path))}
        MTEX_INCLUDE=()
        while IFS= read -r -d '' dir; do
            MTEX_INCLUDE+=(-I "$dir")
        done < <(find "$MTEX_DIR" -type d ! -path '*/.git*' ! -path '*@*' ! -path '*private*' ! -path '*data*' ! -path '*makeDoc*' ! -path '*templates*' ! -path '*nfft_openMP*' ! -path '*compatibility/*' -print0)
        {shlex.quote(str(matlab_mcc))} -R -singleCompThread -R -softwareopengl -m "<<script_path>>" <<args>> -o matlab_exe "${{MTEX_INCLUDE[@]}}" -a "$MTEX_DIR/data" -a "$MTEX_DIR/plotting/plotting_tools/colors.mat"
        """)

    run_compiled_mtex_nt = R".\matlab_exe.exe <<args>>"
    run_compiled_mtex_posix = dedent(f"""\
        export MATLAB_RUNTIME={shlex.quote(str(matlab_runtime_path))}
        ./run_matlab_exe.sh "$MATLAB_RUNTIME" <<args>>
        """)

    run_precompiled_mtex_nt = "& <<program_path>> <<args>>"
    run_precompiled_mtex_posix = dedent(f"""\
        export MATLAB_RUNTIME={shlex.quote(str(matlab_runtime_path))}
        "<<program_path>>" "$MATLAB_RUNTIME" <<args>>
        """)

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
        name="matlab_env",
        setup=setup,
        executables=executables,
        setup_label="matlab",
    )
    return new_env
