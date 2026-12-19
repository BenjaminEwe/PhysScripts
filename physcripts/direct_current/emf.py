"""Electromotive force and terminal voltage (OpenStax University Physics vol. 2, ch. 10.1).

A real battery is modeled as an ideal emf source $\\mathcal{E}$ in series with an
internal resistance $r$. When a load resistor $R$ is connected, the current is
$I = \\mathcal{E}/(R + r)$ and the terminal voltage is

$$V = \\mathcal{E} - I r = I R.$$

The main :func:`solve` function accepts any sufficient subset of the circuit
variables and returns a complete :class:`~physcripts.results.ResultTable`.
"""

from __future__ import annotations

import sympy as sp

from .._solver import solve_system
from ..results import ResultTable
from ..units import Q_

_UNITS = {
    "emf": "V",
    "internal_resistance": "ohm",
    "load_resistance": "ohm",
    "current": "A",
    "terminal_voltage": "V",
    "power": "W",
}
_NAMES = (
    "emf",
    "internal_resistance",
    "load_resistance",
    "current",
    "terminal_voltage",
    "power",
)
_REQUIREMENTS = [
    "emf, internal_resistance, and load_resistance determine current, "
    "terminal_voltage, and power",
    "emf, internal_resistance, and current determine terminal_voltage, "
    "load_resistance, and power",
    "emf, terminal_voltage, and current determine internal_resistance, "
    "load_resistance, and power",
    "terminal_voltage, current, and internal_resistance determine emf, "
    "load_resistance, and power",
]


def _equations(s):
    return [
        # Terminal voltage: V = ε − I·r
        sp.Eq(s["terminal_voltage"], s["emf"] - s["current"] * s["internal_resistance"]),
        # Load voltage (Ohm's law for the load): V = I·R
        sp.Eq(s["terminal_voltage"], s["current"] * s["load_resistance"]),
        # Power dissipated by the load: P = I·V
        sp.Eq(s["power"], s["current"] * s["terminal_voltage"]),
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
    emf=None,
    internal_resistance=None,
    load_resistance=None,
    current=None,
    terminal_voltage=None,
    power=None,
):
    r"""Solve the battery circuit with internal resistance.

    Provide a sufficient subset of:

    - `emf` — electromotive force (V)
    - `internal_resistance` — internal resistance $r$ (Ω, non-negative)
    - `load_resistance` — load resistance $R$ (Ω, positive)
    - `current` — circuit current $I$ (A, non-negative)
    - `terminal_voltage` — terminal voltage $V$ (V)
    - `power` — power dissipated by the load $P$ (W, non-negative)

    The governing relations are $V = \\mathcal{E} - I r$, $V = I R$, and
    $P = I V$. The returned table contains all six quantities in SI units.
    Contradictory extra values raise
    :class:`~physcripts.errors.InconsistentDataError`.
    """
    supplied = {
        name: value
        for name, value in {
            "emf": emf,
            "internal_resistance": internal_resistance,
            "load_resistance": load_resistance,
            "current": current,
            "terminal_voltage": terminal_voltage,
            "power": power,
        }.items()
        if value is not None
    }
    solutions = solve_system(
        _equations,
        _NAMES,
        supplied,
        units=_UNITS,
        nonnegative={"internal_resistance", "current", "power"},
        positive={"load_resistance"},
        requirements=_REQUIREMENTS,
    )
    return _one_or_many([_table(values) for values in solutions])


__all__ = ["solve"]
