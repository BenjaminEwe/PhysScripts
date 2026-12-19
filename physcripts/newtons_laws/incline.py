"""Normal force and motion on an incline (ch. 5.6).

For a mass $m$ on a plane inclined at $\\\\theta$ to the horizontal, the
weight splits into $m g \\\\sin\\\\theta$ parallel to the plane and
$m g \\\\cos\\\\theta$ perpendicular to it. With no other forces
perpendicular to the plane, the normal force is $N = m g \\\\cos\\\\theta$.
"""

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ..units import q
from ._validate import in_unit, positive
from .weight import _g

_MAX_ANGLE = q(90.0, "degree")


def _angle(angle):
    """Validate an incline angle: 0 <= theta < 90 degrees, any angle unit."""
    theta = q(angle).to("radian")
    if theta >= _MAX_ANGLE.to("radian") or theta < q(0.0, "radian"):
        raise PhyscriptsError(
            f"the incline angle must be between 0 and 90 degrees (exclusive), "
            f"got {q(angle)}"
        )
    return theta


def weight_components(mass, angle, g=None):
    """Components of the weight of ``mass`` on a plane inclined at
    ``angle`` to the horizontal: ``{"parallel": m g sin(theta),
    "perpendicular": m g cos(theta)}``."""
    m = positive(mass, "mass")
    theta = _angle(angle)
    g_q = _g(g)
    w = m * g_q
    return ResultTable({
        "parallel": w * math.sin(theta.magnitude),
        "perpendicular": w * math.cos(theta.magnitude),
    })


def normal_force(mass, angle=0.0, g=None):
    """Normal force on ``mass`` resting on a plane inclined at ``angle``:
    $N = m g \\\\cos\\\\theta$. On a horizontal surface (``angle = 0``) the
    normal force equals the weight."""
    return weight_components(mass, angle, g)["perpendicular"]


def incline_acceleration(mass, angle, opposing_force=0.0, g=None):
    """Acceleration along a plane inclined at ``angle``, driven by gravity
    alone and opposed by ``opposing_force`` (a force given directly, e.g. a
    measured friction or drag force — friction *coefficients* are ch. 6):
    $a = (m g\\\\sin\\\\theta - f)/m$. Positive means down the slope.
    The mass cancels only when ``opposing_force`` is zero."""
    m = positive(mass, "mass")
    parallel = weight_components(mass, angle, g)["parallel"]
    f = in_unit(opposing_force, "N", "opposing_force")
    if f.magnitude < 0:
        raise PhyscriptsError(
            f"opposing_force must be nonnegative, got {f:~P}"
        )
    return (parallel - f) / m


def ramp_acceleration(applied_force, mass, angle, opposing_force=0.0, g=None):
    """Acceleration of ``mass`` up a plane inclined at ``angle`` under an
    ``applied_force`` parallel to the plane (positive up-slope), opposed by
    gravity's parallel component and ``opposing_force``:
    $a = (F - m g\\\\sin\\\\theta - f)/m$ (Check Your Understanding 5.8)."""
    f_applied = in_unit(applied_force, "N", "applied_force")
    if f_applied.magnitude < 0:
        raise PhyscriptsError(
            f"applied_force must be nonnegative, got {f_applied:~P}"
        )
    m = positive(mass, "mass")
    parallel = weight_components(mass, angle, g)["parallel"]
    f_opposing = in_unit(opposing_force, "N", "opposing_force")
    if f_opposing.magnitude < 0:
        raise PhyscriptsError(
            f"opposing_force must be nonnegative, got {f_opposing:~P}"
        )
    return ((f_applied - parallel - f_opposing) / m).to_base_units()
