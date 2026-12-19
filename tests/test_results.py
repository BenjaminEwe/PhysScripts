"""Notebook display behavior shared by existing result APIs."""

from physcripts import ResultTable
from physcripts.kinematics_1d import suvat
from physcripts.kinematics_2d import projectile


def test_solution_dataclass_has_dictionary_and_html_views():
    solution = suvat.solve(v0="10 m/s", a="2 m/s**2", t="3 s")
    assert solution.as_dict()["v0"] == solution.v0
    assert "<table" in solution._repr_html_()


def test_existing_dictionary_result_is_a_result_table():
    state = projectile.state(
        t="2 s", launch_speed="10 m/s", launch_angle="45 degree"
    )
    assert isinstance(state, ResultTable)
    assert state.x == state["x"]
    assert "<table" in state._repr_html_()
