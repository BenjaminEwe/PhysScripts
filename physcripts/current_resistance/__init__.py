"""Current and Resistance (OpenStax University Physics vol. 2, ch. 9).

Submodules:

- :mod:`constants` — physical constants (elementary charge, Avogadro, copper)
- :mod:`current` — electric current, drift velocity, current density (9.1–9.2)
- :mod:`resistance` — resistivity, resistance, temperature dependence (9.3)
- :mod:`ohms_law` — Ohm's law: V = I·R unified solver (9.4)
- :mod:`power` — electrical power and energy (9.5)
"""

from . import constants, current, ohms_law, power, resistance

__all__ = [
    "constants",
    "current",
    "resistance",
    "ohms_law",
    "power",
]
