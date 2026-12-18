"""The work-energy theorem (OpenStax University Physics vol. 1, ch. 7.3)."""

from ..errors import UnreachableError
from . import energy
from ._validate import quantity


def net_work(mass, initial_speed, final_speed):
    """Return the change in kinetic energy, $W_{net}=K_f-K_i$."""
    return (
        energy.kinetic(mass, final_speed) - energy.kinetic(mass, initial_speed)
    ).to("J")


def final_speed(mass, initial_speed, net_work):
    """Return the final speed from $W_{net}=\\Delta K$.

    Raises :class:`~physcripts.errors.UnreachableError` when the supplied net
    work would require a negative squared speed.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    v0 = quantity(initial_speed, "m/s", "initial_speed", nonnegative=True)
    work = quantity(net_work, "J", "net_work")
    speed_squared = (v0**2 + 2 * work / m).to("m**2/s**2")
    if speed_squared.magnitude < 0:
        raise UnreachableError(
            f"net work {work:~P} cannot produce a final speed for "
            f"mass {m:~P} and initial speed {v0:~P}"
        )
    return speed_squared**0.5


def average_stopping_force(mass, initial_speed, stopping_distance):
    """Magnitude of the average force that brings a body to rest.

    The body starts at ``initial_speed`` and stops over ``stopping_distance``;
    the result is $mv_0^2/(2d)$.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    v0 = quantity(initial_speed, "m/s", "initial_speed", nonnegative=True)
    distance = quantity(stopping_distance, "m", "stopping_distance", positive=True)
    return (0.5 * m * v0**2 / distance).to("N")
