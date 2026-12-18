Keep it simple and don't touch config and style unless necessary. Use this layout (MkDocs/Zensical-flavoured markdown):

```
# <Title>

<Short description>

## <Concept section>

### <Foo>

Short explanation

Example usage

### <Bar>

Short explanation

Example usage

!!! note
    Any important notes, e.g. "foo is assumed to be less than bar", go in
    a note/warning admonition like this one. (Use `!!! warning` where it
    is something the user could get wrong.)

...more concept sections...

## Limitations and Assumptions <omit if none>

Only holds if temperature is below foo and at non-relativistic speeds....

## Worked Examples

### <Example 1 title>

Example 1 description. <feel free to include images if helpful>

---

Example 1 solution using the commands.

### <Example 2 title>

...
```

All worked examples are `###` headings under the single `## Worked Examples` section.

**Group commands into concept sections, not one long list.** Instead of a
single `## Available Commands` holding every command, group related commands
under short `## <Concept>` sections (e.g. "Position and Displacement",
"Free Fall") with one `### <command>` per command. This is what the site
navigation and table of contents pick up, so keep section titles short and
concept-level; put notes that apply to a whole section at its top. A page
should be split into separate pages only when it genuinely covers more than
one chapter — one chapter is one page.

## Documentation style rules (apply to every docs page)

* **Math is MathJax, never pseudo-latex in code blocks.** Write formulas with
  `pymdownx.arithmatex` (already enabled in `zensical.toml`): `$...$` for
  inline math and `$$ ... $$` on its own lines for display math. Do not put
  formulas in indented text or fenced blocks as fake latex/ASCII — code
  blocks are reserved for runnable Python.
* **Every documented command has a runnable example.** Each `### <command>`
  section under `## Available Commands` must contain a ```python block whose
  output is shown as a comment and matches what the code actually returns
  (verify by running it). Only document user-facing features: if a function
  has no example worth showing, it does not belong in the docs.
* **Examples name their arguments.** Write calls with explicit keyword
  assignments — `foo(bar=x, baz=y)` — in the function's default parameter
  order, so the call reads clearly and would also work positionally. A single
  self-evident argument (e.g. one string to a constructor) may stay
  positional.
* **Keep example outputs honest.** Copy the `repr` of the real pint Quantity
  (`<Quantity(3.0, 'meter / second')>`), rounded only where noted, and never
  invent values.

Each new documentation page must be added to the `nav` list in `zensical.toml`
at the repository root, otherwise it will not appear in the site navigation.
CI builds the docs in strict mode on pull requests that touch them, so pages
with broken links or bad references fail the build.
