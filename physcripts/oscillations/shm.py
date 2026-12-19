"""Simple harmonic motion (ch. 15.1).

A mass m on a spring of constant k (or any system with the same equation of
motion) oscillates with

* angular frequency $\\\\omega = \\\\sqrt{k/m}$,
* period $T = 2\\\\pi\\\\sqrt{m/k}$, frequency $f = 1/T$,
* position $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$,
* velocity $v(t) = -A\\\\omega\\\\sin(\\\\omega t + \\\\phi)$,
* acceleration $a(t) = -\\\\omega^2 x(t)$.
"""

import math

import sympy as sp

from .._solver import solve_system
from ..errors import InconsistentDataError, PhyscriptsError, UnreachableError
from ..results import ResultTable
from ..units import Q_, q
from ._validate import positive


_SHM_UNITS = {
    "mass": "kg",
    "spring_constant": "N/m",
    "angular_frequency": "1/s",
    "period": "s",
    "frequency": "1/s",
}

_SHM_FULL_REQUIREMENTS = [
    "mass + spring_constant, or one of those parameters plus angular_frequency, "
    "period, or frequency; omitting both parameters selects the motion-only solver"
]
_SHM_MOTION_REQUIREMENTS = [
    "any one of angular_frequency, period, or frequency; additional values "
    "are checked for consistency"
]


def _shm_equations(full):
    def build(s):
        if not full:
            return [
                sp.Eq(s["angular_frequency"] * s["period"], 2 * sp.pi),
                sp.Eq(s["angular_frequency"], 2 * sp.pi * s["frequency"]),
            ]
        return [
            sp.Eq(
                s["angular_frequency"] ** 2,
                s["spring_constant"] / s["mass"],
            ),
            sp.Eq(s["angular_frequency"] * s["period"], 2 * sp.pi),
            sp.Eq(s["angular_frequency"], 2 * sp.pi * s["frequency"]),
        ]

    return build


def _shm_table(names, values):
    table = ResultTable()
    for name in names:
        if name in values:
            table[name] = Q_(values[name], _SHM_UNITS[name])
    return table


def solve(
    mass=None,
    spring_constant=None,
    angular_frequency=None,
    period=None,
    frequency=None,
    *,
    omega=None,
):
    """Solve the mass–spring and frequency/period relations.

    Supplying either ``mass`` or ``spring_constant`` selects the complete
    mass–spring state. If both are omitted, the solver handles only
    ``angular_frequency``, ``period``, and ``frequency``. ``omega`` is accepted
    as an alias for ``angular_frequency``. All supplied values are verified,
    and the result is a :class:`ResultTable` (or a list of tables if multiple
    feasible solutions exist).
    """
    if omega is not None:
        if angular_frequency is not None:
            raise InconsistentDataError(
                "give only one of omega and angular_frequency"
            )
        angular_frequency = omega
    supplied = {
        name: value
        for name, value in {
            "mass": mass,
            "spring_constant": spring_constant,
            "angular_frequency": angular_frequency,
            "period": period,
            "frequency": frequency,
        }.items()
        if value is not None
    }
    full = mass is not None or spring_constant is not None
    names = (
        ("mass", "spring_constant", "angular_frequency", "period", "frequency")
        if full
        else ("angular_frequency", "period", "frequency")
    )
    requirements = _SHM_FULL_REQUIREMENTS if full else _SHM_MOTION_REQUIREMENTS
    solutions = solve_system(
        _shm_equations(full),
        names,
        supplied,
        units=_SHM_UNITS,
        positive=set(names),
        requirements=requirements,
        propagate_only=True,
    )
    tables = [_shm_table(names, values) for values in solutions]
    return tables[0] if len(tables) == 1 else tables


def _shm_adapter(result, name):
    if isinstance(result, list):
        raise PhyscriptsError(f"expected one {name}, got multiple solutions")
    return result[name]


def angular_frequency(spring_constant, mass):
    """Angular frequency of a mass on a spring: $\\\\omega = \\\\sqrt{k/m}$."""
    return _shm_adapter(
        solve(spring_constant=spring_constant, mass=mass), "angular_frequency"
    )


def period(mass, spring_constant):
    """Period of a mass on a spring: $T = 2\\\\pi\\\\sqrt{m/k}$."""
    return _shm_adapter(
        solve(mass=mass, spring_constant=spring_constant), "period"
    )


def frequency(mass, spring_constant):
    """Frequency of a mass on a spring: $f = 1/T = (1/2\\\\pi)\\\\sqrt{k/m}$."""
    return _shm_adapter(
        solve(mass=mass, spring_constant=spring_constant), "frequency"
    )


def period_from_angular_frequency(omega):
    """Period from the angular frequency: $T = 2\\\\pi/\\\\omega$."""
    return _shm_adapter(solve(angular_frequency=omega), "period")


def phase_constant(amplitude, initial_position, initial_velocity=None):
    """Phase constant(s) $\\\\phi$ of $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$.

    From the initial position alone both $+\\\\arccos(x_0/A)$ and its negative
    are consistent, so a list of the two candidates is returned. With
    ``initial_velocity`` given, the sign of $v_0 = -A\\\\omega\\\\sin\\\\phi$
    (with $\\\\omega > 0$) picks the unique answer.

    Raises :class:`~physcripts.errors.UnreachableError` when the initial
    position does not lie within the amplitude.
    """
    a = positive(amplitude, "amplitude")
    x0 = q(initial_position).to_base_units()
    if abs(x0) > a:
        raise UnreachableError(
            f"the initial position {x0:~P} cannot exceed the amplitude {a:~P}"
        )
    cos_phi = max(-1.0, min(1.0, (x0 / a).magnitude))
    phi = math.acos(cos_phi)
    if initial_velocity is None:
        return [Q_(phi, "rad"), Q_(-phi, "rad")]
    v0 = q(initial_velocity).to_base_units()
    if v0.magnitude > 0:
        phi = -phi
    return Q_(phi, "rad")


def evaluate(amplitude, angular_frequency, phase_constant, t):
    """Position, velocity and acceleration of $x(t) = A\\\\cos(\\\\omega t + \\\\phi)$
    at time t, as a dict with the keys ``"position"``, ``"velocity"`` and
    ``"acceleration"``."""
    a = positive(amplitude, "amplitude")
    w = positive(angular_frequency, "angular_frequency")
    phi = q(phase_constant).to_base_units()
    t_q = q(t).to_base_units()
    angle = (w * t_q + phi).magnitude
    return ResultTable({
        "position": a * math.cos(angle),
        "velocity": -a * w * math.sin(angle),
        "acceleration": -w**2 * a * math.cos(angle),
    })


def max_speed(amplitude, angular_frequency):
    """Maximum speed of the oscillator, reached at the equilibrium position:
    $v_{\\\\max} = A\\\\omega$."""
    a = positive(amplitude, "amplitude")
    w = positive(angular_frequency, "angular_frequency")
    return a * w
