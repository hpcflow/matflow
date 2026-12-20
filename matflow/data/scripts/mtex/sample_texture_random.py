from __future__ import annotations

import numpy as np

import mtex  # type: ignore[import-untyped]

from matflow.data.scripts.mtex.sample_texture_utils import matflow_orientations, run_rng


def sample_texture_random(
    crystal_symmetry: str,
    specimen_symmetry: str,
    num_orientations: int,
) -> dict:
    """Sample orientations from a density estimated from random orientations."""
    if (
        not isinstance(num_orientations, (int, np.integer))
        or isinstance(num_orientations, (bool, np.bool_))
        or num_orientations <= 0
    ):
        raise ValueError("num_orientations must be a positive integer.")

    rng = run_rng()
    crystal_frame = mtex.crystalFrame(crystal_symmetry)
    specimen_frame = mtex.specimenFrame(specimen_symmetry)
    random_orientations = mtex.orientation.rand(
        num_orientations, crystal_frame, specimen_frame, rng=rng
    )
    density = mtex.calcDensity(random_orientations)
    sampled = mtex.discreteSample(density, num_orientations, rng=rng)
    return {"orientations": matflow_orientations(sampled)}
