"""Gravitation near a body's surface (ch. 13.2).

A body of mass M and radius R has surface gravity $g = G M / R^2$; at
altitude h above the surface, $g = G M / (R + h)^2$. The functions also
invert these relations and give the mean density of a uniform body.
"""

import math

from ..errors import UnreachableError
from ..units import q
from . import constants
from ._validate import nonnegative, positive


def surface_g(mass, radius):
    """Gravitational acceleration at the surface: $g = G M / R^2$."""
    m = positive(mass, "mass")
    r = positive(radius, "radius")
    return constants.G * m / r**2


def g_at_altitude(mass, radius, altitude):
    """Gravitational acceleration at altitude h above the surface:
    $g = G M / (R + h)^2$."""
    m = positive(mass, "mass")
    r = positive(radius, "radius")
    h = nonnegative(altitude, "altitude")
    return constants.G * m / (r + h) ** 2


def radius_from_g(mass, g):
    """Radius of a body whose surface gravity is ``g``:
    $R = \\sqrt{G M / g}$. (The inverse of :func:`surface_g`.)"""
    m = positive(mass, "mass")
    g_q = positive(g, "g")
    return (constants.G * m / g_q) ** 0.5


def mass_from_g(radius, g):
    """Mass of a body from its radius and surface gravity:
    $M = g R^2 / G$. (The inverse of :func:`surface_g`.)"""
    r = positive(radius, "radius")
    g_q = positive(g, "g")
    return g_q * r**2 / constants.G


def altitude_for_g(mass, radius, g_target):
    """Altitude at which the field of a body has dropped to ``g_target``:
    $h = \\sqrt{G M / g} - R$.

    Raises :class:`~physcripts.errors.UnreachableError` when ``g_target``
    exceeds the surface gravity (gravity increases downward, never above the
    surface value)."""
    m = positive(mass, "mass")
    r = positive(radius, "radius")
    g_q = positive(g_target, "g_target")
    h = (constants.G * m / g_q) ** 0.5 - r
    if h.magnitude < 0:
        raise UnreachableError(
            f"a surface gravity of {surface_g(m, r):~P} is never reached "
            f"again above the surface (gravity only decreases with altitude)"
        )
    return h


def density_from_g(g, radius):
    """Mean density of a uniform body from its surface gravity:
    $\\rho = 3 g / (4 \\pi G R)$."""
    g_q = positive(g, "g")
    r = positive(radius, "radius")
    return 3 * g_q / (4 * math.pi * constants.G * r)
