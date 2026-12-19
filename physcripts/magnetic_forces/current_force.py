"""Magnetic force on a current-carrying conductor
(OpenStax University Physics vol. 2, ch. 11.4).

A straight wire of length $L$ carrying current $I$ in a magnetic field $B$
experiences a force of magnitude $F = I L B$ when the wire is perpendicular
to the field. The direction is given by the right-hand rule.

All functions return magnitudes.
"""

from .._validate import positive, nonnegative
from ..units import q


def force(current, length, field):
    """Magnitude of the magnetic force on a straight current-carrying wire:
    $F = I L B$ (wire perpendicular to the field)."""
    i = nonnegative(current, "current")
    length = positive(length, "length")
    b = nonnegative(field, "field")
    return (i * length * b).to("N")


def current_from_force(force_magnitude, length, field):
    """Current in a wire given the magnetic force, length, and field:
    $I = F/(L B)$."""
    f = positive(force_magnitude, "force")
    length = positive(length, "length")
    b = positive(field, "field")
    return (f / (length * b)).to("A")


def length_from_force(force_magnitude, current, field):
    """Length of wire given the magnetic force, current, and field:
    $L = F/(I B)$."""
    f = positive(force_magnitude, "force")
    i = positive(current, "current")
    b = positive(field, "field")
    return (f / (i * b)).to("m")


def field_from_force(force_magnitude, current, length):
    """Magnetic field given the force on a current-carrying wire:
    $B = F/(I L)$."""
    f = positive(force_magnitude, "force")
    i = positive(current, "current")
    length = positive(length, "length")
    return (f / (i * length)).to("T")


__all__ = ["force", "current_from_force", "length_from_force", "field_from_force"]
