"""Physical constants for magnetism (OpenStax University Physics vol. 2, ch. 11).

Values follow the OpenStax University Physics tables. All are pint Quantities,
so they convert to any compatible unit. Defined in base units so results
simplify to natural units.
"""

from ..units import Q_

#: Permeability of free space, $\mu_0 = 4\pi\times 10^{-7}\ \mathrm{T\,m/A}$.
#: Defined in base units: kg·m/(A²·s²).
MU_0 = Q_(4e-7 * 3.141592653589793, "kg*m/(A**2*s**2)")

#: Elementary charge, $e = 1.602\times 10^{-19}$ C.
ELEMENTARY_CHARGE = Q_(1.602e-19, "A*s")

#: Electron mass, $m_e = 9.109\times 10^{-31}$ kg.
ELECTRON_MASS = Q_(9.109e-31, "kg")

#: Proton mass, $m_p = 1.673\times 10^{-27}$ kg.
PROTON_MASS = Q_(1.673e-27, "kg")
