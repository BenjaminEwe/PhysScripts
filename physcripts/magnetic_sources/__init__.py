"""Sources of Magnetic Fields (OpenStax University Physics vol. 2, ch. 12).

Submodules:

- :mod:`straight_wire` — magnetic field due to a long straight current-carrying wire (12.2)
- :mod:`current_loop` — magnetic field of a current loop, at center and on axis (12.4)
- :mod:`ampere_law` — Ampère's law applications: solenoid and toroid (12.6–12.7)
"""

from . import ampere_law
from . import current_loop
from . import straight_wire

__all__ = ["ampere_law", "current_loop", "straight_wire"]
