"""Heat engines and refrigerators (ch. 4.2, 4.3).

Heat engines convert heat from a hot reservoir into work, exhausting
waste heat to a cold reservoir.  Refrigerators and heat pumps run the
cycle in reverse, using work to move heat from a cold reservoir to a
hot reservoir.

Key equations:
- Heat engine: W = Q_h - Q_c, efficiency e = W/Q_h = 1 - Q_c/Q_h
- Refrigerator: W = Q_h - Q_c, COP_R = Q_c/W = Q_c/(Q_h - Q_c)
- Heat pump: W = Q_h - Q_c, COP_HP = Q_h/W = Q_h/(Q_h - Q_c)
"""

from __future__ import annotations

from ..errors import InsufficientDataError, PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from ._validate import quantity, dimensionless


def heat_engine(q_hot, q_cold):
    r"""Analyze a heat engine.

    Parameters
    ----------
    q_hot : Quantity
        Heat absorbed from the hot reservoir (Q_h), in joules. Must be positive.
    q_cold : Quantity
        Heat exhausted to the cold reservoir (Q_c), in joules. Must be
        nonnegative and less than q_hot.

    Returns
    -------
    ResultTable
        Contains ``work`` (W = Q_h - Q_c), ``efficiency`` (e = W/Q_h),
        and echoes the input heats.

    Raises
    ------
    PhyscriptsError
        If q_cold >= q_hot (the engine would produce nonpositive work).
    """
    qh = quantity(q_hot, "J", "q_hot", positive=True)
    qc = quantity(q_cold, "J", "q_cold", nonnegative=True)
    if qc >= qh:
        raise PhyscriptsError(
            f"q_cold ({qc:~P}) must be less than q_hot ({qh:~P}) "
            "for a heat engine to produce positive work"
        )
    w = (qh - qc).to("J")
    efficiency = (w / qh).to_base_units()
    return ResultTable({
        "work": w,
        "efficiency": efficiency,
        "q_hot": qh,
        "q_cold": qc,
    })


def engine_efficiency_from_temperatures(t_hot, t_cold):
    r"""Return the maximum (Carnot) efficiency between two reservoirs.

    $e_{Carnot} = 1 - T_c/T_h$

    Parameters
    ----------
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive.
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive
        and less than t_hot.

    Returns
    -------
    Quantity
        Dimensionless efficiency (0 < e < 1).
    """
    th = quantity(t_hot, "K", "t_hot", positive=True)
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    if tc >= th:
        raise PhyscriptsError(
            f"t_cold ({tc:~P}) must be less than t_hot ({th:~P})"
        )
    return (1 - tc / th).to_base_units()


def refrigerator(q_cold, work):
    r"""Analyze a refrigerator.

    Parameters
    ----------
    q_cold : Quantity
        Heat removed from the cold reservoir (Q_c), in joules. Must be positive.
    work : Quantity
        Work done on the refrigerator (W), in joules. Must be positive.

    Returns
    -------
    ResultTable
        Contains ``q_hot`` (Q_h = Q_c + W), ``cop`` (coefficient of
        performance for the refrigerator, COP_R = Q_c/W), and echoes
        the inputs.
    """
    qc = quantity(q_cold, "J", "q_cold", positive=True)
    w = quantity(work, "J", "work", positive=True)
    qh = (qc + w).to("J")
    cop = (qc / w).to_base_units()
    return ResultTable({
        "q_hot": qh,
        "cop": cop,
        "q_cold": qc,
        "work": w,
    })


def heat_pump(q_hot, work):
    r"""Analyze a heat pump.

    Parameters
    ----------
    q_hot : Quantity
        Heat delivered to the hot reservoir (Q_h), in joules. Must be positive.
    work : Quantity
        Work done on the heat pump (W), in joules. Must be positive.

    Returns
    -------
    ResultTable
        Contains ``q_cold`` (Q_c = Q_h - W), ``cop`` (coefficient of
        performance for the heat pump, COP_HP = Q_h/W), and echoes
        the inputs.

    Raises
    ------
    PhyscriptsError
        If work >= q_hot (the heat pump would extract negative heat
        from the cold reservoir).
    """
    qh = quantity(q_hot, "J", "q_hot", positive=True)
    w = quantity(work, "J", "work", positive=True)
    if w >= qh:
        raise PhyscriptsError(
            f"work ({w:~P}) must be less than q_hot ({qh:~P}) "
            "for a heat pump to extract positive heat from the cold reservoir"
        )
    qc = (qh - w).to("J")
    cop = (qh / w).to_base_units()
    return ResultTable({
        "q_cold": qc,
        "cop": cop,
        "q_hot": qh,
        "work": w,
    })


def refrigerator_cop_from_temperatures(t_cold, t_hot):
    r"""Return the maximum (Carnot) COP of a refrigerator.

    $COP_R = T_c/(T_h - T_c)$

    Parameters
    ----------
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive.
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive
        and greater than t_cold.

    Returns
    -------
    Quantity
        Dimensionless coefficient of performance.
    """
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    th = quantity(t_hot, "K", "t_hot", positive=True)
    if th <= tc:
        raise PhyscriptsError(
            f"t_hot ({th:~P}) must be greater than t_cold ({tc:~P})"
        )
    return (tc / (th - tc)).to_base_units()


def heat_pump_cop_from_temperatures(t_cold, t_hot):
    r"""Return the maximum (Carnot) COP of a heat pump.

    $COP_{HP} = T_h/(T_h - T_c)$

    Parameters
    ----------
    t_cold : Quantity
        Cold reservoir temperature (T_c), in kelvin. Must be positive.
    t_hot : Quantity
        Hot reservoir temperature (T_h), in kelvin. Must be positive
        and greater than t_cold.

    Returns
    -------
    Quantity
        Dimensionless coefficient of performance.
    """
    tc = quantity(t_cold, "K", "t_cold", positive=True)
    th = quantity(t_hot, "K", "t_hot", positive=True)
    if th <= tc:
        raise PhyscriptsError(
            f"t_hot ({th:~P}) must be greater than t_cold ({tc:~P})"
        )
    return (th / (th - tc)).to_base_units()


__all__ = [
    "engine_efficiency_from_temperatures",
    "heat_engine",
    "heat_pump",
    "heat_pump_cop_from_temperatures",
    "refrigerator",
    "refrigerator_cop_from_temperatures",
]
