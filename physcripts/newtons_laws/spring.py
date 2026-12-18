"""Spring force (ch. 5.6, Hooke's law).

A spring stretched or compressed by ``x`` from its relaxed length exerts a
restoring force of magnitude $F = k |x|$. (The same law governs the
oscillations of ch. 15.) When both ends of a spring are displaced from a
common rest position — two people pulling apart, 202412 Q7 — the stretch is
the sum of the two end displacements.
"""

from ..units import q
from ._validate import nonnegative, positive


def spring_force(spring_constant, stretch):
    """Magnitude of the force exerted by a spring of constant ``k``
    stretched (or compressed) by ``x``: $F = k |x|$."""
    k = positive(spring_constant, "spring_constant")
    x = q(stretch)
    return k * abs(x)


def spring_stretch(spring_constant, force):
    """Stretch of a spring of constant ``k`` under a force of magnitude
    ``F``: $x = F/k$."""
    k = positive(spring_constant, "spring_constant")
    f = nonnegative(force, "force")
    return f / k


def spring_force_between_ends(spring_constant, displacement_a, displacement_b):
    """Force each end feels when both ends of a spring are displaced by
    ``displacement_a`` and ``displacement_b`` from the relaxed position:
    the spring stretches by $|\\\\Delta x_A| + |\\\\Delta x_B|$, so each end
    feels $F = k (|\\\\Delta x_A| + |\\\\Delta x_B|)$."""
    k = positive(spring_constant, "spring_constant")
    da = q(displacement_a)
    db = q(displacement_b)
    stretch = (abs(da) + abs(db)).to_base_units()
    return k * stretch
