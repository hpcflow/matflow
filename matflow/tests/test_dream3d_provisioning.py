"""The DREAM.3D environment provides both native and Python executables."""

from pathlib import Path
from unittest.mock import Mock

import pytest
import matflow as mf
from hpcflow.sdk import environments
from hpcflow.sdk.environments.provisioners import UVProvisioner, ProvisioningError
from hpcflow.sdk.environment_checks import PythonEnvironmentCheck
from matflow.environments.provisioners import Dream3DProvisioner


@pytest.fixture
def planned(tmp_path):
    source = tmp_path / "DREAM3D"
    source.mkdir()
    (source / "PipelineRunner.exe").write_bytes(b"runner")
    (source / "plugin.dll").write_bytes(b"plugin")
    plan = environments.plan_environments(
        mf.app,
        names=["dream_3D_env"],
        variables={"dream3d_source": str(source)},
        root=tmp_path / "managed",
    )[0]
    assert isinstance(plan.provider, Dream3DProvisioner)
    # Explicit Windows layout makes the fixture work on Linux CI too.
    plan.provider.definition["runner_path"] = "PipelineRunner.exe"
    return plan


def test_combines_python_and_native_executables_and_pins_source(planned):
    environment = planned.provider.get_environment(planned.prefix)
    assert {item.label for item in environment.executables} == {
        "python_script",
        "dream_3D_runner",
    }
    assert len(planned.implementation["distribution"]["sha256"]) == 64
    assert "offscreen" in " ".join(environment.setup)
    assert (
        "PipelineRunner.exe"
        in environment.executables.get(label="dream_3D_runner").instances[0].command
    )


def test_changing_local_distribution_changes_fingerprint(planned):
    distribution = planned.implementation["distribution"]
    (Path(distribution["source"]) / "plugin.dll").write_bytes(b"changed")
    other = environments.plan_environments(
        mf.app,
        names=["dream_3D_env"],
        variables={"dream3d_source": distribution["source"]},
        root=planned.record_root,
    )[0]
    assert planned.fingerprint != other.fingerprint


def test_existing_installation_is_reused_and_changes_are_detected(planned, monkeypatch):
    from hpcflow.sdk.environments.provisioners import InstallResult

    probe = Mock(return_value={"runner": "ready", "returncode": 0})
    monkeypatch.setattr(Dream3DProvisioner, "_probe_runner", probe)
    verification = PythonEnvironmentCheck(
        "python", None, "bash", "/python", "3.12", None, None, None, ()
    )
    monkeypatch.setattr(
        UVProvisioner,
        "install",
        Mock(return_value=InstallResult("reused", True, verification)),
    )
    provider = planned.provider
    environment = provider.get_environment(planned.prefix)
    first = provider.install(planned, environment, reuse_definition=False)
    assert first.status == "reused" and first.verified
    second = provider.install(planned, environment, reuse_definition=True)
    assert second.status == "reused"
    environment.provisioning = {
        "installation": {"prefix": str(planned.prefix)},
        "verification": first.verification,
    }
    monkeypatch.setattr(UVProvisioner, "check", Mock(return_value={"python": "ready"}))
    assert (
        provider.check(environment)["dream3d"]["tree_sha256"]
        == first.verification["dream3d"]["tree_sha256"]
    )
    (Path(planned.implementation["distribution"]["source"]) / "plugin.dll").write_bytes(
        b"changed"
    )
    with pytest.raises(ProvisioningError, match="contents have changed"):
        provider.check(environment)


def test_runner_readiness_uses_pipeline_instead_of_dialog_flags(planned, monkeypatch):
    import json
    from matflow.environments import provisioners
    from hpcflow.sdk.environments.binaries import install_binary

    install_binary(
        planned.prefix / "dream3d",
        planned.implementation["distribution"],
        planned.record_root,
    )
    process = Mock()
    process.__enter__ = Mock(return_value=process)
    process.__exit__ = Mock(return_value=False)
    process.communicate.return_value = (
        "PipelineRunner Starting.\nPipeline Complete\n",
        "",
    )
    process.returncode = 0
    process.args = ["mock-launcher"]

    def launch(arguments, **kwargs):
        script = Path(arguments[-1])
        text = script.read_text(encoding="utf-8")
        assert "--help" not in text and "--version" not in text
        assert "--pipeline" in text
        pipeline = json.loads(script.with_name("pipeline.json").read_text())
        assert pipeline["PipelineBuilder"]["Number_Filters"] == 0
        return process

    monkeypatch.setattr(provisioners.subprocess, "Popen", launch)
    assert planned.provider._probe_runner(planned.prefix)["check"] == "empty-pipeline"


def test_windows_compatibility_is_scoped_to_native_child(planned):
    import os

    environment = planned.provider.get_environment(planned.prefix)
    native = environment.executables.get(label="dream_3D_runner").instances[0].command
    python = environment.executables.get(label="python_script").instances[0].command
    assert "__COMPAT_LAYER" not in python
    assert "__COMPAT_LAYER" not in " ".join(environment.setup)
    if os.name == "nt":
        assert "__COMPAT_LAYER" in native and "WIN8RTM" in native
        assert "subprocess.call" in native


def test_archive_is_managed_and_does_not_need_source_for_checks(
    planned, tmp_path, monkeypatch
):
    from zipfile import ZipFile
    from hpcflow.sdk.environments.binaries import prepare_binary
    from hpcflow.sdk.environments.provisioners import InstallResult

    archive = tmp_path / "vendor.zip"
    with ZipFile(archive, "w") as bundle:
        bundle.writestr("PipelineRunner.exe", b"runner")
        bundle.writestr("plugin.dll", b"plugin")
    planned.provider.definition["distribution"] = prepare_binary(
        {"source": str(archive)}, "unused.yaml"
    )
    monkeypatch.setattr(
        Dream3DProvisioner, "_probe_runner", Mock(return_value={"runner": "ready"})
    )
    verification = PythonEnvironmentCheck(
        "python", None, "bash", "/python", "3.12", None, None, None, ()
    )
    monkeypatch.setattr(
        UVProvisioner,
        "install",
        Mock(return_value=InstallResult("reused", True, verification)),
    )
    environment = planned.provider.get_environment(planned.prefix)
    result = planned.provider.install(planned, environment, reuse_definition=False)
    assert result.status == "created"
    assert result.verification["dream3d"]["managed"] is True
    archive.unlink()
    environment.provisioning = {
        "installation": {"prefix": str(planned.prefix)},
        "verification": result.verification,
    }
    monkeypatch.setattr(UVProvisioner, "check", Mock(return_value={"python": "ready"}))
    assert planned.provider.check(environment)["dream3d"]["managed"] is True
