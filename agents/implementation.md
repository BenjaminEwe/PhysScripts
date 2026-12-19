# Implementation

## Rules

- Fail hard on invalid or physically impossible input; never guess. Return a list
  for multiple answers, or provide a solution checker when infinitely many exist.
- Run offline after installation; use local JSON data if needed. Keep code modular
  and reuse existing packages where practical.
- No legacy support: breaking changes are fine when tests pass.
- Support multiple-choice answer sets when useful; “None of the above” may be
  correct.
- Use Pint or equivalent units and notebook-friendly output (matplotlib/networkX
  for visuals; Jupyter, not a terminal UI).

## Units policy

Target: every user input across the API requires explicit units. This is pending:
`q()` still accepts plain dimensionless numbers and public docs describe that.
When authorized, migrate the parser, docs, and tests together; do not change
runtime during docs-only work.

## Unified solvers

Prefer one equation-based `solve()` over specialized forward/inverse wrappers for
the same relations. Accept a sufficient named subset and return a complete
`ResultTable`; values support `result.value` and `result["value"]`.

- Missing input → `InsufficientDataError` listing missing variables and usable
  combinations.
- Extra input → verify all equations/constraints; contradictions raise
  `InconsistentDataError`, impossible states `UnreachableError`.
- Use adapters only for genuinely different models or operations.

Prefer `ideal_gas.solve(...)` to separate `.pressure()`, `.volume()`, or
`.amount()` rearrangements. For multi-value examples, follow the
[documentation guidance](documentation.md).
