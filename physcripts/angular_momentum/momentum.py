r"""Angular momentum of particles and fixed-axis rigid bodies (ch. 11.2)."""

import math

from ..errors import InconsistentDataError, PhyscriptsError
from ..units import Q_
from ._validate import (
    angle,
    angular_velocity as validate_angular_velocity,
    moment_of_inertia as validate_moment_of_inertia,
    positive_time,
    quantity,
    sequence,
    vector,
)


def _cross(position, linear_momentum):
    if len(position) != len(linear_momentum):
        raise InconsistentDataError(
            "position and linear_momentum must have the same dimensions"
        )
    if len(position) == 2:
        position = position + (Q_(0.0, "meter"),)
        linear_momentum = linear_momentum + (Q_(0.0, "kg*m/s"),)
    rx, ry, rz = position
    px, py, pz = linear_momentum
    return (
        (ry * pz - rz * py).to("kg*m**2/s"),
        (rz * px - rx * pz).to("kg*m**2/s"),
        (rx * py - ry * px).to("kg*m**2/s"),
    )


def particle(position, linear_momentum):
    """Return the vector $\\mathbf L=\\mathbf r\\times\\mathbf p$.

    Two-component inputs are embedded in the xy-plane and produce a
    three-component result with zero x and y components where appropriate.
    """
    r = vector(position, "position", "meter")
    p = vector(linear_momentum, "linear_momentum", "kg*m/s")
    return _cross(r, p)


def from_motion(position, mass, velocity):
    """Return a particle's angular momentum from position, mass, and velocity."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    v = vector(velocity, "velocity", "meter / second")
    p = tuple((m * component).to("kg*m/s") for component in v)
    return particle(position, p)


def magnitude(position, linear_momentum, angle_value):
    r"""Return $L=rp\\sin\\theta$ for the angle between position and momentum."""
    r = quantity(position, "meter", "position", nonnegative=True)
    p = quantity(linear_momentum, "kg*m/s", "linear_momentum", nonnegative=True)
    theta = angle(angle_value)
    return abs(r * p * math.sin(theta.to("radian").magnitude)).to("kg*m**2/s")


def speed_from_angular_momentum(
    mass, lever_arm, angular_momentum, angle_value="90 degree"
):
    """Return particle speed from $L=mvr\\sin\\theta$ as a positive magnitude."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(lever_arm, "meter", "lever_arm", positive=True)
    L = quantity(angular_momentum, "kg*m**2/s", "angular_momentum", nonnegative=True)
    theta = angle(angle_value)
    sine = abs(math.sin(theta.to("radian").magnitude))
    if sine == 0:
        raise PhyscriptsError(
            "angular momentum cannot determine speed when the lever arm is parallel to momentum"
        )
    return (L / (m * r * sine)).to("meter / second")


def total(positions, linear_momenta):
    """Sum particle angular-momentum vectors about the same origin."""
    position_values = sequence(positions, "positions")
    momentum_values = sequence(linear_momenta, "linear_momenta")
    if len(position_values) != len(momentum_values):
        raise InconsistentDataError(
            "positions and linear_momenta must have the same length"
        )
    contributions = [
        particle(position, linear_momentum)
        for position, linear_momentum in zip(position_values, momentum_values)
    ]
    return tuple(
        sum(
            (contribution[component] for contribution in contributions),
            Q_(0.0, "kg*m**2/s"),
        ).to("kg*m**2/s")
        for component in range(3)
    )


def rigid_body(moment_of_inertia, angular_velocity):
    r"""Return signed fixed-axis angular momentum $L=I\\omega$."""
    I = validate_moment_of_inertia(moment_of_inertia, positive=True)
    omega = validate_angular_velocity(angular_velocity)
    return (I * omega).to("kg*m**2/s")


def average_torque(
    initial_angular_momentum, final_angular_momentum, elapsed_time
):
    """Return $\\Delta\\mathbf L/\\Delta t$ for scalar or vector angular momenta."""
    dt = positive_time(elapsed_time)
    initial_is_vector = isinstance(initial_angular_momentum, (tuple, list))
    final_is_vector = isinstance(final_angular_momentum, (tuple, list))
    if initial_is_vector != final_is_vector:
        raise InconsistentDataError(
            "initial and final angular momentum must have matching shapes"
        )
    if initial_is_vector:
        initial = vector(
            initial_angular_momentum, "initial_angular_momentum", "kg*m**2/s"
        )
        final = vector(
            final_angular_momentum, "final_angular_momentum", "kg*m**2/s"
        )
        if len(initial) != len(final):
            raise InconsistentDataError(
                "initial and final angular momentum must have matching dimensions"
            )
        return tuple(
            ((final[index] - initial[index]) / dt).to("newton*meter")
            for index in range(len(initial))
        )
    initial = quantity(
        initial_angular_momentum, "kg*m**2/s", "initial_angular_momentum"
    )
    final = quantity(final_angular_momentum, "kg*m**2/s", "final_angular_momentum")
    return ((final - initial) / dt).to("newton*meter")


__all__ = [
    "particle",
    "from_motion",
    "magnitude",
    "speed_from_angular_momentum",
    "total",
    "rigid_body",
    "average_torque",
]
