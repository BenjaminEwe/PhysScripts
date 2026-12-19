"""Shared validation helpers for angular momentum and rolling motion."""

import math

from .._validate import (
    angle,
    angular_acceleration,
    angular_velocity,
    moment_of_inertia,
    positive_time,
    quantity,
    sequence,
)
from ..errors import PhyscriptsError
from ..units import Q_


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
