"""Electric field from the gradient of electric potential
(OpenStax University Physics vol. 2, ch. 7.4).

The electric field is the negative gradient of the potential:
$\\mathbf{E} = -\\nabla V$.
For a uniform field: $E = -\\Delta V / \\Delta x$.
"""

from .._validate import positive
from ..units import q


def field_from_potential_uniform(delta_V, d):
    """Uniform electric field magnitude from potential difference:
    $E = |\\Delta V| / d$. The field points toward decreasing potential."""
    delta_V = q(delta_V).to_base_units()
    d = positive(d, "d")
    return (abs(delta_V) / d).to("V/m")


def potential_difference_from_field(E, d):
    """Potential difference across a uniform field:
    $|\\Delta V| = E d$."""
    E = q(E).to_base_units()
    d = positive(d, "d")
    return (E * d).to("V")


def field_from_point_charge_potential(charge, r):
    """Electric field of a point charge derived from its potential
    $V = k_e q / r$: $E_r = -\\partial V / \\partial r = k_e q / r^2$.

    This is equivalent to Coulomb's law field; provided here to demonstrate
    the gradient relationship.
    """
    from ..electrostatics import constants

    charge = q(charge).to_base_units()
    r = positive(r, "r")
    return (constants.K_COULOMB * abs(charge) / r**2).to("V/m")


def field_on_ring_axis_from_potential(charge, radius, z):
    """Electric field on the axis of a charged ring derived from the
    potential $V = k_e Q / \\sqrt{R^2 + z^2}$:
    $E_z = -\\partial V / \\partial z = k_e Q z / (R^2 + z^2)^{3/2}$."""
    from ..electrostatics import constants

    charge = q(charge).to_base_units()
    radius = positive(radius, "radius")
    z = q(z).to_base_units()
    denom = (radius**2 + z**2) ** 1.5
    return (constants.K_COULOMB * charge * z / denom).to("V/m")


__all__ = [
    "field_from_potential_uniform",
    "potential_difference_from_field",
    "field_from_point_charge_potential",
    "field_on_ring_axis_from_potential",
]
