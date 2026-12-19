r"""Constant-angular-acceleration solver (OpenStax vol. 1, ch. 10.2).

The linear SUVAT solver is reused numerically: angles are converted to radians
and represented as metres, angular velocities as metres/second, and angular
accelerations as metres/second² while solving. The returned quantities are
converted back to their angular units. This keeps the equation and root handling
identical to the existing linear solver without mixing physical dimensions in
the public API.
"""

from dataclasses import dataclass

from ..kinematics_1d import suvat
from ..results import ResultMixin
from ..units import Q_, q
from ._validate import angle, angular_acceleration, angular_velocity


@dataclass(frozen=True)
class Solution(ResultMixin):
    r"""A complete constant-angular-acceleration motion."""

    theta0: Q_
    theta: Q_
    omega0: Q_
    omega: Q_
    alpha: Q_
    t: Q_

    @property
    def displacement(self):
        r"""Signed angular displacement $\theta-\theta_0$."""
        return (self.theta - self.theta0).to("radian")

    @property
    def angular_displacement(self):
        return self.displacement

    @property
    def revolutions(self):
        r"""Signed angular displacement expressed in revolutions."""
        return self.displacement.to("revolution")


def _to_linear(value, angular_unit, linear_unit, name):
    if value is None:
        return None
    if angular_unit == "radian":
        converted = angle(value, name)
    elif angular_unit == "radian / second":
        converted = angular_velocity(value, name)
    else:
        converted = angular_acceleration(value, name)
    return Q_(converted.magnitude, linear_unit)


def _from_linear(solution):
    return Solution(
        theta0=Q_(solution.x0.magnitude, "radian"),
        theta=Q_(solution.x.magnitude, "radian"),
        omega0=Q_(solution.v0.magnitude, "radian / second"),
        omega=Q_(solution.v.magnitude, "radian / second"),
        alpha=Q_(solution.a.magnitude, "radian / second**2"),
        t=solution.t,
    )


def solve(
    theta0=None,
    theta=None,
    omega0=None,
    omega=None,
    alpha=None,
    t=None,
    *,
    all_roots=False,
):
    r"""Solve the rotational analog of the constant-acceleration equations.

    Any complete subset of ``theta0``, ``theta``, ``omega0``, ``omega``,
    ``alpha`` and ``t`` is accepted. ``theta0`` defaults to zero radians.
    A :class:`Solution` is returned for a unique answer, or a list when the
    equations have multiple roots (or ``all_roots=True``).
    """
    linear = suvat.solve(
        x0=_to_linear(theta0, "radian", "meter", "theta0"),
        x=_to_linear(theta, "radian", "meter", "theta"),
        v0=_to_linear(omega0, "radian / second", "meter / second", "omega0"),
        v=_to_linear(omega, "radian / second", "meter / second", "omega"),
        a=_to_linear(alpha, "radian / second**2", "meter / second**2", "alpha"),
        t=q(t) if t is not None else None,
        all_roots=all_roots,
    )
    if isinstance(linear, list):
        return [_from_linear(solution) for solution in linear]
    return _from_linear(linear)


__all__ = ["Solution", "solve"]
