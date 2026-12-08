def elastic_response(demo_youngs_modulus_gpa, demo_strain_max, demo_count):
    if demo_count < 2 or demo_strain_max <= 0 or demo_youngs_modulus_gpa <= 0:
        raise ValueError("Use at least two points and positive modulus and strain")
    strain = [demo_strain_max * i / (demo_count - 1) for i in range(demo_count)]
    stress = [1000.0 * demo_youngs_modulus_gpa * value for value in strain]
    return {"demo_strain": strain, "demo_stress_mpa": stress}
