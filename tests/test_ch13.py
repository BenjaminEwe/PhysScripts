"""Executable binding for the chapter 13 Gherkin specification in Tests/.

The step definitions live in ``conftest.py`` (section "ch. 13 gravitation").
"""

from pytest_bdd import scenarios

scenarios("../Tests/ch13_gravitation")
