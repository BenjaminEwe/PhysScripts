"""Shared input validation for the gravitation chapter.

Following agents/implementation.md: fail hard on physically invalid input instead of
guessing.
"""

from .._validate import nonnegative, positive
from ..units import Q_


ZERO_SPEED = Q_(0, "m/s")
