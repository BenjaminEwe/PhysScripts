"""Executable binding for the chapter 5 Gherkin specification in Tests/.

The step definitions live in ``conftest.py`` (section "ch. 5 Newton's laws").
"""

from pytest_bdd import scenarios

scenarios("../Tests/ch05_newtons_laws")
