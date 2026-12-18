"""Shared input validation for the gravitation chapter.

Following Implementation.md: fail hard on physically invalid input instead of
guessing.
"""

from ..errors import PhyscriptsError
from ..units import Q_, q


def positive(value, name):
    """Coerce ``value`` to a Quantity in base units and require it to be
    strictly positive. Base units keep results clean when inputs arrive in
    km, hours, days, ... (no fractional leftover powers)."""
    quantity = q(value).to_base_units()
    if quantity.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {quantity:~P}")
    return quantity


def nonnegative(value, name):
    """Coerce ``value`` to a Quantity in base units and require it to be
    nonnegative."""
    quantity = q(value).to_base_units()
    if quantity.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {quantity:~P}")
    return quantity


ZERO_SPEED = Q_(0, "m/s")
