r"""Torque about a fixed axis (OpenStax vol. 1, ch. 10.6)."""

import math

from ..errors import InconsistentDataError
from ..units import Q_
from ._validate import angle, quantity, sequence, vector as as_vector


def magnitude(lever_arm, force, angle_value="90 degree"):
    r"""Return the scalar torque magnitude $\tau=rF\\sin\\theta$."""
    r = quantity(lever_arm, "meter", "lever_arm", nonnegative=True)
    F = quantity(force, "newton", "force", nonnegative=True)
    theta = angle(angle_value, "angle")
    return abs(r * F * math.sin(theta.to("radian").magnitude)).to("newton*meter")


def vector_torque(position, force):
    r"""Return the three-dimensional cross product $\boldsymbol{\\tau}=\\mathbf r\\times\\mathbf F$.

    Two-component inputs are embedded in the xy-plane with zero z components.
    """
    r = as_vector(position, "position", "meter")
    F = as_vector(force, "force", "newton")
    if len(r) != len(F):
        raise InconsistentDataError("position and force must have the same dimensions")
    if len(r) == 2:
        r = r + (Q_(0.0, "meter"),)
        F = F + (Q_(0.0, "newton"),)
    rx, ry, rz = r
    fx, fy, fz = F
    return (
        (ry * fz - rz * fy).to("newton*meter"),
        (rz * fx - rx * fz).to("newton*meter"),
        (rx * fy - ry * fx).to("newton*meter"),
    )


def net(torques):
    r"""Sum scalar torques or identically shaped torque vectors."""
    values = sequence(torques, "torques")
    vector_input = [isinstance(value, (tuple, list)) for value in values]
    if any(vector_input):
        if not all(vector_input):
            raise InconsistentDataError("cannot mix scalar and vector torques")
        dimensions = {len(value) for value in values}
        if len(dimensions) != 1:
            raise InconsistentDataError("torque vectors must have matching dimensions")
        converted = [
            as_vector(value, f"torques[{index}]", "newton*meter")
            for index, value in enumerate(values)
        ]
        return tuple(
            sum((value[component] for value in converted), Q_(0.0, "newton*meter")).to(
                "newton*meter"
            )
            for component in range(len(converted[0]))
        )
    result = Q_(0.0, "newton*meter")
    for index, value in enumerate(values):
        result = result + quantity(value, "newton*meter", f"torques[{index}]")
    return result.to("newton*meter")


# Short alias for callers that prefer torque.vector(...).
vector = vector_torque


__all__ = ["magnitude", "vector", "vector_torque", "net"]
