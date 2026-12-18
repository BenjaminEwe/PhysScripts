"""Classical kinetic energy (OpenStax University Physics vol. 1, ch. 7.2)."""

from ..errors import InconsistentDataError, InsufficientDataError
from ._validate import quantity


def kinetic(mass, speed):
    """Return $K=\\tfrac12mv^2$ for a particle of ``mass`` and ``speed``."""
    m = quantity(mass, "kg", "mass", positive=True)
    v = quantity(speed, "m/s", "speed", nonnegative=True)
    return (0.5 * m * v**2).to("J")


def from_momentum(mass, momentum):
    """Return $K=p^2/(2m)$; the sign of the momentum does not affect energy."""
    m = quantity(mass, "kg", "mass", positive=True)
    p = quantity(momentum, "kg*m/s", "momentum")
    return (p**2 / (2 * m)).to("J")


def system(masses, speeds):
    """Sum the kinetic energies of particles with the given masses and speeds."""
    try:
        mass_values = tuple(masses)
        speed_values = tuple(speeds)
    except TypeError as exc:
        raise InsufficientDataError("masses and speeds must be sequences") from exc
    if not mass_values or not speed_values:
        raise InsufficientDataError("at least one particle is required")
    if len(mass_values) != len(speed_values):
        raise InconsistentDataError("masses and speeds must have the same length")
    total = kinetic(mass_values[0], speed_values[0])
    for mass, speed in zip(mass_values[1:], speed_values[1:]):
        total = total + kinetic(mass, speed)
    return total.to("J")


def relative(mass, velocity, frame_velocity):
    """Return kinetic energy in a frame moving at ``frame_velocity``.

    Both velocities are signed one-dimensional components in the same original
    frame. The relative velocity is $v-v_{frame}$.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    v = quantity(velocity, "m/s", "velocity")
    frame = quantity(frame_velocity, "m/s", "frame_velocity")
    return (0.5 * m * (v - frame) ** 2).to("J")
