"""Shared pint unit registry, quantity coercion, and string-input parsing.

Public functions in this package accept units in three forms:

* pint ``Quantity`` objects (passed through unchanged),
* plain numbers (treated as dimensionless),
* strings such as ``"2 m"``, ``"2m"``, ``"2 meter"`` or ``"9.81 m/s^2"``.

String input is parsed strictly by :func:`q`: the numeric part is separated
from the unit part, and the unit is accepted only when it has exactly one
possible reading. Compact unit strings that pint could read in more than one
way (``"ms"`` = millisecond or meter·second, ``"min"`` = minute or meter·inch,
``"amps"`` = ampere or attometer/second, ...) are rejected with
:class:`~physcripts.errors.UnitParseError` instead of being guessed at. See
:func:`q` for the accepted spellings.
"""


from __future__ import annotations

import re

from pint import UnitRegistry
from pint.errors import UndefinedUnitError

from .errors import UnitParseError

ureg = UnitRegistry()
Q_ = ureg.Quantity

# A quantity string: a number optionally followed by a unit.
_QTY_RE = re.compile(
    r"^(?P<value>[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)\s*(?P<unit>.*)$"
)
# A "blob" unit: only letters, no spaces, operators or digits. This is the
# only unit form that can be ambiguous, because pint concatenates adjacent
# unit symbols and prefixes silently.
_LETTERS_RE = re.compile(r"^[A-Za-z]+$")

# Unit names that pint defines as physical constants rather than ordinary
# units. A reading that involves one of these (e.g. ``k`` =
# boltzmann_constant inside ``"2km"``) is never counted as an alternative
# reading, because nobody writes constants that way in this package.
_CONSTANT_NAMES = {"speed_of_light", "elementary_charge"}


def _parse_units(text):
    """Parse a unit string with pint, wrapping failures in UnitParseError."""
    try:
        return ureg.parse_units(text)
    except UndefinedUnitError as exc:
        raise UnitParseError(f"unknown unit {text!r}") from exc
    except (ValueError, AttributeError) as exc:
        raise UnitParseError(f"cannot parse unit {text!r}: {exc}") from None


def _try_parse_units(text):
    """Parse a unit string, returning ``None`` if it is not a valid unit."""
    try:
        return ureg.parse_units(text)
    except Exception:
        return None


def _involves_constant(units):
    container = getattr(units, "_units", units)
    return any(
        name.endswith("_constant") or name in _CONSTANT_NAMES
        for name in container.keys()
    )


def _base_key(units):
    """A hashable identity of a unit: scale and base dimensions."""
    scale, base = ureg.get_base_units(units)
    return (repr(scale), str(base))


def _parse_blob_unit(blob, original):
    """Parse a pure-letter unit string, rejecting ambiguous readings.

    ``blob`` is a unit string made only of letters (e.g. ``"ms"``, ``"mmHg"``).
    pint reads such strings deterministically, but the string itself can be
    read in several ways by a human (``"ms"``: millisecond, or meter·second).
    If more than one distinct reading exists, raise UnitParseError and explain
    how to write the unit unambiguously.
    """
    whole = _parse_units(blob)
    readings = [(blob, whole)]
    whole_key = _base_key(whole)
    for i in range(1, len(blob)):
        left_text, right_text = blob[:i], blob[i:]
        left = _try_parse_units(left_text)
        right = _try_parse_units(right_text)
        if left is None or right is None:
            continue
        if _involves_constant(left) or _involves_constant(right):
            continue
        if right_text == "s" and _base_key(left) == whole_key:
            # A plural, not a factor of seconds: "meters" = "meter" + "s".
            continue
        if len(left_text) == 1 and left_text == right_text[0]:
            # A repeated letter marks a prefix or doubled-letter boundary
            # ("mmHg" as "m"·"mHg"), never an intended product of units.
            continue
        readings.append((f"{left_text}·{right_text}", left * right))

    distinct = {}
    for label, units in readings:
        distinct.setdefault(_base_key(units), (label, units))
    if len(distinct) == 1:
        return whole

    shown = " or ".join(
        f"{label!r} ({format(units, 'P')})" for label, units in distinct.values()
    )
    raise UnitParseError(
        f"ambiguous unit {blob!r} in {original!r}: it can be read as {shown}. "
        "Spell the unit out with its full name (e.g. '2 millisecond'), or "
        "separate the units explicitly with a space or '*' (e.g. '2 m s' "
        "for meter·second) so there is only one possible reading"
    )


def _parse_quantity_string(text):
    """Parse a string like ``'2 m'``, ``'2m'`` or ``'9.81 m/s^2'``."""
    original = text
    text = text.strip()
    m = _QTY_RE.match(text)
    if not m:
        raise UnitParseError(
            f"cannot parse quantity {original!r}: expected a number "
            "optionally followed by a unit, e.g. '2 m' or '2m'"
        )
    value = float(m.group("value"))
    unit_text = m.group("unit").strip()
    if not unit_text:
        return Q_(value)
    if _LETTERS_RE.match(unit_text):
        units = _parse_blob_unit(unit_text, original)
    else:
        # Units with explicit separators, powers or slashes ('m/s^2',
        # 'm s', 'm**2') cannot be silently concatenated, so pint's
        # deterministic reading is trusted.
        units = _parse_units(unit_text)
    return Q_(value, units)


def q(value, unit=None):
    """Coerce ``value`` into a pint Quantity, parsing strings strictly.

    Accepted inputs:

    * a pint ``Quantity`` — returned unchanged;
    * a :class:`~physcripts.measurement.Measurement` — its ``.value``
      Quantity is returned (uncertainty is dropped);
    * a plain number — returned as a dimensionless quantity;
    * a string — a number optionally followed by a unit: ``"2 m"``,
      ``"2m"``, ``"2 meter"``, ``"2 meters"``, ``"9.81 m/s^2"``, ``"220
      km/h"``. Compact single-word units (``"2m"``) are accepted only when
      the unit string has exactly one possible reading; ambiguous ones
      (``"2ms"``, ``"2mm"``, ``"2min"``, ``"2amps"``) raise
      :class:`~physcripts.errors.UnitParseError`. Write those with the unit
      spelled out (``"2 millisecond"``) or with explicit unit separation
      (``"2 m s"`` for meter·second, ``"2 m**2"`` for square meter).

    Raises :class:`~physcripts.errors.UnitParseError` for any string that
    does not parse unambiguously; no answer is better than a wrong answer.
    """
    if unit is not None:
        return Q_(value, unit)
    if isinstance(value, str):
        return _parse_quantity_string(value)
    # Duck-type Measurement: has .value and .uncertainty attributes.
    # Avoids a circular import with measurement.py.
    if hasattr(value, "value") and hasattr(value, "uncertainty"):
        inner = value.value
        if hasattr(inner, "magnitude") and hasattr(inner, "units"):
            return inner
    return Q_(value)
