"""Kinematics in two and three dimensions (OpenStax University Physics
vol. 1, ch. 4).

Submodules:

- :mod:`vectors` — vector components, magnitude, direction, addition (4.1)
- :mod:`displacement` — displacement and velocity vectors (4.1)
- :mod:`acceleration` — acceleration vector, tangential/radial split (4.2)
- :mod:`projectile` — projectile motion (4.3)
- :mod:`circular` — uniform circular motion (4.4)
- :mod:`relative` — relative motion in two dimensions, river crossings (4.5)
"""

from . import acceleration, circular, displacement, projectile, relative, vectors

__all__ = [
    "vectors",
    "displacement",
    "acceleration",
    "projectile",
    "circular",
    "relative",
]
