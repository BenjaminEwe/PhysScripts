Keep it simple and don't touch config and style unless necessary. Use this layout (MkDocs/Zensical-flavoured markdown):

```
# <Title>

<Short description>

## Available Commands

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

...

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

Each new documentation page must be added to the `nav` list in `zensical.toml`
at the repository root, otherwise it will not appear in the site navigation.
CI builds the docs in strict mode on pull requests that touch them, so pages
with broken links or bad references fail the build.
