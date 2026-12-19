# Applications of Newton's Laws

`physcripts.newton_applications` solves problems from OpenStax University
Physics vol. 1, chapter 6: connected objects, static and kinetic friction,
centripetal force, and drag with terminal speed. Every physical result is a
[Pint](https://pint.readthedocs.io/) quantity with a unit.

Inputs carry their unit in the value itself: pass strings such as `"100.0 N"`,
`"25.0 m/s"` or `"30.0 degree"` (see [Input Formats](index.md#input-formats)).
Pint `Quantity` objects are accepted everywhere. Friction and drag coefficients
are dimensionless and may be given as numbers.

```python
from physcripts.newton_applications import connected, centripetal, drag, friction
```

## Connected Systems

The connected-object helpers assume ideal, massless, inextensible strings and
frictionless, massless pulleys.

### connected.suspended_tensions

Tensions in two wires supporting a stationary mass. Each angle is measured
above the horizontal, with the wires pulling outward and upward. For wire
angles $\theta_L$ and $\theta_R$, the equilibrium equations give
$T_L = mg\cos\theta_R/\sin(\theta_L+\theta_R)$ and
$T_R = mg\cos\theta_L/\sin(\theta_L+\theta_R)$.

```python
connected.suspended_tensions(mass="15.0 kg", left_angle="30.0 degree", right_angle="30.0 degree")
# {'left': Quantity(147.15000000000003, "kilogram * meter / second ** 2"), 'right': Quantity(147.15000000000003, "kilogram * meter / second ** 2")}
```

### connected.attached_blocks

A block on a frictionless horizontal surface connected over a pulley to a
hanging block. The hanging block descends; the returned acceleration is the
magnitude shared by both blocks, and the tension is the same throughout the
ideal string.

```python
connected.attached_blocks(surface_mass="5.0 kg", hanging_mass="2.0 kg")
# {'acceleration': Quantity(2.802857142857143, "meter / second ** 2"), 'tension': Quantity(14.014285714285714, "kilogram * meter / second ** 2")}
```

### connected.atwood_machine

Acceleration magnitude and string tension for an Atwood machine. The heavier
mass descends. Equal masses are allowed and give zero acceleration.

```python
connected.atwood_machine(mass1="5.0 kg", mass2="2.0 kg")
# {'acceleration': Quantity(4.204285714285715, "meter / second ** 2"), 'tension': Quantity(28.028571428571432, "kilogram * meter / second ** 2")}
```

## Friction

Kinetic friction has magnitude $F_k = \mu_k N$. Static friction supplies only
the force required for equilibrium, up to $F_{s,max} = \mu_s N$.

### friction.kinetic_force

Magnitude of kinetic friction for a given normal force and coefficient.

```python
friction.kinetic_force(normal_force="100.0 N", coefficient=0.4)
# Quantity(40.0, "kilogram * meter / second ** 2")  (≈ 40 N)
```

### friction.static_maximum

Maximum static-friction magnitude before slipping.

```python
friction.static_maximum(normal_force="100.0 N", coefficient=0.5)
# Quantity(50.0, "kilogram * meter / second ** 2")  (≈ 50 N)
```

### friction.static_force

Static friction needed to balance a required tangential force. If the required
force exceeds the static maximum, an error is raised because no static
equilibrium exists; use `friction_response` to obtain the kinetic result.

```python
friction.static_force(required_force="40.0 N", normal_force="100.0 N", coefficient=0.5)
# Quantity(40.0, "kilogram * meter / second ** 2")  (≈ 40 N)
```

### friction.friction_response

Determine whether a required force is balanced statically or causes slipping.
The returned dictionary contains `regime`, `friction_force`, and `slips`.

```python
friction.friction_response(required_force="60.0 N", normal_force="100.0 N", static_coefficient=0.5, kinetic_coefficient=0.4)
# {'regime': 'kinetic', 'friction_force': Quantity(40.0, "kilogram * meter / second ** 2"), 'slips': True}
```

### friction.incline_acceleration

Signed acceleration of a block sliding down an incline with kinetic friction.
Positive is down the slope; a negative result means the block slows down. The
angle is measured from the horizontal and must be in $[0, 90^\circ)$.

```python
friction.incline_acceleration(mass="50.0 kg", angle="13.0 degree", coefficient=0.1)
# Quantity(1.250912809559, "meter / second ** 2")
```

## Centripetal Force

For uniform circular motion, $F_c = m v^2/r = m\omega^2 r$. Exactly one motion
description—speed, angular velocity, period, frequency, or rotational speed—
must be supplied to `centripetal.force` and `centripetal.radius_from_force`.

### centripetal.force

Magnitude of the net force causing uniform circular motion.

```python
centripetal.force(mass="900.0 kg", radius="500.0 m", speed="25.0 m/s")
# Quantity(1125.0, "kilogram * meter / second ** 2")  (≈ 1125 N)
```

An angular-velocity input can be used instead:

```python
centripetal.force(mass="2.0 kg", radius="0.5 m", angular_velocity="4.0 rad/s")
# Quantity(16.0, "kilogram * meter / second ** 2")  (≈ 16 N)
```

### centripetal.radius_from_force

Radius of curvature inferred from the centripetal force, mass, and motion.

```python
centripetal.radius_from_force(force="1125.0 N", mass="900.0 kg", speed="25.0 m/s")
# Quantity(500.0, "meter")
```

### centripetal.minimum_static_coefficient

Minimum static coefficient when friction alone supplies the radial force on a
flat curve: $\mu_s = F_c/N$.

```python
centripetal.minimum_static_coefficient(centripetal_force="1125.0 N", normal_force="8829.0 N")
# Quantity(0.127420998980632, "dimensionless")
```

### centripetal.unbanked_curve_coefficient

Convenience calculation of the minimum static coefficient for a car on an
unbanked curve, using $N = mg$.

```python
centripetal.unbanked_curve_coefficient(mass="900.0 kg", radius="500.0 m", speed="25.0 m/s")
# Quantity(0.127420998980632, "dimensionless")
```

### centripetal.banked_angle

Frictionless banking angle for a curve, $\tan\theta = v^2/(rg)$.

```python
centripetal.banked_angle(radius="500.0 m", speed="25.0 m/s")
# Quantity(0.1267380328051085, "radian")
```

## Drag and Terminal Speed

The unified helpers return drag magnitudes for nonnegative speeds. Linear drag
is $F_d = bv$, quadratic drag is $F_d = \tfrac12\rho C_d A v^2$, and Stokes
drag for a sphere is $F_d = 6\pi\eta r v$. A linear coefficient has units of
kg/s; a quadratic coefficient is dimensionless.

### drag.force

Calculate a force or infer a missing variable from a sufficient combination of
inputs. The model is inferred from the variables where possible, or can be
specified explicitly. The result is a `ResultTable`: use either `result.force`
or `result["force"]`. Jupyter displays the complete result as a table.

```python
result = drag.force(speed="10.0 m/s", drag_coefficient="2.0 kg/s")
result.force
# Quantity(20.0, "newton")

inferred = drag.force(speed="10.0 m/s", force="20 N", model="linear")
inferred.drag_coefficient
# Quantity(2.0, "kilogram / second")
```

For quadratic drag, any four independent values from `speed`, `air_density`,
`drag_coefficient`, `area`, and `force` are sufficient. For Stokes drag, any
three independent values from `speed`, `radius`, `viscosity`, and `force` are
sufficient. Missing input raises `InsufficientDataError` with the usable
combinations. Extra input is checked against the equation; contradictory input
raises `InconsistentDataError`.

### drag.terminal_speed

Solve terminal equilibrium using $F_d=F_{\\mathrm{drag}}(v_t)$ and $F_d=mg$.
The result contains the complete terminal state, not just one isolated value.
The gravitational acceleration defaults to 9.81 m/s² only when it cannot be
inferred from the supplied data.

```python
terminal = drag.terminal_speed(mass="2.0 kg", drag_coefficient="4.0 kg/s")
terminal.terminal_speed
# Quantity(4.905, "meter / second")
terminal.force
# Quantity(19.62, "newton")

inferred = drag.terminal_speed(
    mass="2.0 kg", terminal_speed="4.905 m/s", model="linear"
)
inferred.drag_coefficient
# Quantity(4.0, "kilogram / second")
```

The same operation supports quadratic and Stokes models. If several physically
feasible solutions exist, a list of result tables is returned; negative roots
are discarded. Zero drag does not have a finite terminal speed.

### drag.motion

Return velocity, position, distance, drag force, and other derived quantities
for linear-drag motion in one table. A sufficient subset of the state variables
can be supplied and missing values inferred; defaults are used only when needed.
`mode="coast"` uses $v=v_0e^{-bt/m}$; `mode="fall"` uses downward-positive
motion with gravity and includes terminal speed. Physically impossible inverse
inputs raise `UnreachableError`, while contradictory extra values raise
`InconsistentDataError`.

```python
motion = drag.motion(
    initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s"
)
motion.velocity
# Quantity(2.6812801841425573, "meter / second")
motion.distance
# Quantity(32.96799539643607, "meter")

falling = drag.motion(mass="2.0 kg", drag_coefficient="4.0 kg/s", t="1.0 s", mode="fall")
falling.velocity
# Quantity(4.241180435724415, "meter / second")
```

Optional output values passed to `motion` are verified rather than ignored.
The older `linear_force`, `quadratic_force`, `stokes_force`,
`terminal_speed_linear`, `terminal_speed_quadratic`, `terminal_speed_stokes`,
`linear_decay_velocity`, `linear_decay_position`, and `linear_fall_velocity`
names remain as thin adapters for existing notebooks; they contain no separate
physics implementations.

## Limitations and Assumptions

* Strings and pulleys in the connected-system helpers are ideal.
* Friction coefficients and quadratic drag coefficients are dimensionless;
  linear drag coefficients have units of kg/s. Normal forces, densities, areas,
  and viscosities must have compatible units.
* The terminal-speed formulas neglect buoyancy. The quadratic-drag helpers
  calculate force and terminal speed, not a general time-dependent trajectory.
* The linear falling-object helper takes downward as positive and does not
  include buoyancy.

## Worked Examples

### Car on an unbanked curve

A 900.0 kg car travels at 25.0 m/s around a 500.0 m radius flat curve. The
required centripetal force and minimum static coefficient are:

```python
from physcripts.newton_applications import centripetal

centripetal.force(mass="900.0 kg", radius="500.0 m", speed="25.0 m/s")
# Quantity(1125.0, "kilogram * meter / second ** 2")  (≈ 1125 N)

centripetal.unbanked_curve_coefficient(mass="900.0 kg", radius="500.0 m", speed="25.0 m/s")
# Quantity(0.127420998980632, "dimensionless")
```

### Coasting boat with linear drag

A 10.0 kg boat coasts at 4.0 m/s when its motor stops. With $b = 0.4$ kg/s,
its velocity and distance after 10.0 s are:

```python
from physcripts.newton_applications import drag

boat = drag.motion(initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s")
boat.velocity
# Quantity(2.6812801841425573, "meter / second")

boat.distance
# Quantity(32.96799539643607, "meter")
```
