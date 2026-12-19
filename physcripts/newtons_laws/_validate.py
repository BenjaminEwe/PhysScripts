"""Shared input validation for the Newton's laws chapter.

Following agents/implementation.md: fail hard on physically invalid input instead
of guessing.
"""

import numbers

from .._validate import (
    drop_radians,
    nonnegative_drop_radians as nonnegative,
    positive_drop_radians as positive,
)
from ..units import Q_, q


def in_unit(value, unit, name):
    """Coerce ``value`` to a Quantity of ``unit``; a plain number is taken
    to be already expressed in that unit. Use this for parameters where a
    bare number is meaningful, e.g. accelerations in m/s²."""
    if isinstance(value, numbers.Real):
        return Q_(value, unit)
    return q(value).to(unit)
