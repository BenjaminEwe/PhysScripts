"""Satellite orbits and energy (ch. 13.4).

Circular orbit of radius r (measured from the centre of the central body)
around a central mass M, with an orbiting mass m:

* $v = \\sqrt{G M / r}$
* $T = 2 \\pi \\sqrt{r^3 / (G M)}$
* $K = G M m / (2 r)$, $U = -G M m / r$, $E = K + U = -G M m / (2 r)$ (so $U = -2K$)
"""

import math

from . import constants
from ._validate import positive


def circular_speed(central_mass, r):
    """Speed of a circular orbit of radius r: $v = \\sqrt{G M / r}$."""
    m = positive(central_mass, "central_mass")
    r_q = positive(r, "r")
    return (constants.G * m / r_q) ** 0.5


def circular_period(central_mass, r):
    """Period of a circular orbit of radius r: $T = 2 \\pi \\sqrt{r^3/(G M)}$."""
    m = positive(central_mass, "central_mass")
    r_q = positive(r, "r")
    return 2 * math.pi * (r_q**3 / (constants.G * m)) ** 0.5


def radius_from_period(central_mass, period):
    """Radius of the circular orbit with the given period (Kepler's third
    law for a circular orbit): $r = (G M T^2 / 4 \\pi^2)^{1/3}$."""
    m = positive(central_mass, "central_mass")
    t = positive(period, "period")
    return (constants.G * m * t**2 / (4 * math.pi**2)) ** (1 / 3)


def altitude_from_period(central_mass, body_radius, period):
    """Altitude above the surface of the central body at which a circular
    orbit has the given period: the orbit radius from
    :func:`radius_from_period` minus the body radius."""
    r = radius_from_period(central_mass, period)
    return r - positive(body_radius, "body_radius")


def kinetic_energy(orbiting_mass, central_mass, r):
    """Kinetic energy of a circular orbit: $K = G M m / (2 r)$."""
    m_o = positive(orbiting_mass, "orbiting_mass")
    m_c = positive(central_mass, "central_mass")
    r_q = positive(r, "r")
    return constants.G * m_o * m_c / (2 * r_q)


def potential_energy(orbiting_mass, central_mass, r):
    """Potential energy of a circular orbit: $U = -G M m / r = -2K$."""
    return -2 * kinetic_energy(orbiting_mass, central_mass, r)


def total_energy(orbiting_mass, central_mass, r):
    """Total mechanical energy of a circular orbit:
    $E = K + U = -G M m / (2 r)$ (negative: the orbit is bound)."""
    return -kinetic_energy(orbiting_mass, central_mass, r)
