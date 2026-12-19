r"""Precession of a gyroscope (OpenStax vol. 1, ch. 11.4)."""

import math

from ..errors import PhyscriptsError
from ._validate import (
    angle,
    angular_velocity as validate_angular_velocity,
    gravity as validate_gravity,
    moment_of_inertia as validate_moment_of_inertia,
    quantity,
)


def gravitational_torque(
    mass, center_of_mass_distance, angle_value="90 degree", gravity=None
):
    r"""Return gravitational torque magnitude $\tau=rMg\sin\theta$."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(
        center_of_mass_distance, "meter", "center_of_mass_distance", nonnegative=True
    )
    theta = angle(angle_value)
    g = validate_gravity(gravity)
    return abs(m * g * r * math.sin(theta.to("radian").magnitude)).to("newton*meter")


def angular_velocity(torque, moment_of_inertia, spin_angular_velocity):
    r"""Return slow-precession angular velocity $\Omega=\tau/(I\omega)$.

    Signed torque and spin values use a consistent axis convention. The spin
    angular velocity must be nonzero.
    """
    tau = quantity(torque, "newton*meter", "torque")
    I = validate_moment_of_inertia(moment_of_inertia, positive=True)
    omega = validate_angular_velocity(spin_angular_velocity, "spin_angular_velocity")
    if omega.magnitude == 0:
        raise PhyscriptsError("spin_angular_velocity must be nonzero")
    return (tau / (I * omega)).to("radian / second")


def period(precession_angular_velocity):
    """Return the positive precession period $T=2\\pi/|\\Omega|$."""
    omega = validate_angular_velocity(
        precession_angular_velocity, "precession_angular_velocity"
    )
    if omega.magnitude == 0:
        raise PhyscriptsError("precession_angular_velocity must be nonzero")
    return (2 * math.pi / abs(omega)).to("second")


def gravitational_angular_velocity(
    mass,
    center_of_mass_distance,
    moment_of_inertia,
    spin_angular_velocity,
    angle_value="90 degree",
    gravity=None,
):
    """Return slow-precession angular velocity for gravitational torque."""
    tau = gravitational_torque(
        mass, center_of_mass_distance, angle_value=angle_value, gravity=gravity
    )
    return angular_velocity(tau, moment_of_inertia, spin_angular_velocity)


__all__ = [
    "gravitational_torque",
    "angular_velocity",
    "period",
    "gravitational_angular_velocity",
]
