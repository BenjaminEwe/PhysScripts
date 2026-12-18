"""Vector helpers for 2D and 3D kinematics (ch. 4).

A vector is represented as a tuple of pint Quantities, one per component
(``(x, y)`` or ``(x, y, z)``). All components must carry compatible units —
a 2D vector is never silently mixed with a 3D one.
"""


import math

from ..errors import InconsistentDataError, PhyscriptsError
from ..units import Q_, q


def _as_vector(vec, name="vector"):
    """Validate and normalize a vector: a sequence of Quantities of length >= 2
    with mutually compatible units. Components are converted to the unit of the
    first component."""
    if isinstance(vec, (str, Q_)) or not hasattr(vec, "__len__"):
        raise InconsistentDataError(
            f"{name} must be a tuple of components like (x, y) or (x, y, z), "
            f"got {vec!r}"
        )
    components = tuple(q(c) for c in vec)
    if len(components) < 2 or len(components) > 3:
        raise InconsistentDataError(
            f"{name} must have 2 or 3 components, got {len(components)}"
        )
    first_unit = components[0].units
    for i, c in enumerate(components[1:], start=1):
        try:
            c.to(first_unit)
        except Exception as exc:
            raise InconsistentDataError(
                f"{name} component {i} has unit {c.units!s}, which is not "
                f"compatible with component 0's unit {first_unit!s}"
            ) from exc
    return tuple(c.to(first_unit) for c in components)


def check_same_length(v1, v2):
    """Raise InconsistentDataError unless both vectors have the same number
    of components (units may differ)."""
    v1 = _as_vector(v1, "first vector")
    v2 = _as_vector(v2, "second vector")
    if len(v1) != len(v2):
        raise InconsistentDataError(
            f"vectors must have the same dimension: got {len(v1)} and "
            f"{len(v2)} components"
        )
    return v1, v2


def check_same_dimension(v1, v2):
    """Raise InconsistentDataError unless both vectors have the same length
    and compatible component units."""
    v1, v2 = check_same_length(v1, v2)
    for i, (a, b) in enumerate(zip(v1, v2)):
        try:
            b.to(a.units)
        except Exception as exc:
            raise InconsistentDataError(
                f"vector components {i} have incompatible units "
                f"{a.units!s} and {b.units!s}"
            ) from exc
    return v1, v2


def components(magnitude, angle):
    """The 2D vector with the given magnitude and direction ``angle``
    (measured from the positive x axis, counterclockwise positive; any angle
    unit is accepted)."""
    mag = q(magnitude)
    if mag.magnitude < 0:
        raise PhyscriptsError(
            f"magnitude must not be negative, got {mag:~P}"
        )
    theta = q(angle).to("radian")
    return (mag * math.cos(theta.magnitude), mag * math.sin(theta.magnitude))


def magnitude(vec):
    """The magnitude (length) of a vector."""
    comps = _as_vector(vec)
    return Q_(
        math.sqrt(sum(c.magnitude**2 for c in comps)), comps[0].units
    )


def angle(vec):
    """The direction of a 2D vector as an angle from the positive x axis,
    in the range (-180°, 180°], counterclockwise positive."""
    comps = _as_vector(vec)
    if len(comps) != 2:
        raise InconsistentDataError(
            "an angle is only defined for a 2D vector, got "
            f"{len(comps)} components"
        )
    return Q_(math.atan2(comps[1].magnitude, comps[0].magnitude), "radian")


def add(v1, v2):
    """Vector sum of two vectors with the same dimension."""
    a, b = check_same_dimension(v1, v2)
    return tuple(x + y for x, y in zip(a, b))


def subtract(v1, v2):
    """Vector difference ``v1 - v2`` of two vectors with the same dimension."""
    a, b = check_same_dimension(v1, v2)
    return tuple(x - y for x, y in zip(a, b))
