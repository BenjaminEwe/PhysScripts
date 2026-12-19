"""Shared validation for work and kinetic energy (chapter 7)."""

from .._validate import quantity as _quantity
from ..errors import PhyscriptsError
from ..units import q, ureg


def quantity(
    value, unit, name, *, positive=False, nonnegative=False, nonzero=False
):
    """Convert an input to ``unit`` and apply an optional magnitude check."""
    return _quantity(
        value,
        unit,
        name,
        positive=positive,
        nonnegative=nonnegative,
        nonzero=nonzero,
        preserve_errors=False,
    )


def dimensionless(value, name, *, nonnegative=False):
    """Return a dimensionless input as a float."""
    try:
        result = q(value).to_base_units()
    except Exception as exc:
        raise PhyscriptsError(f"cannot parse {name}: {value!r}") from exc
    if result.units != ureg.dimensionless:
        raise PhyscriptsError(f"{name} must be dimensionless, got {result:~P}")
    if nonnegative and result.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {result:~P}")
    return float(result.magnitude)
