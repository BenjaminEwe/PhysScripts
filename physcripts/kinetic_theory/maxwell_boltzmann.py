"""Maxwell–Boltzmann molecular speed distribution (ch. 2.4)."""

import math

from .._validate import quantity
from ..errors import PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_
from ._validate import absolute_temperature, resolve_molecular_mass
from .constants import BOLTZMANN_CONSTANT
from . import molecular_motion

_KB = float(BOLTZMANN_CONSTANT.to("J/K").magnitude)


def _one_or_many(result):
    if isinstance(result, list):
        raise PhyscriptsError("expected one molecular speed state, got multiple solutions")
    return result


def _parameters(temperature, molecular_mass=None, molar_mass=None):
    temperature_value = absolute_temperature(temperature)
    mass = resolve_molecular_mass(molecular_mass, molar_mass)
    temperature_si = float(temperature_value.to("K").magnitude)
    mass_si = float(mass.to("kg").magnitude)
    # alpha = sqrt(2 k_B T/m) = most probable speed.
    alpha = math.sqrt(2.0 * _KB * temperature_si / mass_si)
    return temperature_value, mass, alpha


def characteristic_speeds(temperature, molecular_mass=None, molar_mass=None):
    """Return most probable, mean, and RMS molecular speeds.

    The RMS value is obtained from :func:`molecular_motion.speed_state`; the
    other two are exact Maxwell–Boltzmann ratios of that RMS value.
    """
    state = _one_or_many(
        molecular_motion.speed_state(
            temperature=temperature,
            molecular_mass=molecular_mass,
            molar_mass=molar_mass,
        )
    )
    rms = state.rms_speed
    return ResultTable(
        {
            "most_probable_speed": (rms * math.sqrt(2.0 / 3.0)).to("m/s"),
            "mean_speed": (rms * math.sqrt(8.0 / (3.0 * math.pi))).to("m/s"),
            "rms_speed": rms,
        }
    )


def most_probable_speed(temperature, molecular_mass=None, molar_mass=None):
    r"""Return $v_p=\\sqrt{2k_BT/m}=\\sqrt{2RT/M}$."""
    return characteristic_speeds(
        temperature=temperature, molecular_mass=molecular_mass, molar_mass=molar_mass
    ).most_probable_speed


def mean_speed(temperature, molecular_mass=None, molar_mass=None):
    r"""Return $\langle v\\rangle=\\sqrt{8k_BT/(\\pi m)}$."""
    return characteristic_speeds(
        temperature=temperature, molecular_mass=molecular_mass, molar_mass=molar_mass
    ).mean_speed


def rms_speed(temperature, molecular_mass=None, molar_mass=None):
    """Return the RMS speed, reusing the chapter 2.2 relation."""
    return molecular_motion.rms_speed(
        temperature=temperature, molecular_mass=molecular_mass, molar_mass=molar_mass
    )


def _speed_value(speed, name="speed"):
    return quantity(speed, "m/s", name, nonnegative=True).to("m/s").magnitude


def speed_distribution(speed, temperature, molecular_mass=None, molar_mass=None):
    r"""Return the Maxwell–Boltzmann probability density $f(v)$ in $\mathrm{s/m}$."""
    _, _, alpha = _parameters(temperature, molecular_mass, molar_mass)
    velocity = _speed_value(speed)
    x = velocity / alpha
    value = 4.0 / math.sqrt(math.pi) * velocity**2 / alpha**3 * math.exp(-(x**2))
    return Q_(value, "s/m")


def distribution_ratio(speed1, speed2, temperature, molecular_mass=None, molar_mass=None):
    """Return $f(v_1)/f(v_2)$ for two nearby speed bands."""
    _, _, alpha = _parameters(temperature, molecular_mass, molar_mass)
    first = _speed_value(speed1, "speed1")
    second = _speed_value(speed2, "speed2")
    if second == 0:
        raise PhyscriptsError("speed2 must be positive when used as the ratio denominator")
    first_x = first / alpha
    second_x = second / alpha
    first_value = first**2 * math.exp(-(first_x**2))
    second_value = second**2 * math.exp(-(second_x**2))
    return Q_(first_value / second_value, "1")


def cumulative_fraction(speed, temperature, molecular_mass=None, molar_mass=None):
    """Return $P(V\\leq v)$ using the analytic Maxwell–Boltzmann CDF."""
    _, _, alpha = _parameters(temperature, molecular_mass, molar_mass)
    velocity = _speed_value(speed)
    x = velocity / alpha
    value = math.erf(x) - 2.0 * x * math.exp(-(x**2)) / math.sqrt(math.pi)
    # Protect against a last-bit excursion outside the probability interval.
    value = min(1.0, max(0.0, value))
    return Q_(value, "1")


def fraction_between_speeds(
    lower_speed,
    upper_speed,
    temperature,
    molecular_mass=None,
    molar_mass=None,
):
    """Return the fraction of molecules with speeds in $[v_1,v_2]$."""
    lower = _speed_value(lower_speed, "lower_speed")
    upper = _speed_value(upper_speed, "upper_speed")
    if upper < lower:
        raise UnreachableError("upper_speed must be greater than or equal to lower_speed")
    if upper == lower:
        # Validate the thermal state even for an empty interval.
        _parameters(temperature, molecular_mass, molar_mass)
        return Q_(0.0, "1")
    lower_fraction = cumulative_fraction(
        Q_(lower, "m/s"), temperature, molecular_mass, molar_mass
    )
    upper_fraction = cumulative_fraction(
        Q_(upper, "m/s"), temperature, molecular_mass, molar_mass
    )
    return (upper_fraction - lower_fraction).to_base_units()


__all__ = [
    "characteristic_speeds",
    "cumulative_fraction",
    "distribution_ratio",
    "fraction_between_speeds",
    "mean_speed",
    "most_probable_speed",
    "rms_speed",
    "speed_distribution",
]
