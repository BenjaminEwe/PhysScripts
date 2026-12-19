"""Electric field from continuous charge distributions
(OpenStax University Physics vol. 2, ch. 5.5).

Covers charge densities and the standard infinite-geometry field results:
line charge (cylindrical symmetry) and surface charge (plane symmetry).
"""

from .._validate import positive
from ..units import q
from . import constants


def linear_charge_density(charge, length):
    """Linear charge density $\\lambda = Q/L$ (C/m)."""
    charge = q(charge).to_base_units()
    length = positive(length, "length")
    return (charge / length).to("C/m")


def surface_charge_density(charge, area):
    """Surface charge density $\\sigma = Q/A$ (C/m^2)."""
    charge = q(charge).to_base_units()
    area = positive(area, "area")
    return (charge / area).to("C/m**2")


def volume_charge_density(charge, volume):
    """Volume charge density $\\rho = Q/V$ (C/m^3)."""
    charge = q(charge).to_base_units()
    volume = positive(volume, "volume")
    return (charge / volume).to("C/m**3")


def field_from_infinite_line(lambda_, r):
    """Electric field magnitude at distance r from an infinite line charge
    with linear charge density $\\lambda$:
    $E = 2 k_e \\lambda / r = \\lambda / (2\\pi\\varepsilon_0 r)$."""
    lambda_ = q(lambda_).to_base_units()
    r = positive(r, "r")
    return (2 * constants.K_COULOMB * abs(lambda_) / r).to("N/C")


def field_from_infinite_plane(sigma):
    """Electric field magnitude near an infinite plane with surface charge
    density $\\sigma$:
    $E = \\sigma / (2\\varepsilon_0) = 2\\pi k_e \\sigma$."""
    sigma = q(sigma).to_base_units()
    import math
    return (2 * math.pi * constants.K_COULOMB * abs(sigma)).to("N/C")


__all__ = [
    "linear_charge_density",
    "surface_charge_density",
    "volume_charge_density",
    "field_from_infinite_line",
    "field_from_infinite_plane",
]
