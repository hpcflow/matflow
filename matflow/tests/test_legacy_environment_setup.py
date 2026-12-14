"""Retired configurators reject calls without side effects and explain migration."""

from unittest.mock import Mock

import pytest
from click.testing import CliRunner
import matflow as mf
from matflow.environments import (
    env_configure_damask,
    env_configure_dream3d,
    env_configure_matlab,
    env_configure_python_all,
)
from matflow.cli import add_to_env_setup_CLI


@pytest.mark.parametrize(
    "configure,kwargs,target",
    [
        (env_configure_python_all, {"use_current": True}, "python-suite.yaml"),
        (
            env_configure_dream3d,
            {"pipeline_runner_path": "missing/PipelineRunner.exe", "use_current": True},
            "dream3d_source",
        ),
        (
            env_configure_matlab,
            {"matlab_path": "missing/MATLAB", "mtex_path": "missing/MTEX"},
            "matlab_runtime_path",
        ),
        (
            env_configure_damask,
            {"docker_archive": "missing.tar", "singularity_archive": "also-missing.tar"},
            "digest-pinned",
        ),
    ],
)
def test_retired_api_fails_before_validation_or_external_effects(
    configure, kwargs, target, monkeypatch
):
    save = Mock(side_effect=AssertionError("must not register"))
    launch = Mock(side_effect=AssertionError("must not launch"))
    monkeypatch.setattr(mf.app, "save_env", save)
    monkeypatch.setattr("subprocess.run", launch)
    with pytest.raises(NotImplementedError, match=target):
        configure("bash", **kwargs)
    save.assert_not_called()
    launch.assert_not_called()


@pytest.mark.parametrize(
    "name,arguments,target",
    [
        ("python-all", ["--use-current"], "python-suite.yaml"),
        ("dream3d", ["--pipeline-runner-path", "missing.exe"], "dream3d_source"),
        ("matlab", ["--path", "missing/MATLAB"], "matlab_runtime_path"),
        ("damask", ["--docker-archive", "missing.tar"], "digest-pinned"),
    ],
)
def test_retired_cli_has_actionable_error_without_saving(
    name, arguments, target, monkeypatch
):
    add_to_env_setup_CLI(mf.app)
    save = Mock(side_effect=AssertionError("must not register"))
    monkeypatch.setattr(mf.app, "save_env", save)
    result = CliRunner().invoke(
        mf.app.cli,
        [
            "--config-dir",
            str(mf.config.config_directory),
            "--config-key",
            mf.config.config_key,
            "env",
            "setup",
            name,
            *arguments,
        ],
    )
    assert result.exit_code == 1
    assert "has been removed" in result.output
    assert "env provision" in result.output
    assert target in result.output
    assert "Traceback" not in result.output
    save.assert_not_called()


def test_unmigrated_setup_commands_remain_registered():
    group = mf.app.env_setup_CLI
    assert "moose" in group.commands
    assert "python-all" in group.commands
    assert "python" in group.commands


def test_installed_console_entry_point_loads_and_shows_provision_help():
    from importlib.metadata import distribution

    entry = next(
        item
        for item in distribution("matflow").entry_points
        if item.group == "console_scripts" and item.name == "matflow"
    )
    command = entry.load()
    assert command is mf.app.cli
    result = CliRunner().invoke(
        command,
        [
            "--config-dir",
            str(mf.config.config_directory),
            "--config-key",
            mf.config.config_key,
            "env",
            "provision",
            "--help",
        ],
    )
    assert result.exit_code == 0, result.output
    assert "--dry-run" in result.output
    assert "--name" in result.output
