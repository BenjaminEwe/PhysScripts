r"""Rotational work, energy, and power (OpenStax vol. 1, ch. 10.8)."""

from . import inertia
from ._validate import angle, angular_velocity, moment_of_inertia, positive_time, quantity


def work(constant_torque, angular_displacement_value):
    r"""Return work $W=\tau\Delta\theta$ for a constant torque."""
    tau = quantity(constant_torque, "newton*meter", "constant_torque")
    theta = angle(angular_displacement_value, "angular_displacement")
    return (tau * theta).to("joule")


def work_from_energy(inertia_value, initial_angular_velocity, final_angular_velocity):
    r"""Return rotational work from $\Delta K=K_f-K_i$."""
    I = moment_of_inertia(inertia_value)
    initial = angular_velocity(initial_angular_velocity, "initial_angular_velocity")
    final = angular_velocity(final_angular_velocity, "final_angular_velocity")
    final_energy = inertia.rotational_kinetic_energy(I, final)
    initial_energy = inertia.rotational_kinetic_energy(I, initial)
    return (final_energy - initial_energy).to("joule")


def power(torque, angular_velocity_value):
    r"""Return instantaneous rotational power $P=\tau\omega$."""
    tau = quantity(torque, "newton*meter", "torque")
    omega = angular_velocity(angular_velocity_value)
    return (tau * omega).to("watt")


def average_power(work_value, elapsed_time):
    r"""Return average power $P=W/\Delta t$ over a positive interval."""
    W = quantity(work_value, "joule", "work")
    dt = positive_time(elapsed_time)
    return (W / dt).to("watt")


__all__ = ["work", "work_from_energy", "power", "average_power"]
