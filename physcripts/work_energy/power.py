"""Average and instantaneous power (OpenStax University Physics vol. 1, ch. 7.4)."""

from ..errors import PhyscriptsError
from ..kinematics_2d.vectors import check_same_length
from ._validate import quantity


def average(work, elapsed_time):
    """Return average power $P_{avg}=W/\\Delta t$."""
    w = quantity(work, "J", "work")
    elapsed = quantity(elapsed_time, "s", "elapsed_time", positive=True)
    return (w / elapsed).to("W")


def work(power, elapsed_time):
    """Return work done at constant ``power`` over ``elapsed_time``."""
    p = quantity(power, "W", "power")
    elapsed = quantity(elapsed_time, "s", "elapsed_time", positive=True)
    return (p * elapsed).to("J")


def instantaneous(force, velocity):
    """Return instantaneous power $P=F\\cdot v$.

    Scalar inputs are signed one-dimensional components. Two- or three-
    component vectors are also accepted and combined by a dot product.
    """
    force_vector = isinstance(force, (tuple, list))
    velocity_vector = isinstance(velocity, (tuple, list))
    if force_vector or velocity_vector:
        if not (force_vector and velocity_vector):
            raise PhyscriptsError("force and velocity must both be vectors or both be scalars")
        try:
            f, v = check_same_length(force, velocity)
        except PhyscriptsError:
            raise
        except Exception as exc:
            raise PhyscriptsError("force and velocity must be component vectors") from exc
        total = f[0] * v[0]
        for f_component, v_component in zip(f[1:], v[1:]):
            total = total + f_component * v_component
        try:
            return total.to("W")
        except Exception as exc:
            raise PhyscriptsError("force and velocity components have incompatible units") from exc
    f = quantity(force, "N", "force")
    v = quantity(velocity, "m/s", "velocity")
    return (f * v).to("W")
