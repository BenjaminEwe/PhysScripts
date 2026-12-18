"""Rocket propulsion and the rocket equation (OpenStax vol. 1, ch. 9.7)."""

import math

from ..errors import PhyscriptsError, UnreachableError
from ..units import Q_
from ._validate import quantity


def _mass_pair(initial_mass, final_mass):
    initial = quantity(initial_mass, "kg", "initial_mass", positive=True)
    final = quantity(final_mass, "kg", "final_mass", positive=True)
    if final.magnitude > initial.magnitude:
        raise PhyscriptsError("final_mass cannot exceed initial_mass")
    return initial, final


def thrust(mass_flow_rate, exhaust_speed):
    """Return thrust ``F = |dm/dt| u`` from exhaust mass flow and speed.

    ``mass_flow_rate`` is the nonnegative magnitude of fuel mass ejected per
    unit time, and ``exhaust_speed`` is its nonnegative speed relative to the
    rocket.
    """
    flow = quantity(mass_flow_rate, "kg/s", "mass_flow_rate", nonnegative=True)
    exhaust = quantity(exhaust_speed, "m/s", "exhaust_speed", nonnegative=True)
    return (flow * exhaust).to("N")


def delta_v(initial_mass, final_mass, exhaust_speed):
    """Return gravity-free rocket velocity change from the rocket equation.

    ``delta_v = exhaust_speed * ln(initial_mass / final_mass)``. The exhaust
    speed is relative to the rocket and the result is signed along the
    rocket's direction of motion.
    """
    initial, final = _mass_pair(initial_mass, final_mass)
    exhaust = quantity(exhaust_speed, "m/s", "exhaust_speed", nonnegative=True)
    ratio = (initial / final).magnitude
    return Q_(exhaust.magnitude * math.log(ratio), "m/s")


def delta_v_with_gravity(
    initial_mass,
    final_mass,
    exhaust_speed,
    burn_time,
    gravitational_acceleration=Q_(9.81, "m/s**2"),
):
    """Return rocket delta-v during a vertical burn with constant gravity.

    The result is ``u ln(m0/mf) - g t_burn``. ``gravitational_acceleration``
    is a nonnegative magnitude; a negative net result means gravity prevented
    the rocket from gaining upward speed during the burn.
    """
    burn = quantity(burn_time, "s", "burn_time", positive=True)
    g = quantity(
        gravitational_acceleration, "m/s**2", "gravitational_acceleration", nonnegative=True
    )
    ideal = delta_v(initial_mass, final_mass, exhaust_speed)
    return (ideal - g * burn).to("m/s")


def acceleration(
    initial_mass,
    mass_flow_rate,
    exhaust_speed,
    t,
    burn_time,
):
    """Return thrust acceleration at time ``t`` during or after a burn.

    While the engine is on, instantaneous mass is ``m0 - |dm/dt| t`` and
    acceleration is ``thrust / mass``. After ``burn_time`` the acceleration is
    zero. A burn that exhausts the entire rocket mass raises
    :class:`~physcripts.errors.UnreachableError`.
    """
    initial = quantity(initial_mass, "kg", "initial_mass", positive=True)
    flow = quantity(mass_flow_rate, "kg/s", "mass_flow_rate", nonnegative=True)
    # Validate the exhaust speed even though thrust() performs the same check.
    quantity(exhaust_speed, "m/s", "exhaust_speed", nonnegative=True)
    time = quantity(t, "s", "t", nonnegative=True)
    burn = quantity(burn_time, "s", "burn_time", positive=True)
    if time.magnitude > burn.magnitude:
        return Q_(0.0, "m/s**2")
    remaining = initial - flow * time
    if remaining.magnitude <= 0:
        raise UnreachableError("rocket has no mass remaining at the requested time")
    force = thrust(flow, exhaust_speed)
    return (force / remaining).to("m/s**2")


__all__ = ["thrust", "delta_v", "delta_v_with_gravity", "acceleration"]
