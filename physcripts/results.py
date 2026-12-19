"""Small, dependency-free result containers for notebook use.

The physics functions in this project deliberately return quantities with
units.  When several quantities describe one answer, :class:`ResultTable`
keeps the dictionary interface but also provides attribute access and a
HTML table representation for Jupyter and other notebook frontends.
"""

from html import escape


def _format_value(value):
    """Format a value without requiring pint at import time."""
    try:
        return f"{value:~P}"
    except (TypeError, ValueError):
        return str(value)


def _html_table(items):
    rows = []
    for name, value in items:
        rows.append(
            "<tr><th>{}</th><td>{}</td></tr>".format(
                escape(str(name)), escape(_format_value(value))
            )
        )
    return (
        '<table class="physcripts-result"><thead><tr>'
        "<th>Quantity</th><th>Value</th></tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table>"
    )


class ResultMixin:
    """Notebook display support for dataclass-like result objects."""

    def _result_items(self):
        if isinstance(self, dict):
            return self.items()
        fields = getattr(self, "__dataclass_fields__", None)
        if fields is not None:
            return ((name, getattr(self, name)) for name in fields)
        raise TypeError("result object does not expose named fields")

    def as_dict(self):
        """Return the named result values as a plain dictionary."""
        return dict(self._result_items())

    def _repr_html_(self):
        return _html_table(self._result_items())


class ResultTable(ResultMixin, dict):
    """A dictionary of named results with notebook-friendly display.

    Both ``result["mass"]`` and ``result.mass`` are supported.  The object is
    still a real ``dict``, so existing code can use ``keys()``, ``items()``,
    unpacking, and dictionary equality.  Jupyter uses ``_repr_html_`` to show
    a table rather than a long dictionary representation.
    """

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def as_dict(self):
        """Return a plain dictionary containing the same named values."""
        return dict(self)

    def _repr_html_(self):
        return _html_table(self.items())

    def __repr__(self):
        if not self:
            return "ResultTable()"
        rows = "\n".join(
            f"  {name}: {_format_value(value)}" for name, value in self.items()
        )
        return f"ResultTable(\n{rows}\n)"


# A shorter alias is useful in interactive work and keeps the public concept
# obvious: a result is a table of named quantities.
Table = ResultTable

__all__ = ["ResultMixin", "ResultTable", "Table"]
