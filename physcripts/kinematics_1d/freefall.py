"""Free fall (ch. 3.5).

Vertical motion with a = -g. The y axis is positive upward; air resistance is
ignored. ``g`` is always an explicit parameter with a default of 9.81 m/s^2
(exam problems commonly use 9.82 m/s^2) — never a hidden constant.
"""


from ..errors import PhyscriptsError, UnreachableError
from ..units import Q_, q
from . import suvat

DEFAULT_G = Q_(9.81, "m/s**2")


def time_to_ground(start_height, v0=Q_(0, "m/s"), g=DEFAULT_G, *, all_roots=False):
    """Time(s) at which a body launched from ``start_height`` with initial
    velocity ``v0`` (positive upward) reaches the ground (y = 0).

    By default only the physical answer is returned: the smallest positive
    time. With ``all_roots=True`` every mathematical root is returned as a
    list (including unphysical negative times).
    """
    sols = suvat.solve(
        x0=q(start_height), x=Q_(0, "m"), v0=q(v0), a=-q(g), all_roots=True
    )
    times = sorted(s.t for s in sols)
    if all_roots:
        return times
    positive = [t for t in times if t.magnitude > 0]
    if not positive:
        raise UnreachableError("the body never reaches the ground for t > 0")
    return positive[0]


def time_to_height(v0, target_height, g=DEFAULT_G, start_height=Q_(0, "m"), *, all_roots=False):
    """Time(s) at which a body launched vertically with ``v0`` (positive
    upward) reaches ``target_height`` above the start height.

    Raises :class:`UnreachableError` if the trajectory never gets there.
    """
    target_q = q(target_height)
    try:
        sols = suvat.solve(
            x0=q(start_height), x=target_q, v0=q(v0), a=-q(g), all_roots=True
        )
    except UnreachableError as exc:
        raise UnreachableError(
            f"the body never reaches height {target_q:~P}: {exc}"
        ) from None
    times = sorted(s.t for s in sols)
    if all_roots:
        return times
    positive = [t for t in times if t.magnitude > 0]
    if not positive:
        raise UnreachableError(
            f"the body never reaches height {Q_(target_height):~P} for t > 0"
        )
    return positive[0]


def apex(v0, g=DEFAULT_G, start_height=Q_(0, "m")):
    """Apex of a vertical throw: returns ``(time_to_apex, max_height)``.

    ``v0`` must be positive (upward); a downward launch has its apex at the
    start.
    """
    v0 = q(v0)
    g_q = q(g)
    if v0.magnitude < 0:
        raise PhyscriptsError(
            "apex requires an upward initial velocity (v0 > 0); for a downward "
            "throw the apex is the starting point"
        )
    t_apex = v0 / g_q
    h_max = q(start_height) + v0**2 / (2 * g_q)
    return t_apex, h_max


def meeting_height(v0_thrown, drop_height, g=DEFAULT_G):
    """Where a ball thrown upward from the ground meets a ball dropped from
    ``drop_height`` at the same instant.

    Both experience the same g, so the meeting time follows from
    ``v0 * t = drop_height``. Returns ``(meeting_time, meeting_height)``.
    """
    v0 = q(v0_thrown)
    h = q(drop_height)
    if v0.magnitude <= 0:
        raise PhyscriptsError(
            "the thrown ball must be launched upward (v0 > 0) for the two "
            "balls to meet above the ground"
        )
    t_meet = h / v0
    y_meet = v0 * t_meet - q(g) * t_meet**2 / 2
    return t_meet, y_meet


def local_g(drop_height, fall_time):
    """Local gravitational acceleration from a drop test from rest:
    ``g = 2 h / t^2``.

    (Determining a planet's radius from this value is ch. 13 functionality.)
    """
    h = q(drop_height)
    t = q(fall_time)
    if t.magnitude <= 0 or h.magnitude <= 0:
        raise PhyscriptsError("drop height and fall time must be positive")
    return 2 * h / t**2
