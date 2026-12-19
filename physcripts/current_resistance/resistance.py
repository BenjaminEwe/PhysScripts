"""Resistivity, resistance, and their temperature dependence (OpenStax UP vol. 2, ch. 9.3).

The resistance of a cylindrical conductor is $R = \\rho L / A$, where $\\rho$
is the resistivity, $L$ is the length, and $A$ is the cross-sectional area.
Resistivity depends on temperature approximately linearly:
$\\rho(T) = \\rho_0\\,[1 + \\alpha (T - T_0)]$, and likewise for resistance.
"""

import math

from .._validate import positive, quantity
from ..units import Q_, q


def _area_from_diameter(diameter):
    d = positive(diameter, "diameter").to("m")
    radius = d / 2
    return math.pi * radius**2


def resistance(resistivity, length, area=None, diameter=None):
    """Resistance of a cylindrical conductor: $R = \\rho L / A$.

    Provide either `area` or `diameter` (for a circular wire).

    Parameters
    ----------
    resistivity : quantity
        Resistivity in Ω·m.
    length : quantity
        Length of the conductor, must be positive.
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Resistance in ohms.
    """
    rho = positive(resistivity, "resistivity").to("ohm*m")
    L = positive(length, "length").to("m")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (rho * L / A).to("ohm")


def resistivity_from_resistance(resistance, length, area=None, diameter=None):
    """Resistivity from resistance, length, and area: $\\rho = R A / L$.

    Provide either `area` or `diameter` (for a circular wire).

    Parameters
    ----------
    resistance : quantity
        Resistance in ohms, must be positive.
    length : quantity
        Length of the conductor, must be positive.
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Resistivity in Ω·m.
    """
    R = positive(resistance, "resistance").to("ohm")
    L = positive(length, "length").to("m")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (R * A / L).to("ohm*m")


def length_from_resistance(resistance, resistivity, area=None, diameter=None):
    """Length of a conductor from its resistance: $L = R A / \\rho$.

    Provide either `area` or `diameter` (for a circular wire).

    Parameters
    ----------
    resistance : quantity
        Resistance in ohms, must be positive.
    resistivity : quantity
        Resistivity in Ω·m, must be positive.
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Length in metres.
    """
    R = positive(resistance, "resistance").to("ohm")
    rho = positive(resistivity, "resistivity").to("ohm*m")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (R * A / rho).to("m")


def resistivity_at_temperature(resistivity0, temp_coeff, temp0, temperature):
    """Resistivity at a new temperature: $\\rho = \\rho_0 [1 + \\alpha (T - T_0)]$.

    Parameters
    ----------
    resistivity0 : quantity
        Resistivity at the reference temperature, in Ω·m.
    temp_coeff : quantity
        Temperature coefficient of resistivity, in 1/K (or 1/°C).
    temp0 : quantity
        Reference temperature.
    temperature : quantity
        Target temperature.

    Returns
    -------
    Quantity
        Resistivity at the target temperature, in Ω·m.
    """
    rho0 = positive(resistivity0, "resistivity0").to("ohm*m")
    alpha = q(temp_coeff).to("1/K")
    T0 = q(temp0).to("K")
    T = q(temperature).to("K")
    factor = 1 + alpha * (T - T0)
    if factor.magnitude <= 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError(
            f"resistivity would be nonpositive (factor {factor:~P}); "
            "the linear model is outside its valid range"
        )
    return (rho0 * factor).to("ohm*m")


def resistance_at_temperature(resistance0, temp_coeff, temp0, temperature):
    """Resistance at a new temperature: $R = R_0 [1 + \\alpha (T - T_0)]$.

    Parameters
    ----------
    resistance0 : quantity
        Resistance at the reference temperature, in ohms.
    temp_coeff : quantity
        Temperature coefficient of resistivity, in 1/K (or 1/°C).
    temp0 : quantity
        Reference temperature.
    temperature : quantity
        Target temperature.

    Returns
    -------
    Quantity
        Resistance at the target temperature, in ohms.
    """
    R0 = positive(resistance0, "resistance0").to("ohm")
    alpha = q(temp_coeff).to("1/K")
    T0 = q(temp0).to("K")
    T = q(temperature).to("K")
    factor = 1 + alpha * (T - T0)
    if factor.magnitude <= 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError(
            f"resistance would be nonpositive (factor {factor:~P}); "
            "the linear model is outside its valid range"
        )
    return (R0 * factor).to("ohm")


def temperature_for_resistance(resistance, resistance0, temp_coeff, temp0):
    """Temperature at which a resistor reaches a target resistance.

    Inverts $R = R_0 [1 + \\alpha (T - T_0)]$:
    $T = T_0 + (R/R_0 - 1) / \\alpha$.

    Parameters
    ----------
    resistance : quantity
        Target resistance in ohms, must be positive.
    resistance0 : quantity
        Resistance at the reference temperature, in ohms, must be positive.
    temp_coeff : quantity
        Temperature coefficient of resistivity, in 1/K, must be nonzero.
    temp0 : quantity
        Reference temperature.

    Returns
    -------
    Quantity
        Temperature in kelvin.
    """
    R = positive(resistance, "resistance").to("ohm")
    R0 = positive(resistance0, "resistance0").to("ohm")
    alpha = q(temp_coeff).to("1/K")
    if alpha.magnitude == 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError("temp_coeff must be nonzero")
    T0 = q(temp0).to("K")
    T = T0 + (R / R0 - 1) / alpha
    return T.to("K")


def resistivity_from_field_and_density(electric_field, current_density):
    """Resistivity from the microscopic form: $\\rho = E / J$.

    Parameters
    ----------
    electric_field : quantity
        Electric field in V/m.
    current_density : quantity
        Current density in A/m², must be positive.

    Returns
    -------
    Quantity
        Resistivity in Ω·m.
    """
    E = q(electric_field).to("V/m")
    J = positive(current_density, "current_density").to("A/m**2")
    return (E / J).to("ohm*m")


def conductivity(resistivity):
    """Electrical conductivity: $\\sigma = 1 / \\rho$.

    Parameters
    ----------
    resistivity : quantity
        Resistivity in Ω·m, must be positive.

    Returns
    -------
    Quantity
        Conductivity in S/m.
    """
    rho = positive(resistivity, "resistivity").to("ohm*m")
    return (1 / rho).to("S/m")


__all__ = [
    "resistance",
    "resistivity_from_resistance",
    "length_from_resistance",
    "resistivity_at_temperature",
    "resistance_at_temperature",
    "temperature_for_resistance",
    "resistivity_from_field_and_density",
    "conductivity",
]
