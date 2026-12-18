"""Force addition and equilibrium (ch. 5.1-5.2).

A force is a vector: represented as a tuple of pint Quantities (one per
component, 2D or 3D), or a bare Quantity for a one-component (scalar-style)
force. All forces in one computation must have the same number of mutually
compatible components.
"""

from ..errors import InsufficientDataError, InconsistentDataError
from ..units import Q_, q


def _as_force(force, index):
    """Normalize one force to a tuple of Quantities with >= 1 component."""
    if isinstance(force, (str, Q_)) or not hasattr(force, "__len__"):
        # A bare Quantity (or a numeric/string scalar) is a 1-component force.
        return (q(force),)
    components = tuple(q(c) for c in force)
    if len(components) < 1 or len(components) > 3:
        raise InconsistentDataError(
            f"force {index} must have 1 to 3 components, got {len(components)}"
        )
    return components


def _as_force_list(forces):
    """Validate a sequence of forces with mutually compatible shapes."""
    forces = list(forces)
    if not forces:
        raise InsufficientDataError(
            "at least one force is required to compute a net force"
        )
    normalized = [_as_force(f, i) for i, f in enumerate(forces)]
    dim = len(normalized[0])
    for i, f in enumerate(normalized[1:], start=1):
        if len(f) != dim:
            raise InconsistentDataError(
                f"force {i} has {len(f)} component(s) but force 0 has {dim}; "
                "all forces must have the same dimension"
            )
        for j, c in enumerate(f):
            try:
                c.to(normalized[0][j].units)
            except Exception as exc:
                raise InconsistentDataError(
                    f"force {i} component {j} has unit {c.units!s}, which is "
                    f"not compatible with {normalized[0][j].units!s}"
                ) from exc
    return normalized


def net_force(forces):
    """Vector sum of the given forces: $\\\\sum_i F_i$.

    ``forces`` is a sequence of force vectors (tuples of Quantities; a bare
    Quantity counts as a one-component force). All forces must have the same
    number of compatible components.
    """
    normalized = _as_force_list(forces)
    dim = len(normalized[0])
    totals = []
    for j in range(dim):
        total = normalized[0][j]
        for f in normalized[1:]:
            total = total + f[j]
        totals.append(total)
    return totals[0] if dim == 1 else tuple(totals)


def balancing_force(forces):
    """The force that must be added to ``forces`` for equilibrium:
    $F_{bal} = -\\\\sum_i F_i$ (Newton's first law)."""
    net = net_force(forces)
    if isinstance(net, tuple):
        return tuple(-c for c in net)
    return -net
