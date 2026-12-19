"""Ideal-gas and van der Waals state relations (ch. 2.1).

The main :func:`solve` function accepts any sufficient subset of pressure,
volume, absolute temperature, amount in moles, and molecule count.  It verifies
all supplied values and returns a complete :class:`~physcripts.results.ResultTable`.
"""

from __future__ import annotations

import sympy as sp

from .._solver import solve_system
from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_
from .constants import AVOGADRO_CONSTANT, BOLTZMANN_CONSTANT, GAS_CONSTANT

_R = float(GAS_CONSTANT.to("J/(mol*K)").magnitude)
_KB = float(BOLTZMANN_CONSTANT.to("J/K").magnitude)
_NA = float(AVOGADRO_CONSTANT.to("1/mol").magnitude)

_UNITS = {
    "pressure": "Pa",
    "volume": "m**3",
    "temperature": "K",
    "amount": "mol",
    "molecules": "1",
}
_NAMES = ("pressure", "volume", "temperature", "amount", "molecules")
_REQUIREMENTS = [
    "pressure + volume + temperature, or another independent combination "
    "that determines pressure, volume, temperature, and amount/molecules"
]


def _equations(s):
    # Normalize by PV and NA so the solver's absolute residual checks remain
    # meaningful even though a mole contains about 6e23 particles.
    return [
        sp.Eq(
            s["amount"] * _R * s["temperature"]
            / (s["pressure"] * s["volume"]),
            1,
        ),
        sp.Eq(
            s["molecules"] * _KB * s["temperature"]
            / (s["pressure"] * s["volume"]),
            1,
        ),
        sp.Eq(s["molecules"] / _NA, s["amount"]),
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
    pressure=None,
    volume=None,
    temperature=None,
    amount=None,
    molecules=None,
):
    r"""Solve $PV=nRT=Nk_BT$ from a sufficient set of state variables.

    ``amount`` is in moles and ``molecules`` is a dimensionless particle count.
    Absolute temperatures may be supplied in K, °C, or °F.  The returned table
    contains all five state variables in SI units (with molecule count
    dimensionless).  Contradictory extra values raise
    :class:`~physcripts.errors.InconsistentDataError`.
    """
    supplied = {
        name: value
        for name, value in {
            "pressure": pressure,
            "volume": volume,
            "temperature": temperature,
            "amount": amount,
            "molecules": molecules,
        }.items()
        if value is not None
    }
    solutions = solve_system(
        _equations,
        _NAMES,
        supplied,
        units=_UNITS,
        dimensionless={"molecules"},
        positive=set(_NAMES),
        requirements=_REQUIREMENTS,
        propagate_only=True,
    )
    return _one_or_many([_table(values) for values in solutions])


def _adapter_value(result, name):
    if isinstance(result, list):
        raise PhyscriptsError(f"expected one {name}, got multiple solutions")
    return result[name]


def _amount_input(amount, molecules):
    if amount is None and molecules is None:
        raise InsufficientDataError("supply amount or molecules for the gas state")
    return amount, molecules


def pressure(volume, temperature, amount=None, molecules=None):
    """Return pressure from volume, absolute temperature, and amount/count."""
    amount, molecules = _amount_input(amount, molecules)
    return _adapter_value(
        solve(volume=volume, temperature=temperature, amount=amount, molecules=molecules),
        "pressure",
    )


def volume(pressure, temperature, amount=None, molecules=None):
    """Return volume from pressure, absolute temperature, and amount/count."""
    amount, molecules = _amount_input(amount, molecules)
    return _adapter_value(
        solve(pressure=pressure, temperature=temperature, amount=amount, molecules=molecules),
        "volume",
    )


def temperature(pressure, volume, amount=None, molecules=None):
    """Return absolute temperature from pressure, volume, and amount/count."""
    amount, molecules = _amount_input(amount, molecules)
    return _adapter_value(
        solve(pressure=pressure, volume=volume, amount=amount, molecules=molecules),
        "temperature",
    )


def amount(pressure, volume, temperature):
    """Return the amount of gas in moles from $PV=nRT$."""
    return _adapter_value(
        solve(pressure=pressure, volume=volume, temperature=temperature), "amount"
    )


def molecule_count(pressure, volume, temperature):
    """Return the dimensionless number of molecules from $PV=Nk_BT$."""
    return _adapter_value(
        solve(pressure=pressure, volume=volume, temperature=temperature), "molecules"
    )


# ---------------------------------------------------------- van der Waals ---

_VDW_UNITS = dict(_UNITS)
_VDW_UNITS.update({"a": "Pa*m**6/mol**2", "b": "m**3/mol"})
_VDW_NAMES = ("pressure", "volume", "temperature", "amount", "a", "b")


def _vdw_equations(s):
    return [
        sp.Eq(
            (s["pressure"] + s["a"] * s["amount"] ** 2 / s["volume"] ** 2)
            * (s["volume"] - s["amount"] * s["b"])
            / (s["amount"] * _R * s["temperature"]),
            1,
        )
    ]


def _vdw_table(values):
    result = ResultTable()
    for name in _VDW_NAMES:
        if name in values:
            result[name] = Q_(values[name], _VDW_UNITS[name])
    return result


def van_der_waals_solve(
    pressure=None,
    volume=None,
    temperature=None,
    amount=None,
    a=None,
    b=None,
):
    r"""Solve $(p+a n^2/V^2)(V-nb)=nRT$.

    ``a`` has units $\mathrm{Pa\,m^6/mol^2}$ and ``b`` has units
    $\mathrm{m^3/mol}$.  At least one of pressure, volume, or temperature must
    be omitted so the equation can determine it.  Solutions with
    $V\leq nb$ are rejected as physically unreachable.
    """
    if a is None or b is None:
        raise InsufficientDataError("van der Waals solving requires both a and b")
    supplied = {
        name: value
        for name, value in {
            "pressure": pressure,
            "volume": volume,
            "temperature": temperature,
            "amount": amount,
            "a": a,
            "b": b,
        }.items()
        if value is not None
    }
    solutions = solve_system(
        _vdw_equations,
        _VDW_NAMES,
        supplied,
        units=_VDW_UNITS,
        positive={"pressure", "volume", "temperature", "amount"},
        nonnegative={"a", "b"},
        requirements=[
            "amount, a, b, and two of pressure, volume, and temperature; "
            "the remaining state variable is inferred"
        ],
        propagate_only=True,
    )
    tables = []
    for values in solutions:
        if values["volume"] > values["amount"] * values["b"]:
            tables.append(_vdw_table(values))
    if not tables:
        raise UnreachableError(
            "the van der Waals solution has volume at or below the excluded volume nb"
        )
    return _one_or_many(tables)


def van_der_waals_pressure(volume, temperature, amount, a, b):
    """Return van der Waals pressure from the other state variables."""
    return _adapter_value(
        van_der_waals_solve(volume=volume, temperature=temperature, amount=amount, a=a, b=b),
        "pressure",
    )


def van_der_waals_volume(pressure, temperature, amount, a, b):
    """Return the physically allowed van der Waals volume(s)."""
    return _adapter_value(
        van_der_waals_solve(pressure=pressure, temperature=temperature, amount=amount, a=a, b=b),
        "volume",
    )


def van_der_waals_temperature(pressure, volume, amount, a, b):
    """Return van der Waals absolute temperature from the other variables."""
    return _adapter_value(
        van_der_waals_solve(pressure=pressure, volume=volume, amount=amount, a=a, b=b),
        "temperature",
    )


__all__ = [
    "amount",
    "molecule_count",
    "pressure",
    "solve",
    "temperature",
    "van_der_waals_pressure",
    "van_der_waals_solve",
    "van_der_waals_temperature",
    "van_der_waals_volume",
    "volume",
]
