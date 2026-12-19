"""Physical constants for electrostatics (OpenStax University Physics vol. 2, ch. 5).

Values follow the OpenStax University Physics tables. All are pint Quantities,
so they convert to any compatible unit. Defined in base units so results
simplify to natural units.
"""

from ..units import Q_

#: Coulomb constant, $k_e = 8.988\times 10^{9}\ \mathrm{N\,m^2/C^2}$.
#: Defined in base units: kg·m³/(A²·s⁴) = N·m²/C².
K_COULOMB = Q_(8.988e9, "kg*m**3/(A**2*s**4)")

#: Permittivity of free space, $\varepsilon_0 = 8.854\times 10^{-12}\ \mathrm{C^2/(N\,m^2)}$.
#: Defined in base units: A²·s⁴/(kg·m³).
EPSILON_0 = Q_(8.854e-12, "A**2*s**4/(kg*m**3)")

#: Elementary charge, $e = 1.602\times 10^{-19}$ C.
ELEMENTARY_CHARGE = Q_(1.602e-19, "A*s")
