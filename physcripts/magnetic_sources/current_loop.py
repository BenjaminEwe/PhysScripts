r"""Magnetic field of a current loop (OpenStax University Physics vol. 2, ch. 12.4).

A circular loop of $N$ turns and radius $R$ carrying current $I$ produces:

- At the center: $B = \mu_0 N I / (2R)$
- On the axis at distance $x$ from the center:
  $B = \mu_0 N I R^2 / (2(R^2 + x^2)^{3/2})$

All functions return magnitudes; direction is along the axis (right-hand rule)
and is not computed here.
"""

import math

from .._validate import positive, nonnegative
from . import constants


def field_at_center(current, radius, turns=1):
    r"""Magnetic field at the center of a current loop:
    $B = \mu_0 N I / (2R)$."""
    i = nonnegative(current, "current")
    r = positive(radius, "radius")
    n = positive(turns, "turns")
    return (constants.MU_0 * n * i / (2 * r)).to("T")


def field_on_axis(current, radius, distance, turns=1):
    r"""Magnetic field on the axis of a current loop at distance $x$ from center:
    $B = \mu_0 N I R^2 / (2(R^2 + x^2)^{3/2})$."""
    i = nonnegative(current, "current")
    r = positive(radius, "radius")
    x = nonnegative(distance, "distance")
    n = positive(turns, "turns")
    numerator = constants.MU_0 * n * i * r ** 2
    denominator = 2 * (r ** 2 + x ** 2) ** 1.5
    return (numerator / denominator).to("T")


def current_from_center_field(field_magnitude, radius, turns=1):
    r"""Current in a loop given the field at its center:
    $I = 2 R B / (\mu_0 N)$."""
    b = positive(field_magnitude, "field")
    r = positive(radius, "radius")
    n = positive(turns, "turns")
    return (2 * r * b / (constants.MU_0 * n)).to("A")


def radius_from_center_field(field_magnitude, current, turns=1):
    r"""Radius of a loop given the field at its center and current:
    $R = \mu_0 N I / (2 B)$."""
    b = positive(field_magnitude, "field")
    i = positive(current, "current")
    n = positive(turns, "turns")
    return (constants.MU_0 * n * i / (2 * b)).to("m")


__all__ = [
    "field_at_center",
    "field_on_axis",
    "current_from_center_field",
    "radius_from_center_field",
]
