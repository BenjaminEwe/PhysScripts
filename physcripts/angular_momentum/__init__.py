r"""Angular momentum (OpenStax University Physics vol. 1, ch. 11).

Submodules:

- :mod:`rolling` — rolling without slipping, rolling energy, and inclines
- :mod:`momentum` — particle, system, and fixed-axis rigid-body angular momentum
- :mod:`conservation` — conservation with changing moment of inertia
- :mod:`precession` — gravitational torque and slow gyroscope precession
"""

from . import conservation, momentum, precession, rolling

__all__ = ["rolling", "momentum", "conservation", "precession"]
