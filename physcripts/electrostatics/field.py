"""Electric field from point charges (OpenStax University Physics vol. 2, ch. 5.4).

All functions return magnitudes: the electric field strength at distance r
from a point charge. The net field from multiple charges follows the
superposition principle (scalar addition of magnitudes for collinear cases).
"""

from .._validate import positive
from ..units import q
from . import constants


def field_from_point_charge(charge, r):
    """Magnitude of the electric field a distance r from a point charge:
    $E = k_e |q| / r^2$."""
    charge = q(charge).to_base_units()
    r = positive(r, "r")
    return (constants.K_COULOMB * abs(charge) / r**2).to("N/C")


def net_field_from_two_charges(q1, q2, r1, r2):
    """Net electric field magnitude at a point from two point charges.

    For the collinear case where the point lies on the line through both
    charges, on opposite sides at distances r1 and r2:
    - Same-sign charges: fields at the midpoint point in opposite directions
      and partially cancel → |E1 - E2|.
    - Opposite-sign charges: fields at the midpoint point in the same
      direction and add → E1 + E2.
    """
    q1_base = q(q1).to_base_units()
    q2_base = q(q2).to_base_units()
    e1 = field_from_point_charge(q1_base, r1)
    e2 = field_from_point_charge(q2_base, r2)
    if (q1_base.magnitude >= 0) == (q2_base.magnitude >= 0):
        # Same sign: fields partially cancel between the charges
        return abs(e1 - e2)
    else:
        # Opposite signs: fields add between the charges
        return e1 + e2


def distance_for_field(charge, field_magnitude):
    """Distance from a point charge where the field reaches a given magnitude:
    $r = \\sqrt{k_e |q| / E}$."""
    charge = q(charge).to_base_units()
    if charge.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the charge must be nonzero")
    e = q(field_magnitude).to_base_units()
    if e.magnitude <= 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("field must be positive")
    return ((constants.K_COULOMB * abs(charge) / e) ** 0.5).to("m")


def charge_for_field(r, field_magnitude):
    """Charge magnitude that produces a given field at a given distance:
    $|q| = E r^2 / k_e$."""
    r = positive(r, "r")
    e = q(field_magnitude).to_base_units()
    if e.magnitude <= 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("field must be positive")
    return (e * r**2 / constants.K_COULOMB).to("C")


__all__ = [
    "field_from_point_charge",
    "net_field_from_two_charges",
    "distance_for_field",
    "charge_for_field",
]
