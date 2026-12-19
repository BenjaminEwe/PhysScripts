r"""Induced electric fields
(OpenStax University Physics vol. 2, ch. 13.4).

A changing magnetic flux induces a nonconservative electric field:
$\oint \vec{E} \cdot d\vec{l} = -d\Phi_B/dt$.

For a circular path of radius $r$ with cylindrical symmetry:
$E \cdot 2\pi r = |d\Phi_B/dt|$, so $E = |d\Phi_B/dt| / (2\pi r)$.

For a long solenoid of radius $R$ with $n$ turns per unit length and current
changing at rate $dI/dt$ (field $B = \mu_0 n I$ confined to the interior):

- Inside ($r < R$): $E = \frac{r}{2} \mu_0 n |dI/dt|$
- Outside ($r > R$): $E = \frac{R^2}{2r} \mu_0 n |dI/dt|$

All functions return magnitudes; the direction (tangent to the circular path,
sense given by Lenz's law) is not computed.
"""

import math

from .._validate import positive
from ..units import Q_, q
from . import constants


def induced_field_from_flux_rate(radius, flux_rate):
    r"""Magnitude of the induced electric field at distance ``radius`` from the
    axis of a cylindrically symmetric changing flux:
    $E = |d\Phi_B/dt| / (2\pi r)$."""
    r = positive(radius, "radius")
    rate = q(flux_rate)
    r_m = r.to("m").magnitude
    rate_wb_s = abs(rate.to("Wb/second").magnitude)
    return Q_(rate_wb_s / (2 * math.pi * r_m), "volt/meter")


def induced_field_inside_solenoid(
    radius, solenoid_radius, turns_per_length, current_rate
):
    r"""Induced electric field inside a long solenoid at distance ``radius``
    from the axis ($r < R$):
    $E = \frac{r}{2} \mu_0 n |dI/dt|$."""
    r = positive(radius, "radius")
    R = positive(solenoid_radius, "solenoid_radius")
    if r.to("m").magnitude >= R.to("m").magnitude:
        from ..errors import PhyscriptsError

        raise PhyscriptsError(
            f"radius ({r:~P}) must be less than the solenoid radius ({R:~P}) "
            "for the inside formula"
        )
    n = positive(turns_per_length, "turns_per_length")
    dIdt = q(current_rate)
    r_m = r.to("m").magnitude
    n_per_m = n.to("1/m").magnitude
    dIdt_a_s = abs(dIdt.to("A/second").magnitude)
    mu0 = constants.MU_0.to("kg*m/(A**2*s**2)").magnitude
    return Q_(0.5 * r_m * mu0 * n_per_m * dIdt_a_s, "volt/meter")


def induced_field_outside_solenoid(
    radius, solenoid_radius, turns_per_length, current_rate
):
    r"""Induced electric field outside a long solenoid at distance ``radius``
    from the axis ($r > R$):
    $E = \frac{R^2}{2r} \mu_0 n |dI/dt|$."""
    r = positive(radius, "radius")
    R = positive(solenoid_radius, "solenoid_radius")
    if r.to("m").magnitude <= R.to("m").magnitude:
        from ..errors import PhyscriptsError

        raise PhyscriptsError(
            f"radius ({r:~P}) must be greater than the solenoid radius ({R:~P}) "
            "for the outside formula"
        )
    n = positive(turns_per_length, "turns_per_length")
    dIdt = q(current_rate)
    r_m = r.to("m").magnitude
    R_m = R.to("m").magnitude
    n_per_m = n.to("1/m").magnitude
    dIdt_a_s = abs(dIdt.to("A/second").magnitude)
    mu0 = constants.MU_0.to("kg*m/(A**2*s**2)").magnitude
    return Q_(0.5 * R_m**2 / r_m * mu0 * n_per_m * dIdt_a_s, "volt/meter")


__all__ = [
    "induced_field_from_flux_rate",
    "induced_field_inside_solenoid",
    "induced_field_outside_solenoid",
]
