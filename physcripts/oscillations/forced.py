"""Forced oscillations and resonance (ch. 15.6).

A damped oscillator (mass m, spring constant k, damping coefficient b)
driven by $F(t) = F_0\\\\cos(\\\\omega t)$ settles into a steady state with
amplitude

$$A = \\\\frac{F_0/m}{\\\\sqrt{(\\\\omega_0^2 - \\\\omega^2)^2 + (b\\\\omega/m)^2}}$$

with $\\\\omega_0 = \\\\sqrt{k/m}$. The amplitude is maximal (resonance) at
$\\\\omega_R = \\\\sqrt{\\\\omega_0^2 - b^2/(2 m^2)}$ when
$b^2 < 2 m^2 \\\\omega_0^2$.
"""

from ..errors import UnreachableError
from ._validate import nonnegative, positive


def steady_state_amplitude(
    force_amplitude,
    mass,
    spring_constant,
    damping_coefficient,
    driving_angular_frequency,
):
    """Steady-state amplitude of the driven oscillator at driving angular
    frequency $\\\\omega$:
    $A = (F_0/m)/\\\\sqrt{(\\\\omega_0^2 - \\\\omega^2)^2 + (b\\\\omega/m)^2}$."""
    f0 = positive(force_amplitude, "force_amplitude")
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    b = nonnegative(damping_coefficient, "damping_coefficient")
    w = positive(driving_angular_frequency, "driving_angular_frequency")
    omega0_squared = k / m
    denominator_squared = (omega0_squared - w**2) ** 2 + (b * w / m) ** 2
    return (f0 / m) / denominator_squared**0.5


def resonant_angular_frequency(mass, spring_constant, damping_coefficient):
    """Driving angular frequency that maximises the steady-state amplitude:
    $\\\\omega_R = \\\\sqrt{k/m - b^2/(2 m^2)}$.

    Raises :class:`~physcripts.errors.UnreachableError` when the damping is
    so strong ($b^2 \\\\ge 2 m k$) that the amplitude has no interior maximum
    and falls monotonically with the driving frequency."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    b = nonnegative(damping_coefficient, "damping_coefficient")
    omega_squared = k / m - b**2 / (2 * m**2)
    if omega_squared.magnitude <= 0:
        raise UnreachableError(
            f"with m = {m:~P}, k = {k:~P} and b = {b:~P} the damping is too "
            "strong for a resonance: the amplitude falls monotonically with "
            "the driving frequency"
        )
    return omega_squared**0.5


def amplitude_at_resonance(force_amplitude, mass, spring_constant, damping_coefficient):
    """Steady-state amplitude evaluated at the resonant driving frequency.

    Raises :class:`~physcripts.errors.UnreachableError` when no resonance
    exists (see :func:`resonant_angular_frequency`)."""
    w_r = resonant_angular_frequency(mass, spring_constant, damping_coefficient)
    return steady_state_amplitude(
        force_amplitude, mass, spring_constant, damping_coefficient, w_r
    )
