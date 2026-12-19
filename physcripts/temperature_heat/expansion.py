"""Linear, area, and volume thermal expansion and thermal stress (ch. 1.3)."""

from ._validate import quantity
from .temperature import difference


def _delta_temperature(initial_temperature, final_temperature):
    return difference(final_temperature, initial_temperature)


def linear_change(length, linear_coefficient, initial_temperature, final_temperature):
    r"""Return $\Delta L = \alpha L \Delta T$ for small temperature changes."""
    length_value = quantity(length, "m", "length", nonnegative=True)
    alpha = quantity(
        linear_coefficient, "1/K", "linear_coefficient", nonnegative=True
    )
    delta = _delta_temperature(initial_temperature, final_temperature)
    return (length_value * alpha * delta).to("m")


def final_length(length, linear_coefficient, initial_temperature, final_temperature):
    r"""Return the length after a small temperature change."""
    initial = quantity(length, "m", "length", nonnegative=True)
    return (initial + linear_change(
        length, linear_coefficient, initial_temperature, final_temperature
    )).to("m")


def area_change(area, linear_coefficient, initial_temperature, final_temperature):
    r"""Return $\Delta A \approx 2\alpha A\Delta T$ using linear expansion alpha."""
    area_value = quantity(area, "m**2", "area", nonnegative=True)
    alpha = quantity(
        linear_coefficient, "1/K", "linear_coefficient", nonnegative=True
    )
    delta = _delta_temperature(initial_temperature, final_temperature)
    return (2 * area_value * alpha * delta).to("m**2")


def final_area(area, linear_coefficient, initial_temperature, final_temperature):
    r"""Return the area after a small temperature change."""
    initial = quantity(area, "m**2", "area", nonnegative=True)
    return (initial + area_change(
        area, linear_coefficient, initial_temperature, final_temperature
    )).to("m**2")


def volume_change(volume, volume_coefficient, initial_temperature, final_temperature):
    r"""Return $\Delta V = \beta V\Delta T$ using volume expansion beta."""
    volume_value = quantity(volume, "m**3", "volume", nonnegative=True)
    beta = quantity(
        volume_coefficient, "1/K", "volume_coefficient", nonnegative=True
    )
    delta = _delta_temperature(initial_temperature, final_temperature)
    return (volume_value * beta * delta).to("m**3")


def final_volume(volume, volume_coefficient, initial_temperature, final_temperature):
    r"""Return the volume after a small temperature change."""
    initial = quantity(volume, "m**3", "volume", nonnegative=True)
    return (initial + volume_change(
        volume, volume_coefficient, initial_temperature, final_temperature
    )).to("m**3")


def thermal_stress(
    young_modulus, linear_coefficient, initial_temperature, final_temperature
):
    r"""Return the magnitude of stress in a fully constrained rod or block.

    The free thermal strain is cancelled by elastic strain, so
    $|\sigma| = Y\alpha|\Delta T|$.
    r"""
    modulus = quantity(young_modulus, "Pa", "young_modulus", positive=True)
    alpha = quantity(
        linear_coefficient, "1/K", "linear_coefficient", nonnegative=True
    )
    delta = abs(_delta_temperature(initial_temperature, final_temperature))
    return (modulus * alpha * delta).to("Pa")


__all__ = [
    "linear_change",
    "final_length",
    "area_change",
    "final_area",
    "volume_change",
    "final_volume",
    "thermal_stress",
]
