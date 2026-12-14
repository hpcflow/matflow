from typing import TypedDict

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

hiddenimports = [
    "matflow.data.data_manifests",
    "matflow.data.scripts",
    "matflow.data.jinja_templates",
    "matflow.data.template_components",
    "matflow.data.workflows",
    "matflow.data.environments",
    "matflow.param_classes",
    "matflow.tests.data",
    "matflow.pytest_plugin",
    "matflow.environments",
    "matflow.environments.configuration",
    "matflow.environments.provisioners",
]
hiddenimports += collect_submodules("matflow.subset_simulation")


class _PythonDataOptions(TypedDict):
    include_py_files: bool
    excludes: tuple[str, ...]


py_include_kwargs: _PythonDataOptions = dict(
    include_py_files=True, excludes=("**/__pycache__",)
)
datas = (
    collect_data_files("matflow.data.data_manifests")
    + collect_data_files("matflow.data.scripts", **py_include_kwargs)
    + collect_data_files("matflow.data.jinja_templates", **py_include_kwargs)
    + collect_data_files("matflow.data.template_components")
    + collect_data_files("matflow.data.environments")
    + collect_data_files("matflow.data.workflows", **py_include_kwargs)
    + collect_data_files("matflow.tests", **py_include_kwargs)
    + collect_data_files("matflow.tests.data")
)
