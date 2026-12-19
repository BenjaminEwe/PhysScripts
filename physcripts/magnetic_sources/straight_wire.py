r"""Magnetic field due to a long straight current-carrying wire
(OpenStax University Physics vol. 2, ch. 12.2).

A long straight wire carrying current $I$ produces a magnetic field at distance
$R$ from the wire of magnitude $B = \mu_0 I / (2\pi R)$. The field lines are
concentric circles around the wire; direction is given by the right-hand rule
and is not computed here.

All functions return magnitudes.
"""

import math

from .._validate import positive, nonnegative
from . import constants


def field(current, distance):
    r"""Magnetic field magnitude at distance $R$ from a long straight wire:
    $B = \mu_0 I / (2\pi R)$."""
    i = nonnegative(current, "current")
    r = positive(distance, "distance")
    return (constants.MU_0 * i / (2 * math.pi * r)).to("T")


def current_from_field(field_magnitude, distance):
    r"""Current in a long straight wire given the field at distance $R$:
    $I = 2\pi R B / \mu_0$."""
    b = positive(field_magnitude, "field")
    r = positive(distance, "distance")
    return (2 * math.pi * r * b / constants.MU_0).to("A")


def distance_from_field(field_magnitude, current):
    r"""Distance from a long straight wire given the field and current:
    $R = \mu_0 I / (2\pi B)$."""
    b = positive(field_magnitude, "field")
    i = positive(current, "current")
    return (constants.MU_0 * i / (2 * math.pi * b)).to("m")


__all__ = ["field", "current_from_field", "distance_from_field"]
