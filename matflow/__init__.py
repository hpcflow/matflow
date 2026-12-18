from hpcflow.sdk import app as sdk_app
from hpcflow.sdk.config import ConfigOptions

from matflow._version import __version__
from matflow.environments.provisioners import (
    DamaskDockerProvisioner,
    DamaskMicromambaProvisioner,
    Dream3DProvisioner,
    JuliaBinaryProvisioner,
    JuliaMicromambaProvisioner,
    MatlabProvisioner,
    validate_damask_version,
)
from matflow.encoders import get_encoders, get_decoders

# provide access to app attributes:
__getattr__ = sdk_app.get_app_attribute

# ensure docs/help can see dynamically loaded attributes:
__all__ = sdk_app.get_app_module_all()
__dir__ = sdk_app.get_app_module_dir()

# set app-level config options:
config_options = ConfigOptions(
    directory_env_var="MATFLOW_CONFIG_DIR",
    default_directory="~/.matflow",
    default_known_configs_dir="github://hpcflow:matflow-configs@main",
)

# load built in template components:
template_components = sdk_app.App.load_builtin_template_component_data(
    "matflow.data.template_components"
)

# initialise the App object:
app: sdk_app.App = sdk_app.App(
    name="MatFlow",
    version=__version__,
    module=__name__,
    docs_import_conv="mf",
    description="Materials science workflow manager",
    gh_org="hpcflow",
    gh_repo="matflow",
    template_components=template_components,
    scripts_dir="data.scripts",  # relative to root package
    jinja_templates_dir="data.jinja_templates",  # relative to root package
    workflows_dir="data.workflows",  # relative to root package
    env_implementation_classes={
        "damask-docker": DamaskDockerProvisioner,
        "damask-micromamba": DamaskMicromambaProvisioner,
        "dream3d": Dream3DProvisioner,
        "julia-binary": JuliaBinaryProvisioner,
        "julia-micromamba": JuliaMicromambaProvisioner,
        "matlab-existing": MatlabProvisioner,
    },
    env_check_validators={"damask-version": validate_damask_version},
    environment_name_suffix="_env",
    config_options=config_options,
    remote_import_dir="github://hpcflow:matflow-configs@main",
    site_profiles_dir=(
        "https://raw.githubusercontent.com/hpcflow/matflow-sites/v2026.12.3/sites"
    ),
    data_manifest_dir="matflow.data.data_manifests",
    data_dir="github://hpcflow:matflow-data@main/data",
    program_dir="github://hpcflow:matflow-data@main/programs",
    docs_url="https://docs.matflow.io/stable",
    encoders=get_encoders,
    decoders=get_decoders,
)  #: |app|

# defer import to allow us to use the app logger in the ParameterValue classes:
from matflow.param_classes import *
