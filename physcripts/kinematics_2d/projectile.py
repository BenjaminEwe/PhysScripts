"""Projectile motion (ch. 4.3).

Two-dimensional motion with constant horizontal velocity and vertical free
fall. The launch point sits at ``launch_height`` above the landing level
(default 0); angles are measured from the horizontal; air resistance is
ignored. ``g`` defaults to 9.81 m/s^2 and is always an explicit parameter
(never a hidden constant).
"""


import math

from ..errors import PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_, q
from ..kinematics_1d.freefall import DEFAULT_G


def _parts(launch_speed, launch_angle, g, launch_height):
    v0 = q(launch_speed)
    if v0.magnitude < 0:
        raise PhyscriptsError(f"launch speed must not be negative, got {v0:~P}")
    g_q = q(g)
    if g_q.magnitude <= 0:
        raise PhyscriptsError(f"g must be positive, got {g_q:~P}")
    h = q(launch_height)
    if h.magnitude < 0:
        raise PhyscriptsError(
            f"launch height must not be negative, got {h:~P}"
        )
    theta = q(launch_angle).to("radian")
    return v0 * math.cos(theta.magnitude), v0 * math.sin(theta.magnitude), g_q, h


def state(t, launch_speed, launch_angle, g=DEFAULT_G, launch_height=Q_(0, "m")):
    """Position and velocity of the projectile at time ``t`` after launch.

    Returns a dict with the keys ``"x"``, ``"y"``, ``"vx"`` and ``"vy"``.
    """
    vx0, vy0, g_q, h = _parts(launch_speed, launch_angle, g, launch_height)
    t_q = q(t)
    return ResultTable({
        "x": vx0 * t_q,
        "y": h + vy0 * t_q - g_q * t_q**2 / 2,
        "vx": vx0,
        "vy": vy0 - g_q * t_q,
    })


def time_of_flight(launch_speed, launch_angle, g=DEFAULT_G, launch_height=Q_(0, "m")):
    """Time at which the projectile returns to the landing level
    (y = −launch_height below the launch point)."""
    vx0, vy0, g_q, h = _parts(launch_speed, launch_angle, g, launch_height)
    disc = math.sqrt(vy0.magnitude**2 + 2 * g_q.magnitude * h.magnitude)
    return (vy0 + Q_(disc, vy0.units)) / g_q


def max_height(launch_speed, launch_angle, g=DEFAULT_G, launch_height=Q_(0, "m")):
    """Greatest height above the landing level, reached when the vertical
    velocity vanishes: launch_height + (v0·sinθ)²/(2g)."""
    _vx0, vy0, g_q, h = _parts(launch_speed, launch_angle, g, launch_height)
    return h + vy0**2 / (2 * g_q)


def range(launch_speed, launch_angle, g=DEFAULT_G, launch_height=Q_(0, "m")):
    """Horizontal distance covered when the projectile returns to the landing
    level: v0·cosθ × time of flight."""
    vx0, _vy0, _g_q, _h = _parts(launch_speed, launch_angle, g, launch_height)
    return vx0 * time_of_flight(launch_speed, launch_angle, g, launch_height)


def trajectory(x, launch_speed, launch_angle, g=DEFAULT_G, launch_height=Q_(0, "m")):
    """Height of the trajectory at horizontal position ``x``.

    The trajectory only exists between launch (x = 0) and the landing point,
    so an ``x`` outside [0, range] raises
    :class:`~physcripts.errors.UnreachableError`.
    """
    vx0, vy0, g_q, h = _parts(launch_speed, launch_angle, g, launch_height)
    x_q = q(x)
    landing_x = (vx0 * time_of_flight(launch_speed, launch_angle, g, launch_height)).magnitude
    if x_q.magnitude < 0 or x_q.magnitude > landing_x:
        raise UnreachableError(
            f"x = {x_q:~P} lies outside the trajectory (0 to {landing_x:g} m)"
        )
    return (
        h
        + x_q * math.tan(q(launch_angle).to("radian").magnitude)
        - g_q * x_q**2 / (2 * vx0**2)
    )


def angles_for_range(target_range, launch_speed, g=DEFAULT_G):
    """Launch angle(s) that hit a target ``target_range`` away on level ground
    with launch speed ``launch_speed``.

    From R = v0²·sin(2θ)/g there are generally two complementary answers,
    returned as a list in degrees; for the maximum range the single answer
    45° is returned. Raises :class:`~physcripts.errors.UnreachableError` when
    the target range exceeds the maximum range v0²/g.
    """
    R = q(target_range).magnitude
    v0 = q(launch_speed).magnitude
    g_q = q(g).magnitude
    if v0 <= 0:
        raise PhyscriptsError(f"launch speed must be positive, got {q(launch_speed):~P}")
    if g_q <= 0:
        raise PhyscriptsError(f"g must be positive, got {q(g):~P}")
    if R < 0:
        raise PhyscriptsError(f"target range must not be negative, got {q(target_range):~P}")
    s = R * g_q / v0**2  # sin(2θ)
    if s > 1:
        raise UnreachableError(
            f"target range {q(target_range):~P} exceeds the maximum range "
            f"{Q_(v0**2 / g_q, 'm'):~P} for launch speed {q(launch_speed):~P}"
        )
    base = math.asin(min(s, 1.0)) / 2  # radian
    if s == 1:
        return [Q_(45, "degree")]
    return [
        Q_(base, "radian").to("degree"),
        Q_(math.pi / 2 - base, "radian").to("degree"),
    ]
