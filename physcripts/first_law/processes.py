"""Thermodynamic processes for ideal gases (ch. 3.4).

Covers isobaric, isochoric, isothermal, and adiabatic processes,
including the work, heat, and internal energy changes for each.
"""

from __future__ import annotations

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from ..kinetic_theory.constants import GAS_CONSTANT
from ..kinetic_theory.equipartition import heat_capacities
from ._validate import quantity
from . import work as work_module

_R = float(GAS_CONSTANT.to("J/(mol*K)").magnitude)


def isobaric_process(pressure, initial_volume, final_volume, amount, degrees_of_freedom):
    r"""Analyze an isobaric (constant pressure) process.

    Returns a table with work, heat, and internal energy change.
    - Work: $W = P\Delta V$
    - Heat: $Q = nC_P\Delta T$
    - Internal energy change: $\Delta U = nC_V\Delta T$
    """
    p = quantity(pressure, "Pa", "pressure", positive=True)
    vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
    vf = quantity(final_volume, "m**3", "final_volume", positive=True)
    n = quantity(amount, "mol", "amount", positive=True)

    w = work_module.constant_pressure_work(p, vi, vf)

    # For ideal gas: T = PV/(nR)
    # ΔT = P(Vf - Vi)/(nR)
    delta_t = (p * (vf - vi) / (n * GAS_CONSTANT)).to("K")

    capacities = heat_capacities(degrees_of_freedom)
    cv = capacities.molar_heat_capacity_cv
    cp = capacities.molar_heat_capacity_cp

    delta_u = (n * cv * delta_t).to("J")
    q_heat = (n * cp * delta_t).to("J")

    return ResultTable({
        "work": w,
        "heat": q_heat,
        "internal_energy_change": delta_u,
        "temperature_change": delta_t,
    })


def isochoric_process(pressure_initial, pressure_final, amount, degrees_of_freedom, initial_volume):
    r"""Analyze an isochoric (constant volume) process.

    Returns a table with work, heat, and internal energy change.
    - Work: $W = 0$ (no volume change)
    - Heat: $Q = nC_V\Delta T$
    - Internal energy change: $\Delta U = nC_V\Delta T$
    """
    pi = quantity(pressure_initial, "Pa", "pressure_initial", positive=True)
    pf = quantity(pressure_final, "Pa", "pressure_final", positive=True)
    n = quantity(amount, "mol", "amount", positive=True)
    v = quantity(initial_volume, "m**3", "initial_volume", positive=True)

    w = Q_(0.0, "J")  # No work at constant volume

    # For ideal gas at constant V: T ∝ P
    # ΔT = V(Pf - Pi)/(nR)
    delta_t = (v * (pf - pi) / (n * GAS_CONSTANT)).to("K")

    capacities = heat_capacities(degrees_of_freedom)
    cv = capacities.molar_heat_capacity_cv

    delta_u = (n * cv * delta_t).to("J")
    q_heat = delta_u  # At constant volume, Q = ΔU

    return ResultTable({
        "work": w,
        "heat": q_heat,
        "internal_energy_change": delta_u,
        "temperature_change": delta_t,
    })


def isothermal_process(amount, temperature, initial_volume, final_volume, degrees_of_freedom):
    r"""Analyze an isothermal (constant temperature) process.

    Returns a table with work, heat, and internal energy change.
    - Work: $W = nRT \ln(V_f/V_i)$
    - Heat: $Q = W$ (since ΔU = 0 for ideal gas at constant T)
    - Internal energy change: $\Delta U = 0$
    """
    n = quantity(amount, "mol", "amount", positive=True)
    t = quantity(temperature, "K", "temperature", positive=True)
    vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
    vf = quantity(final_volume, "m**3", "final_volume", positive=True)

    w = work_module.isothermal_work(n, t, vi, vf)
    delta_u = Q_(0.0, "J")  # Internal energy depends only on T for ideal gas
    q_heat = w  # Q = W when ΔU = 0

    return ResultTable({
        "work": w,
        "heat": q_heat,
        "internal_energy_change": delta_u,
        "temperature_change": Q_(0.0, "K"),
    })


def adiabatic_process(amount, degrees_of_freedom, initial_temperature, final_temperature):
    r"""Analyze an adiabatic (no heat exchange) process.

    Returns a table with work, heat, and internal energy change.
    - Work: $W = -nC_V\Delta T$
    - Heat: $Q = 0$
    - Internal energy change: $\Delta U = nC_V\Delta T$
    """
    n = quantity(amount, "mol", "amount", positive=True)
    ti = quantity(initial_temperature, "K", "initial_temperature", positive=True)
    tf = quantity(final_temperature, "K", "final_temperature", positive=True)

    capacities = heat_capacities(degrees_of_freedom)
    cv = capacities.molar_heat_capacity_cv

    delta_t = (tf - ti).to("K")
    delta_u = (n * cv * delta_t).to("J")
    w = (-delta_u).to("J")  # W = -ΔU for adiabatic
    q_heat = Q_(0.0, "J")

    return ResultTable({
        "work": w,
        "heat": q_heat,
        "internal_energy_change": delta_u,
        "temperature_change": delta_t,
    })


__all__ = [
    "adiabatic_process",
    "isobaric_process",
    "isochoric_process",
    "isothermal_process",
]
