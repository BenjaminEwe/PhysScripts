"""Measured quantities with uncertainties.

A :class:`Measurement` pairs a value with its (independent, standard)
uncertainty and propagates the uncertainty through arithmetic in quadrature:
absolute uncertainties for + and -, relative uncertainties for * and /.
Operations with exact numbers or plain Quantities treat those as uncertainty-free.
"""


from __future__ import annotations

import math
import re

from .errors import PhyscriptsError
from .units import Q_, q


_MEAS_STR_RE = re.compile(
    r"^(?P<val>[^±]+?)\s*±\s*(?P<unc>[+-]?\d.*?)(?:\s+(?P<unit>\S+))?$"
)

# ASCII spellings of the ± separator, e.g. "10.00 +/- 0.10 m".
_PM_VARIANTS_RE = re.compile(r"\s*(?:\+/-|-/\+)\s*")


def _normalize_pm(text):
    """Replace ASCII '+/-' and '-/+' separators with '±'."""
    if "±" in text:
        return text
    return _PM_VARIANTS_RE.sub("±", text, count=1)


def _split_measurement_string(text):
    """Split ``'10.00 ± 0.10 m'`` into ``('10.00 m', '0.10 m')``.

    The trailing unit applies to both the value and the uncertainty; a value
    that already carries its own unit (``'10 m ± 0.1 m'``) is left as-is.
    """
    m = _MEAS_STR_RE.match(_normalize_pm(text).strip())
    if not m:
        raise PhyscriptsError(
            f"cannot parse measurement {text!r}: expected "
            "'value ± uncertainty unit' ('±' or '+/-')"
        )
    val, unc, unit = m.group("val").strip(), m.group("unc"), m.group("unit")
    if unit and not re.search(r"[A-Za-z]", val):
        val = f"{val} {unit}"
    if unit:
        unc = f"{unc} {unit}"
    return val, unc


def _as_quantity(x):
    if isinstance(x, Measurement):
        return x.value
    return q(x)


class Measurement:
    """A physical quantity with an uncertainty, e.g. ``10.00 ± 0.10 m``.

    Both parts accept anything :func:`physcripts.q` accepts — pint
    Quantities, plain numbers, or strings like ``"10.0 m"``. As a shorthand,
    a single string ``"10.00 ± 0.10 m"`` may be given as ``value`` with
    ``uncertainty`` left out; the trailing unit then applies to both parts.
    The ASCII separator ``"+/-"`` (or ``"-/+"``) works in place of ``"±"``:
    ``Measurement("10.00 +/- 0.10 m")``.

    If no uncertainty is provided (or it is ``None``) and the value does not
    contain a ``±`` separator, the measurement is treated as exact with zero
    uncertainty: ``Measurement("10 m")`` is equivalent to
    ``Measurement("10 m", "0 m")``.
    """

    def __init__(self, value, uncertainty=None):
        if uncertainty is None:
            if isinstance(value, str) and (
                "±" in value or "+/-" in value or "-/+" in value
            ):
                value, uncertainty = _split_measurement_string(value)
            else:
                # No uncertainty provided: treat as an exact measurement
                # with zero uncertainty (same units as the value).
                self.value = q(value)
                self.uncertainty = Q_(0, self.value.units)
                return
        self.value = q(value)
        self.uncertainty = abs(q(uncertainty))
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
