r"""Motional emf
(OpenStax University Physics vol. 2, ch. 13.3).

When a conductor moves through a magnetic field, an emf is induced:

- A rod of length $l$ moving at speed $v$ perpendicular to a uniform field $B$:
  $\varepsilon = B l v$.
- A rod of length $r$ rotating at angular velocity $\omega$ about one end in a
  perpendicular field: $\varepsilon = \frac{1}{2} B \omega r^2$.
- A coil of $N$ turns and area $A$ rotating at angular velocity $\omega$ in a
  uniform field: $\varepsilon = N B A \omega \sin(\omega t)$, with peak
  $\varepsilon_0 = N B A \omega$.

All functions return magnitudes; the direction/polarity follows from Lenz's law
and is not computed.
"""

import math

from .._validate import nonnegative, positive
from ..units import Q_, q


def rod_emf(field, length, speed):
    r"""Motional emf along a rod of ``length`` moving at ``speed`` perpendicular
    to a uniform ``field``: $\varepsilon = B l v$."""
    b = nonnegative(field, "field")
    l = positive(length, "length")
    v = nonnegative(speed, "speed")
    return (b * l * v).to("V")


def rotating_rod_emf(field, radius, angular_velocity):
    r"""Motional emf along a rod of length ``radius`` rotating at
    ``angular_velocity`` about one end in a perpendicular ``field``:
    $\varepsilon = \frac{1}{2} B \omega r^2$."""
    b = nonnegative(field, "field")
    r = positive(radius, "radius")
    omega = positive(angular_velocity, "angular_velocity")
    omega_rad = omega.to("radian/second").magnitude
    r_m = r.to("m").magnitude
    b_t = b.to("tesla").magnitude
    return Q_(0.5 * b_t * omega_rad * r_m**2, "volt")


def rotating_coil_peak_emf(field, area, turns, angular_velocity):
    r"""Peak emf of a coil of ``turns`` and ``area`` rotating at
    ``angular_velocity`` in a uniform ``field``:
    $\varepsilon_0 = N B A \omega$."""
    b = nonnegative(field, "field")
    a = positive(area, "area")
    n = positive(turns, "turns")
    omega = positive(angular_velocity, "angular_velocity")
    return (n * b * a * omega).to("V")


def rotating_coil_emf(field, area, turns, angular_velocity, time):
    r"""Instantaneous emf of a coil of ``turns`` and ``area`` rotating at
    ``angular_velocity`` in a uniform ``field`` at ``time``:
    $\varepsilon = N B A \omega \sin(\omega t)$."""
    peak = rotating_coil_peak_emf(field, area, turns, angular_velocity)
    omega = q(angular_velocity).to("radian/second").magnitude
    t = q(time).to("second").magnitude
    return Q_(peak.to("V").magnitude * math.sin(omega * t), "volt")


__all__ = [
    "rod_emf",
    "rotating_rod_emf",
    "rotating_coil_peak_emf",
    "rotating_coil_emf",
]
