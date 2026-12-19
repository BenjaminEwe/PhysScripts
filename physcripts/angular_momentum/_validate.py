"""Shared validation helpers for angular momentum and rolling motion."""

import math

from ..errors import InsufficientDataError, PhyscriptsError, ZeroIntervalError
from ..units import Q_, q


def quantity(value, unit, name, *, positive=False, nonnegative=False):
    """Convert a value to ``unit`` and apply a magnitude check."""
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


def gravity(value):
    if value is None:
        return Q_(9.81, "meter / second**2")
    return quantity(value, "meter / second**2", "gravity", positive=True)


def coefficient(value, name="coefficient"):
    return quantity(value, "dimensionless", name, nonnegative=True)


def incline_angle(value):
    theta = angle(value, "incline_angle")
    if theta.magnitude < 0 or theta.magnitude >= math.pi / 2:
        raise PhyscriptsError(
            "incline_angle must be between 0 and 90 degrees (exclusive), "
            f"got {theta:~P}"
        )
    return theta


def positive_time(value, name="elapsed_time"):
    result = quantity(value, "second", name)
    if result.magnitude <= 0:
        raise ZeroIntervalError(f"{name} must be positive, got {result:~P}")
    return result


def sequence(value, name):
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
    if isinstance(value, (str, Q_)) or not hasattr(value, "__len__"):
        raise PhyscriptsError(f"{name} must be a component vector")
    components = tuple(value)
    if len(components) not in (2, 3):
        raise PhyscriptsError(
            f"{name} must have 2 or 3 components, got {len(components)}"
        )
    return tuple(
        quantity(component, unit, f"{name}[{index}]")
        for index, component in enumerate(components)
    )
