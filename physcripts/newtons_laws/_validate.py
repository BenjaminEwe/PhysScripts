"""Shared input validation for the Newton's laws chapter.

Following Implementation.md: fail hard on physically invalid input instead
of guessing.
"""

from pint.util import UnitsContainer

from ..errors import PhyscriptsError
from ..units import Q_, q, ureg

import numbers


def drop_radians(quantity):
    """Re-express a quantity whose units contain radians without them (the
    radian is dimensionless, so this changes the display, not the value):
    ``25 rad/s`` becomes ``25 / s``."""
    units = quantity.units._units
    if "radian" not in units:
        return quantity
    cleaned = UnitsContainer(
        {name: power for name, power in units.items() if name != "radian"}
    )
    return Q_(quantity.magnitude, ureg.Unit(cleaned))


def positive(value, name):
    """Coerce ``value`` to a Quantity in base units and require it to be
    strictly positive."""
    quantity = q(value).to_base_units()
    if quantity.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {quantity:~P}")
    return drop_radians(quantity)


def nonnegative(value, name):
    """Coerce ``value`` to a Quantity in base units and require it to be
    nonnegative."""
    quantity = q(value).to_base_units()
    if quantity.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {quantity:~P}")
    return drop_radians(quantity)


def in_unit(value, unit, name):
    """Coerce ``value`` to a Quantity of ``unit``; a plain number is taken
    to be already expressed in that unit. Use this for parameters where a
    bare number is meaningful, e.g. accelerations in m/s²."""
    if isinstance(value, numbers.Real):
        return Q_(value, unit)
    return q(value).to(unit)
