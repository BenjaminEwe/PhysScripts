"""Electromagnetic Induction (OpenStax University Physics vol. 2, ch. 13).

Submodules:

- :mod:`faraday` — magnetic flux and Faraday's law (13.1–13.2)
- :mod:`motional` — motional emf: moving rods and rotating coils (13.3)
- :mod:`induced_field` — induced electric fields from changing flux (13.4)
"""

from . import faraday
from . import induced_field
from . import motional

__all__ = ["faraday", "induced_field", "motional"]
