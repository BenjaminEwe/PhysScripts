"""Shared validation and small vector helpers for chapter 9."""

from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError
from ..units import Q_, q


def is_vector(value):
    """Return whether ``value`` is a component sequence rather than a scalar."""
    return not isinstance(value, (str, Q_)) and hasattr(value, "__len__")


def quantity(value, unit, name, *, positive=False, nonnegative=False):
    """Convert a scalar input to ``unit`` and apply a magnitude check."""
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
    return result


def as_vector_or_scalar(value, name, unit):
    """Return a scalar Quantity or a two/three-component tuple of Quantities."""
    if not is_vector(value):
        return quantity(value, unit, name)
    try:
        components = tuple(value)
    except Exception as exc:
        raise InconsistentDataError(f"{name} must be a scalar or component vector") from exc
    if len(components) not in (2, 3):
        raise InconsistentDataError(
            f"{name} must have 2 or 3 components, got {len(components)}"
        )
    return tuple(
        quantity(component, unit, f"{name}[{index}]")
        for index, component in enumerate(components)
    )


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


def total_mass(masses):
    """Validate a mass sequence and return its sum in kilograms."""
    values = sequence(masses, "masses")
    result = Q_(0.0, "kg")
    for index, mass in enumerate(values):
        result = result + quantity(mass, "kg", f"masses[{index}]", positive=True)
    return result


def _combine(left, right, operation, name):
    """Add or subtract scalars/vectors without mixing their shapes."""
    left_vector = is_vector(left)
    right_vector = is_vector(right)
    if left_vector != right_vector:
        raise InconsistentDataError(f"{name} must have matching scalar/vector shapes")
    if left_vector:
        if len(left) != len(right):
            raise InconsistentDataError(f"{name} must have matching dimensions")
        try:
            return tuple(operation(a, b) for a, b in zip(left, right))
        except Exception as exc:
            raise InconsistentDataError(f"{name} have incompatible units") from exc
    try:
        return operation(left, right)
    except Exception as exc:
        raise InconsistentDataError(f"{name} have incompatible units") from exc


def sum_values(values, name="values"):
    """Sum a nonempty sequence of scalars or identically shaped vectors."""
    values = tuple(values)
    if not values:
        raise InsufficientDataError(f"{name} must not be empty")
    result = values[0]
    for value in values[1:]:
        result = _combine(result, value, lambda a, b: a + b, name)
    return result


def subtract_values(left, right, name="values"):
    """Subtract two scalars or identically shaped vectors."""
    return _combine(left, right, lambda a, b: a - b, name)


def divide_value(value, divisor, unit, name="value"):
    """Divide a scalar/vector by a scalar and convert the result to ``unit``."""
    try:
        if is_vector(value):
            return tuple((component / divisor).to(unit) for component in value)
        return (value / divisor).to(unit)
    except Exception as exc:
        raise PhyscriptsError(f"cannot divide {name} to obtain units of {unit}") from exc
