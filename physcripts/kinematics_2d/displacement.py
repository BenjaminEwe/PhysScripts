"""Displacement and velocity vectors (ch. 4.1)."""


from ..errors import ZeroIntervalError
from ..units import q
from . import vectors
from ..kinematics_1d import instantaneous as _inst1d


def displacement(r1, r2):
    """Displacement vector from position ``r1`` to position ``r2``:
    Δr = r2 − r1. Positions are tuples of 2 or 3 Quantities."""
    return vectors.subtract(r2, r1)


def average_velocity(r1, r2, t1, t2):
    """Average velocity vector between positions ``r1`` (at time ``t1``) and
    ``r2`` (at time ``t2``): Δr/Δt. Raises
    :class:`~physcripts.errors.ZeroIntervalError` when t2 = t1."""
    dt = q(t2) - q(t1)
    if dt.magnitude <= 0:
        raise ZeroIntervalError(
            f"elapsed time must be positive, got {dt:~P}"
        )
    return tuple(c / dt for c in vectors.subtract(r2, r1))


def instantaneous_velocity(expr_x, expr_y, t, expr_z=None):
    """Instantaneous velocity vector of a parametric position at time ``t``.

    Each expression is a string like ``"5*t^2 m"`` (same format as
    :func:`physcripts.kinematics_1d.instantaneous.from_expression`): a sympy
    expression in ``t`` (seconds) followed by the unit of that component's
    output. Pass ``expr_z`` for 3D motion.
    """
    comps = [_inst1d.velocity(_inst1d.from_expression(e), t) for e in (expr_x, expr_y)]
    if expr_z is not None:
        comps.append(_inst1d.velocity(_inst1d.from_expression(expr_z), t))
    return vectors._as_vector(comps, "velocity vector")
