"""Specific heat, heat transfer, and calorimetry (ch. 1.4)."""

from ..errors import InconsistentDataError
from ._validate import quantity, sequence
from .temperature import difference, from_kelvin, to_kelvin


def for_temperature_change(mass, specific_heat, initial_temperature, final_temperature):
    r"""Return $Q = mc(T_f-T_i)$, with a negative value for cooling."""
    m = quantity(mass, "kg", "mass", positive=True)
    c = quantity(specific_heat, "J/(kg*K)", "specific_heat", positive=True)
    delta = difference(final_temperature, initial_temperature)
    return (m * c * delta).to("J")


def temperature_change_from_heat(mass, specific_heat, heat):
    r"""Return the signed temperature change $\Delta T=Q/(mc)$ in kelvin."""
    m = quantity(mass, "kg", "mass", positive=True)
    c = quantity(specific_heat, "J/(kg*K)", "specific_heat", positive=True)
    q_heat = quantity(heat, "J", "heat")
    return (q_heat / (m * c)).to("K")


def final_temperature_from_heat(mass, specific_heat, initial_temperature, heat):
    r"""Return the final absolute temperature after a signed heat input."""
    initial = to_kelvin(initial_temperature)
    delta = temperature_change_from_heat(mass, specific_heat, heat)
    return from_kelvin(initial + delta)


def time_for_temperature_change(
    mass, specific_heat, initial_temperature, final_temperature, power
):
    r"""Return the time needed to transfer the required heat at constant power.

    The returned duration is positive for either heating or cooling.
    r"""
    q_heat = for_temperature_change(
        mass, specific_heat, initial_temperature, final_temperature
    )
    p = quantity(power, "W", "power", positive=True)
    return (abs(q_heat) / p).to("second")


def equilibrium_temperature(masses, specific_heats, initial_temperatures):
    r"""Return the final temperature of an isolated calorimeter without phase change.

    Each object is described by its mass, specific heat, and initial absolute
    temperature. Heat capacities $mc$ weight the initial kelvin temperatures.
    r"""
    mass_values = sequence(masses, "masses")
    heat_values = sequence(specific_heats, "specific_heats")
    temperature_values = sequence(initial_temperatures, "initial_temperatures")
    if not (len(mass_values) == len(heat_values) == len(temperature_values)):
        raise InconsistentDataError(
            "masses, specific_heats, and initial_temperatures must have the same length"
        )

    total_capacity = None
    weighted_temperature = None
    for index, (mass, specific_heat, initial_temperature) in enumerate(
        zip(mass_values, heat_values, temperature_values)
    ):
        m = quantity(mass, "kg", f"masses[{index}]", positive=True)
        c = quantity(
            specific_heat, "J/(kg*K)", f"specific_heats[{index}]", positive=True
        )
        initial = to_kelvin(initial_temperature)
        capacity = m * c
        contribution = capacity * initial
        total_capacity = capacity if total_capacity is None else total_capacity + capacity
        weighted_temperature = (
            contribution
            if weighted_temperature is None
            else weighted_temperature + contribution
        )

    return from_kelvin(weighted_temperature / total_capacity)


__all__ = [
    "for_temperature_change",
    "temperature_change_from_heat",
    "final_temperature_from_heat",
    "time_for_temperature_change",
    "equilibrium_temperature",
]
