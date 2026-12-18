"""Gravitational potential energy and escape speed (ch. 13.3).

Zero of potential energy at infinite separation: $U = -G m_1 m_2 / r$.
Escape speed from a distance r from a mass M is $\\sqrt{2 G M / r}$; the
conservation of mechanical energy ($K + U$) gives the speed a freely falling
body has at one distance given its state at another.
"""

from ..errors import UnreachableError
from ..units import Q_, q
from . import constants
from ._validate import positive, ZERO_SPEED


def potential_energy(m1, m2, r):
    """Potential energy of two masses a distance r apart (U = 0 at infinity):
    $U = -G m_1 m_2 / r$."""
    m1 = positive(m1, "m1")
    m2 = positive(m2, "m2")
    r = positive(r, "r")
    return -constants.G * m1 * m2 / r


def change(m1, m2, r_start, r_end):
    """Change in potential energy moving one mass from ``r_start`` to
    ``r_end``: $\\Delta U = G m_1 m_2 (1/r_{start} - 1/r_{end})$. Positive
    when the masses are moved apart."""
    m1 = positive(m1, "m1")
    m2 = positive(m2, "m2")
    r1 = positive(r_start, "r_start")
    r2 = positive(r_end, "r_end")
    return constants.G * m1 * m2 * (1 / r1 - 1 / r2)


def escape_velocity(mass, r):
    """Escape speed from a distance r (from the centre) of a mass M:
    $v_{esc} = \\sqrt{2 G M / r}$."""
    m = positive(mass, "mass")
    r_q = positive(r, "r")
    return (2 * constants.G * m / r_q) ** 0.5


def escape_velocity_from_g(g, r):
    """Escape speed written with the local gravitational acceleration:
    $v_{esc} = \\sqrt{2 g r}$, where g is the field at distance r."""
    g_q = positive(g, "g")
    r_q = positive(r, "r")
    return (2 * g_q * r_q) ** 0.5


def speed_from_conservation(mass_central, r_start, v_start, r_end):
    """Speed of a freely falling body at ``r_end``, given its speed
    ``v_start`` (radial or not) at ``r_start``, by conservation of mechanical
    energy: $v^2 = v_0^2 + 2 G M (1/r_{end} - 1/r_{start})$.

    ``v_start`` defaults to 0. Raises
    :class:`~physcripts.errors.UnreachableError` when the body does not have
    enough energy to reach ``r_end``."""
    m = positive(mass_central, "mass")
    r1 = positive(r_start, "r_start")
    r2 = positive(r_end, "r_end")
    v0 = q(v_start) if v_start is not None else ZERO_SPEED
    if v0.magnitude < 0:
        v0 = -v0  # the speed enters squared; only |v0| matters
    v_squared = v0**2 + 2 * constants.G * m * (1 / r2 - 1 / r1)
    if v_squared.magnitude < 0:
        raise UnreachableError(
            f"a body at {r1:~P} moving at {v0:~P} never reaches {r2:~P} "
            "(not enough mechanical energy)"
        )
    return v_squared**0.5
