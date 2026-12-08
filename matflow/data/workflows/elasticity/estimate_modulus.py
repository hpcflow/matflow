def estimate_modulus(demo_strain, demo_stress_mpa):
    if len(demo_strain) != len(demo_stress_mpa):
        raise ValueError("Strain and stress arrays must have the same length")
    denominator = sum(value**2 for value in demo_strain)
    if denominator == 0:
        raise ValueError("At least one strain must be nonzero")
    # Least-squares line through the origin: slope in MPa, converted to GPa.
    slope_mpa = (
        sum(strain * stress for strain, stress in zip(demo_strain, demo_stress_mpa))
        / denominator
    )
    modulus_gpa = slope_mpa / 1000.0
    print(f"Estimated Young's modulus: {modulus_gpa} GPa")
    return {"demo_fitted_modulus_gpa": modulus_gpa}
