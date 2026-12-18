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

The force helpers return drag magnitudes for nonnegative speeds. Linear drag is
$F_d = bv$, quadratic drag is $F_d = \tfrac12\rho C_d A v^2$, and Stokes drag
for a sphere is $F_d = 6\pi\eta r v$.

### drag.linear_force

Linear drag magnitude $F_d = bv$.

```python
drag.linear_force(speed="10.0 m/s", drag_coefficient="2.0 kg/s")
# Quantity(20.0, "kilogram * meter / second ** 2")  (≈ 20 N)
```

### drag.quadratic_force

Quadratic drag magnitude $F_d = \tfrac12\rho C_d A v^2$.

```python
drag.quadratic_force(speed="50.0 m/s", air_density="1.2 kg/m**3", drag_coefficient=0.7, area="0.5 m**2")
# Quantity(525.0, "kilogram * meter / second ** 2")  (≈ 525 N)
```

### drag.stokes_force

Stokes drag magnitude for a spherical object, $F_d = 6\pi\eta r v$.

```python
drag.stokes_force(speed="0.01 m/s", radius="0.001 m", viscosity="0.001 kg/(m*s)")
# Quantity(1.884955592153876e-07, "kilogram * meter / second ** 2")
```

### drag.terminal_speed_linear

Terminal speed for linear drag, $v_t = mg/b$. The drag coefficient must be
positive; zero drag does not have a finite terminal speed.

```python
drag.terminal_speed_linear(mass="2.0 kg", drag_coefficient="4.0 kg/s")
# Quantity(4.905, "meter / second")
```

### drag.terminal_speed_quadratic

Terminal speed for quadratic drag,
$v_t = \sqrt{2mg/(\rho C_d A)}$.

```python
drag.terminal_speed_quadratic(mass="85.0 kg", air_density="1.2 kg/m**3", drag_coefficient=0.7, area="0.5 m**2")
# Quantity(63.013603973382494, "meter / second")
```

### drag.terminal_speed_stokes

Terminal speed for Stokes drag, $v_t = mg/(6\pi\eta r)$. Buoyancy is not
included.

```python
drag.terminal_speed_stokes(mass="0.001 kg", radius="0.001 m", viscosity="0.1 kg/(m*s)")
# Quantity(5.204366639104978, "meter / second")
```

### drag.linear_decay_velocity

Velocity of a coasting object under linear drag, $v = v_0e^{-bt/m}$.

```python
drag.linear_decay_velocity(initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s")
# Quantity(2.6812801841425573, "meter / second")
```

### drag.linear_decay_position

Distance travelled by a coasting object under linear drag,
$x = (mv_0/b)(1-e^{-bt/m})$.

```python
drag.linear_decay_position(initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s")
# Quantity(32.96799539643607, "meter")
```

### drag.linear_fall_velocity

Downward velocity of a falling object with linear drag,
$v(t) = v_t + (v_0-v_t)e^{-bt/m}$. The positive direction is downward.

```python
drag.linear_fall_velocity(mass="2.0 kg", drag_coefficient="4.0 kg/s", t="1.0 s", initial_speed="0 m/s")
# Quantity(4.241180435724415, "meter / second")
```

## Limitations and Assumptions

* Strings and pulleys in the connected-system helpers are ideal.
* Friction coefficients and drag coefficients are dimensionless; normal forces,
  densities, areas, and viscosities must have compatible units.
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

drag.linear_decay_velocity(initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s")
# Quantity(2.6812801841425573, "meter / second")

drag.linear_decay_position(initial_speed="4.0 m/s", drag_coefficient="0.4 kg/s", mass="10.0 kg", t="10.0 s")
# Quantity(32.96799539643607, "meter")
```
