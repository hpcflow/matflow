"""Application policies layered on the SDK's generic implementations."""

from pathlib import Path
import json
from subprocess import CompletedProcess
from unittest.mock import Mock

import pytest

import matflow as mf
from matflow.environments import provisioners
from matflow.environments.provisioners import (
    DamaskDockerProvisioner,
    DamaskMicromambaProvisioner,
    JuliaBinaryProvisioner,
    JuliaMicromambaProvisioner,
    _read_julia_project,
    validate_damask_version,
)
from hpcflow.app import app as hf
from hpcflow.sdk.environments.provisioners import (
    DockerProvisioner,
    ProvisioningError,
    micromamba,
)
from hpcflow.sdk.environments import plan_environments


@pytest.mark.parametrize("version", ["3.1.0", "3.0.0-alpha7", "3.0.0-alpha3"])
def test_damask_policy_is_selected_from_the_catalogue(version):
    plan = plan_environments(
        mf.app, names=["damask_env"], requirements={"damask_env": {"version": version}}
    )[0]
    assert isinstance(plan.provider, DamaskDockerProvisioner)
    arguments = plan.provider.get_run_arguments()
    assert "OMP_NUM_THREADS=1" in arguments
    assert plan.provider.get_runtime_environment_variables() == {
        "OMP_NUM_THREADS": "MATFLOW_RUN_NUM_THREADS"
    }
    command = plan.provider.get_command()
    assert "MATFLOW_RUN_NUM_THREADS" in command
    assert "'1'" in command or ":-1}" in command
    assert arguments[arguments.index("--network") + 1] == "none"
    assert (
        plan.provider.identity()["class"]
        == "matflow.environments.provisioners.DamaskDockerProvisioner"
    )
    assert plan.provider.definition["verify_validator"] == "damask-version"
    generic = DockerProvisioner(hf, "other", {}, plan.implementation)
    assert "OMP_NUM_THREADS=1" not in generic.get_run_arguments()
    assert "--network" not in generic.get_run_arguments()
    assert "damask-docker" not in hf.env_implementation_classes


def test_damask_version_check_parses_build_metadata_and_rejects_mismatch():
    banner = (
        " Version: 3.1.0\n"
        " PETSc version: 3.24.4\n"
        " Open MPI v5.0.10, package: Open MPI\n"
        " MPI standard: 3.1\n"
    )
    assert validate_damask_version(banner, {"version": "3.1.0"}) == {
        "damask_version": "3.1.0",
        "mpi_library": "Open MPI",
        "mpi_version": "5.0.10",
        "mpi_standard": "3.1",
        "petsc_version": "3.24.4",
    }
    with pytest.raises(ValueError, match="Expected DAMASK 3.1.0.*3.0.0"):
        validate_damask_version(
            banner.replace("3.1.0", "3.0.0"), {"version": "3.1.0"}
        )
    with pytest.raises(ValueError, match="did not report a DAMASK version"):
        validate_damask_version("no version banner", {"version": "3.1.0"})
    # Without a selector, the reported version is recorded but not compared.
    assert validate_damask_version(banner, {})["damask_version"] == "3.1.0"


@pytest.mark.parametrize(
    "method, version",
    [
        ("singularity-sif", None),
        ("apptainer-sif", "3.0.2"),
        ("singularity-sif", "3.1.0"),
        # Only the SIF variant accepts this version, so its preference applies.
        (None, "3.0.2"),
    ],
)
def test_damask_sif_variant_accepts_any_version_and_local_sif(
    method, version, tmp_path, monkeypatch
):
    (tmp_path / "damask.sif").write_bytes(b"SIF")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(micromamba.platform, "system", lambda: "Linux")
    plan = plan_environments(
        mf.app,
        names=["damask"],
        requirements={"damask": {"version": version}} if version else {},
        variables={"sif_path": "damask.sif", "run_args": "--bind /scratch"},
        method=method,
        root=tmp_path / "managed",
    )[0]
    assert plan.specifiers == ({"version": version} if version else {})
    assert plan.method == (method or "apptainer-sif")
    definition = plan.provider.definition
    assert definition["sif"]["source"] == str(tmp_path / "damask.sif")
    assert definition["run_args"] == ["--bind", "/scratch"]
    assert definition["verify_validator"] == "damask-version"


def test_damask_docker_provisioning_validates_the_readiness_banner(monkeypatch):
    from hpcflow.sdk.environments.provisioners import docker

    plan = plan_environments(
        mf.app,
        names=["damask_env"],
        requirements={"damask_env": {"version": "3.1.0"}},
    )[0]
    assert isinstance(plan.provider, DamaskDockerProvisioner)
    image = plan.provider.definition["image"]
    banner = (
        " Version: 3.1.0\n"
        " PETSc version: 3.24.4\n"
        " Open MPI v5.0.10, package: Open MPI\n"
        " MPI standard: 3.1\n"
    )
    results = iter(
        [
            json.dumps({"Version": "28.0"}),
            json.dumps({
                    "Os": "linux",
                    "Architecture": "amd64",
                    "Id": "sha256:image",
                    "RepoDigests": [image],
                }),
            banner,
        ]
    )

    def call(command, **kwargs):
        return CompletedProcess(command, 0, next(results), "")

    monkeypatch.setattr(docker, "_call", call)
    _, report = plan.provider.provision_image()
    assert report["version_check"]["result"]["damask_version"] == "3.1.0"
    assert report["version_check"]["result"]["petsc_version"] == "3.24.4"


def test_damask_runtime_defaults_can_be_configured_explicitly():
    definition = {
        "platform": "linux/amd64",
        "environment": {"OMP_NUM_THREADS": "2"},
        "network": "host",
    }
    implementation = DamaskDockerProvisioner(mf.app, "damask", {}, definition)
    assert implementation.get_environment_variables()["OMP_NUM_THREADS"] == "2"
    assert implementation.get_runtime_environment_variables() == {}
    assert implementation.get_network() == "host"


@pytest.mark.parametrize("target", ["win-64", "linux-64", "osx-arm64"])
@pytest.mark.parametrize(
    "name, specifiers",
    [
        ("python", {}),
        ("gmsh", {}),
        ("moose_processing", {}),
        ("formable", {}),
        ("defdap", {}),
        ("damask_parse", {"version": "3.1.0"}),
        ("damask_parse", {"version": "3.0.0a7"}),
        ("damask_parse", {"version": "3.0.0a3"}),
    ],
)
def test_python_catalogue_has_conda_and_python_locks(
    target, name, specifiers, monkeypatch, tmp_path
):
    monkeypatch.setattr(micromamba, "target_platform", lambda: target)
    plan = plan_environments(
        mf.app,
        requirements={name: specifiers},
        method="micromamba",
        root=tmp_path,
    )[0]
    assert isinstance(plan.provider, micromamba.MicromambaProvisioner)
    assert plan.requirements.startswith(f"# platform: {target}\n".encode())
    assert plan.provider.python_requirements


@pytest.mark.parametrize("version", ["3.1.0", "3.0.0-alpha7"])
@pytest.mark.parametrize("system,machine", [("Linux", "x86_64"), ("Darwin", "arm64")])
def test_damask_micromamba_selects_native_solver(
    version, system, machine, monkeypatch, tmp_path
):
    monkeypatch.setattr(micromamba.platform, "system", lambda: system)
    monkeypatch.setattr(micromamba.platform, "machine", lambda: machine)
    monkeypatch.setattr(
        micromamba.MicromambaProvisioner, "_check_min_glibc", lambda self: None
    )
    plan = plan_environments(
        mf.app,
        requirements={"damask": {"version": version}},
        method="micromamba",
        root=tmp_path,
    )[0]
    assert isinstance(plan.provider, DamaskMicromambaProvisioner)
    environment = plan.provider.get_environment(plan.prefix)
    assert environment.executables.get(label="damask_grid").instances[0].command == (
        "damask_grid"
    )
    assert any("MATFLOW_RUN_NUM_THREADS" in item for item in environment.setup)
    assert plan.implementation["check_commands"] == [
        {"argv": ["damask_grid", "--help"], "validator": "damask-version"}
    ]


def test_damask_alpha3_has_no_micromamba_solver():
    with pytest.raises(ProvisioningError, match="No supported implementation"):
        plan_environments(
            mf.app,
            requirements={"damask": {"version": "3.0.0-alpha3"}},
            method="micromamba",
        )


@pytest.mark.parametrize(
    "system, machine, provisioner",
    [
        ("Linux", "x86_64", JuliaMicromambaProvisioner),
        ("Windows", "AMD64", JuliaBinaryProvisioner),
        ("Darwin", "arm64", JuliaBinaryProvisioner),
    ],
)
def test_julia_selects_platform_implementation(
    system, machine, provisioner, monkeypatch, tmp_path
):
    monkeypatch.setattr(micromamba.platform, "system", lambda: system)
    monkeypatch.setattr(micromamba.platform, "machine", lambda: machine)
    monkeypatch.setattr(
        micromamba.MicromambaProvisioner, "_check_min_glibc", lambda self: None
    )
    plan = plan_environments(mf.app, names=["julia"], root=tmp_path)[0]
    assert type(plan.provider) is provisioner
    assert len(plan.identity["definition"]["julia_project_sha256"]) == 64
    environment = plan.provider.get_environment(plan.prefix)
    assert [item.label for item in environment.executables] == [
        "julia",
        "julia_script",
        "repl",
    ]
    assert environment.executables.get("repl").instances[0].command == (
        environment.executables.get("julia").instances[0].command
    )
    assert any("JULIA_DEPOT_PATH" in line for line in environment.setup)
    if provisioner is JuliaBinaryProvisioner:
        distribution = plan.implementation["distribution"]
        assert distribution["source"].startswith("https://julialang-s3.julialang.org/")
        assert "distributions" not in plan.identity["definition"]
    else:
        assert plan.implementation["python_environment"] is False
        assert b"/julia-1.13.4-" in plan.requirements


@pytest.mark.parametrize(
    "system,machine", [("Linux", "x86_64"), ("Windows", "AMD64"), ("Darwin", "arm64")]
)
def test_molly_provisions_a_separate_julia_project(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, system: str, machine: str
) -> None:
    monkeypatch.setattr(micromamba.platform, "system", lambda: system)
    monkeypatch.setattr(micromamba.platform, "machine", lambda: machine)
    monkeypatch.setattr(
        micromamba.MicromambaProvisioner, "_check_min_glibc", lambda self: None
    )
    julia, molly = plan_environments(mf.app, names=["julia", "molly"], root=tmp_path)
    assert molly.method == julia.method
    assert molly.prefix != julia.prefix
    assert isinstance(
        molly.provider, (JuliaMicromambaProvisioner, JuliaBinaryProvisioner)
    )
    assert molly.provider.julia_project is not None
    assert b"[[deps.Molly]]" in molly.provider.julia_project["Manifest.toml"]
    assert molly.implementation["check_commands"] == [
        ["julia", "--startup-file=no", "-e", "using Molly"]
    ]


def test_julia_manifest_must_match_version():
    provider = JuliaBinaryProvisioner(
        mf.app, "julia", {"version": "1.12.0"}, {"julia_project": "julia"}
    )
    with pytest.raises(ValueError, match="resolved with Julia 1.13.4"):
        _read_julia_project(
            mf.app, provider.definition, provider.specifiers, "builtin://catalogue.yaml"
        )


def test_julia_binary_installs_project_and_reuses(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, modifiable_config
) -> None:
    monkeypatch.setattr(micromamba.platform, "system", lambda: "Windows")
    monkeypatch.setattr(micromamba.platform, "machine", lambda: "AMD64")
    record = {"source_sha256": "a" * 64, "tree_sha256": "b" * 64}

    def install(prefix, definition, root):
        (prefix / "payload" / definition["subdir"] / "bin").mkdir(parents=True)
        return "created", record

    commands = Mock()
    monkeypatch.setattr(provisioners, "install_binary", install)
    monkeypatch.setattr(provisioners, "verify_binary", Mock(return_value=record))
    monkeypatch.setattr(provisioners, "run_command", commands)
    first, second = (
        mf.provision_environments(names=["julia"], root=tmp_path)[0] for _ in range(2)
    )
    assert (first["status"], second["status"]) == ("created", "reused")
    project = Path(first["prefix"]) / "julia-project"
    assert (project / "Manifest.toml").read_bytes() == (
        Path(provisioners.__file__).parents[1] / "data/environments/julia/Manifest.toml"
    ).read_bytes()
    executed = [call.args[1] for call in commands.call_args_list]
    check = ["julia", "--startup-file=no", "-e", "using JSON3"]
    assert executed[0][-1].startswith("using Pkg;") and executed[1:] == [check, check]
