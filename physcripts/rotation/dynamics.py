r"""Newton's second law for rotation (OpenStax vol. 1, ch. 10.7)."""

from ._validate import (
    angular_acceleration as validate_angular_acceleration,
    moment_of_inertia,
    quantity,
)


def angular_acceleration(net_torque, inertia):
    r"""Return $\alpha=\tau_{net}/I$."""
    tau = quantity(net_torque, "newton*meter", "net_torque")
    I = moment_of_inertia(inertia, positive=True)
    return (tau / I).to("radian / second**2")


def required_torque(inertia, alpha):
    r"""Return the torque $\tau=I\alpha$ required for an angular acceleration."""
    I = moment_of_inertia(inertia, positive=True)
    angular_alpha = validate_angular_acceleration(alpha)
    return (I * angular_alpha).to("newton*meter")


# Descriptive aliases for callers that prefer explicit names.
angular_acceleration_from_torque = angular_acceleration
angular_acceleration_from_net_torque = angular_acceleration


__all__ = [
    "angular_acceleration",
    "angular_acceleration_from_torque",
    "angular_acceleration_from_net_torque",
    "required_torque",
]
