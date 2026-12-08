"""The solver-free demo recovers the input elastic modulus."""

import pytest

import matflow as mf
from matflow.data.workflows.elasticity.elastic_response import elastic_response
from matflow.data.workflows.elasticity.estimate_modulus import estimate_modulus


@pytest.mark.parametrize("modulus", [1.0, 70.0, 210.0])
def test_elasticity_demo_recovers_modulus(modulus):
    response = elastic_response(modulus, 0.002, 3)
    assert response["demo_strain"] == [0.0, 0.001, 0.002]
    assert response["demo_stress_mpa"] == pytest.approx([0, modulus, 2 * modulus])
    result = estimate_modulus(response["demo_strain"], response["demo_stress_mpa"])
    assert result["demo_fitted_modulus_gpa"] == pytest.approx(modulus)


def test_matflow_discovers_and_copies_demo_bundle(tmp_path):
    assert "elasticity" in mf.list_demo_workflows()
    mf.copy_demo_workflow("elasticity", tmp_path)
    directory = tmp_path / "elasticity"
    assert {p.name for p in directory.iterdir()} == {
        "elasticity.yaml",
        "elastic_response.py",
        "estimate_modulus.py",
    }
    template = mf.WorkflowTemplate.from_file(directory)
    assert template.name == "elasticity"
    assert len(template.tasks) == 2
