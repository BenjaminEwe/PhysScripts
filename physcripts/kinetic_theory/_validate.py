"""Validation helpers shared by the kinetic-theory modules."""

import math

from .._validate import quantity
from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError, UnreachableError
from ..temperature_heat.temperature import to_kelvin
from ..units import q, ureg
from .constants import AVOGADRO_CONSTANT


def absolute_temperature(value, name="temperature"):
    """Return an absolute temperature in kelvin, rejecting absolute zero."""
    try:
        result = to_kelvin(value).to("K")
    except Exception as exc:
        if isinstance(exc, PhyscriptsError):
            raise
        raise PhyscriptsError(
            f"{name} must be an absolute temperature in K, °C, or °F, got {value!r}"
        ) from exc
    if result.magnitude <= 0:
        raise UnreachableError(f"{name} must be above absolute zero, got {result:~P}")
    return result


def resolve_molecular_mass(molecular_mass=None, molar_mass=None):
    """Return molecular mass in kg from either molecular or molar mass input."""
    if molecular_mass is None and molar_mass is None:
        raise InsufficientDataError(
            "supply molecular_mass or molar_mass to determine the molecular mass"
        )

    result = None
    if molecular_mass is not None:
        result = quantity(molecular_mass, "kg", "molecular_mass", positive=True)
    if molar_mass is not None:
        molar = quantity(molar_mass, "kg/mol", "molar_mass", positive=True)
        from_molar = (molar / AVOGADRO_CONSTANT).to("kg")
        if result is not None and not math.isclose(
            result.to("kg").magnitude,
            from_molar.to("kg").magnitude,
            rel_tol=1e-7,
            abs_tol=1e-40,
        ):
            raise InconsistentDataError(
                "molecular_mass and molar_mass imply different molecular masses"
            )
        result = from_molar
    return result


def degrees_of_freedom(value):
    """Return a positive, dimensionless number of active degrees of freedom."""
    try:
        result = q(value).to_base_units()
    except Exception as exc:
        raise PhyscriptsError(f"cannot parse degrees_of_freedom: {value!r}") from exc
    if result.units != ureg.dimensionless:
        raise PhyscriptsError(
            f"degrees_of_freedom must be dimensionless, got {result:~P}"
        )
    if result.magnitude <= 0:
        raise PhyscriptsError(
            f"degrees_of_freedom must be positive, got {result:~P}"
        )
    return float(result.magnitude)


def dimensionless_fraction(value, name, *, unit_interval=False):
    """Return a nonnegative dimensionless fraction as a float."""
    try:
        result = q(value).to_base_units()
    except Exception as exc:
        raise PhyscriptsError(f"cannot parse {name}: {value!r}") from exc
    if result.units != ureg.dimensionless:
        raise PhyscriptsError(f"{name} must be dimensionless, got {result:~P}")
    if result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    if unit_interval and result.magnitude > 1:
        raise UnreachableError(f"{name} cannot exceed one, got {result:~P}")
    return float(result.magnitude)


__all__ = [
    "absolute_temperature",
    "degrees_of_freedom",
    "dimensionless_fraction",
    "resolve_molecular_mass",
]
