"""Tests for the unified, notebook-oriented drag API."""

import pytest

from physcripts import (
    InconsistentDataError,
    InsufficientDataError,
    Q_,
    ResultTable,
    UnreachableError,
)
from physcripts.newton_applications import drag


def magnitude(value, unit):
    return value.to(unit).magnitude


def test_result_table_supports_mapping_attributes_and_html():
    result = ResultTable({"mass": Q_(2, "kg")})
    assert result.mass == result["mass"]
    assert result.as_dict() == dict(result)
    assert "<table" in result._repr_html_()


def test_force_infers_each_linear_variable():
    calculated = drag.force(speed="10 m/s", drag_coefficient="2 kg/s")
    assert magnitude(calculated.force, "N") == pytest.approx(20)

    from_force = drag.force(speed="10 m/s", force="20 N", model="linear")
    assert magnitude(from_force.drag_coefficient, "kg/s") == pytest.approx(2)

    from_coefficient = drag.force(
        drag_coefficient="2 kg/s", force="20 N", model="linear"
    )
    assert magnitude(from_coefficient.speed, "m/s") == pytest.approx(10)


def test_quadratic_and_stokes_force_can_be_inverted():
    quadratic = drag.force(
        speed="50 m/s",
        air_density="1.2 kg/m**3",
        drag_coefficient=0.7,
        force="525 N",
        model="quadratic",
    )
    assert magnitude(quadratic.area, "m**2") == pytest.approx(0.5)

    stokes = drag.force(
        radius="0.001 m", viscosity="0.001 kg/(m*s)", force="1.884955592153876e-7 N"
    )
    assert magnitude(stokes.speed, "m/s") == pytest.approx(0.01)


def test_terminal_speed_returns_complete_tables_for_all_models():
    linear = drag.terminal_speed(mass="2 kg", drag_coefficient="4 kg/s")
    assert magnitude(linear.terminal_speed, "m/s") == pytest.approx(4.905)
    assert magnitude(linear.force, "N") == pytest.approx(19.62)

    quadratic = drag.terminal_speed(
        mass="85 kg", air_density="1.2 kg/m**3", drag_coefficient=0.7, area="0.5 m**2"
    )
    assert magnitude(quadratic.terminal_speed, "m/s") == pytest.approx(63.013604, rel=1e-6)

    stokes = drag.terminal_speed(
        mass="0.001 kg", radius="0.001 m", viscosity="0.1 kg/(m*s)"
    )
    assert magnitude(stokes.terminal_speed, "m/s") == pytest.approx(5.204367, rel=1e-6)


def test_terminal_speed_infers_missing_values_and_checks_extra_values():
    inferred = drag.terminal_speed(
        mass="2 kg", terminal_speed="4.905 m/s", model="linear"
    )
    assert magnitude(inferred.drag_coefficient, "kg/s") == pytest.approx(4)
    assert magnitude(inferred.g, "m/s**2") == pytest.approx(9.81)

    with pytest.raises(InconsistentDataError):
        drag.terminal_speed(
            mass="2 kg",
            drag_coefficient="4 kg/s",
            g="9.81 m/s**2",
            terminal_speed="5 m/s",
            model="linear",
        )


def test_insufficient_input_lists_missing_variables_and_combinations():
    with pytest.raises(InsufficientDataError) as error:
        drag.force(speed="10 m/s", model="linear")
    message = str(error.value)
    assert "drag_coefficient" in message
    assert "Usable input combinations" in message


def test_motion_returns_multiple_derived_values_and_verifies_them():
    result = drag.motion(
        initial_speed="4 m/s", drag_coefficient="0.4 kg/s", mass="10 kg", t="10 s"
    )
    assert magnitude(result.velocity, "m/s") == pytest.approx(2.681280, rel=1e-6)
    assert magnitude(result.distance, "m") == pytest.approx(32.967995, rel=1e-6)
    assert magnitude(result.limiting_distance, "m") == pytest.approx(100)

    with pytest.raises(InconsistentDataError):
        drag.motion(
            initial_speed="4 m/s",
            drag_coefficient="0.4 kg/s",
            mass="10 kg",
            t="10 s",
            velocity="3 m/s",
        )

    with pytest.raises(UnreachableError):
        drag.motion(
            initial_speed="4 m/s",
            drag_coefficient="0.4 kg/s",
            mass="10 kg",
            position="1000 m",
        )


def test_motion_infers_time_and_initial_speed_from_consistent_velocity():
    coasting = drag.motion(
        initial_speed="4 m/s",
        drag_coefficient="0.4 kg/s",
        mass="10 kg",
        velocity="2.6812801841425573 m/s",
    )
    assert magnitude(coasting.t, "s") == pytest.approx(10)

    falling = drag.motion(
        mass="2 kg",
        drag_coefficient="4 kg/s",
        t="1 s",
        g="9.81 m/s**2",
        initial_speed="2 m/s",
        mode="fall",
    )
    inferred = drag.motion(
        mass="2 kg",
        drag_coefficient="4 kg/s",
        t="1 s",
        g="9.81 m/s**2",
        velocity=falling.velocity,
        mode="fall",
    )
    assert magnitude(inferred.initial_speed, "m/s") == pytest.approx(2)

    # This is the case that must not invoke a whole-system exponential solve.
    falling_time = drag.motion(
        mass="2 kg",
        drag_coefficient="4 kg/s",
        velocity="4.241180435724415 m/s",
        mode="fall",
    )
    assert magnitude(falling_time.t, "s") == pytest.approx(1)


def test_dispatcher_selects_force_terminal_speed_and_motion():
    assert magnitude(drag.solve(speed="10 m/s", drag_coefficient="2 kg/s").force, "N") == 20
    assert magnitude(
        drag.solve(mass="2 kg", drag_coefficient="4 kg/s").terminal_speed, "m/s"
    ) == pytest.approx(4.905)
    assert magnitude(
        drag.solve(mass="2 kg", drag_coefficient="4 kg/s", t="1 s", mode="fall").velocity,
        "m/s",
    ) == pytest.approx(4.241180, rel=1e-6)
