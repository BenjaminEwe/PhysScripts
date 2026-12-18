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
    ureg,
)
from physcripts.kinematics_1d import (
    average,
    displacement,
    freefall,
    instantaneous,
    integration,
    relative,
    suvat,
)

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

_MEAS_RE = re.compile(
    r"^(?P<val>[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s*±\s*"
    r"(?P<unc>[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s+(?P<unit>.+)$"
)


def parse_value(text):
    """Parse '10.00 ± 0.10 m' into a Measurement, '[...]' into a list of
    Quantities, and anything else into a Quantity."""
    text = text.strip()
    if text.startswith("["):
        return [ureg(part.strip()) for part in text.strip("[]").split(",")]
    m = _MEAS_RE.match(text)
    if m:
        return Measurement(
            ureg(f"{m.group('val')} {m.group('unit')}"),
            ureg(f"{m.group('unc')} {m.group('unit')}"),
        )
    return ureg(text)


_TUPLE_RE = re.compile(r"\(([^)]*)\)")


def parse_tuples(text, n):
    items = []
    for raw in _TUPLE_RE.findall(text):
        parts = [p.strip() for p in raw.split(",")]
        if len(parts) != n:
            raise ValueError(f"expected {n} entries per tuple, got {raw!r}")
        items.append(tuple(ureg(p) for p in parts))
    return items


def fn_from_expression(expr_with_unit):
    """Deprecated shim: see physcripts.kinematics_1d.instantaneous.fn_from_expression."""
    return instantaneous.fn_from_expression(expr_with_unit)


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
        "disp": displacement.total_displacement(legs),
        "mag": displacement.displacement_magnitude(legs),
        "dist": displacement.distance_traveled(legs),
    }


@when(parsers.re(r"^the average velocity over the interval is computed$"))
@catch
def compute_average_velocity(ctx):
    v = average.average_velocity(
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
    t1_q, t2_q = ureg(t1), ureg(t2)
    ctx.result = (f(t2_q) - f(t1_q)) / (t2_q - t1_q)


@when(parsers.re(r"^the speed is computed$"))
@catch
def compute_speed(ctx):
    ctx.result = instantaneous.speed(ctx.vars["v"])


@when(parsers.re(r"^the instantaneous velocity at t = (?P<t>.+) is computed$"))
@catch
def compute_instantaneous_velocity(ctx, t):
    ctx.result = instantaneous.instantaneous_velocity(ctx.vars["x_fn"], ureg(t))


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
    ctx.result = instantaneous.instantaneous_acceleration(ctx.vars["v_fn"], ureg(t))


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
    t_q = ureg(t)
    if "segments" in ctx.vars:
        motion = integration.motion_from_acceleration_segments(
            ctx.vars["segments"],
            ctx.vars.get("v0"),
            ctx.vars.get("x0", Q_(0, "m")),
        )
    elif "a" in ctx.vars:
        motion = integration.motion_from_constant_acceleration(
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
    pos = integration.position_from_velocity_samples(
        ctx.vars["sample_times"],
        ctx.vars["sample_values"],
        ctx.vars.get("x0", Q_(0, "m")),
    )
    ctx.x_t = pos(ureg(t))
    ctx.disp_interval = ctx.x_t - Q_(ctx.vars.get("x0", Q_(0, "m")))


@when(parsers.re(
    r"^the velocity at t = (?P<t>.+) is computed by integrating the acceleration segments$"
))
@catch
def integrate_acceleration_segments_backwards(ctx, t):
    v_callable = integration.velocity_from_acceleration_segments(
        ctx.vars["segments"], ctx.vars["t_ref"], ctx.vars["v_ref"]
    )
    ctx.v_t = v_callable(ureg(t))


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
    ctx.result = freefall.meeting_height(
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
    ctx.result = relative.boat_speed_relative(
        ctx.vars["v_current"], ctx.vars["t_downstream"], ctx.vars["t_upstream"]
    )


# ------------------------------------------------------------------- Then ---

_RESULT_KEYS = {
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
    _assert_close(_RESULT_KEYS[what](ctx), ureg(val), bool(approx))


@then(parsers.re(r"^the instantaneous velocity at t = (?P<t>.+) is (?P<val>.+)$"))
def check_instantaneous_velocity(ctx, t, val):
    got = instantaneous.instantaneous_velocity(ctx.vars["x_fn"], ureg(t))
    _assert_close(got, ureg(val), approx=False)


@then(parsers.re(r"^the average velocity is not (?P<val>.+)$"))
def check_not_value(ctx, val):
    got = Q_(getattr(ctx.result, "value", ctx.result))
    assert abs(got.to(ureg(val).units) - ureg(val)).magnitude > 1e-6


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


@then(parsers.re(r"^a list of (?P<n>\d+) (?:solutions|times) is returned$"))
def check_list(ctx, n):
    assert isinstance(ctx.result, list) and len(ctx.result) == int(n)


@then(parsers.re(r"^the solution times are approximately (?P<items>.+)$"))
def check_solution_times(ctx, items):
    if ctx.solutions is not None:
        times = sorted(s.t for s in ctx.solutions)
    else:
        times = sorted(ctx.result)
    expected = sorted(ureg(p.strip()) for p in items.strip("[]").split(","))
    for got, want in zip(times, expected):
        _assert_close(got, want, approx=True)
    assert len(times) == len(expected)


@then(parsers.re(r"^an error is raised(?P<why>.*)$"))
def check_error(ctx, why):
    assert ctx.error is not None, (
        f"expected an error{' ' + why.strip() if why else ''}, "
        f"but the computation succeeded with {ctx.result!r}"
    )
