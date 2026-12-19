"""Shared input validation for the oscillations chapter.

Following agents/implementation.md: fail hard on physically invalid input instead of
guessing.
"""

from .._validate import (
    drop_radians,
    nonnegative_drop_radians as nonnegative,
    positive_drop_radians as positive,
)
