r"""Torque on a current loop in a magnetic field
(OpenStax University Physics vol. 2, ch. 11.5).

A planar loop of $N$ turns, area $A$, carrying current $I$ in a magnetic field
$B$ experiences a torque of maximum magnitude $\tau = N I A B$ when the plane
of the loop is parallel to the field (the magnetic moment is perpendicular to
the field). The magnetic moment is $\mu = N I A$.

All functions return magnitudes.
"""

from .._validate import positive, nonnegative
from ..units import q


def magnetic_moment(turns, current, area):
    r"""Magnetic dipole moment of a current loop: $\mu = N I A$."""
    n = positive(turns, "turns")
    i = nonnegative(current, "current")
    area = positive(area, "area")
    return (n * i * area).to("A*m**2")


def torque(turns, current, area, field):
    r"""Maximum torque on a current loop in a magnetic field:
    $\tau = N I A B$ (loop plane parallel to the field)."""
    mu = magnetic_moment(turns, current, area)
    b = nonnegative(field, "field")
    return (mu * b).to("N*m")


def torque_from_moment(moment, field):
    r"""Maximum torque given the magnetic moment and field:
    $\tau = \mu B$."""
    mu = positive(moment, "moment")
    b = nonnegative(field, "field")
    return (mu * b).to("N*m")


def area_from_torque(turns, current, field, torque_magnitude):
    r"""Area of a current loop given the torque, turns, current, and field:
    $A = \tau/(N I B)$."""
    n = positive(turns, "turns")
    i = positive(current, "current")
    b = positive(field, "field")
    tau = positive(torque_magnitude, "torque")
    return (tau / (n * i * b)).to("m**2")


__all__ = ["magnetic_moment", "torque", "torque_from_moment", "area_from_torque"]
