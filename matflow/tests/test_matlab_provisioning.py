"""Existing MATLAB/MTEX connects through provisioning without licensed execution."""

from types import SimpleNamespace
from unittest.mock import Mock

import pytest
import matflow as mf
from hpcflow.sdk.environments import plan_environments, apply_plan
from hpcflow.sdk.environments.checks import check_environment
from matflow.environments.provisioners import MatlabProvisioner


@pytest.fixture(params=["bash", "powershell"])
def installation(request, tmp_path):
    shell = request.param
    matlab = tmp_path / "MATLAB with spaces"
    (matlab / "bin").mkdir(parents=True)
    (matlab / "bin" / ("matlab.exe" if shell == "powershell" else "matlab")).touch()
    mtex = tmp_path / "MTEX with spaces"
    mtex.mkdir()
    app = Mock(wraps=mf.app)
    app.config = SimpleNamespace(default_shell=shell)
    return app, shell, matlab, mtex


def provider_for(installation):
    app, shell, matlab, mtex = installation
    provider = MatlabProvisioner(
        app,
        "matlab_env",
        {},
        {
            "matlab_path": str(matlab),
            "mtex_path": str(mtex),
        },
    )
    provider.prepare("builtin://catalogue.yaml", {})
    return provider


def labels(environment):
    return {executable.label for executable in environment.executables}


def test_optional_compiler_controls_the_executable_interface(installation):
    app, shell, matlab, mtex = installation
    provider = provider_for(installation)
    assert labels(provider.get_environment()) == {"run_mtex", "run_precompiled_mtex"}
    compiler = matlab / "bin" / ("mcc.bat" if shell == "powershell" else "mcc")
    compiler.touch()
    provider.prepare("builtin://catalogue.yaml", {})
    environment = provider.get_environment()
    assert labels(environment) == {
        "run_mtex",
        "compile_mtex",
        "run_compiled_mtex",
        "run_precompiled_mtex",
    }
    compile_command = (
        environment.executables.get(label="compile_mtex").instances[0].command
    )
    assert str(matlab) in compile_command
    if shell == "bash":
        assert '"${MTEX_INCLUDE[@]}"' in compile_command
        assert (
            '"$MATLAB_RUNTIME"'
            in environment.executables.get(label="run_compiled_mtex").instances[0].command
        )


def test_runtime_only_does_not_advertise_compilation_or_matlab(installation, tmp_path):
    app, *_ = installation
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    provider = MatlabProvisioner(
        app, "matlab_env", {}, {"matlab_runtime_path": str(runtime)}
    )
    provider.prepare("builtin://catalogue.yaml", {})
    assert labels(provider.get_environment()) == {"run_precompiled_mtex"}


def test_missing_executable_or_unpaired_mtex_is_rejected(installation):
    app, shell, matlab, mtex = installation
    provider = MatlabProvisioner(app, "matlab_env", {}, {"matlab_path": str(matlab)})
    with pytest.raises(ValueError, match="together"):
        provider.prepare("builtin://catalogue.yaml", {})
    (matlab / "bin" / ("matlab.exe" if shell == "powershell" else "matlab")).unlink()
    with pytest.raises(ValueError, match="executable is missing"):
        provider_for(installation)


def test_removed_compiler_cannot_silently_change_a_planned_interface(installation):
    app, shell, matlab, mtex = installation
    compiler = matlab / "bin" / ("mcc.bat" if shell == "powershell" else "mcc")
    compiler.touch()
    provider = provider_for(installation)
    compiler.unlink()
    assert "compile_mtex" in labels(provider.get_environment())
    with pytest.raises(ValueError, match="compiler recorded"):
        provider.install(Mock(), provider.get_environment(), reuse_definition=False)


def test_catalogue_registration_records_unchecked_existing_software(
    tmp_path, monkeypatch
):
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    # Any subprocess here would be an accidental native/licensed invocation.
    monkeypatch.setattr(
        "subprocess.run", Mock(side_effect=AssertionError("must not launch MATLAB"))
    )
    plans = plan_environments(
        mf.app,
        names=["matlab_env"],
        variables={"matlab_runtime_path": str(runtime)},
        root=tmp_path / "managed",
    )
    result = apply_plan(mf.app, plans[0])
    assert result["status"] == "connected"
    assert result["verified"] is False
    environment = mf.app.envs.get(name="matlab_env")
    assert environment.provisioning["verification"]["runtime"] == "unchecked"
    with pytest.warns(UserWarning, match="No runtime check"):
        assert check_environment(mf.app, environment)["status"] == "unchecked"
    reused = apply_plan(mf.app, plans[0])
    assert reused["status"] == "reused"
    assert reused["verified"] is False
