"""Carnot cycle (ch. 4.5).

The Carnot cycle is the most efficient possible cycle operating between
two reservoirs.  It consists of two isothermal and two adiabatic steps.

Key equations:
- Carnot efficiency: e = 1 - T_c/T_h
- Carnot refrigerator COP: COP_R = T_c/(T_h - T_c)
- Carnot heat pump COP: COP_HP = T_h/(T_h - T_c)
"""

from __future__ import annotations

from ..errors import PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from ._validate import quantity
from . import engines


def carnot_engine(t_hot, t_cold, q_hot=None):
    r"""Analyze a Carnot engine operating between two reservoirs.

    Parameters
    ----------
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive.
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive
        and less than t_hot.
    q_hot : Quantity, optional
        Heat absorbed from the hot reservoir (Q_h), in joules. If given,
        also computes the work output and heat exhausted.

    Returns
    -------
    ResultTable
        Contains ``efficiency`` (e = 1 - T_c/T_h).  If q_hot is given,
        also contains ``work`` (W = e * Q_h) and ``q_cold`` (Q_c = Q_h - W).
    """
    th = quantity(t_hot, "K", "t_hot", positive=True)
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    if tc >= th:
        raise PhyscriptsError(
            f"t_cold ({tc:~P}) must be less than t_hot ({th:~P})"
        )
    efficiency = (1 - tc / th).to_base_units()
    result = ResultTable({
        "efficiency": efficiency,
        "t_hot": th,
        "t_cold": tc,
    })
    if q_hot is not None:
        qh = quantity(q_hot, "J", "q_hot", positive=True)
        w = (qh * efficiency).to("J")
        qc = (qh - w).to("J")
        result["q_hot"] = qh
        result["work"] = w
        result["q_cold"] = qc
    return result


def carnot_refrigerator(t_cold, t_hot, q_cold=None):
    r"""Analyze a Carnot refrigerator operating between two reservoirs.

    Parameters
    ----------
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive.
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive
        and greater than t_cold.
    q_cold : Quantity, optional
        Heat removed from the cold reservoir (Q_c), in joules. If given,
        also computes the work input and heat exhausted.

    Returns
    -------
    ResultTable
        Contains ``cop`` (COP_R = T_c/(T_h - T_c)).  If q_cold is given,
        also contains ``work`` (W = Q_c/COP) and ``q_hot`` (Q_h = Q_c + W).
    """
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    th = quantity(t_hot, "K", "t_hot", positive=True)
    if th <= tc:
        raise PhyscriptsError(
            f"t_hot ({th:~P}) must be greater than t_cold ({tc:~P})"
        )
    cop = (tc / (th - tc)).to_base_units()
    result = ResultTable({
        "cop": cop,
        "t_cold": tc,
        "t_hot": th,
    })
    if q_cold is not None:
        qc = quantity(q_cold, "J", "q_cold", positive=True)
        w = (qc / cop).to("J")
        qh = (qc + w).to("J")
        result["q_cold"] = qc
        result["work"] = w
        result["q_hot"] = qh
    return result


def carnot_heat_pump(t_cold, t_hot, q_hot=None):
    r"""Analyze a Carnot heat pump operating between two reservoirs.

    Parameters
    ----------
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive.
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive
        and greater than t_cold.
    q_hot : Quantity, optional
        Heat delivered to the hot reservoir (Q_h), in joules. If given,
        also computes the work input and heat extracted.

    Returns
    -------
    ResultTable
        Contains ``cop`` (COP_HP = T_h/(T_h - T_c)).  If q_hot is given,
        also contains ``work`` (W = Q_h/COP) and ``q_cold`` (Q_c = Q_h - W).
    """
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    th = quantity(t_hot, "K", "t_hot", positive=True)
    if th <= tc:
        raise PhyscriptsError(
            f"t_hot ({th:~P}) must be greater than t_cold ({tc:~P})"
        )
    cop = (th / (th - tc)).to_base_units()
    result = ResultTable({
        "cop": cop,
        "t_cold": tc,
        "t_hot": th,
    })
    if q_hot is not None:
        qh = quantity(q_hot, "J", "q_hot", positive=True)
        w = (qh / cop).to("J")
        qc = (qh - w).to("J")
        result["q_hot"] = qh
        result["work"] = w
        result["q_cold"] = qc
    return result


__all__ = [
    "carnot_engine",
    "carnot_heat_pump",
    "carnot_refrigerator",
]
