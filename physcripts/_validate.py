"""Validation helpers shared by multiple physics chapters."""

from pint.util import UnitsContainer

from .errors import InsufficientDataError, PhyscriptsError, ZeroIntervalError
from .units import Q_, q, ureg


def drop_radians(quantity):
    """Remove radians from a quantity's display without changing its value."""
    units = quantity.units._units
    if "radian" not in units:
        return quantity
    cleaned = UnitsContainer(
        {name: power for name, power in units.items() if name != "radian"}
    )
    return Q_(quantity.magnitude, ureg.Unit(cleaned))


def quantity(
    value,
    unit,
    name,
    *,
    positive=False,
    nonnegative=False,
    nonzero=False,
    preserve_errors=True,
):
    """Convert a value to ``unit`` and apply optional magnitude checks.

    ``preserve_errors`` keeps chapter-specific exception behavior intact while
    allowing all chapters to share the conversion and validation logic.
    """
    try:
        result = q(value).to(unit)
    except Exception as exc:
        if preserve_errors and isinstance(exc, PhyscriptsError):
            raise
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


def positive(value, name, *, strip_radians=False):
    """Return a base-unit quantity, requiring a strictly positive value."""
    result = q(value).to_base_units()
    if result.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {result:~P}")
    return drop_radians(result) if strip_radians else result


def nonnegative(value, name, *, strip_radians=False):
    """Return a base-unit quantity, requiring a nonnegative value."""
    result = q(value).to_base_units()
    if result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    return drop_radians(result) if strip_radians else result


def positive_drop_radians(value, name):
    """Positive base-unit quantity with radians removed from its display."""
    return positive(value, name, strip_radians=True)


def nonnegative_drop_radians(value, name):
    """Nonnegative base-unit quantity with radians removed from its display."""
    return nonnegative(value, name, strip_radians=True)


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


def angle(value, name="angle"):
    return quantity(value, "radian", name)


def angular_velocity(value, name="angular_velocity"):
    return quantity(value, "radian / second", name)


def angular_acceleration(value, name="angular_acceleration"):
    return quantity(value, "radian / second**2", name)


def moment_of_inertia(value, name="moment_of_inertia", *, positive=False):
    return quantity(
        value,
        "kg*m**2",
        name,
        positive=positive,
        nonnegative=not positive,
    )


def positive_time(value, name="elapsed_time"):
    result = quantity(value, "second", name)
    if result.magnitude <= 0:
        raise ZeroIntervalError(f"{name} must be positive, got {result:~P}")
    return result
