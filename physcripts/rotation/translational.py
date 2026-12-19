r"""Relations between angular and translational quantities (ch. 10.3)."""

import math

from ..results import ResultTable
from ..units import Q_
from ..kinematics_2d import circular
from ._validate import angle, angular_acceleration, angular_velocity, quantity


def arc_length(radius, angle_value):
    r"""Return the arc-length magnitude $s=r|\theta|$ at a fixed radius."""
    r = quantity(radius, "meter", "radius", positive=True)
    theta = angle(angle_value)
    return abs(r * theta).to("meter")


def tangential_speed(radius, angular_velocity_value):
    r"""Return tangential speed $v=r\\omega$ using the circular-motion helper."""
    r = quantity(radius, "meter", "radius", positive=True)
    omega = angular_velocity(angular_velocity_value)
    return circular.speed(radius=r, angular_velocity=omega).to("meter / second")


def tangential_acceleration(radius, angular_acceleration_value):
    r"""Return signed tangential acceleration $a_t=r\\alpha$."""
    r = quantity(radius, "meter", "radius", positive=True)
    alpha = angular_acceleration(angular_acceleration_value)
    return (r * alpha).to("meter / second**2")


def centripetal_acceleration(radius, angular_velocity_value):
    r"""Return centripetal acceleration $a_c=r\\omega^2$."""
    r = quantity(radius, "meter", "radius", positive=True)
    omega = angular_velocity(angular_velocity_value)
    return circular.centripetal_acceleration(
        radius=r, angular_velocity=omega
    ).to("meter / second**2")


def radius_from_acceleration(centripetal_acceleration_value, angular_velocity_value):
    r"""Return radius from $a_c$ and $\omega$, reusing the circular-motion solver."""
    a_c = quantity(
        centripetal_acceleration_value,
        "meter / second**2",
        "centripetal_acceleration",
        positive=True,
    )
    omega = angular_velocity(angular_velocity_value)
    return circular.radius(
        centripetal_acceleration=a_c, angular_velocity=omega
    ).to("meter")


def total_acceleration(radius, angular_velocity_value, angular_acceleration_value):
    r"""Return tangential, centripetal, total acceleration and direction.

    The direction is the signed angle from the inward centripetal direction
    toward the tangential direction; a negative value means the tangential
    component opposes the positive angular direction.
    """
    a_t = tangential_acceleration(radius, angular_acceleration_value)
    a_c = centripetal_acceleration(radius, angular_velocity_value)
    at_value = a_t.to("meter / second**2").magnitude
    ac_value = a_c.to("meter / second**2").magnitude
    return ResultTable({
        "tangential": a_t,
        "centripetal": a_c,
        "tangential_magnitude": abs(a_t),
        "centripetal_magnitude": a_c,
        "magnitude": Q_(math.hypot(at_value, ac_value), "meter / second**2"),
        "direction": Q_(math.atan2(at_value, ac_value), "radian"),
    })


__all__ = [
    "arc_length",
    "tangential_speed",
    "tangential_acceleration",
    "centripetal_acceleration",
    "radius_from_acceleration",
    "total_acceleration",
]
