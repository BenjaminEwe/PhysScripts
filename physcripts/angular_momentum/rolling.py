r"""Rolling motion without and with slipping (OpenStax vol. 1, ch. 11.1)."""

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ._validate import (
    angle,
    angular_acceleration as validate_angular_acceleration,
    angular_velocity as validate_angular_velocity,
    coefficient,
    gravity as validate_gravity,
    incline_angle as validate_incline_angle,
    moment_of_inertia as validate_moment_of_inertia,
    quantity,
)


def center_of_mass_velocity(radius, angular_velocity_value):
    r"""Return the signed rolling velocity $v_{cm}=r\\omega$."""
    r = quantity(radius, "meter", "radius", positive=True)
    omega = validate_angular_velocity(angular_velocity_value)
    return (r * omega).to("meter / second")


def angular_velocity_from_velocity(radius, center_of_mass_velocity):
    r"""Return the signed angular velocity $\omega=v_{cm}/r$."""
    r = quantity(radius, "meter", "radius", positive=True)
    velocity = quantity(
        center_of_mass_velocity, "meter / second", "center_of_mass_velocity"
    )
    return (velocity / r).to("radian / second")


def center_of_mass_acceleration(radius, angular_acceleration_value):
    r"""Return the signed rolling acceleration $a_{cm}=r\\alpha$."""
    r = quantity(radius, "meter", "radius", positive=True)
    alpha = validate_angular_acceleration(angular_acceleration_value)
    return (r * alpha).to("meter / second**2")


def center_of_mass_displacement(radius, angle_value):
    r"""Return the signed rolling displacement $x_{cm}=r\\theta$."""
    r = quantity(radius, "meter", "radius", positive=True)
    theta = angle(angle_value)
    return (r * theta).to("meter")


def kinetic_energy(mass, radius, moment_of_inertia, center_of_mass_velocity):
    r"""Return total rolling energy $K=\\frac12mv^2+\\frac12I(v/r)^2$."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia)
    velocity = quantity(
        center_of_mass_velocity, "meter / second", "center_of_mass_velocity"
    )
    omega = velocity / r
    return (0.5 * m * velocity**2 + 0.5 * I * omega**2).to("joule")


def speed_from_height(mass, radius, moment_of_inertia, height, gravity=None):
    r"""Return the speed after rolling from rest through a height drop.

    The result follows from $mgh=\\frac12(m+I/r^2)v^2$. The height is a
    nonnegative drop, and ``gravity`` defaults to standard Earth gravity.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia)
    h = quantity(height, "meter", "height", nonnegative=True)
    g = validate_gravity(gravity)
    denominator = 1 + I / (m * r**2)
    speed_squared = 2 * g * h / denominator
    return (speed_squared**0.5).to("meter / second")


def incline_acceleration(
    mass, radius, moment_of_inertia, incline_angle, gravity=None
):
    r"""Return acceleration down an incline for rolling without slipping.

    For $a=g\\sin\\theta/(1+I/(mr^2))$, positive is down the slope. The
    incline angle is measured from the horizontal.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia)
    theta = validate_incline_angle(incline_angle)
    g = validate_gravity(gravity)
    denominator = 1 + I / (m * r**2)
    return (g * math.sin(theta.magnitude) / denominator).to("meter / second**2")


def static_friction(
    mass, radius, moment_of_inertia, incline_angle, gravity=None
):
    r"""Return the static-friction magnitude needed for rolling without slipping.

    For an object rolling down an incline, $f_s=Ia/r^2$, where $a$ is the
    no-slip acceleration from :func:`incline_acceleration`.
    """
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia)
    acceleration = incline_acceleration(
        mass, radius, I, incline_angle, gravity=gravity
    )
    return (I * acceleration / r**2).to("newton")


def slipping_incline_accelerations(
    mass,
    radius,
    moment_of_inertia,
    incline_angle,
    kinetic_coefficient,
    gravity=None,
):
    """Return linear and angular accelerations for a body sliding down an incline.

    The linear result is signed positive down the slope and includes kinetic
    friction. The angular result is the positive magnitude produced by kinetic
    friction in the no-slip rolling sense. This assumes the body is already
    sliding down; a negative linear result means it is slowing down.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia, positive=True)
    theta = validate_incline_angle(incline_angle)
    mu = coefficient(kinetic_coefficient, "kinetic_coefficient")
    g = validate_gravity(gravity)
    normal = m * g * math.cos(theta.magnitude)
    friction = mu * normal
    linear = (m * g * math.sin(theta.magnitude) - friction) / m
    angular = friction * r / I
    return ResultTable({
        "linear": linear.to("meter / second**2"),
        "angular": angular.to("radian / second**2"),
    })


def horizontal_slipping_accelerations(
    mass,
    radius,
    moment_of_inertia,
    initial_velocity,
    initial_angular_velocity,
    kinetic_coefficient,
    gravity=None,
):
    """Return accelerations for a body sliding on a horizontal rough surface.

    ``initial_velocity`` and ``initial_angular_velocity`` use the signed
    no-slip convention $v=r\\omega$. Kinetic friction opposes the contact
    point's slip velocity $v-r\\omega$; the returned dictionary contains
    signed `linear` and `angular` accelerations.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    I = validate_moment_of_inertia(moment_of_inertia, positive=True)
    velocity = quantity(
        initial_velocity, "meter / second", "initial_velocity"
    )
    omega = validate_angular_velocity(
        initial_angular_velocity, "initial_angular_velocity"
    )
    mu = coefficient(kinetic_coefficient, "kinetic_coefficient")
    g = validate_gravity(gravity)
    slip = velocity - r * omega
    if slip.magnitude == 0:
        raise PhyscriptsError(
            "the initial motion already satisfies rolling without slipping"
        )
    direction = 1 if slip.magnitude > 0 else -1
    linear = -direction * mu * g
    angular = direction * mu * m * g * r / I
    return ResultTable({
        "linear": linear.to("meter / second**2"),
        "angular": angular.to("radian / second**2"),
    })


__all__ = [
    "center_of_mass_velocity",
    "angular_velocity_from_velocity",
    "center_of_mass_acceleration",
    "center_of_mass_displacement",
    "kinetic_energy",
    "speed_from_height",
    "incline_acceleration",
    "static_friction",
    "slipping_incline_accelerations",
    "horizontal_slipping_accelerations",
]
