"""Conservation of momentum and collision models (OpenStax vol. 1, ch. 9.3–9.5)."""

from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from . import momentum as momentum_module
from ._validate import (
    as_vector_or_scalar,
    divide_value,
    quantity,
    sequence,
    sum_values,
    subtract_values,
    total_mass,
)


def _kinetic_energy_one(mass, velocity):
    m = quantity(mass, "kg", "mass", positive=True)
    v = as_vector_or_scalar(velocity, "velocity", "m/s")
    if isinstance(v, tuple):
        speed_squared = sum_values(
            [component**2 for component in v], "squared velocity components"
        )
    else:
        speed_squared = v**2
    return (0.5 * m * speed_squared).to("J")


def kinetic_energy(masses, velocities):
    """Return the total classical kinetic energy of a particle system.

    Velocities may be signed scalars or component vectors; vector components
    are squared and summed before multiplying by mass.
    """
    mass_values = sequence(masses, "masses")
    velocity_values = sequence(velocities, "velocities")
    if len(mass_values) != len(velocity_values):
        raise InconsistentDataError("masses and velocities must have the same length")
    return sum_values(
        [
            _kinetic_energy_one(mass, velocity)
            for mass, velocity in zip(mass_values, velocity_values)
        ],
        "kinetic energy",
    ).to("J")


def kinetic_energy_change(masses, initial_velocities, final_velocities):
    """Return final minus initial kinetic energy for a particle system."""
    final = kinetic_energy(masses, final_velocities)
    initial = kinetic_energy(masses, initial_velocities)
    return (final - initial).to("J")


def perfectly_inelastic(masses, initial_velocities):
    """Solve a collision in which all objects stick together.

    Returns a dictionary with the common ``velocity`` and the nonnegative
    ``kinetic_energy_loss``. Momentum is conserved; kinetic energy need not be.
    Scalar and vector initial velocities are supported.
    """
    mass_values = sequence(masses, "masses")
    velocity_values = sequence(initial_velocities, "initial_velocities")
    if len(mass_values) != len(velocity_values):
        raise InconsistentDataError("masses and initial_velocities must have the same length")

    initial_momentum = momentum_module.total(mass_values, velocity_values)
    mass = total_mass(mass_values)
    common_velocity = divide_value(
        initial_momentum, mass, "m/s", "common velocity"
    )
    initial_energy = kinetic_energy(mass_values, velocity_values)
    final_energy = _kinetic_energy_one(mass, common_velocity)
    loss = (initial_energy - final_energy).to("J")
    tolerance = 1e-9 * max(1.0, abs(initial_energy.magnitude))
    if loss.magnitude < -tolerance:
        raise PhyscriptsError("perfectly inelastic collision produced negative energy loss")
    if loss.magnitude < 0:
        loss = Q_(0.0, "J")
    return ResultTable({"velocity": common_velocity, "kinetic_energy_loss": loss})


def elastic_1d(mass1, mass2, initial_velocity1, initial_velocity2):
    """Return final velocities ``(v1_final, v2_final)`` for a 1D elastic collision.

    Both the collision and the velocities are one-dimensional; signed velocities
    indicate direction. The formulas conserve momentum and kinetic energy and
    exclude the trivial no-collision mathematical root.
    """
    m1 = quantity(mass1, "kg", "mass1", positive=True)
    m2 = quantity(mass2, "kg", "mass2", positive=True)
    u1 = quantity(initial_velocity1, "m/s", "initial_velocity1")
    u2 = quantity(initial_velocity2, "m/s", "initial_velocity2")
    total = m1 + m2
    v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / total
    v2 = (2 * m1 * u1 + (m2 - m1) * u2) / total
    return v1.to("m/s"), v2.to("m/s")


def explosion_from_energy(masses, total_kinetic_energy):
    """Solve a one-dimensional two-fragment explosion from rest with known energy.

    Returns a dictionary containing ``velocities`` and ``kinetic_energies``
    tuples. Fragment 2 is assigned the positive direction and fragment 1 the
    negative direction. Momentum conservation and the supplied total kinetic
    energy determine both fragments uniquely.
    """
    mass_values = sequence(masses, "masses")
    if len(mass_values) != 2:
        raise InconsistentDataError("a two-body explosion requires exactly two masses")
    m1 = quantity(mass_values[0], "kg", "masses[0]", positive=True)
    m2 = quantity(mass_values[1], "kg", "masses[1]", positive=True)
    energy = quantity(
        total_kinetic_energy, "J", "total_kinetic_energy", nonnegative=True
    )
    total = m1 + m2
    reduced_mass = m1 * m2 / total
    relative_speed = (2 * energy / reduced_mass).to("m**2/s**2") ** 0.5
    v1 = -(m2 / total) * relative_speed
    v2 = (m1 / total) * relative_speed
    energies = (_kinetic_energy_one(m1, v1), _kinetic_energy_one(m2, v2))
    return ResultTable({
        "velocities": (v1.to("m/s"), v2.to("m/s")),
        "kinetic_energies": tuple(energy_value.to("J") for energy_value in energies),
    })


def remaining_velocity(masses, initial_velocities, final_masses, final_velocities):
    """Solve for the one final velocity marked by ``None`` or ``"unknown"``.

    This is the general component-wise conservation-of-momentum calculation for
    collisions and explosions. All initial velocities, all final masses, and
    every other final velocity must be known. Scalar and vector systems are
    supported, provided their shapes are consistent.
    """
    mass_values = sequence(masses, "masses")
    initial_values = sequence(initial_velocities, "initial_velocities")
    final_mass_values = sequence(final_masses, "final_masses")
    final_values = sequence(final_velocities, "final_velocities")
    lengths = {
        len(mass_values),
        len(initial_values),
        len(final_mass_values),
        len(final_values),
    }
    if len(lengths) != 1:
        raise InconsistentDataError("all collision sequences must have the same length")
    unknown = [
        index
        for index, velocity in enumerate(final_values)
        if velocity is None
        or (isinstance(velocity, str) and velocity.strip().lower() == "unknown")
    ]
    if len(unknown) != 1:
        raise InsufficientDataError(
            "exactly one final velocity must be marked None or 'unknown'"
        )
    unknown_index = unknown[0]
    # Normalize every final mass, including the unknown-velocity fragment.
    final_mass_values = tuple(
        quantity(mass, "kg", f"final_masses[{index}]", positive=True)
        for index, mass in enumerate(final_mass_values)
    )
    initial_momentum = momentum_module.total(mass_values, initial_values)
    known_momenta = [
        momentum_module.momentum(final_mass_values[index], velocity)
        for index, velocity in enumerate(final_values)
        if index != unknown_index
    ]
    if known_momenta:
        remaining_momentum = subtract_values(
            initial_momentum, sum_values(known_momenta, "known final momenta"),
            "remaining momentum",
        )
    else:
        remaining_momentum = initial_momentum
    return divide_value(
        remaining_momentum,
        final_mass_values[unknown_index],
        "m/s",
        "unknown final velocity",
    )


__all__ = [
    "kinetic_energy",
    "kinetic_energy_change",
    "perfectly_inelastic",
    "elastic_1d",
    "explosion_from_energy",
    "remaining_velocity",
]
