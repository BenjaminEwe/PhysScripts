"""Physical constants for electromagnetic induction
(OpenStax University Physics vol. 2, ch. 13).

Values follow the OpenStax University Physics tables. All are pint Quantities,
so they convert to any compatible unit. Defined in base units so results
simplify to natural units.
"""

from ..units import Q_

#: Permeability of free space, $\mu_0 = 4\pi\times 10^{-7}\ \mathrm{T\,m/A}$.
#: Defined in base units: kg·m/(A²·s²).
MU_0 = Q_(4e-7 * 3.141592653589793, "kg*m/(A**2*s**2)")
