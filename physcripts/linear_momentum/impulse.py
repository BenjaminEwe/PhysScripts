"""Impulse and the impulse-momentum theorem (OpenStax vol. 1, ch. 9.2)."""

from ..errors import PhyscriptsError
from ..units import Q_
from . import momentum as momentum_module
from ._integrate import adaptive_simpson
from ._validate import (
    as_vector_or_scalar,
    quantity,
    subtract_values,
)


def constant(force, elapsed_time):
    """Return impulse ``J = F delta_t`` for a constant scalar/vector force.

    The elapsed time may be zero, in which case the impulse is zero; negative
    durations are rejected.
    """
    f = as_vector_or_scalar(force, "force", "N")
    dt = quantity(elapsed_time, "s", "elapsed_time", nonnegative=True)
    if isinstance(f, tuple):
        return tuple((component * dt).to("N*s") for component in f)
    return (f * dt).to("N*s")


def _force_value(force, time):
    try:
        value = force(time)
    except Exception as exc:
        raise PhyscriptsError("force(t) must be callable with a time Quantity") from exc
    return quantity(value, "N", "force(t)")


def variable(force, initial_time, final_time):
    """Integrate a time-dependent scalar force over a time interval.

    ``force`` may be a callable receiving a time Quantity and returning a force
    Quantity, or a constant force. The callable form uses adaptive Simpson
    integration in seconds and newtons. Reversed intervals are rejected.
    """
    start = quantity(initial_time, "s", "initial_time", nonnegative=True)
    end = quantity(final_time, "s", "final_time", nonnegative=True)
    if end.magnitude < start.magnitude:
        raise PhyscriptsError("final_time must not be earlier than initial_time")
    if end == start:
        return Q_(0.0, "N*s")
    if not callable(force):
        return constant(force, end - start)

    a = start.to("s").magnitude
    b = end.to("s").magnitude

    def integrand(time_seconds):
        return _force_value(force, Q_(time_seconds, "s")).magnitude

    result = adaptive_simpson(integrand, a, b)
    return Q_(result, "N*s")


def from_change(initial_momentum, final_momentum):
    """Return impulse from ``J = p_final - p_initial``.

    Scalar and component-vector momenta are supported.
    """
    initial = as_vector_or_scalar(initial_momentum, "initial_momentum", "kg*m/s")
    final = as_vector_or_scalar(final_momentum, "final_momentum", "kg*m/s")
    delta = subtract_values(final, initial, "momentum change")
    if isinstance(delta, tuple):
        return tuple(component.to("N*s") for component in delta)
    return delta.to("N*s")


def average_force(impulse, elapsed_time):
    """Return average force ``F_avg = J / delta_t`` for a positive interval."""
    j = as_vector_or_scalar(impulse, "impulse", "N*s")
    dt = quantity(elapsed_time, "s", "elapsed_time", positive=True)
    if isinstance(j, tuple):
        return tuple((component / dt).to("N") for component in j)
    return (j / dt).to("N")


def average_force_from_change(mass, initial_velocity, final_velocity, elapsed_time):
    """Return average force from a mass and its initial/final velocities."""
    dt = quantity(elapsed_time, "s", "elapsed_time", positive=True)
    delta_p = momentum_module.change(mass, initial_velocity, final_velocity)
    if isinstance(delta_p, tuple):
        return tuple((component / dt).to("N") for component in delta_p)
    return (delta_p / dt).to("N")


__all__ = [
    "constant",
    "variable",
    "from_change",
    "average_force",
    "average_force_from_change",
]
