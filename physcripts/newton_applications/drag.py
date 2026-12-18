"""Linear, quadratic, and Stokes drag with terminal speeds (chapter 6.4)."""

import math

from ..units import Q_
from ._validate import (
    dimensionless,
    gravity,
    nonnegative,
    positive,
    speed as validate_speed,
)


def _positive_unit(value, unit, name):
    return positive(value, name).to(unit)


def _nonnegative_unit(value, unit, name):
    return nonnegative(value, name).to(unit)


def linear_force(speed, drag_coefficient):
    """Magnitude of linear drag, $F_d = b v$."""
    v = validate_speed(speed)
    b = _nonnegative_unit(drag_coefficient, "kg/s", "drag_coefficient")
    return (b * v).to_base_units()


def quadratic_force(speed, air_density, drag_coefficient, area):
    """Magnitude of quadratic drag, $F_d = \\tfrac12 \\rho C_d A v^2$."""
    v = validate_speed(speed)
    rho = _nonnegative_unit(air_density, "kg/m**3", "air_density")
    cd = dimensionless(drag_coefficient, "drag_coefficient")
    area_q = _nonnegative_unit(area, "m**2", "area")
    return (0.5 * rho * cd * area_q * v**2).to_base_units()


def stokes_force(speed, radius, viscosity):
    """Magnitude of Stokes drag on a sphere, $F_d = 6\\pi\\eta r v$."""
    v = validate_speed(speed)
    r = _positive_unit(radius, "m", "radius")
    eta = _nonnegative_unit(viscosity, "kg/(m*s)", "viscosity")
    return (6 * math.pi * eta * r * v).to_base_units()


def terminal_speed_linear(mass, drag_coefficient, g=None):
    """Terminal speed for linear drag, $v_t = mg/b$."""
    m = _positive_unit(mass, "kg", "mass")
    b = _positive_unit(drag_coefficient, "kg/s", "drag_coefficient")
    return (m * gravity(g) / b).to("m/s")


def terminal_speed_quadratic(mass, air_density, drag_coefficient, area, g=None):
    """Terminal speed for quadratic drag, $v_t = \\sqrt{2mg/(\\rho C_d A)}$."""
    m = _positive_unit(mass, "kg", "mass")
    rho = _positive_unit(air_density, "kg/m**3", "air_density")
    cd = dimensionless(drag_coefficient, "drag_coefficient", positive_value=True)
    area_q = _positive_unit(area, "m**2", "area")
    ratio = (2 * m * gravity(g) / (rho * cd * area_q)).to_base_units()
    return (ratio ** 0.5).to("m/s")


def terminal_speed_stokes(mass, radius, viscosity, g=None):
    """Terminal speed for Stokes drag, $v_t = mg/(6\\pi\\eta r)$."""
    m = _positive_unit(mass, "kg", "mass")
    r = _positive_unit(radius, "m", "radius")
    eta = _positive_unit(viscosity, "kg/(m*s)", "viscosity")
    ratio = (m * gravity(g) / (6 * math.pi * eta * r)).to_base_units()
    return Q_(ratio.magnitude, ratio.units).to("m/s")


def linear_decay_velocity(initial_speed, drag_coefficient, mass, t):
    """Velocity of a coasting object under linear drag, $v=v_0e^{-bt/m}$."""
    v0 = validate_speed(initial_speed, "initial_speed")
    b = _positive_unit(drag_coefficient, "kg/s", "drag_coefficient")
    m = _positive_unit(mass, "kg", "mass")
    time = nonnegative(t, "t").to("s")
    exponent = (b * time / m).to_base_units().magnitude
    return (v0 * math.exp(-exponent)).to("m/s")


def linear_decay_position(initial_speed, drag_coefficient, mass, t):
    """Distance travelled by a coasting object under linear drag."""
    v0 = validate_speed(initial_speed, "initial_speed")
    b = _positive_unit(drag_coefficient, "kg/s", "drag_coefficient")
    m = _positive_unit(mass, "kg", "mass")
    time = nonnegative(t, "t").to("s")
    exponent = (b * time / m).to_base_units().magnitude
    limiting_distance = (m * v0 / b).to("m")
    return (limiting_distance * -math.expm1(-exponent)).to("m")


def linear_fall_velocity(mass, drag_coefficient, t, initial_speed="0 m/s", g=None):
    """Downward velocity of a falling object with linear drag.

    The positive direction is downward and the initial speed is nonnegative.
    """
    m = _positive_unit(mass, "kg", "mass")
    b = _positive_unit(drag_coefficient, "kg/s", "drag_coefficient")
    time = nonnegative(t, "t").to("s")
    v0 = validate_speed(initial_speed, "initial_speed")
    terminal = terminal_speed_linear(m, b, g)
    exponent = (b * time / m).to_base_units().magnitude
    return (terminal + (v0 - terminal) * math.exp(-exponent)).to("m/s")
