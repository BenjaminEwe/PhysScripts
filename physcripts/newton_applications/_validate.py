"""Shared validation for applications of Newton's laws (chapter 6)."""

import math

from ..errors import PhyscriptsError
from ..units import Q_, q, ureg

DEFAULT_G = Q_(9.81, "m/s**2")


def positive(value, name):
    """Return ``value`` in base units, requiring a strictly positive value."""
    quantity = q(value).to_base_units()
    if quantity.magnitude <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {quantity:~P}")
    return quantity


def nonnegative(value, name):
    """Return ``value`` in base units, requiring a nonnegative value."""
    quantity = q(value).to_base_units()
    if quantity.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {quantity:~P}")
    return quantity


def dimensionless(value, name, *, positive_value=False):
    """Return a dimensionless coefficient as a float."""
    quantity = q(value).to_base_units()
    if quantity.units != ureg.dimensionless:
        raise PhyscriptsError(f"{name} must be dimensionless, got {quantity:~P}")
    if positive_value:
        if quantity.magnitude <= 0:
            raise PhyscriptsError(f"{name} must be positive, got {quantity:~P}")
    elif quantity.magnitude < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {quantity:~P}")
    return float(quantity.magnitude)


def gravity(value=None):
    """Return gravitational acceleration in m/s² (Earth default)."""
    return positive(DEFAULT_G if value is None else value, "g").to("m/s**2")


def angle(value, name="angle"):
    """Return an angle in radians, restricted to [0, 90) degrees."""
    theta = q(value).to("radian")
    if theta.magnitude < 0 or theta.magnitude >= math.pi / 2:
        raise PhyscriptsError(
            f"{name} must be between 0 and 90 degrees (exclusive), got {q(value):~P}"
        )
    return theta


def speed(value, name="speed", *, allow_zero=True):
    """Return a speed in m/s, rejecting negative values."""
    result = q(value).to("m/s")
    if result.magnitude < 0 or (not allow_zero and result.magnitude == 0):
        qualifier = "nonnegative" if allow_zero else "positive"
        raise PhyscriptsError(f"{name} must be {qualifier}, got {result:~P}")
    return result
