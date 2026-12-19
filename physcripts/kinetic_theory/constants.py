"""Exact physical constants for the kinetic theory of gases."""

from ..units import Q_

#: Boltzmann constant, $k_B = 1.380649\times10^{-23}\ \mathrm{J/K}$.
BOLTZMANN_CONSTANT = Q_(1.380649e-23, "J/K")

#: Avogadro constant, $N_A = 6.02214076\times10^{23}\ \mathrm{mol^{-1}}$.
AVOGADRO_CONSTANT = Q_(6.02214076e23, "1/mol")

#: Molar gas constant, $R=N_Ak_B$.
GAS_CONSTANT = (BOLTZMANN_CONSTANT * AVOGADRO_CONSTANT).to("J/(mol*K)")

#: Standard atmosphere, used in textbook examples.
STANDARD_ATMOSPHERE = Q_(101325.0, "Pa")

__all__ = [
    "AVOGADRO_CONSTANT",
    "BOLTZMANN_CONSTANT",
    "GAS_CONSTANT",
    "STANDARD_ATMOSPHERE",
]
