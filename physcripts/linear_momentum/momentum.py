"""Linear momentum of particles and systems (OpenStax vol. 1, ch. 9.1)."""

from ..errors import InconsistentDataError
from ._validate import (
    as_vector_or_scalar,
    quantity,
    sequence,
    sum_values,
    subtract_values,
)


def momentum(mass, velocity):
    """Return ``p = m v`` for a scalar or two/three-dimensional velocity.

    A scalar velocity gives a scalar momentum. A component vector gives a
    tuple of momentum components, with the same dimension as the velocity.
    Mass must be positive and velocity may be signed in any component.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    v = as_vector_or_scalar(velocity, "velocity", "m/s")
    if isinstance(v, tuple):
        return tuple((m * component).to("kg*m/s") for component in v)
    return (m * v).to("kg*m/s")


def total(masses, velocities):
    """Return the total momentum of a system of particles.

    ``masses`` and ``velocities`` must be nonempty sequences of equal length.
    Scalar and vector systems are supported, but all particles in one call
    must use the same scalar/vector shape and vector dimension.
    """
    mass_values = sequence(masses, "masses")
    velocity_values = sequence(velocities, "velocities")
    if len(mass_values) != len(velocity_values):
        raise InconsistentDataError("masses and velocities must have the same length")
    return sum_values(
        [momentum(mass, velocity) for mass, velocity in zip(mass_values, velocity_values)],
        "total momentum",
    )


def change(mass, initial_velocity, final_velocity):
    """Return the momentum change ``m (v_final - v_initial)``.

    The result has the same scalar or vector shape as the velocities.
    """
    initial = momentum(mass, initial_velocity)
    final = momentum(mass, final_velocity)
    return subtract_values(final, initial, "momentum change")


__all__ = ["momentum", "total", "change"]
