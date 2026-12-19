"""Shared input validation for the temperature and heat chapter."""

from ..errors import InsufficientDataError, PhyscriptsError
from ..units import Q_, q, ureg


def quantity(value, unit, name, *, positive=False, nonnegative=False, nonzero=False):
    """Convert an input to ``unit`` and apply a magnitude check."""
    try:
        result = q(value).to(unit)
    except Exception as exc:
        raise PhyscriptsError(
            f"{name} must have units of {unit}, got {value!r}"
        ) from exc
    if positive and result.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    if nonzero and result.magnitude == 0:
        raise PhyscriptsError(f"{name} must be nonzero")
    return result


def dimensionless(value, name, *, positive=False, nonnegative=False):
    """Return a dimensionless input as a float, rejecting wrong units."""
    try:
        result = q(value).to_base_units()
    except Exception as exc:
        raise PhyscriptsError(f"cannot parse {name}: {value!r}") from exc
    if result.units != ureg.dimensionless:
        raise PhyscriptsError(f"{name} must be dimensionless, got {result:~P}")
    if positive and result.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    return float(result.magnitude)


def sequence(value, name):
    """Return a nonempty tuple from a sequence input."""
    if isinstance(value, (str, Q_)) or not hasattr(value, "__len__"):
        raise InsufficientDataError(f"{name} must be a sequence")
    try:
        result = tuple(value)
    except Exception as exc:
        raise InsufficientDataError(f"{name} must be a sequence") from exc
    if not result:
        raise InsufficientDataError(f"{name} must contain at least one entry")
    return result


__all__ = ["quantity", "dimensionless", "sequence"]
