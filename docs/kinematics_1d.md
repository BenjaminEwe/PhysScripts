# Motion Along a Straight Line (1D Kinematics)

`physcripts.kinematics_1d` solves one-dimensional kinematics problems from
OpenStax University Physics vol. 1, chapter 3: displacement, average and
instantaneous velocity and acceleration, motion with constant acceleration,
free fall, and integration of acceleration. All functions work on
[Pint](https://pint.readthedocs.io/) quantities, so every input carries a unit
(`m`, `s`, `km/h`, …) and every result comes back with one.

```python
from physcripts import Q_
from physcripts.kinematics_1d import average, displacement, freefall, instantaneous, integration, relative, suvat
```

Besides `Quantity` objects, every unit-carrying argument also accepts strings
like `"2 m"`, `"45m"`, `"220 km/h"` or `"2 minute"` — see
[Input Formats](index.md#input-formats). Ambiguous compact units (`"2ms"`,
`"2min"`) are rejected with `UnitParseError` rather than guessed at.

## Available Commands

### displacement.total_displacement

Total (signed) displacement from a list of individual displacement legs.
Positive and negative legs mix freely; the sign is the direction.

```python
displacement.total_displacement([Q_(2.0, "m"), Q_(-4.0, "m")])
# <Quantity(-2.0, 'meter')>
```

### displacement.distance_traveled

Total distance traveled: the sum of the *magnitudes* of the legs. Always positive.

```python
displacement.distance_traveled([Q_(2.0, "m"), Q_(-4.0, "m")])
# <Quantity(6.0, 'meter')>
```

`displacement.displacement_magnitude(legs)` returns the magnitude of the total
displacement (2.0 m above).

### average.average_velocity

Average velocity over an interval: (end position − start position) / elapsed
time. Signed.

```python
average.average_velocity(Q_(30.0, "m"), Q_(10.0, "m"), Q_(2.0, "s"), Q_(7.0, "s"))
# <Quantity(-4.0, 'meter / second')>
```

!!! warning
    Raises `ZeroIntervalError` when the elapsed time is zero or negative. The
    mean of the endpoint velocities, `(v0 + v)/2`, is only valid for *constant*
    acceleration — do not use it as a shortcut in general.

### average.average_speed

Distance traveled divided by elapsed time. Always positive.

### relative.boat_speed_relative

Speed of a boat relative to the water, given the current speed and the times
needed to cover the same distance downstream and upstream:

    L/(v + v0) = t_down,   L/(v − v0) = t_up   ⟹   v = v0 (t_down + t_up)/(t_up − t_down)

```python
relative.boat_speed_relative(Q_(2.0, "m/s"), Q_(3.0, "s"), Q_(6.0, "s"))
# <Quantity(6.0, 'meter / second')>   # = 3 × current when t_up = 2 t_down
```

### instantaneous.instantaneous_velocity

Instantaneous velocity as dx/dt at a time, evaluated on a unit-aware callable
`x(t)` (build one from an expression with `physcripts.kinematics_1d.instantaneous`
helpers or your own function taking a time `Quantity` and returning a position
`Quantity`).

```python
from physcripts.kinematics_1d.instantaneous import fn_from_expression
x = fn_from_expression("5.0*t^2 m")
instantaneous.instantaneous_velocity(x, Q_(2.0, "s"))
# <Quantity(20.0, 'meter / second')>
```

### instantaneous.speed

The magnitude of a velocity: `speed(Q_(-12.0, "m/s"))` → `12.0 m/s`. The sign
of a velocity result gives the direction of motion.

### instantaneous.instantaneous_acceleration

Instantaneous acceleration as dv/dt at a time, on a unit-aware callable `v(t)`.

!!! note
    Derivatives are checked with two step sizes; if the estimates disagree the
    function raises `NonDifferentiableError` instead of returning a wrong value.

### suvat.solve

The constant-acceleration solver (ch. 3.4). Give any complete subset of
`x0, x, v0, v, a, t` (as Quantities in any compatible units — `km/h`, `t`,
`kN`, … are converted); `x0` defaults to 0 m. Every remaining unknown is
returned in a `Solution` with `.displacement` and `.distance` properties.

```python
sol = suvat.solve(v0=Q_(220, "km/h"), v=Q_(0, "m/s"), t=Q_(4.60, "s"))
sol.a             # <Quantity(-13.285024, 'meter / second^2')>
sol.displacement  # <Quantity(140.55556, 'meter')>
```

When an equation of motion is quadratic in the unknown, a *list* of
`Solution` objects is returned, one per root:

```python
sols = suvat.solve(v0=Q_(10.0, "m/s"), a=Q_(-9.81, "m/s^2"), x=Q_(3.0, "m"))
[s.t for s in sols]   # [<Quantity(0.366, 'second')>, <Quantity(1.673, 'second')>]
```

!!! warning
    - Contradictory overdetermined input raises `InconsistentDataError`
      (e.g. `x0=0, v0=0, a=2, t=3` together with `x=10`).
    - Too little input raises `InsufficientDataError`, listing what is missing.

### freefall.time_to_ground

Time when a body launched from `start_height` with initial velocity `v0`
(positive upward) reaches the ground. Default mode returns the smallest
positive (physical) time; `all_roots=True` returns every mathematical root.

```python
freefall.time_to_ground(Q_(1.60, "m"), Q_(4.20, "m/s"), Q_(9.82, "m/s^2"))
# <Quantity(1.141, 'second')>
freefall.time_to_ground(Q_(1.60, "m"), Q_(4.20, "m/s"), Q_(9.82, "m/s^2"), all_roots=True)
# [<Quantity(-0.286, 'second')>, <Quantity(1.141, 'second')>]
```

### freefall.time_to_height

Times at which a vertical throw reaches a given height. Raises
`UnreachableError` if the trajectory never gets there.

### freefall.apex

`(time_to_apex, max_height)` for a vertical throw with `v0 > 0`.

```python
freefall.apex(Q_(20.0, "m/s"))
# (<Quantity(2.039, 'second')>, <Quantity(20.387, 'meter')>)
```

### freefall.meeting_height

Where a ball thrown upward from the ground at `v0` meets a ball dropped from
`drop_height` at the same instant. Returns `(meeting_time, meeting_height)`.

```python
freefall.meeting_height(Q_(50, "m/s"), Q_(100, "m"))
# (<Quantity(2.0, 'second')>, <Quantity(80.38, 'meter')>)
```

### freefall.local_g

Local gravitational acceleration from a drop test from rest: `g = 2h/t²`.

```python
freefall.local_g(Q_(1.80, "m"), Q_(0.87, "s"))
# <Quantity(4.756, 'meter / second^2')>
```

### integration.motion_from_constant_acceleration

Builds `v(t)` and `x(t)` callables from `a`, `v0`, `x0` (the initial conditions
are required).

```python
m = integration.motion_from_constant_acceleration(Q_(2.0, "m/s^2"), Q_(0, "m/s"), Q_(0, "m"))
m.velocity_at(Q_(3.0, "s"))   # <Quantity(6.0, 'meter / second')>
m.position_at(Q_(3.0, "s"))   # <Quantity(9.0, 'meter')>
```

### integration.motion_from_acceleration_segments

Same, for piecewise-constant acceleration given as contiguous
`(a, t_start, t_end)` segments.

```python
m = integration.motion_from_acceleration_segments(
    [(Q_(1.0, "m/s^2"), Q_(0, "s"), Q_(1.0, "s")),
     (Q_(0.5, "m/s^2"), Q_(1.0, "s"), Q_(2.0, "s"))],
    v0=Q_(0, "m/s"), x0=Q_(0, "m"),
)
m.position_at(Q_(2.0, "s"))   # <Quantity(1.75, 'meter')>
```

### integration.position_from_velocity_samples

Position by trapezoidal integration of tabulated velocity samples (linear
interpolation between samples) — the scripted version of reading a v–t graph.

```python
pos = integration.position_from_velocity_samples(
    [Q_(0, "s"), Q_(2, "s"), Q_(6, "s"), Q_(10, "s")],
    [Q_(0, "m/s"), Q_(4, "m/s"), Q_(4, "m/s"), Q_(0, "m/s")],
    x0=Q_(10.0, "m"),
)
pos(Q_(10, "s"))   # <Quantity(38.0, 'meter')>
```

### integration.velocity_from_acceleration_segments / velocity_from_acceleration_samples

Velocity by integrating tabulated or piecewise-constant acceleration, anchored
at a known `(t_ref, v_ref)` point — useful for backward integration, e.g. a
car at rest at a known final time.

### Measurement

`physcripts.Measurement` carries a value and an independent (standard)
uncertainty and propagates it through arithmetic in quadrature:

```python
from physcripts import Measurement
L = Measurement(Q_(10.00, "m"), Q_(0.10, "m"))
(L / Q_(2, "s")).mean(L / Q_(5, "s"))
# Measurement(3.5 m/s ± 0.027 m/s)
```

## Limitations and Assumptions

* One spatial dimension only; two- and three-dimensional motion is chapter 4.
* Free fall and the constant-acceleration solver ignore air resistance.
* The default gravitational acceleration is 9.81 m/s² — always pass the value
  your problem states (exam problems commonly use 9.82 m/s²).
* Derivatives are numerical (checked for stability); symbolic differentiation
  is not used at runtime.
* Uncertainties are independent and standard; only quadrature propagation is
  implemented.

## Worked Examples

### Stopping distance of a braking car

A car moving at 220 km/h brakes with constant acceleration and comes to rest
4.60 s after the brakes are applied. How far does it travel?

---

```python
from physcripts import Q_
from physcripts.kinematics_1d import suvat

sol = suvat.solve(v0=Q_(220, "km/h"), v=Q_(0, "m/s"), t=Q_(4.60, "s"))
print(sol.a)            # -13.29 m/s^2
print(sol.distance)     # 140.6 m ≈ 141 m
```

### Two balls meeting in free fall

A ball is thrown straight up from the ground at 50 m/s; at the same instant
another ball is dropped from 100 m above the ground. Where do they meet?

---

```python
from physcripts import Q_
from physcripts.kinematics_1d import freefall

t_meet, y_meet = freefall.meeting_height(Q_(50, "m/s"), Q_(100, "m"))
print(t_meet, y_meet)   # 2.00 s, 80.4 m
```
