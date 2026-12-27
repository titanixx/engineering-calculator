"""Basic mechanical engineering calculations, using SI units."""

import math


def stress(force, area):
    """Normal stress in Pa, from force in N and area in m²."""
    if area <= 0:
        raise ValueError("Area must be positive.")
    return force / area


def strain(change_in_length, original_length):
    """Engineering strain (dimensionless), using lengths in the same units."""
    if original_length <= 0:
        raise ValueError("Original length must be positive.")
    return change_in_length / original_length


def heat_conduction(conductivity, area, temperature_difference, thickness):
    """Steady one-dimensional conduction in W through a flat wall."""
    if conductivity <= 0 or area <= 0 or thickness <= 0:
        raise ValueError("Conductivity, area and thickness must be positive.")
    return conductivity * area * temperature_difference / thickness


def rotational_power(torque, rpm):
    """Shaft power in W, from torque in N·m and speed in rpm."""
    return torque * 2 * math.pi * rpm / 60


if __name__ == "__main__":
    print("Engineering Calculator — sample calculations")
    print(f"Normal stress: {stress(1000, 0.0001) / 1e6:.2f} MPa")
    print(f"Engineering strain: {strain(0.002, 1):.4f}")
    print(f"Heat conduction: {heat_conduction(0.5, 2, 20, 0.1):.2f} W")
    print(f"Shaft power: {rotational_power(10, 600):.2f} W")
