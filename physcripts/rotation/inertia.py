r"""Moments of inertia and rotational kinetic energy (ch. 10.4–10.5)."""

from ..errors import InconsistentDataError, UnreachableError
from ..units import Q_
from ._validate import (
    angular_velocity,
    moment_of_inertia,
    quantity,
    sequence,
)


def point_masses(masses, distances):
    r"""Return $I=\\sum_i m_i r_i^2$ for point masses at fixed distances."""
    mass_values = sequence(masses, "masses")
    distance_values = sequence(distances, "distances")
    if len(mass_values) != len(distance_values):
        raise InconsistentDataError("masses and distances must have the same length")
    result = Q_(0.0, "kg*m**2")
    for index, (mass, distance) in enumerate(zip(mass_values, distance_values)):
        m = quantity(mass, "kilogram", f"masses[{index}]", positive=True)
        r = quantity(distance, "meter", f"distances[{index}]", nonnegative=True)
        result = result + m * r**2
    return result.to("kg*m**2")


def rod_about_center(mass, length):
    r"""Return $I=\\frac{1}{12}ML^2$ for a uniform rod about its center."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    length_value = quantity(length, "meter", "length", positive=True)
    return (m * length_value**2 / 12).to("kg*m**2")


def rod_about_end(mass, length):
    r"""Return $I=\\frac{1}{3}ML^2$ for a uniform rod about one end."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    length_value = quantity(length, "meter", "length", positive=True)
    return (m * length_value**2 / 3).to("kg*m**2")


def solid_cylinder(mass, radius):
    r"""Return $I=\\frac{1}{2}MR^2$ for a uniform solid cylinder."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    return (0.5 * m * r**2).to("kg*m**2")


def hollow_cylinder(mass, inner_radius, outer_radius):
    r"""Return $I=\\frac{1}{2}M(R_o^2+R_i^2)$ for a hollow cylinder."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    inner = quantity(inner_radius, "meter", "inner_radius", nonnegative=True)
    outer = quantity(outer_radius, "meter", "outer_radius", positive=True)
    if inner.magnitude >= outer.to("meter").magnitude:
        raise InconsistentDataError("outer_radius must exceed inner_radius")
    return (0.5 * m * (outer**2 + inner**2)).to("kg*m**2")


def solid_sphere(mass, radius):
    r"""Return $I=\\frac{2}{5}MR^2$ for a uniform solid sphere."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    return (0.4 * m * r**2).to("kg*m**2")


def hollow_sphere(mass, radius):
    r"""Return $I=\\frac{2}{3}MR^2$ for a thin hollow sphere."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    r = quantity(radius, "meter", "radius", positive=True)
    return ((2 / 3) * m * r**2).to("kg*m**2")


def parallel_axis(inertia_value, mass, distance):
    r"""Return $I=I_{cm}+Md^2$ for an axis parallel to the center-of-mass axis."""
    I = moment_of_inertia(inertia_value)
    m = quantity(mass, "kilogram", "mass", positive=True)
    d = quantity(distance, "meter", "distance", nonnegative=True)
    return (I + m * d**2).to("kg*m**2")


def compound(moments_of_inertia):
    r"""Sum the moments of inertia of the components of a compound body."""
    values = sequence(moments_of_inertia, "moments_of_inertia")
    result = Q_(0.0, "kg*m**2")
    for index, value in enumerate(values):
        result = result + moment_of_inertia(value, f"moments_of_inertia[{index}]")
    return result.to("kg*m**2")


def rotational_kinetic_energy(inertia_value, angular_velocity_value):
    r"""Return rotational kinetic energy $K=\\frac{1}{2}I\\omega^2$."""
    I = moment_of_inertia(inertia_value)
    omega = angular_velocity(angular_velocity_value)
    return (0.5 * I * omega**2).to("joule")


def angular_velocity_from_energy(inertia_value, rotational_kinetic_energy_value):
    r"""Return the positive angular-speed magnitude from rotational energy."""
    I = moment_of_inertia(inertia_value, positive=True)
    energy = quantity(
        rotational_kinetic_energy_value, "joule", "rotational_kinetic_energy", nonnegative=True
    )
    return ((2 * energy / I) ** 0.5).to("radian / second")


def angular_velocity_after_energy_loss(
    inertia_value, initial_angular_velocity, energy_lost
):
    r"""Return the signed angular velocity after a nonnegative energy loss.

    The direction of the initial angular velocity is preserved. If the loss
    exceeds the initial rotational energy, :class:`UnreachableError` is raised.
    """
    I = moment_of_inertia(inertia_value, positive=True)
    initial = angular_velocity(initial_angular_velocity, "initial_angular_velocity")
    lost = quantity(energy_lost, "joule", "energy_lost", nonnegative=True)
    initial_energy = rotational_kinetic_energy(I, initial)
    final_energy = initial_energy - lost
    tolerance = 1e-12 * max(1.0, abs(initial_energy.to("joule").magnitude))
    if final_energy.to("joule").magnitude < -tolerance:
        raise UnreachableError("energy_lost exceeds the initial rotational kinetic energy")
    if final_energy.to("joule").magnitude < 0:
        final_energy = Q_(0.0, "joule")
    speed = angular_velocity_from_energy(I, final_energy)
    if initial.magnitude < 0:
        speed = -speed
    elif initial.magnitude == 0 and final_energy.magnitude == 0:
        speed = Q_(0.0, "radian / second")
    return speed.to("radian / second")


__all__ = [
    "point_masses",
    "rod_about_center",
    "rod_about_end",
    "solid_cylinder",
    "hollow_cylinder",
    "solid_sphere",
    "hollow_sphere",
    "parallel_axis",
    "compound",
    "rotational_kinetic_energy",
    "angular_velocity_from_energy",
    "angular_velocity_after_energy_loss",
]
