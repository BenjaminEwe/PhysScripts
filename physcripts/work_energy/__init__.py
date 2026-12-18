"""Work and kinetic energy (OpenStax University Physics vol. 1, ch. 7).

- :mod:`work` — constant, vector, variable, gravitational, friction, and spring work
- :mod:`energy` — particle, system, momentum, and relative-frame kinetic energy
- :mod:`theorem` — final speed and stopping force from the work-energy theorem
- :mod:`power` — average, instantaneous, and constant-power calculations
"""

from . import energy, power, theorem, work

__all__ = ["work", "energy", "theorem", "power"]
