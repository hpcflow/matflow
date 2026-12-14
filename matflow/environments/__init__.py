"""MatFlow provisioning policy and legacy setup entry points.

DREAM.3D, MATLAB/MTEX, DAMASK and Python-all names are retained only to raise
migration errors. Use ``env provision`` or ``setup SITE``. MOOSE remains active
until its solver provisioning definition is ready.
"""

from .configuration import (
    env_configure_damask,
    env_configure_dream3d,
    env_configure_matlab,
    env_configure_moose,
    env_configure_python_all,
)

__all__ = [
    "env_configure_damask",
    "env_configure_dream3d",
    "env_configure_matlab",
    "env_configure_moose",
    "env_configure_python_all",
]
