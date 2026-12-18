"""Executable binding for the chapter 15 Gherkin specification in Tests/.

The step definitions live in ``conftest.py`` (section "ch. 15 oscillations").
"""

from pytest_bdd import scenarios

scenarios("../Tests/ch15_oscillations")
