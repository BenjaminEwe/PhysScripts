"""Shared pytest fixtures and pytest-bdd step definitions.

The step definitions map the Gherkin vocabulary used by the ``Tests/`` feature
files onto the ``physcripts`` API. Every ``When`` step catches
:class:`PhyscriptsError` into the context so that "Then an error is raised"
steps can assert on it.
"""


import functools
import re

import pytest
import sympy as sp
from pytest_bdd import given, parsers, then, when

from physcripts import (
    InconsistentDataError,
    InsufficientDataError,
    Measurement,
    PhyscriptsError,
    Q_,
    q,
)
from physcripts.angular_momentum import conservation as am_conservation
from physcripts.angular_momentum import momentum as am_momentum
from physcripts.angular_momentum import precession as am_precession
from physcripts.angular_momentum import rolling as am_rolling
from physcripts.gravitation import energy, kepler, newton, orbits, surface, tidal
from physcripts.kinematics_1d import (
    average,
    displacement,
    freefall,
    instantaneous,
    integration,
    relative,
    suvat,
)
from physcripts.kinematics_2d import (
    acceleration as k2d_acceleration,
    circular as k2d_circular,
    displacement as k2d_displacement,
    projectile as k2d_projectile,
    relative as k2d_relative,
    vectors as k2d_vectors,
)
from physcripts.newtons_laws import (
    forces as nl_forces,
    incline as nl_incline,
    second_law as nl_second_law,
    spring as nl_spring,
    tension as nl_tension,
    third_law as nl_third_law,
    weight as nl_weight,
)
from physcripts.newton_applications import (
    connected as na_connected,
    centripetal as na_centripetal,
    drag as na_drag,
    friction as na_friction,
)
from physcripts.oscillations import damped, forced, pendulums
from physcripts.oscillations import energy as oscillation_energy
from physcripts.oscillations import shm as oscillation_shm
from physcripts.temperature_heat import expansion, heat, phase_change, temperature, transfer
from physcripts.kinetic_theory import (
    equipartition,
    ideal_gas,
    maxwell_boltzmann,
    molecular_mass,
    molecular_motion,
)
from physcripts.first_law import first_law as fl_first_law
from physcripts.first_law import processes as fl_processes
from physcripts.first_law import work as fl_work
from physcripts.second_law import carnot as sl_carnot
from physcripts.second_law import engines as sl_engines
from physcripts.second_law import entropy as sl_entropy
from physcripts.electrostatics import charge_distribution as es_charge_distribution
from physcripts.electrostatics import coulomb as es_coulomb
from physcripts.electrostatics import field as es_field
from physcripts.electric_potential import conductors as ep_conductors
from physcripts.electric_potential import field_from_potential as ep_field_from_potential
from physcripts.electric_potential import potential as ep_potential
from physcripts.electric_potential import potential_energy as ep_potential_energy
from physcripts.current_resistance import current as cr_current
from physcripts.current_resistance import ohms_law as cr_ohms_law
from physcripts.current_resistance import power as cr_power
from physcripts.current_resistance import resistance as cr_resistance
from physcripts.direct_current import emf as dc_emf
from physcripts.magnetic_forces import current_force as mf_current_force
from physcripts.magnetic_forces import current_loop as mf_current_loop
from physcripts.magnetic_forces import hall_effect as mf_hall_effect
from physcripts.magnetic_forces import lorentz_force as mf_lorentz
from physcripts.magnetic_sources import ampere_law as ms_ampere_law
from physcripts.magnetic_sources import current_loop as ms_current_loop
from physcripts.magnetic_sources import straight_wire as ms_straight_wire
from physcripts.electromagnetic_induction import faraday as ei_faraday
from physcripts.electromagnetic_induction import induced_field as ei_induced_field
from physcripts.electromagnetic_induction import motional as ei_motional
from physcripts.work_energy import energy as we_energy
from physcripts.work_energy import power as we_power
from physcripts.work_energy import theorem as we_theorem
from physcripts.work_energy import work as we_work
from physcripts.linear_momentum import center_of_mass as lm_center_of_mass
from physcripts.linear_momentum import collisions as lm_collisions
from physcripts.linear_momentum import impulse as lm_impulse
from physcripts.linear_momentum import momentum as lm_momentum
from physcripts.linear_momentum import rocket as lm_rocket
from physcripts.rotation import constant_acceleration as rot_constant_acceleration
from physcripts.rotation import dynamics as rot_dynamics
from physcripts.rotation import inertia as rot_inertia
from physcripts.rotation import rotational_variables as rot_variables
from physcripts.rotation import torque as rot_torque
from physcripts.rotation import translational as rot_translational
from physcripts.rotation import work_power as rot_work_power
from physcripts.flywheels import ring as fw_ring

SUVAT_KEYS = ("x0", "x", "v0", "v", "a", "t")
ROTATION_KEYS = ("theta0", "theta", "omega0", "omega", "alpha", "t")


class Ctx:
    def __init__(self):
        self.vars = {}
        self.result = None
        self.solutions = None
        self.error = None


@pytest.fixture
def ctx():
    return Ctx()


def catch(fn):
    @functools.wraps(fn)
    def wrapper(ctx, *args, **kwargs):
        try:
            return fn(ctx, *args, **kwargs)
        except PhyscriptsError as exc:
            ctx.error = exc

    return wrapper


# ---------------------------------------------------------------- parsing ---

def parse_value(text):
    """Parse '10.00 ± 0.10 m' (or '10.00 +/- 0.10 m') into a Measurement,
    '[...]' into a list of Quantities, '(x, y)' into a tuple of Quantities
    (a vector), and anything else into a Quantity."""
    text = text.strip()
    if text.startswith("["):
        body = text.strip("[]").strip()
        if not body:
            return []
        return [
            None if part.strip().lower() in {"unknown", "none"} else q(part.strip())
            for part in body.split(",")
        ]
    if text.startswith("("):
        return tuple(q(part.strip()) for part in text.strip("()").split(","))
    if "±" in text or "+/-" in text or "-/+" in text:
        return Measurement(text)
    return q(text)


_TUPLE_RE = re.compile(r"\(([^)]*)\)")


def parse_tuples(text, n):
    items = []
    for raw in _TUPLE_RE.findall(text):
        parts = [p.strip() for p in raw.split(",")]
        if len(parts) != n:
            raise ValueError(f"expected {n} entries per tuple, got {raw!r}")
        items.append(tuple(q(p) for p in parts))
    return items


def fn_from_expression(expr_with_unit):
    """Deprecated shim: see physcripts.kinematics_1d.instantaneous.from_expression."""
    return instantaneous.from_expression(expr_with_unit)


# ------------------------------------------------------------------ Given ---

@given(parsers.re(r"^(?P<name>[A-Za-z_][A-Za-z0-9_]*) = (?P<value>.+)$"))
def set_variable(ctx, name, value):
    ctx.vars[name] = parse_value(value)


@given(parsers.re(r"^the forces (?P<items>.+)$"))
def set_forces(ctx, items):
    """A list of force vectors, e.g. ``the forces [(30.0, 0.0) N, (0, 40) N]``
    (a bare ``[]`` is an empty list)."""
    ctx.vars["forces"] = [
        tuple(q(p.strip()) for p in raw.split(","))
        for raw in _TUPLE_RE.findall(items)
    ]


@given(parsers.re(r"^(?P<fname>[xyva])\(t\) = (?P<expr>.+)$"))
def set_function(ctx, fname, expr):
    ctx.vars[f"{fname}_fn"] = fn_from_expression(expr)


@given(parsers.re(r"^(?P<fname>v[xyz])\(t\) = (?P<expr>.+)$"))
def set_velocity_component_function(ctx, fname, expr):
    ctx.vars[f"{fname}_fn"] = fn_from_expression(expr)


@given(parsers.re(r"^force\(x\) = (?P<expr>.+)$"))
def set_position_force_function(ctx, expr):
    """Define F(x) with x expressed numerically in metres.

    The trailing unit is the force unit, matching the existing x(t)/v(t)
    expression syntax used by the other feature specifications.
    """
    expr_text, unit_text = expr.rsplit(" ", 1)
    x = sp.Symbol("x")
    expression = sp.sympify(expr_text.replace("^", "**"))
    evaluate = sp.lambdify(x, expression, "math")

    def force(position):
        return Q_(evaluate(q(position).to("m").magnitude), unit_text)

    ctx.vars["force_fn"] = force


@given(parsers.re(r"^force\(t\) = (?P<expr>.+)$"))
def set_time_force_function(ctx, expr):
    """Define F(t) with t expressed numerically in seconds."""
    expr_text, unit_text = expr.rsplit(" ", 1)
    t = sp.Symbol("t")
    expression = sp.sympify(expr_text.replace("^", "**"))
    evaluate = sp.lambdify(t, expression, "math")

    def force(time):
        return Q_(evaluate(q(time).to("s").magnitude), unit_text)

    ctx.vars["force_fn"] = force


@given(parsers.re(r"^the initial velocity vectors (?P<items>.+)$"))
def set_initial_velocity_vectors(ctx, items):
    ctx.vars["initial_velocities"] = parse_tuples(items, 2)


@given(parsers.re(r"^the position vectors (?P<items>.+)$"))
def set_position_vectors(ctx, items):
    ctx.vars["positions"] = parse_tuples(items, 2)


@given(parsers.re(r"^the linear momentum vectors (?P<items>.+)$"))
def set_linear_momentum_vectors(ctx, items):
    ctx.vars["linear_momenta"] = parse_tuples(items, 2)


@given(parsers.re(r"^the acceleration segments (?P<items>.+)$"))
def set_acceleration_segments(ctx, items):
    ctx.vars["segments"] = parse_tuples(items, 3)


@given(parsers.re(r"^the velocity samples (?P<items>.+)$"))
def set_velocity_samples(ctx, items):
    pairs = parse_tuples(items, 2)
    ctx.vars["sample_times"] = [p[0] for p in pairs]
    ctx.vars["sample_values"] = [p[1] for p in pairs]


# ------------------------------------------------------------------- When ---

@when(parsers.re(r"^the displacement and the distance traveled are computed$"))
@catch
def compute_displacement(ctx):
    legs = ctx.vars["displacement_legs"]
    ctx.result = {
        "disp": displacement.total(legs),
        "mag": displacement.magnitude(legs),
        "dist": displacement.distance(legs),
    }


@when(parsers.re(r"^the average velocity over the interval is computed$"))
@catch
def compute_average_velocity(ctx):
    v = average.velocity(
        ctx.vars["x1"], ctx.vars["x2"], ctx.vars["t1"], ctx.vars["t2"]
    )
    speed = abs(ctx.vars["x2"] - ctx.vars["x1"]) / (ctx.vars["t2"] - ctx.vars["t1"])
    ctx.result = {"v": v, "speed": speed}
    ctx.mean_endpoints = None


@when(parsers.re(
    r"^the average velocity of the two objects is computed with uncertainty propagation$"
))
@catch
def compute_average_velocity_uncertainty(ctx):
    m1 = ctx.vars["L"] / ctx.vars["t1"]
    m2 = ctx.vars["L"] / ctx.vars["t2"]
    ctx.result = m1.mean(m2)


@when(parsers.re(r"^the average velocity is computed from the constant-acceleration motion$"))
@catch
def compute_average_velocity_constant(ctx):
    sol = suvat.solve(**_suvat_kwargs(ctx))
    ctx.result = sol.displacement / sol.t
    ctx.mean_endpoints = (sol.v0 + sol.v) / 2


@when(parsers.re(r"^the average velocity over t = (?P<t1>.+?) to t = (?P<t2>.+?) is computed$"))
@catch
def compute_average_velocity_function(ctx, t1, t2):
    f = ctx.vars["x_fn"]
    t1_q, t2_q = q(t1), q(t2)
    ctx.result = (f(t2_q) - f(t1_q)) / (t2_q - t1_q)


@when(parsers.re(r"^the speed is computed$"))
@catch
def compute_speed(ctx):
    ctx.result = instantaneous.speed(ctx.vars["v"])


@when(parsers.re(r"^the instantaneous velocity at t = (?P<t>.+) is computed$"))
@catch
def compute_instantaneous_velocity(ctx, t):
    ctx.result = instantaneous.velocity(ctx.vars["x_fn"], q(t))


@when(parsers.re(r"^the average acceleration over the interval is computed$"))
@catch
def compute_average_acceleration(ctx):
    dt = ctx.vars["t2"] - ctx.vars["t1"]
    if dt.magnitude <= 0:
        from physcripts import ZeroIntervalError

        raise ZeroIntervalError(f"elapsed time must be positive, got {dt:~P}")
    ctx.result = (ctx.vars["v2"] - ctx.vars["v1"]) / dt


@when(parsers.re(r"^the instantaneous acceleration at t = (?P<t>.+) is computed$"))
@catch
def compute_instantaneous_acceleration(ctx, t):
    ctx.result = instantaneous.acceleration(ctx.vars["v_fn"], q(t))


def _suvat_kwargs(ctx):
    return {k: ctx.vars[k] for k in SUVAT_KEYS if k in ctx.vars}


def _store_solution(ctx, sol):
    ctx.result = sol
    ctx.solutions = sol if isinstance(sol, list) else [sol]


@when(parsers.re(r"^the (?:motion|fall) is solved$"))
@catch
def solve_motion(ctx):
    _store_solution(ctx, suvat.solve(**_suvat_kwargs(ctx)))


@when(parsers.re(r"^all roots of the (?:motion|fall) are (?:solved|computed)$"))
@catch
def solve_motion_all_roots(ctx):
    if "h" in ctx.vars:  # free-fall variant
        ctx.result = freefall.time_to_ground(
            ctx.vars["h"],
            ctx.vars.get("v0", Q_(0, "m/s")),
            ctx.vars.get("g", freefall.DEFAULT_G),
            all_roots=True,
        )
        ctx.solutions = None
        return
    _store_solution(ctx, suvat.solve(all_roots=True, **_suvat_kwargs(ctx)))


@when(parsers.re(r"^the acceleration is computed from Newton's second law$"))
@catch
def compute_newton(ctx):
    ctx.vars["a"] = ctx.vars["F"] / ctx.vars["m"]


@when(parsers.re(r"^the motion is integrated and evaluated at t = (?P<t>.+)$"))
@catch
def integrate_motion(ctx, t):
    t_q = q(t)
    if "segments" in ctx.vars:
        motion = integration.from_acceleration(
            ctx.vars["segments"],
            v0=ctx.vars.get("v0"),
            x0=ctx.vars.get("x0", Q_(0, "m")),
        )
    elif "a" in ctx.vars:
        motion = integration.from_acceleration(
            ctx.vars["a"], ctx.vars.get("v0"), ctx.vars.get("x0", Q_(0, "m"))
        )
    else:
        raise InsufficientDataError("no acceleration was supplied")
    ctx.v_t = motion.velocity_at(t_q)
    ctx.x_t = motion.position_at(t_q)


@when(parsers.re(
    r"^the position at t = (?P<t>.+) is computed by integrating the velocity samples$"
))
@catch
def integrate_velocity_samples(ctx, t):
    pos = integration.from_samples(
        ctx.vars["sample_times"],
        ctx.vars["sample_values"],
        ctx.vars.get("x0", Q_(0, "m")),
    )
    ctx.x_t = pos(q(t))
    ctx.disp_interval = ctx.x_t - Q_(ctx.vars.get("x0", Q_(0, "m")))


@when(parsers.re(
    r"^the velocity at t = (?P<t>.+) is computed by integrating the acceleration segments$"
))
@catch
def integrate_acceleration_segments_backwards(ctx, t):
    motion = integration.from_acceleration(
        ctx.vars["segments"],
        t_ref=ctx.vars["t_ref"],
        v_ref=ctx.vars["v_ref"],
    )
    ctx.v_t = motion.velocity_at(q(t))


@when(parsers.re(r"^the time to reach the ground is computed$"))
@catch
def compute_time_to_ground(ctx):
    ctx.result = freefall.time_to_ground(
        ctx.vars["h"],
        ctx.vars.get("v0", Q_(0, "m/s")),
        ctx.vars.get("g", freefall.DEFAULT_G),
    )


@when(parsers.re(r"^the time to reach the height is computed$"))
@catch
def compute_time_to_height(ctx):
    ctx.result = freefall.time_to_height(
        ctx.vars["v0"], ctx.vars["y_target"], ctx.vars.get("g", freefall.DEFAULT_G)
    )


@when(parsers.re(r"^the meeting point of the two balls is computed$"))
@catch
def compute_meeting(ctx):
    ctx.result = freefall.meeting(
        ctx.vars["v0"], ctx.vars["y_drop"], ctx.vars.get("g", freefall.DEFAULT_G)
    )


@when(parsers.re(r"^the apex of the trajectory is computed$"))
@catch
def compute_apex(ctx):
    ctx.result = freefall.apex(
        ctx.vars["v0"], ctx.vars.get("g", freefall.DEFAULT_G)
    )


@when(parsers.re(r"^the local gravitational acceleration is inferred$"))
@catch
def compute_local_g(ctx):
    ctx.result = freefall.local_g(ctx.vars["h"], ctx.vars["t_fall"])


@when(parsers.re(r"^the boat's speed relative to the water is computed$"))
@catch
def compute_boat(ctx):
    ctx.result = relative.boat(
        ctx.vars["v_current"], ctx.vars["t_downstream"], ctx.vars["t_upstream"]
    )


# ------------------------------------------------- ch. 13 gravitation ---

@when(parsers.re(r"^the gravitational force between the two masses is computed$"))
@catch
def compute_gravitational_force(ctx):
    ctx.result = newton.force(ctx.vars["m1"], ctx.vars["m2"], ctx.vars["r"])


@when(parsers.re(r"^the separation of the two masses is computed$"))
@catch
def compute_separation(ctx):
    ctx.result = newton.separation(ctx.vars["m1"], ctx.vars["m2"], ctx.vars["F"])


@when(parsers.re(r"^the gravitational field strength is computed$"))
@catch
def compute_field(ctx):
    ctx.result = newton.field(ctx.vars["M"], ctx.vars["r"])


@when(parsers.re(r"^the surface gravity is computed$"))
@catch
def compute_surface_g(ctx):
    ctx.result = surface.surface_g(ctx.vars["M"], ctx.vars["R"])


@when(parsers.re(r"^the planet radius is inferred from the drop test$"))
@catch
def compute_radius_from_drop_test(ctx):
    g_local = freefall.local_g(ctx.vars["h"], ctx.vars["t_fall"])
    ctx.g_inferred = g_local
    ctx.result = surface.radius_from_g(ctx.vars["M"], g_local)


@when(parsers.re(r"^the surface gravity at altitude is computed$"))
@catch
def compute_g_at_altitude(ctx):
    ctx.result = surface.g_at_altitude(ctx.vars["M"], ctx.vars["R"], ctx.vars["h"])


@when(parsers.re(r"^the altitude where gravity drops to the target is computed$"))
@catch
def compute_altitude_for_g(ctx):
    ctx.result = surface.altitude_for_g(ctx.vars["M"], ctx.vars["R"], ctx.vars["g_target"])


@when(parsers.re(r"^the mean density is computed$"))
@catch
def compute_density(ctx):
    ctx.result = surface.density_from_g(ctx.vars["g"], ctx.vars["R"])


@when(parsers.re(r"^the gravitational potential energy is computed$"))
@catch
def compute_potential_energy(ctx):
    ctx.result = energy.potential_energy(ctx.vars["m1"], ctx.vars["m2"], ctx.vars["r"])


@when(parsers.re(r"^the change in gravitational potential energy is computed$"))
@catch
def compute_potential_energy_change(ctx):
    ctx.result = energy.change(
        ctx.vars["m1"], ctx.vars["m2"], ctx.vars["r_start"], ctx.vars["r_end"]
    )


@when(parsers.re(r"^the escape speed is computed$"))
@catch
def compute_escape_speed(ctx):
    ctx.result = energy.escape_velocity(ctx.vars["M"], ctx.vars["R"])


@when(parsers.re(r"^the escape speed from the surface gravity is computed$"))
@catch
def compute_escape_speed_from_g(ctx):
    ctx.result = energy.escape_velocity_from_g(ctx.vars["g"], ctx.vars["R"])


@when(parsers.re(r"^the speed from energy conservation is computed$"))
@catch
def compute_speed_from_conservation(ctx):
    ctx.result = energy.speed_from_conservation(
        ctx.vars["M"],
        ctx.vars["r_start"],
        ctx.vars["v_start"],
        ctx.vars["r_end"],
    )


@when(parsers.re(r"^the circular orbit speed is computed$"))
@catch
def compute_circular_speed(ctx):
    ctx.result = orbits.circular_speed(ctx.vars["M"], ctx.vars["r"])


@when(parsers.re(r"^the circular orbit period is computed$"))
@catch
def compute_circular_period(ctx):
    ctx.result = orbits.circular_period(ctx.vars["M"], ctx.vars["r"])


@when(parsers.re(r"^the orbit altitude from the period is computed$"))
@catch
def compute_orbit_altitude(ctx):
    ctx.radius = orbits.radius_from_period(ctx.vars["M"], ctx.vars["T"])
    ctx.result = orbits.altitude_from_period(ctx.vars["M"], ctx.vars["R"], ctx.vars["T"])


@when(parsers.re(r"^the orbital energies are computed$"))
@catch
def compute_orbital_energies(ctx):
    ctx.result = {
        "K": orbits.kinetic_energy(ctx.vars["m"], ctx.vars["M"], ctx.vars["r"]),
        "U": orbits.potential_energy(ctx.vars["m"], ctx.vars["M"], ctx.vars["r"]),
        "E": orbits.total_energy(ctx.vars["m"], ctx.vars["M"], ctx.vars["r"]),
    }


@when(parsers.re(r"^the semi-major axis is computed$"))
@catch
def compute_semi_major_axis(ctx):
    ctx.result = kepler.semi_major_axis(
        ctx.vars["M"], ctx.vars["T"], orbiting_mass=ctx.vars.get("m")
    )


@when(parsers.re(r"^the orbital period from the semi-major axis is computed$"))
@catch
def compute_period_from_semi_major(ctx):
    ctx.result = kepler.period(ctx.vars["M"], ctx.vars["a"])


@when(parsers.re(r"^the vis-viva speed is computed$"))
@catch
def compute_vis_viva(ctx):
    ctx.result = kepler.vis_viva_speed(ctx.vars["M"], ctx.vars["r"], ctx.vars["a"])


@when(parsers.re(r"^the areal velocity is computed$"))
@catch
def compute_areal_velocity(ctx):
    ctx.result = kepler.areal_velocity(ctx.vars["r"], ctx.vars["v_perp"])


@when(parsers.re(r"^the tidal acceleration is computed$"))
@catch
def compute_tidal_acceleration(ctx):
    ctx.result = tidal.tidal_acceleration(ctx.vars["M"], ctx.vars["d"], ctx.vars["R"])


@when(parsers.re(r"^the Roche limit is computed$"))
@catch
def compute_roche_limit(ctx):
    ctx.result = tidal.roche_limit(
        ctx.vars["R"], ctx.vars["rho_planet"], ctx.vars["rho_satellite"]
    )


# ------------------------------------------------- ch. 15 oscillations ---

@when(parsers.re(r"^the angular frequency is computed$"))
@catch
def compute_angular_frequency(ctx):
    ctx.result = oscillation_shm.angular_frequency(
        ctx.vars["spring_constant"], ctx.vars["mass"]
    )


@when(parsers.re(r"^the period is computed$"))
@catch
def compute_period(ctx):
    ctx.result = oscillation_shm.period(ctx.vars["mass"], ctx.vars["spring_constant"])


@when(parsers.re(r"^the frequency is computed$"))
@catch
def compute_frequency(ctx):
    ctx.result = oscillation_shm.frequency(ctx.vars["mass"], ctx.vars["spring_constant"])


@when(parsers.re(r"^the period from the angular frequency is computed$"))
@catch
def compute_period_from_omega(ctx):
    ctx.result = oscillation_shm.period_from_angular_frequency(ctx.vars["omega"])


@when(parsers.re(r"^the phase constants consistent with the initial position are computed$"))
@catch
def compute_phase_constants(ctx):
    ctx.result = oscillation_shm.phase_constant(ctx.vars["amplitude"], ctx.vars["x0"])


@when(parsers.re(r"^the phase constant is computed$"))
@catch
def compute_phase_constant(ctx):
    ctx.result = oscillation_shm.phase_constant(
        ctx.vars["amplitude"], ctx.vars["x0"], ctx.vars["v0"]
    )


@when(parsers.re(r"^the SHM state at t = (?P<t>.+) is computed$"))
@catch
def compute_shm_state(ctx, t):
    ctx.result = oscillation_shm.evaluate(
        ctx.vars["amplitude"],
        ctx.vars["omega"],
        ctx.vars["phi"],
        q(t),
    )


@when(parsers.re(r"^the maximum speed is computed$"))
@catch
def compute_max_speed(ctx):
    ctx.result = oscillation_shm.max_speed(ctx.vars["amplitude"], ctx.vars["omega"])


@when(parsers.re(r"^the total energy is computed$"))
@catch
def compute_total_energy(ctx):
    ctx.result = oscillation_energy.total_energy(
        ctx.vars["spring_constant"], ctx.vars["amplitude"]
    )


@when(parsers.re(r"^the potential energy is computed$"))
@catch
def compute_potential_energy_shm(ctx):
    ctx.result = oscillation_energy.potential_energy(
        ctx.vars["spring_constant"], ctx.vars["displacement"]
    )


@when(parsers.re(r"^the kinetic energy is computed$"))
@catch
def compute_kinetic_energy_shm(ctx):
    ctx.result = oscillation_energy.kinetic_energy(
        ctx.vars["mass"],
        ctx.vars["spring_constant"],
        ctx.vars["amplitude"],
        ctx.vars["displacement"],
    )


@when(parsers.re(r"^the speed at the displacement is computed$"))
@catch
def compute_speed_at_displacement(ctx):
    ctx.result = oscillation_energy.speed(
        ctx.vars["mass"],
        ctx.vars["spring_constant"],
        ctx.vars["amplitude"],
        ctx.vars["displacement"],
    )


@when(parsers.re(r"^the simple pendulum period is computed$"))
@catch
def compute_simple_pendulum_period(ctx):
    ctx.result = pendulums.simple_period(
        ctx.vars["length"], gravitational_acceleration=ctx.vars.get("g")
    )


@when(parsers.re(r"^the pendulum length is computed$"))
@catch
def compute_pendulum_length(ctx):
    ctx.result = pendulums.simple_length(ctx.vars["period"], ctx.vars.get("g"))


@when(parsers.re(r"^the physical pendulum period is computed$"))
@catch
def compute_physical_pendulum_period(ctx):
    ctx.result = pendulums.physical_period(
        ctx.vars["moment_of_inertia"],
        ctx.vars["mass"],
        ctx.vars["distance_to_pivot"],
        gravitational_acceleration=ctx.vars.get("g"),
    )


@when(parsers.re(r"^the torsional pendulum period is computed$"))
@catch
def compute_torsional_period(ctx):
    ctx.result = pendulums.torsional_period(
        ctx.vars["moment_of_inertia"], ctx.vars["torsion_constant"]
    )


@when(parsers.re(r"^the damping regime is determined$"))
@catch
def compute_damping_regime(ctx):
    ctx.result = damped.regime(
        ctx.vars["mass"], ctx.vars["spring_constant"], ctx.vars["damping_coefficient"]
    )


@when(parsers.re(r"^the envelope time constant is computed$"))
@catch
def compute_time_constant(ctx):
    ctx.result = damped.envelope_time_constant(
        ctx.vars["mass"], ctx.vars["damping_coefficient"]
    )


@when(parsers.re(r"^the damped amplitude at t = (?P<t>.+) is computed$"))
@catch
def compute_damped_amplitude(ctx, t):
    ctx.result = damped.amplitude(
        ctx.vars["amplitude0"],
        ctx.vars["mass"],
        ctx.vars["damping_coefficient"],
        q(t),
    )


@when(parsers.re(r"^the amplitude half-life is computed$"))
@catch
def compute_half_life(ctx):
    ctx.result = damped.amplitude_half_life(
        ctx.vars["mass"], ctx.vars["damping_coefficient"]
    )


@when(parsers.re(r"^the damped angular frequency is computed$"))
@catch
def compute_damped_omega(ctx):
    ctx.result = damped.damped_angular_frequency(
        ctx.vars["mass"], ctx.vars["spring_constant"], ctx.vars["damping_coefficient"]
    )


@when(parsers.re(r"^the steady-state amplitude is computed$"))
@catch
def compute_steady_state_amplitude(ctx):
    ctx.result = forced.steady_state_amplitude(
        ctx.vars["force_amplitude"],
        ctx.vars["mass"],
        ctx.vars["spring_constant"],
        ctx.vars["damping_coefficient"],
        ctx.vars["driving_angular_frequency"],
    )


@when(parsers.re(r"^the resonant angular frequency is computed$"))
@catch
def compute_resonant_omega(ctx):
    ctx.result = forced.resonant_angular_frequency(
        ctx.vars["mass"], ctx.vars["spring_constant"], ctx.vars["damping_coefficient"]
    )


@when(parsers.re(r"^the amplitude at resonance is computed$"))
@catch
def compute_amplitude_at_resonance(ctx):
    ctx.result = forced.amplitude_at_resonance(
        ctx.vars["force_amplitude"],
        ctx.vars["mass"],
        ctx.vars["spring_constant"],
        ctx.vars["damping_coefficient"],
    )


# ------------------------------------- book 2, ch. 1 temperature and heat ---

@when("the temperature is converted to fahrenheit")
@catch
def convert_temperature_fahrenheit(ctx):
    ctx.result = temperature.state(ctx.vars["temperature"]).fahrenheit


@when("the temperature is converted to kelvin")
@catch
def convert_temperature_kelvin(ctx):
    ctx.result = temperature.state(ctx.vars["temperature"]).kelvin


@when("the temperature is converted to celsius")
@catch
def convert_temperature_celsius(ctx):
    ctx.result = temperature.state(ctx.vars["temperature"]).celsius


@when(parsers.re(r"^the temperature state is created from (?P<value>.+)$"))
@catch
def create_temperature_state(ctx, value):
    # Strip surrounding quotes from the Gherkin string literal
    cleaned = value.strip().strip('"').strip("'")
    ctx.result = temperature.state(cleaned)


@when(parsers.re(r"^the temperature state is accessed as (?P<scale>\w+)$"))
@catch
def access_temperature_state(ctx, scale):
    ctx.result = getattr(ctx.result, scale)


@when("the temperature difference is computed")
@catch
def compute_temperature_difference(ctx):
    ctx.result = temperature.difference(
        ctx.vars["final_temperature"], ctx.vars["initial_temperature"]
    )


@when("the linear expansion is computed")
@catch
def compute_linear_expansion(ctx):
    ctx.result = expansion.linear_change(
        ctx.vars["length"],
        ctx.vars["linear_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the final length is computed")
@catch
def compute_final_length(ctx):
    ctx.result = expansion.final_length(
        ctx.vars["length"],
        ctx.vars["linear_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the area expansion is computed")
@catch
def compute_area_expansion(ctx):
    ctx.result = expansion.area_change(
        ctx.vars["area"],
        ctx.vars["linear_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the final area is computed")
@catch
def compute_final_area(ctx):
    ctx.result = expansion.final_area(
        ctx.vars["area"],
        ctx.vars["linear_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the final volume is computed")
@catch
def compute_final_volume(ctx):
    ctx.result = expansion.final_volume(
        ctx.vars["volume"],
        ctx.vars["volume_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the volume expansion is computed")
@catch
def compute_volume_expansion(ctx):
    ctx.result = expansion.volume_change(
        ctx.vars["volume"],
        ctx.vars["volume_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the thermal stress is computed")
@catch
def compute_thermal_stress(ctx):
    ctx.result = expansion.thermal_stress(
        ctx.vars["young_modulus"],
        ctx.vars["linear_coefficient"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the heat for the temperature change is computed")
@catch
def compute_heat_for_temperature_change(ctx):
    ctx.result = heat.for_temperature_change(
        ctx.vars["mass"],
        ctx.vars["specific_heat"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
    )


@when("the heating time is computed")
@catch
def compute_heating_time(ctx):
    ctx.result = heat.time_for_temperature_change(
        ctx.vars["mass"],
        ctx.vars["specific_heat"],
        ctx.vars["initial_temperature"],
        ctx.vars["final_temperature"],
        ctx.vars["power"],
    )


@when("the equilibrium temperature is computed")
@catch
def compute_equilibrium_temperature(ctx):
    ctx.result = heat.equilibrium_temperature(
        ctx.vars["masses"], ctx.vars["specific_heats"], ctx.vars["initial_temperatures"]
    )


@when("the temperature change from heat is computed")
@catch
def compute_temperature_change_from_heat(ctx):
    ctx.result = heat.temperature_change_from_heat(
        ctx.vars["mass"], ctx.vars["specific_heat"], ctx.vars["heat"]
    )


@when("the final temperature from heat is computed")
@catch
def compute_final_temperature_from_heat(ctx):
    ctx.result = heat.final_temperature_from_heat(
        ctx.vars["mass"],
        ctx.vars["specific_heat"],
        ctx.vars["initial_temperature"],
        ctx.vars["heat"],
    )


@when("the phase-change heat is computed")
@catch
def compute_phase_change_heat(ctx):
    ctx.result = phase_change.for_phase_change(
        ctx.vars["mass"], ctx.vars["latent_heat"]
    )


@when("the phase-change mass is computed")
@catch
def compute_phase_change_mass(ctx):
    ctx.result = phase_change.mass_for_phase_change(
        ctx.vars["heat"], ctx.vars["latent_heat"]
    )


@when("the freezing time is computed")
@catch
def compute_freezing_time(ctx):
    ctx.result = phase_change.time_to_freeze(
        ctx.vars["mass"],
        ctx.vars["specific_heat"],
        ctx.vars["latent_heat_fusion"],
        ctx.vars["initial_temperature"],
        ctx.vars["freezing_temperature"],
        ctx.vars["power"],
        ctx.vars["cop"],
    )


@when("the conduction power is computed")
@catch
def compute_conduction_power(ctx):
    ctx.result = transfer.conduction_power(
        ctx.vars["thermal_conductivity"],
        ctx.vars["area"],
        ctx.vars["thickness"],
        ctx.vars["hot_temperature"],
        ctx.vars["cold_temperature"],
    )


@when("the conduction heat is computed")
@catch
def compute_conduction_heat(ctx):
    ctx.result = transfer.conduction_heat(
        ctx.vars["thermal_conductivity"],
        ctx.vars["area"],
        ctx.vars["thickness"],
        ctx.vars["hot_temperature"],
        ctx.vars["cold_temperature"],
        ctx.vars["elapsed_time"],
    )


@when("the composite conduction power is computed")
@catch
def compute_composite_conduction_power(ctx):
    ctx.result = transfer.composite_conduction_power(
        ctx.vars["thermal_conductivities"],
        ctx.vars["thicknesses"],
        ctx.vars["area"],
        ctx.vars["hot_temperature"],
        ctx.vars["cold_temperature"],
    )


@when("the composite conduction heat is computed")
@catch
def compute_composite_conduction_heat(ctx):
    ctx.result = transfer.composite_conduction_heat(
        ctx.vars["thermal_conductivities"],
        ctx.vars["thicknesses"],
        ctx.vars["area"],
        ctx.vars["hot_temperature"],
        ctx.vars["cold_temperature"],
        ctx.vars["elapsed_time"],
    )


@when("the evaporated mass is computed")
@catch
def compute_evaporated_mass(ctx):
    ctx.result = phase_change.mass_for_phase_change(
        ctx.result, ctx.vars["latent_heat"]
    )


@when("the convection power is computed")
@catch
def compute_convection_power(ctx):
    ctx.result = transfer.convection_power(
        ctx.vars["heat_transfer_coefficient"],
        ctx.vars["area"],
        ctx.vars["surface_temperature"],
        ctx.vars["fluid_temperature"],
    )


@when("the radiation power is computed")
@catch
def compute_radiation_power(ctx):
    ctx.result = transfer.radiation_power(
        ctx.vars["emissivity"],
        ctx.vars["area"],
        ctx.vars["surface_temperature"],
        ctx.vars["surroundings_temperature"],
    )


# ------------------------------------- book 2, ch. 2 kinetic theory --------

@when("the pressure after heating at fixed amount and volume is computed")
@catch
def compute_pressure_after_heating(ctx):
    initial = ideal_gas.solve(
        pressure=ctx.vars["initial_pressure"],
        volume=Q_(1.0, "m**3"),
        temperature=ctx.vars["initial_temperature"],
    )
    ctx.result = ideal_gas.solve(
        volume=initial.volume,
        temperature=ctx.vars["final_temperature"],
        amount=initial.amount,
    )


@when("the molecule count is computed")
@catch
def compute_molecule_count(ctx):
    ctx.result = ideal_gas.solve(
        pressure=ctx.vars["pressure"],
        volume=ctx.vars["volume"],
        temperature=ctx.vars["temperature"],
    ).molecules


@when("the amount of gas is computed")
@catch
def compute_amount_of_gas(ctx):
    ctx.result = ideal_gas.solve(
        pressure=ctx.vars["pressure"],
        volume=ctx.vars["volume"],
        temperature=ctx.vars["temperature"],
    ).amount


@when("the mean molar mass and air density are computed")
@catch
def compute_mean_molar_mass_and_density(ctx):
    mean = molecular_mass.average_molar_mass(
        molar_masses=ctx.vars["molar_masses"],
        mole_fractions=ctx.vars["mole_fractions"],
    )
    ctx.result = {
        "mean_molar_mass": mean,
        "air_density": molecular_mass.density(
            pressure=ctx.vars["pressure"],
            molar_mass=mean,
            temperature=ctx.vars["temperature"],
        ),
    }


@when("the van der Waals pressure is computed")
@catch
def compute_van_der_waals_pressure(ctx):
    ctx.result = ideal_gas.van_der_waals_solve(
        volume=ctx.vars["volume"],
        temperature=ctx.vars["temperature"],
        amount=ctx.vars["amount"],
        a=ctx.vars["a"],
        b=ctx.vars["b"],
    ).pressure


@when("the van der Waals state is solved")
@catch
def solve_van_der_waals_state(ctx):
    ctx.result = ideal_gas.van_der_waals_solve(
        volume=ctx.vars["volume"],
        temperature=ctx.vars["temperature"],
        amount=ctx.vars["amount"],
        a=ctx.vars["a"],
        b=ctx.vars["b"],
    )


@when("the gas state is solved")
@catch
def solve_ideal_gas_state(ctx):
    names = ("pressure", "volume", "temperature", "amount", "molecules")
    ctx.result = ideal_gas.solve(
        **{name: ctx.vars[name] for name in names if name in ctx.vars}
    )


@when("the molecular mass is computed")
@catch
def compute_molecular_mass(ctx):
    ctx.result = molecular_mass.molecular_mass(molar_mass=ctx.vars["molar_mass"])


@when("the molecular motion state is solved")
@catch
def solve_molecular_motion(ctx):
    ctx.result = molecular_motion.speed_state(
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars.get("molar_mass"),
        molecular_mass=ctx.vars.get("molecular_mass"),
    )


@when("the average molecular kinetic energy is computed")
@catch
def compute_average_molecular_kinetic_energy(ctx):
    ctx.result = molecular_motion.average_kinetic_energy(
        temperature=ctx.vars["temperature"]
    )


@when("the temperature from RMS speed is computed")
@catch
def compute_temperature_from_rms_speed(ctx):
    ctx.result = molecular_motion.temperature_from_rms_speed(
        rms_speed=ctx.vars["rms_speed"],
        molecular_mass=ctx.vars["molecular_mass"],
    )


@when("the mole fraction is computed")
@catch
def compute_mole_fraction(ctx):
    ctx.result = molecular_motion.mole_fraction(
        partial_pressure=ctx.vars["partial_pressure"],
        total_pressure=ctx.vars["total_pressure"],
    )


@when("the relative humidity is computed")
@catch
def compute_relative_humidity(ctx):
    ctx.result = molecular_motion.relative_humidity(
        dew_point_saturation_pressure=ctx.vars["dew_point_saturation_pressure"],
        air_saturation_pressure=ctx.vars["air_saturation_pressure"],
    )


@when("the argon mean free path and time are computed")
@catch
def compute_argon_mean_free_path_and_time(ctx):
    number_density = molecular_motion.number_density(
        pressure=ctx.vars["pressure"], temperature=ctx.vars["temperature"]
    )
    path = molecular_motion.mean_free_path(
        number_density=number_density, molecular_radius=ctx.vars["molecular_radius"]
    )
    speed = molecular_motion.rms_speed(
        temperature=ctx.vars["temperature"], molar_mass=ctx.vars["molar_mass"]
    )
    ctx.result = {
        "mean_free_path": path,
        "mean_free_time": molecular_motion.mean_free_time(path, speed),
    }


@when("the RMS molecular speed is computed")
@catch
def compute_rms_molecular_speed(ctx):
    ctx.result = molecular_motion.rms_speed(
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars.get("molar_mass"),
        molecular_mass=ctx.vars.get("molecular_mass"),
    )


@when("the molar heat capacities are computed")
@catch
def compute_molar_heat_capacities(ctx):
    ctx.result = equipartition.heat_capacities(
        degrees_of_freedom=ctx.vars["degrees_of_freedom"]
    )


@when("the final gas temperature from heat is computed")
@catch
def compute_final_gas_temperature(ctx):
    amount = molecular_mass.amount_from_mass(
        sample_mass=ctx.vars["sample_mass"], molar_mass=ctx.vars["molar_mass"]
    )
    ctx.result = equipartition.final_temperature_from_heat(
        amount=amount,
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
        initial_temperature=ctx.vars["initial_temperature"],
        heat=ctx.vars["heat"],
    )


@when("the internal energy state is solved")
@catch
def solve_internal_energy_state(ctx):
    ctx.result = equipartition.energy_state(
        amount=ctx.vars["amount"],
        temperature=ctx.vars["temperature"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
    )


@when("the heat for the gas temperature change is computed")
@catch
def compute_heat_for_gas_temperature_change(ctx):
    ctx.result = equipartition.heat_for_temperature_change(
        amount=ctx.vars["amount"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
        initial_temperature=ctx.vars["initial_temperature"],
        final_temperature=ctx.vars["final_temperature"],
    )


@when("the characteristic molecular speeds are computed")
@catch
def compute_characteristic_speeds(ctx):
    ctx.result = maxwell_boltzmann.characteristic_speeds(
        temperature=ctx.vars["temperature"], molar_mass=ctx.vars["molar_mass"]
    )


@when("the molecular speed distribution ratio is computed")
@catch
def compute_distribution_ratio(ctx):
    ctx.result = maxwell_boltzmann.distribution_ratio(
        speed1=ctx.vars["speed1"],
        speed2=ctx.vars["speed2"],
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars["molar_mass"],
    )


@when("the molecular speed distribution is computed")
@catch
def compute_speed_distribution(ctx):
    ctx.result = maxwell_boltzmann.speed_distribution(
        speed=ctx.vars["speed"],
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars["molar_mass"],
    )


@when("the fraction between molecular speeds is computed")
@catch
def compute_fraction_between_speeds(ctx):
    ctx.result = maxwell_boltzmann.fraction_between_speeds(
        lower_speed=ctx.vars["lower_speed"],
        upper_speed=ctx.vars["upper_speed"],
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars["molar_mass"],
    )


@when("the cumulative molecular speed fraction is computed")
@catch
def compute_cumulative_fraction(ctx):
    ctx.result = maxwell_boltzmann.cumulative_fraction(
        speed=ctx.vars["speed"],
        temperature=ctx.vars["temperature"],
        molar_mass=ctx.vars["molar_mass"],
    )


# ------------------------------------- book 2, ch. 3 first law -----------

@when("the heat is computed")
@catch
def compute_heat(ctx):
    ctx.result = fl_first_law.heat_for_change(
        internal_energy_change=ctx.vars["internal_energy_change"],
        work=ctx.vars["work"],
    )


@when("the work is computed")
@catch
def compute_work(ctx):
    ctx.result = fl_first_law.work_for_change(
        internal_energy_change=ctx.vars["internal_energy_change"],
        heat=ctx.vars["heat"],
    )


@when("the internal energy change is computed")
@catch
def compute_internal_energy_change(ctx):
    ctx.result = fl_first_law.internal_energy_change_from_heat_and_work(
        heat=ctx.vars["heat"],
        work=ctx.vars["work"],
    )


@when("the first law is solved")
@catch
def solve_first_law(ctx):
    kwargs = {}
    if "internal_energy_change" in ctx.vars:
        kwargs["internal_energy_change"] = ctx.vars["internal_energy_change"]
    if "heat" in ctx.vars:
        kwargs["heat"] = ctx.vars["heat"]
    if "work" in ctx.vars:
        kwargs["work"] = ctx.vars["work"]
    ctx.result = fl_first_law.solve(**kwargs)


@when("the constant pressure work is computed")
@catch
def compute_constant_pressure_work(ctx):
    ctx.result = fl_work.constant_pressure_work(
        pressure=ctx.vars["pressure"],
        initial_volume=ctx.vars["initial_volume"],
        final_volume=ctx.vars["final_volume"],
    )


@when("the isothermal work is computed")
@catch
def compute_isothermal_work(ctx):
    ctx.result = fl_work.isothermal_work(
        n=ctx.vars["amount"],
        temperature=ctx.vars["temperature"],
        initial_volume=ctx.vars["initial_volume"],
        final_volume=ctx.vars["final_volume"],
    )


@when("the isobaric process is analyzed")
@catch
def analyze_isobaric(ctx):
    ctx.result = fl_processes.isobaric_process(
        pressure=ctx.vars["pressure"],
        initial_volume=ctx.vars["initial_volume"],
        final_volume=ctx.vars["final_volume"],
        amount=ctx.vars["amount"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
    )


@when("the isochoric process is analyzed")
@catch
def analyze_isochoric(ctx):
    ctx.result = fl_processes.isochoric_process(
        pressure_initial=ctx.vars["pressure_initial"],
        pressure_final=ctx.vars["pressure_final"],
        amount=ctx.vars["amount"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
        initial_volume=ctx.vars["initial_volume"],
    )


@when("the isothermal process is analyzed")
@catch
def analyze_isothermal(ctx):
    ctx.result = fl_processes.isothermal_process(
        amount=ctx.vars["amount"],
        temperature=ctx.vars["temperature"],
        initial_volume=ctx.vars["initial_volume"],
        final_volume=ctx.vars["final_volume"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
    )


@when("the adiabatic process is analyzed")
@catch
def analyze_adiabatic(ctx):
    ctx.result = fl_processes.adiabatic_process(
        amount=ctx.vars["amount"],
        degrees_of_freedom=ctx.vars["degrees_of_freedom"],
        initial_temperature=ctx.vars["initial_temperature"],
        final_temperature=ctx.vars["final_temperature"],
    )


# ------------------------------------- book 2, ch. 4 second law -----------

@when("the heat engine is analyzed")
@catch
def analyze_heat_engine(ctx):
    if "q_hot" not in ctx.vars or "q_cold" not in ctx.vars:
        raise InsufficientDataError(
            "heat engine analysis requires both q_hot and q_cold"
        )
    ctx.result = sl_engines.heat_engine(
        q_hot=ctx.vars["q_hot"],
        q_cold=ctx.vars["q_cold"],
    )


@when("the refrigerator is analyzed")
@catch
def analyze_refrigerator(ctx):
    ctx.result = sl_engines.refrigerator(
        q_cold=ctx.vars["q_cold"],
        work=ctx.vars["work"],
    )


@when("the heat pump is analyzed")
@catch
def analyze_heat_pump(ctx):
    ctx.result = sl_engines.heat_pump(
        q_hot=ctx.vars["q_hot"],
        work=ctx.vars["work"],
    )


@when("the Carnot engine is analyzed")
@catch
def analyze_carnot_engine(ctx):
    kwargs = {
        "t_hot": ctx.vars["t_hot"],
        "t_cold": ctx.vars["t_cold"],
    }
    if "q_hot" in ctx.vars:
        kwargs["q_hot"] = ctx.vars["q_hot"]
    ctx.result = sl_carnot.carnot_engine(**kwargs)


@when("the Carnot refrigerator is analyzed")
@catch
def analyze_carnot_refrigerator(ctx):
    kwargs = {
        "t_cold": ctx.vars["t_cold"],
        "t_hot": ctx.vars["t_hot"],
    }
    if "q_cold" in ctx.vars:
        kwargs["q_cold"] = ctx.vars["q_cold"]
    ctx.result = sl_carnot.carnot_refrigerator(**kwargs)


@when("the Carnot heat pump is analyzed")
@catch
def analyze_carnot_heat_pump(ctx):
    kwargs = {
        "t_cold": ctx.vars["t_cold"],
        "t_hot": ctx.vars["t_hot"],
    }
    if "q_hot" in ctx.vars:
        kwargs["q_hot"] = ctx.vars["q_hot"]
    ctx.result = sl_carnot.carnot_heat_pump(**kwargs)


@when("the entropy change for an isothermal process is computed")
@catch
def compute_entropy_isothermal(ctx):
    ctx.result = sl_entropy.entropy_change_isothermal(
        heat=ctx.vars["heat"],
        temperature=ctx.vars["temperature"],
    )


@when("the entropy change for a phase change is computed")
@catch
def compute_entropy_phase_change(ctx):
    ctx.result = sl_entropy.entropy_change_phase_change(
        heat=ctx.vars["heat"],
        temperature=ctx.vars["temperature"],
    )


@when("the entropy change for an ideal gas is computed")
@catch
def compute_entropy_ideal_gas(ctx):
    kwargs = {
        "amount": ctx.vars["amount"],
        "degrees_of_freedom": ctx.vars["degrees_of_freedom"],
        "initial_temperature": ctx.vars["initial_temperature"],
        "final_temperature": ctx.vars["final_temperature"],
    }
    if "initial_volume" in ctx.vars:
        kwargs["initial_volume"] = ctx.vars["initial_volume"]
        kwargs["final_volume"] = ctx.vars["final_volume"]
    if "initial_pressure" in ctx.vars:
        kwargs["initial_pressure"] = ctx.vars["initial_pressure"]
        kwargs["final_pressure"] = ctx.vars["final_pressure"]
    ctx.result = sl_entropy.entropy_change_ideal_gas(**kwargs)


@when("the entropy change for a temperature change is computed")
@catch
def compute_entropy_temperature_change(ctx):
    ctx.result = sl_entropy.entropy_change_temperature_change(
        mass=ctx.vars["mass"],
        specific_heat=ctx.vars["specific_heat"],
        initial_temperature=ctx.vars["initial_temperature"],
        final_temperature=ctx.vars["final_temperature"],
    )


# ------------------------------------- book 2, ch. 5 electric charges ---

@when("the Coulomb force between the two charges is computed")
@catch
def compute_coulomb_force(ctx):
    ctx.result = es_coulomb.force(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r=ctx.vars["r"],
    )


@when("the separation of the two charges is computed")
@catch
def compute_charge_separation(ctx):
    ctx.result = es_coulomb.separation(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        force_between=ctx.vars["F"],
    )


@when("the other charge magnitude is computed")
@catch
def compute_other_charge(ctx):
    ctx.result = es_coulomb.charge_magnitude(
        q1=ctx.vars["q1"],
        r=ctx.vars["r"],
        force_between=ctx.vars["F"],
    )


@when("the electric field magnitude is computed")
@catch
def compute_electric_field(ctx):
    ctx.result = es_field.field_from_point_charge(
        charge=ctx.vars["q"],
        r=ctx.vars["r"],
    )


@when("the net electric field at the midpoint is computed")
@catch
def compute_net_field_midpoint(ctx):
    ctx.result = es_field.net_field_from_two_charges(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r1=ctx.vars["r1"],
        r2=ctx.vars["r2"],
    )


@when("the net electric field magnitude is computed")
@catch
def compute_net_field(ctx):
    ctx.result = es_field.net_field_from_two_charges(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r1=ctx.vars["r1"],
        r2=ctx.vars["r2"],
    )


@when("the distance from the charge is computed")
@catch
def compute_distance_for_field(ctx):
    ctx.result = es_field.distance_for_field(
        charge=ctx.vars["q"],
        field_magnitude=ctx.vars["E"],
    )


@when("the charge magnitude is computed")
@catch
def compute_charge_for_field(ctx):
    ctx.result = es_field.charge_for_field(
        r=ctx.vars["r"],
        field_magnitude=ctx.vars["E"],
    )


@when("the linear charge density is computed")
@catch
def compute_linear_charge_density(ctx):
    ctx.result = es_charge_distribution.linear_charge_density(
        charge=ctx.vars["Q"],
        length=ctx.vars["L"],
    )


@when("the surface charge density is computed")
@catch
def compute_surface_charge_density(ctx):
    ctx.result = es_charge_distribution.surface_charge_density(
        charge=ctx.vars["Q"],
        area=ctx.vars["A"],
    )


@when("the volume charge density is computed")
@catch
def compute_volume_charge_density(ctx):
    ctx.result = es_charge_distribution.volume_charge_density(
        charge=ctx.vars["Q"],
        volume=ctx.vars["V"],
    )


@when("the field from an infinite line charge is computed")
@catch
def compute_line_charge_field(ctx):
    ctx.result = es_charge_distribution.field_from_infinite_line(
        lambda_=ctx.vars["lambda"],
        r=ctx.vars["r"],
    )


@when("the field from an infinite plane is computed")
@catch
def compute_plane_charge_field(ctx):
    ctx.result = es_charge_distribution.field_from_infinite_plane(
        sigma=ctx.vars["sigma"],
    )


# ------------------------------------- book 2, ch. 7 electric potential ---

@when("the electric potential energy of the two charges is computed")
@catch
def compute_potential_energy(ctx):
    ctx.result = ep_potential_energy.potential_energy(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r=ctx.vars["r"],
    )


@when("the change in potential energy is computed")
@catch
def compute_potential_energy_change(ctx):
    ctx.result = ep_potential_energy.potential_energy_change(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r_initial=ctx.vars["r_initial"],
        r_final=ctx.vars["r_final"],
    )


@when("the work done by the electric field is computed")
@catch
def compute_work_by_field(ctx):
    ctx.result = ep_potential_energy.work_by_field(
        q1=ctx.vars["q1"],
        q2=ctx.vars["q2"],
        r_initial=ctx.vars["r_initial"],
        r_final=ctx.vars["r_final"],
    )


@when("the total potential energy of four charges at square vertices is computed")
@catch
def compute_square_potential_energy(ctx):
    charges = [ctx.vars["q1"], ctx.vars["q2"], ctx.vars["q3"], ctx.vars["q4"]]
    ctx.result = ep_potential_energy.system_potential_energy_square(
        charges=charges,
        side=ctx.vars["side"],
    )


@when("the potential difference is computed")
@catch
def compute_potential_difference(ctx):
    ctx.result = ep_potential.potential_difference(
        delta_U=ctx.vars["delta_U"],
        charge=ctx.vars["q"],
    )


@when("the energy is computed")
@catch
def compute_energy(ctx):
    ctx.result = ep_potential.energy_from_potential_difference(
        charge=ctx.vars["q"],
        delta_V=ctx.vars["delta_V"],
    )


@when("the charge moved is computed")
@catch
def compute_charge_moved(ctx):
    power = ctx.vars["power"]
    delta_V = ctx.vars["delta_V"]
    time = ctx.vars["time"]
    energy = power * time
    ctx.result = energy / delta_V


@when("the number of electrons is computed")
@catch
def compute_electron_count(ctx):
    from physcripts.electrostatics import constants as es_constants
    ctx.result = ctx.vars["charge"] / es_constants.ELEMENTARY_CHARGE


@when("the energy in joules is computed")
@catch
def compute_energy_joules(ctx):
    ctx.result = ep_potential.energy_from_eV(ctx.vars["energy_eV"])


@when("the final speed from rest is computed")
@catch
def compute_final_speed(ctx):
    ctx.result = ep_potential.speed_from_potential_difference(
        mass=ctx.vars["m"],
        charge=ctx.vars["q"],
        delta_V=ctx.vars["delta_V"],
    )


@when("the maximum potential difference is computed")
@catch
def compute_max_potential_difference(ctx):
    ctx.result = ep_potential.uniform_field_potential(
        E=ctx.vars["E_max"],
        d=ctx.vars["d"],
    )


@when("the uniform electric field is computed")
@catch
def compute_uniform_field(ctx):
    ctx.result = ep_potential.uniform_field_from_potential(
        delta_V=ctx.vars["delta_V"],
        d=ctx.vars["d"],
    )


@when("the force on the charge is computed")
@catch
def compute_force_on_charge(ctx):
    ctx.result = ep_potential.force_in_field(
        charge=ctx.vars["q"],
        E=ctx.vars["E"],
    )


@when("the potential difference across the distance is computed")
@catch
def compute_potential_diff_across_distance(ctx):
    ctx.result = ep_potential.uniform_field_potential(
        E=ctx.vars["E"],
        d=ctx.vars["d"],
    )


@when("the electric potential at the point is computed")
@catch
def compute_point_charge_potential(ctx):
    ctx.result = ep_potential.potential_from_point_charge(
        charge=ctx.vars["q"],
        r=ctx.vars["r"],
    )


@when("the charge on the sphere is computed")
@catch
def compute_sphere_charge(ctx):
    ctx.result = ep_potential.charge_from_potential(
        potential=ctx.vars["V"],
        r=ctx.vars["R"],
    )


@when("the net electric potential is computed")
@catch
def compute_net_potential(ctx):
    pairs = [
        (ctx.vars["q1"], ctx.vars["r1"]),
        (ctx.vars["q2"], ctx.vars["r2"]),
    ]
    ctx.result = ep_potential.net_potential_from_point_charges(pairs)


@when("the dipole moment is computed")
@catch
def compute_dipole_moment(ctx):
    ctx.result = ep_potential.dipole_moment(
        charge=ctx.vars["q"],
        separation=ctx.vars["d"],
    )


@when("the dipole potential is computed")
@catch
def compute_dipole_potential(ctx):
    ctx.result = ep_potential.dipole_potential(
        p=ctx.vars["p"],
        r=ctx.vars["r"],
        theta=ctx.vars["theta"],
    )


@when("the potential on the ring axis is computed")
@catch
def compute_ring_potential(ctx):
    ctx.result = ep_potential.potential_from_ring_charge(
        charge=ctx.vars["Q"],
        radius=ctx.vars["R"],
        z=ctx.vars["z"],
    )


@when("the potential on the disk axis is computed")
@catch
def compute_disk_potential(ctx):
    ctx.result = ep_potential.potential_from_disk_charge(
        sigma=ctx.vars["sigma"],
        radius=ctx.vars["R"],
        z=ctx.vars["z"],
    )


@when("the potential of the infinite line is computed")
@catch
def compute_infinite_line_potential(ctx):
    ctx.result = ep_potential.potential_from_infinite_line(
        lambda_=ctx.vars["lambda"],
        r=ctx.vars["r"],
        r_ref=ctx.vars["r_ref"],
    )


@when("the potential of the finite line is computed")
@catch
def compute_finite_line_potential(ctx):
    ctx.result = ep_potential.potential_from_finite_line(
        lambda_=ctx.vars["lambda"],
        length=ctx.vars["L"],
        x=ctx.vars["x"],
    )


@when("the uniform electric field magnitude is computed")
@catch
def compute_uniform_field_magnitude(ctx):
    ctx.result = ep_field_from_potential.field_from_potential_uniform(
        delta_V=ctx.vars["delta_V"],
        d=ctx.vars["d"],
    )


@when("the field from the point-charge potential is computed")
@catch
def compute_field_from_point_potential(ctx):
    ctx.result = ep_field_from_potential.field_from_point_charge_potential(
        charge=ctx.vars["q"],
        r=ctx.vars["r"],
    )


@when("the field on the ring axis from the potential is computed")
@catch
def compute_ring_field_from_potential(ctx):
    ctx.result = ep_field_from_potential.field_on_ring_axis_from_potential(
        charge=ctx.vars["Q"],
        radius=ctx.vars["R"],
        z=ctx.vars["z"],
    )


@when("the potential at the sphere surface is computed")
@catch
def compute_sphere_surface_potential(ctx):
    ctx.result = ep_conductors.sphere_surface_potential(
        charge=ctx.vars["q"],
        radius=ctx.vars["R"],
    )


@when("the potential inside the sphere is computed")
@catch
def compute_sphere_interior_potential(ctx):
    ctx.result = ep_conductors.sphere_interior_potential(
        charge=ctx.vars["q"],
        radius=ctx.vars["R"],
    )


@when("the potential outside the sphere is computed")
@catch
def compute_sphere_exterior_potential(ctx):
    ctx.result = ep_conductors.sphere_exterior_potential(
        charge=ctx.vars["q"],
        radius=ctx.vars["R"],
        r=ctx.vars["r"],
    )


@when("the field inside the sphere is computed")
@catch
def compute_sphere_interior_field(ctx):
    ctx.result = ep_conductors.sphere_interior_field(
        charge=ctx.vars["q"],
        radius=ctx.vars["R"],
    )


@when("the field outside the sphere is computed")
@catch
def compute_sphere_exterior_field(ctx):
    ctx.result = ep_conductors.sphere_exterior_field(
        charge=ctx.vars["q"],
        radius=ctx.vars["R"],
        r=ctx.vars["r"],
    )


@when("the charge ratio q1/q2 is computed")
@catch
def compute_charge_ratio(ctx):
    ctx.result = ep_conductors.charge_ratio_connected_spheres(
        radius1=ctx.vars["R1"],
        radius2=ctx.vars["R2"],
    )


@when("the surface charge density ratio sigma1/sigma2 is computed")
@catch
def compute_density_ratio(ctx):
    ctx.result = ep_conductors.surface_charge_density_ratio_connected_spheres(
        radius1=ctx.vars["R1"],
        radius2=ctx.vars["R2"],
    )


# ------------------------------------- book 2, ch. 9 current and resistance ---

@when("the average current is computed")
@catch
def compute_average_current(ctx):
    ctx.result = cr_current.average_current(
        charge=ctx.vars["charge"], time=ctx.vars["time"]
    )


@when("the charge that flows is computed")
@catch
def compute_charge_flowed(ctx):
    ctx.result = cr_current.charge_flowed(
        current=ctx.vars["current"], time=ctx.vars["time"]
    )


@when("the time for the charge to flow is computed")
@catch
def compute_time_for_charge(ctx):
    ctx.result = cr_current.time_for_charge(
        current=ctx.vars["current"], charge=ctx.vars["charge"]
    )


@when("the current density is computed")
@catch
def compute_current_density(ctx):
    kwargs = {"current": ctx.vars["current"]}
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_current.current_density(**kwargs)


@when("the current is computed from the current density")
@catch
def compute_current_from_density(ctx):
    kwargs = {"current_density": ctx.vars["current_density"]}
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_current.current_from_density(**kwargs)


@when("the drift velocity is computed")
@catch
def compute_drift_velocity(ctx):
    kwargs = {
        "current": ctx.vars["current"],
        "number_density": ctx.vars["number_density"],
        "carrier_charge": ctx.vars["carrier_charge"],
    }
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_current.drift_velocity(**kwargs)


@when("the drift velocity is computed from the current density")
@catch
def compute_drift_velocity_from_density(ctx):
    ctx.result = cr_current.drift_velocity_from_density(
        current_density=ctx.vars["current_density"],
        number_density=ctx.vars["number_density"],
        carrier_charge=ctx.vars["carrier_charge"],
    )


@when("the free electron number density is computed")
@catch
def compute_number_density(ctx):
    ctx.result = cr_current.number_density(
        mass_density=ctx.vars["mass_density"],
        molar_mass=ctx.vars["molar_mass"],
        free_electrons_per_atom=ctx.vars.get("free_electrons_per_atom", 1),
    )


@when("the resistance is computed")
@catch
def compute_resistance(ctx):
    kwargs = {
        "resistivity": ctx.vars["resistivity"],
        "length": ctx.vars["length"],
    }
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_resistance.resistance(**kwargs)


@when("the resistivity is computed")
@catch
def compute_resistivity(ctx):
    kwargs = {"resistance": ctx.vars["resistance"], "length": ctx.vars["length"]}
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_resistance.resistivity_from_resistance(**kwargs)


@when("the length is computed")
@catch
def compute_length(ctx):
    kwargs = {
        "resistance": ctx.vars["resistance"],
        "resistivity": ctx.vars["resistivity"],
    }
    if "area" in ctx.vars:
        kwargs["area"] = ctx.vars["area"]
    elif "diameter" in ctx.vars:
        kwargs["diameter"] = ctx.vars["diameter"]
    ctx.result = cr_resistance.length_from_resistance(**kwargs)


@when("the resistance at the new temperature is computed")
@catch
def compute_resistance_at_temp(ctx):
    ctx.result = cr_resistance.resistance_at_temperature(
        resistance0=ctx.vars["resistance0"],
        temp_coeff=ctx.vars["temp_coeff"],
        temp0=ctx.vars["temp0"],
        temperature=ctx.vars["temperature"],
    )


@when("the temperature for the target resistance is computed")
@catch
def compute_temperature_for_resistance(ctx):
    ctx.result = cr_resistance.temperature_for_resistance(
        resistance=ctx.vars["target_resistance"],
        resistance0=ctx.vars["resistance0"],
        temp_coeff=ctx.vars["temp_coeff"],
        temp0=ctx.vars["temp0"],
    )


@when("the resistivity is computed from field and current density")
@catch
def compute_resistivity_from_field(ctx):
    ctx.result = cr_resistance.resistivity_from_field_and_density(
        electric_field=ctx.vars["electric_field"],
        current_density=ctx.vars["current_density"],
    )


@when("the conductivity is computed")
@catch
def compute_conductivity(ctx):
    ctx.result = cr_resistance.conductivity(resistivity=ctx.vars["resistivity"])


@when("the resistance is computed from Ohm's law")
@catch
def compute_resistance_ohms(ctx):
    ctx.result = cr_ohms_law.solve(
        voltage=ctx.vars["voltage"], current=ctx.vars["current"]
    ).resistance


@when("the current is computed from Ohm's law")
@catch
def compute_current_ohms(ctx):
    ctx.result = cr_ohms_law.solve(
        voltage=ctx.vars["voltage"], resistance=ctx.vars["resistance"]
    ).current


@when("the voltage is computed from Ohm's law")
@catch
def compute_voltage_ohms(ctx):
    ctx.result = cr_ohms_law.solve(
        current=ctx.vars["current"], resistance=ctx.vars["resistance"]
    ).voltage


@when("the current through the heated resistor is computed")
@catch
def compute_current_heated(ctx):
    R = cr_resistance.resistance_at_temperature(
        resistance0=ctx.vars["resistance0"],
        temp_coeff=ctx.vars["temp_coeff"],
        temp0=ctx.vars["temp0"],
        temperature=ctx.vars["temperature"],
    )
    ctx.result = cr_ohms_law.solve(voltage=ctx.vars["voltage"], resistance=R).current


@when("the Ohm's law state is solved")
@catch
def solve_ohms_law(ctx):
    kwargs = {}
    for name in ("voltage", "current", "resistance"):
        if name in ctx.vars:
            kwargs[name] = ctx.vars[name]
    ctx.result = cr_ohms_law.solve(**kwargs)


@when("the electric power is computed")
@catch
def compute_electric_power(ctx):
    ctx.result = cr_power.power(voltage=ctx.vars["voltage"], current=ctx.vars["current"])


@when("the power dissipated is computed from current and resistance")
@catch
def compute_power_from_ir(ctx):
    ctx.result = cr_power.power_from_current_resistance(
        current=ctx.vars["current"], resistance=ctx.vars["resistance"]
    )


@when("the power dissipated is computed from voltage and resistance")
@catch
def compute_power_from_vr(ctx):
    ctx.result = cr_power.power_from_voltage_resistance(
        voltage=ctx.vars["voltage"], resistance=ctx.vars["resistance"]
    )


@when("the electrical energy is computed")
@catch
def compute_electrical_energy(ctx):
    ctx.result = cr_power.energy(power=ctx.vars["power"], time=ctx.vars["time"])


@when("the energy in kilowatt-hours is computed")
@catch
def compute_energy_kwh(ctx):
    ctx.result = cr_power.energy_kwh(power=ctx.vars["power"], time=ctx.vars["time"])


@when("the maximum voltage is computed")
@catch
def compute_max_voltage(ctx):
    ctx.result = cr_power.max_voltage_for_power(
        resistance=ctx.vars["resistance"], max_power=ctx.vars["max_power"]
    )


@when("the current is computed from power and voltage")
@catch
def compute_current_from_power(ctx):
    ctx.result = cr_power.current_from_power_voltage(
        power=ctx.vars["power"], voltage=ctx.vars["voltage"]
    )


@when("the resistance is computed from power and voltage")
@catch
def compute_resistance_from_power(ctx):
    ctx.result = cr_power.resistance_from_power_voltage(
        power=ctx.vars["power"], voltage=ctx.vars["voltage"]
    )


# ------------------------------------- book 2, ch. 10 direct current ---------

@when("the battery circuit is solved")
@catch
def solve_battery_circuit(ctx):
    kwargs = {}
    for name in (
        "emf",
        "internal_resistance",
        "load_resistance",
        "current",
        "terminal_voltage",
        "power",
    ):
        if name in ctx.vars:
            kwargs[name] = ctx.vars[name]
    ctx.result = dc_emf.solve(**kwargs)


# ------------------------------------- book 2, ch. 11 magnetic forces --------

@when("the magnetic force on the moving charge is computed")
@catch
def compute_lorentz_force(ctx):
    ctx.result = mf_lorentz.force(
        charge=ctx.vars["charge"],
        speed=ctx.vars["speed"],
        field=ctx.vars["field"],
    )


@when("the radius of the circular path is computed")
@catch
def compute_circular_radius(ctx):
    ctx.result = mf_lorentz.radius(
        mass=ctx.vars["mass"],
        speed=ctx.vars["speed"],
        charge=ctx.vars["charge"],
        field=ctx.vars["field"],
    )


@when("the period of circular motion is computed")
@catch
def compute_circular_period(ctx):
    ctx.result = mf_lorentz.period(
        mass=ctx.vars["mass"],
        charge=ctx.vars["charge"],
        field=ctx.vars["field"],
    )


@when("the speed from the circular path radius is computed")
@catch
def compute_speed_from_radius(ctx):
    ctx.result = mf_lorentz.speed_from_radius(
        mass=ctx.vars["mass"],
        radius=ctx.vars["radius"],
        charge=ctx.vars["charge"],
        field=ctx.vars["field"],
    )


@when("the charge-to-mass ratio is computed")
@catch
def compute_charge_to_mass_ratio(ctx):
    ctx.result = mf_lorentz.charge_to_mass_ratio(
        radius=ctx.vars["radius"],
        speed=ctx.vars["speed"],
        field=ctx.vars["field"],
    )


@when("the force on the current-carrying wire is computed")
@catch
def compute_wire_force(ctx):
    ctx.result = mf_current_force.force(
        current=ctx.vars["current"],
        length=ctx.vars["length"],
        field=ctx.vars["field"],
    )


@when("the current in the wire is computed")
@catch
def compute_wire_current(ctx):
    ctx.result = mf_current_force.current_from_force(
        force_magnitude=ctx.vars["force"],
        length=ctx.vars["length"],
        field=ctx.vars["field"],
    )


@when("the length of the wire is computed")
@catch
def compute_wire_length(ctx):
    ctx.result = mf_current_force.length_from_force(
        force_magnitude=ctx.vars["force"],
        current=ctx.vars["current"],
        field=ctx.vars["field"],
    )


@when("the magnetic field from the wire force is computed")
@catch
def compute_wire_field(ctx):
    ctx.result = mf_current_force.field_from_force(
        force_magnitude=ctx.vars["force"],
        current=ctx.vars["current"],
        length=ctx.vars["length"],
    )


@when("the magnetic moment of the current loop is computed")
@catch
def compute_magnetic_moment(ctx):
    ctx.result = mf_current_loop.magnetic_moment(
        turns=ctx.vars["turns"],
        current=ctx.vars["current"],
        area=ctx.vars["area"],
    )


@when("the torque on the current loop is computed")
@catch
def compute_loop_torque(ctx):
    ctx.result = mf_current_loop.torque(
        turns=ctx.vars["turns"],
        current=ctx.vars["current"],
        area=ctx.vars["area"],
        field=ctx.vars["field"],
    )


@when("the torque from the magnetic moment is computed")
@catch
def compute_torque_from_moment(ctx):
    ctx.result = mf_current_loop.torque_from_moment(
        moment=ctx.vars["moment"],
        field=ctx.vars["field"],
    )


@when("the area of the current loop is computed")
@catch
def compute_loop_area(ctx):
    ctx.result = mf_current_loop.area_from_torque(
        turns=ctx.vars["turns"],
        current=ctx.vars["current"],
        field=ctx.vars["field"],
        torque_magnitude=ctx.vars["torque"],
    )


@when("the Hall voltage is computed")
@catch
def compute_hall_voltage(ctx):
    ctx.result = mf_hall_effect.hall_voltage(
        current=ctx.vars["current"],
        field=ctx.vars["field"],
        carrier_density=ctx.vars["carrier_density"],
        carrier_charge=ctx.vars["carrier_charge"],
        thickness=ctx.vars["thickness"],
    )


@when("the Hall voltage from drift velocity is computed")
@catch
def compute_hall_voltage_from_drift(ctx):
    ctx.result = mf_hall_effect.hall_voltage_from_drift(
        drift_velocity=ctx.vars["drift_velocity"],
        field=ctx.vars["field"],
        width=ctx.vars["width"],
    )


@when("the carrier density from the Hall voltage is computed")
@catch
def compute_carrier_density(ctx):
    ctx.result = mf_hall_effect.carrier_density(
        current=ctx.vars["current"],
        field=ctx.vars["field"],
        carrier_charge=ctx.vars["carrier_charge"],
        thickness=ctx.vars["thickness"],
        voltage=ctx.vars["voltage"],
    )


@when("the drift velocity from the Hall voltage is computed")
@catch
def compute_drift_velocity(ctx):
    ctx.result = mf_hall_effect.drift_velocity_from_hall(
        voltage=ctx.vars["voltage"],
        field=ctx.vars["field"],
        width=ctx.vars["width"],
    )


# ------------------------------------- book 2, ch. 12 magnetic sources ------

@when("the magnetic field from the straight wire is computed")
@catch
def compute_straight_wire_field(ctx):
    ctx.result = ms_straight_wire.field(
        current=ctx.vars["current"],
        distance=ctx.vars["distance"],
    )


@when("the current in the straight wire is computed")
@catch
def compute_straight_wire_current(ctx):
    ctx.result = ms_straight_wire.current_from_field(
        field_magnitude=ctx.vars["field"],
        distance=ctx.vars["distance"],
    )


@when("the distance from the straight wire is computed")
@catch
def compute_straight_wire_distance(ctx):
    ctx.result = ms_straight_wire.distance_from_field(
        field_magnitude=ctx.vars["field"],
        current=ctx.vars["current"],
    )


@when("the magnetic field at the loop center is computed")
@catch
def compute_loop_center_field(ctx):
    ctx.result = ms_current_loop.field_at_center(
        current=ctx.vars["current"],
        radius=ctx.vars["radius"],
        turns=ctx.vars.get("turns", 1),
    )


@when("the magnetic field on the loop axis is computed")
@catch
def compute_loop_axis_field(ctx):
    ctx.result = ms_current_loop.field_on_axis(
        current=ctx.vars["current"],
        radius=ctx.vars["radius"],
        distance=ctx.vars["distance"],
        turns=ctx.vars.get("turns", 1),
    )


@when("the loop current from center field is computed")
@catch
def compute_loop_current(ctx):
    ctx.result = ms_current_loop.current_from_center_field(
        field_magnitude=ctx.vars["field"],
        radius=ctx.vars["radius"],
        turns=ctx.vars.get("turns", 1),
    )


@when("the loop radius from center field is computed")
@catch
def compute_loop_radius(ctx):
    ctx.result = ms_current_loop.radius_from_center_field(
        field_magnitude=ctx.vars["field"],
        current=ctx.vars["current"],
        turns=ctx.vars.get("turns", 1),
    )


@when("the solenoid field is computed")
@catch
def compute_solenoid_field(ctx):
    ctx.result = ms_ampere_law.solenoid_field(
        current=ctx.vars["current"],
        turns_per_length=ctx.vars["turns_per_length"],
    )


@when("the solenoid field from total turns is computed")
@catch
def compute_solenoid_field_total(ctx):
    ctx.result = ms_ampere_law.solenoid_field_from_total(
        current=ctx.vars["current"],
        turns=ctx.vars["turns"],
        length=ctx.vars["length"],
    )


@when("the solenoid current from field is computed")
@catch
def compute_solenoid_current(ctx):
    ctx.result = ms_ampere_law.solenoid_current_from_field(
        field_magnitude=ctx.vars["field"],
        turns_per_length=ctx.vars["turns_per_length"],
    )


@when("the toroid field is computed")
@catch
def compute_toroid_field(ctx):
    ctx.result = ms_ampere_law.toroid_field(
        current=ctx.vars["current"],
        turns=ctx.vars["turns"],
        radius=ctx.vars["radius"],
    )


@when("the toroid current from field is computed")
@catch
def compute_toroid_current(ctx):
    ctx.result = ms_ampere_law.toroid_current_from_field(
        field_magnitude=ctx.vars["field"],
        turns=ctx.vars["turns"],
        radius=ctx.vars["radius"],
    )


# ------------------------------------- book 2, ch. 13 electromagnetic induction

@when("the magnetic flux is computed")
@catch
def compute_magnetic_flux(ctx):
    kwargs = {
        "field": ctx.vars["field"],
        "area": ctx.vars["area"],
    }
    if "angle" in ctx.vars:
        kwargs["angle"] = ctx.vars["angle"]
    ctx.result = ei_faraday.flux(**kwargs)


@when("the induced emf from the field rate is computed")
@catch
def compute_emf_from_field_rate(ctx):
    ctx.result = ei_faraday.emf_from_field_rate(
        turns=ctx.vars["turns"],
        area=ctx.vars["area"],
        field_rate=ctx.vars["field_rate"],
    )


@when("the average emf from the flux change is computed")
@catch
def compute_emf_from_flux_change(ctx):
    ctx.result = ei_faraday.emf_from_flux_change(
        turns=ctx.vars["turns"],
        flux_initial=ctx.vars["flux_initial"],
        flux_final=ctx.vars["flux_final"],
        elapsed_time=ctx.vars["elapsed_time"],
    )


@when("the current from the induced emf is computed")
@catch
def compute_current_from_induced_emf(ctx):
    ctx.result = ei_faraday.current_from_emf(
        emf=ctx.vars["emf"],
        resistance=ctx.vars["resistance"],
    )


@when("the field rate for the heating power is computed")
@catch
def compute_field_rate_for_power(ctx):
    ctx.result = ei_faraday.field_rate_for_power(
        turns=ctx.vars["turns"],
        area=ctx.vars["area"],
        resistance=ctx.vars["resistance"],
        power=ctx.vars["power"],
    )


@when("the motional emf in the rod is computed")
@catch
def compute_motional_emf_rod(ctx):
    ctx.result = ei_motional.rod_emf(
        field=ctx.vars["field"],
        length=ctx.vars["length"],
        speed=ctx.vars["speed"],
    )


@when("the motional emf in the rotating rod is computed")
@catch
def compute_motional_emf_rotating_rod(ctx):
    ctx.result = ei_motional.rotating_rod_emf(
        field=ctx.vars["field"],
        radius=ctx.vars["radius"],
        angular_velocity=ctx.vars["angular_velocity"],
    )


@when("the peak emf of the rotating coil is computed")
@catch
def compute_rotating_coil_peak(ctx):
    ctx.result = ei_motional.rotating_coil_peak_emf(
        field=ctx.vars["field"],
        area=ctx.vars["area"],
        turns=ctx.vars["turns"],
        angular_velocity=ctx.vars["angular_velocity"],
    )


@when("the instantaneous emf of the rotating coil is computed")
@catch
def compute_rotating_coil_instantaneous(ctx):
    ctx.result = ei_motional.rotating_coil_emf(
        field=ctx.vars["field"],
        area=ctx.vars["area"],
        turns=ctx.vars["turns"],
        angular_velocity=ctx.vars["angular_velocity"],
        time=ctx.vars["time"],
    )


@when("the induced electric field from the flux rate is computed")
@catch
def compute_induced_field_from_flux_rate(ctx):
    ctx.result = ei_induced_field.induced_field_from_flux_rate(
        radius=ctx.vars["radius"],
        flux_rate=ctx.vars["flux_rate"],
    )


@when("the induced electric field inside the solenoid is computed")
@catch
def compute_induced_field_inside_solenoid(ctx):
    ctx.result = ei_induced_field.induced_field_inside_solenoid(
        radius=ctx.vars["radius"],
        solenoid_radius=ctx.vars["solenoid_radius"],
        turns_per_length=ctx.vars["turns_per_length"],
        current_rate=ctx.vars["current_rate"],
    )


@when("the induced electric field outside the solenoid is computed")
@catch
def compute_induced_field_outside_solenoid(ctx):
    ctx.result = ei_induced_field.induced_field_outside_solenoid(
        radius=ctx.vars["radius"],
        solenoid_radius=ctx.vars["solenoid_radius"],
        turns_per_length=ctx.vars["turns_per_length"],
        current_rate=ctx.vars["current_rate"],
    )


# ------------------------------------------------- ch. 4 kinematics 2D/3D ---

@when(parsers.re(r"^the displacement vector between the positions is computed$"))
@catch
def compute_displacement_vector(ctx):
    ctx.result = k2d_displacement.displacement(ctx.vars["r1"], ctx.vars["r2"])


@when(parsers.re(r"^the average velocity vector is computed$"))
@catch
def compute_average_velocity_vector(ctx):
    ctx.result = k2d_displacement.average_velocity(
        ctx.vars["r1"], ctx.vars["r2"], ctx.vars["t1"], ctx.vars["t2"]
    )


@when(parsers.re(r"^the instantaneous velocity vector at t = (?P<t>.+) is computed$"))
@catch
def compute_instantaneous_velocity_vector(ctx, t):
    t_q = q(t)
    comps = [instantaneous.velocity(ctx.vars[f"{c}_fn"], t_q) for c in ("x", "y")]
    if "z_fn" in ctx.vars:
        comps.append(instantaneous.velocity(ctx.vars["z_fn"], t_q))
    ctx.result = tuple(comps)


@when(parsers.re(r"^the average acceleration vector is computed$"))
@catch
def compute_average_acceleration_vector(ctx):
    ctx.result = k2d_acceleration.average_acceleration(
        ctx.vars["v1"], ctx.vars["v2"], ctx.vars["t1"], ctx.vars["t2"]
    )


@when(parsers.re(r"^the instantaneous acceleration vector at t = (?P<t>.+) is computed$"))
@catch
def compute_instantaneous_acceleration_vector(ctx, t):
    t_q = q(t)
    comps = [instantaneous.acceleration(ctx.vars[f"v{c}_fn"], t_q) for c in ("x", "y")]
    if "vz_fn" in ctx.vars:
        comps.append(instantaneous.acceleration(ctx.vars["vz_fn"], t_q))
    ctx.result = tuple(comps)


@when(parsers.re(r"^the acceleration is decomposed into tangential and radial components$"))
@catch
def decompose_acceleration(ctx):
    ctx.result = k2d_acceleration.decompose(
        ctx.vars["velocity"], ctx.vars["acceleration"]
    )


@when(parsers.re(r"^the projectile motion is solved$"))
@catch
def solve_projectile(ctx):
    height = ctx.vars.get("launch_height", Q_(0, "m"))
    g = ctx.vars.get("g", k2d_projectile.DEFAULT_G)
    ctx.result = {
        "time_of_flight": k2d_projectile.time_of_flight(
            ctx.vars["launch_speed"], ctx.vars["launch_angle"], g, height
        ),
        "max_height": k2d_projectile.max_height(
            ctx.vars["launch_speed"], ctx.vars["launch_angle"], g, height
        ),
        "range": k2d_projectile.range(
            ctx.vars["launch_speed"], ctx.vars["launch_angle"], g, height
        ),
    }


@when(parsers.re(r"^the projectile state at t = (?P<t>.+) is computed$"))
@catch
def compute_projectile_state(ctx, t):
    ctx.result = k2d_projectile.state(
        q(t),
        ctx.vars["launch_speed"],
        ctx.vars["launch_angle"],
        ctx.vars.get("g", k2d_projectile.DEFAULT_G),
        ctx.vars.get("launch_height", Q_(0, "m")),
    )


@when(parsers.re(r"^the trajectory height at x = (?P<x>.+) is computed$"))
@catch
def compute_trajectory_height(ctx, x):
    ctx.result = k2d_projectile.trajectory(
        q(x),
        ctx.vars["launch_speed"],
        ctx.vars["launch_angle"],
        ctx.vars.get("g", k2d_projectile.DEFAULT_G),
        ctx.vars.get("launch_height", Q_(0, "m")),
    )


@when(parsers.re(r"^the launch angles for the target range are computed$"))
@catch
def compute_launch_angles(ctx):
    ctx.result = k2d_projectile.angles_for_range(
        ctx.vars["target_range"],
        ctx.vars["launch_speed"],
        ctx.vars.get("g", k2d_projectile.DEFAULT_G),
    )


@when(parsers.re(r"^the circular motion is solved$"))
@catch
def solve_circular_motion(ctx):
    vars = ctx.vars
    omega = None
    if "period" in vars:
        omega = k2d_circular.angular_velocity(period=vars["period"])
    elif "rotational_speed" in vars:
        omega = k2d_circular.angular_velocity(rotational_speed=vars["rotational_speed"])
    elif "frequency" in vars:
        omega = k2d_circular.angular_velocity(frequency=vars["frequency"])
    elif "angular_velocity" in vars:
        omega = q(vars["angular_velocity"])

    speed = vars.get("speed")
    if speed is None and omega is not None and "radius" in vars:
        speed = k2d_circular.speed(vars["radius"], angular_velocity=omega)

    a_c = vars.get("centripetal_acceleration")
    if a_c is None and speed is not None and "radius" in vars:
        a_c = k2d_circular.centripetal_acceleration(vars["radius"], speed=speed)

    radius = vars.get("radius")
    if radius is None and a_c is not None:
        if omega is not None:
            radius = k2d_circular.radius(a_c, angular_velocity=omega)
        elif speed is not None:
            radius = k2d_circular.radius(a_c, speed=speed)

    if speed is None and omega is None and a_c is None:
        raise InsufficientDataError(
            "the circular motion needs a speed or an angular velocity "
            "(directly or via period, frequency or rotational_speed)"
        )

    result = {"radius": radius, "speed": speed, "centripetal_acceleration": a_c}
    result["angular_velocity"] = omega if omega is not None else (
        speed / radius if speed is not None and radius is not None else None
    )
    result["period"] = (
        k2d_circular.period(radius, speed)
        if radius is not None and speed is not None
        else (k2d_circular.TWO_PI / omega if omega is not None else None)
    )
    ctx.result = result


@when(parsers.re(r"^the crossing with a straight-across heading is computed$"))
@catch
def compute_crossing_straight_heading(ctx):
    ctx.result = k2d_relative.crossing_with_straight_heading(
        ctx.vars["boat_speed"], ctx.vars["current_speed"], ctx.vars["river_width"]
    )


@when(parsers.re(r"^the straight-across heading is computed$"))
@catch
def compute_straight_crossing_heading(ctx):
    ctx.result = k2d_relative.straight_crossing_heading(
        ctx.vars["boat_speed"], ctx.vars["current_speed"], ctx.vars["river_width"]
    )


@when(parsers.re(r"^the total velocity is computed$"))
@catch
def compute_total_velocity(ctx):
    ctx.result = k2d_relative.compose(ctx.vars["velocity1"], ctx.vars["velocity2"])


@when(parsers.re(r"^the relative velocity is computed$"))
@catch
def compute_relative_velocity_2d(ctx):
    ctx.result = k2d_relative.difference(ctx.vars["velocity1"], ctx.vars["velocity2"])


# ------------------------------------------------- ch. 5 Newton's laws ----

@when(parsers.re(r"^the net force is computed$"))
@catch
def compute_net_force(ctx):
    ctx.result = nl_forces.net_force(ctx.vars["forces"])


@when(parsers.re(r"^the balancing force is computed$"))
@catch
def compute_balancing_force(ctx):
    ctx.result = nl_forces.balancing_force(ctx.vars["forces"])


@when(parsers.re(r"^the acceleration is computed$"))
@catch
def compute_acceleration_ch5(ctx):
    ctx.result = nl_second_law.acceleration(ctx.vars["net_force"], ctx.vars["mass"])


@when(parsers.re(r"^the force is computed with uncertainty propagation$"))
@catch
def compute_force_with_uncertainty(ctx):
    ctx.result = nl_second_law.force(ctx.vars["mass"], ctx.vars["acceleration"])


@when(parsers.re(r"^the mass is computed$"))
@catch
def compute_mass_ch5(ctx):
    ctx.result = nl_second_law.mass(ctx.vars["net_force"], ctx.vars["acceleration"])


@when(parsers.re(r"^the acceleration vector is computed$"))
@catch
def compute_acceleration_vector(ctx):
    ctx.result = nl_second_law.acceleration(ctx.vars["net_force"], ctx.vars["mass"])


@when(parsers.re(r"^the acceleration of the system is computed$"))
@catch
def compute_system_acceleration(ctx):
    ctx.result = nl_second_law.system_acceleration(
        ctx.vars["net_force"], ctx.vars["masses"]
    )


@when(parsers.re(r"^the weight is computed$"))
@catch
def compute_weight(ctx):
    ctx.result = nl_weight.weight(ctx.vars["mass"], ctx.vars.get("g"))


@when(parsers.re(r"^the mass from the weight is computed$"))
@catch
def compute_mass_from_weight(ctx):
    ctx.result = nl_weight.mass_from_weight(ctx.vars["weight"])


@when(parsers.re(r"^the lifting force is computed$"))
@catch
def compute_lifting_force(ctx):
    ctx.result = nl_weight.lifting_force(
        ctx.vars["weight"], ctx.vars.get("acceleration", Q_(0.0, "m/s**2"))
    )


@when(parsers.re(r"^the lifting acceleration is computed$"))
@catch
def compute_lifting_acceleration(ctx):
    ctx.result = nl_weight.acceleration_from_lifting(
        ctx.vars["weight"], ctx.vars["lifting_force"]
    )


@when(parsers.re(r"^the apparent weight is computed$"))
@catch
def compute_apparent_weight(ctx):
    ctx.result = nl_weight.apparent_weight(
        ctx.vars["mass"], ctx.vars["acceleration"]
    )


@when(parsers.re(r"^the weight components on the incline are computed$"))
@catch
def compute_weight_components(ctx):
    ctx.result = nl_incline.weight_components(ctx.vars["mass"], ctx.vars["angle"])


@when(parsers.re(r"^the normal force is computed$"))
@catch
def compute_normal_force(ctx):
    ctx.result = nl_incline.normal_force(
        ctx.vars["mass"], ctx.vars.get("angle", Q_(0.0, "degree"))
    )


@when(parsers.re(r"^the incline acceleration is computed$"))
@catch
def compute_incline_acceleration(ctx):
    ctx.result = nl_incline.incline_acceleration(
        ctx.vars["mass"],
        ctx.vars["angle"],
        ctx.vars.get("opposing_force", Q_(0.0, "N")),
    )


@when(parsers.re(r"^the ramp acceleration is computed$"))
@catch
def compute_ramp_acceleration(ctx):
    ctx.result = nl_incline.ramp_acceleration(
        ctx.vars["applied_force"],
        ctx.vars["mass"],
        ctx.vars["angle"],
        ctx.vars.get("opposing_force", Q_(0.0, "N")),
    )


@when(parsers.re(r"^the tension is computed$"))
@catch
def compute_tension(ctx):
    ctx.result = nl_tension.vertical_tension(
        ctx.vars["mass"], ctx.vars.get("acceleration", Q_(0.0, "m/s**2"))
    )


@when(parsers.re(
    r"^the cable tensions with both people and with one person are computed$"
))
@catch
def compute_cable_tensions(ctx):
    m, mp, a = (
        ctx.vars["elevator_mass"],
        ctx.vars["person_mass"],
        ctx.vars["acceleration"],
    )
    both = nl_tension.vertical_tension(m + 2 * mp, a)
    one = nl_tension.vertical_tension(m + mp, a)
    ctx.result = {"both": both, "one": one, "difference": both - one}


@when(parsers.re(r"^the spring force is computed$"))
@catch
def compute_spring_force(ctx):
    ctx.result = nl_spring.spring_force(
        ctx.vars["spring_constant"], ctx.vars["stretch"]
    )


@when(parsers.re(r"^the spring stretch is computed$"))
@catch
def compute_spring_stretch(ctx):
    ctx.result = nl_spring.spring_stretch(
        ctx.vars["spring_constant"], ctx.vars["spring_force"]
    )


@when(parsers.re(r"^the spring force between the two people is computed$"))
@catch
def compute_spring_force_between_people(ctx):
    ctx.result = nl_spring.spring_force_between_ends(
        ctx.vars["spring_constant"],
        ctx.vars["displacement_a"],
        ctx.vars["displacement_b"],
    )


@when(parsers.re(r"^the pushed-row forces are computed$"))
@catch
def compute_pushed_row(ctx):
    ctx.result = nl_third_law.pushed_row(ctx.vars["applied_force"], ctx.vars["masses"])


@when(parsers.re(r"^the net force on the front block is computed$"))
@catch
def compute_front_block_net_force(ctx):
    # The front block feels only the contact force behind it, so by the
    # second law its net force must be m_front * a — a third-law check.
    ctx.front_net_force = ctx.vars["masses"][-1] * ctx.result["acceleration"]


# ------------------------------------- ch. 6 Newton's law applications ----

def _na_motion_kwargs(ctx):
    return {
        key: ctx.vars[key]
        for key in ("speed", "angular_velocity", "period", "frequency", "rotational_speed")
        if key in ctx.vars
    }


@when(parsers.re(r"^the suspended wire tensions are computed$"))
@catch
def compute_suspended_wire_tensions(ctx):
    ctx.result = na_connected.suspended_tensions(
        ctx.vars["mass"],
        ctx.vars["left_angle"],
        ctx.vars["right_angle"],
        ctx.vars.get("g"),
    )


@when(parsers.re(r"^the attached-block motion is computed$"))
@catch
def compute_attached_block_motion(ctx):
    ctx.result = na_connected.attached_blocks(
        ctx.vars["surface_mass"], ctx.vars["hanging_mass"], ctx.vars.get("g")
    )


@when(parsers.re(r"^the Atwood machine is solved$"))
@catch
def compute_atwood_machine(ctx):
    ctx.result = na_connected.atwood_machine(
        ctx.vars["mass1"], ctx.vars["mass2"], ctx.vars.get("g")
    )


@when(parsers.re(r"^the kinetic friction force is computed$"))
@catch
def compute_kinetic_friction(ctx):
    ctx.result = na_friction.kinetic_force(
        ctx.vars["normal_force"], ctx.vars["coefficient"]
    )


@when(parsers.re(r"^the maximum static friction is computed$"))
@catch
def compute_maximum_static_friction(ctx):
    ctx.result = na_friction.static_maximum(
        ctx.vars["normal_force"], ctx.vars["coefficient"]
    )


@when(parsers.re(r"^the static friction force is computed$"))
@catch
def compute_static_friction(ctx):
    ctx.result = na_friction.static_force(
        ctx.vars["required_force"],
        ctx.vars["normal_force"],
        ctx.vars["coefficient"],
    )


@when(parsers.re(r"^the friction response is computed$"))
@catch
def compute_friction_response(ctx):
    ctx.result = na_friction.friction_response(
        ctx.vars["required_force"],
        ctx.vars["normal_force"],
        ctx.vars["static_coefficient"],
        ctx.vars["kinetic_coefficient"],
    )


@when(parsers.re(r"^the incline acceleration with friction is computed$"))
@catch
def compute_friction_incline_acceleration(ctx):
    ctx.result = na_friction.incline_acceleration(
        ctx.vars["mass"],
        ctx.vars["angle"],
        ctx.vars["coefficient"],
        ctx.vars.get("g"),
    )


@when(parsers.re(r"^the centripetal force is computed$"))
@catch
def compute_centripetal_force(ctx):
    ctx.result = na_centripetal.force(
        mass=ctx.vars["mass"],
        radius=ctx.vars["radius"],
        **_na_motion_kwargs(ctx),
    )


@when(parsers.re(r"^the circular radius from force is computed$"))
@catch
def compute_circular_radius_from_force(ctx):
    ctx.result = na_centripetal.radius_from_force(
        force=ctx.vars["force"],
        mass=ctx.vars["mass"],
        **_na_motion_kwargs(ctx),
    )


@when(parsers.re(r"^the minimum static coefficient for the curve is computed$"))
@catch
def compute_curve_coefficient(ctx):
    ctx.result = na_centripetal.unbanked_curve_coefficient(
        mass=ctx.vars["mass"],
        radius=ctx.vars["radius"],
        speed=ctx.vars["speed"],
        g=ctx.vars.get("g"),
    )


@when(parsers.re(r"^the banked curve angle is computed$"))
@catch
def compute_banked_curve_angle(ctx):
    ctx.result = na_centripetal.banked_angle(
        radius=ctx.vars["radius"], speed=ctx.vars["speed"], g=ctx.vars.get("g")
    )


@when(parsers.re(r"^the linear drag force is computed$"))
@catch
def compute_linear_drag(ctx):
    ctx.result = na_drag.linear_force(ctx.vars["speed"], ctx.vars["drag_coefficient"])


@when(parsers.re(r"^the quadratic drag force is computed$"))
@catch
def compute_quadratic_drag(ctx):
    ctx.result = na_drag.quadratic_force(
        ctx.vars["speed"],
        ctx.vars["air_density"],
        ctx.vars["drag_coefficient"],
        ctx.vars["area"],
    )


@when(parsers.re(r"^the Stokes drag force is computed$"))
@catch
def compute_stokes_drag(ctx):
    ctx.result = na_drag.stokes_force(
        ctx.vars["speed"], ctx.vars["radius"], ctx.vars["viscosity"]
    )


@when(parsers.re(r"^the linear terminal speed is computed$"))
@catch
def compute_linear_terminal_speed(ctx):
    ctx.result = na_drag.terminal_speed_linear(
        ctx.vars["mass"], ctx.vars["drag_coefficient"], ctx.vars.get("g")
    )


@when(parsers.re(r"^the quadratic terminal speed is computed$"))
@catch
def compute_quadratic_terminal_speed(ctx):
    ctx.result = na_drag.terminal_speed_quadratic(
        ctx.vars["mass"],
        ctx.vars["air_density"],
        ctx.vars["drag_coefficient"],
        ctx.vars["area"],
        ctx.vars.get("g"),
    )


@when(parsers.re(r"^the Stokes terminal speed is computed$"))
@catch
def compute_stokes_terminal_speed(ctx):
    ctx.result = na_drag.terminal_speed_stokes(
        ctx.vars["mass"], ctx.vars["radius"], ctx.vars["viscosity"], ctx.vars.get("g")
    )


@when(parsers.re(r"^the linear decay velocity is computed$"))
@catch
def compute_linear_decay_velocity(ctx):
    ctx.result = na_drag.linear_decay_velocity(
        ctx.vars["initial_speed"],
        ctx.vars["drag_coefficient"],
        ctx.vars["mass"],
        ctx.vars["t"],
    )


@when(parsers.re(r"^the linear decay position is computed$"))
@catch
def compute_linear_decay_position(ctx):
    ctx.result = na_drag.linear_decay_position(
        ctx.vars["initial_speed"],
        ctx.vars["drag_coefficient"],
        ctx.vars["mass"],
        ctx.vars["t"],
    )


@when(parsers.re(r"^the linear fall velocity is computed$"))
@catch
def compute_linear_fall_velocity(ctx):
    ctx.result = na_drag.linear_fall_velocity(
        mass=ctx.vars["mass"],
        drag_coefficient=ctx.vars["drag_coefficient"],
        t=ctx.vars["t"],
        initial_speed=ctx.vars.get("initial_speed", "0 m/s"),
        g=ctx.vars.get("g"),
    )


# ------------------------------------- ch. 7 Work and kinetic energy ----

@when(parsers.re(r"^the work of a constant force is computed$"))
@catch
def compute_constant_work(ctx):
    ctx.result = we_work.constant(
        ctx.vars["force"],
        ctx.vars["displacement"],
        ctx.vars.get("angle", "0 degree"),
    )


@when(parsers.re(r"^the work of a vector force is computed$"))
@catch
def compute_vector_work(ctx):
    ctx.result = we_work.vector(ctx.vars["force"], ctx.vars["displacement"])


@when(parsers.re(r"^the work of a variable force is computed$"))
@catch
def compute_variable_work(ctx):
    ctx.result = we_work.variable(
        ctx.vars["force_fn"], ctx.vars["initial_position"], ctx.vars["final_position"]
    )


@when(parsers.re(r"^the work of gravity is computed$"))
@catch
def compute_gravitational_work(ctx):
    ctx.result = we_work.gravitational(
        ctx.vars["weight"], ctx.vars["vertical_displacement"]
    )


@when(parsers.re(r"^the work of friction is computed$"))
@catch
def compute_friction_work(ctx):
    ctx.result = we_work.friction(
        ctx.vars["normal_force"], ctx.vars["coefficient"], ctx.vars["path_length"]
    )


@when(parsers.re(r"^the spring constant is inferred from the work$"))
@catch
def compute_spring_constant_from_work(ctx):
    ctx.result = we_work.spring_constant_from_work(
        ctx.vars["work_required"], ctx.vars["stretch"]
    )


@when(parsers.re(r"^the work required to stretch the spring is computed$"))
@catch
def compute_spring_work_required(ctx):
    ctx.result = we_work.spring_required(
        ctx.vars["spring_constant"],
        ctx.vars["initial_position"],
        ctx.vars["final_position"],
    )


@when(parsers.re(r"^the translational kinetic energy is computed$"))
@catch
def compute_translational_kinetic_energy(ctx):
    ctx.result = we_energy.kinetic(ctx.vars["mass"], ctx.vars["speed"])


@when(parsers.re(r"^the kinetic energy from momentum is computed$"))
@catch
def compute_kinetic_energy_from_momentum(ctx):
    ctx.result = we_energy.from_momentum(ctx.vars["mass"], ctx.vars["momentum"])


@when(parsers.re(r"^the system kinetic energy is computed$"))
@catch
def compute_system_kinetic_energy(ctx):
    ctx.result = we_energy.system(ctx.vars["masses"], ctx.vars["speeds"])


@when(parsers.re(r"^the relative kinetic energy is computed$"))
@catch
def compute_relative_kinetic_energy(ctx):
    ctx.result = we_energy.relative(
        ctx.vars["mass"], ctx.vars["velocity"], ctx.vars["frame_velocity"]
    )


@when(parsers.re(r"^the final speed from the work-energy theorem is computed$"))
@catch
def compute_final_speed_from_work(ctx):
    ctx.result = we_theorem.final_speed(
        ctx.vars["mass"], ctx.vars["initial_speed"], ctx.vars["net_work"]
    )


@when(parsers.re(r"^the average stopping force is computed$"))
@catch
def compute_average_stopping_force(ctx):
    ctx.result = we_theorem.average_stopping_force(
        ctx.vars["mass"], ctx.vars["initial_speed"], ctx.vars["stopping_distance"]
    )


@when(parsers.re(r"^the wind work from the work-energy theorem is computed$"))
@catch
def compute_wind_work(ctx):
    gravitational_work = we_work.gravitational(
        weight=ctx.vars["mass"] * ctx.vars["g"],
        vertical_displacement=ctx.vars["height_change"],
    )
    ctx.result = we_theorem.net_work(
        ctx.vars["mass"], ctx.vars["initial_speed"], ctx.vars["final_speed"]
    ) - gravitational_work


@when(parsers.re(r"^the thermal energy from the work-energy theorem is computed$"))
@catch
def compute_thermal_energy(ctx):
    gravitational_work = we_work.gravitational(
        weight=ctx.vars["mass"] * ctx.vars["g"],
        vertical_displacement=-ctx.vars["height_drop"],
    )
    ctx.result = gravitational_work - we_theorem.net_work(
        ctx.vars["mass"], ctx.vars["initial_speed"], ctx.vars["final_speed"]
    )


@when(parsers.re(r"^the average power is computed$"))
@catch
def compute_average_power(ctx):
    ctx.result = we_power.average(ctx.vars["work"], ctx.vars["elapsed_time"])


@when(parsers.re(r"^the instantaneous power is computed$"))
@catch
def compute_instantaneous_power(ctx):
    ctx.result = we_power.instantaneous(ctx.vars["force"], ctx.vars["velocity"])


@when(parsers.re(r"^the work from constant power is computed$"))
@catch
def compute_work_from_constant_power(ctx):
    ctx.result = we_power.work(ctx.vars["power"], ctx.vars["elapsed_time"])


# ------------------------------------- ch. 9 momentum and collisions ----

@when(parsers.re(r"^the linear momentum is computed$"))
@catch
def compute_linear_momentum(ctx):
    ctx.result = lm_momentum.momentum(ctx.vars["mass"], ctx.vars["velocity"])


@when(parsers.re(r"^the total linear momentum is computed$"))
@catch
def compute_total_linear_momentum(ctx):
    ctx.result = lm_momentum.total(ctx.vars["masses"], ctx.vars["velocities"])


@when(parsers.re(r"^the momentum change is computed$"))
@catch
def compute_momentum_change(ctx):
    ctx.result = lm_momentum.change(
        ctx.vars["mass"], ctx.vars["initial_velocity"], ctx.vars["final_velocity"]
    )


@when(parsers.re(r"^the constant impulse is computed$"))
@catch
def compute_constant_impulse(ctx):
    ctx.result = lm_impulse.constant(ctx.vars["force"], ctx.vars["elapsed_time"])


@when(parsers.re(r"^the variable impulse is computed$"))
@catch
def compute_variable_impulse(ctx):
    ctx.result = lm_impulse.variable(
        ctx.vars["force_fn"], ctx.vars["initial_time"], ctx.vars["final_time"]
    )


@when(parsers.re(r"^the impulse from the momentum change is computed$"))
@catch
def compute_impulse_from_change(ctx):
    ctx.result = lm_impulse.from_change(
        ctx.vars["initial_momentum"], ctx.vars["final_momentum"]
    )


@when(parsers.re(r"^the average force from impulse is computed$"))
@catch
def compute_average_force(ctx):
    ctx.result = lm_impulse.average_force(
        ctx.vars["impulse"], ctx.vars["elapsed_time"]
    )


@when(parsers.re(r"^the average force from the momentum change is computed$"))
@catch
def compute_average_force_from_change(ctx):
    ctx.result = lm_impulse.average_force_from_change(
        ctx.vars["mass"],
        ctx.vars["initial_velocity"],
        ctx.vars["final_velocity"],
        ctx.vars["elapsed_time"],
    )


@when(parsers.re(r"^the kinetic energy change is computed$"))
@catch
def compute_kinetic_energy_change(ctx):
    ctx.result = lm_collisions.kinetic_energy_change(
        ctx.vars["masses"],
        ctx.vars["initial_velocities"],
        ctx.vars["final_velocities"],
    )


@when(parsers.re(r"^the perfectly inelastic collision is solved$"))
@catch
def solve_perfectly_inelastic(ctx):
    result = lm_collisions.perfectly_inelastic(
        ctx.vars["masses"], ctx.vars["initial_velocities"]
    )
    ctx.result = result["velocity"]
    ctx.energy_loss = result["kinetic_energy_loss"]


@when(parsers.re(r"^the elastic one-dimensional collision is solved$"))
@catch
def solve_elastic_1d(ctx):
    ctx.result = lm_collisions.elastic_1d(
        ctx.vars["mass1"],
        ctx.vars["mass2"],
        ctx.vars["initial_velocity1"],
        ctx.vars["initial_velocity2"],
    )


@when(parsers.re(r"^the two-body explosion is solved$"))
@catch
def solve_two_body_explosion(ctx):
    result = lm_collisions.explosion_from_energy(
        ctx.vars["masses"], ctx.vars["total_kinetic_energy"]
    )
    ctx.result = result["velocities"]
    ctx.energy_pair = result["kinetic_energies"]


@when(parsers.re(r"^the unknown final velocity is computed$"))
@catch
def compute_unknown_final_velocity(ctx):
    ctx.result = lm_collisions.remaining_velocity(
        ctx.vars["masses"],
        ctx.vars["initial_velocities"],
        ctx.vars["final_masses"],
        ctx.vars["final_velocities"],
    )


@when(parsers.re(r"^the center of mass position is computed$"))
@catch
def compute_center_of_mass_position(ctx):
    ctx.result = lm_center_of_mass.position(ctx.vars["masses"], ctx.vars["positions"])


@when(parsers.re(r"^the center of mass velocity is computed$"))
@catch
def compute_center_of_mass_velocity(ctx):
    ctx.result = lm_center_of_mass.velocity(ctx.vars["masses"], ctx.vars["velocities"])


@when(parsers.re(r"^the center of mass acceleration is computed$"))
@catch
def compute_center_of_mass_acceleration(ctx):
    ctx.result = lm_center_of_mass.acceleration(
        ctx.vars["net_force"], ctx.vars["masses"]
    )


@when(parsers.re(r"^the continuous center of mass position is computed$"))
@catch
def compute_continuous_center_of_mass(ctx):
    ctx.result = lm_center_of_mass.continuous_position(
        ctx.vars["density"], ctx.vars["initial_position"], ctx.vars["final_position"]
    )


@when(parsers.re(r"^the rocket thrust is computed$"))
@catch
def compute_rocket_thrust(ctx):
    ctx.result = lm_rocket.thrust(ctx.vars["mass_flow_rate"], ctx.vars["exhaust_speed"])


@when(parsers.re(r"^the rocket delta-v is computed$"))
@catch
def compute_rocket_delta_v(ctx):
    ctx.result = lm_rocket.delta_v(
        ctx.vars["initial_mass"], ctx.vars["final_mass"], ctx.vars["exhaust_speed"]
    )


@when(parsers.re(r"^the rocket delta-v with gravity is computed$"))
@catch
def compute_rocket_delta_v_gravity(ctx):
    ctx.result = lm_rocket.delta_v_with_gravity(
        ctx.vars["initial_mass"],
        ctx.vars["final_mass"],
        ctx.vars["exhaust_speed"],
        ctx.vars["burn_time"],
        ctx.vars.get("g", Q_(9.81, "m/s**2")),
    )


@when(parsers.re(r"^the rocket acceleration is computed$"))
@catch
def compute_rocket_acceleration(ctx):
    ctx.result = lm_rocket.acceleration(
        ctx.vars["initial_mass"],
        ctx.vars["mass_flow_rate"],
        ctx.vars["exhaust_speed"],
        ctx.vars["t"],
        ctx.vars["burn_time"],
    )


# ------------------------------------- ch. 10 fixed-axis rotation ------------

@when(parsers.re(r"^the angular displacement is computed$"))
@catch
def compute_angular_displacement(ctx):
    ctx.result = rot_variables.angular_displacement(
        ctx.vars["initial_angle"], ctx.vars["final_angle"]
    )


@when(parsers.re(r"^the average angular velocity is computed$"))
@catch
def compute_average_angular_velocity(ctx):
    ctx.result = rot_variables.average_angular_velocity(
        ctx.vars["initial_angle"], ctx.vars["final_angle"], ctx.vars["elapsed_time"]
    )


@when(parsers.re(r"^the average angular acceleration is computed$"))
@catch
def compute_average_angular_acceleration(ctx):
    ctx.result = rot_variables.average_angular_acceleration(
        ctx.vars["initial_angular_velocity"],
        ctx.vars["final_angular_velocity"],
        ctx.vars["elapsed_time"],
    )


@when(parsers.re(r"^the revolutions are computed$"))
@catch
def compute_revolutions(ctx):
    ctx.result = rot_variables.revolutions(ctx.vars["angle"])


@when(parsers.re(r"^the rotational motion is solved$"))
@catch
def solve_rotational_motion(ctx):
    kwargs = {key: ctx.vars[key] for key in ROTATION_KEYS if key in ctx.vars}
    _store_solution(ctx, rot_constant_acceleration.solve(**kwargs))


@when(parsers.re(r"^all roots of the rotational motion are computed$"))
@catch
def solve_rotational_motion_all_roots(ctx):
    kwargs = {key: ctx.vars[key] for key in ROTATION_KEYS if key in ctx.vars}
    _store_solution(ctx, rot_constant_acceleration.solve(all_roots=True, **kwargs))


@when(parsers.re(r"^the arc length is computed$"))
@catch
def compute_arc_length(ctx):
    ctx.result = rot_translational.arc_length(ctx.vars["radius"], ctx.vars["angle"])


@when(parsers.re(r"^the tangential speed is computed$"))
@catch
def compute_tangential_speed(ctx):
    ctx.result = rot_translational.tangential_speed(
        ctx.vars["radius"], ctx.vars["angular_velocity"]
    )


@when(parsers.re(r"^the total rotational acceleration is computed$"))
@catch
def compute_total_rotational_acceleration(ctx):
    alpha = rot_variables.average_angular_acceleration(
        ctx.vars["initial_angular_velocity"],
        ctx.vars["final_angular_velocity"],
        ctx.vars["elapsed_time"],
    )
    omega = ctx.vars["initial_angular_velocity"] + alpha * ctx.vars["evaluation_time"]
    ctx.result = rot_translational.total_acceleration(
        ctx.vars["radius"], omega, alpha
    )


@when(parsers.re(r"^the centrifuge radius is computed$"))
@catch
def compute_centrifuge_radius(ctx):
    omega = k2d_circular.angular_velocity(
        rotational_speed=ctx.vars["rotational_speed"]
    )
    ctx.result = rot_translational.radius_from_acceleration(
        ctx.vars["centripetal_acceleration"], omega
    )


@when(parsers.re(r"^the particle moment of inertia is computed$"))
@catch
def compute_particle_moment_of_inertia(ctx):
    ctx.result = rot_inertia.point_masses(ctx.vars["masses"], ctx.vars["distances"])


@when(parsers.re(r"^the rotational kinetic energy is computed$"))
@catch
def compute_rotational_kinetic_energy(ctx):
    ctx.result = rot_inertia.rotational_kinetic_energy(
        ctx.vars["moment_of_inertia"], ctx.vars["angular_velocity"]
    )


@when(parsers.re(r"^the angular velocity from energy is computed$"))
@catch
def compute_angular_velocity_from_energy(ctx):
    ctx.result = rot_inertia.angular_velocity_from_energy(
        ctx.vars["moment_of_inertia"], ctx.vars["rotational_kinetic_energy"]
    )


@when(parsers.re(r"^the angular velocity after energy loss is computed$"))
@catch
def compute_angular_velocity_after_energy_loss(ctx):
    ctx.result = rot_inertia.angular_velocity_after_energy_loss(
        ctx.vars["moment_of_inertia"],
        ctx.vars["initial_angular_velocity"],
        ctx.vars["energy_lost"],
    )


@when(parsers.re(r"^the rod center moment of inertia is computed$"))
@catch
def compute_rod_center_inertia(ctx):
    ctx.result = rot_inertia.rod_about_center(ctx.vars["mass"], ctx.vars["length"])


@when(parsers.re(r"^the rod end moment of inertia is computed$"))
@catch
def compute_rod_end_inertia(ctx):
    ctx.result = rot_inertia.rod_about_end(ctx.vars["mass"], ctx.vars["length"])


@when(parsers.re(r"^the solid cylinder moment of inertia is computed$"))
@catch
def compute_solid_cylinder_inertia(ctx):
    ctx.result = rot_inertia.solid_cylinder(ctx.vars["mass"], ctx.vars["radius"])


@when(parsers.re(r"^the hollow cylinder moment of inertia is computed$"))
@catch
def compute_hollow_cylinder_inertia(ctx):
    ctx.result = rot_inertia.hollow_cylinder(
        ctx.vars["mass"], ctx.vars["inner_radius"], ctx.vars["outer_radius"]
    )


@when(parsers.re(r"^the solid sphere moment of inertia is computed$"))
@catch
def compute_solid_sphere_inertia(ctx):
    ctx.result = rot_inertia.solid_sphere(ctx.vars["mass"], ctx.vars["radius"])


@when(parsers.re(r"^the hollow sphere moment of inertia is computed$"))
@catch
def compute_hollow_sphere_inertia(ctx):
    ctx.result = rot_inertia.hollow_sphere(ctx.vars["mass"], ctx.vars["radius"])


@when(parsers.re(r"^the shifted moment of inertia is computed$"))
@catch
def compute_shifted_inertia(ctx):
    ctx.result = rot_inertia.parallel_axis(
        ctx.vars["moment_of_inertia"], ctx.vars["mass"], ctx.vars["distance"]
    )


@when(parsers.re(r"^the compound moment of inertia is computed$"))
@catch
def compute_compound_inertia(ctx):
    ctx.result = rot_inertia.compound(ctx.vars["moments_of_inertia"])


@when(parsers.re(r"^the torque magnitude is computed$"))
@catch
def compute_torque_magnitude(ctx):
    ctx.result = rot_torque.magnitude(
        ctx.vars["lever_arm"], ctx.vars["force"], ctx.vars["angle"]
    )


@when(parsers.re(r"^the vector torque is computed$"))
@catch
def compute_vector_torque(ctx):
    ctx.result = rot_torque.vector(ctx.vars["position"], ctx.vars["force"])


@when(parsers.re(r"^the net torque is computed$"))
@catch
def compute_net_torque(ctx):
    ctx.result = rot_torque.net(ctx.vars["torques"])


@when(parsers.re(r"^the rotational angular acceleration is computed$"))
@catch
def compute_rotational_angular_acceleration(ctx):
    ctx.result = rot_dynamics.angular_acceleration(
        ctx.vars["net_torque"], ctx.vars["moment_of_inertia"]
    )


@when(parsers.re(r"^the required torque is computed$"))
@catch
def compute_required_torque(ctx):
    ctx.result = rot_dynamics.required_torque(
        ctx.vars["moment_of_inertia"], ctx.vars["angular_acceleration"]
    )


@when(parsers.re(r"^the rotational work is computed$"))
@catch
def compute_rotational_work(ctx):
    ctx.result = rot_work_power.work(
        ctx.vars["torque"], ctx.vars["angular_displacement"]
    )


@when(parsers.re(r"^the rotational work from energy is computed$"))
@catch
def compute_rotational_work_from_energy(ctx):
    ctx.result = rot_work_power.work_from_energy(
        ctx.vars["moment_of_inertia"],
        ctx.vars["initial_angular_velocity"],
        ctx.vars["final_angular_velocity"],
    )


@when(parsers.re(r"^the rotational power is computed$"))
@catch
def compute_rotational_power(ctx):
    ctx.result = rot_work_power.power(
        ctx.vars["torque"], ctx.vars["angular_velocity"]
    )


@when(parsers.re(r"^the average rotational power is computed$"))
@catch
def compute_average_rotational_power(ctx):
    ctx.result = rot_work_power.average_power(
        ctx.vars["work"], ctx.vars["elapsed_time"]
    )


# ------------------------------------- ch. 11 angular momentum ---------------

@when(parsers.re(r"^the rolling center-of-mass velocity is computed$"))
@catch
def compute_rolling_center_of_mass_velocity(ctx):
    ctx.result = am_rolling.center_of_mass_velocity(
        ctx.vars["radius"], ctx.vars["angular_velocity"]
    )


@when(parsers.re(r"^the rolling angular velocity is computed$"))
@catch
def compute_rolling_angular_velocity(ctx):
    ctx.result = am_rolling.angular_velocity_from_velocity(
        ctx.vars["radius"], ctx.vars["center_of_mass_velocity"]
    )


@when(parsers.re(r"^the rolling center-of-mass acceleration is computed$"))
@catch
def compute_rolling_center_of_mass_acceleration(ctx):
    ctx.result = am_rolling.center_of_mass_acceleration(
        ctx.vars["radius"], ctx.vars["angular_acceleration"]
    )


@when(parsers.re(r"^the rolling center-of-mass displacement is computed$"))
@catch
def compute_rolling_center_of_mass_displacement(ctx):
    ctx.result = am_rolling.center_of_mass_displacement(
        ctx.vars["radius"], ctx.vars["angle"]
    )


@when(parsers.re(r"^the rolling kinetic energy is computed$"))
@catch
def compute_rolling_kinetic_energy(ctx):
    ctx.result = am_rolling.kinetic_energy(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["center_of_mass_velocity"],
    )


@when(parsers.re(r"^the rolling speed from height is computed$"))
@catch
def compute_rolling_speed_from_height(ctx):
    ctx.result = am_rolling.speed_from_height(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["height"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the rolling incline acceleration is computed$"))
@catch
def compute_rolling_incline_acceleration(ctx):
    ctx.result = am_rolling.incline_acceleration(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["incline_angle"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the rolling static friction is computed$"))
@catch
def compute_rolling_static_friction(ctx):
    ctx.result = am_rolling.static_friction(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["incline_angle"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the slipping incline accelerations are computed$"))
@catch
def compute_slipping_incline_accelerations(ctx):
    ctx.result = am_rolling.slipping_incline_accelerations(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["incline_angle"],
        ctx.vars["kinetic_coefficient"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the horizontal slipping accelerations are computed$"))
@catch
def compute_horizontal_slipping_accelerations(ctx):
    ctx.result = am_rolling.horizontal_slipping_accelerations(
        ctx.vars["mass"],
        ctx.vars["radius"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["initial_velocity"],
        ctx.vars["initial_angular_velocity"],
        ctx.vars["kinetic_coefficient"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the particle angular momentum is computed$"))
@catch
def compute_particle_angular_momentum(ctx):
    ctx.result = am_momentum.particle(
        ctx.vars["position"], ctx.vars["linear_momentum"]
    )


@when(parsers.re(r"^the particle angular momentum from motion is computed$"))
@catch
def compute_particle_angular_momentum_from_motion(ctx):
    ctx.result = am_momentum.from_motion(
        ctx.vars["position"], ctx.vars["mass"], ctx.vars["velocity"]
    )


@when(parsers.re(r"^the particle angular momentum magnitude is computed$"))
@catch
def compute_particle_angular_momentum_magnitude(ctx):
    ctx.result = am_momentum.magnitude(
        ctx.vars["position"], ctx.vars["linear_momentum"], ctx.vars["angle"]
    )


@when(parsers.re(r"^the particle speed from angular momentum is computed$"))
@catch
def compute_particle_speed_from_angular_momentum(ctx):
    ctx.result = am_momentum.speed_from_angular_momentum(
        ctx.vars["mass"],
        ctx.vars["lever_arm"],
        ctx.vars["angular_momentum"],
        angle_value=ctx.vars.get("angle", "90 degree"),
    )


@when(parsers.re(r"^the total particle angular momentum is computed$"))
@catch
def compute_total_particle_angular_momentum(ctx):
    ctx.result = am_momentum.total(
        ctx.vars["positions"], ctx.vars["linear_momenta"]
    )


@when(parsers.re(r"^the rigid-body angular momentum is computed$"))
@catch
def compute_rigid_body_angular_momentum(ctx):
    ctx.result = am_momentum.rigid_body(
        ctx.vars["moment_of_inertia"], ctx.vars["angular_velocity"]
    )


@when(parsers.re(r"^the average angular torque is computed$"))
@catch
def compute_average_angular_torque(ctx):
    ctx.result = am_momentum.average_torque(
        ctx.vars["initial_angular_momentum"],
        ctx.vars["final_angular_momentum"],
        ctx.vars["elapsed_time"],
    )


@when(parsers.re(r"^the conserved final angular velocity is computed$"))
@catch
def compute_conserved_final_angular_velocity(ctx):
    ctx.result = am_conservation.final_angular_velocity(
        ctx.vars["initial_moment_of_inertia"],
        ctx.vars["initial_angular_velocity"],
        ctx.vars["final_moment_of_inertia"],
    )


@when(parsers.re(r"^the conserved kinetic energy ratio is computed$"))
@catch
def compute_conserved_kinetic_energy_ratio(ctx):
    ctx.result = am_conservation.kinetic_energy_ratio(
        ctx.vars["initial_moment_of_inertia"], ctx.vars["final_moment_of_inertia"]
    )


@when(parsers.re(r"^the conserved kinetic energy lost fraction is computed$"))
@catch
def compute_conserved_kinetic_energy_lost_fraction(ctx):
    ctx.result = am_conservation.kinetic_energy_lost_fraction(
        ctx.vars["initial_moment_of_inertia"], ctx.vars["final_moment_of_inertia"]
    )


@when(parsers.re(r"^the angular velocity from angular momentum is computed$"))
@catch
def compute_angular_velocity_from_angular_momentum(ctx):
    ctx.result = am_conservation.angular_velocity_from_angular_momentum(
        ctx.vars["angular_momentum"], ctx.vars["final_moment_of_inertia"]
    )


@when(parsers.re(r"^the revolutions during the drop are computed$"))
@catch
def compute_revolutions_during_drop(ctx):
    ctx.result = am_conservation.revolutions_during_drop(
        ctx.vars["initial_moment_of_inertia"],
        ctx.vars["initial_angular_velocity"],
        ctx.vars["final_moment_of_inertia"],
        ctx.vars["initial_height"],
        ctx.vars["final_height"],
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the gravitational precession torque is computed$"))
@catch
def compute_gravitational_precession_torque(ctx):
    ctx.result = am_precession.gravitational_torque(
        ctx.vars["mass"],
        ctx.vars["center_of_mass_distance"],
        angle_value=ctx.vars.get("angle", "90 degree"),
        gravity=ctx.vars.get("gravity"),
    )


@when(parsers.re(r"^the precession angular velocity is computed$"))
@catch
def compute_precession_angular_velocity(ctx):
    ctx.result = am_precession.angular_velocity(
        ctx.vars["torque"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["spin_angular_velocity"],
    )


@when(parsers.re(r"^the precession period is computed$"))
@catch
def compute_precession_period(ctx):
    ctx.result = am_precession.period(ctx.vars["precession_angular_velocity"])


@when(parsers.re(r"^the gravitational precession angular velocity is computed$"))
@catch
def compute_gravitational_precession_angular_velocity(ctx):
    ctx.result = am_precession.gravitational_angular_velocity(
        ctx.vars["mass"],
        ctx.vars["center_of_mass_distance"],
        ctx.vars["moment_of_inertia"],
        ctx.vars["spin_angular_velocity"],
        angle_value=ctx.vars.get("angle", "90 degree"),
        gravity=ctx.vars.get("gravity"),
    )


# ------------------------------------- flywheels ---------------------------

@when("the ring stress is computed")
@catch
def compute_ring_stress(ctx):
    ctx.result = fw_ring.stress_from_angular_velocity(
        density=ctx.vars["density"],
        radius=ctx.vars["radius"],
        angular_velocity=ctx.vars["angular_velocity"],
    )


@when("the maximum linear speed is computed")
@catch
def compute_max_linear_speed(ctx):
    ctx.result = fw_ring.max_linear_speed(
        max_stress=ctx.vars["max_stress"],
        density=ctx.vars["density"],
    )


@when("the specific energy limit is computed")
@catch
def compute_specific_energy_limit(ctx):
    ctx.result = fw_ring.specific_energy_limit(
        max_stress=ctx.vars["max_stress"],
        density=ctx.vars["density"],
    )


@when("the energy density limit is computed")
@catch
def compute_energy_density_limit(ctx):
    ctx.result = fw_ring.energy_density_limit(
        max_stress=ctx.vars["max_stress"],
    )


@when("the maximum kinetic energy is computed")
@catch
def compute_max_kinetic_energy(ctx):
    ctx.result = fw_ring.max_kinetic_energy(
        mass=ctx.vars["mass"],
        max_stress=ctx.vars["max_stress"],
        density=ctx.vars["density"],
    )


@when("the required specific energy is computed")
@catch
def compute_required_specific_energy(ctx):
    ctx.result = (ctx.vars["energy"] / ctx.vars["mass"]).to("joule/kilogram")


@when("the material specific energy limit is compared")
@catch
def compare_material_limit(ctx):
    limit = fw_ring.specific_energy_limit(
        max_stress=ctx.vars["max_stress"],
        density=ctx.vars["density"],
    )
    ctx.result = {
        "limit": limit,
        "required": ctx.vars["required_specific_energy"],
        "sufficient": limit >= ctx.vars["required_specific_energy"],
    }


@when("the ring tension is computed")
@catch
def compute_ring_tension(ctx):
    ctx.result = fw_ring.tension_from_rotation(
        mass=ctx.vars["mass"],
        radius=ctx.vars["radius"],
        angular_velocity=ctx.vars["angular_velocity"],
    )


@when("the tension from stress is computed")
@catch
def compute_tension_from_stress(ctx):
    ctx.result = fw_ring.tension_from_stress(
        stress=ctx.vars["stress"],
        cross_section=ctx.vars["cross_section"],
    )


@when("the cross-section is computed")
@catch
def compute_cross_section(ctx):
    ctx.result = fw_ring.cross_section_from_mass(
        mass=ctx.vars["mass"],
        density=ctx.vars["density"],
        radius=ctx.vars["radius"],
    )


@when("the ring kinetic energy is computed")
@catch
def compute_ring_kinetic_energy(ctx):
    ctx.result = fw_ring.kinetic_energy(
        mass=ctx.vars["mass"],
        linear_speed=ctx.vars["linear_speed"],
    )


@when("the ring kinetic energy from rotation is computed")
@catch
def compute_ring_kinetic_energy_from_rotation(ctx):
    ctx.result = fw_ring.kinetic_energy_from_rotation(
        mass=ctx.vars["mass"],
        radius=ctx.vars["radius"],
        angular_velocity=ctx.vars["angular_velocity"],
    )


@when("the safety factor is computed")
@catch
def compute_safety_factor(ctx):
    ctx.result = fw_ring.safety_factor(
        max_stress=ctx.vars["max_stress"],
        operating_stress=ctx.vars["operating_stress"],
    )


@when("the maximum angular velocity is computed")
@catch
def compute_max_angular_velocity(ctx):
    ctx.result = fw_ring.max_angular_velocity(
        max_stress=ctx.vars["max_stress"],
        density=ctx.vars["density"],
        radius=ctx.vars["radius"],
    )


@when("the linear speed from stress is computed")
@catch
def compute_linear_speed_from_stress(ctx):
    ctx.result = fw_ring.linear_speed_from_stress(
        density=ctx.vars["density"],
        stress=ctx.vars["stress"],
    )


@when("the angular velocity from stress is computed")
@catch
def compute_angular_velocity_from_stress(ctx):
    ctx.result = fw_ring.angular_velocity_from_stress(
        density=ctx.vars["density"],
        radius=ctx.vars["radius"],
        stress=ctx.vars["stress"],
    )


# ------------------------------------------------------------------- Then ---

_RESULT_KEYS = {
    # -- ch. 3 --
    "the total displacement": lambda c: c.result["disp"],
    "the displacement magnitude": lambda c: c.result["mag"],
    "the distance traveled": lambda c: c.result["dist"],
    "the average velocity": lambda c: (
        c.result["v"] if isinstance(c.result, dict) else getattr(c.result, "value", c.result)
    ),
    "the uncertainty on the average velocity": lambda c: c.result.uncertainty,
    "the average speed": lambda c: c.result["speed"],
    "the boat speed": lambda c: c.result,
    "the instantaneous velocity": lambda c: c.result,
    "the speed": lambda c: c.result,
    "the average acceleration": lambda c: c.result,
    "the instantaneous acceleration": lambda c: c.result,
    "the acceleration": lambda c: (
        c.result["acceleration"]
        if isinstance(c.result, dict) and "acceleration" in c.result
        else getattr(c.result, "a", c.result)
    ),
    "the displacement": lambda c: c.result.displacement,
    "the initial velocity": lambda c: c.result.v0,
    "the distance covered": lambda c: c.x_t - Q_(c.vars.get("x0", Q_(0, "m"))),
    "the final speed": lambda c: abs(c.v_t),
    "the time": lambda c: c.result,
    "the meeting time": lambda c: c.result[0],
    "the meeting height": lambda c: c.result[1],
    "the time to apex": lambda c: c.result[0],
    "the maximum height": lambda c: c.result[1],
    "the local gravitational acceleration": lambda c: c.result,
    "the velocity": lambda c: c.v_t,
    "the position": lambda c: c.x_t,
    "the displacement over the interval": lambda c: c.disp_interval,
    # -- ch. 13 --
    "the gravitational force": lambda c: c.result,
    "the separation": lambda c: c.result,
    "the gravitational field": lambda c: c.result,
    "the surface gravity": lambda c: c.result,
    "the inferred surface gravity": lambda c: c.g_inferred,
    "the planet radius": lambda c: c.result,
    "the gravity at altitude": lambda c: c.result,
    "the altitude": lambda c: c.result,
    "the mean density": lambda c: c.result,
    "the gravitational potential energy": lambda c: c.result,
    "the change in potential energy": lambda c: c.result,
    "the escape speed": lambda c: c.result,
    "the speed from energy conservation": lambda c: c.result,
    "the circular orbit speed": lambda c: c.result,
    "the circular orbit period": lambda c: c.result,
    "the orbit radius": lambda c: c.radius,
    "the orbit altitude": lambda c: c.result,
    "the orbital kinetic energy": lambda c: c.result["K"],
    "the orbital potential energy": lambda c: c.result["U"],
    "the total orbital energy": lambda c: c.result["E"],
    "the semi-major axis": lambda c: c.result,
    "the orbital period": lambda c: c.result,
    "the vis-viva speed": lambda c: c.result,
    "the areal velocity": lambda c: c.result,
    "the tidal acceleration": lambda c: c.result,
    "the Roche limit": lambda c: c.result,
    # -- ch. 15 --
    "the angular frequency": lambda c: c.result,
    "the period": lambda c: c.result,
    "the frequency": lambda c: c.result,
    "the phase constant": lambda c: c.result,
    "the position at that time": lambda c: c.result["position"],
    "the velocity at that time": lambda c: c.result["velocity"],
    "the acceleration at that time": lambda c: c.result["acceleration"],
    "the maximum speed": lambda c: c.result,
    "the total energy": lambda c: c.result,
    "the potential energy": lambda c: c.result,
    "the kinetic energy": lambda c: c.result,
    "the speed at the displacement": lambda c: c.result,
    "the pendulum period": lambda c: c.result,
    "the pendulum length": lambda c: c.result,
    "the physical pendulum period": lambda c: c.result,
    "the torsional period": lambda c: c.result,
    "the time constant": lambda c: c.result,
    "the damped amplitude": lambda c: c.result,
    "the half-life": lambda c: c.result,
    "the damped angular frequency": lambda c: c.result,
    "the steady-state amplitude": lambda c: c.result,
    "the resonant angular frequency": lambda c: c.result,
    "the amplitude at resonance": lambda c: c.result,
    # -- book 2, ch. 1 temperature and heat --
    "the converted temperature": lambda c: c.result,
    "the temperature difference": lambda c: c.result,
    "the linear expansion": lambda c: c.result,
    "the final length": lambda c: c.result,
    "the area expansion": lambda c: c.result,
    "the final area": lambda c: c.result,
    "the volume expansion": lambda c: c.result,
    "the final volume": lambda c: c.result,
    "the thermal stress": lambda c: c.result,
    "the transferred heat": lambda c: c.result,
    "the heating time": lambda c: c.result,
    "the equilibrium temperature": lambda c: c.result,
    "the temperature change from heat": lambda c: c.result,
    "the final temperature": lambda c: c.result,
    "the phase-change heat": lambda c: c.result,
    "the phase-change mass": lambda c: c.result,
    "the freezing time": lambda c: c.result,
    "the conduction power": lambda c: c.result,
    "the conduction heat": lambda c: c.result,
    "the composite conduction power": lambda c: c.result,
    "the composite conduction heat": lambda c: c.result,
    "the evaporated mass": lambda c: c.result,
    "the convection power": lambda c: c.result,
    "the radiation power": lambda c: c.result,
    # -- book 2, ch. 2 kinetic theory --
    "the final pressure": lambda c: c.result.pressure,
    "the molecule count": lambda c: c.result,
    "the amount of gas": lambda c: c.result,
    "the mean molar mass": lambda c: c.result["mean_molar_mass"],
    "the air density": lambda c: c.result["air_density"],
    "the van der Waals pressure": lambda c: c.result,
    "the molecular mass": lambda c: c.result,
    "the average molecular kinetic energy": lambda c: (
        c.result["average_kinetic_energy"] if isinstance(c.result, dict) else c.result
    ),
    "the rms molecular speed": lambda c: (
        c.result["rms_speed"] if isinstance(c.result, dict) else c.result
    ),
    "the temperature from RMS speed": lambda c: c.result,
    "the mole fraction": lambda c: c.result,
    "the relative humidity": lambda c: c.result,
    "the mean free path": lambda c: c.result["mean_free_path"],
    "the mean free time": lambda c: c.result["mean_free_time"],
    "the molar heat capacity at constant volume": lambda c: c.result["molar_heat_capacity_cv"],
    "the molar heat capacity at constant pressure": lambda c: c.result["molar_heat_capacity_cp"],
    "the heat capacity ratio": lambda c: c.result["heat_capacity_ratio"],
    "the final gas temperature": lambda c: c.result,
    "the internal energy": lambda c: c.result["internal_energy"],
    "the most probable speed": lambda c: c.result["most_probable_speed"],
    "the mean molecular speed": lambda c: c.result["mean_speed"],
    "the distribution ratio": lambda c: c.result,
    "the distribution value": lambda c: c.result,
    "the fraction between molecular speeds": lambda c: c.result,
    "the cumulative fraction": lambda c: c.result,
    # -- ch. 4 --
    "the time of flight": lambda c: c.result["time_of_flight"],
    "the peak height": lambda c: c.result["max_height"],
    "the range": lambda c: c.result["range"],
    "the trajectory height": lambda c: c.result,
    "the crossing time": lambda c: c.result["crossing_time"],
    "the drift": lambda c: c.result["drift"],
    "the ground speed": lambda c: c.result["ground_speed"],
    "the heading angle": lambda c: c.result["heading"],
    "the radius": lambda c: c.result["radius"],
    "the circular speed": lambda c: c.result["speed"],
    "the circular period": lambda c: c.result["period"],
    "the angular velocity": lambda c: c.result["angular_velocity"],
    "the centripetal acceleration": lambda c: c.result["centripetal_acceleration"],
    # -- ch. 5 --
    "the net force on the front block": lambda c: c.front_net_force,
    "the weight component parallel to the incline": lambda c: c.result["parallel"],
    "the weight component perpendicular to the incline": lambda c: c.result[
        "perpendicular"
    ],
    "the tension with both people": lambda c: c.result["both"],
    "the tension with one person": lambda c: c.result["one"],
    "the tension difference": lambda c: c.result["difference"],
    "the first contact force": lambda c: c.result["contact_forces"][0],
    "the second contact force": lambda c: c.result["contact_forces"][1],
    "the acceleration of the system": lambda c: c.result,
    "the acceleration vector": lambda c: c.result,
    "the uncertainty on the force": lambda c: c.result.uncertainty,
    "the balancing force": lambda c: c.result,
    "the apparent weight": lambda c: c.result,
    "the net force": lambda c: c.result,
    "the spring force": lambda c: c.result,
    "the lifting force": lambda c: c.result,
    "the normal force": lambda c: c.result,
    "the tension": lambda c: c.result,
    "the stretch": lambda c: c.result,
    "the weight": lambda c: c.result,
    "the force": lambda c: (
        c.result.value if isinstance(c.result, Measurement) else c.result
    ),
    "the mass": lambda c: c.result,
    # -- ch. 6 --
    "the left wire tension": lambda c: c.result["left"],
    "the right wire tension": lambda c: c.result["right"],
    "the attached-block acceleration": lambda c: c.result["acceleration"],
    "the attached-block tension": lambda c: c.result["tension"],
    "the Atwood acceleration": lambda c: c.result["acceleration"],
    "the Atwood tension": lambda c: c.result["tension"],
    "the kinetic friction force": lambda c: c.result,
    "the maximum static friction": lambda c: c.result,
    "the static friction force": lambda c: c.result,
    "the friction force": lambda c: c.result["friction_force"],
    "the incline acceleration with friction": lambda c: c.result,
    "the centripetal force": lambda c: c.result,
    "the circular radius from force": lambda c: c.result,
    "the minimum static coefficient for the curve": lambda c: c.result,
    "the banked curve angle": lambda c: c.result,
    "the linear drag force": lambda c: c.result,
    "the quadratic drag force": lambda c: c.result,
    "the Stokes drag force": lambda c: c.result,
    "the linear terminal speed": lambda c: c.result,
    "the quadratic terminal speed": lambda c: c.result,
    "the Stokes terminal speed": lambda c: c.result,
    "the linear decay velocity": lambda c: c.result,
    "the linear decay position": lambda c: c.result,
    "the linear fall velocity": lambda c: c.result,
    # -- ch. 7 --
    "the work": lambda c: c.result,
    "the spring constant": lambda c: c.result,
    "the spring work": lambda c: c.result,
    "the translational kinetic energy": lambda c: c.result,
    "the kinetic energy from momentum": lambda c: c.result,
    "the system kinetic energy": lambda c: c.result,
    "the relative kinetic energy": lambda c: c.result,
    "the work-energy final speed": lambda c: c.result,
    "the wind work": lambda c: c.result,
    "the thermal energy": lambda c: c.result,
    "the average stopping force": lambda c: c.result,
    "the average power": lambda c: c.result,
    "the instantaneous power": lambda c: c.result,
    "the work from constant power": lambda c: c.result,
    # -- ch. 9 --
    "the linear momentum": lambda c: c.result,
    "the total linear momentum": lambda c: c.result,
    "the momentum change": lambda c: c.result,
    "the impulse": lambda c: c.result,
    "the average force": lambda c: c.result,
    "the common final velocity": lambda c: c.result,
    "the kinetic energy loss": lambda c: c.energy_loss,
    "the kinetic energy change": lambda c: c.result,
    "the first final velocity": lambda c: c.result[0],
    "the second final velocity": lambda c: c.result[1],
    "the first kinetic energy": lambda c: c.energy_pair[0],
    "the second kinetic energy": lambda c: c.energy_pair[1],
    "the unknown final velocity": lambda c: c.result,
    "the center of mass position": lambda c: c.result,
    "the center of mass velocity": lambda c: c.result,
    "the center of mass acceleration": lambda c: c.result,
    "the continuous center of mass position": lambda c: c.result,
    "the rocket thrust": lambda c: c.result,
    "the rocket delta-v": lambda c: c.result,
    "the rocket delta-v with gravity": lambda c: c.result,
    "the rocket acceleration": lambda c: c.result,
    # -- ch. 11 --
    "the rolling center-of-mass velocity": lambda c: c.result,
    "the rolling angular velocity": lambda c: c.result,
    "the rolling center-of-mass acceleration": lambda c: c.result,
    "the rolling center-of-mass displacement": lambda c: c.result,
    "the rolling kinetic energy": lambda c: c.result,
    "the rolling speed from height": lambda c: c.result,
    "the rolling incline acceleration": lambda c: c.result,
    "the rolling static friction": lambda c: c.result,
    "the slipping linear acceleration": lambda c: c.result["linear"],
    "the slipping angular acceleration": lambda c: c.result["angular"],
    "the horizontal slipping linear acceleration": lambda c: c.result["linear"],
    "the horizontal slipping angular acceleration": lambda c: c.result["angular"],
    "the particle angular momentum magnitude": lambda c: c.result,
    "the particle speed from angular momentum": lambda c: c.result,
    "the rigid-body angular momentum": lambda c: c.result,
    "the conserved final angular velocity": lambda c: c.result,
    "the conserved kinetic energy ratio": lambda c: c.result,
    "the conserved kinetic energy lost fraction": lambda c: c.result,
    "the angular velocity from angular momentum": lambda c: c.result,
    "the revolutions during the drop": lambda c: c.result,
    "the gravitational precession torque": lambda c: c.result,
    "the precession angular velocity": lambda c: c.result,
    "the precession period": lambda c: c.result,
    "the gravitational precession angular velocity": lambda c: c.result,
    # -- ch. 10 --
    "the angular displacement": lambda c: (
        c.result.displacement if hasattr(c.result, "displacement") else c.result
    ),
    "the average angular velocity": lambda c: c.result,
    "the average angular acceleration": lambda c: c.result,
    "the revolutions": lambda c: (
        c.result.revolutions if hasattr(c.result, "revolutions") else c.result
    ),
    "the final angular velocity": lambda c: c.result.omega,
    "the stopping time": lambda c: c.result.t,
    "the rotational angular acceleration": lambda c: (
        c.result.alpha if hasattr(c.result, "alpha") else c.result
    ),
    "the arc length": lambda c: c.result,
    "the tangential speed": lambda c: c.result,
    "the tangential magnitude": lambda c: c.result["tangential_magnitude"],
    "the centripetal magnitude": lambda c: c.result["centripetal_magnitude"],
    "the total acceleration magnitude": lambda c: c.result["magnitude"],
    "the acceleration direction": lambda c: c.result["direction"],
    "the centrifuge radius": lambda c: c.result,
    "the moment of inertia": lambda c: c.result,
    "the rotational kinetic energy": lambda c: c.result,
    "the angular velocity from energy": lambda c: c.result,
    "the final angular velocity after energy loss": lambda c: c.result,
    "the torque magnitude": lambda c: c.result,
    "the net torque": lambda c: c.result,
    "the required torque": lambda c: c.result,
    "the rotational work": lambda c: c.result,
    "the rotational power": lambda c: c.result,
    "the average rotational power": lambda c: c.result,
    # -- book 2, ch. 3 first law --
    "the heat": lambda c: (
        c.result["heat"]
        if isinstance(c.result, dict) and "heat" in c.result
        else c.result
    ),
    "the work": lambda c: (
        c.result["work"]
        if isinstance(c.result, dict) and "work" in c.result
        else c.result
    ),
    "the internal energy change": lambda c: (
        c.result["internal_energy_change"]
        if isinstance(c.result, dict) and "internal_energy_change" in c.result
        else c.result
    ),
    "the temperature change": lambda c: (
        c.result["temperature_change"]
        if isinstance(c.result, dict) and "temperature_change" in c.result
        else c.result
    ),
    # -- book 2, ch. 4 second law --
    "the efficiency": lambda c: (
        c.result["efficiency"]
        if isinstance(c.result, dict) and "efficiency" in c.result
        else c.result
    ),
    "the cop": lambda c: (
        c.result["cop"]
        if isinstance(c.result, dict) and "cop" in c.result
        else c.result
    ),
    "the q_hot": lambda c: (
        c.result["q_hot"]
        if isinstance(c.result, dict) and "q_hot" in c.result
        else c.result
    ),
    "the q_cold": lambda c: (
        c.result["q_cold"]
        if isinstance(c.result, dict) and "q_cold" in c.result
        else c.result
    ),
    "the entropy change": lambda c: c.result,
    # -- flywheels --
    "the ring stress": lambda c: c.result,
    "the maximum linear speed": lambda c: c.result,
    "the specific energy limit": lambda c: c.result,
    "the energy density limit": lambda c: c.result,
    "the maximum kinetic energy": lambda c: c.result,
    "the required specific energy": lambda c: c.result,
    "the ring tension": lambda c: c.result,
    "the tension": lambda c: c.result,
    "the cross-section": lambda c: c.result,
    "the ring kinetic energy": lambda c: c.result,
    "the ring kinetic energy from rotation": lambda c: c.result,
    "the safety factor": lambda c: c.result,
    "the maximum angular velocity": lambda c: c.result,
    "the linear speed from stress": lambda c: c.result,
    "the angular velocity from stress": lambda c: c.result,
    "the material specific energy limit": lambda c: c.result,
    # -- book 2, ch. 5 electric charges --
    "the Coulomb force": lambda c: c.result,
    "the separation": lambda c: c.result,
    "the other charge": lambda c: c.result,
    "the electric field": lambda c: c.result,
    "the net electric field": lambda c: c.result,
    "the distance": lambda c: c.result,
    "the charge": lambda c: c.result,
    "the linear charge density": lambda c: c.result,
    "the surface charge density": lambda c: c.result,
    "the volume charge density": lambda c: c.result,
    "the field from the line charge": lambda c: c.result,
    "the field from the plane": lambda c: c.result,
    # -- book 2, ch. 7 electric potential --
    "the electric potential energy": lambda c: c.result,
    "the electric potential energy change": lambda c: c.result,
    "the work by the field": lambda c: c.result,
    "the potential difference": lambda c: c.result,
    "the battery energy": lambda c: c.result,
    "the charge moved": lambda c: c.result,
    "the electron count": lambda c: c.result,
    "the energy in joules": lambda c: c.result,
    "the speed from rest": lambda c: c.result,
    "the maximum potential difference": lambda c: c.result,
    "the uniform electric field": lambda c: c.result,
    "the force on the charge": lambda c: c.result,
    "the point-charge potential": lambda c: c.result,
    "the sphere charge": lambda c: c.result,
    "the net potential": lambda c: c.result,
    "the dipole moment": lambda c: c.result,
    "the dipole potential": lambda c: c.result,
    "the ring-axis potential": lambda c: c.result,
    "the disk-axis potential": lambda c: c.result,
    "the infinite-line potential": lambda c: c.result,
    "the finite-line potential": lambda c: c.result,
    "the uniform field magnitude": lambda c: c.result,
    "the point-charge field": lambda c: c.result,
    "the ring-axis field": lambda c: c.result,
    "the potential difference across the distance": lambda c: c.result,
    "the sphere-surface potential": lambda c: c.result,
    "the sphere-interior potential": lambda c: c.result,
    "the sphere-exterior potential": lambda c: c.result,
    "the sphere-interior field": lambda c: c.result,
    "the sphere-exterior field": lambda c: c.result,
    "the charge ratio": lambda c: c.result,
    "the density ratio": lambda c: c.result,
    # -- book 2, ch. 9 current and resistance --
    "the average current": lambda c: c.result,
    "the charge": lambda c: c.result,
    "the time": lambda c: c.result,
    "the current density": lambda c: c.result,
    "the current": lambda c: c.result,
    "the drift velocity magnitude": lambda c: c.result,
    "the number density": lambda c: c.result,
    "the resistance": lambda c: c.result,
    "the resistivity": lambda c: c.result,
    "the length": lambda c: c.result,
    "the temperature": lambda c: c.result,
    "the conductivity": lambda c: c.result,
    "the voltage": lambda c: c.result,
    "the power": lambda c: c.result,
    "the energy": lambda c: c.result,
    "the energy in kilowatt-hours": lambda c: c.result,
    "the maximum voltage": lambda c: c.result,
    # -- book 2, ch. 10 direct current --
    "the battery current": lambda c: c.result.current,
    "the terminal voltage": lambda c: c.result.terminal_voltage,
    "the load resistance": lambda c: c.result.load_resistance,
    "the internal resistance": lambda c: c.result.internal_resistance,
    "the emf": lambda c: c.result.emf,
    "the load power": lambda c: c.result.power,
    # -- book 2, ch. 11 magnetic forces --
    "the magnetic force": lambda c: c.result,
    "the magnetic force on the wire": lambda c: c.result,
    "the circular path radius": lambda c: c.result,
    "the circular motion period": lambda c: c.result,
    "the charged particle speed": lambda c: c.result,
    "the charge-to-mass ratio": lambda c: c.result,
    "the wire current": lambda c: c.result,
    "the wire length": lambda c: c.result,
    "the magnetic field": lambda c: c.result,
    "the magnetic moment": lambda c: c.result,
    "the torque on the loop": lambda c: c.result,
    "the loop area": lambda c: c.result,
    "the Hall voltage": lambda c: c.result,
    "the carrier density": lambda c: c.result,
    "the drift velocity": lambda c: c.result,
    # -- book 2, ch. 12 magnetic sources --
    "the wire distance": lambda c: c.result,
    "the loop current": lambda c: c.result,
    "the loop radius": lambda c: c.result,
    "the solenoid current": lambda c: c.result,
    "the toroid current": lambda c: c.result,
    # -- book 2, ch. 13 electromagnetic induction --
    "the magnetic flux": lambda c: c.result,
    "the induced emf": lambda c: c.result,
    "the induced current": lambda c: c.result,
    "the field rate": lambda c: c.result,
    "the motional emf": lambda c: c.result,
    "the peak emf": lambda c: c.result,
    "the instantaneous emf": lambda c: c.result,
    "the induced electric field": lambda c: c.result,
}

_GENERIC_THEN = parsers.re(
    r"^(?P<what>" + "|".join(sorted(map(re.escape, _RESULT_KEYS), key=len, reverse=True))
    + r") is(?P<approx> approximately)? (?P<val>[+-]?\d.*)$"
)


def _assert_close(got, want, approx):
    got = Q_(got)
    want = Q_(want)
    diff = abs(got.to(want.units) - want)
    scale = max(abs(want.magnitude), 1.0)
    tol = 5e-3 if approx else 1e-6
    assert diff.magnitude <= tol * scale, f"expected {want}, got {got}"


@then(_GENERIC_THEN)
def check_value(ctx, what, approx, val):
    _assert_close(_RESULT_KEYS[what](ctx), q(val), bool(approx))


@then(parsers.re(r"^the instantaneous velocity at t = (?P<t>.+) is (?P<val>.+)$"))
def check_instantaneous_velocity(ctx, t, val):
    got = instantaneous.velocity(ctx.vars["x_fn"], q(t))
    _assert_close(got, q(val), approx=False)


@then(parsers.re(r"^the average velocity is not (?P<val>.+)$"))
def check_not_value(ctx, val):
    got = Q_(getattr(ctx.result, "value", ctx.result))
    assert abs(got.to(q(val).units) - q(val)).magnitude > 1e-6


@then(parsers.re(r"^the average velocity equals the mean of v0 and v$"))
def check_mean_endpoints(ctx):
    _assert_close(ctx.result, ctx.mean_endpoints, approx=False)


@then(parsers.re(r"^the motion is in the (?P<dir>negative|positive) direction$"))
def check_direction(ctx, dir):
    mag = Q_(ctx.result).to_base_units().magnitude
    assert (dir == "negative" and mag < 0) or (dir == "positive" and mag > 0)


@then(parsers.re(r"^the distance traveled equals the displacement$"))
def check_distance_equals_displacement(ctx):
    _assert_close(ctx.result.distance, ctx.result.displacement, approx=False)


@then(parsers.re(r"^a single physical answer is returned$"))
def check_single(ctx):
    assert not isinstance(ctx.result, list)


@then(parsers.re(r"^a list of (?P<n>\d+) (?:solutions|times|phases) is returned$"))
def check_list(ctx, n):
    assert isinstance(ctx.result, list) and len(ctx.result) == int(n)


@then(parsers.re(r"^the phase constants are approximately (?P<items>.+)$"))
def check_phase_constants(ctx, items):
    expected = sorted(q(p.strip()) for p in items.strip("[]").split(","))
    got = sorted(ctx.result)
    for g, w in zip(got, expected):
        _assert_close(g, w, approx=True)
    assert len(got) == len(expected)


@then(parsers.re(r"^the motion is underdamped$"))
def check_underdamped(ctx):
    assert ctx.result == damped.UNDERDAMPED


@then(parsers.re(r"^the motion is critically damped$"))
def check_critically_damped(ctx):
    assert ctx.result == damped.CRITICALLY_DAMPED


@then(parsers.re(r"^the motion is overdamped$"))
def check_overdamped(ctx):
    assert ctx.result == damped.OVERDAMPED


@then(parsers.re(r"^the solution times are approximately (?P<items>.+)$"))
def check_solution_times(ctx, items):
    if ctx.solutions is not None:
        times = sorted(s.t for s in ctx.solutions)
    else:
        times = sorted(ctx.result)
    expected = sorted(q(p.strip()) for p in items.strip("[]").split(","))
    for got, want in zip(times, expected):
        _assert_close(got, want, approx=True)
    assert len(times) == len(expected)


@then(parsers.re(
    r"^the (?P<what>common final velocity|center of mass position|center of mass acceleration) "
    r"(?P<comp>[xy]) component is (?P<val>.+)$"
))
def check_named_vector_component(ctx, what, comp, val):
    idx = {"x": 0, "y": 1}[comp]
    _assert_close(ctx.result[idx], q(val), approx=False)


@then(parsers.re(r"^the (?P<comp>[xyz]) component is (?P<val>.+)$"))
def check_vector_component(ctx, comp, val):
    idx = {"x": 0, "y": 1, "z": 2}[comp]
    _assert_close(ctx.result[idx], q(val), approx=False)


@then(parsers.re(r"^the magnitude is(?P<approx> approximately)? (?P<val>.+)$"))
def check_vector_magnitude(ctx, approx, val):
    _assert_close(k2d_vectors.magnitude(ctx.result), q(val), bool(approx))


@then(parsers.re(r"^the direction is(?P<approx> approximately)? (?P<val>.+)$"))
def check_vector_direction(ctx, approx, val):
    _assert_close(k2d_vectors.angle(ctx.result), q(val), bool(approx))


@then(parsers.re(
    r"^the (?P<part>tangential|radial) magnitude is(?P<approx> approximately)? (?P<val>.+)$"
))
def check_decomposition_magnitude(ctx, part, approx, val):
    _assert_close(ctx.result[f"{part}_magnitude"], q(val), bool(approx))


@then(parsers.re(r"^the (?P<comp>[xyz]) coordinate is(?P<approx> approximately)? (?P<val>.+)$"))
def check_projectile_coordinate(ctx, comp, approx, val):
    _assert_close(ctx.result[comp], q(val), bool(approx))


@then(parsers.re(
    r"^the (?P<part>horizontal|vertical) velocity is(?P<approx> approximately)? (?P<val>.+)$"
))
def check_projectile_velocity_component(ctx, part, approx, val):
    key = {"horizontal": "vx", "vertical": "vy"}[part]
    _assert_close(ctx.result[key], q(val), bool(approx))


@then(parsers.re(r"^the launch angles are approximately (?P<items>.+)$"))
def check_launch_angles(ctx, items):
    expected = sorted(q(p.strip()).to("radian").magnitude for p in items.strip("[]").split(","))
    got = sorted(a.to("radian").magnitude for a in ctx.result)
    for g, w in zip(got, expected):
        assert abs(g - w) <= 5e-3 * max(abs(w), 1.0), f"expected {w} rad, got {g} rad"
    assert len(got) == len(expected)


@then(parsers.re(r"^an error is raised(?P<why>.*)$"))
def check_error(ctx, why):
    assert ctx.error is not None, (
        f"expected an error{' ' + why.strip() if why else ''}, "
        f"but the computation succeeded with {ctx.result!r}"
    )


@then(parsers.re(r"^the friction regime is (?P<regime>static|kinetic)$"))
def check_friction_regime(ctx, regime):
    assert ctx.result["regime"] == regime


@then(parsers.re(r"^the surfaces (?P<slip>slip|do not slip)$"))
def check_friction_slipping(ctx, slip):
    assert ctx.result["slips"] is (slip == "slip")


@then(parsers.re(r"^the material is (?P<verdict>sufficient|insufficient)$"))
def check_material_sufficiency(ctx, verdict):
    assert ctx.result["sufficient"] is (verdict == "sufficient"), (
        f"expected material to be {verdict}, "
        f"but limit={ctx.result['limit']:~P} vs required={ctx.result['required']:~P}"
    )


@then("the solution is consistent")
def check_solution_consistent(ctx):
    assert ctx.error is None, f"unexpected error: {ctx.error}"
    result = ctx.result
    # For a ResultTable from ohms_law.solve, verify V = I*R
    if isinstance(result, dict) and all(k in result for k in ("voltage", "current", "resistance")):
        V = result["voltage"]
        I = result["current"]
        R = result["resistance"]
        _assert_close(V, I * R, approx=False)
    # For a ResultTable from direct_current.emf.solve, verify V = ε − I·r and V = I·R
    if isinstance(result, dict) and all(
        k in result
        for k in ("emf", "internal_resistance", "current", "terminal_voltage")
    ):
        E = result["emf"]
        r = result["internal_resistance"]
        I = result["current"]
        V = result["terminal_voltage"]
        _assert_close(V, E - I * r, approx=False)
        if "load_resistance" in result:
            R = result["load_resistance"]
            _assert_close(V, I * R, approx=False)