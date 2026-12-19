"""Linear, quadratic, and Stokes drag with notebook-friendly solutions.

The unified :func:`force` and :func:`terminal_speed` functions accept partial
input.  They solve the relevant equations, verify all supplied values, and
return a :class:`~physcripts.results.ResultTable`.  The older, more specific
names remain as small adapters so existing notebooks continue to work.

``speed`` is the speed used by a drag-force law.  ``terminal_speed`` is a
separate variable: at terminal speed the drag force balances ``mass * g``.
"""

from __future__ import annotations

import math

import sympy as sp

from .._solver import solve_system
from ..errors import InconsistentDataError, InsufficientDataError, PhyscriptsError
from ..results import ResultTable
from ..units import Q_, q, ureg
from ._validate import DEFAULT_G

_MODELS = ("linear", "quadratic", "stokes")

_FORCE_NAMES = {
    "linear": ("speed", "drag_coefficient", "force"),
    "quadratic": (
        "speed",
        "air_density",
        "drag_coefficient",
        "area",
        "force",
    ),
    "stokes": ("speed", "radius", "viscosity", "force"),
}

_TERMINAL_NAMES = {
    "linear": (
        "mass",
        "g",
        "drag_coefficient",
        "terminal_speed",
        "force",
    ),
    "quadratic": (
        "mass",
        "g",
        "air_density",
        "drag_coefficient",
        "area",
        "terminal_speed",
        "force",
    ),
    "stokes": (
        "mass",
        "g",
        "radius",
        "viscosity",
        "terminal_speed",
        "force",
    ),
}

_UNITS = {
    "mass": "kg",
    "g": "m/s**2",
    "speed": "m/s",
    "terminal_speed": "m/s",
    "initial_speed": "m/s",
    "velocity": "m/s",
    "air_density": "kg/m**3",
    "area": "m**2",
    "radius": "m",
    "viscosity": "kg/(m*s)",
    "force": "N",
    "t": "s",
    "initial_position": "m",
    "position": "m",
    "distance": "m",
    "time_constant": "s",
    "limiting_distance": "m",
}

_FORCE_REQUIREMENTS = {
    "linear": ["any two of speed, drag_coefficient, and force"],
    "quadratic": [
        "any four of speed, air_density, drag_coefficient, area, and force"
    ],
    "stokes": ["any three of speed, radius, viscosity, and force"],
}

_TERMINAL_REQUIREMENTS = {
    "linear": [
        "with default g, use mass + drag_coefficient, mass + terminal_speed, "
        "drag_coefficient + terminal_speed, drag_coefficient + force, or "
        "terminal_speed + force; with explicit g, supply another independent "
        "combination that determines all remaining variables"
    ],
    "quadratic": [
        "with default g, a common sufficient combination is "
        "mass + air_density + drag_coefficient + area; other independent "
        "combinations involving terminal_speed or force are also accepted "
        "when they determine every remaining variable"
    ],
    "stokes": [
        "with default g, a common sufficient combination is "
        "mass + radius + viscosity; other independent combinations involving "
        "terminal_speed or force are also accepted when they determine every "
        "remaining variable"
    ],
}


def _normalise_model(model):
    if model is None:
        return None
    aliases = {"quadratic": "quadratic", "linear": "linear", "stokes": "stokes"}
    try:
        return aliases[str(model).lower()]
    except KeyError:
        raise PhyscriptsError(
            f"unknown drag model {model!r}; choose one of {', '.join(_MODELS)}"
        ) from None


def _is_dimensionless(value):
    try:
        return q(value).to_base_units().units == ureg.dimensionless
    except Exception:
        return False


def _infer_model(model, values):
    model = _normalise_model(model)
    if model is not None:
        return model

    indicators = set()
    if values.get("radius") is not None or values.get("viscosity") is not None:
        indicators.add("stokes")
    if values.get("air_density") is not None or values.get("area") is not None:
        indicators.add("quadratic")
    coefficient = values.get("drag_coefficient")
    if coefficient is not None:
        indicators.add("quadratic" if _is_dimensionless(coefficient) else "linear")

    if len(indicators) > 1:
        raise InconsistentDataError(
            "the supplied variables suggest more than one drag model; "
            "specify model='linear', 'quadratic', or 'stokes'"
        )
    if indicators:
        return indicators.pop()
    raise InsufficientDataError(
        "could not infer the drag model; specify model='linear', "
        "'quadratic', or 'stokes' and provide a complete input combination"
    )


def _supplied(**values):
    return {name: value for name, value in values.items() if value is not None}


def _check_allowed(model, supplied, allowed):
    unexpected = set(supplied) - set(allowed)
    if unexpected:
        raise InconsistentDataError(
            f"{', '.join(sorted(unexpected))} not used by {model} drag; "
            f"allowed variables are {', '.join(allowed)}"
        )


def _units_for(model, names):
    units = dict(_UNITS)
    if "drag_coefficient" in names:
        units["drag_coefficient"] = "kg/s" if model == "linear" else None
    return units


def _constraints(operation, model):
    if operation == "force":
        positive = set()
        nonnegative = {"speed", "force"}
        if model == "linear":
            nonnegative.add("drag_coefficient")
        elif model == "quadratic":
            nonnegative.update({"air_density", "drag_coefficient", "area"})
        else:
            positive.add("radius")
            nonnegative.add("viscosity")
        return positive, nonnegative

    positive = {"mass", "g", "terminal_speed", "force"}
    nonnegative = set()
    if model == "linear":
        positive.add("drag_coefficient")
    elif model == "quadratic":
        positive.update({"air_density", "drag_coefficient", "area"})
    else:
        positive.update({"radius", "viscosity"})
    return positive, nonnegative


def _equations(operation, model):
    def build(s):
        half = sp.Rational(1, 2)
        if operation == "force":
            if model == "linear":
                return [sp.Eq(s["force"], s["drag_coefficient"] * s["speed"])]
            if model == "quadratic":
                return [
                    sp.Eq(
                        s["force"],
                        half * s["air_density"] * s["drag_coefficient"]
                        * s["area"] * s["speed"] ** 2,
                    )
                ]
            return [
                sp.Eq(
                    s["force"],
                    6 * math.pi * s["viscosity"] * s["radius"] * s["speed"],
                )
            ]

        if model == "linear":
            drag = s["drag_coefficient"] * s["terminal_speed"]
        elif model == "quadratic":
            drag = (
                half
                * s["air_density"]
                * s["drag_coefficient"]
                * s["area"]
                * s["terminal_speed"] ** 2
            )
        else:
            drag = 6 * math.pi * s["viscosity"] * s["radius"] * s["terminal_speed"]
        return [
            sp.Eq(s["force"], drag),
            sp.Eq(s["force"], s["mass"] * s["g"]),
        ]

    return build


def _output_value(model, name, value):
    if name == "drag_coefficient" and model == "quadratic":
        return float(value)
    unit = _units_for(model, (*_UNITS, "drag_coefficient"))[name]
    if unit is None:
        return float(value)
    return Q_(value, unit)


def _table(model, names, values):
    result = ResultTable({"model": model})
    for name in names:
        if name in values:
            result[name] = _output_value(model, name, values[name])
    return result


def _one_or_many(tables):
    return tables[0] if len(tables) == 1 else tables


def _run_algebraic(operation, model, supplied):
    names = (_FORCE_NAMES if operation == "force" else _TERMINAL_NAMES)[model]
    _check_allowed(model, supplied, names)
    positive, nonnegative = _constraints(operation, model)
    dimensionless = {"drag_coefficient"} if model == "quadratic" else set()
    requirements = (_FORCE_REQUIREMENTS if operation == "force" else _TERMINAL_REQUIREMENTS)[model]
    defaults = {"g": DEFAULT_G} if operation == "terminal" else None
    solutions = solve_system(
        _equations(operation, model),
        names,
        supplied,
        units=_units_for(model, names),
        dimensionless=dimensionless,
        positive=positive,
        nonnegative=nonnegative,
        requirements=requirements,
        defaults=defaults,
    )
    return _one_or_many([_table(model, names, solution) for solution in solutions])


def force(
    speed=None,
    drag_coefficient=None,
    air_density=None,
    area=None,
    radius=None,
    viscosity=None,
    force=None,
    *,
    model=None,
):
    """Calculate or infer a drag force from a partial set of variables.

    The model is inferred from the supplied variables where possible, or can
    be specified explicitly.  The returned table contains every variable in
    the selected model, including values inferred from ``force`` when given.
    """
    values = _supplied(
        speed=speed,
        drag_coefficient=drag_coefficient,
        air_density=air_density,
        area=area,
        radius=radius,
        viscosity=viscosity,
        force=force,
    )
    model = _infer_model(model, values)
    return _run_algebraic("force", model, values)


def terminal_speed(
    mass=None,
    drag_coefficient=None,
    air_density=None,
    area=None,
    radius=None,
    viscosity=None,
    g=None,
    terminal_speed=None,
    force=None,
    *,
    model=None,
):
    """Solve terminal equilibrium from any sufficient combination of inputs.

    The two equations are ``F_d = F_drag(v_terminal)`` and ``F_d = m*g``.
    Consequently extra values are checked rather than silently ignored.  The
    result is a table containing the complete terminal state; if several
    physically feasible states remain, a list of tables is returned.
    """
    values = _supplied(
        mass=mass,
        drag_coefficient=drag_coefficient,
        air_density=air_density,
        area=area,
        radius=radius,
        viscosity=viscosity,
        g=g,
        terminal_speed=terminal_speed,
        force=force,
    )
    model = _infer_model(model, values)
    return _run_algebraic("terminal", model, values)


def _motion_equations(mode):
    def build(s):
        decay = sp.exp(-s["drag_coefficient"] * s["t"] / s["mass"])
        if mode == "coast":
            return [
                sp.Eq(s["velocity"], s["initial_speed"] * decay),
                sp.Eq(
                    s["position"],
                    s["initial_position"]
                    + s["mass"]
                    * s["initial_speed"]
                    / s["drag_coefficient"]
                    * (1 - decay),
                ),
                sp.Eq(s["force"], s["drag_coefficient"] * s["velocity"]),
                sp.Eq(s["distance"], s["position"] - s["initial_position"]),
            ]

        terminal = s["mass"] * s["g"] / s["drag_coefficient"]
        return [
            sp.Eq(s["terminal_speed"], terminal),
            sp.Eq(
                s["velocity"],
                terminal + (s["initial_speed"] - terminal) * decay,
            ),
            sp.Eq(
                s["position"],
                s["initial_position"]
                + terminal * s["t"]
                + s["mass"]
                * (s["initial_speed"] - terminal)
                / s["drag_coefficient"]
                * (1 - decay),
            ),
            sp.Eq(s["force"], s["drag_coefficient"] * s["velocity"]),
            sp.Eq(s["distance"], s["position"] - s["initial_position"]),
        ]

    return build


def motion(
    initial_speed=None,
    drag_coefficient=None,
    mass=None,
    t=None,
    g=None,
    initial_position=None,
    *,
    mode="coast",
    velocity=None,
    position=None,
    force=None,
    terminal_speed=None,
    distance=None,
):
    """Solve linear-drag coasting or falling motion from partial state data.

    The returned table contains the complete state, including velocity,
    position, distance, drag force, and a time constant. ``mode='coast'``
    uses ``v=v0*exp(-b*t/m)``; ``mode='fall'`` uses downward-positive motion
    with gravity and includes terminal speed. Missing values are inferred when
    the equations determine them. Defaults are used only when needed:
    ``initial_position=0 m``, and for falling motion ``initial_speed=0 m/s``
    and ``g=9.81 m/s^2``.
    """
    if mode not in ("coast", "fall"):
        raise PhyscriptsError("mode must be 'coast' or 'fall'")
    if mode == "coast" and terminal_speed is not None:
        raise InconsistentDataError(
            "terminal_speed is not defined for coasting with no gravity; "
            "use mode='fall'"
        )

    if mode == "coast":
        names = (
            "initial_speed",
            "drag_coefficient",
            "mass",
            "t",
            "initial_position",
            "velocity",
            "position",
            "force",
            "distance",
        )
        positive = {"drag_coefficient", "mass"}
        nonnegative = {
            "initial_speed",
            "t",
            "velocity",
            "force",
            "distance",
        }
        defaults = {"initial_position": Q_(0, "m")}
        requirements = [
            "initial_speed, drag_coefficient, mass, and t; initial_position "
            "defaults to 0 m; velocity or position can replace t when they "
            "determine it"
        ]
    else:
        names = (
            "mass",
            "drag_coefficient",
            "initial_speed",
            "t",
            "g",
            "initial_position",
            "terminal_speed",
            "velocity",
            "position",
            "force",
            "distance",
        )
        positive = {"mass", "drag_coefficient", "g", "terminal_speed"}
        nonnegative = {
            "initial_speed",
            "t",
            "velocity",
            "force",
            "distance",
        }
        defaults = {
            "initial_speed": Q_(0, "m/s"),
            "g": DEFAULT_G,
            "initial_position": Q_(0, "m"),
        }
        requirements = [
            "mass, drag_coefficient, and t; initial_speed, g, and "
            "initial_position default when they are not inferred"
        ]

    supplied = _supplied(
        initial_speed=initial_speed,
        drag_coefficient=drag_coefficient,
        mass=mass,
        t=t,
        g=g,
        initial_position=initial_position,
        terminal_speed=terminal_speed,
        velocity=velocity,
        position=position,
        force=force,
        distance=distance,
    )
    _check_allowed("linear", supplied, names)
    solutions = solve_system(
        _motion_equations(mode),
        names,
        supplied,
        units=_units_for("linear", names),
        positive=positive,
        nonnegative=nonnegative,
        requirements=requirements,
        defaults=defaults,
        propagate_only=True,
    )

    tables = []
    for solution in solutions:
        values = dict(solution)
        values["time_constant"] = values["mass"] / values["drag_coefficient"]
        if mode == "coast":
            values["limiting_distance"] = (
                values["time_constant"] * values["initial_speed"]
            )
        table = ResultTable({"model": "linear", "mode": mode})
        for name in (*names, "time_constant", "limiting_distance"):
            if name in values:
                table[name] = _output_value("linear", name, values[name])
        tables.append(table)
    return _one_or_many(tables)


# Keep callable references for the dispatcher, whose keyword arguments have
# the same names as these public functions.
_force_operation = force
_terminal_speed_operation = terminal_speed


def solve(
    mass=None,
    speed=None,
    terminal_speed=None,
    drag_coefficient=None,
    air_density=None,
    area=None,
    radius=None,
    viscosity=None,
    g=None,
    force=None,
    initial_speed=None,
    t=None,
    initial_position=None,
    velocity=None,
    position=None,
    distance=None,
    *,
    model=None,
    mode=None,
):
    """Dispatch to the unified force, terminal-speed, or motion operation.

    Supplying motion data selects :func:`motion`; supplying mass, gravity, or
    terminal speed selects :func:`terminal_speed`; otherwise the call selects
    :func:`force`.  ``mode='coast'`` or ``mode='fall'`` can explicitly select
    the motion operation.
    """
    if mode is not None or t is not None or initial_speed is not None:
        return motion(
            initial_speed=initial_speed,
            drag_coefficient=drag_coefficient,
            mass=mass,
            t=t,
            g=g,
            initial_position=initial_position,
            mode=mode or ("fall" if g is not None else "coast"),
            velocity=velocity,
            position=position,
            force=force,
            terminal_speed=terminal_speed,
            distance=distance,
        )
    if mass is not None or terminal_speed is not None or g is not None:
        if speed is not None:
            raise InconsistentDataError(
                "speed is a force-law input, not a terminal-equilibrium input; "
                "use terminal_speed or call force()"
            )
        return _terminal_speed_operation(
            mass=mass,
            drag_coefficient=drag_coefficient,
            air_density=air_density,
            area=area,
            radius=radius,
            viscosity=viscosity,
            g=g,
            terminal_speed=terminal_speed,
            force=force,
            model=model,
        )
    return _force_operation(
        speed=speed,
        drag_coefficient=drag_coefficient,
        air_density=air_density,
        area=area,
        radius=radius,
        viscosity=viscosity,
        force=force,
        model=model,
    )


# ---------------------------------------------------------------------------
# Specific adapters.  They deliberately contain no independent physics: all
# formulas and consistency checks live in the unified functions above.


def _adapter_value(result, name):
    if isinstance(result, list):
        raise PhyscriptsError(f"the adapter expected one {name}, got multiple solutions")
    return result[name]


def linear_force(speed, drag_coefficient):
    """Magnitude of linear drag, $F_d = b v$."""
    return _adapter_value(
        force(speed=speed, drag_coefficient=drag_coefficient, model="linear"), "force"
    )


def quadratic_force(speed, air_density, drag_coefficient, area):
    """Magnitude of quadratic drag, $F_d = \\tfrac12 \\rho C_d A v^2$."""
    return _adapter_value(
        force(
            speed=speed,
            air_density=air_density,
            drag_coefficient=drag_coefficient,
            area=area,
            model="quadratic",
        ),
        "force",
    )


def stokes_force(speed, radius, viscosity):
    """Magnitude of Stokes drag on a sphere, $F_d = 6\\pi\\eta r v$."""
    return _adapter_value(
        force(speed=speed, radius=radius, viscosity=viscosity, model="stokes"),
        "force",
    )


def terminal_speed_linear(mass, drag_coefficient, g=None):
    """Terminal speed for linear drag, $v_t = mg/b$."""
    return _adapter_value(
        terminal_speed(mass=mass, drag_coefficient=drag_coefficient, g=g, model="linear"),
        "terminal_speed",
    )


def terminal_speed_quadratic(mass, air_density, drag_coefficient, area, g=None):
    """Terminal speed for quadratic drag, $v_t = \\sqrt{2mg/(\\rho C_d A)}$."""
    return _adapter_value(
        terminal_speed(
            mass=mass,
            air_density=air_density,
            drag_coefficient=drag_coefficient,
            area=area,
            g=g,
            model="quadratic",
        ),
        "terminal_speed",
    )


def terminal_speed_stokes(mass, radius, viscosity, g=None):
    """Terminal speed for Stokes drag, $v_t = mg/(6\\pi\\eta r)$."""
    return _adapter_value(
        terminal_speed(
            mass=mass, radius=radius, viscosity=viscosity, g=g, model="stokes"
        ),
        "terminal_speed",
    )


def linear_decay_velocity(initial_speed, drag_coefficient, mass, t):
    """Velocity of a coasting object under linear drag, $v=v_0e^{-bt/m}$."""
    return _adapter_value(
        motion(
            initial_speed=initial_speed,
            drag_coefficient=drag_coefficient,
            mass=mass,
            t=t,
            mode="coast",
        ),
        "velocity",
    )


def linear_decay_position(initial_speed, drag_coefficient, mass, t):
    """Distance travelled by a coasting object under linear drag."""
    return _adapter_value(
        motion(
            initial_speed=initial_speed,
            drag_coefficient=drag_coefficient,
            mass=mass,
            t=t,
            mode="coast",
        ),
        "distance",
    )


def linear_fall_velocity(mass, drag_coefficient, t, initial_speed="0 m/s", g=None):
    """Downward velocity of a falling object with linear drag."""
    return _adapter_value(
        motion(
            initial_speed=initial_speed,
            drag_coefficient=drag_coefficient,
            mass=mass,
            t=t,
            g=g,
            mode="fall",
        ),
        "velocity",
    )


# A descriptive alias for callers who prefer a verb other than ``solve``.
calculate = solve


__all__ = [
    "calculate",
    "force",
    "linear_decay_position",
    "linear_decay_velocity",
    "linear_fall_velocity",
    "linear_force",
    "motion",
    "quadratic_force",
    "solve",
    "stokes_force",
    "terminal_speed",
    "terminal_speed_linear",
    "terminal_speed_quadratic",
    "terminal_speed_stokes",
]
