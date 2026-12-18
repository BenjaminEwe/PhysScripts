# Motion Along a Straight Line (1D Kinematics)

`physcripts.kinematics_1d` solves one-dimensional kinematics problems from
OpenStax University Physics vol. 1, chapter 3: displacement, average and
instantaneous velocity and acceleration, motion with constant acceleration,
free fall, and integration of acceleration. Every result comes back as a
[Pint](https://pint.readthedocs.io/) quantity with a unit.

Inputs carry their unit in the value itself: pass strings like `"2 m"`,
`"45m"`, `"220 km/h"` or `"2 minute"` (see
[Input Formats](index.md#input-formats)). Pint `Quantity` objects and plain
numbers are also accepted everywhere. Ambiguous compact units (`"2ms"`,
`"2min"`) are rejected with `UnitParseError` rather than guessed at.

```python
from physcripts.kinematics_1d import average, displacement, freefall, instantaneous, integration, relative, suvat
```

## Position and Displacement

### displacement.total

Total (signed) displacement from a list of individual displacement legs.
Positive and negative legs mix freely; the sign is the direction.

```python
displacement.total(["2.0 m", "-4.0 m"])
# <Quantity(-2.0, 'meter')>
```

### displacement.distance

Total distance traveled: the sum of the *magnitudes* of the legs. Always positive.

```python
displacement.distance(["2.0 m", "-4.0 m"])
# <Quantity(6.0, 'meter')>
```

### displacement.magnitude

Magnitude (absolute value) of the total displacement: how far the body ended
up from its start, ignoring direction.

```python
displacement.magnitude(["2.0 m", "-4.0 m"])
# <Quantity(2.0, 'meter')>
```

## Average Velocity and Speed

### average.velocity

Average velocity over an interval: (end position − start position) / elapsed
time. Signed.

```python
average.velocity(x_start="30 m", x_end="10 m", t_start="2 s", t_end="7 s")
# <Quantity(-4.0, 'meter / second')>
```

!!! warning
    Raises `ZeroIntervalError` when the elapsed time is zero or negative. The
    mean of the endpoint velocities, `(v0 + v)/2`, is only valid for *constant*
    acceleration — do not use it as a shortcut in general.

### average.speed

Distance traveled divided by elapsed time. Always positive.

```python
average.speed(distance="6.0 m", elapsed_time="2 s")
# <Quantity(3.0, 'meter / second')>
```

## Relative Motion

### relative.boat

Speed of a boat relative to the water, given the current speed and the times
needed to cover the same distance downstream and upstream. With $L$ the
distance, $v_0$ the current speed, $v$ the boat's speed relative to the water
and $t_{\text{down}}$, $t_{\text{up}}$ the two times:

$$
\frac{L}{v + v_0} = t_{\text{down}}, \qquad
\frac{L}{v - v_0} = t_{\text{up}}
\;\Longrightarrow\;
v = v_0\,\frac{t_{\text{down}} + t_{\text{up}}}{t_{\text{up}} - t_{\text{down}}}
$$

```python
relative.boat(current_speed="2 m/s", t_downstream="3 s", t_upstream="6 s")
# <Quantity(6.0, 'meter / second')>   # = 3 × current when t_up = 2 t_down
```

## Instantaneous Quantities

Derivatives are computed numerically on unit-aware callables — a function
that takes a time Quantity and returns a position/velocity Quantity. Build
one with `instantaneous.from_expression` or write your own.

!!! note
    Derivatives are checked with two step sizes; if the estimates disagree the
    functions raise `NonDifferentiableError` instead of returning a wrong value.

### instantaneous.velocity

Instantaneous velocity as dx/dt at a time, evaluated on a unit-aware callable
`x(t)`.

```python
x = instantaneous.from_expression("5.0*t^2 m")
instantaneous.velocity(position=x, t="2 s")
# <Quantity(20.0, 'meter / second')>
```

### instantaneous.speed

The magnitude of a velocity: the sign of a velocity result gives the direction
of motion, the speed does not.

```python
instantaneous.speed("-12 m/s")
# <Quantity(12.0, 'meter / second')>
```

### instantaneous.acceleration

Instantaneous acceleration as dv/dt at a time, on a unit-aware callable `v(t)`.

```python
v = instantaneous.from_expression("3.0*t^2 m/s")
instantaneous.acceleration(velocity=v, t="2 s")
# <Quantity(12.0, 'meter / second^2')>
```

### instantaneous.derivative

The general engine behind `velocity` and `acceleration`: the unit-aware
derivative `df/dt` of any callable `f(t)` whose output is a Quantity, with the
units of `f`'s output divided by seconds. Use it directly for anything that is
neither a position nor a velocity — here, the power delivered by a motor whose
energy output grows with time:

```python
E = instantaneous.from_expression("2.0*t^3 J")
instantaneous.derivative(f=E, t="2 s")
# <Quantity(24.0, 'joule / second')>
```

### instantaneous.from_expression

Turns a string like `"5.0*t^2 m"` into the unit-aware callable `f(t)` the
functions above take: the expression is parsed with sympy (`^` is accepted
for powers), the trailing token is the unit of the function's output, and
`t` is in seconds. Write your own Python function instead if you prefer.

```python
x = instantaneous.from_expression("5.0*t^2 m")
x("2 s")
# <Quantity(20.0, 'meter')>
```

## Motion with Constant Acceleration (SUVAT)

### suvat.solve

The constant-acceleration solver (ch. 3.4). Give any complete subset of
`x0, x, v0, v, a, t` (in any compatible units — `km/h`, `t`, `kN`, … are
converted); `x0` defaults to 0 m. Every remaining unknown is returned in a
`Solution` with `.displacement` and `.distance` properties.

```python
sol = suvat.solve(v0="220 km/h", v="0 m/s", t="4.60 s")
sol.a             # <Quantity(-13.285024, 'meter / second^2')>
sol.displacement  # <Quantity(140.55556, 'meter')>
```

When an equation of motion is quadratic in the unknown, a *list* of
`Solution` objects is returned, one per root:

```python
sols = suvat.solve(v0="10.0 m/s", a="-9.81 m/s^2", x="3.0 m")
[s.t for s in sols]   # [<Quantity(0.366, 'second')>, <Quantity(1.673, 'second')>]
```

!!! warning
    - Contradictory overdetermined input raises `InconsistentDataError`
      (e.g. `x0=0, v0=0, a=2, t=3` together with `x=10`).
    - Too little input raises `InsufficientDataError`, listing what is missing.

## Free Fall

All functions take an optional `g` (default 9.81 m/s²) and, where relevant,
a `start_height` (default 0 m). Initial velocity `v0` is positive upward.

### freefall.time_to_ground

Time when a body launched from `start_height` with initial velocity `v0`
(positive upward) reaches the ground. Default mode returns the smallest
positive (physical) time; `all_roots=True` returns every mathematical root.

```python
freefall.time_to_ground(start_height="1.60 m", v0="4.20 m/s", g="9.82 m/s^2")
# <Quantity(1.141, 'second')>
freefall.time_to_ground(start_height="1.6m", v0="4.2m/s", g="9.82m/s^2", all_roots=True)
# [<Quantity(-0.286, 'second')>, <Quantity(1.141, 'second')>]
```

### freefall.time_to_height

Times at which a vertical throw reaches a given height. Raises
`UnreachableError` if the trajectory never gets there.

```python
freefall.time_to_height(v0="20 m/s", target_height="15 m")
# <Quantity(0.991, 'second')>
freefall.time_to_height(v0="20 m/s", target_height="15 m", all_roots=True)
# [<Quantity(0.991, 'second')>, <Quantity(3.087, 'second')>]
```

### freefall.apex

`(time_to_apex, max_height)` for a vertical throw with `v0 > 0`.

```python
freefall.apex("20 m/s")
# (<Quantity(2.039, 'second')>, <Quantity(20.387, 'meter')>)
```

### freefall.meeting

Where a ball thrown upward from the ground at `v0` meets a ball dropped from
`drop_height` at the same instant. Returns `(meeting_time, meeting_height)`.

```python
freefall.meeting(v0_thrown="50 m/s", drop_height="100 m")
# (<Quantity(2.0, 'second')>, <Quantity(80.38, 'meter')>)
```

### freefall.local_g

Local gravitational acceleration from a drop test from rest: `g = 2h/t²`.

```python
freefall.local_g(drop_height="1.80 m", fall_time="0.87 s")
# <Quantity(4.756, 'meter / second^2')>
```

## Motion from Acceleration and Graphs

### integration.from_acceleration

Builds `v(t)` and `x(t)` callables (a `Motion` with `.velocity_at(t)` and
`.position_at(t)`) from an acceleration. The acceleration is either a constant
Quantity or a list of contiguous `(a, t_start, t_end)` segments. The initial
state comes from either `v0`/`x0`, or — for backward integration — a known
velocity anchor `(t_ref, v_ref)`.

```python
m = integration.from_acceleration(a="2.0 m/s^2", v0="0 m/s", x0="0 m")
m.velocity_at("3.0 s")   # <Quantity(6.0, 'meter / second')>
m.position_at("3.0 s")   # <Quantity(9.0, 'meter')>

segments = [("1.0 m/s^2", "0 s", "1.0 s"), ("0.5 m/s^2", "1.0 s", "2.0 s")]
m = integration.from_acceleration(a=segments, v0="0 m/s")
m.position_at("2.0 s")   # <Quantity(1.75, 'meter')>

# The same segments, anchored backwards: the car is at rest at t = 2 s.
m = integration.from_acceleration(a=segments, t_ref="2 s", v_ref="0 m/s")
m.velocity_at("0 s")     # <Quantity(-1.5, 'meter / second')>
```

### integration.from_samples

A callable from tabulated samples, dispatched on the sample dimension:
velocity samples give a position `x(t)` (trapezoidal integration with linear
interpolation — the scripted version of reading a v–t graph); acceleration
samples give a velocity `v(t)` anchored at a known `(t_ref, v_ref)` point.

```python
pos = integration.from_samples(
    times=["0 s", "2 s", "6 s", "10 s"],
    values=["0 m/s", "4 m/s", "4 m/s", "0 m/s"],
    x0="10.0 m",
)
pos("10 s")   # <Quantity(38.0, 'meter')>
```

## Uncertainty Propagation

### Measurement

`physcripts.Measurement` carries a value and an independent (standard)
uncertainty and propagates it through arithmetic in quadrature:

```python
from physcripts import Measurement
L = Measurement("10.00 +/- 0.10 m")
(L / "2 s").mean(L / "5 s")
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
from physcripts.kinematics_1d import suvat

sol = suvat.solve(v0="220 km/h", v="0 m/s", t="4.60 s")
print(sol.a)            # -13.29 m/s^2
print(sol.distance)     # 140.6 m ≈ 141 m
```

### Two balls meeting in free fall

A ball is thrown straight up from the ground at 50 m/s; at the same instant
another ball is dropped from 100 m above the ground. Where do they meet?

---

```python
from physcripts.kinematics_1d import freefall

t_meet, y_meet = freefall.meeting(v0_thrown="50 m/s", drop_height="100 m")
print(t_meet, y_meet)   # 2.00 s, 80.4 m
```
