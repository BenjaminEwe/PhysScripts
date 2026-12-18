"""Tension in ropes and cables (ch. 5.6).

A flexible connector (rope, string, cable) can only pull along its length.
For a mass ``m`` hanging from a rope with upward acceleration ``a`` in
gravity ``g``, the tension is $T = m (g + a)$; at rest the tension equals
the weight. A negative required tension means the rope goes slack: the
problem has no solution and an error is raised.
"""

from ..errors import PhyscriptsError
from ..units import q
from ._validate import in_unit, positive
from .weight import _g


def vertical_tension(mass, acceleration=0.0, g=None):
    """Tension in a rope pulling a ``mass`` vertically with an upward
    acceleration ``a`` (positive up, negative down): $T = m (g + a)$.
    At rest (``a = 0``) the tension equals the weight."""
    m = positive(mass, "mass")
    g_q = _g(g)
    a = in_unit(acceleration, "m/s**2", "acceleration")
    tension = m * (g_q + a)
    if tension.magnitude < 0:
        raise PhyscriptsError(
            f"a rope cannot push: accelerating {m:~P} downward at {a:~P} "
            f"would require a negative (slack) tension of {tension:~P}"
        )
    return tension


def hanging_tension(mass, g=None):
    """Tension holding a ``mass`` at rest on a rope: $T = m g$."""
    return vertical_tension(mass, 0.0, g)
