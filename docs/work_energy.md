# Work and Kinetic Energy

`physcripts.work_energy` solves problems from OpenStax University Physics
vol. 1, chapter 7: work, kinetic energy, the work-energy theorem, and power.
Every physical result is a [Pint](https://pint.readthedocs.io/) quantity with a
unit. Inputs may be quantity strings such as `"75.0 N"` or `"25.0 m"`, Pint
`Quantity` objects, or dimensionless numbers where a coefficient is expected.

```python
from physcripts import Q_
from physcripts.work_energy import energy, power, theorem, work
```

## Work

Work is the line integral of force along displacement. For a constant force,
$W = Fd\cos\theta$, where $\theta$ is the angle between the force and
displacement. A vector force uses the dot product $W = \mathbf{F}\cdot\mathbf{d}$.

### work.constant

Work done by a constant force whose magnitude and displacement are supplied
as nonnegative magnitudes. The angle may be any angle unit.

```python
work.constant(force="75.0 N", displacement="25.0 m", angle="30.0 degree")
# Quantity(1623.7976320958226, "joule")
```

### work.vector

Work done by a constant two- or three-dimensional vector force. Each vector is
a tuple of component quantities with compatible units within that vector.

```python
work.vector(force=(Q_(30.0, "N"), Q_(40.0, "N")), displacement=(Q_(2.0, "m"), Q_(1.0, "m")))
# Quantity(100.0, "joule")
```

### work.variable

Work done by a one-dimensional force that varies with position. The callable
receives a position `Quantity` and returns a force `Quantity`; adaptive Simpson
integration is used. A constant force `Quantity` is accepted as well.

```python
def force(x):
    return 2.0 * x * Q_(1, "N/m")

work.variable(force=force, initial_position="0 m", final_position="3 m")
# Quantity(9.0, "joule")
```

### work.gravitational

Work done by near-Earth gravity, $W=-w\,\Delta y$. The vertical displacement
is positive upward, so a downward movement gives positive gravitational work.

```python
work.gravitational(weight="20.0 N", vertical_displacement="-1.0 m")
# Quantity(20.0, "joule")
```

### work.friction

Work done by kinetic friction over the total path length, $W=-\mu_k N d$.
Use the path length rather than only the net displacement for a curved or
multi-segment path.

```python
work.friction(normal_force="1000.0 N", coefficient=0.6, path_length="4.0 m")
# Quantity(-2400.0, "joule")
```

### work.spring

Work done *by* an ideal spring force, $W=\tfrac12k(x_i^2-x_f^2)$. Positions
are measured from the relaxed length and may be positive or negative.

```python
work.spring(spring_constant="300.0 N/m", initial_position="6.0 cm", final_position="12.0 cm")
# Quantity(-1.62, "joule")
```

### work.spring_required

Work required *against* an ideal spring force, equal to the negative of
`work.spring`.

```python
work.spring_required(spring_constant="300.0 N/m", initial_position="6.0 cm", final_position="12.0 cm")
# Quantity(1.62, "joule")
```

### work.spring_constant_from_work

Infer a spring constant from the work required to reach a nonzero stretch or
compression from equilibrium, $k=2W/x^2$.

```python
work.spring_constant_from_work(work_required="0.54 J", stretch="6.0 cm")
# Quantity(300.0, "newton / meter")
```

## Kinetic Energy

The classical kinetic energy of a particle is $K=\tfrac12mv^2$. It can also be
written as $K=p^2/(2m)$ using momentum. These expressions are non-relativistic.

### energy.kinetic

Kinetic energy from mass and nonnegative speed.

```python
energy.kinetic(mass="80.0 kg", speed="10.0 m/s")
# Quantity(4000.0, "joule")
```

### energy.from_momentum

Kinetic energy from mass and signed one-dimensional momentum.

```python
energy.from_momentum(mass="2.0 kg", momentum="6.0 kg*m/s")
# Quantity(9.0, "joule")
```

### energy.system

Total kinetic energy of a system, obtained by summing the kinetic energies of
its particles. The masses and speeds sequences must have equal nonzero length.

```python
energy.system(masses=["2.0 kg", "3.0 kg"], speeds=["4.0 m/s", "2.0 m/s"])
# Quantity(22.0, "joule")
```

### energy.relative

Kinetic energy relative to a frame moving at `frame_velocity`. Both velocities
are signed one-dimensional components in the same original frame; the relative
velocity is $v-v_{frame}$.

```python
energy.relative(mass="75.0 kg", velocity="16.5 m/s", frame_velocity="15.0 m/s")
# Quantity(84.375, "joule")
```

## Work-Energy Theorem

The net work on a particle equals its change in kinetic energy,
$W_{net}=\Delta K$. The theorem can determine a final speed without solving
the equations of motion, or an average stopping force from the initial kinetic
energy and stopping distance.

### theorem.net_work

Change in kinetic energy between an initial and final speed, $W_{net}=K_f-K_i$.
This is the net work that must be supplied by all forces together.

```python
theorem.net_work(mass="2.0 kg", initial_speed="3.0 m/s", final_speed="4.0 m/s")
# Quantity(7.0, "joule")
```

### theorem.final_speed

Final speed from mass, initial speed, and signed net work. An unreachable
negative squared speed raises `UnreachableError` instead of returning a
non-physical result.

```python
theorem.final_speed(mass="20.0 kg", initial_speed="0.0 m/s", net_work="80.0 J")
# Quantity(2.8284271247461903, "meter / second")
```

### theorem.average_stopping_force

Magnitude of the average force required to bring a body from `initial_speed`
to rest over `stopping_distance`, $F=mv_0^2/(2d)$.

```python
theorem.average_stopping_force(mass="950.0 kg", initial_speed="90.0 km/h", stopping_distance="120.0 m")
# Quantity(2473.9583333333335, "newton")
```

## Power

Average power is the work done divided by elapsed time. Instantaneous power
is the dot product of force and velocity, $P=\mathbf{F}\cdot\mathbf{v}$.

### power.average

Average power over a strictly positive elapsed time.

```python
power.average(work="2943.0 J", elapsed_time="3.0 s")
# Quantity(981.0, "watt")
```

### power.instantaneous

Instantaneous power for signed scalar components or for two- and
three-dimensional vectors.

```python
power.instantaneous(force="20.0 N", velocity="8.0 m/s")
# Quantity(160.0, "watt")

power.instantaneous(force=(Q_(20.0, "N"), Q_(5.0, "N")), velocity=(Q_(8.0, "m/s"), Q_(2.0, "m/s")))
# Quantity(170.0, "watt")
```

### power.work

Work done at constant power over a strictly positive elapsed time, $W=P\Delta t$.

```python
power.work(power="500.0 W", elapsed_time="60.0 s")
# Quantity(30000.0, "joule")
```

## Limitations and Assumptions

* The kinetic-energy and work-energy helpers use classical, non-relativistic
  mechanics.
* `work.variable` integrates a one-dimensional force along position. It does
  not perform a general two- or three-dimensional path integral; use
  `work.vector` for a constant vector force.
* `work.constant` takes force and displacement magnitudes. Use signed vector
  components or an angle greater than $90^\circ$ for negative work.
* `theorem.average_stopping_force` assumes a constant average stopping force
  and a final speed of zero.
* The spring helpers assume an ideal Hookean spring with a constant spring
  constant.

## Worked Examples

### Pushing a lawn mower

A constant 75.0 N force is applied 30.0 degrees below the horizontal while the
mower moves 25.0 m. The work done by that force is:

```python
work.constant(force="75.0 N", displacement="25.0 m", angle="30.0 degree")
# Quantity(1623.7976320958226, "joule")
```

### Stopping a car

A 950.0 kg car travelling at 90.0 km/h stops in 120.0 m. The average stopping
force magnitude is:

```python
theorem.average_stopping_force(mass="950.0 kg", initial_speed="90.0 km/h", stopping_distance="120.0 m")
# Quantity(2473.9583333333335, "newton")
```
