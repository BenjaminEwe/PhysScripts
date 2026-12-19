# Documentation writing

Keep configuration and style changes minimal. Use simple MkDocs/Zensical Markdown:

```text
# Title
Short description

## Concept
### Command
Explanation and example

!!! note
    Important caveat; use `!!! warning` for likely mistakes.

## Limitations and Assumptions <omit if none>
## Worked Examples
### Example
Description and solution
```

One chapter is one page; split only when covering multiple chapters.

## Rules

- Group commands under short `## <Concept>` sections with `### <command>` each;
  never use one long Available Commands list. Put section-wide notes at the top.
  Worked examples are `###` headings under one `## Worked Examples` section.
- Write math as MathJax (`$...$`, `$$...$$`) via `pymdownx.arithmatex`; never use
  pseudo-LaTeX/ASCII in code blocks or indented text. Reserve code blocks for
  runnable Python.
- Every documented command needs a runnable Python example with verified
  commented output. Document user-facing features only.
- For multi-value functions, show the full-table command first, then one
  attribute/dictionary value example. Use explicit keyword arguments in default
  order; allow one self-evident positional argument.
- Copy real Pint `repr` output; round only when noted and never invent values.

Add each page to `zensical.toml` `nav`; strict CI checks links. Never commit the
generated `site/` directory.
