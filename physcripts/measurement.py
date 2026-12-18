"""Measured quantities with uncertainties.

A :class:`Measurement` pairs a value with its (independent, standard)
uncertainty and propagates the uncertainty through arithmetic in quadrature:
absolute uncertainties for + and -, relative uncertainties for * and /.
Operations with exact numbers or plain Quantities treat those as uncertainty-free.
"""


from __future__ import annotations

import math

from .units import Q_


def _as_quantity(x):
    if isinstance(x, Measurement):
        return x.value
    return Q_(x)


class Measurement:
    """A physical quantity with an uncertainty, e.g. ``10.00 ± 0.10 m``."""

    def __init__(self, value, uncertainty):
        self.value = Q_(value)
        self.uncertainty = abs(Q_(uncertainty))
        # Same-dimensionality check (raises pint DimensionalityError if not).
        (self.value + self.uncertainty).to_base_units()

    # -- Measurement op Measurement --------------------------------------

    def _combine(self, other, kind):
        a_val, b_val = self.value, other.value
        if kind == "add":
            value = a_val + b_val
        elif kind == "sub":
            value = a_val - b_val
        elif kind == "mul":
            value = a_val * b_val
            unc = abs(value) * math.hypot(
                self._rel(), other._rel()
            )
        elif kind == "div":
            value = a_val / b_val
            unc = abs(value) * math.hypot(self._rel(), other._rel())
        else:  # pragma: no cover
            raise AssertionError(kind)
        if kind in ("add", "sub"):
            scale = Q_(1, value.units).to_base_units().magnitude
            unc = Q_(
                math.hypot(self._rel_abs(), other._rel_abs()) / scale, value.units
            )
        return Measurement(value, unc)

    def _rel(self):
        if self.value.magnitude == 0:
            return 0.0
        return (self.uncertainty / self.value).magnitude

    def _rel_abs(self):
        """Uncertainty magnitude in the value's base units."""
        return self.uncertainty.to_base_units().magnitude

    def _apply_exact(self, operand, kind):
        """Operation with an uncertainty-free number or Quantity."""
        o = Q_(operand) if not isinstance(operand, (int, float)) else operand
        if kind == "add":
            return Measurement(self.value + o, self.uncertainty)
        if kind == "sub":
            return Measurement(self.value - o, self.uncertainty)
        if kind == "rsub":
            return Measurement(o - self.value, self.uncertainty)
        if kind == "mul":
            return Measurement(self.value * o, abs(self.uncertainty * o))
        if kind == "div":
            return Measurement(self.value / o, abs(self.uncertainty / o))
        if kind == "rdiv":
            value = o / self.value
            rel = self._rel()
            return Measurement(value, abs(value) * rel)
        raise AssertionError(kind)  # pragma: no cover

    def _dispatch(self, other, kind, reflected=False):
        if isinstance(other, Measurement):
            if kind in ("add", "sub"):
                return self._combine(other, kind)
            return self._combine(other, kind)
        return self._apply_exact(other, kind)

    def __add__(self, other):
        return self._dispatch(other, "add")

    __radd__ = __add__

    def __sub__(self, other):
        return self._dispatch(other, "sub")

    def __rsub__(self, other):
        return self._apply_exact(other, "rsub")

    def __mul__(self, other):
        return self._dispatch(other, "mul")

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self._dispatch(other, "div")

    def __rtruediv__(self, other):
        return self._apply_exact(other, "rdiv")

    def mean(self, *others):
        """Average of this and other measurements (exact scaling by count)."""
        total = self
        n = 1
        for o in others:
            total = total + o
            n += 1
        return total / n

    def __repr__(self):
        return f"Measurement({self.value:~P} ± {self.uncertainty:~P})"
