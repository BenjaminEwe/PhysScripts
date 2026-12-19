"""Coulomb's law for point charges (OpenStax University Physics vol. 2, ch. 5.3).

All functions return magnitudes: the force between two point charges.
r is the separation of the charges and must be positive.
"""

from .._validate import positive
from ..units import q
from . import constants


def force(q1, q2, r):
    """Magnitude of the electrostatic force between two point charges:
    $F = k_e |q_1 q_2| / r^2$."""
    q1 = q(q1).to_base_units()
    q2 = q(q2).to_base_units()
    r = positive(r, "r")
    return (constants.K_COULOMB * abs(q1 * q2) / r**2).to("N")


def separation(q1, q2, force_between):
    """Separation of two point charges that exert the given force:
    $r = \\sqrt{k_e |q_1 q_2| / F}$. The inverse of :func:`force`."""
    q1 = q(q1).to_base_units()
    q2 = q(q2).to_base_units()
    f = positive(force_between, "force")
    product = abs(q1 * q2)
    if product.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("at least one charge must be nonzero")
    return ((constants.K_COULOMB * product / f) ** 0.5).to("m")


def charge_magnitude(q1, r, force_between):
    """Magnitude of the second charge given the first charge, separation,
    and force: $|q_2| = F r^2 / (k_e |q_1|)$."""
    q1 = q(q1).to_base_units()
    if q1.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the first charge must be nonzero")
    r = positive(r, "r")
    f = positive(force_between, "force")
    return (f * r**2 / (constants.K_COULOMB * abs(q1))).to("C")


__all__ = ["force", "separation", "charge_magnitude"]
