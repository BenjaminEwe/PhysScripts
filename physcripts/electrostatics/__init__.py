"""Electrostatics (OpenStax University Physics vol. 2, ch. 5).

Submodules:

- :mod:`constants` — Coulomb constant, permittivity of free space, elementary charge
- :mod:`coulomb` — Coulomb's law: force between point charges (5.3)
- :mod:`field` — electric field from point charges, superposition (5.4)
- :mod:`charge_distribution` — charge densities and fields from continuous
  distributions: line and plane geometries (5.5)
"""

from . import charge_distribution, coulomb, constants, field

__all__ = [
    "constants",
    "coulomb",
    "field",
    "charge_distribution",
]
