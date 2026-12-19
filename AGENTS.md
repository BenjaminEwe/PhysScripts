# AGENTS.md

## API Design Preference

When designing or refactoring physics computation APIs in this project, prefer
**fewer unified commands** that accept named parameters and return/print a
complete result table, rather than multiple specialized functions that each
return a single value (e.g. `.pressure()`, `.volume()`, `.amount()`).

### Rationale

- A single `solve()` function that takes any sufficient subset of named
  variables and returns a full `ResultTable` is more flexible and easier to
  use interactively.
- Users can access individual values from the result via attribute access
  (`result.pressure`) or dictionary access (`result["pressure"]`).
- This reduces API surface area and avoids the need to remember which
  function computes which variable.

### Examples

Good: `ideal_gas.solve(pressure=..., volume=..., temperature=...)` returns a
`ResultTable` with all state variables; access individual values via
`result.pressure`, `result.volume`, etc.

Avoid: separate functions like `ideal_gas.pressure(volume, temperature, amount)`,
`ideal_gas.volume(pressure, temperature, amount)`, etc.

### Exceptions

It is acceptable to document that individual values can be accessed from the
result table (e.g., "Individual values can be accessed via `result.pressure`"),
but the primary interface should be the unified `solve()` function.

### Documentation & Code Examples

When writing documentation or code examples for multi-value functions
(e.g., `solve()` that returns a `ResultTable`):

1. **Always show the general command first** — the call that returns/prints
   the full result table (e.g., `ideal_gas.solve(pressure=..., volume=..., temperature=...)`
   without chaining a field access), so the table is visually displayed.
2. **Also show one single-value example** — chain attribute or dictionary
   access to extract one value (e.g., `ideal_gas.solve(...).amount`).

This gives users both the full picture (the table) and a quick way to get
just one number.
