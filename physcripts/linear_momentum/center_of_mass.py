"""Center-of-mass position, velocity, and acceleration (ch. 9.6)."""

from ..errors import InconsistentDataError, PhyscriptsError
from ..units import Q_
from ._integrate import adaptive_simpson
from ._validate import (
    as_vector_or_scalar,
    divide_value,
    quantity,
    sequence,
    sum_values,
    total_mass,
)


def _weighted_average(masses, values, unit, name):
    mass_values = sequence(masses, "masses")
    value_values = sequence(values, name)
    if len(mass_values) != len(value_values):
        raise InconsistentDataError("masses and values must have the same length")
    terms = []
    for index, (mass, value) in enumerate(zip(mass_values, value_values)):
        m = quantity(mass, "kg", f"masses[{index}]", positive=True)
        v = as_vector_or_scalar(value, f"{name}[{index}]", unit)
        if isinstance(v, tuple):
            terms.append(tuple(m * component for component in v))
        else:
            terms.append(m * v)
    return divide_value(
        sum_values(terms, f"mass-weighted {name}"),
        total_mass(mass_values),
        unit,
        name,
    )


def position(masses, positions):
    """Return the mass-weighted average position of a particle system.

    Positions may be signed scalar coordinates or two/three-component vectors.
    """
    return _weighted_average(masses, positions, "m", "positions")


def velocity(masses, velocities):
    """Return the center-of-mass velocity ``p_total / M``.

    Scalar and component-vector velocities are supported.
    """
    return _weighted_average(masses, velocities, "m/s", "velocities")


def acceleration(net_force, masses):
    """Return center-of-mass acceleration ``F_net / M``.

    ``net_force`` may be a scalar or a two/three-component vector; internal
    forces are not included because they cancel within the system.
    """
    force = as_vector_or_scalar(net_force, "net_force", "N")
    mass = total_mass(masses)
    return divide_value(force, mass, "m/s**2", "center-of-mass acceleration")


def continuous_position(density, initial_position, final_position):
    """Return the center of mass of a one-dimensional continuous mass distribution.

    ``density`` is a linear mass density in kg/m. It may be a constant Quantity
    or a callable receiving a position Quantity and returning kg/m. The mass
    and first moment are integrated over the supplied nonzero interval using
    adaptive Simpson integration.
    """
    start = quantity(initial_position, "m", "initial_position")
    end = quantity(final_position, "m", "final_position")
    if end.magnitude <= start.magnitude:
        raise PhyscriptsError("continuous center of mass requires a positive interval")

    def density_at(position_m):
        if callable(density):
            try:
                value = density(Q_(position_m, "m"))
            except Exception as exc:
                raise PhyscriptsError(
                    "density(x) must be callable with a position Quantity"
                ) from exc
        else:
            value = density
        return quantity(value, "kg/m", "density", nonnegative=True).magnitude

    a = start.to("m").magnitude
    b = end.to("m").magnitude
    mass_integral = adaptive_simpson(density_at, a, b)
    if abs(mass_integral) <= 1e-12:
        raise PhyscriptsError("continuous mass distribution has zero total mass")
    first_moment = adaptive_simpson(lambda x: x * density_at(x), a, b)
    return Q_(first_moment / mass_integral, "m")


__all__ = ["position", "velocity", "acceleration", "continuous_position"]
