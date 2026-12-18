r"""Fixed-axis rotation (OpenStax University Physics vol. 1, ch. 10).

Submodules:

- :mod:`rotational_variables` — angular position, velocity and acceleration (10.1)
- :mod:`constant_acceleration` — rotational kinematic equations (10.2)
- :mod:`translational` — angular/linear relationships (10.3)
- :mod:`inertia` — moments of inertia and rotational energy (10.4–10.5)
- :mod:`torque` — scalar and vector torque (10.6)
- :mod:`dynamics` — Newton's second law for rotation (10.7)
- :mod:`work_power` — rotational work and power (10.8)
"""

from . import (
    constant_acceleration,
    dynamics,
    inertia,
    rotational_variables,
    torque,
    translational,
    work_power,
)

__all__ = [
    "rotational_variables",
    "constant_acceleration",
    "translational",
    "inertia",
    "torque",
    "dynamics",
    "work_power",
]
