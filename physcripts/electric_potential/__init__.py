"""Electric Potential (OpenStax University Physics vol. 2, ch. 7).

Submodules:

- :mod:`potential_energy` — electric potential energy of point-charge systems (7.1)
- :mod:`potential` — electric potential, potential difference, and potential
  from point charges, dipoles, and continuous distributions (7.2, 7.3)
- :mod:`field_from_potential` — electric field from the gradient of potential (7.4)
- :mod:`conductors` — equipotential surfaces and conducting spheres (7.5)
"""

from . import conductors, field_from_potential, potential, potential_energy

__all__ = [
    "potential_energy",
    "potential",
    "field_from_potential",
    "conductors",
]
