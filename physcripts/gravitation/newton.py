"""Newton's law of universal gravitation (ch. 13.1).

All functions return magnitudes: the force or field strength a distance r
from a (spherically symmetric) mass. r is the separation of the centres and
must be positive.
"""

from ..units import q
from . import constants
from ._validate import positive


def force(m1, m2, r):
    """Magnitude of the gravitational attraction between two masses:
    $F = G m_1 m_2 / r^2$, with r the separation of their centres."""
    m1 = positive(m1, "m1")
    m2 = positive(m2, "m2")
    r = positive(r, "r")
    return constants.G * m1 * m2 / r**2


def separation(m1, m2, force_between):
    """Separation of two masses that attract each other with the given
    force: $r = \\sqrt{G m_1 m_2 / F}$. The inverse of :func:`force`."""
    m1 = positive(m1, "m1")
    m2 = positive(m2, "m2")
    f = positive(force_between, "force")
    return (constants.G * m1 * m2 / f) ** 0.5


def field(mass, r):
    """Gravitational field strength a distance r from a mass M:
    $g = G M / r^2$."""
    m = positive(mass, "mass")
    r = positive(r, "r")
    return constants.G * m / r**2
