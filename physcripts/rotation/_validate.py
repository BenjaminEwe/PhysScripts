r"""Shared validation helpers for fixed-axis rotation."""

from .._validate import (
    angle,
    angular_acceleration,
    angular_velocity,
    moment_of_inertia,
    positive_time,
    quantity,
    sequence,
)
from ..errors import InconsistentDataError
from ..units import Q_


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
