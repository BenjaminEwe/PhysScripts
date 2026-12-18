"""Instantaneous velocity, speed, and acceleration (ch. 3.2, 3.3).

Derivatives are computed numerically on unit-aware callables (a function that
takes a time Quantity and returns a position/velocity Quantity). Two
central-difference estimates with different step sizes must agree, otherwise a
:class:`~physcripts.errors.NonDifferentiableError` is raised — no answer is
better than a wrong answer.
"""


from ..errors import NonDifferentiableError
from ..units import Q_, q, ureg


def _derivative(f, t, tol=1e-4):
    t = q(t).to("s")
    ts = t.magnitude
    scale = 1.0 + abs(ts)
    d1 = _central_diff(f, t, 1e-5 * scale)
    d2 = _central_diff(f, t, 0.5e-5 * scale)
    if abs(d1 - d2) > tol * (1.0 + abs(d1)):
        raise NonDifferentiableError(
            f"function does not appear to be differentiable at t = {t:~P} "
            f"(estimates {d1:g} and {d2:g} disagree)"
        )
    return d2


def _central_diff(f, t, h_s):
    h = Q_(h_s, "s")
    # f returns values in a fixed unit, so the quotient magnitude is in
    # (that unit)/s directly.
    return ((f(t + h) - f(t - h)) / (2 * h)).magnitude


def fn_from_expression(expr_with_unit):
    """Turn a string like ``'5.0*t^2 m'`` into a unit-aware callable ``f(t)``.

    The expression is parsed with sympy (``^`` is accepted for powers); the
    trailing token is the unit of the function's output, and ``t`` is in
    seconds.
    """
    import sympy as sp

    expr_text, unit_text = expr_with_unit.rsplit(" ", 1)
    expr = sp.sympify(expr_text.replace("^", "**"))
    t = sp.Symbol("t")
    lam = sp.lambdify(t, expr, "math")

    def f(t_q):
        return Q_(lam(Q_(t_q).to("s").magnitude), unit_text)

    return f


def _validated_callable(f):
    """Check that f is a unit-aware callable t (Quantity) -> Quantity."""
    try:
        probe = f(Q_(1.0, "s"))
    except Exception as exc:  # pragma: no cover - diagnostic path
        raise TypeError("f must be callable with a time Quantity") from exc
    if not hasattr(probe, "units"):
        raise TypeError("f must return a pint Quantity")
    return f


def instantaneous_velocity(position, t):
    """Instantaneous velocity: dx/dt evaluated at time ``t``.

    ``position`` is a callable taking a time Quantity and returning a position
    Quantity. Returns a velocity Quantity with the position's units divided by
    seconds.
    """
    _validated_callable(position)
    pos_units = position(Q_(0.0, "s")).units
    d = _derivative(lambda tq: Q_(position(tq).to(pos_units).magnitude, pos_units), t)
    return Q_(d, pos_units / ureg.s)


def instantaneous_acceleration(velocity, t):
    """Instantaneous acceleration: dv/dt evaluated at time ``t``.

    ``velocity`` is a callable taking a time Quantity and returning a velocity
    Quantity.
    """
    _validated_callable(velocity)
    vel_units = velocity(Q_(0.0, "s")).units
    d = _derivative(lambda tq: Q_(velocity(tq).to(vel_units).magnitude, vel_units), t)
    return Q_(d, vel_units / ureg.s)


def speed(velocity):
    """Speed: the magnitude of the velocity (always positive)."""
    return abs(q(velocity))
