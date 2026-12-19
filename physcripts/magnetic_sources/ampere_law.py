r"""Ampère's law applications: solenoid and toroid
(OpenStax University Physics vol. 2, ch. 12.6–12.7).

A long solenoid with $n = N/L$ turns per unit length carrying current $I$
produces a uniform field inside: $B = \mu_0 n I$.

A toroid with $N$ total windings carrying current $I$ produces a field inside
at distance $r$ from the center: $B = \mu_0 N I / (2\pi r)$.

All functions return magnitudes.
"""

import math

from .._validate import positive, nonnegative
from . import constants


def solenoid_field(current, turns_per_length):
    r"""Magnetic field inside a long solenoid:
    $B = \mu_0 n I$ where $n$ is turns per unit length."""
    i = nonnegative(current, "current")
    n = positive(turns_per_length, "turns_per_length")
    return (constants.MU_0 * n * i).to("T")


def solenoid_field_from_total(current, turns, length):
    r"""Magnetic field inside a solenoid from total turns and length:
    $B = \mu_0 (N/L) I$."""
    i = nonnegative(current, "current")
    n_turns = positive(turns, "turns")
    length = positive(length, "length")
    n = n_turns / length
    return (constants.MU_0 * n * i).to("T")


def solenoid_current_from_field(field_magnitude, turns_per_length):
    r"""Current in a solenoid given the interior field:
    $I = B / (\mu_0 n)$."""
    b = positive(field_magnitude, "field")
    n = positive(turns_per_length, "turns_per_length")
    return (b / (constants.MU_0 * n)).to("A")


def toroid_field(current, turns, radius):
    r"""Magnetic field inside a toroid at distance $r$ from the center:
    $B = \mu_0 N I / (2\pi r)$."""
    i = nonnegative(current, "current")
    n = positive(turns, "turns")
    r = positive(radius, "radius")
    return (constants.MU_0 * n * i / (2 * math.pi * r)).to("T")


def toroid_current_from_field(field_magnitude, turns, radius):
    r"""Current in a toroid given the interior field at radius $r$:
    $I = 2\pi r B / (\mu_0 N)$."""
    b = positive(field_magnitude, "field")
    n = positive(turns, "turns")
    r = positive(radius, "radius")
    return (2 * math.pi * r * b / (constants.MU_0 * n)).to("A")


__all__ = [
    "solenoid_field",
    "solenoid_field_from_total",
    "solenoid_current_from_field",
    "toroid_field",
    "toroid_current_from_field",
]
