"""Physical constants for current and resistance (OpenStax UP vol. 2, ch. 9).

Values follow the OpenStax University Physics tables. All are pint Quantities,
so they convert to any compatible unit. Defined in base units so results
simplify to natural units.
"""

from ..units import Q_

#: Elementary charge magnitude, $e = 1.602\times 10^{-19}$ C.
#: Defined in base units: A·s.
ELEMENTARY_CHARGE = Q_(1.602e-19, "A*s")

#: Avogadro constant, $N_A = 6.022\times 10^{23}$ 1/mol.
AVOGADRO_CONSTANT = Q_(6.022e23, "1/mol")

#: Copper resistivity at 20 °C, $\rho = 1.72\times 10^{-8}\ \Omega\cdot$m.
COPPER_RESISTIVITY = Q_(1.72e-8, "ohm*m")

#: Copper temperature coefficient of resistivity, $\alpha = 0.0039$ /°C.
COPPER_TEMP_COEFF = Q_(0.0039, "1/degC")
