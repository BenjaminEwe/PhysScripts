"""Conduction, convection, and radiation (ch. 1.6)."""

from ..errors import InconsistentDataError, PhyscriptsError
from . import constants
from ._validate import dimensionless, quantity, sequence
from .temperature import difference, state


def _conduction_delta(hot_temperature, cold_temperature):
    delta = difference(hot_temperature, cold_temperature)
    if delta.magnitude < 0:
        raise InconsistentDataError(
            "hot_temperature must be at least cold_temperature"
        )
    return delta


def conduction_power(
    thermal_conductivity, area, thickness, hot_temperature, cold_temperature
):
    r"""Return conductive power $P=kA(T_h-T_c)/d$ through a slab."""
    k = quantity(
        thermal_conductivity, "W/(m*K)", "thermal_conductivity", positive=True
    )
    area_value = quantity(area, "m**2", "area", positive=True)
    thickness_value = quantity(thickness, "m", "thickness", positive=True)
    delta = _conduction_delta(hot_temperature, cold_temperature)
    return (k * area_value * delta / thickness_value).to("W")


def conduction_heat(
    thermal_conductivity,
    area,
    thickness,
    hot_temperature,
    cold_temperature,
    elapsed_time,
):
    r"""Return energy conducted through a slab during ``elapsed_time``."""
    power = conduction_power(
        thermal_conductivity,
        area,
        thickness,
        hot_temperature,
        cold_temperature,
    )
    time = quantity(elapsed_time, "second", "elapsed_time", positive=True)
    return (power * time).to("J")


def composite_conduction_power(
    thermal_conductivities, thicknesses, area, hot_temperature, cold_temperature
):
    r"""Return power through layers in series with a common cross-sectional area.

    The thermal resistances $d_i/k_i$ add, so
    $P=A(T_h-T_c)/\sum_i(d_i/k_i)$.
    r"""
    conductivities = sequence(thermal_conductivities, "thermal_conductivities")
    layer_thicknesses = sequence(thicknesses, "thicknesses")
    if len(conductivities) != len(layer_thicknesses):
        raise InconsistentDataError(
            "thermal_conductivities and thicknesses must have the same length"
        )
    area_value = quantity(area, "m**2", "area", positive=True)
    delta = _conduction_delta(hot_temperature, cold_temperature)

    resistance = None
    for index, (conductivity, thickness) in enumerate(
        zip(conductivities, layer_thicknesses)
    ):
        k = quantity(
            conductivity, "W/(m*K)", f"thermal_conductivities[{index}]", positive=True
        )
        d = quantity(thickness, "m", f"thicknesses[{index}]", positive=True)
        layer_resistance = d / k
        resistance = (
            layer_resistance if resistance is None else resistance + layer_resistance
        )
    return (area_value * delta / resistance).to("W")


def composite_conduction_heat(
    thermal_conductivities,
    thicknesses,
    area,
    hot_temperature,
    cold_temperature,
    elapsed_time,
):
    r"""Return energy conducted through layered slabs during ``elapsed_time``."""
    power = composite_conduction_power(
        thermal_conductivities,
        thicknesses,
        area,
        hot_temperature,
        cold_temperature,
    )
    time = quantity(elapsed_time, "second", "elapsed_time", positive=True)
    return (power * time).to("J")


def convection_power(
    heat_transfer_coefficient, area, surface_temperature, fluid_temperature
):
    r"""Return signed convective power $P=hA(T_s-T_f)$.

    Positive power flows from the surface to the fluid; a negative value means
    the fluid is warmer than the surface.
    r"""
    h = quantity(
        heat_transfer_coefficient,
        "W/(m**2*K)",
        "heat_transfer_coefficient",
        nonnegative=True,
    )
    area_value = quantity(area, "m**2", "area", positive=True)
    delta = difference(surface_temperature, fluid_temperature)
    return (h * area_value * delta).to("W")


def radiation_power(emissivity, area, surface_temperature, surroundings_temperature):
    r"""Return signed net radiative power from a surface to its surroundings.

    The Stefan-Boltzmann law gives $P=e\sigma A(T_s^4-T_\mathrm{sur}^4)$;
    temperatures must be absolute. Positive power flows to the surroundings.
    r"""
    e = dimensionless(emissivity, "emissivity", nonnegative=True)
    if e > 1:
        raise PhyscriptsError("emissivity must be between 0 and 1")
    area_value = quantity(area, "m**2", "area", positive=True)
    surface = state(surface_temperature).kelvin
    surroundings = state(surroundings_temperature).kelvin
    return (
        e * constants.STEFAN_BOLTZMANN * area_value * (surface**4 - surroundings**4)
    ).to("W")


__all__ = [
    "conduction_power",
    "conduction_heat",
    "composite_conduction_power",
    "composite_conduction_heat",
    "convection_power",
    "radiation_power",
]
