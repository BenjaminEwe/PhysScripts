"""Gravitation (OpenStax University Physics vol. 1, ch. 13).

Submodules:

- :mod:`constants` — G, masses and radii of Earth, Moon and Sun
- :mod:`newton` — universal gravitation, gravitational field (13.1)
- :mod:`surface` — gravity near and above a body's surface, radius/mass/density from g (13.2)
- :mod:`energy` — gravitational potential energy, escape speed, energy conservation (13.3)
- :mod:`orbits` — circular satellite orbits: speed, period, altitude, energies (13.4)
- :mod:`kepler` — Kepler's third law, areal velocity, vis-viva (13.5)
- :mod:`tidal` — tidal acceleration and the Roche limit (13.6)
"""

from . import constants, energy, kepler, newton, orbits, surface, tidal

__all__ = [
    "constants",
    "newton",
    "surface",
    "energy",
    "orbits",
    "kepler",
    "tidal",
]
