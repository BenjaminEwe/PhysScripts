"""Damped oscillations (ch. 15.5).

A damped oscillator (mass m, spring constant k, damping coefficient b) obeys
$m\\\\ddot{x} + b\\\\dot{x} + k x = 0$:

* amplitude envelope $A(t) = A_0 e^{-b t/(2 m)}$,
* envelope time constant $\\\\tau = 2 m / b$, half-life $\\\\tau\\\\ln 2$,
* damped angular frequency $\\\\omega_d = \\\\sqrt{k/m - (b/(2 m))^2}$, which
  exists only in the underdamped regime $b < 2\\\\sqrt{m k}$.
"""

import math

from ..errors import PhyscriptsError, UnreachableError
from ..units import Q_, q
from ._validate import nonnegative, positive

UNDERDAMPED = "underdamped"
CRITICALLY_DAMPED = "critically damped"
OVERDAMPED = "overdamped"


def regime(mass, spring_constant, damping_coefficient):
    """Damping regime of the oscillator: ``"underdamped"``,
    ``"critically damped"`` or ``"overdamped"``, by comparing b with the
    critical damping coefficient $2\\\\sqrt{m k}$."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    b = nonnegative(damping_coefficient, "damping_coefficient")
    critical = 2 * (m * k) ** 0.5
    if b < critical:
        return UNDERDAMPED
    if b == critical:
        return CRITICALLY_DAMPED
    return OVERDAMPED


def envelope_time_constant(mass, damping_coefficient):
    """Time constant of the amplitude envelope: $\\\\tau = 2 m / b$."""
    m = positive(mass, "mass")
    b = positive(damping_coefficient, "damping_coefficient")
    return 2 * m / b


def amplitude(initial_amplitude, mass, damping_coefficient, t):
    """Amplitude envelope at time t: $A(t) = A_0 e^{-b t / (2 m)}$."""
    a0 = positive(initial_amplitude, "initial_amplitude")
    m = positive(mass, "mass")
    b = nonnegative(damping_coefficient, "damping_coefficient")
    t_q = q(t).to_base_units()
    if t_q.magnitude < 0:
        raise PhyscriptsError(f"t must be nonnegative, got {t_q:~P}")
    return a0 * math.exp((-b * t_q / (2 * m)).magnitude)


def amplitude_half_life(mass, damping_coefficient):
    """Time for the amplitude envelope to fall to half its initial value:
    $t_{1/2} = (2 m / b)\\\\ln 2$."""
    return envelope_time_constant(mass, damping_coefficient) * math.log(2)


def damped_angular_frequency(mass, spring_constant, damping_coefficient):
    """Angular frequency of the underdamped oscillation:
    $\\\\omega_d = \\\\sqrt{k/m - (b/(2 m))^2}$.

    Raises :class:`~physcripts.errors.UnreachableError` when the system is
    critically damped or overdamped (no oscillation happens)."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    b = nonnegative(damping_coefficient, "damping_coefficient")
    omega_squared = (k / m) - (b / (2 * m)) ** 2
    if omega_squared.magnitude <= 0:
        raise UnreachableError(
            f"a system with m = {m:~P}, k = {k:~P} and b = {b:~P} is not "
            "underdamped, so it does not oscillate"
        )
    return omega_squared**0.5
