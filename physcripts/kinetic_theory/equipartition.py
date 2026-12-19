"""Heat capacities and internal energy from equipartition (ch. 2.3)."""

from __future__ import annotations

import sympy as sp

from .._solver import solve_system
from .._validate import quantity
from ..errors import PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..temperature_heat.temperature import difference
from ..units import Q_
from ._validate import absolute_temperature, degrees_of_freedom as validate_degrees_of_freedom
from .constants import GAS_CONSTANT

_R = float(GAS_CONSTANT.to("J/(mol*K)").magnitude)

_ENERGY_UNITS = {
    "amount": "mol",
    "temperature": "K",
    "degrees_of_freedom": "1",
    "internal_energy": "J",
}
_ENERGY_NAMES = ("amount", "temperature", "degrees_of_freedom", "internal_energy")


def heat_capacities(degrees_of_freedom):
    r"""Return molar $C_V$, molar $C_P$, and $\gamma=(f+2)/f$.

    ``degrees_of_freedom`` is the number of active quadratic degrees of
    freedom: normally 3 for a monatomic gas and 5 for a diatomic gas with
    rotation active but vibration inactive.
    """
    f = validate_degrees_of_freedom(degrees_of_freedom)
    cv = (f * GAS_CONSTANT / 2).to("J/(mol*K)")
    cp = (cv + GAS_CONSTANT).to("J/(mol*K)")
    gamma = (cp / cv).to_base_units()
    return ResultTable(
        {
            "molar_heat_capacity_cv": cv,
            "molar_heat_capacity_cp": cp,
            "heat_capacity_ratio": gamma,
        }
    )


def _energy_equations(s):
    return [
        sp.Eq(
            s["internal_energy"]
            / (
                sp.Rational(1, 2)
                * s["amount"]
                * s["degrees_of_freedom"]
                * _R
                * s["temperature"]
            ),
            1,
        )
    ]


def _energy_table(values):
    result = ResultTable()
    for name in _ENERGY_NAMES:
        if name in values:
            result[name] = Q_(values[name], _ENERGY_UNITS[name])
    return result


def energy_state(
    amount=None,
    temperature=None,
    degrees_of_freedom=None,
    internal_energy=None,
):
    r"""Solve $U=\tfrac12nfRT$ from a sufficient subset of its variables.

    The returned table contains amount, absolute temperature, active degrees
    of freedom, and internal energy.  Extra contradictory values are checked.
    """
    supplied = {
        name: value
        for name, value in {
            "amount": amount,
            "temperature": absolute_temperature(temperature) if temperature is not None else None,
            "degrees_of_freedom": degrees_of_freedom,
            "internal_energy": internal_energy,
        }.items()
        if value is not None
    }
    if "degrees_of_freedom" in supplied:
        supplied["degrees_of_freedom"] = validate_degrees_of_freedom(
            supplied["degrees_of_freedom"]
        )
    solutions = solve_system(
        _energy_equations,
        _ENERGY_NAMES,
        supplied,
        units=_ENERGY_UNITS,
        dimensionless={"degrees_of_freedom"},
        positive=set(_ENERGY_NAMES),
        requirements=[
            "amount + temperature + degrees_of_freedom, or any other "
            "independent combination that determines all four variables"
        ],
        propagate_only=True,
    )
    tables = [_energy_table(values) for values in solutions]
    return tables[0] if len(tables) == 1 else tables


def _adapter_value(result, name):
    if isinstance(result, list):
        raise PhyscriptsError(f"expected one {name}, got multiple solutions")
    return result[name]


def internal_energy(amount, temperature, degrees_of_freedom):
    r"""Return internal energy $U=\tfrac12nfRT$ in joules."""
    return _adapter_value(
        energy_state(
            amount=amount, temperature=temperature, degrees_of_freedom=degrees_of_freedom
        ),
        "internal_energy",
    )


def temperature_from_internal_energy(internal_energy, amount, degrees_of_freedom):
    """Return absolute temperature from internal energy, amount, and $f$."""
    return _adapter_value(
        energy_state(
            internal_energy=internal_energy,
            amount=amount,
            degrees_of_freedom=degrees_of_freedom,
        ),
        "temperature",
    )


def heat_for_temperature_change(
    amount, degrees_of_freedom, initial_temperature, final_temperature
):
    """Return signed heat $Q=nC_V\\Delta T$ for a fixed amount of gas."""
    amount_value = quantity(amount, "mol", "amount", positive=True)
    capacities = heat_capacities(degrees_of_freedom)
    delta = difference(final_temperature, initial_temperature)
    return (amount_value * capacities.molar_heat_capacity_cv * delta).to("J")


def temperature_change_from_heat(amount, degrees_of_freedom, heat):
    r"""Return signed temperature change $\Delta T=Q/(nC_V)$ in kelvin."""
    amount_value = quantity(amount, "mol", "amount", positive=True)
    heat_value = quantity(heat, "J", "heat")
    capacities = heat_capacities(degrees_of_freedom)
    return (heat_value / (amount_value * capacities.molar_heat_capacity_cv)).to("K")


def final_temperature_from_heat(
    amount, degrees_of_freedom, initial_temperature, heat
):
    """Return final absolute temperature after signed heat input at fixed volume."""
    initial = absolute_temperature(initial_temperature, "initial_temperature")
    delta = temperature_change_from_heat(amount, degrees_of_freedom, heat)
    final = (initial + delta).to("K")
    if final.magnitude <= 0:
        raise UnreachableError("the heat input would cool the gas below absolute zero")
    return final


def specific_heat_cv(degrees_of_freedom, molar_mass):
    """Return specific heat at constant volume, $c_V=C_{V,m}/M$."""
    capacities = heat_capacities(degrees_of_freedom)
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    return (capacities.molar_heat_capacity_cv / molar).to("J/(kg*K)")


def solid_specific_heat(molar_mass):
    """Return the Dulong–Petit solid specific heat estimate $3R/M$."""
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    return (3 * GAS_CONSTANT / molar).to("J/(kg*K)")


__all__ = [
    "energy_state",
    "final_temperature_from_heat",
    "heat_capacities",
    "heat_for_temperature_change",
    "internal_energy",
    "solid_specific_heat",
    "specific_heat_cv",
    "temperature_change_from_heat",
    "temperature_from_internal_energy",
]
