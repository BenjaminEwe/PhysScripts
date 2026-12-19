"""Pressure, temperature, RMS speed, and collision relations (ch. 2.2)."""

from __future__ import annotations

import math

import sympy as sp

from .._solver import solve_system
from .._validate import quantity, sequence
from ..errors import PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_
from ._validate import (
    absolute_temperature,
    dimensionless_fraction,
    resolve_molecular_mass,
)
from .constants import BOLTZMANN_CONSTANT

_KB = float(BOLTZMANN_CONSTANT.to("J/K").magnitude)

_SPEED_UNITS = {
    "temperature": "K",
    "molecular_mass": "kg",
    "rms_speed": "m/s",
    "average_kinetic_energy": "J",
}
_SPEED_NAMES = ("temperature", "molecular_mass", "rms_speed", "average_kinetic_energy")


def _speed_equations(s):
    # Normalize by the two energy scales; molecular energies are around 1e-21 J,
    # which would otherwise make absolute residual checks meaningless.
    return [
        sp.Eq(
            s["average_kinetic_energy"]
            / (sp.Rational(1, 2) * s["molecular_mass"] * s["rms_speed"] ** 2),
            1,
        ),
        sp.Eq(
            s["average_kinetic_energy"]
            / (sp.Rational(3, 2) * _KB * s["temperature"]),
            1,
        ),
    ]


def _speed_table(values):
    return ResultTable(
        {name: Q_(values[name], _SPEED_UNITS[name]) for name in _SPEED_NAMES if name in values}
    )


def _one_or_many(tables):
    return tables[0] if len(tables) == 1 else tables


def speed_state(
    temperature=None,
    molecular_mass=None,
    molar_mass=None,
    rms_speed=None,
    average_kinetic_energy=None,
):
    r"""Solve the molecular energy/speed relations from partial state data.

    The relations are $\bar K=\tfrac12mv_{\rm rms}^2=\tfrac32k_BT$.
    Supply either ``molecular_mass`` or ``molar_mass`` (or both, consistently).
    The returned table contains temperature, molecular mass, RMS speed, and
    average kinetic energy in SI units.
    """
    mass = resolve_molecular_mass(molecular_mass, molar_mass)
    supplied = {
        "molecular_mass": mass,
        "temperature": absolute_temperature(temperature) if temperature is not None else None,
        "rms_speed": rms_speed,
        "average_kinetic_energy": average_kinetic_energy,
    }
    supplied = {name: value for name, value in supplied.items() if value is not None}
    solutions = solve_system(
        _speed_equations,
        _SPEED_NAMES,
        supplied,
        units=_SPEED_UNITS,
        positive=set(_SPEED_NAMES),
        requirements=[
            "temperature + molecular_mass/molar_mass, rms_speed + mass, or "
            "average_kinetic_energy + mass"
        ],
        propagate_only=True,
    )
    return _one_or_many([_speed_table(values) for values in solutions])


def _adapter_value(result, name):
    if isinstance(result, list):
        raise PhyscriptsError(f"expected one {name}, got multiple solutions")
    return result[name]


def rms_speed(temperature, molecular_mass=None, molar_mass=None):
    r"""Return $v_{\rm rms}=\sqrt{3k_BT/m}=\sqrt{3RT/M}$."""
    return _adapter_value(
        speed_state(
            temperature=temperature,
            molecular_mass=molecular_mass,
            molar_mass=molar_mass,
        ),
        "rms_speed",
    )


def temperature_from_rms_speed(rms_speed, molecular_mass=None, molar_mass=None):
    """Return absolute temperature from RMS speed and molecular/molar mass."""
    return _adapter_value(
        speed_state(
            rms_speed=rms_speed,
            molecular_mass=molecular_mass,
            molar_mass=molar_mass,
        ),
        "temperature",
    )


def average_kinetic_energy(temperature):
    r"""Return average translational kinetic energy per molecule, $\tfrac32k_BT$."""
    temperature_value = absolute_temperature(temperature)
    return (1.5 * BOLTZMANN_CONSTANT * temperature_value).to("J")


def number_density(pressure, temperature):
    r"""Return molecular number density $N/V=p/(k_BT)$ in $\mathrm{m^{-3}}$."""
    pressure_value = quantity(pressure, "Pa", "pressure", positive=True)
    temperature_value = absolute_temperature(temperature)
    return (pressure_value / (BOLTZMANN_CONSTANT * temperature_value)).to("1/m**3")


def pressure_from_rms_speed(number_density, molecular_mass, rms_speed):
    r"""Return $p=(N/V)mv_{\rm rms}^2/3$ in pascals."""
    density = quantity(number_density, "1/m**3", "number_density", positive=True)
    mass = quantity(molecular_mass, "kg", "molecular_mass", positive=True)
    speed = quantity(rms_speed, "m/s", "rms_speed", positive=True)
    return (density * mass * speed**2 / 3).to("Pa")


def partial_pressure(total_pressure, mole_fraction):
    """Return a component pressure $p_i=x_i p_{\rm total}$."""
    total = quantity(total_pressure, "Pa", "total_pressure", positive=True)
    fraction = dimensionless_fraction(mole_fraction, "mole_fraction", unit_interval=True)
    return (total * fraction).to("Pa")


def mole_fraction(partial_pressure, total_pressure):
    """Return a component mole fraction $x_i=p_i/p_{\rm total}$."""
    partial = quantity(partial_pressure, "Pa", "partial_pressure", nonnegative=True)
    total = quantity(total_pressure, "Pa", "total_pressure", positive=True)
    if partial > total:
        raise UnreachableError("partial_pressure cannot exceed total_pressure")
    return (partial / total).to_base_units()


def total_pressure(partial_pressures):
    """Return total pressure by Dalton's sum of component pressures."""
    values = sequence(partial_pressures, "partial_pressures")
    total = Q_(0.0, "Pa")
    for index, value in enumerate(values):
        total = total + quantity(value, "Pa", f"partial_pressures[{index}]", nonnegative=True)
    return total.to("Pa")


def relative_humidity(dew_point_saturation_pressure, air_saturation_pressure):
    """Return relative humidity as a dimensionless fraction."""
    dew = quantity(
        dew_point_saturation_pressure,
        "Pa",
        "dew_point_saturation_pressure",
        nonnegative=True,
    )
    air = quantity(
        air_saturation_pressure, "Pa", "air_saturation_pressure", positive=True
    )
    return (dew / air).to_base_units()


def mean_free_path(number_density, molecular_radius):
    r"""Return $\lambda=1/[4\sqrt2\pi(N/V)r^2]$ for hard-sphere molecules."""
    density = quantity(number_density, "1/m**3", "number_density", positive=True)
    radius = quantity(molecular_radius, "m", "molecular_radius", positive=True)
    value = 1.0 / (4.0 * math.sqrt(2.0) * math.pi * density * radius**2)
    return value.to("m")


def mean_free_path_from_pressure(pressure, temperature, molecular_radius):
    """Return mean free path using the ideal-gas number density."""
    density = number_density(pressure, temperature)
    return mean_free_path(density, molecular_radius)


def mean_free_time(mean_free_path, rms_speed):
    r"""Return the mean time between collisions, $\tau=\lambda/v_{\rm rms}$."""
    path = quantity(mean_free_path, "m", "mean_free_path", positive=True)
    speed = quantity(rms_speed, "m/s", "rms_speed", positive=True)
    return (path / speed).to("s")


__all__ = [
    "average_kinetic_energy",
    "mean_free_path",
    "mean_free_path_from_pressure",
    "mean_free_time",
    "mole_fraction",
    "number_density",
    "partial_pressure",
    "pressure_from_rms_speed",
    "relative_humidity",
    "rms_speed",
    "speed_state",
    "temperature_from_rms_speed",
    "total_pressure",
]
