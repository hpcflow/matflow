"""Explicit, locked provisioning covers each former Python-all role."""

from importlib.resources import files
import json
import os
from pathlib import Path
import subprocess

import pytest
import re

import matflow as mf
from hpcflow.sdk.environments import plan_environments
from hpcflow.sdk.environments.provisioners import UVProvisioner


def test_python_suite_selects_every_role_without_version_ambiguity():
    plans = plan_environments(mf.app, "builtin://python-suite.yaml")
    by_name = {plan.name: plan for plan in plans}
    assert set(by_name) == {
        "python_env",
        "damask_parse_env",
        "sklearn_env",
        "formable_env",
        "defdap_env",
        "gmsh_env",
        "moose_processing_env",
    }
    assert all(isinstance(plan.provider, UVProvisioner) for plan in plans)
    assert all(plan.provider.verify_application for plan in plans)
    assert by_name["python_env"].prefix == by_name["sklearn_env"].prefix
    assert by_name["damask_parse_env"].specifiers == {"version": "3.1.0"}
    assert by_name["moose_processing_env"].specifiers == {"pyvista_version": "0.49.3"}
    for plan in plans:
        assert plan.requirements and b"--hash=sha256:" in plan.requirements
        environment = plan.provider.get_environment(plan.prefix)
        assert {exe.label for exe in environment.executables} == {"python_script"}


def test_scientific_checks_cover_the_imports_used_by_task_scripts():
    plans = plan_environments(mf.app, "builtin://python-suite.yaml")
    by_name = {plan.name: plan for plan in plans}
    assert "gmsh" in by_name["gmsh_env"].implementation["check_imports"]
    assert (
        "sklearn.gaussian_process"
        in by_name["sklearn_env"].implementation["check_imports"]
    )
    assert (
        "pyvista.core.utilities"
        in by_name["moose_processing_env"].implementation["check_imports"]
    )
    assert (
        "vtkmodules.vtkIOExodus"
        in by_name["moose_processing_env"].implementation["check_imports"]
    )


def test_scientific_locks_pin_the_selected_packages():
    root = files("matflow.data.environments").joinpath("uv")
    expected = {
        "python.txt": ("scikit-learn", "1.10.0"),
        "gmsh.txt": ("gmsh", "4.15.2"),
        "moose-processing.txt": ("pyvista", "0.49.3"),
    }
    for filename, (package, version) in expected.items():
        text = root.joinpath(filename).read_text(encoding="utf-8")
        assert re.search(
            r"(?m)^" + re.escape(package + "==" + version) + r"(?:\s|;|$)", text
        )
        assert not re.search(r"(?mi)^(matflow|hpcflow)==", text)
    parser_lock = root.joinpath("moose-processing.txt").read_text(encoding="utf-8")
    assert re.search(r"(?m)^vtk==", parser_lock)


_NATIVE_PROBES = {
    "gmsh_env": """
import gmsh
gmsh.initialize()
try:
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add("provisioning-check")
    gmsh.model.occ.addRectangle(0, 0, 0, 1, 1)
    gmsh.model.occ.synchronize()
    gmsh.model.mesh.generate(2)
    nodes = len(gmsh.model.mesh.getNodes()[0])
    assert nodes > 0
    print("Gmsh generated a 2D mesh:", nodes, "nodes")
finally:
    gmsh.finalize()
""",
    "moose_processing_env": """
from pathlib import Path
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkUnstructuredGrid, vtkTetra
from vtkmodules.vtkIOExodus import vtkExodusIIWriter
from matflow.data.scripts.moose.parse_exodus import parse_exodus
points = vtkPoints()
for point in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]:
    points.InsertNextPoint(*point)
cell = vtkTetra()
for i in range(4):
    cell.GetPointIds().SetId(i,i)
grid = vtkUnstructuredGrid()
grid.SetPoints(points)
grid.InsertNextCell(cell.GetCellType(), cell.GetPointIds())
path = Path("provisioning-check.e").resolve()
writer = vtkExodusIIWriter()
writer.SetFileName(str(path))
writer.SetInputData(grid)
assert writer.Write() == 1
response = parse_exodus([str(path)], {})
assert response["node_coordinates"].shape[-2:] == (4,3)
print("MatFlow parsed synthetic Exodus geometry:", response["node_coordinates"].shape)
""",
}


@pytest.mark.integration
@pytest.mark.parametrize("name", ["gmsh_env", "moose_processing_env"])
def test_provisioned_python_tools_run_native_operations(
    name, pytestconfig, tmp_path, monkeypatch
):
    if not pytestconfig.getoption("--provision-python-suite"):
        pytest.skip("Native provisioning requires --provision-python-suite")
    runtime = tmp_path / "runtime"
    runtime.mkdir()
    monkeypatch.setattr(mf.app, "_user_runtime_dir", runtime)
    root_option = pytestconfig.getoption("--provisioning-root")
    root = (
        Path(root_option).expanduser().resolve() if root_option else tmp_path / "managed"
    )
    options = {
        "names": [name],
        "root": root,
        "editable": pytestconfig.getoption("--editable"),
        "wheels": pytestconfig.getoption("--wheel"),
    }
    first = mf.app.provision_environments(**options)[0]
    repeat = mf.app.provision_environments(**options)[0]
    assert first["verified"] and repeat["verified"]
    assert repeat["status"] == "reused"
    assert first["prefix"] == repeat["prefix"]
    assert first["fingerprint"] == repeat["fingerprint"]
    (tmp_path / "provisioning.json").write_text(
        json.dumps([first, repeat], indent=2), encoding="utf-8"
    )
    prefix = Path(first["prefix"])
    python = prefix / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run(
        [str(python), "-c", _NATIVE_PROBES[name]], cwd=tmp_path, check=True, timeout=120
    )


def test_builtin_defaults_and_discovery_need_no_external_software():
    from hpcflow.sdk.environments.catalogue import describe_catalogue

    plans = plan_environments(mf.app, names=["damask_env", "damask_parse_env"])
    assert all(plan.specifiers["version"] == "3.1.0" for plan in plans)
    rows = describe_catalogue(mf.app)
    assert any(row["name"] == "dream_3D_env" for row in rows)
    for name in ["damask_env", "damask_parse_env"]:
        assert sum(row["default"] for row in rows if row["name"] == name) == 1
