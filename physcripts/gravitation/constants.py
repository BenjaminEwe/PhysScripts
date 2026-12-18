"""Physical constants used throughout the gravitation chapter (ch. 13).

Values follow the OpenStax University Physics tables, rounded to the digits
the book uses. All are pint Quantities, so they convert to any compatible
unit.
"""

from ..units import Q_

#: Universal gravitational constant, $G = 6.674\times 10^{-11}\ \mathrm{N\,m^2/kg^2}$
#: (defined in base units so results come out in natural units such as m/s and s).
G = Q_(6.674e-11, "m**3 / (kg * s**2)")

#: Mass of Earth, $5.97\times 10^{24}$ kg.
M_EARTH = Q_(5.97e24, "kg")

#: Mean radius of Earth, $6.37\times 10^{6}$ m.
R_EARTH = Q_(6.37e6, "m")

#: Mass of the Moon, $7.36\times 10^{22}$ kg.
M_MOON = Q_(7.36e22, "kg")

#: Mean radius of the Moon, $1.74\times 10^{6}$ m.
R_MOON = Q_(1.74e6, "m")

#: Mass of the Sun, $1.99\times 10^{30}$ kg.
M_SUN = Q_(1.99e30, "kg")

#: Mean radius of the Sun, $6.96\times 10^{8}$ m.
R_SUN = Q_(6.96e8, "m")
