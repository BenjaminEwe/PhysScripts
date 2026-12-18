"""Executable binding for the chapter 4 Gherkin specification in Tests/.

The step definitions live in ``conftest.py`` (section "ch. 4 kinematics 2D/3D").
"""

from pytest_bdd import scenarios

scenarios("../Tests/ch04_motion_in_two_and_three_dimensions")
