"""Physical constants and representative material values (OpenStax ch. 1).

Values are Pint quantities so callers can convert them to any compatible
unit. Representative values follow the tables in University Physics vol. 2,
chapter 1; they are defaults for examples, not substitutes for measured data
in a particular problem.
"""

from ..units import Q_

#: Stefan-Boltzmann constant, $\sigma = 5.670374419\times10^{-8}\ \mathrm{W\,m^{-2}K^{-4}}$.
STEFAN_BOLTZMANN = Q_(5.670374419e-8, "W/(m**2*K**4)")

#: Representative specific heat of liquid water, $4186\ \mathrm{J/(kg\,K)}$.
WATER_SPECIFIC_HEAT = Q_(4186, "J/(kg*K)")

#: Representative specific heat of aluminum, $900\ \mathrm{J/(kg\,K)}$.
ALUMINUM_SPECIFIC_HEAT = Q_(900, "J/(kg*K)")

#: Latent heat of fusion of water, $334\ \mathrm{kJ/kg}$.
WATER_LATENT_HEAT_FUSION = Q_(334e3, "J/kg")

#: Latent heat of vaporization of water at its normal boiling point.
WATER_LATENT_HEAT_VAPORIZATION = Q_(2256e3, "J/kg")

#: Latent heat of vaporization of nitrogen at its normal boiling point.
NITROGEN_LATENT_HEAT_VAPORIZATION = Q_(201e3, "J/kg")

#: Representative coefficient of linear expansion for steel.
STEEL_LINEAR_EXPANSION = Q_(12e-6, "1/K")

#: Representative coefficient of linear expansion for aluminum.
ALUMINUM_LINEAR_EXPANSION = Q_(23e-6, "1/K")

#: Representative coefficient of volume expansion for water.
WATER_VOLUME_EXPANSION = Q_(207e-6, "1/K")
