"""Tidal forces (ch. 13.6).

Across a body of radius R at distance d from a mass M (with R << d), the
near and far sides differ in gravitational acceleration by approximately
$a_{tide} = 2 G M R / d^3$. The Roche limit is the distance inside which a
satellite of density rho_s orbiting a planet of radius R_p and density
rho_p is torn apart by tides: $d = 2.44 R_p (\\rho_p / \\rho_s)^{1/3}$.
"""

from . import constants
from ._validate import positive


def tidal_acceleration(central_mass, distance, body_radius):
    """Difference in gravitational acceleration between the near and far
    sides of a body of radius ``body_radius`` at ``distance`` from a mass:
    $a_{tide} \\approx 2 G M R / d^3$. Valid for R << d."""
    m = positive(central_mass, "central_mass")
    d = positive(distance, "distance")
    r = positive(body_radius, "body_radius")
    return 2 * constants.G * m * r / d**3


def roche_limit(planet_radius, planet_density, satellite_density):
    """Distance from a planet inside which a fluid satellite of the given
    density is torn apart (Roche limit):
    $d = 2.44 R_p (\\rho_p / \\rho_s)^{1/3}$."""
    r = positive(planet_radius, "planet_radius")
    rho_p = positive(planet_density, "planet_density")
    rho_s = positive(satellite_density, "satellite_density")
    return 2.44 * r * (rho_p / rho_s) ** (1 / 3)
