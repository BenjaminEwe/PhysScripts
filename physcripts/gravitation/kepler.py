"""Kepler's laws of planetary motion (ch. 13.5).

Kepler's first law (orbits are ellipses with the central body at one focus)
is geometry rather than computation. The scriptable content:

* third law: $T^2 = 4 \\pi^2 a^3 / (G (M + m))$,
* second law: the areal velocity $dA/dt = r v_\\perp / 2$ is constant,
* vis-viva: $v^2 = G M (2/r - 1/a)$ on an ellipse of semi-major axis a.
"""

import math

from ..errors import UnreachableError
from . import constants
from ._validate import positive


def semi_major_axis(central_mass, period, orbiting_mass=None):
    """Semi-major axis of an orbit with the given period (Kepler's third
    law): $a = (G (M + m) T^2 / 4 \\pi^2)^{1/3}$. ``orbiting_mass`` defaults
    to None, meaning a negligible orbiting mass ($m \\ll M$)."""
    m = positive(central_mass, "central_mass")
    t = positive(period, "period")
    total = m if orbiting_mass is None else m + positive(orbiting_mass, "orbiting_mass")
    return (constants.G * total * t**2 / (4 * math.pi**2)) ** (1 / 3)


def period(central_mass, semi_major, orbiting_mass=None):
    """Period of an orbit with the given semi-major axis (Kepler's third
    law): $T = \\sqrt{4 \\pi^2 a^3 / (G (M + m))}$."""
    a = positive(semi_major, "semi_major_axis")
    m = positive(central_mass, "central_mass")
    total = m if orbiting_mass is None else m + positive(orbiting_mass, "orbiting_mass")
    return (4 * math.pi**2 * a**3 / (constants.G * total)) ** 0.5


def vis_viva_speed(central_mass, r, semi_major):
    """Speed at distance r from the central mass on an elliptical orbit of
    semi-major axis a (vis-viva equation): $v = \\sqrt{G M (2/r - 1/a)}$.

    Raises :class:`~physcripts.errors.UnreachableError` when r is not on the
    ellipse (only r <= 2a is possible on a bound orbit)."""
    m = positive(central_mass, "central_mass")
    r_q = positive(r, "r")
    a = positive(semi_major, "semi_major_axis")
    v_squared = constants.G * m * (2 / r_q - 1 / a)
    if v_squared.magnitude < 0:
        raise UnreachableError(
            f"no bound orbit with semi-major axis {a:~P} reaches r = {r_q:~P} "
            "(a bound orbit never goes beyond 2a)"
        )
    return v_squared**0.5


def areal_velocity(r, v_perpendicular):
    """Areal velocity (Kepler's second law): $dA/dt = r v_\\perp / 2$, where
    $v_\\perp$ is the velocity component perpendicular to the radius
    vector. Constant along the whole orbit."""
    r_q = positive(r, "r")
    v = positive(v_perpendicular, "v_perpendicular")
    return r_q * v / 2
