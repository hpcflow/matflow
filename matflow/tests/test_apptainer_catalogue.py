"""DAMASK HPC container choices remain aligned with their Docker sources."""

import pytest
import matflow as mf
from hpcflow.sdk import environments
from hpcflow.sdk.environments import plan_environments
from hpcflow.sdk.environments.provisioners import (
    ApptainerProvisioner,
    SingularityProvisioner,
)


@pytest.mark.parametrize("version", ["3.1.0", "3.0.0-alpha7", "3.0.0-alpha3"])
@pytest.mark.parametrize("engine", ["apptainer", "singularity"])
def test_damask_sif_matches_docker(version, engine, monkeypatch):
    monkeypatch.setattr(environments, "platform_matches", lambda selectors: True)
    options = {
        "names": ["damask_env"],
        "requirements": {"damask_env": {"version": version}},
    }
    docker = plan_environments(mf.app, method="docker", **options)[0]
    plan = plan_environments(mf.app, method=engine, **options)[0]
    assert isinstance(plan.provider, ApptainerProvisioner)
    if engine == "singularity":
        assert isinstance(plan.provider, SingularityProvisioner)
    assert plan.implementation["image"] == "docker://" + docker.implementation["image"]
    assert plan.implementation["platforms"] == ["linux"]
    assert plan.provider.get_environment_variables()["OMP_NUM_THREADS"] == "1"
    assert plan.implementation["verify_args"] == ["--help"]
    assert plan.prefix is not None
