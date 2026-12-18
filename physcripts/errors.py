"""Exception hierarchy.

Following Implementation.md: giving no answer is better than giving a wrong
answer, so every failure mode raises a specific, descriptive error instead of
guessing.
"""


class PhyscriptsError(Exception):
    """Base class for all PhysScripts errors."""


class ZeroIntervalError(PhyscriptsError):
    """A time (or other) interval has zero or negative length where a
    positive interval is required."""


class InconsistentDataError(PhyscriptsError):
    """The given data are mutually inconsistent (overdetermined and
    contradictory)."""


class InsufficientDataError(PhyscriptsError):
    """Not enough data were supplied to determine the requested quantity.
    The message lists what is missing."""


class UnreachableError(PhyscriptsError):
    """The requested state is physically unreachable (e.g. a height above the
    apex of a free-fall trajectory)."""


class NonDifferentiableError(PhyscriptsError):
    """A derivative was requested at a point where the supplied function does
    not appear to be differentiable."""
