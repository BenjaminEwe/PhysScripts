"""Electric potential and potential difference
(OpenStax University Physics vol. 2, ch. 7.2–7.3).

Electric potential is potential energy per unit charge: $V = U/q$.
Potential due to a point charge: $V = k_e q / r$.
Superposition: potentials add as scalars.
Dipole potential (far field): $V = k_e p \\cos\\theta / r^2$.
Continuous distributions: ring, disk, finite line, infinite line.
"""

import math

from .._validate import positive, angle
from ..units import Q_, q
from ..electrostatics import constants

#: Electron-volt in joules: $1\\ \\mathrm{eV} = 1.602\\times 10^{-19}\\ \\mathrm{J}$.
EV_IN_JOULES = 1.602e-19  # numerical factor: J per eV


def potential_from_energy(energy, charge):
    """Electric potential from potential energy and charge: $V = U/q$."""
    energy = q(energy).to_base_units()
    charge = q(charge).to_base_units()
    if charge.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("charge must be nonzero")
    return (energy / charge).to("V")


def potential_difference(delta_U, charge):
    """Potential difference from potential energy change: $\\Delta V = \\Delta U / q$."""
    return potential_from_energy(delta_U, charge)


def energy_from_potential_difference(charge, delta_V):
    """Energy change from charge and potential difference: $\\Delta U = q \\Delta V$."""
    charge = q(charge).to_base_units()
    delta_V = q(delta_V).to_base_units()
    return (charge * delta_V).to("J")


def energy_in_eV(energy_joules):
    """Convert energy from joules to electron-volts."""
    energy_joules = q(energy_joules).to("J")
    return Q_(energy_joules.magnitude / EV_IN_JOULES, "eV")


def energy_from_eV(energy_eV):
    """Convert energy from electron-volts to joules."""
    energy_eV = q(energy_eV).to("eV")
    return Q_(energy_eV.magnitude * EV_IN_JOULES, "J")


def speed_from_potential_difference(mass, charge, delta_V):
    """Final speed of a particle accelerated from rest through a potential
    difference: $v = \\sqrt{2 |q \\Delta V| / m}$ (nonrelativistic)."""
    mass = positive(mass, "mass")
    charge = q(charge).to_base_units()
    delta_V = q(delta_V).to_base_units()
    energy = abs(charge * delta_V)
    return (2 * energy / mass) ** 0.5


def potential_from_point_charge(charge, r):
    """Electric potential at distance `r` from a point charge:
    $V = k_e q / r$. The zero reference is at infinity."""
    charge = q(charge).to_base_units()
    r = positive(r, "r")
    return (constants.K_COULOMB * charge / r).to("V")


def charge_from_potential(potential, r):
    """Charge magnitude that produces a given potential at distance `r`:
    $q = V r / k_e$."""
    potential = q(potential).to_base_units()
    r = positive(r, "r")
    return (potential * r / constants.K_COULOMB).to("C")


def net_potential_from_point_charges(charges_and_distances):
    """Net electric potential from multiple point charges (superposition):
    $V = \\sum_i k_e q_i / r_i$.

    Parameters
    ----------
    charges_and_distances : sequence of (charge, distance) tuples
    """
    total = 0.0 * q("1 V")
    for charge, r in charges_and_distances:
        total = total + potential_from_point_charge(charge, r)
    return total.to("V")


def dipole_moment(charge, separation):
    """Electric dipole moment: $p = q d$ (magnitude)."""
    charge = q(charge).to_base_units()
    separation = positive(separation, "separation")
    return (abs(charge) * separation).to("C*m")


def dipole_potential(p, r, theta):
    """Electric potential of a dipole in the far field:
    $V = k_e p \\cos\\theta / r^2$,
    where `theta` is the angle from the dipole axis."""
    p = q(p).to_base_units()
    r = positive(r, "r")
    theta = angle(theta)
    return (constants.K_COULOMB * p * math.cos(theta.magnitude) / r**2).to("V")


def potential_from_ring_charge(charge, radius, z):
    """Potential on the axis of a uniformly charged ring:
    $V = k_e Q / \\sqrt{R^2 + z^2}$."""
    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    z = q(z).to_base_units()
    return (
        constants.K_COULOMB * charge / (radius**2 + z**2) ** 0.5
    ).to("V")


def field_on_ring_axis(charge, radius, z):
    """Electric field on the axis of a uniformly charged ring:
    $E_z = k_e Q z / (R^2 + z^2)^{3/2}$."""
    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    z = q(z).to_base_units()
    denom = (radius**2 + z**2) ** 1.5
    return (constants.K_COULOMB * charge * z / denom).to("V/m")


def potential_from_disk_charge(sigma, radius, z):
    """Potential on the axis of a uniformly charged disk:
    $V = 2\\pi k_e \\sigma (\\sqrt{R^2 + z^2} - |z|)$."""
    sigma = q(sigma).to_base_units()
    radius = positive(radius, "radius")
    z = q(z).to_base_units()
    return (
        2
        * math.pi
        * constants.K_COULOMB
        * sigma
        * ((radius**2 + z**2) ** 0.5 - abs(z))
    ).to("V")


def potential_from_finite_line(lambda_, length, x):
    """Potential at perpendicular distance `x` from the center of a finite
    line charge of length `L` with linear density $\\lambda$:
    $V = k_e \\lambda \\ln\\left(\\frac{L/2 + \\sqrt{x^2 + (L/2)^2}}
    {\\sqrt{x^2 + (L/2)^2} - L/2}\\right)$."""
    lambda_ = q(lambda_).to_base_units()
    length = positive(length, "length")
    x = positive(x, "x")
    half_L = length / 2
    sqrt_term = (x**2 + half_L**2) ** 0.5
    ratio = (half_L + sqrt_term) / (sqrt_term - half_L)
    return (constants.K_COULOMB * lambda_ * math.log(ratio.magnitude)).to("V")


def potential_from_infinite_line(lambda_, r, r_ref):
    """Potential at distance `r` from an infinite line charge, with the
    zero reference at distance `r_ref`:
    $V = 2 k_e \\lambda \\ln(r_{\\mathrm{ref}} / r)$."""
    lambda_ = q(lambda_).to_base_units()
    r = positive(r, "r")
    r_ref = positive(r_ref, "r_ref")
    return (2 * constants.K_COULOMB * lambda_ * math.log(r_ref / r)).to("V")


def uniform_field_potential(E, d):
    """Potential difference across a uniform field: $V = E d$."""
    E = q(E).to_base_units()
    d = positive(d, "d")
    return (E * d).to("V")


def uniform_field_from_potential(delta_V, d):
    """Uniform electric field magnitude from potential difference and
    distance: $E = |\\Delta V| / d$."""
    delta_V = q(delta_V).to_base_units()
    d = positive(d, "d")
    return (abs(delta_V) / d).to("V/m")


def force_in_field(charge, E):
    """Force on a charge in an electric field: $F = q E$ (magnitude)."""
    charge = q(charge).to_base_units()
    E = q(E).to_base_units()
    return (abs(charge * E)).to("N")


__all__ = [
    "EV_IN_JOULES",
    "potential_from_energy",
    "potential_difference",
    "energy_from_potential_difference",
    "energy_in_eV",
    "energy_from_eV",
    "speed_from_potential_difference",
    "potential_from_point_charge",
    "charge_from_potential",
    "net_potential_from_point_charges",
    "dipole_moment",
    "dipole_potential",
    "potential_from_ring_charge",
    "field_on_ring_axis",
    "potential_from_disk_charge",
    "potential_from_finite_line",
    "potential_from_infinite_line",
    "uniform_field_potential",
    "uniform_field_from_potential",
    "force_in_field",
]
