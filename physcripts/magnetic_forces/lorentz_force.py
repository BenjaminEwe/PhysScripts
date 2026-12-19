r"""Lorentz force and charged-particle motion in a magnetic field
(OpenStax University Physics vol. 2, ch. 11.3).

A charged particle moving with speed $v$ perpendicular to a magnetic field $B$
experiences a magnetic force of magnitude $F = |q| v B$. The force is
perpendicular to both the velocity and the field, so the particle moves in a
circle of radius $r = mv/(|q|B)$ with period $T = 2\pi m/(|q|B)$.

All functions return magnitudes; direction is determined by the right-hand rule
and is not computed here.
"""

from .._validate import positive, nonnegative
from ..units import q
from . import constants


def force(charge, speed, field):
    r"""Magnitude of the magnetic force on a moving charge:
    $F = |q| v B$ (velocity perpendicular to the field)."""
    q_abs = abs(q(charge).to_base_units())
    v = nonnegative(speed, "speed")
    b = nonnegative(field, "field")
    return (q_abs * v * b).to("N")


def radius(mass, speed, charge, field):
    r"""Radius of the circular path of a charged particle in a uniform
    magnetic field (velocity perpendicular to the field):
    $r = mv/(|q|B)$."""
    m = positive(mass, "mass")
    v = positive(speed, "speed")
    q_abs = abs(q(charge).to_base_units())
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the charge must be nonzero")
    b = positive(field, "field")
    return (m * v / (q_abs * b)).to("m")


def period(mass, charge, field):
    r"""Period of the circular motion of a charged particle in a uniform
    magnetic field (independent of speed):
    $T = 2\pi m/(|q|B)$."""
    import math
    m = positive(mass, "mass")
    q_abs = abs(q(charge).to_base_units())
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the charge must be nonzero")
    b = positive(field, "field")
    return (2 * math.pi * m / (q_abs * b)).to("s")


def speed_from_radius(mass, radius, charge, field):
    r"""Speed of a charged particle given its circular-path radius:
    $v = |q|B r / m$."""
    m = positive(mass, "mass")
    r = positive(radius, "radius")
    q_abs = abs(q(charge).to_base_units())
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the charge must be nonzero")
    b = positive(field, "field")
    return (q_abs * b * r / m).to("m/s")


def charge_to_mass_ratio(radius, speed, field):
    r"""Charge-to-mass ratio $|q|/m$ from the radius of circular motion:
    $|q|/m = v/(B r)$."""
    v = positive(speed, "speed")
    r = positive(radius, "radius")
    b = positive(field, "field")
    return (v / (b * r)).to("C/kg")


__all__ = ["force", "radius", "period", "speed_from_radius", "charge_to_mass_ratio"]
