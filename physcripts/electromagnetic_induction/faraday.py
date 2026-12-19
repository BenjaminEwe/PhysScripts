r"""Magnetic flux and Faraday's law
(OpenStax University Physics vol. 2, ch. 13.1–13.2).

The magnetic flux through a surface is $\Phi_B = \int \vec{B} \cdot d\vec{A}$.
For a uniform field at angle $\theta$ to the area normal:
$\Phi_B = BA\cos\theta$. The SI unit is the weber (Wb = T·m²).

Faraday's law: the induced emf is $\varepsilon = -N\, d\Phi_B/dt$, where $N$ is
the number of turns. The magnitude for a uniform field perpendicular to a
coil of area $A$ with field changing at rate $dB/dt$ is
$|\varepsilon| = N A |dB/dt|$.

Lenz's law (the negative sign) determines the *direction* of the induced emf:
it opposes the change in flux. Only magnitudes are computed here; direction
requires the right-hand rule and is not returned.

All functions return magnitudes unless noted otherwise.
"""

import math

from .._validate import nonnegative, positive
from ..units import Q_, q


def flux(field, area, angle=None):
    r"""Magnetic flux through a surface: $\Phi_B = BA\cos\theta$.

    With no ``angle`` (or ``angle=0``), the field is perpendicular to the
    surface (maximum flux). Returns a quantity in webers.
    """
    b = nonnegative(field, "field")
    a = nonnegative(area, "area")
    result = b * a
    if angle is not None:
        theta = q(angle).to("radian")
        result = result * math.cos(theta.magnitude)
    return result.to("Wb")


def emf_from_field_rate(turns, area, field_rate):
    r"""Magnitude of the emf induced in a coil of ``turns`` and ``area`` when a
    uniform field perpendicular to the coil changes at ``field_rate``:
    $|\varepsilon| = N A |dB/dt|$."""
    n = positive(turns, "turns")
    a = positive(area, "area")
    rate = q(field_rate)
    return (n * a * abs(rate)).to("V")


def emf_from_flux_change(turns, flux_initial, flux_final, elapsed_time):
    r"""Average magnitude of the emf induced when the flux through each of
    ``turns`` turns changes from ``flux_initial`` to ``flux_final`` over
    ``elapsed_time``: $|\varepsilon| = N |\Delta\Phi|/\Delta t$."""
    n = positive(turns, "turns")
    phi1 = q(flux_initial).to("Wb")
    phi2 = q(flux_final).to("Wb")
    dt = positive(elapsed_time, "elapsed_time")
    return (n * abs(phi2 - phi1) / dt).to("V")


def current_from_emf(emf, resistance):
    r"""Current driven by an induced emf through a resistance:
    $I = |\varepsilon|/R$ (Ohm's law)."""
    e = q(emf)
    r = positive(resistance, "resistance")
    return (abs(e) / r).to("A")


def field_rate_for_power(turns, area, resistance, power):
    r"""Rate at which a perpendicular magnetic field must change to dissipate
    ``power`` as heat in a coil of ``turns``, ``area``, and ``resistance``.

    From $P = \varepsilon^2/R$ and $|\varepsilon| = N A |dB/dt|$:
    $|dB/dt| = \sqrt{P R} / (N A)$."""
    n = positive(turns, "turns")
    a = positive(area, "area")
    r = positive(resistance, "resistance")
    p = nonnegative(power, "power")
    emf_sq = p.to("W").magnitude * r.to("ohm").magnitude
    emf = math.sqrt(emf_sq)
    n_base = n.to_base_units().magnitude
    a_m2 = a.to("m**2").magnitude
    return Q_(emf / (n_base * a_m2), "tesla/second").to("T/s")


__all__ = [
    "flux",
    "emf_from_field_rate",
    "emf_from_flux_change",
    "current_from_emf",
    "field_rate_for_power",
]
