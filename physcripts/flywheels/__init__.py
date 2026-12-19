r"""Flywheel energy storage (thin-ring approximation).

Models a flywheel as a thin rotating ring whose radial thickness is much
smaller than its radius, so all mass moves at the same linear speed
$v=R\omega$.  The centrifugal effect places the ring in tension; the ring
breaks when the tensile stress $\sigma=\rho v^2$ reaches the material's
ultimate strength $\sigma_{max}$.

Submodules:

- :mod:`ring` — stress, speed, tension, and energy relations for a thin ring
"""

from . import ring

__all__ = ["ring"]
