"""Equipotential surfaces and conductors
(OpenStax University Physics vol. 2, ch. 7.5).

A conductor in electrostatic equilibrium is an equipotential surface.
The potential of a conducting sphere equals that of a point charge at its
center (outside), and is constant inside.
"""

from .._validate import positive
from ..units import q
from ..electrostatics import constants


def sphere_surface_potential(charge, radius):
    """Potential at the surface of a conducting sphere:
    $V = k_e q / R$. Equal to the potential of a point charge at the center."""
    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    return (constants.K_COULOMB * charge / radius).to("V")


def sphere_interior_potential(charge, radius):
    """Potential inside a conducting sphere is constant and equal to the
    surface potential: $V = k_e q / R$."""
    return sphere_surface_potential(charge, radius)


def sphere_exterior_potential(charge, radius, r):
    """Potential outside a conducting sphere at distance `r` from the center:
    $V = k_e q / r$ (same as a point charge at the center)."""
    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    r = positive(r, "r")
    if r < radius:
        from ..errors import PhyscriptsError
        raise PhyscriptsError(
            f"r ({r:~P}) must be >= radius ({radius:~P}) for exterior point"
        )
    return (constants.K_COULOMB * charge / r).to("V")


def sphere_interior_field(charge, radius):
    """Electric field inside a conductor in electrostatic equilibrium is
    zero: $E = 0$."""
    return q("0 V/m")


def sphere_exterior_field(charge, radius, r):
    """Electric field outside a conducting sphere at distance `r`:
    $E = k_e q / r^2$ (same as a point charge at the center)."""
    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    r = positive(r, "r")
    if r < radius:
        from ..errors import PhyscriptsError
        raise PhyscriptsError(
            f"r ({r:~P}) must be >= radius ({radius:~P}) for exterior point"
        )
    return (constants.K_COULOMB * abs(charge) / r**2).to("V/m")


def charge_ratio_connected_spheres(radius1, radius2):
    """Charge ratio on two connected conducting spheres at the same potential:
    $q_1 / q_2 = R_1 / R_2$."""
    radius1 = positive(radius1, "radius1")
    radius2 = positive(radius2, "radius2")
    return (radius1 / radius2).to_base_units()


def surface_charge_density_ratio_connected_spheres(radius1, radius2):
    """Surface charge density ratio on two connected conducting spheres:
    $\\sigma_1 / \\sigma_2 = R_2 / R_1$.

    Since $\\sigma = q / (4\\pi R^2)$ and $q \\propto R$ (equal potential),
    $\\sigma \\propto 1/R$.
    """
    radius1 = positive(radius1, "radius1")
    radius2 = positive(radius2, "radius2")
    return (radius2 / radius1).to_base_units()


__all__ = [
    "sphere_surface_potential",
    "sphere_interior_potential",
    "sphere_exterior_potential",
    "sphere_interior_field",
    "sphere_exterior_field",
    "charge_ratio_connected_spheres",
    "surface_charge_density_ratio_connected_spheres",
]
