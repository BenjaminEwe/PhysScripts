# Test creation

For problems in `InputProblems/Curriculum.md`:

1. Check whether a script can help.
2. Write Gherkin specs with inputs, units, expected behavior, and errors; borrow
   directly from the problems. These specs drive implementation.
3. Record irrelevant or re-routed problems in `InputProblems/NotRelevant.md`.

Continue to implementation in the same run; no separate issue or test-only PR.

## Layout and execution

Use `Tests/<chapter>/<section>.feature`. The files run through pytest-bdd:
`tests/test_chXX.py` binds each chapter directory and `tests/conftest.py`
supplies steps. Keep them in sync. Run `.venv/bin/python -m pytest` before
pushing (`-n 0` for serial debugging).

## Conventions

- Use explicit units and accept/convert common units; see the [units
  policy](implementation.md#units-policy) for the pending migration.
- Fail clearly on invalid, insufficient, or inconsistent input.
- Return multiple answers when physics yields them; offer physical-root selection
  where useful.
- Cite the exam/question for borrowed scenarios; reconstruct unreadable figures
  as explicit tabulated data.
