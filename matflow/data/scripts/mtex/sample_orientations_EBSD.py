from __future__ import annotations

import os
from pathlib import Path

import mtex  # type: ignore[import-untyped]
import numpy as np

from matflow.data.scripts.mtex.sample_texture_EBSD import EBSDRotation


def sample_orientations_EBSD(
    specimen_symmetry: str,
    EBSD_phase: str,
    num_orientations: int,
    EBSD_reference_frame_transformation: str | None = "euler_to_spatial",
    EBSD_rotation: EBSDRotation | None = None,
    CTF_file_path: str | Path | None = None,
    CRC_file_path: str | Path | None = None,
) -> dict:
    """Randomly select orientations from a CTF or CRC file without replacement."""
    if (CTF_file_path is None) == (CRC_file_path is None):
        raise ValueError("Specify exactly one of CTF_file_path and CRC_file_path.")
    if (
        not isinstance(num_orientations, (int, np.integer))
        or isinstance(num_orientations, (bool, np.bool_))
        or num_orientations <= 0
    ):
        raise ValueError("num_orientations must be a positive integer.")

    transform = EBSD_reference_frame_transformation
    if transform in ("euler_to_spatial", "convertEuler2SpatialReferenceFrame"):
        correction = None
    elif transform in (
        None,
        "",
        "spatial_to_euler",
        "convertSpatial2EulerReferenceFrame",
    ):
        correction = mtex.rotation.id
    else:
        raise ValueError(f"Unknown EBSD reference frame transformation: {transform!r}")

    file_path = CTF_file_path if CTF_file_path is not None else CRC_file_path
    ebsd = mtex.loadEBSD(
        file_path,
        interface="ctf" if CTF_file_path is not None else "crc",
        grid=False,
        eulerCorrection=correction,
    )
    if EBSD_rotation is not None:
        angles = np.asarray(EBSD_rotation["euler_angles_deg"], dtype=float)
        if angles.shape != (3,) or not np.all(np.isfinite(angles)):
            raise ValueError(
                "EBSD_rotation.euler_angles_deg must contain three finite angles."
            )
        if EBSD_rotation.get("keep_XY", False) and EBSD_rotation.get(
            "keep_euler", False
        ):
            raise ValueError("EBSD_rotation cannot set both keep_XY and keep_euler.")
        rotation = mtex.rotation.byEuler(*(angles * mtex.degree))
        ebsd = ebsd.rotate(
            rotation,
            keepXY=EBSD_rotation.get("keep_XY", False),
            keepEuler=EBSD_rotation.get("keep_euler", False),
        )

    source = ebsd[EBSD_phase].orientations
    if source.size == 0 or not np.all(np.isfinite(source.data)):
        raise ValueError(f"Phase {EBSD_phase!r} has no finite indexed orientations.")
    if num_orientations > source.size:
        raise ValueError(
            f"Cannot sample {num_orientations} orientations from a phase "
            f"containing only {source.size}."
        )
    source.SS = mtex.specimenFrame(specimen_symmetry)

    if num_threads := os.environ.get("MATFLOW_RUN_NUM_THREADS"):
        mtex.setMTEXpref("threads", int(num_threads))

    rng = np.random.default_rng(int(os.environ["MATFLOW_RUN_RANDOM_SEED"]))
    indices = rng.choice(source.size, size=num_orientations, replace=False)
    data = np.array(source.data, dtype=float, copy=True).reshape(source.size, 4)
    data = data[indices]
    # MTEX maps crystal to specimen; MatFlow stores the inverse quaternion.
    data[:, 1:] *= -1

    alignment = source.CS.alignment()
    if not alignment:
        unit_cell_alignment = {"x": "a", "y": "b", "z": "c"}
    else:
        unit_cell_alignment = {
            axis.lower(): direction.replace("*", "_star")
            for axis, direction in (item.split("||") for item in alignment)
        }
        if set(unit_cell_alignment) != {"x", "y", "z"}:
            raise ValueError(
                f"The crystal frame alignment cannot be represented by MatFlow: {alignment}"
            )

    return {
        "orientations": {
            "data": data,
            "representation": {"type": "quaternion", "quat_order": "scalar_vector"},
            "unit_cell_alignment": unit_cell_alignment,
        }
    }
