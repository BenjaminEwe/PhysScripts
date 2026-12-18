"""Applications of Newton's laws (OpenStax University Physics vol. 1, ch. 6).

- :mod:`connected` — two-wire suspension, attached blocks, and Atwood machines
- :mod:`friction` — static and kinetic friction and motion on inclines
- :mod:`centripetal` — centripetal force and circular-curve coefficients
- :mod:`drag` — linear, quadratic, and Stokes drag and terminal speeds
"""

from . import connected, centripetal, drag, friction

__all__ = ["connected", "friction", "centripetal", "drag"]
