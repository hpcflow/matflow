"""Application policies layered on the SDK's generic implementations."""

import pytest

import matflow as mf
from matflow.environments.provisioners import DamaskDockerProvisioner
from hpcflow.app import app as hf
from hpcflow.sdk.environments.provisioners import DockerProvisioner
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
    generic = DockerProvisioner(hf, "other", {}, plan.implementation)
    assert "OMP_NUM_THREADS=1" not in generic.get_run_arguments()
    assert "--network" not in generic.get_run_arguments()
    assert "damask-docker" not in hf.env_implementation_classes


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
