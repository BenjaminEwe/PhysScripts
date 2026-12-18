"""Linear momentum and collisions (OpenStax University Physics vol. 1, ch. 9).

Submodules:

- :mod:`momentum` — particle and system momentum (9.1)
- :mod:`impulse` — constant and time-dependent impulse (9.2)
- :mod:`collisions` — conservation, elastic/inelastic collisions (9.3–9.5)
- :mod:`center_of_mass` — discrete and continuous center of mass (9.6)
- :mod:`rocket` — thrust, rocket equation, and burn acceleration (9.7)
"""

from . import center_of_mass, collisions, impulse, momentum, rocket

__all__ = ["momentum", "impulse", "collisions", "center_of_mass", "rocket"]
