"""Pendulums (ch. 15.4).

All formulas are the small-angle approximations:

* simple pendulum: $T = 2\\\\pi\\\\sqrt{L/g}$,
* physical pendulum: $T = 2\\\\pi\\\\sqrt{I/(m g d)}$, with d the distance
  from the pivot to the centre of mass,
* torsional pendulum: $T = 2\\\\pi\\\\sqrt{I/\\\\kappa}$.
"""

import math

from ..errors import PhyscriptsError
from ..units import Q_
from ._validate import positive

DEFAULT_G = Q_(9.81, "m/s**2")


def simple_period(length, gravitational_acceleration=None):
    """Small-angle period of a simple pendulum of length L:
    $T = 2\\\\pi\\\\sqrt{L/g}$. ``gravitational_acceleration`` defaults to
    $g = 9.81\\\\ \\\\mathrm{m/s^2}$ (Earth)."""
    l = positive(length, "length")
    g = positive(
        DEFAULT_G if gravitational_acceleration is None else gravitational_acceleration,
        "gravitational_acceleration",
    )
    return 2 * math.pi * (l / g) ** 0.5


def simple_length(period, gravitational_acceleration=None):
    """Length of a simple pendulum with the given small-angle period (the
    inverse problem): $L = g T^2 / (4\\\\pi^2)$. ``gravitational_acceleration``
    defaults to $g = 9.81\\\\ \\\\mathrm{m/s^2}$ (Earth)."""
    t = positive(period, "period")
    g = positive(
        DEFAULT_G if gravitational_acceleration is None else gravitational_acceleration,
        "gravitational_acceleration",
    )
    return g * t**2 / (4 * math.pi**2)


def physical_period(
    moment_of_inertia, mass, distance_to_pivot, gravitational_acceleration=None
):
    """Small-angle period of a physical pendulum with moment of inertia I
    about the pivot, mass m and centre of mass a distance d from the pivot:
    $T = 2\\\\pi\\\\sqrt{I/(m g d)}$. ``gravitational_acceleration`` defaults to
    $g = 9.81\\\\ \\\\mathrm{m/s^2}$ (Earth)."""
    inertia = positive(moment_of_inertia, "moment_of_inertia")
    m = positive(mass, "mass")
    d = positive(distance_to_pivot, "distance_to_pivot")
    g = positive(
        DEFAULT_G if gravitational_acceleration is None else gravitational_acceleration,
        "gravitational_acceleration",
    )
    return 2 * math.pi * (inertia / (m * g * d)) ** 0.5


def torsional_period(moment_of_inertia, torsion_constant):
    """Period of a torsional pendulum with moment of inertia I and torsion
    constant $\\\\kappa$: $T = 2\\\\pi\\\\sqrt{I/\\\\kappa}$."""
    inertia = positive(moment_of_inertia, "moment_of_inertia")
    kappa = positive(torsion_constant, "torsion_constant")
    return 2 * math.pi * (inertia / kappa) ** 0.5
