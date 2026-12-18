"""1D kinematics (OpenStax University Physics vol. 1, ch. 3).

Submodules:

- :mod:`displacement` — position, displacement, distance traveled (3.1)
- :mod:`average` — average velocity/speed (3.1)
- :mod:`relative` — relative velocity along a line ("boat in a river")
- :mod:`instantaneous` — instantaneous velocity, speed, acceleration (3.2, 3.3)
- :mod:`suvat` — constant-acceleration solver (3.4)
- :mod:`freefall` — free fall (3.5)
- :mod:`integration` — motion from acceleration, from constants, segments or samples (3.6)
"""

from . import displacement, freefall, instantaneous, integration, relative, suvat

__all__ = [
    "displacement",
    "average",
    "instantaneous",
    "suvat",
    "freefall",
    "integration",
    "relative",
]
