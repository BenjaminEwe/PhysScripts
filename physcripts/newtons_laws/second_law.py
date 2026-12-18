"""Newton's second law (ch. 5.3).

$net = m a$, in scalar form (magnitudes along one axis) or component by
component for force/acceleration vectors. Mass is a scalar. For a composite
system the internal forces cancel and the center-of-mass acceleration is
$net / (m_1 + ... + m_n)$.
"""

import numbers

from ..errors import PhyscriptsError
from ..units import Q_, q
from ._validate import positive


def _as_vector_or_scalar(value, name):
    """Accept a vector (tuple of Quantities) or a single Quantity."""
    if isinstance(value, (str, Q_, numbers.Real)) or not hasattr(value, "__len__"):
        return q(value)
    components = tuple(q(c) for c in value)
    if not 1 <= len(components) <= 3:
        raise PhyscriptsError(
            f"{name} must have 1 to 3 components, got {len(components)}"
        )
    return components


def acceleration(net_force, mass):
    """Acceleration from a net force and a mass: $a = net/m$.

    ``net_force`` may be a single Quantity (or string) or a vector of
    Quantities; the result has the same shape.
    """
    m = positive(mass, "mass")
    f = _as_vector_or_scalar(net_force, "net_force")
    if isinstance(f, tuple):
        return tuple(component.to_base_units() / m for component in f)
    return f.to_base_units() / m


def force(mass, acceleration):
    """Net force from a mass and an acceleration: $net = m a$.

    ``mass`` and ``acceleration`` may be pint Quantities or
    :class:`~physcripts.measurement.Measurement` objects; Measurements
    propagate their uncertainties in quadrature. ``acceleration`` may also
    be a vector of Quantities (the mass must then be a plain Quantity).
    """
    if isinstance(acceleration, (tuple, list)):
        m = positive(mass, "mass")
        comps = tuple(q(c) for c in acceleration)
        return tuple(m * c for c in comps)
    if isinstance(mass, str):
        mass = q(mass)
    if isinstance(acceleration, str):
        acceleration = q(acceleration)
    return mass * acceleration


def mass(net_force, acceleration):
    """Mass from a net force and the acceleration it produces: $m = net/a$.
    The acceleration must be nonzero."""
    f = _as_vector_or_scalar(net_force, "net_force")
    if isinstance(f, tuple):
        raise PhyscriptsError(
            "mass cannot be computed from a vector force and a scalar "
            "acceleration; use the magnitudes"
        )
    a = q(acceleration)
    if isinstance(a, tuple) or a.magnitude == 0:
        raise PhyscriptsError(
            "acceleration must be a nonzero scalar to infer a mass"
        )
    try:
        return f.to_base_units() / a.to_base_units()
    except Exception as exc:
        raise PhyscriptsError(
            f"net_force and acceleration are incompatible: {exc}"
        ) from exc


def system_acceleration(net_force, masses):
    """Center-of-mass acceleration of a composite system driven by a single
    external net force: $a = net / (m_1 + ... + m_n)$. Internal forces
    (contact, friction between parts) cancel and are not needed."""
    f = _as_vector_or_scalar(net_force, "net_force")
    if isinstance(f, tuple):
        raise PhyscriptsError(
            "system_acceleration expects a scalar net force along the "
            "direction of motion"
        )
    if not masses:
        raise PhyscriptsError("the system must contain at least one mass")
    total = sum(positive(m, f"masses[{i}]").magnitude for i, m in enumerate(masses))
    total_mass = q(total, "kg")
    return f.to_base_units() / total_mass
