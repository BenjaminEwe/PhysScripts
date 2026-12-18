r"""Rotational position, velocity, and acceleration (OpenStax vol. 1, ch. 10.1)."""

from ._validate import angle, angular_velocity, positive_time


def angular_displacement(initial_angle, final_angle):
    r"""Return the signed angular displacement $\Delta\theta=\theta_f-\theta_i$."""
    initial = angle(initial_angle, "initial_angle")
    final = angle(final_angle, "final_angle")
    return (final - initial).to("radian")


def average_angular_velocity(initial_angle, final_angle, elapsed_time):
    r"""Return average angular velocity over a strictly positive time interval."""
    dt = positive_time(elapsed_time)
    return (angular_displacement(initial_angle, final_angle) / dt).to("radian / second")


def average_angular_acceleration(
    initial_angular_velocity, final_angular_velocity, elapsed_time
):
    r"""Return average angular acceleration $\alpha=(omega_f-omega_i)/\Delta t$."""
    dt = positive_time(elapsed_time)
    initial = angular_velocity(initial_angular_velocity, "initial_angular_velocity")
    final = angular_velocity(final_angular_velocity, "final_angular_velocity")
    return ((final - initial) / dt).to("radian / second**2")


def revolutions(angle_value):
    r"""Convert an angle to revolutions (one revolution is $2\pi$ radians)."""
    return angle(angle_value).to("revolution")


__all__ = [
    "angular_displacement",
    "average_angular_velocity",
    "average_angular_acceleration",
    "revolutions",
]
