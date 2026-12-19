"""Magnetic Forces and Fields (OpenStax University Physics vol. 2, ch. 11).

Submodules:

- :mod:`lorentz_force` — magnetic force on a moving charge and circular motion (11.3)
- :mod:`current_force` — force on a current-carrying conductor (11.4)
- :mod:`current_loop` — torque on a current loop (11.5)
- :mod:`hall_effect` — the Hall effect (11.6)
"""

from . import current_force
from . import current_loop
from . import hall_effect
from . import lorentz_force

__all__ = ["current_force", "current_loop", "hall_effect", "lorentz_force"]
