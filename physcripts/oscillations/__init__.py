"""Oscillations (OpenStax University Physics vol. 1, ch. 15).

Submodules:

- :mod:`shm` — simple harmonic motion: frequency, period, phase, x(t) (15.1)
- :mod:`energy` — energy in simple harmonic oscillators (15.2)
- :mod:`pendulums` — simple, physical and torsional pendulums (15.4)
- :mod:`damped` — damped oscillations (15.5)
- :mod:`forced` — forced oscillations and resonance (15.6)
"""

from . import damped, energy, forced, pendulums, shm

__all__ = [
    "shm",
    "energy",
    "pendulums",
    "damped",
    "forced",
]
