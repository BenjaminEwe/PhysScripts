"""Energy in simple harmonic motion (ch. 15.2).

Energy is conserved: $E = \\\\tfrac{1}{2} k A^2 = \\\\tfrac{1}{2} m v^2 +
\\\\tfrac{1}{2} k x^2$.
"""

from ..errors import UnreachableError
from ..units import q
from ._validate import nonnegative, positive


def total_energy(spring_constant, amplitude):
    """Total mechanical energy of the oscillator: $E = \\\\tfrac{1}{2} k A^2$."""
    k = positive(spring_constant, "spring_constant")
    a = positive(amplitude, "amplitude")
    return 0.5 * k * a**2


def potential_energy(spring_constant, displacement):
    """Spring potential energy at displacement x: $U = \\\\tfrac{1}{2} k x^2$."""
    k = positive(spring_constant, "spring_constant")
    x = nonnegative(displacement, "displacement")
    return 0.5 * k * x**2


def _check_within_amplitude(amplitude, displacement):
    a = positive(amplitude, "amplitude")
    x = abs(q(displacement).to_base_units())
    if x > a:
        raise UnreachableError(
            f"the displacement {x:~P} cannot exceed the amplitude {a:~P}"
        )
    return a, x


def kinetic_energy(mass, spring_constant, amplitude, displacement):
    """Kinetic energy at displacement x, by energy conservation:
    $K = \\\\tfrac{1}{2} k (A^2 - x^2)$.

    Raises :class:`~physcripts.errors.UnreachableError` when the displacement
    exceeds the amplitude."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    a, x = _check_within_amplitude(amplitude, displacement)
    return 0.5 * k * (a**2 - x**2)


def speed(mass, spring_constant, amplitude, displacement):
    """Speed at displacement x, by energy conservation:
    $v = \\\\sqrt{k (A^2 - x^2) / m}$.

    Raises :class:`~physcripts.errors.UnreachableError` when the displacement
    exceeds the amplitude."""
    m = positive(mass, "mass")
    k = positive(spring_constant, "spring_constant")
    a, x = _check_within_amplitude(amplitude, displacement)
    return (k * (a**2 - x**2) / m) ** 0.5
