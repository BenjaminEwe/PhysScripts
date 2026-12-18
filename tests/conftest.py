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
from physcripts.oscillations import damped, forced, pendulums
from physcripts.oscillations import energy as oscillation_energy
from physcripts.oscillations import shm as oscillation_shm

SUVAT_KEYS = ("x0", "x", "v0", "v", "a", "t")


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
    '[...]' into a list of Quantities, and anything else into a Quantity."""
    text = text.strip()
    if text.startswith("["):
        return [q(part.strip()) for part in text.strip("[]").split(",")]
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


@given(parsers.re(r"^(?P<fname>[xva])\(t\) = (?P<expr>.+)$"))
def set_function(ctx, fname, expr):
    ctx.vars[f"{fname}_fn"] = fn_from_expression(expr)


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
    "the acceleration": lambda c: c.result.a,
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


@then(parsers.re(r"^an error is raised(?P<why>.*)$"))
def check_error(ctx, why):
    assert ctx.error is not None, (
        f"expected an error{' ' + why.strip() if why else ''}, "
        f"but the computation succeeded with {ctx.result!r}"
    )
