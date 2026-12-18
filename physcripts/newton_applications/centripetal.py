"""Centripetal force and circular-curve applications (chapter 6.3)."""

import math

from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError
from ..units import Q_, q
from ..kinematics_2d import circular
from ._validate import gravity, nonnegative, positive, speed as validate_speed


def _motion(speed_value, angular_velocity, period, frequency, rotational_speed):
    values = {
        "speed": speed_value,
        "angular_velocity": angular_velocity,
        "period": period,
        "frequency": frequency,
        "rotational_speed": rotational_speed,
    }
    given = [name for name, value in values.items() if value is not None]
    if not given:
        raise InsufficientDataError(
            "centripetal motion needs a speed, angular velocity, period, "
            "frequency, or rotational speed"
        )
    if len(given) > 1:
        raise InconsistentDataError(
            "give only one of speed, angular_velocity, period, frequency, "
            "and rotational_speed"
        )
    name = given[0]
    return name, values[name]


def _radius(value):
    return positive(value, "radius").to("m")


def _omega(value, name):
    if name == "angular_velocity":
        omega = q(value).to("radian/second")
    else:
        omega = circular.angular_velocity(**{name: value})
    if omega.magnitude == 0:
        raise PhyscriptsError("angular velocity must be nonzero")
    return omega


def _acceleration(radius, speed_value, angular_velocity, period, frequency, rotational_speed):
    r = _radius(radius)
    name, value = _motion(speed_value, angular_velocity, period, frequency, rotational_speed)
    if name == "speed":
        v = validate_speed(value)
        if v.magnitude == 0:
            raise PhyscriptsError("speed must be positive for circular motion")
        return (v**2 / r).to("m/s**2")
    omega = _omega(value, name)
    return (r * omega.to("1/s") ** 2).to("m/s**2")


def force(
    mass,
    radius,
    speed=None,
    angular_velocity=None,
    period=None,
    frequency=None,
    rotational_speed=None,
):
    """Magnitude of the net centripetal force, $F_c = m v^2/r = m \\omega^2 r$.

    Exactly one of ``speed``, ``angular_velocity``, ``period``, ``frequency``,
    or ``rotational_speed`` must be supplied.
    """
    m = positive(mass, "mass").to("kg")
    acceleration = _acceleration(
        radius, speed, angular_velocity, period, frequency, rotational_speed
    )
    return (m * acceleration).to_base_units()


def radius_from_force(
    force,
    mass,
    speed=None,
    angular_velocity=None,
    period=None,
    frequency=None,
    rotational_speed=None,
):
    """Radius of curvature from centripetal ``force``, ``mass``, and motion."""
    f = positive(force, "force").to("N")
    m = positive(mass, "mass").to("kg")
    name, value = _motion(speed, angular_velocity, period, frequency, rotational_speed)
    acceleration = (f / m).to("m/s**2")
    if name == "speed":
        v = validate_speed(value)
        if v.magnitude == 0:
            raise PhyscriptsError("speed must be positive for circular motion")
        return (v**2 / acceleration).to("m")
    omega = _omega(value, name)
    return (acceleration / omega.to("1/s") ** 2).to("m")


def minimum_static_coefficient(centripetal_force, normal_force):
    """Minimum $\\mu_s$ for friction to supply a centripetal force on a flat curve."""
    radial = nonnegative(centripetal_force, "centripetal_force").to("N")
    normal = positive(normal_force, "normal_force").to("N")
    return (radial / normal).to_base_units()


def unbanked_curve_coefficient(mass, radius, speed, g=None):
    """Minimum static coefficient for a car rounding an unbanked curve."""
    m = positive(mass, "mass").to("kg")
    radial = force(mass=m, radius=radius, speed=speed)
    normal = m * gravity(g)
    return minimum_static_coefficient(radial, normal)


def banked_angle(radius, speed, g=None):
    """Frictionless banking angle for a curve, $\\tan\\theta = v^2/(r g)$."""
    r = _radius(radius)
    v = validate_speed(speed)
    if v.magnitude == 0:
        raise PhyscriptsError("speed must be positive for a banked curve")
    ratio = (v**2 / (r * gravity(g))).to_base_units().magnitude
    return Q_(math.atan(ratio), "radian")
