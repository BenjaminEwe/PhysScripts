# Linear Momentum and Collisions

`physcripts.linear_momentum` solves problems from OpenStax University Physics
vol. 1, chapter 9: momentum, impulse, conservation of momentum, collisions,
center of mass, and rocket propulsion. Every physical result is a
[Pint](https://pint.readthedocs.io/) quantity with a unit. Inputs may be
quantity strings such as `"2.0 kg"` or `"3.0 m/s"`, Pint `Quantity` objects,
or dimensionless numbers where a coefficient is expected.

```python
from physcripts import Q_
from physcripts.linear_momentum import center_of_mass, collisions, impulse, momentum, rocket
```

## Linear Momentum

The momentum of a particle is $\mathbf{p}=m\mathbf{v}$. It is a vector when
the velocity is a vector; signed scalar velocities are used for one-dimensional
motion.

### momentum.momentum

Calculate momentum from a positive mass and a scalar or two/three-component
velocity. A vector velocity produces a tuple of momentum components.

```python
momentum.momentum(mass="2.0 kg", velocity="3.0 m/s")
# Quantity(6.0, "kilogram * meter / second")

momentum.momentum(mass="2.0 kg", velocity=(Q_(3.0, "m/s"), Q_(4.0, "m/s")))
# (Quantity(6.0, "kilogram * meter / second"), Quantity(8.0, "kilogram * meter / second"))
```

### momentum.total

Sum the momenta of a system. The masses and velocities sequences must have the
same nonzero length and compatible scalar/vector shapes.

```python
momentum.total(masses=["675.0 g", "500.0 g"], velocities=["0.75 m/s", "1.33 m/s"])
# Quantity(1.1712500000000001, "kilogram * meter / second")
```

### momentum.change

Calculate $\Delta\mathbf{p}=m(\mathbf{v}_f-\mathbf{v}_i)$. The sign shows the
direction of the change in one dimension.

```python
momentum.change(mass="0.25 kg", initial_velocity="-2.0 m/s", final_velocity="2.0 m/s")
# Quantity(1.0, "kilogram * meter / second")
```

## Impulse and Momentum

Impulse is $\mathbf{J}=\int\mathbf{F}\,dt=\Delta\mathbf{p}$. For a constant
force, $\mathbf{J}=\mathbf{F}\Delta t$; average force is impulse divided by the
elapsed time.

### impulse.constant

Calculate impulse from a constant scalar or vector force and a nonnegative
elapsed time.

```python
impulse.constant(force="200.0 N", elapsed_time="0.05 s")
# Quantity(10.0, "newton * second")
```

### impulse.variable

Integrate a scalar force that depends on time. The callable receives a time
`Quantity` and returns a force `Quantity`; adaptive Simpson integration is used.
A constant force is accepted as well.

```python
def force(t):
    return Q_(2.0, "N/s") * t

impulse.variable(force=force, initial_time="0 s", final_time="3 s")
# Quantity(9.0, "newton * second")
```

### impulse.from_change

Calculate impulse directly from initial and final momentum. Scalar and vector
momenta are supported.

```python
impulse.from_change(initial_momentum="2.0 kg*m/s", final_momentum="5.0 kg*m/s")
# Quantity(3.0, "newton * second")
```

### impulse.average_force

Calculate average force from impulse and a strictly positive elapsed time.

```python
impulse.average_force(impulse="10.0 N*s", elapsed_time="0.05 s")
# Quantity(200.0, "newton")
```

### impulse.average_force_from_change

Calculate average force from mass, initial velocity, final velocity, and a
strictly positive elapsed time.

```python
impulse.average_force_from_change(mass="0.057 kg", initial_velocity="15.0 m/s", final_velocity="-15.0 m/s", elapsed_time="0.01 s")
# Quantity(-171.0, "newton")
```

## Collisions

For a closed system, total momentum is conserved. Kinetic energy is conserved
only in an elastic collision; a perfectly inelastic collision has one common
final velocity and generally loses kinetic energy.

### collisions.kinetic_energy

Calculate the total classical kinetic energy of a particle system. Signed
scalar velocities and component vectors are both accepted.

```python
collisions.kinetic_energy(masses=["2.0 kg", "3.0 kg"], velocities=["3.0 m/s", "-1.0 m/s"])
# Quantity(10.5, "joule")
```

### collisions.kinetic_energy_change

Calculate final minus initial kinetic energy for a particle system.

```python
collisions.kinetic_energy_change(masses=["2.0 kg", "3.0 kg"], initial_velocities=["3.0 m/s", "-1.0 m/s"], final_velocities=["0.6 m/s", "0.6 m/s"])
# Quantity(-9.6, "joule")
```

### collisions.perfectly_inelastic

Solve a collision in which all objects stick together. The returned dictionary
contains the common `velocity` and the nonnegative `kinetic_energy_loss`.
Scalar and vector initial velocities are supported.

```python
collisions.perfectly_inelastic(masses=["2.0 kg", "3.0 kg"], initial_velocities=["3.0 m/s", "-1.0 m/s"])
# {'velocity': Quantity(0.6, "meter / second"), 'kinetic_energy_loss': Quantity(9.6, "joule")}
```

### collisions.elastic_1d

Return `(v1_final, v2_final)` for a one-dimensional elastic collision. The
formulas conserve both momentum and kinetic energy and exclude the trivial
no-collision root.

```python
collisions.elastic_1d(mass1="1.0 kg", mass2="3.0 kg", initial_velocity1="2.0 m/s", initial_velocity2="0.0 m/s")
# (Quantity(-1.0, "meter / second"), Quantity(1.0, "meter / second"))
```

### collisions.remaining_velocity

Use component-wise momentum conservation to find the one final velocity marked
by `None` (or the string `"unknown"`). All other final velocities and all final
masses must be supplied. This works for collisions and explosions in one, two,
or three dimensions.

```python
collisions.remaining_velocity(masses=["1.0 kg", "2.0 kg", "2.0 kg"], initial_velocities=["0.0 m/s", "0.0 m/s", "0.0 m/s"], final_masses=["1.0 kg", "2.0 kg", "2.0 kg"], final_velocities=["3.0 m/s", "-2.0 m/s", None])
# Quantity(0.5, "meter / second")
```

### collisions.explosion_from_energy

Solve a one-dimensional two-fragment explosion from rest when the total kinetic
energy release is known. Fragment 2 is assigned the positive direction. The result contains
`velocities` and `kinetic_energies` tuples.

```python
collisions.explosion_from_energy(masses=["4.0 kg", "1.0 kg"], total_kinetic_energy="10.0 J")
# {'velocities': (Quantity(-1.0, "meter / second"), Quantity(4.0, "meter / second")), 'kinetic_energies': (Quantity(2.0, "joule"), Quantity(8.0, "joule"))}
```

## Center of Mass

The center of mass is the mass-weighted average position of a system. Its
velocity is total momentum divided by total mass, and its acceleration is net
external force divided by total mass.

### center_of_mass.position

Calculate the center-of-mass position of discrete particles. Positions may be
scalar coordinates or two/three-component vectors.

```python
center_of_mass.position(masses=["1.0 kg", "3.0 kg"], positions=["0.0 m", "4.0 m"])
# Quantity(3.0, "meter")

center_of_mass.position(masses=["1.0 kg", "3.0 kg"], positions=[(Q_(0.0, "m"), Q_(0.0, "m")), (Q_(4.0, "m"), Q_(0.0, "m"))])
# (Quantity(3.0, "meter"), Quantity(0.0, "meter"))
```

### center_of_mass.velocity

Calculate the center-of-mass velocity from particle masses and velocities.

```python
center_of_mass.velocity(masses=["1.0 kg", "3.0 kg"], velocities=["0.0 m/s", "4.0 m/s"])
# Quantity(3.0, "meter / second")
```

### center_of_mass.acceleration

Calculate center-of-mass acceleration from net external force and total mass.
A vector force produces a vector acceleration.

```python
center_of_mass.acceleration(net_force=(Q_(10.0, "N"), Q_(20.0, "N")), masses=["1.0 kg", "3.0 kg"])
# (Quantity(2.5, "meter / second ** 2"), Quantity(5.0, "meter / second ** 2"))
```

### center_of_mass.continuous_position

Calculate the center of mass of a one-dimensional continuous mass distribution.
`density` is linear mass density in kg/m, either a constant Quantity or a
callable receiving a position `Quantity`. The mass and first moment are
integrated numerically over a positive interval.

```python
center_of_mass.continuous_position(density="2.0 kg/m", initial_position="0.0 m", final_position="4.0 m")
# Quantity(2.0, "meter")

def density(x):
    return x * Q_(1.0, "kg/m**2")

center_of_mass.continuous_position(density=density, initial_position="0.0 m", final_position="2.0 m")
# Quantity(1.3333333333333335, "meter")
```

## Rocket Propulsion

The rocket equation describes a rocket ejecting exhaust at speed $u$ relative
to itself. Thrust is $\lvert dm/dt\rvert u$, and in gravity-free space
$\Delta v=u\ln(m_0/m_f)$.

### rocket.thrust

Calculate thrust from a nonnegative exhaust mass-flow magnitude and relative
exhaust speed.

```python
rocket.thrust(mass_flow_rate="2.0 g/s", exhaust_speed="3000.0 m/s")
# Quantity(6.0, "newton")
```

### rocket.delta_v

Calculate gravity-free velocity change from initial mass, final mass, and
relative exhaust speed.

```python
rocket.delta_v(initial_mass="1000.0 kg", final_mass="400.0 kg", exhaust_speed="3000.0 m/s")
# Quantity(2748.8721956224654, "meter / second")
```

### rocket.delta_v_with_gravity

Calculate velocity change during a vertical burn with constant gravitational
acceleration: $\Delta v=u\ln(m_0/m_f)-g t_{burn}$.

```python
rocket.delta_v_with_gravity(initial_mass="1000.0 kg", final_mass="400.0 kg", exhaust_speed="3000.0 m/s", burn_time="100.0 s", gravitational_acceleration="9.81 m/s**2")
# Quantity(1767.8721956224654, "meter / second")
```

### rocket.acceleration

Calculate thrust acceleration at time `t`. During the burn the instantaneous
mass is $m_0-\lvert dm/dt\rvert t$; after `burn_time`, the returned acceleration
is zero.

```python
rocket.acceleration(initial_mass="1000.0 kg", mass_flow_rate="2.0 kg/s", exhaust_speed="3000.0 m/s", t="100.0 s", burn_time="300.0 s")
# Quantity(7.5, "meter / second ** 2")
```

## Limitations and Assumptions

* The collision and rocket helpers use classical, non-relativistic mechanics.
* Momentum conservation for a collision assumes a closed system: total mass is
  constant and net external impulse is negligible during the interaction.
* `collisions.elastic_1d` is specifically the one-dimensional elastic formula.
  Use the component-wise helpers for multi-dimensional problems.
* `center_of_mass.continuous_position` handles a one-dimensional linear mass
  density, not a general two- or three-dimensional density field.
* `rocket.delta_v_with_gravity` assumes vertical motion and constant gravity;
  `rocket.acceleration` assumes constant mass-flow magnitude and exhaust speed.

## Worked Examples

### Colliding carts

Two carts with masses 675.0 g and 500.0 g move at 0.75 m/s and 1.33 m/s in the
same direction and stick together. Conservation of momentum gives their common
velocity and the kinetic energy lost:

```python
collisions.perfectly_inelastic(masses=["675.0 g", "500.0 g"], initial_velocities=["0.75 m/s", "1.33 m/s"])
# {'velocity': Quantity(0.9968085106382979, "meter / second"), 'kinetic_energy_loss': Quantity(0.048312765957446824, "joule")}
```

### Traffic collision

A 1200.0 kg car travels east at 60.0 km/h and a 3000.0 kg truck travels north at
40.0 km/h. If they lock together immediately after impact, each component of
momentum is conserved independently:

```python
collisions.perfectly_inelastic(masses=["1200.0 kg", "3000.0 kg"], initial_velocities=[(Q_(60.0, "km/h"), Q_(0.0, "km/h")), (Q_(0.0, "km/h"), Q_(40.0, "km/h"))])
# {'velocity': (Quantity(4.761904761904762, "meter / second"), Quantity(7.936507936507937, "meter / second")), 'kinetic_energy_loss': Quantity(171957.67195767196, "joule")}
```
