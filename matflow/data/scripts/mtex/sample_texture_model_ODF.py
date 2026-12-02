from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import mtex  # type: ignore[import-untyped]
import numpy as np

from matflow.data.scripts.mtex.sample_texture_utils import matflow_orientations, run_rng


_FIBRE_NAMES = ("alpha", "beta", "epsilon", "eta", "gamma", "rand", "tau")
_SPECIMEN_AXES = {"x": (1.0, 0.0, 0.0), "y": (0.0, 1.0, 0.0), "z": (0.0, 0.0, 1.0)}


def _halfwidth_kernel(component: Mapping[str, Any]) -> Any:
    try:
        halfwidth = float(component["halfwidth"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("ODF components require a numeric halfwidth.") from exc
    if not np.isfinite(halfwidth) or not 0 < halfwidth <= 180:
        raise ValueError("ODF component halfwidth must be finite and in (0, 180].")
    return mtex.SO3DeLaValleePoussinKernel(halfwidth=halfwidth * mtex.degree)


def _component_odf(
    component: Mapping[str, Any],
    crystal_frame: Any,
    specimen_frame: Any,
    rng: np.random.Generator,
) -> Any:
    component_type = component.get("type")
    if component_type == "uniform":
        return mtex.uniformODF(crystal_frame, specimen_frame)

    if component_type == "unimodal":
        if "modal_orientation_HKL" in component:
            if "modal_orientation_UVW" not in component:
                raise ValueError(
                    "modal_orientation_UVW is required with modal_orientation_HKL."
                )
            modal_orientation = mtex.orientation.byMiller(
                component["modal_orientation_HKL"],
                component["modal_orientation_UVW"],
                crystal_frame,
                specimen_frame,
            )
        elif "modal_orientation_euler" in component:
            angles = np.asarray(component["modal_orientation_euler"], dtype=float)
            if angles.shape != (3,) or not np.all(np.isfinite(angles)):
                raise ValueError(
                    "modal_orientation_euler must contain three finite angles."
                )
            angles *= mtex.degree
            modal_orientation = mtex.orientation.byEuler(
                angles[0], angles[1], angles[2], "Bunge", crystal_frame, specimen_frame
            )
        else:
            raise ValueError(
                "Unimodal ODF components require modal_orientation_HKL and "
                "modal_orientation_UVW, or modal_orientation_euler."
            )
        return mtex.unimodalODF(modal_orientation, kernel=_halfwidth_kernel(component))

    if component_type == "fibre":
        kernel = _halfwidth_kernel(component)
        if "mtexfibre" in component:
            fibre_name = component["mtexfibre"]
            if fibre_name == "fit":
                raise ValueError(
                    "mtexfibre 'fit' is not supported by the Python MTEX equivalent; "
                    "use the MATLAB implementation for this component."
                )
            if fibre_name not in _FIBRE_NAMES:
                raise ValueError(f"Unknown MTEX fibre component: {fibre_name!r}.")
            if fibre_name == "rand":
                fibre = mtex.fibre.rand(crystal_frame, specimen_frame, rng=rng)
            else:
                fibre = getattr(mtex.fibre, fibre_name)(crystal_frame, specimen_frame)
            return mtex.fibreODF(fibre, kernel=kernel)

        if "fibreCrystalDir" not in component or "fibreSpecimenDir" not in component:
            raise ValueError(
                "Fibre ODF components require mtexfibre, or both fibreCrystalDir "
                "and fibreSpecimenDir."
            )
        crystal_direction = mtex.Miller(*component["fibreCrystalDir"], crystal_frame)
        specimen_direction = str(component["fibreSpecimenDir"]).lower()
        if specimen_direction not in _SPECIMEN_AXES:
            raise ValueError("fibreSpecimenDir must be one of x, y or z.")
        return mtex.fibreODF(
            crystal_direction,
            mtex.vector3d(*_SPECIMEN_AXES[specimen_direction]),
            specimen_frame,
            kernel=kernel,
        )

    raise ValueError(f"Unknown ODF component type: {component_type!r}.")


def sample_texture_model_ODF(
    num_orientations: int,
    crystal_symmetry: str,
    specimen_symmetry: str,
    ODF_components: Sequence[Mapping[str, Any]],
) -> dict:
    """Build and sample an ODF from weighted unimodal, uniform and fibre components."""
    if (
        not isinstance(num_orientations, (int, np.integer))
        or isinstance(num_orientations, (bool, np.bool_))
        or num_orientations <= 0
    ):
        raise ValueError("num_orientations must be a positive integer.")
    if not ODF_components:
        raise ValueError("ODF_components must not be empty.")

    fractions = []
    for component in ODF_components:
        try:
            fraction = float(component["component_fraction"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(
                "Each ODF component requires a numeric component_fraction."
            ) from exc
        if not np.isfinite(fraction) or fraction < 0:
            raise ValueError("ODF component fractions must be finite and nonnegative.")
        fractions.append(fraction)
    if not np.isclose(sum(fractions), 1.0, rtol=0, atol=1e-8):
        raise ValueError("ODF component fractions must sum to 1.")

    rng = run_rng()
    crystal_frame = mtex.crystalFrame(crystal_symmetry)
    specimen_frame = mtex.specimenFrame(specimen_symmetry)
    odf = None
    for fraction, component in zip(fractions, ODF_components):
        component_odf = _component_odf(component, crystal_frame, specimen_frame, rng)
        weighted_odf = fraction * component_odf
        odf = weighted_odf if odf is None else odf + weighted_odf

    sampled = mtex.discreteSample(odf, num_orientations, rng=rng)
    return {"orientations": matflow_orientations(sampled)}
