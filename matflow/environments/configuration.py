"""Retired configurator entry points and remaining legacy setup helpers.

DREAM.3D, MATLAB/MTEX and DAMASK use provisioning. Their names/signatures remain
only to raise actionable NotImplementedError messages. Python-all also uses a provisioning selection manifest. Only MOOSE remains
active pending its solver provisioning definition.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Literal

import matflow as mf

from hpcflow.sdk.submission.schedulers.utils import run_cmd

if TYPE_CHECKING:
    from hpcflow.sdk.core.environment import Environment


def env_configure_dream3d(
    shell: Literal["bash", "powershell"],
    pipeline_runner_path: str | Path,
    setup_py: str | list[str] | None = None,
    setup_runner: str | list[str] | None = None,
    use_current: bool = True,
) -> Environment:
    """Removed configurator; use the environment provisioning path."""
    raise NotImplementedError(
        "env_configure_dream3d has been removed. Use matflow env provision dream_3D --var dream3d_source PATH_TO_DISTRIBUTION. Supply the distribution directory, not PipelineRunner itself; use --editable PATH for development dependencies."
    )


def env_configure_python_all(
    shell: Literal["bash", "powershell"],
    setup: str | list[str] | None = None,
    use_current: bool = True,
) -> list[Environment]:
    """Removed bulk configurator; provision the locked Python environments instead."""
    raise NotImplementedError(
        "env_configure_python_all has been removed. Use matflow env provision --all-python "
        "to provision every Python environment from locked dependencies, adding --use-current "
        "to install them into the active virtual or conda environment. Use positional names "
        "for a subset, and --editable PATH for development checkouts."
    )


def env_configure_matlab(
    shell: Literal["bash", "powershell"],
    setup: str | list[str] | None = None,
    matlab_path: str | Path | None = None,
    matlab_runtime_path: str | Path | None = None,
    mtex_path: str | Path | None = None,
) -> Environment:
    """Removed configurator; use the environment provisioning path."""
    raise NotImplementedError(
        "env_configure_matlab has been removed. Use matflow env provision matlab --var matlab_path MATLAB_DIRECTORY --var mtex_path MTEX_DIRECTORY, or --var matlab_runtime_path RUNTIME_DIRECTORY for Runtime-only use."
    )


def env_configure_damask(
    shell: Literal["bash", "powershell"],
    setup: str | list[str] | None = None,
    docker_image: str | None = None,
    docker_archive: str | Path | None = None,
    singularity_archive: str | Path | None = None,
    singularity_sif: str | Path | None = None,
    docker_exe: str | Path = "docker",
    singularity_exe: str | Path = "singularity",
    options: dict[str, str] | None = None,
) -> Environment:
    """Removed configurator; use the environment provisioning path."""
    raise NotImplementedError(
        "env_configure_damask has been removed. Use matflow env provision damask --specifier version VERSION, or matflow setup SITE. For an existing SIF, use matflow env provision damask --method apptainer-sif (or singularity-sif) --var sif_path PATH. Use a custom catalogue for local Docker archives, engine paths and other container settings. Registry images must be digest-pinned; mutable image names are no longer supported by this configurator."
    )


def env_configure_moose(
    shell: Literal["bash", "powershell"],
    setup: str | list[str] | None = None,
    docker_image: str | None = None,
    docker_archive: str | Path | None = None,
    singularity_archive: str | Path | None = None,
    singularity_sif: str | Path | None = None,
    docker_exe: str | Path = "docker",
    singularity_exe: str | Path = "singularity",
):
    """Configure the MatFlow MOOSE (proteus) environment.

    If passing a path to an archive, the name of the image within the archive can be
    passed via `docker_image`.

    Parameters
    ----------
    docker_image
        Name of the docker image to use.
    docker_archive:
        File path to an archived docker tar file. Use `docker_image` to set the image
        name within the tar (assumed to be "proteus").
    singularity_archive
        File path to an archived docker tar file to be converted into a singularity
        sif file to use.
    singularity_sif
        File path to a Singularity sif file to use.
    """

    use_docker = bool(docker_image or docker_archive)
    use_singularity = bool(singularity_sif or singularity_archive)

    if use_docker and use_singularity:
        raise ValueError("Cannot use both singularity and docker!")

    if use_docker:
        if docker_image is None and docker_archive is None:
            raise ValueError(
                f"Provide either the docker image name, or the docker archive file path "
                f"(and optionally the image name within the archive)."
            )

        if docker_archive is not None and docker_image is None:
            # assume image name to be proteus:
            docker_image = "proteus"

        if docker_archive:
            # load with docker from an tar archive:
            cmd = (str(docker_exe), "load", "--input", str(docker_archive))
            run_cmd(cmd)

        if use_docker:
            PROTEUS_CMD = {
                "bash": (
                    f"{docker_exe} run --rm --interactive --volume $PWD:/wd "
                    f"{docker_image} --n-threads=$MATFLOW_RUN_NUM_THREADS"
                ),
                "powershell": (
                    f"{docker_exe} run --rm --interactive --volume ${{PWD}}:/wd "
                    f"{docker_image} --n-threads=$MATFLOW_RUN_NUM_THREADS"
                ),
            }
    elif use_singularity:
        if singularity_archive:
            singularity_sif = singularity_sif or "proteus.sif"  # i.e. pwd
            cmd = (
                str(singularity_exe),
                "build",
                str(singularity_sif),
                f"docker-archive://{singularity_archive}",
            )
            run_cmd(cmd)

        PROTEUS_CMD = {
            "bash": (
                f"{singularity_exe} run -B $PWD:/wd {singularity_sif} "
                f"--n-threads=$MATFLOW_RUN_NUM_THREADS"
            ),
        }

    executables = []
    executables.append(
        mf.Executable(
            label="proteus",
            instances=[
                mf.ExecutableInstance(
                    command=PROTEUS_CMD[shell],
                    num_cores={"start": 1, "stop": 100, "step": 1},
                    parallel_mode=None,
                ),
            ],
        )
    )

    new_env = mf.Environment(
        name="moose",
        setup=setup,
        executables=executables,
        setup_label="moose",
    )
    return new_env
