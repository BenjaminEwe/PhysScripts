"""Electrical energy and power (OpenStax University Physics vol. 2, ch. 9.5).

Electric power has the equivalent forms $P = V I = I^2 R = V^2 / R$.
The energy used over a time interval is $E = P t$. The kilowatt-hour is
$1\\ \\mathrm{kW\\cdot h} = 3.6\\times 10^6$ J.
"""

import math

from .._validate import nonnegative, positive, quantity
from ..units import Q_, q


def power(voltage, current):
    """Electric power: $P = V I$.

    Parameters
    ----------
    voltage : quantity
        Voltage across the device in volts.
    current : quantity
        Current through the device in amperes, must be nonnegative.

    Returns
    -------
    Quantity
        Power in watts.
    """
    V = q(voltage).to("V")
    I = nonnegative(current, "current").to("A")
    return (V * I).to("W")


def power_from_current_resistance(current, resistance):
    """Power dissipated by a resistor: $P = I^2 R$.

    Parameters
    ----------
    current : quantity
        Current through the resistor in amperes, must be nonnegative.
    resistance : quantity
        Resistance in ohms, must be positive.

    Returns
    -------
    Quantity
        Power in watts.
    """
    I = nonnegative(current, "current").to("A")
    R = positive(resistance, "resistance").to("ohm")
    return (I**2 * R).to("W")


def power_from_voltage_resistance(voltage, resistance):
    """Power dissipated by a resistor: $P = V^2 / R$.

    Parameters
    ----------
    voltage : quantity
        Voltage across the resistor in volts.
    resistance : quantity
        Resistance in ohms, must be positive.

    Returns
    -------
    Quantity
        Power in watts.
    """
    V = q(voltage).to("V")
    R = positive(resistance, "resistance").to("ohm")
    return (V**2 / R).to("W")


def energy(power, time):
    """Energy used: $E = P t$.

    Parameters
    ----------
    power : quantity
        Power in watts, must be nonnegative.
    time : quantity
        Time interval.

    Returns
    -------
    Quantity
        Energy in joules.
    """
    P = nonnegative(power, "power").to("W")
    t = quantity(time, "s", "time")
    return (P * t).to("J")


def energy_kwh(power, time):
    """Energy used in kilowatt-hours: $E = P t$ expressed in kW·h.

    Parameters
    ----------
    power : quantity
        Power in watts (or kW), must be nonnegative.
    time : quantity
        Time interval (any time unit).

    Returns
    -------
    Quantity
        Energy in kilowatt-hours.
    """
    P = nonnegative(power, "power").to("kW")
    t = quantity(time, "h", "time")
    return (P * t).to("kW*h")


def max_voltage_for_power(resistance, max_power):
    """Maximum voltage for a power-rated resistor: $V = \\sqrt{P_{max} R}$.

    Parameters
    ----------
    resistance : quantity
        Resistance in ohms, must be positive.
    max_power : quantity
        Maximum power rating in watts, must be positive.

    Returns
    -------
    Quantity
        Maximum voltage in volts.
    """
    R = positive(resistance, "resistance").to("ohm")
    P = positive(max_power, "max_power").to("W")
    return Q_(math.sqrt(P.magnitude * R.magnitude), "V")


def current_from_power_voltage(power, voltage):
    """Current from power and voltage: $I = P / V$.

    Parameters
    ----------
    power : quantity
        Power in watts, must be positive.
    voltage : quantity
        Voltage in volts, must be nonzero.

    Returns
    -------
    Quantity
        Current in amperes.
    """
    P = positive(power, "power").to("W")
    V = q(voltage).to("V")
    if V.magnitude == 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError("voltage must be nonzero")
    return (P / V).to("A")


def resistance_from_power_voltage(power, voltage):
    """Resistance from power and voltage: $R = V^2 / P$.

    Parameters
    ----------
    power : quantity
        Power in watts, must be positive.
    voltage : quantity
        Voltage in volts.

    Returns
    -------
    Quantity
        Resistance in ohms.
    """
    P = positive(power, "power").to("W")
    V = q(voltage).to("V")
    return (V**2 / P).to("ohm")


__all__ = [
    "power",
    "power_from_current_resistance",
    "power_from_voltage_resistance",
    "energy",
    "energy_kwh",
    "max_voltage_for_power",
    "current_from_power_voltage",
    "resistance_from_power_voltage",
]
