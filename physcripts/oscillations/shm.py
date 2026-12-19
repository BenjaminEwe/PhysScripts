"""Simple harmonic motion (ch. 15.1).

A mass m on a spring of constant k (or any system with the same equation of
motion) oscillates with

* angular frequency $\\\\omega = \\\\sqrt{k/m}$,
* period $T = 2\\\\pi\\\\sqrt{m/k}$, frequency $f = 1/T$,
* position $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$,
* velocity $v(t) = -A\\\\omega\\\\sin(\\\\omega t + \\\\phi)$,
* acceleration $a(t) = -\\\\omega^2 x(t)$.
"""

import math

from ..errors import UnreachableError
from ..results import ResultTable
from ..units import Q_, q
from ._validate import positive


def angular_frequency(spring_constant, mass):
    """Angular frequency of a mass on a spring: $\\\\omega = \\\\sqrt{k/m}$."""
    k = positive(spring_constant, "spring_constant")
    m = positive(mass, "mass")
    return (k / m) ** 0.5


def period(mass, spring_constant):
    """Period of a mass on a spring: $T = 2\\\\pi\\\\sqrt{m/k}$."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    return 2 * math.pi * (m / k) ** 0.5


def frequency(mass, spring_constant):
    """Frequency of a mass on a spring: $f = 1/T = (1/2\\\\pi)\\\\sqrt{k/m}$."""
    return 1 / period(mass, spring_constant)


def period_from_angular_frequency(omega):
    """Period from the angular frequency: $T = 2\\\\pi/\\\\omega$."""
    w = positive(omega, "omega")
    return 2 * math.pi / w


def phase_constant(amplitude, initial_position, initial_velocity=None):
    """Phase constant(s) $\\\\phi$ of $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$.

    From the initial position alone both $+\\\\arccos(x_0/A)$ and its negative
    are consistent, so a list of the two candidates is returned. With
    ``initial_velocity`` given, the sign of $v_0 = -A\\\\omega\\\\sin\\\\phi$
    (with $\\\\omega > 0$) picks the unique answer.

    Raises :class:`~physcripts.errors.UnreachableError` when the initial
    position does not lie within the amplitude.
    """
    a = positive(amplitude, "amplitude")
    x0 = q(initial_position).to_base_units()
    if abs(x0) > a:
        raise UnreachableError(
            f"the initial position {x0:~P} cannot exceed the amplitude {a:~P}"
        )
    cos_phi = max(-1.0, min(1.0, (x0 / a).magnitude))
    phi = math.acos(cos_phi)
    if initial_velocity is None:
        return [Q_(phi, "rad"), Q_(-phi, "rad")]
    v0 = q(initial_velocity).to_base_units()
    if v0.magnitude > 0:
        phi = -phi
    return Q_(phi, "rad")


def evaluate(amplitude, angular_frequency, phase_constant, t):
    """Position, velocity and acceleration of $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$
    at time t, as a dict with the keys ``"position"``, ``"velocity"`` and
    ``"acceleration"``."""
    a = positive(amplitude, "amplitude")
    w = positive(angular_frequency, "angular_frequency")
    phi = q(phase_constant).to_base_units()
    t_q = q(t).to_base_units()
    angle = (w * t_q + phi).magnitude
    return ResultTable({
        "position": a * math.cos(angle),
        "velocity": -a * w * math.sin(angle),
        "acceleration": -w**2 * a * math.cos(angle),
    })


def max_speed(amplitude, angular_frequency):
    """Maximum speed of the oscillator, reached at the equilibrium position:
    $v_{\\\\max} = A\\\\omega$."""
    a = positive(amplitude, "amplitude")
    w = positive(angular_frequency, "angular_frequency")
    return a * w
