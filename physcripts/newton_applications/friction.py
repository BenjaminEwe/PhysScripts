"""Static and kinetic friction (OpenStax chapter 6.2)."""

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ._validate import (
    angle as validate_angle,
    dimensionless,
    gravity,
    nonnegative,
    positive,
)


def kinetic_force(normal_force, coefficient):
    """Magnitude of kinetic friction, $F_k = \\mu_k N$."""
    normal = nonnegative(normal_force, "normal_force").to("N")
    mu = dimensionless(coefficient, "coefficient")
    return (normal * mu).to_base_units()


def static_maximum(normal_force, coefficient):
    """Maximum static-friction magnitude, $F_{s,max} = \\mu_s N$."""
    normal = nonnegative(normal_force, "normal_force").to("N")
    mu = dimensionless(coefficient, "coefficient")
    return (normal * mu).to_base_units()


def static_force(required_force, normal_force, coefficient):
    """Actual static friction needed to balance ``required_force``.

    Static friction adjusts to the required force up to its maximum. If the
    required force exceeds that maximum, the surfaces must slip and this
    function raises an error rather than inventing a static solution.
    """
    required = nonnegative(required_force, "required_force").to("N")
    maximum = static_maximum(normal_force, coefficient)
    if required.magnitude > maximum.to("N").magnitude:
        raise PhyscriptsError(
            f"required force {required:~P} exceeds maximum static friction "
            f"{maximum:~P}; the surfaces will slip"
        )
    return required.to_base_units()


def friction_response(
    required_force, normal_force, static_coefficient, kinetic_coefficient
):
    """Return the friction regime and magnitude for a required tangential force.

    If static friction can balance the requirement, the result has
    ``regime='static'`` and ``slips=False``. Otherwise it has
    ``regime='kinetic'``, ``slips=True``, and the kinetic-friction magnitude.
    """
    required = nonnegative(required_force, "required_force").to("N")
    maximum = static_maximum(normal_force, static_coefficient)
    if required.magnitude <= maximum.to("N").magnitude:
        return ResultTable({
            "regime": "static",
            "friction_force": required.to_base_units(),
            "slips": False,
        })
    return ResultTable({
        "regime": "kinetic",
        "friction_force": kinetic_force(normal_force, kinetic_coefficient),
        "slips": True,
    })


def incline_acceleration(mass, angle, coefficient, g=None):
    """Signed acceleration of a sliding block down an inclined plane.

    Kinetic friction opposes the downward motion. Positive acceleration is
    down the slope; a negative result means the block slows down. The angle is
    measured from the horizontal and must be in [0, 90) degrees.
    """
    m = positive(mass, "mass").to("kg")
    theta = validate_angle(angle)
    mu = dimensionless(coefficient, "coefficient")
    g_q = gravity(g)
    normal = m * g_q * math.cos(theta.magnitude)
    driving = m * g_q * math.sin(theta.magnitude)
    friction = kinetic_force(normal, mu)
    return ((driving - friction) / m).to("m/s**2")
