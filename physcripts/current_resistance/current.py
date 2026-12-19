"""Electric current, drift velocity, and current density (OpenStax UP vol. 2, ch. 9.1–9.2).

The average current is $I = \\Delta Q / \\Delta t$. The current through a
conductor relates to the drift velocity of charge carriers by
$I = n q v_d A$, where $n$ is the free-charge number density, $q$ is the
carrier charge, $v_d$ is the drift velocity, and $A$ is the cross-sectional
area. Current density is $J = I/A = n q v_d$.
"""

import math

from .._validate import positive, quantity
from ..units import Q_, q
from . import constants


def average_current(charge, time):
    """Average current $I = \\Delta Q / \\Delta t$.

    Parameters
    ----------
    charge : quantity
        Total charge that flows, in coulombs.
    time : quantity
        Time interval, must be positive.

    Returns
    -------
    Quantity
        Current in amperes.
    """
    Q = q(charge).to("C")
    t = positive(time, "time").to("s")
    return (Q / t).to("A")


def charge_flowed(current, time):
    """Charge that flows: $Q = I \\, t$.

    Parameters
    ----------
    current : quantity
        Current in amperes.
    time : quantity
        Time interval.

    Returns
    -------
    Quantity
        Charge in coulombs.
    """
    I = quantity(current, "A", "current")
    t = quantity(time, "s", "time")
    return (I * t).to("C")


def time_for_charge(current, charge):
    """Time for a given charge to flow: $t = Q / I$.

    Parameters
    ----------
    current : quantity
        Current in amperes, must be positive.
    charge : quantity
        Charge in coulombs.

    Returns
    -------
    Quantity
        Time in seconds.
    """
    I = positive(current, "current").to("A")
    Q = q(charge).to("C")
    return (Q / I).to("s")


def _area_from_diameter(diameter):
    d = positive(diameter, "diameter").to("m")
    radius = d / 2
    return math.pi * radius**2


def current_density(current, area=None, diameter=None):
    """Current density magnitude $J = I / A$.

    Provide either `area` or `diameter` (for a circular wire).

    Parameters
    ----------
    current : quantity
        Current in amperes.
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Current density in A/m².
    """
    I = quantity(current, "A", "current")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (I / A).to("A/m**2")


def current_from_density(current_density, area=None, diameter=None):
    """Current from current density: $I = J \\, A$.

    Provide either `area` or `diameter` (for a circular wire).

    Parameters
    ----------
    current_density : quantity
        Current density in A/m².
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Current in amperes.
    """
    J = positive(current_density, "current_density").to("A/m**2")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (J * A).to("A")


def drift_velocity(current, number_density, carrier_charge, area=None, diameter=None):
    """Drift velocity magnitude from $I = n q v_d A$.

    Returns the magnitude $|v_d| = I / (n |q| A)$. Provide either `area`
    or `diameter` (for a circular wire).

    Parameters
    ----------
    current : quantity
        Current in amperes.
    number_density : quantity
        Free-charge number density in 1/m³.
    carrier_charge : quantity
        Charge of each carrier in coulombs (sign is ignored; magnitude used).
    area : quantity, optional
        Cross-sectional area in m².
    diameter : quantity, optional
        Wire diameter in metres (circular cross-section).

    Returns
    -------
    Quantity
        Drift speed in m/s.
    """
    I = quantity(current, "A", "current")
    n = positive(number_density, "number_density").to("1/m**3")
    q_abs = abs(q(carrier_charge).to("C"))
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError("carrier_charge must be nonzero")
    if area is not None:
        A = positive(area, "area").to("m**2")
    elif diameter is not None:
        A = _area_from_diameter(diameter)
    else:
        from ..errors import InsufficientDataError

        raise InsufficientDataError("provide either 'area' or 'diameter'")
    return (I / (n * q_abs * A)).to("m/s")


def drift_velocity_from_density(current_density, number_density, carrier_charge):
    """Drift velocity magnitude from $J = n q v_d$.

    Returns $|v_d| = J / (n |q|)$.

    Parameters
    ----------
    current_density : quantity
        Current density in A/m².
    number_density : quantity
        Free-charge number density in 1/m³.
    carrier_charge : quantity
        Charge of each carrier in coulombs (magnitude used).

    Returns
    -------
    Quantity
        Drift speed in m/s.
    """
    J = positive(current_density, "current_density").to("A/m**2")
    n = positive(number_density, "number_density").to("1/m**3")
    q_abs = abs(q(carrier_charge).to("C"))
    if q_abs.magnitude == 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError("carrier_charge must be nonzero")
    return (J / (n * q_abs)).to("m/s")


def number_density(mass_density, molar_mass, free_electrons_per_atom=1):
    """Free-charge number density from mass density and molar mass.

    $n = \\frac{\\rho_{mass} N_A}{M} \\times f$, where $f$ is the number of
    free electrons contributed per atom.

    Parameters
    ----------
    mass_density : quantity
        Mass density of the material in kg/m³.
    molar_mass : quantity
        Molar mass in kg/mol (or g/mol, converted automatically).
    free_electrons_per_atom : int, optional
        Number of free electrons per atom (default 1).

    Returns
    -------
    Quantity
        Number density in 1/m³.
    """
    rho = positive(mass_density, "mass_density").to("kg/m**3")
    M = positive(molar_mass, "molar_mass").to("kg/mol")
    f = int(free_electrons_per_atom)
    if f < 0:
        from ..errors import PhyscriptsError

        raise PhyscriptsError("free_electrons_per_atom must be nonnegative")
    n = rho * constants.AVOGADRO_CONSTANT / M * f
    return n.to("1/m**3")


__all__ = [
    "average_current",
    "charge_flowed",
    "time_for_charge",
    "current_density",
    "current_from_density",
    "drift_velocity",
    "drift_velocity_from_density",
    "number_density",
]
