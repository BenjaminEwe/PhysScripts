"""Newton's laws of motion (OpenStax University Physics vol. 1, ch. 5).

Submodules:

- :mod:`forces` — force addition and equilibrium, balancing force (5.1-5.2)
- :mod:`second_law` — $F = m a$ in scalar and vector form, composite
  systems (5.3)
- :mod:`weight` — mass and weight, lifting force, apparent weight (5.4)
- :mod:`third_law` — contact forces in a pushed row of blocks (5.5)
- :mod:`incline` — normal force, weight components, motion on inclines (5.6)
- :mod:`tension` — tension in ropes and elevator cables (5.6)
- :mod:`spring` — spring force, Hooke's law (5.6)
"""

from . import forces, incline, second_law, spring, tension, third_law, weight

__all__ = [
    "forces",
    "second_law",
    "weight",
    "third_law",
    "incline",
    "tension",
    "spring",
]
