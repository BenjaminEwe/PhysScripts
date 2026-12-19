# PhysScripts

A set of Python scripts to solve problems in physics, based generally on
[OpenStax *University Physics*](https://openstax.org/details/books/university-physics-volume-1)
volumes 1 and 2.

## Chapters

Documentation for each chapter is added as its features are implemented:

- [Kinematics in one dimension](kinematics_1d.md) — position, displacement,
  velocity, acceleration, free fall, and the SUVAT equations.
- [Applications of Newton's Laws](newton_applications.md) — connected systems,
  friction, centripetal force, drag, and terminal speed.
- [Work and Kinetic Energy](work_energy.md) — work, kinetic energy, the
  work-energy theorem, and power.
- [Linear Momentum and Collisions](linear_momentum.md) — momentum, impulse,
  collisions, center of mass, and rocket propulsion.
- [Fixed-Axis Rotation](rotation.md) — rotational kinematics, moments of
  inertia, torque, rotational dynamics, work, and power.
- [Angular Momentum](angular_momentum.md) — rolling motion, particle and
  rigid-body angular momentum, conservation, and gyroscope precession.
- [Temperature and Heat](temperature_heat.md) — temperature scales, thermal
  expansion, specific heat, calorimetry, phase changes, and heat transfer.
- [Kinetic Theory of Gases](kinetic_theory.md) — ideal and van der Waals gases,
  molecular motion, equipartition, and Maxwell–Boltzmann speed distributions.

## Notebook Results

Functions that return several named values use `ResultTable`, a dictionary
compatible container with attribute access (`result.value` or
`result["value"]`) and an HTML table representation in Jupyter. The SUVAT and
rotational `Solution` objects provide the same `as_dict()` and notebook HTML
views. Unified solvers accept a sufficient subset of the input variables,
infer the remaining values, and verify all supplied constraints; missing,
contradictory, and physically impossible inputs have distinct errors.

## Input Formats

Every function argument that carries a unit accepts three forms: a Pint
`Quantity` (`Q_(2.0, "m")`), a plain number (dimensionless), or a string.
Strings are parsed by the package's `q()` helper, which accepts

- a number with a space before the unit: `"2 m"`, `"9.81 m/s^2"`, `"220 km/h"`;
- a compact number glued to the unit: `"2m"`, `"9.81m/s^2"`;
- full unit names, plural or singular: `"2 meter"`, `"2 meters"`, `"2 minute"`.

Compact single-word units are accepted **only when the unit has exactly one
possible reading**. Strings that pint could read in more than one way are
rejected with `physcripts.UnitParseError` instead of being guessed at — no
answer is better than a wrong answer. For example:

| Input | Result |
| --- | --- |
| `"2m"`, `"2 m"` | 2 meter |
| `"2ms"`, `"2 ms"` | rejected — millisecond or meter·second |
| `"2min"`, `"2 min"` | rejected — minute or meter·inch |
| `"2amps"`, `"2 amps"` | rejected — pint would read this as attometer/second |
| `"2 millisecond"` | 2 millisecond |
| `"2 m s"` | 2 meter·second (explicit separation) |
| `"2 m**2"` | 2 square meter |

The error message lists every possible reading and a spelling that works.
As a rule of thumb: symbol+symbol collisions (`ms`, `min`, `mN`, `Pa`) need
the unit spelled out (`"2 millisecond"`, `"2 minute"`, `"2 pascal"`) or the
factors separated (`"2 m s"`); everything else (`m`, `km`, `cm`, `mm`, `hr`,
`mol`, `mmHg`, `m/s`, `km/h`) works in any of the three forms.

`Measurement` additionally takes a single `"value ± uncertainty unit"` string
(`Measurement("10.00 ± 0.10 m")`), with the trailing unit applying to both
parts. The ASCII separator `"+/-"` works in place of `"±"` — no special
keyboard needed: `Measurement("10.00 +/- 0.10 m")`.

See the [Units Reference](units.md) for every supported unit, its symbol, and
all alternative names, grouped by subject.

## Limitations and Assumptions

The package is under active development; coverage of the curriculum grows
chapter by chapter. All functions take and return quantities with units.
