"""MatFlow CLI extensions, including actionable retired setup commands."""

from __future__ import annotations

import os
from pathlib import Path
from typing import TYPE_CHECKING, Callable

import click
from hpcflow.sdk.submission.shells import DEFAULT_SHELL_NAMES
import matflow as mf
from matflow.environments import (
    env_configure_moose,
    env_configure_python_all,
    env_configure_dream3d,
    env_configure_matlab,
    env_configure_damask,
)

if TYPE_CHECKING:
    from hpcflow.sdk.app import BaseApp


def _retired_setup_command(name: str, invoke: Callable[[], object]) -> click.Command:
    @click.command(
        name,
        context_settings={"ignore_unknown_options": True, "allow_extra_args": True},
        help="Removed configurator; use env provision or setup SITE. See the environment setup guide.",
    )
    def retired():
        # Accept old arguments so even obsolete/missing paths yield migration guidance.
        try:
            invoke()
        except NotImplementedError as error:
            raise click.ClickException(str(error)) from None

    return retired


def add_to_env_setup_CLI(app: BaseApp) -> None:
    """Register active helpers and migration-only commands for retired ones."""
    shell = DEFAULT_SHELL_NAMES[os.name]

    @click.command()
    @click.option(
        "--docker-image",
        help=(
            "Name of the docker image to use to run DAMASK_grid; or the name of the "
            "image expected within the archive."
        ),
    )
    @click.option(
        "--docker-archive",
        help="Name of the docker archive to load the image from.",
    )
    @click.option(
        "--singularity-archive",
        help="Name of the docker archive to build a sif file from.",
    )
    @click.option(
        "--singularity-sif",
        help="Name of the singularity sif file to use.",
    )
    @click.option(
        "--docker-exe",
        default="docker",
        help="Docker executable file.",
    )
    @click.option(
        "--singularity-exe",
        default="singularity",
        help="Singularity executable file.",
    )
    def moose(
        docker_image: str | None,
        docker_archive: str | Path | None,
        singularity_archive: str | Path | None,
        singularity_sif: str | Path | None,
        docker_exe: str | Path,
        singularity_exe: str | Path,
    ):
        """Configure the MOOSE (proteus) environment."""
        env = env_configure_moose(
            shell,
            docker_image=docker_image,
            docker_archive=docker_archive,
            docker_exe=docker_exe,
            singularity_archive=singularity_archive,
            singularity_sif=singularity_sif,
            singularity_exe=singularity_exe,
        )
        app.save_env(env)

    app.env_setup_CLI.add_command(
        _retired_setup_command("dream3d", lambda: env_configure_dream3d(shell, ""))
    )
    app.env_setup_CLI.add_command(
        _retired_setup_command("matlab", lambda: env_configure_matlab(shell))
    )
    app.env_setup_CLI.add_command(
        _retired_setup_command("damask", lambda: env_configure_damask(shell))
    )
    app.env_setup_CLI.add_command(
        _retired_setup_command("python-all", lambda: env_configure_python_all(shell))
    )
    app.env_setup_CLI.add_command(moose)


add_to_env_setup_CLI(mf.app)

# Installed console scripts import matflow.cli:cli (see pyproject.toml).
cli = mf.app.cli

if __name__ == "__main__":
    cli()
