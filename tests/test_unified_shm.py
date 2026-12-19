"""Tests for the unified simple-harmonic-motion relation solver."""

import pytest

from physcripts import InconsistentDataError, InsufficientDataError
from physcripts.oscillations import shm


def magnitude(value, unit):
    return value.to(unit).magnitude


def test_full_mass_spring_table_and_inverse_inputs():
    result = shm.solve(mass="2 kg", spring_constant="50 N/m")
    assert magnitude(result.angular_frequency, "1/s") == pytest.approx(5)
    assert magnitude(result.period, "s") == pytest.approx(1.2566370614)
    assert magnitude(result.frequency, "1/s") == pytest.approx(0.7957747155)

    inverse = shm.solve(mass="2 kg", angular_frequency="5 rad/s")
    assert magnitude(inverse.spring_constant, "N/m") == pytest.approx(50)


def test_motion_only_table_needs_no_mass_or_spring_constant():
    result = shm.solve(angular_frequency="25 rad/s")
    assert magnitude(result.period, "s") == pytest.approx(0.2513274123)
    assert magnitude(result.frequency, "Hz") == pytest.approx(3.9788735773)

    from_period = shm.solve(period="2 s")
    assert magnitude(from_period.angular_frequency, "rad/s") == pytest.approx(3.1415926536)


def test_redundant_values_are_checked_with_tolerance():
    result = shm.solve(
        mass="2 kg",
        spring_constant="50 N/m",
        period="1.2566370614359172 s",
        frequency="0.7957747154594768 1/s",
    )
    assert magnitude(result.angular_frequency, "rad/s") == pytest.approx(5)

    with pytest.raises(InconsistentDataError):
        shm.solve(mass="2 kg", spring_constant="50 N/m", period="2 s")


def test_insufficient_input_explains_usable_combinations():
    with pytest.raises(InsufficientDataError) as error:
        shm.solve(mass="2 kg")
    assert "spring_constant" in str(error.value)
    assert "mass + spring_constant" in str(error.value)
