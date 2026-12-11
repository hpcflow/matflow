from __future__ import annotations

import os
from typing import Any

import mtex  # type: ignore[import-untyped]
import numpy as np


def run_rng() -> np.random.Generator:
    if num_threads := os.environ.get("MATFLOW_RUN_NUM_THREADS"):
        mtex.setMTEXpref("threads", int(num_threads))
    return np.random.default_rng(int(os.environ["MATFLOW_RUN_RANDOM_SEED"]))


def matflow_orientations(sampled: Any) -> dict[str, Any]:
    data = np.array(sampled.data, dtype=float, copy=True).reshape(sampled.size, 4)
    data[:, 1:] *= -1

    alignment = sampled.CS.alignment()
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
        "data": data,
        "representation": {"type": "quaternion", "quat_order": "scalar_vector"},
        "unit_cell_alignment": unit_cell_alignment,
    }
