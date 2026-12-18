"""Uniform circular motion (ch. 4.4).

Relations v = ω·r, ω = 2π/T = 2πf and a_c = v²/r = ω²·r for motion of radius
``r``. The angular velocity may be given as a period, a frequency, or a
rotational speed (rpm); exactly one of these is accepted at a time.
"""


import math

from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError
from ..units import Q_, q

TWO_PI = 2 * math.pi


def _radius(radius):
    r = q(radius)
    if r.magnitude <= 0:
        raise PhyscriptsError(f"radius must be positive, got {r:~P}")
    return r


def _angular_velocity(period=None, frequency=None, rotational_speed=None):
    given = [g for g in (period, frequency, rotational_speed) if g is not None]
    if len(given) > 1:
        raise InconsistentDataError(
            "give only one of period, frequency and rotational_speed"
        )
    if not given:
        raise InsufficientDataError(
            "the angular velocity needs a period, a frequency or a "
            "rotational speed"
        )
    if period is not None:
        T = q(period)
        if T.magnitude <= 0:
            raise PhyscriptsError(f"period must be positive, got {T:~P}")
        return (TWO_PI / T).to("radian / second")
    if frequency is not None:
        f = q(frequency)
        if f.magnitude <= 0:
            raise PhyscriptsError(f"frequency must be positive, got {f:~P}")
        return (TWO_PI * f).to("radian / second")
    n = q(rotational_speed)
    if n.magnitude <= 0:
        raise PhyscriptsError(
            f"rotational speed must be positive, got {n:~P}"
        )
    # rpm converts straight to radian/second in pint (1 rpm = 2π/60 rad/s).
    return n.to("radian / second")


def angular_velocity(period=None, frequency=None, rotational_speed=None):
    """Angular velocity ω in rad/s from exactly one of ``period``,
    ``frequency`` or ``rotational_speed`` (e.g. ``"10000 rpm"``)."""
    return _angular_velocity(period, frequency, rotational_speed)


def speed(radius, period=None, frequency=None, rotational_speed=None,
          angular_velocity=None):
    """Circular speed v = ω·r, from the radius and the angular velocity
    (given directly or via exactly one of ``period``, ``frequency``,
    ``rotational_speed``)."""
    r = _radius(radius)
    omega = (
        q(angular_velocity)
        if angular_velocity is not None
        else _angular_velocity(period, frequency, rotational_speed)
    )
    # Divide by omega as a plain 1/s so no stray radian factors remain.
    return (r * omega.to("1/s")).to(f"{r.units!s} / s")


def centripetal_acceleration(radius, speed=None, period=None, frequency=None,
                             rotational_speed=None, angular_velocity=None):
    """Centripetal acceleration a_c = v²/r = ω²·r, from the radius and the
    circular speed or angular velocity (directly or via exactly one of
    ``period``, ``frequency``, ``rotational_speed``)."""
    r = _radius(radius)
    v = (
        q(speed)
        if speed is not None
        else _speed(radius, period, frequency, rotational_speed, angular_velocity)
    )
    return (v**2 / r).to_base_units()

def _speed(radius, period, frequency, rotational_speed, angular_velocity):
    if angular_velocity is not None:
        return _radius(radius) * q(angular_velocity)
    try:
        return speed(
            radius,
            period=period,
            frequency=frequency,
            rotational_speed=rotational_speed,
        )
    except InsufficientDataError as exc:
        raise InsufficientDataError(
            "the centripetal acceleration needs a speed or an angular "
            "velocity (directly or via period, frequency or "
            "rotational_speed)"
        ) from exc


def radius(centripetal_acceleration, speed=None, period=None, frequency=None,
           rotational_speed=None, angular_velocity=None):
    """Radius r = a_c/v² = a_c/ω², from the centripetal acceleration and the
    circular speed or angular velocity (directly or via exactly one of
    ``period``, ``frequency``, ``rotational_speed``)."""
    a_c = q(centripetal_acceleration)
    if a_c.magnitude <= 0:
        raise PhyscriptsError(
            f"centripetal acceleration must be positive, got {a_c:~P}"
        )
    if speed is not None:
        v = q(speed)
        if v.magnitude <= 0:
            raise PhyscriptsError(f"speed must be positive, got {v:~P}")
        return v**2 / a_c
    if angular_velocity is not None:
        omega = q(angular_velocity)
    else:
        omega = _angular_velocity(period, frequency, rotational_speed)
    return (a_c / omega.to("1/s") ** 2).to_base_units()


def period(radius, speed):
    """Period T = 2π·r/v of circular motion with radius ``radius`` and
    circular speed ``speed``."""
    r = _radius(radius)
    v = q(speed)
    if v.magnitude <= 0:
        raise PhyscriptsError(f"speed must be positive, got {v:~P}")
    return TWO_PI * r / v
