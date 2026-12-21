import h5py
import numpy as np
from damask import GeomGrid, Rotation, util
from damask_parse.utils import validate_volume_element


def generate_volume_element_from_dream_3D_file(
    dream_3D_hdf5_file_path: str,
    homog_label: str,
    dream_3D_feature_data_group: str,
) -> dict:
    """Make a volume element from a segmented DREAM3D file.

    Each grain (DREAM3D feature) becomes one material. DREAM3D numbers features from one
    (feature zero is a placeholder), so the grains present in the map are renumbered from
    zero. Orientations are converted from the grain-wise Euler angles in the same way as
    `damask.ConfigMaterial.load_DREAM3D`, and phase names are read from the file's
    ensemble data.
    """
    grid = GeomGrid.load_DREAM3D(dream_3D_hdf5_file_path, feature_IDs="FeatureIds")
    feature_IDs = grid.material  # shape (x, y, z)

    with h5py.File(dream_3D_hdf5_file_path, mode="r") as fh:
        version = fh.attrs["FileVersion"].decode()
        base = util.DREAM3D_base_group(fh, version)
        features = fh[f"{base}/{dream_3D_feature_data_group}"]
        eulers = features["EulerAngles"][()]
        feature_phase = features["Phases"][()].reshape(-1)
        ensemble = fh[f"{base}/CellEnsembleData"]
        for name in ("PhaseName", "MaterialName"):
            if name in ensemble:
                phase_names = [
                    i.decode() if isinstance(i, bytes) else str(i)
                    for i in np.asarray(ensemble[name][()]).reshape(-1)
                ]
                break
        else:
            phase_names = None

    grain_IDs = np.unique(feature_IDs)
    if grain_IDs[0] == 0:
        raise ValueError(
            "Some cells belong to DREAM3D feature 0 (no grain); assign them to grains "
            "before making a volume element."
        )
    element_material_idx = np.searchsorted(grain_IDs, feature_IDs).astype(np.int64)

    quats = Rotation.from_Euler_angles(eulers[grain_IDs]).as_quaternion()
    grain_phases = feature_phase[grain_IDs]
    if phase_names is None:
        phase_labels = [f"phase_{i}" for i in grain_phases]
    else:
        phase_labels = [phase_names[i] for i in grain_phases]

    num_grains = grain_IDs.size
    volume_element = {
        "grid_size": grid.cells,
        "size": grid.size,
        "origin": grid.origin,
        "element_material_idx": element_material_idx,
        "constituent_material_idx": np.arange(num_grains),
        "constituent_material_fraction": np.ones(num_grains),
        "constituent_phase_label": np.array(phase_labels),
        "constituent_orientation_idx": np.arange(num_grains),
        "material_homog": np.array([homog_label] * num_grains),
        "orientations": {
            "type": "quat",
            "quaternions": quats,
            "quat_component_ordering": "scalar-vector",
            "unit_cell_alignment": {"x": "a", "z": "c"},
            "P": -1,
        },
    }
    volume_element = validate_volume_element(volume_element)
    return {"volume_element": volume_element}
