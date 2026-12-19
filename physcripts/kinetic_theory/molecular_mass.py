"""Molecular mass, amount, and gas density relations (ch. 2.1)."""

import math

from .._validate import quantity, sequence
from ..errors import InconsistentDataError, PhyscriptsError
from ..results import ResultTable
from ..units import Q_, q, ureg
from ._validate import absolute_temperature
from .constants import AVOGADRO_CONSTANT, GAS_CONSTANT


def molecular_mass(molar_mass):
    r"""Return the mass of one molecule, $m=M/N_A$, in kilograms."""
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    return (molar / AVOGADRO_CONSTANT).to("kg")


def molar_mass(molecular_mass):
    r"""Return the molar mass, $M=mN_A$, in kilograms per mole."""
    molecular = quantity(molecular_mass, "kg", "molecular_mass", positive=True)
    return (molecular * AVOGADRO_CONSTANT).to("kg/mol")


def amount_from_mass(sample_mass, molar_mass):
    """Return the amount of gas in moles from sample mass and molar mass."""
    sample = quantity(sample_mass, "kg", "sample_mass", positive=True)
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    return (sample / molar).to("mol")


def sample_mass(amount, molar_mass):
    """Return the sample mass in kilograms from amount and molar mass."""
    amount_value = quantity(amount, "mol", "amount", positive=True)
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    return (amount_value * molar).to("kg")


def density(pressure, molar_mass, temperature):
    r"""Return mass density $\rho=pM/(RT)$ in $\mathrm{kg/m^3}$."""
    pressure_value = quantity(pressure, "Pa", "pressure", positive=True)
    molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
    temperature_value = absolute_temperature(temperature)
    return (pressure_value * molar / (GAS_CONSTANT * temperature_value)).to("kg/m**3")


def molar_density(pressure, temperature):
    r"""Return molar density $n/V=p/(RT)$ in $\mathrm{mol/m^3}$."""
    pressure_value = quantity(pressure, "Pa", "pressure", positive=True)
    temperature_value = absolute_temperature(temperature)
    return (pressure_value / (GAS_CONSTANT * temperature_value)).to("mol/m**3")


def average_molar_mass(molar_masses, mole_fractions):
    """Return the composition-weighted mean molar mass of a gas mixture.

    ``molar_masses`` and ``mole_fractions`` must have the same nonzero length.
    Fractions must be dimensionless, nonnegative, and sum to one.
    """
    masses = sequence(molar_masses, "molar_masses")
    fractions = sequence(mole_fractions, "mole_fractions")
    if len(masses) != len(fractions):
        raise InconsistentDataError(
            "molar_masses and mole_fractions must have the same length"
        )

    total = Q_(0.0, "kg/mol")
    fraction_sum = 0.0
    for index, (mass, fraction) in enumerate(zip(masses, fractions)):
        molar = quantity(mass, "kg/mol", f"molar_masses[{index}]", positive=True)
        try:
            fraction_value = q(fraction).to_base_units()
        except Exception as exc:
            raise PhyscriptsError(f"cannot parse mole_fractions[{index}]: {fraction!r}") from exc
        if fraction_value.units != ureg.dimensionless:
            raise PhyscriptsError(
                f"mole_fractions[{index}] must be dimensionless, got {fraction_value:~P}"
            )
        if fraction_value.magnitude < 0 or fraction_value.magnitude > 1:
            raise PhyscriptsError(
                f"mole_fractions[{index}] must be between zero and one"
            )
        total = total + molar * float(fraction_value.magnitude)
        fraction_sum += float(fraction_value.magnitude)

    if not math.isclose(fraction_sum, 1.0, rel_tol=1e-7, abs_tol=1e-9):
        raise InconsistentDataError(
            f"mole_fractions must sum to one, got {fraction_sum:g}"
        )
    return total.to("kg/mol")


__all__ = [
    "amount_from_mass",
    "average_molar_mass",
    "density",
    "molar_density",
    "molar_mass",
    "molecular_mass",
    "sample_mass",
]
