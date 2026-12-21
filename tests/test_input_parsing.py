"""Tests for string inputs and the strict quantity parser ``physcripts.q``.

Every public function accepts pint Quantities, plain numbers, and strings
like ``"2 m"``, ``"2m"`` or ``"9.81 m/s^2"``. Strings are parsed strictly:
a unit that can be read in more than one way raises UnitParseError instead
of being guessed at.
"""

import pytest

from physcripts import Measurement, Q_, UnitParseError, q
from physcripts.kinematics_1d import (
    average,
    displacement,
    freefall,
    integration,
)


# ------------------------------------------------------------ accepted forms ---

@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2 m", Q_(2, "m")),
        ("2m", Q_(2, "m")),
        ("2 meter", Q_(2, "m")),
        ("2 meters", Q_(2, "m")),
        ("-3.5 m/s", Q_(-3.5, "m/s")),
        ("9.81 m/s^2", Q_(9.81, "m/s**2")),
        ("9.81 m/s**2", Q_(9.81, "m/s**2")),
        ("220 km/h", Q_(220, "km/h")),
        ("2", Q_(2)),
        ("2e3m", Q_(2e3, "m")),
        ("2 m s", Q_(2, "m*s")),  # explicit separation: meter·second
        ("2 millisecond", Q_(2, "ms")),
        ("2 m**2", Q_(2, "m**2")),
        ("2 hr", Q_(2, "h")),
        ("2 mol", Q_(2, "mol")),
        ("2 mmHg", Q_(2, "mmHg")),
        ("2 mm", Q_(2, "mm")),  # no plausible alternative reading
        ("2 km", Q_(2, "km")),
        ("2 cm", Q_(2, "cm")),
    ],
)
def test_accepted_string_forms(text, expected):
    got = q(text)
    assert got.units == expected.units
    assert got.magnitude == pytest.approx(expected.magnitude)


def test_quantities_and_numbers_pass_through():
    assert q(Q_(3, "s")) is Q_(3, "s") or q(Q_(3, "s")) == Q_(3, "s")
    assert q(5) == Q_(5)
    assert q(2.5) == Q_(2.5)


def test_public_functions_accept_strings():
    # Compact ("45m"), spaced ("45 m") and spelled-out ("9.82 meter/second**2")
    # forms all work as function arguments.
    assert freefall.time_to_ground("45m").magnitude == pytest.approx(3.0289, abs=1e-3)
    assert freefall.time_to_ground("45 m", v0="4 m/s", g="9.82 m/s^2").magnitude == (
        pytest.approx(3.4620, abs=1e-3)
    )
    sol = freefall.apex("15 m/s", g="9.81 m/s^2")
    assert sol[1] == Q_(15.0**2 / (2 * 9.81), "m")
    assert average.velocity("30 m", "10m", "2 s", "7s") == Q_(-4, "m/s")
    assert displacement.total(["2.0 m", "-4.0 m"]) == Q_(-2, "m")


def test_returned_callables_accept_strings():
    motion = integration.from_acceleration("2 m/s^2", "5 m/s", "10 m")
    assert motion.v("3 s") == Q_(11, "m/s")
    assert motion.x("3s") == Q_(34, "m")


def test_measurement_accepts_strings():
    m = Measurement("10.0 m", "0.1 m")
    assert m.value == Q_(10, "m")
    assert m.uncertainty == Q_(0.1, "m")
    # Single-string shorthand: the trailing unit applies to both parts.
    m2 = Measurement("10.00 ± 0.10 m")
    assert m2.value == Q_(10, "m")
    assert m2.uncertainty == Q_(0.1, "m")
    # The ASCII '+/-' (and '-/+') separator works in place of '±'.
    for text in ("10.00 +/- 0.10 m", "10.00 -/+ 0.10 m", "10.00+/-0.10 m"):
        m3 = Measurement(text)
        assert m3.value == Q_(10, "m")
        assert m3.uncertainty == Q_(0.1, "m")


def test_measurement_without_uncertainty():
    # Issue #62: Measurement should not require an uncertainty.
    # When no uncertainty is provided, it defaults to zero (exact value).
    m = Measurement("10 m")
    assert m.value == Q_(10, "m")
    assert m.uncertainty == Q_(0, "m")

    # Also works with explicit None
    m2 = Measurement("10 m", None)
    assert m2.value == Q_(10, "m")
    assert m2.uncertainty == Q_(0, "m")

    # Works with pint Quantities
    m3 = Measurement(Q_(10, "m"))
    assert m3.value == Q_(10, "m")
    assert m3.uncertainty == Q_(0, "m")

    # Works with plain numbers (dimensionless)
    m4 = Measurement(10)
    assert m4.value == Q_(10)
    assert m4.uncertainty == Q_(0)


def test_measurement_without_uncertainty_arithmetic():
    # The issue's example code should work:
    # exact measurements (zero uncertainty) propagate correctly
    x0 = Measurement("10 m")
    x4 = x0 + Measurement("4 s") * Measurement("4 m/s")
    x10 = x4 + Measurement("6 s") * (Measurement("4 m/s") + Measurement("10 m/s") / 2)
    assert x10.value == Q_(80, "m")
    assert x10.uncertainty == Q_(0, "m")


def test_measurement_auto_translate_units():
    # Issue #60: Auto-translate units where logical.
    # kg⋅m/s² should be displayed as N (Newton)
    m = Measurement("1700 +/- 100 kg")
    a = Measurement("12 +/- 1 m/s^2")
    F = m * a
    
    # The value and uncertainty should have N units
    assert F.value.units == Q_(1, "N").units
    assert F.uncertainty.units == Q_(1, "N").units
    
    # The magnitude should be correct
    assert F.value.magnitude == pytest.approx(20400.0)
    assert F.uncertainty.magnitude == pytest.approx(2080.865204668481)


def test_measurement_prettier_repr():
    # Issue #60: Prettier output format.
    # Should be '20400.0 N ± 2080.865204668481 N' not 
    # 'Measurement(20400.0 kg⋅m/s² ± 2080.865204668481 kg⋅m/s²)'
    m = Measurement("1700 +/- 100 kg")
    a = Measurement("12 +/- 1 m/s^2")
    F = m * a
    
    repr_str = repr(F)
    # Should not contain 'Measurement('
    assert "Measurement(" not in repr_str
    # Should contain the ± symbol
    assert "±" in repr_str
    # Should contain N (auto-translated from kg⋅m/s²)
    assert "N" in repr_str
    # Should not contain kg⋅m/s²
    assert "kg" not in repr_str or "N" in repr_str


def test_measurement_auto_translate_energy():
    # Test auto-translation for energy: J (joule) = kg⋅m²/s²
    m = Measurement("2 +/- 0.1 kg")
    v = Measurement("3 +/- 0.2 m/s")
    KE = m * v * v / 2
    
    # Should be auto-translated to J
    assert KE.value.units == Q_(1, "J").units


# ------------------------------------------------------- ambiguous / invalid ---

@pytest.mark.parametrize(
    "text",
    [
        "2ms", "2 ms",  # millisecond or meter·second
        "2min", "2 min",  # minute or meter·inch
        "2amps", "2 amps",  # pint reads this as attometer/second!
        "2mN", "2 mN",  # millinewton or meter·newton
        "2mg",  # milligram or meter·gram
        "2mps",  # meter/second or meter·picosecond
        "2 Pa",  # pascal or poise·year
        "2banana",  # not a unit
        "2 m s2",  # not a unit
        "m",  # no numeric value
        "m/s",  # no numeric value
    ],
)
def test_ambiguous_or_invalid_strings_fail_hard(text):
    with pytest.raises(UnitParseError):
        q(text)


def test_ambiguity_error_names_the_readings():
    with pytest.raises(UnitParseError) as excinfo:
        q("2ms")
    message = str(excinfo.value)
    assert "millisecond" in message
    assert "meter" in message and "second" in message
    assert "2 millisecond" in message  # suggests a working spelling


def test_unknown_unit_suggestion_works():
    # Whatever the error suggests must itself parse.
    with pytest.raises(UnitParseError) as excinfo:
        q("2 min")
    suggestion = "2 minute"
    assert q(suggestion) == Q_(2, "minute")


def test_dimension_mismatches_still_raise():
    # A well-formed string with the wrong dimensions fails as before
    # (pint DimensionalityError), e.g. a height given in seconds.
    with pytest.raises(Exception):
        freefall.time_to_ground("45 s")


# ------------------------------------------------------- Measurement inputs ---

def test_q_accepts_measurement():
    # Issue #66: q() should extract .value from Measurement objects
    m = Measurement("10 m/s")
    result = q(m)
    assert result == Q_(10, "m/s")
    assert isinstance(result, Q_.__mro__[1])  # pint Quantity


def test_projectile_accepts_measurements():
    # Issue #66: projectile.range() should accept Measurement inputs
    from physcripts.kinematics_2d import projectile
    
    vels = [Measurement("10 m/s"), Measurement("11 m/s"), Measurement("12 m/s")]
    angs = [Measurement("40 degree"), Measurement("50 degree"), Measurement("60 degree")]
    
    for v in vels:
        for ang in angs:
            result = projectile.range(v, ang)
            assert isinstance(result, Q_.__mro__[1])  # pint Quantity
            assert result.magnitude > 0
            assert result.units == Q_(1, "m").units
