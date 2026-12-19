r"""Conservation of angular momentum (OpenStax vol. 1, ch. 11.3)."""

import math

from ..errors import UnreachableError
from ..units import Q_
from ._validate import (
    angular_velocity as validate_angular_velocity,
    gravity as validate_gravity,
    moment_of_inertia as validate_moment_of_inertia,
    quantity,
)


def final_angular_velocity(
    initial_moment_of_inertia, initial_angular_velocity, final_moment_of_inertia
):
    r"""Return $\omega_f=I_i\\omega_i/I_f$ for zero external torque."""
    initial_I = validate_moment_of_inertia(
        initial_moment_of_inertia, "initial_moment_of_inertia", positive=True
    )
    initial_omega = validate_angular_velocity(initial_angular_velocity)
    final_I = validate_moment_of_inertia(
        final_moment_of_inertia, "final_moment_of_inertia", positive=True
    )
    return (initial_I * initial_omega / final_I).to("radian / second")


def angular_velocity_from_angular_momentum(
    angular_momentum, final_moment_of_inertia
):
    r"""Return $\omega=L/I$ for a fixed-axis system."""
    L = quantity(angular_momentum, "kg*m**2/s", "angular_momentum")
    I = validate_moment_of_inertia(
        final_moment_of_inertia, "final_moment_of_inertia", positive=True
    )
    return (L / I).to("radian / second")


def kinetic_energy_ratio(initial_moment_of_inertia, final_moment_of_inertia):
    r"""Return $K_f/K_i=I_i/I_f$ for nonzero conserved angular momentum."""
    initial_I = validate_moment_of_inertia(
        initial_moment_of_inertia, "initial_moment_of_inertia", positive=True
    )
    final_I = validate_moment_of_inertia(
        final_moment_of_inertia, "final_moment_of_inertia", positive=True
    )
    return (initial_I / final_I).to("dimensionless")


def kinetic_energy_lost_fraction(
    initial_moment_of_inertia, final_moment_of_inertia
):
    """Return $1-K_f/K_i$; negative values indicate an energy gain."""
    ratio = kinetic_energy_ratio(initial_moment_of_inertia, final_moment_of_inertia)
    return (1 - ratio).to("dimensionless")


def revolutions_during_drop(
    initial_moment_of_inertia,
    initial_angular_velocity,
    final_moment_of_inertia,
    initial_height,
    final_height,
    gravity=None,
):
    """Return revolutions completed while falling horizontally through a height drop.

    Angular momentum is conserved during the fall, and the time is obtained
    from $t=\\sqrt{2(h_i-h_f)/g}$ with zero initial vertical velocity.
    """
    initial_h = quantity(initial_height, "meter", "initial_height", nonnegative=True)
    final_h = quantity(final_height, "meter", "final_height", nonnegative=True)
    if initial_h.magnitude < final_h.to("meter").magnitude:
        raise UnreachableError("initial_height must be at least final_height for a drop")
    g = validate_gravity(gravity)
    omega = final_angular_velocity(
        initial_moment_of_inertia, initial_angular_velocity, final_moment_of_inertia
    )
    elapsed = (2 * (initial_h - final_h) / g) ** 0.5
    angle = omega * elapsed
    return Q_(angle.to("radian").magnitude / (2 * math.pi), "turn")


__all__ = [
    "final_angular_velocity",
    "angular_velocity_from_angular_momentum",
    "kinetic_energy_ratio",
    "kinetic_energy_lost_fraction",
    "revolutions_during_drop",
]
