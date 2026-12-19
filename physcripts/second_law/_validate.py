"""Input validation helpers for the second law of thermodynamics."""

from __future__ import annotations

from ..errors import PhyscriptsError
from ..units import Q_, q


def quantity(value, unit, name, positive=False, nonnegative=False, nonzero=False):
    """Parse and validate a physical quantity with explicit units."""
    try:
        result = q(value)
    except Exception as exc:
        raise PhyscriptsError(f"{name} could not be parsed: {value!r}") from exc
    try:
        result = result.to(unit)
    except Exception as exc:
        raise PhyscriptsError(
            f"{name} must have units of {unit}, got {result:~P}"
        ) from exc
    if positive and result.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    if nonzero and result.magnitude == 0:
        raise PhyscriptsError(f"{name} must be nonzero")
    return result


def dimensionless(value, name, nonnegative=False):
    """Parse and validate a dimensionless quantity."""
    try:
        result = q(value)
    except Exception as exc:
        raise PhyscriptsError(f"{name} could not be parsed: {value!r}") from exc
    result = result.to_base_units()
    if result.units != Q_(1, "").units:
        raise PhyscriptsError(f"{name} must be dimensionless, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    return result
