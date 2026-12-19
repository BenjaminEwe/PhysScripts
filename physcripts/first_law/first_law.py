"""First Law of Thermodynamics solver (ch. 3.3).

The First Law states: $\Delta U = Q - W$, where
- $\Delta U$ is the change in internal energy
- $Q$ is the heat added *to* the system
- $W$ is the work done *by* the system

Equivalently: $Q = \Delta U + W$.
"""

from __future__ import annotations

import sympy as sp

from .._solver import solve_system
from ..errors import InsufficientDataError, PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from ._validate import quantity

_UNITS = {
    "internal_energy_change": "J",
    "heat": "J",
    "work": "J",
}
_NAMES = ("internal_energy_change", "heat", "work")
_REQUIREMENTS = [
    "any two of internal_energy_change, heat, and work; the third is inferred"
]


def _equations(s):
    # ΔU = Q - W  →  ΔU - Q + W = 0
    # Normalize by a characteristic energy scale for numerical stability.
    # Use max of the three magnitudes, or 1 J if all are zero.
    return [
        sp.Eq(
            s["internal_energy_change"] - s["heat"] + s["work"],
            0,
        ),
    ]


def _table(values):
    result = ResultTable()
    for name in _NAMES:
        if name in values:
            result[name] = Q_(values[name], _UNITS[name])
    return result


def _one_or_many(tables):
    return tables[0] if len(tables) == 1 else tables


def solve(
    internal_energy_change=None,
    heat=None,
    work=None,
):
    r"""Solve the First Law of Thermodynamics: $\Delta U = Q - W$.

    Supply any two of `internal_energy_change`, `heat`, and `work`;
    the third is inferred.  The returned `ResultTable` contains all three
    values in joules.  Individual values can be accessed via attribute
    (`result.heat`) or dictionary (`result["heat"]`) access.

    Sign conventions:
    - `heat` > 0: heat added *to* the system; < 0: heat lost by the system
    - `work` > 0: work done *by* the system (expansion); < 0: work done *on* the system (compression)
    - `internal_energy_change` > 0: internal energy increases; < 0: decreases
    """
    supplied = {
        name: value
        for name, value in {
            "internal_energy_change": internal_energy_change,
            "heat": heat,
            "work": work,
        }.items()
        if value is not None
    }
    if len(supplied) < 2:
        raise InsufficientDataError(
            "First Law solving requires at least two of: "
            "internal_energy_change, heat, work. "
            "Usable input combinations: any two of the three."
        )
    solutions = solve_system(
        _equations,
        _NAMES,
        supplied,
        units=_UNITS,
        requirements=_REQUIREMENTS,
        propagate_only=True,
    )
    return _one_or_many([_table(values) for values in solutions])


def heat_for_change(internal_energy_change, work):
    r"""Return heat $Q = \Delta U + W$."""
    result = solve(internal_energy_change=internal_energy_change, work=work)
    return result.heat


def work_for_change(internal_energy_change, heat):
    r"""Return work $W = Q - \Delta U$."""
    result = solve(internal_energy_change=internal_energy_change, heat=heat)
    return result.work


def internal_energy_change_from_heat_and_work(heat, work):
    r"""Return $\Delta U = Q - W$."""
    result = solve(heat=heat, work=work)
    return result.internal_energy_change


__all__ = [
    "heat_for_change",
    "internal_energy_change_from_heat_and_work",
    "solve",
    "work_for_change",
]
