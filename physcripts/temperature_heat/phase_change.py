"""Latent heat and freezing time (ch. 1.5)."""

from ..errors import UnreachableError
from ._validate import dimensionless, quantity
from .heat import for_temperature_change
from .temperature import state


def for_phase_change(mass, latent_heat):
    """Return $Q=mL$ for melting, freezing, evaporation, or condensation.

    ``latent_heat`` is a positive magnitude in J/kg; the sign of the heat
    transfer depends on whether the phase change absorbs or releases heat.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    latent = quantity(latent_heat, "J/kg", "latent_heat", positive=True)
    return (m * latent).to("J")


def mass_for_phase_change(heat, latent_heat):
    """Return the mass participating in a phase change for a heat magnitude."""
    q_heat = quantity(heat, "J", "heat", nonnegative=True)
    latent = quantity(latent_heat, "J/kg", "latent_heat", positive=True)
    return (q_heat / latent).to("kg")


def time_to_freeze(
    mass,
    specific_heat,
    latent_heat_fusion,
    initial_temperature,
    freezing_temperature,
    power,
    cop,
):
    """Return the time to cool a liquid to its freezing point and freeze it.

    The refrigerator removes heat at ``cop * power``. The initial temperature
    must not be below the freezing point; otherwise the requested process is
    not the stated cooling-and-freezing process.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    c = quantity(specific_heat, "J/(kg*K)", "specific_heat", positive=True)
    latent = quantity(
        latent_heat_fusion, "J/kg", "latent_heat_fusion", positive=True
    )
    initial = state(initial_temperature).kelvin
    freezing = state(freezing_temperature).kelvin
    if initial.magnitude < freezing.magnitude:
        raise UnreachableError(
            "the initial temperature is below the freezing point; "
            "the liquid is already below the stated freezing process"
        )
    p = quantity(power, "W", "power", positive=True)
    coefficient = dimensionless(cop, "cop", positive=True)

    cooling_heat = for_temperature_change(m, c, initial, freezing)
    required_heat = abs(cooling_heat) + for_phase_change(m, latent)
    return (required_heat / (p * coefficient)).to("second")


__all__ = ["for_phase_change", "mass_for_phase_change", "time_to_freeze"]
