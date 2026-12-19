"""Work done by constant, vector, position-dependent, and contact forces.

Vectors are tuples of two or three component Quantities. The one-dimensional
:func:`variable` integrator accepts a unit-aware callable ``F(x)`` and uses
adaptive Simpson integration; it does not require a network or extra package.
"""

import math

from .._integrate import adaptive_simpson
from ..errors import PhyscriptsError
from ..kinematics_2d.vectors import check_same_length
from ..units import Q_
from ._validate import dimensionless, quantity


def constant(force, displacement, angle="0 degree"):
    """Work by a constant force of magnitude ``force`` over ``displacement``.

    ``angle`` is the angle between the force and displacement. The inputs are
    magnitudes, so negative work is represented by an angle greater than 90
    degrees rather than by a negative force or distance.
    """
    f = quantity(force, "N", "force", nonnegative=True)
    d = quantity(displacement, "m", "displacement", nonnegative=True)
    theta = quantity(angle, "radian", "angle")
    return (f * d * math.cos(theta.magnitude)).to("J")


def vector(force, displacement):
    """Work done by a constant vector force: the dot product $F \\cdot d$."""
    try:
        f, d = check_same_length(force, displacement)
    except PhyscriptsError:
        raise
    except Exception as exc:
        raise PhyscriptsError("force and displacement must be component vectors") from exc
    total = f[0] * d[0]
    for f_component, d_component in zip(f[1:], d[1:]):
        total = total + f_component * d_component
    try:
        return total.to("J")
    except Exception as exc:
        raise PhyscriptsError("force and displacement components have incompatible units") from exc


def gravitational(weight, vertical_displacement):
    """Work done by near-Earth gravity.

    ``vertical_displacement`` is positive upward. Thus gravity does positive
    work for a downward displacement and negative work for an upward one.
    """
    w = quantity(weight, "N", "weight", nonnegative=True)
    dy = quantity(vertical_displacement, "m", "vertical_displacement")
    return (-w * dy).to("J")


def friction(normal_force, coefficient, path_length):
    """Work done by kinetic friction over a path of length ``path_length``.

    The result is $-\\mu_k N d$, and is therefore nonpositive for a forward
    path. The path length, not just the net displacement, is required.
    """
    normal = quantity(normal_force, "N", "normal_force", nonnegative=True)
    mu = dimensionless(coefficient, "coefficient", nonnegative=True)
    distance = quantity(path_length, "m", "path_length", nonnegative=True)
    return (-mu * normal * distance).to("J")


def spring(spring_constant, initial_position, final_position):
    """Work done *by* an ideal spring force between two positions.

    With $F_x=-kx$, the result is $\\tfrac12 k(x_i^2-x_f^2)$. Use
    :func:`spring_required` for work done against the spring instead.
    """
    k = quantity(spring_constant, "N/m", "spring_constant", positive=True)
    xi = quantity(initial_position, "m", "initial_position")
    xf = quantity(final_position, "m", "final_position")
    return (0.5 * k * (xi**2 - xf**2)).to("J")


def spring_required(spring_constant, initial_position, final_position):
    """Work required against an ideal spring force between two positions."""
    return -spring(spring_constant, initial_position, final_position)


def spring_constant_from_work(work_required, stretch):
    """Infer $k$ from work required to stretch a spring from equilibrium.

    For work $W$ required to reach a nonzero displacement $x$ from equilibrium,
    $W=\\tfrac12kx^2$. Compression and extension give the same result.
    """
    work = quantity(work_required, "J", "work_required", positive=True)
    x = quantity(stretch, "m", "stretch", nonzero=True)
    return (2 * work / x**2).to("N/m")


def _force_value(force, position):
    try:
        value = force(position)
    except Exception as exc:
        raise PhyscriptsError("force(x) must be callable with a position Quantity") from exc
    return quantity(value, "N", "force(x)")


def variable(force, initial_position, final_position):
    """Integrate a one-dimensional position-dependent force over position.

    ``force`` may be a constant force Quantity or a callable taking a position
    Quantity and returning a force Quantity. The callable form is integrated
    with adaptive Simpson integration in metres and newtons. A failure to
    converge raises :class:`~physcripts.errors.PhyscriptsError` rather than
    silently returning an unreliable result.
    """
    start = quantity(initial_position, "m", "initial_position")
    end = quantity(final_position, "m", "final_position")
    if start.magnitude == end.magnitude:
        return Q_(0.0, "J")

    if not callable(force):
        f = quantity(force, "N", "force")
        return (f * (end - start)).to("J")

    a = start.to("m").magnitude
    b = end.to("m").magnitude
    def integrand(position_m):
        return _force_value(force, Q_(position_m, "m")).magnitude

    result = adaptive_simpson(
        integrand,
        a,
        b,
        nonconvergence_message=(
            "variable-force integration did not converge; "
            "check the force function or shorten the interval"
        ),
    )
    return Q_(result, "J")
