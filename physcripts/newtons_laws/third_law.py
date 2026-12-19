"""Newton's third law (ch. 5.5) — contact forces in a pushed row.

The canonical third-law application: an applied force $F$ pushes a row of
blocks along a frictionless surface. Every block shares the acceleration
$a = F/(m_1 + ... + m_n)$, and the contact forces between neighbouring
blocks are third-law pairs. The block in front only feels the contact force
behind it, so the contact force between blocks $i$ and $i+1$ is

$$F_{c,i} = F \\\\, \\\\frac{m_{i+1} + \\\\dots + m_n}{m_1 + \\\\dots + m_n}.$$
"""

from ..errors import PhyscriptsError
from ..results import ResultTable
from ..units import q
from ._validate import nonnegative, positive


def pushed_row(applied_force, masses):
    """Accelerations and contact forces for a row of blocks pushed along a
    frictionless surface.

    Returns ``{"acceleration": a, "contact_forces": [F_c1, ...]}`` where
    ``contact_forces[i]`` is the force between block ``i`` and block
    ``i+1`` (a one-element list for two blocks). Each contact force is one
    half of a Newton's-third-law pair.
    """
    f = nonnegative(applied_force, "applied_force")
    if not masses:
        raise PhyscriptsError("the row must contain at least one block")
    validated = [positive(m, f"masses[{i}]") for i, m in enumerate(masses)]
    total = sum(m.magnitude for m in validated)
    acceleration = f.to_base_units() / q(total, "kg")
    contacts = []
    remaining = total
    for m in validated[:-1]:
        remaining -= m.magnitude
        contacts.append(f.to_base_units() * (remaining / total))
    return ResultTable({"acceleration": acceleration, "contact_forces": contacts})
