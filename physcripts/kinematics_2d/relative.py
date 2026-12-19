"""Relative motion in two dimensions (ch. 4.5).

Velocities transform between reference frames by vector addition:
v_AC = v_AB + v_BC. The river-crossing helpers treat the common special case
of a boat on a flowing river, with the current along +x and the crossing
along +y.
"""


import math

from ..errors import PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_, q
from . import vectors


def compose(v1, v2):
    """Total velocity from two successive frame changes: v_AC = v_AB + v_BC."""
    return vectors.add(v1, v2)


def difference(v1, v2):
    """Velocity of object 1 relative to object 2: v1 − v2."""
    return vectors.subtract(v1, v2)


def _check_river(boat_speed, current_speed, river_width):
    boat = q(boat_speed)
    current = q(current_speed)
    width = q(river_width)
    if boat.magnitude <= 0:
        raise PhyscriptsError(f"boat speed must be positive, got {boat:~P}")
    if current.magnitude < 0:
        raise PhyscriptsError(
            f"current speed must not be negative, got {current:~P}"
        )
    if width.magnitude <= 0:
        raise PhyscriptsError(f"river width must be positive, got {width:~P}")
    return boat, current, width


def crossing_with_straight_heading(boat_speed, current_speed, river_width):
    """Crossing a river heading straight across (boat velocity perpendicular
    to the current).

    Returns a dict with the ``"crossing_time"`` (river_width / boat_speed),
    the downstream ``"drift"`` accumulated during the crossing, and the
    ``"ground_speed"`` (magnitude of the total velocity).
    """
    boat, current, width = _check_river(boat_speed, current_speed, river_width)
    t = width / boat
    return ResultTable({
        "crossing_time": t,
        "drift": current * t,
        "ground_speed": vectors.magnitude((current, boat)),
    })


def straight_crossing_heading(boat_speed, current_speed, river_width):
    """Heading that lands the boat straight across from its starting point.

    The boat must head upstream by asin(current_speed / boat_speed), which is
    only possible when the boat is faster than the current — otherwise an
    :class:`~physcripts.errors.UnreachableError` is raised.

    Returns a dict with the ``"heading"`` angle (Quantity in radians,
    measured upstream from the straight-across direction) and the
    ``"crossing_time"`` (river_width / (boat_speed·cos(heading))).
    """
    boat, current, width = _check_river(boat_speed, current_speed, river_width)
    if boat.magnitude <= current.magnitude:
        raise UnreachableError(
            f"a boat speed of {boat:~P} cannot beat a current of "
            f"{current:~P}: there is no heading that crosses straight across"
        )
    s = current / boat
    heading = Q_(math.asin(s.magnitude), "radian")
    across_speed = boat * math.cos(heading.magnitude)
    return ResultTable({"heading": heading, "crossing_time": width / across_speed})
