"""Electric potential energy of point-charge systems
(OpenStax University Physics vol. 2, ch. 7.1).

The potential energy of two point charges is $U = k_e q_1 q_2 / r$,
with the zero reference at infinite separation. For a system of $N$
charges, $U = \\frac{1}{2} k_e \\sum_i \\sum_{j \\neq i} q_i q_j / r_{ij}$.
"""

from .._validate import positive
from ..units import q
from ..electrostatics import constants


def potential_energy(q1, q2, r):
    """Electric potential energy of two point charges:
    $U = k_e q_1 q_2 / r$.

    The sign is positive for like charges (repulsive) and negative for
    opposite charges (attractive). The zero reference is at infinite
    separation.
    """
    q1 = q(q1).to_base_units()
    q2 = q(q2).to_base_units()
    r = positive(r, "r")
    return (constants.K_COULOMB * q1 * q2 / r).to("J")


def potential_energy_change(q1, q2, r_initial, r_final):
    """Change in potential energy when the separation changes from
    `r_initial` to `r_final`: $\\Delta U = k_e q_1 q_2 (1/r_f - 1/r_i)$."""
    q1 = q(q1).to_base_units()
    q2 = q(q2).to_base_units()
    r_initial = positive(r_initial, "r_initial")
    r_final = positive(r_final, "r_final")
    return (
        constants.K_COULOMB * q1 * q2 * (1 / r_final - 1 / r_initial)
    ).to("J")


def work_by_field(q1, q2, r_initial, r_final):
    """Work done by the electric field as the separation changes:
    $W = -\\Delta U = k_e q_1 q_2 (1/r_i - 1/r_f)$."""
    return -potential_energy_change(q1, q2, r_initial, r_final)


def system_potential_energy(charges, distances):
    """Total potential energy of a system of point charges:
    $U = k_e \\sum_{i < j} q_i q_j / r_{ij}$.

    Parameters
    ----------
    charges : sequence of charge quantities
        The charges $q_1, q_2, \\ldots, q_N$.
    distances : sequence of (i, j, r) tuples
        Each tuple gives the indices `i`, `j` (0-based) and the separation
        `r` between charges `i` and `j`. Each pair should appear exactly
        once (the factor of 1/2 in the double sum is handled implicitly).
    """
    charges = [q(c).to_base_units() for c in charges]
    total = 0.0 * constants.K_COULOMB * charges[0] ** 2 / q("1 m")
    for i, j, r in distances:
        r = positive(r, f"r[{i},{j}]")
        total = total + constants.K_COULOMB * charges[i] * charges[j] / r
    return total.to("J")


def system_potential_energy_square(charges, side):
    """Total potential energy of charges at the vertices of a square.

    Four charges at the corners of a square of side `side`: there are
    four edge pairs at distance `side` and two diagonal pairs at distance
    `side * sqrt(2)`.
    """
    if len(charges) != 4:
        from ..errors import PhyscriptsError
        raise PhyscriptsError("expected exactly 4 charges for a square")
    side = positive(side, "side")
    import math
    diagonal = side * math.sqrt(2)
    charges = [q(c).to_base_units() for c in charges]
    # Edges: (0,1), (1,2), (2,3), (3,0)
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    # Diagonals: (0,2), (1,3)
    diagonals = [(0, 2), (1, 3)]
    total = 0.0 * constants.K_COULOMB * charges[0] ** 2 / q("1 m")
    for i, j in edges:
        total = total + constants.K_COULOMB * charges[i] * charges[j] / side
    for i, j in diagonals:
        total = total + constants.K_COULOMB * charges[i] * charges[j] / diagonal
    return total.to("J")


__all__ = [
    "potential_energy",
    "potential_energy_change",
    "work_by_field",
    "system_potential_energy",
    "system_potential_energy_square",
]
