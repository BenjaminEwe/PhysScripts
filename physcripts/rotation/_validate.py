r"""Shared validation helpers for fixed-axis rotation."""

from ..errors import (
    InconsistentDataError,
    InsufficientDataError,
    PhyscriptsError,
    ZeroIntervalError,
)
from ..units import Q_, q


def quantity(value, unit, name, *, positive=False, nonnegative=False):
    r"""Convert a scalar to ``unit`` and apply a magnitude check."""
    try:
        result = q(value).to(unit)
    except PhyscriptsError:
        raise
    except Exception as exc:
        raise PhyscriptsError(
            f"{name} must have units of {unit}, got {value!r}"
        ) from exc
    if positive and result.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    return result


def angle(value, name="angle"):
    return quantity(value, "radian", name)


def angular_velocity(value, name="angular_velocity"):
    return quantity(value, "radian / second", name)


def angular_acceleration(value, name="angular_acceleration"):
    return quantity(value, "radian / second**2", name)


def moment_of_inertia(value, name="moment_of_inertia", *, positive=False):
    return quantity(value, "kg*m**2", name, positive=positive, nonnegative=not positive)


def positive_time(value, name="elapsed_time"):
    result = quantity(value, "second", name)
    if result.magnitude <= 0:
        raise ZeroIntervalError(f"{name} must be positive, got {result:~P}")
    return result


def sequence(value, name):
    r"""Return a nonempty tuple from a sequence input."""
    if isinstance(value, (str, Q_)) or not hasattr(value, "__len__"):
        raise InsufficientDataError(f"{name} must be a sequence")
    try:
        result = tuple(value)
    except Exception as exc:
        raise InsufficientDataError(f"{name} must be a sequence") from exc
    if not result:
        raise InsufficientDataError(f"{name} must contain at least one entry")
    return result


def vector(value, name, unit):
    r"""Return a two- or three-component vector of quantities."""
    if isinstance(value, (str, Q_)) or not hasattr(value, "__len__"):
        raise InconsistentDataError(f"{name} must be a component vector")
    components = tuple(value)
    if len(components) not in (2, 3):
        raise InconsistentDataError(
            f"{name} must have 2 or 3 components, got {len(components)}"
        )
    return tuple(
        quantity(component, unit, f"{name}[{index}]")
        for index, component in enumerate(components)
    )
