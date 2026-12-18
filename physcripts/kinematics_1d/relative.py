"""Relative velocity along a straight line.

OpenStax treats relative motion formally in ch. 4.5, but one-dimensional
relative-velocity problems of the "boat in a river" kind are solved here with
plain ch. 3 average-velocity reasoning.
"""


from ..errors import PhyscriptsError
from ..units import Q_


def boat_speed_relative(current_speed, t_downstream, t_upstream):
    """Speed of a boat relative to the water.

    Given the river current ``v0`` and the times ``t_d`` and ``t_u`` the boat
    needs to cover the same distance L downstream (with the current) and
    upstream (against it):

        L / (v + v0) = t_d      L / (v - v0) = t_u

    which solves to ``v = v0 * (t_d + t_u) / (t_u - t_d)``.

    For ``t_u = 2 * t_d`` this gives ``v = 3 * v0``.
    """
    v0 = Q_(current_speed)
    td = Q_(t_downstream)
    tu = Q_(t_upstream)
    if tu.magnitude <= td.magnitude:
        raise PhyscriptsError(
            "upstream time must exceed downstream time (the boat is faster "
            f"relative to the water than the current); got t_upstream={tu:~P}, "
            f"t_downstream={td:~P}"
        )
    return v0 * (td + tu) / (tu - td)
