r"""The Hall effect (OpenStax University Physics vol. 2, ch. 11.6).

When a current-carrying conductor of thickness $t$ is placed in a magnetic
field $B$ perpendicular to the current, a transverse voltage (Hall voltage)
develops across the conductor:

$$V_H = \frac{I B}{n q t}$$

where $n$ is the charge carrier density, $q$ is the carrier charge, and $t$ is
the thickness of the conductor along the field direction.

Alternatively, $V_H = v_d B d$ where $v_d$ is the drift velocity and $d$ is the
width of the conductor.

All functions return magnitudes.
"""

from .._validate import positive, nonnegative
from ..units import q


def hall_voltage(current, field, carrier_density, carrier_charge, thickness):
    r"""Hall voltage across a conductor:
    $V_H = I B / (n q t)$."""
    i = positive(current, "current")
    b = positive(field, "field")
    n = positive(carrier_density, "carrier_density")
    q_abs = abs(q(carrier_charge).to_base_units())
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the carrier charge must be nonzero")
    t = positive(thickness, "thickness")
    return (i * b / (n * q_abs * t)).to("V")


def hall_voltage_from_drift(drift_velocity, field, width):
    r"""Hall voltage from drift velocity:
    $V_H = v_d B d$."""
    vd = positive(drift_velocity, "drift_velocity")
    b = positive(field, "field")
    d = positive(width, "width")
    return (vd * b * d).to("V")


def carrier_density(current, field, carrier_charge, thickness, voltage):
    r"""Charge carrier density from the Hall voltage:
    $n = I B / (V_H q t)$."""
    i = positive(current, "current")
    b = positive(field, "field")
    q_abs = abs(q(carrier_charge).to_base_units())
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("the carrier charge must be nonzero")
    t = positive(thickness, "thickness")
    v = positive(voltage, "voltage")
    return (i * b / (v * q_abs * t)).to("1/m**3")


def drift_velocity_from_hall(voltage, field, width):
    r"""Drift velocity from the Hall voltage:
    $v_d = V_H / (B d)$."""
    v = positive(voltage, "voltage")
    b = positive(field, "field")
    d = positive(width, "width")
    return (v / (b * d)).to("m/s")


__all__ = [
    "hall_voltage",
    "hall_voltage_from_drift",
    "carrier_density",
    "drift_velocity_from_hall",
]
