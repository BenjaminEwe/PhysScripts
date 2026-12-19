"""Temperature and Heat (OpenStax University Physics vol. 2, ch. 1).

Submodules:

- :mod:`temperature` — temperature scales and differences (1.2)
- :mod:`expansion` — thermal expansion and thermal stress (1.3)
- :mod:`heat` — specific heat and calorimetry (1.4)
- :mod:`phase_change` — latent heat and freezing time (1.5)
- :mod:`transfer` — conduction, convection, and radiation (1.6)
"""

from . import constants, expansion, heat, phase_change, temperature, transfer

__all__ = ["temperature", "expansion", "heat", "phase_change", "transfer", "constants"]
