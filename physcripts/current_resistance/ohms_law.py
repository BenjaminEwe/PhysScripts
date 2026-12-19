"""Ohm's law: $V = I R$ (OpenStax University Physics vol. 2, ch. 9.4).

The main :func:`solve` function accepts any sufficient subset of voltage,
current, and resistance. It verifies all supplied values and returns a complete
:class:`~physcripts.results.ResultTable`. Individual values can be accessed via
attribute (``result.voltage``) or dictionary (``result["voltage"]``) access.
"""

from __future__ import annotations

import sympy as sp

from .._solver import solve_system
from ..results import ResultTable
from ..units import Q_

_UNITS = {
    "voltage": "V",
    "current": "A",
    "resistance": "ohm",
}
_NAMES = ("voltage", "current", "resistance")
_REQUIREMENTS = [
    "any two of voltage, current, and resistance determine the third"
]


def _equations(s):
    # Normalize by V so the residual check is meaningful across scales.
    return [
        sp.Eq(s["voltage"] / (s["current"] * s["resistance"]), 1),
    ]


def _table(values):
    result = ResultTable()
    for name in _NAMES:
        if name in values:
            result[name] = Q_(values[name], _UNITS[name])
    return result


def _one_or_many(tables):
    return tables[0] if len(tables) == 1 else tables


def solve(voltage=None, current=None, resistance=None):
    r"""Solve $V = I R$ from a sufficient set of circuit variables.

    Provide any two of `voltage` (V), `current` (A), and `resistance` (Ω);
    the third is inferred. The returned table contains all three quantities
    in SI units. Contradictory extra values raise
    :class:`~physcripts.errors.InconsistentDataError`.
    """
    supplied = {
        name: value
        for name, value in {
            "voltage": voltage,
            "current": current,
            "resistance": resistance,
        }.items()
        if value is not None
    }
    solutions = solve_system(
        _equations,
        _NAMES,
        supplied,
        units=_UNITS,
        positive=set(_NAMES),
        requirements=_REQUIREMENTS,
        propagate_only=True,
    )
    return _one_or_many([_table(values) for values in solutions])


__all__ = ["solve"]
