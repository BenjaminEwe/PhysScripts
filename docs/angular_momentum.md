# Angular Momentum

`physcripts.angular_momentum` solves problems from OpenStax University Physics
vol. 1, chapter 11: rolling motion, angular momentum of particles and rigid
bodies, conservation, and gyroscope precession. Physical inputs and results are
Pint quantities; quantity strings such as `"25 cm"`, `"600 rpm"`, and
`"0.3125 kg*m^2"` are accepted.

```python
from physcripts import Q_
from physcripts.angular_momentum import conservation, momentum, precession, rolling
```

## Rolling Without Slipping

For a round object rolling without slipping, the signed linear and angular
variables are related by $v_{cm}=r\omega$, $a_{cm}=r\alpha$, and
$x_{cm}=r\theta$. The radius must be positive.

### rolling.center_of_mass_velocity

Return the signed center-of-mass velocity $v_{cm}=r\omega$.

```python
rolling.center_of_mass_velocity(radius="0.25 m", angular_velocity_value="20 rad/s")
# Quantity(5.0, "meter / second")
```

### rolling.angular_velocity_from_velocity

Return the signed angular velocity $\omega=v_{cm}/r$.

```python
rolling.angular_velocity_from_velocity(radius="0.25 m", center_of_mass_velocity="5 m/s")
# Quantity(20.0, "radian / second")
```

### rolling.center_of_mass_acceleration

Return the signed center-of-mass acceleration $a_{cm}=r\alpha$.

```python
rolling.center_of_mass_acceleration(radius="0.25 m", angular_acceleration_value="4 rad/s^2")
# Quantity(1.0, "meter / second ** 2")
```

### rolling.center_of_mass_displacement

Return the signed center-of-mass displacement $x_{cm}=r\theta$.

```python
rolling.center_of_mass_displacement(radius="0.25 m", angle_value="10 radian")
# Quantity(2.5, "meter")
```

## Rolling Energy and Inclines

The total kinetic energy includes translational and rotational contributions:
$K=\frac12mv^2+\frac12I(v/r)^2$. On an incline, the no-slip acceleration is
$a=g\sin\theta/(1+I/(mr^2))$.

### rolling.kinetic_energy

Return the total rolling kinetic energy.

```python
rolling.kinetic_energy(mass="2 kg", radius="0.5 m", moment_of_inertia="0.25 kg*m^2", center_of_mass_velocity="3 m/s")
# Quantity(13.5, "joule")
```

### rolling.speed_from_height

Return the speed after rolling from rest through a nonnegative height drop.
The gravity argument defaults to standard Earth gravity.

```python
rolling.speed_from_height(mass="5 kg", radius="0.25 m", moment_of_inertia="0.3125 kg*m^2", height="25 m", gravity="3.71 m/s^2")
# Quantity(9.630680142129112, "meter / second")
```

### rolling.incline_acceleration

Return the no-slip acceleration down an incline, positive down the slope. The
angle is measured from the horizontal and must be in $[0,90^\circ)$.

```python
rolling.incline_acceleration(mass="2 kg", radius="0.1 m", moment_of_inertia="0.008 kg*m^2", incline_angle="30 degree", gravity="9.81 m/s^2")
# Quantity(3.5035714285714286, "meter / second ** 2")
```

### rolling.static_friction

Return the static-friction magnitude $f_s=Ia/r^2$ required for no-slip rolling
down an incline.

```python
rolling.static_friction(mass="2 kg", radius="0.1 m", moment_of_inertia="0.01 kg*m^2", incline_angle="30 degree", gravity="9.81 m/s^2")
# Quantity(3.2699999999999987, "newton")
```

### rolling.slipping_incline_accelerations

Return a dictionary with signed `linear` acceleration down the slope and
positive `angular` acceleration produced by kinetic friction. This assumes the
body is already sliding down; a negative linear result means it is slowing.

```python
result = rolling.slipping_incline_accelerations(mass="2 kg", radius="0.1 m", moment_of_inertia="0.01 kg*m^2", incline_angle="30 degree", kinetic_coefficient="0.2", gravity="9.81 m/s^2")
result["linear"]
# Quantity(3.20585815777493, "meter / second ** 2")
result["angular"]
# Quantity(33.982836844501385, "radian / second ** 2")
```

### rolling.horizontal_slipping_accelerations

Return signed linear and angular accelerations for sliding on a horizontal
rough surface. Friction opposes the contact-point slip velocity $v-r\\omega$.

```python
result = rolling.horizontal_slipping_accelerations(mass="2 kg", radius="0.1 m", moment_of_inertia="0.008 kg*m^2", initial_velocity="4 m/s", initial_angular_velocity="0 rad/s", kinetic_coefficient="0.2", gravity="9.81 m/s^2")
result["linear"]
# Quantity(-1.9620000000000002, "meter / second ** 2")
result["angular"]
# Quantity(49.05000000000001, "radian / second ** 2")
```

## Angular Momentum of Particles and Rigid Bodies

A particle about a chosen origin has $\mathbf L=\mathbf r\times\mathbf p$.
Two-component vectors are embedded in the xy-plane and produce a three-component
result. For a fixed-axis rigid body, the signed scalar is $L=I\omega$.

### momentum.particle

Return the three components of $\mathbf r\times\mathbf p$.

```python
momentum.particle(position=(Q_(2, "m"), Q_(0, "m"), Q_(0, "m")), linear_momentum=(Q_(0, "kg*m/s"), Q_(3, "kg*m/s"), Q_(0, "kg*m/s")))
# (Quantity(0, "kilogram * meter ** 2 / second"), Quantity(0, "kilogram * meter ** 2 / second"), Quantity(6, "kilogram * meter ** 2 / second"))
```

### momentum.from_motion

Return a particle's angular momentum from its position, mass, and velocity.

```python
momentum.from_motion(position=(Q_(0, "m"), Q_(2, "m"), Q_(0, "m")), mass="3 kg", velocity=(Q_(4, "m/s"), Q_(0, "m/s"), Q_(0, "m/s")))
# (Quantity(0.0, "kilogram * meter ** 2 / second"), Quantity(0.0, "kilogram * meter ** 2 / second"), Quantity(-24.0, "kilogram * meter ** 2 / second"))
```

### momentum.magnitude

Return $L=rp\sin\theta$, where $\theta$ is the angle between position and
linear momentum.

```python
momentum.magnitude(position="2 m", linear_momentum="3 kg*m/s", angle_value="30 degree")
# Quantity(2.9999999999999996, "kilogram * meter ** 2 / second")
```

### momentum.speed_from_angular_momentum

Return the positive particle speed magnitude from $L=mvr\\sin\\theta$. The
position and momentum must not be parallel.

```python
momentum.speed_from_angular_momentum(mass="0.01 kg", lever_arm="0.05 m", angular_momentum="0.150003 kg*m^2/s", angle_value="90 degree")
# Quantity(300.006, "meter / second")
```

### momentum.total

Sum the angular-momentum vectors of a system about the same origin. Positions
and momenta must be nonempty sequences of equal length.

```python
momentum.total(positions=[(Q_(1, "m"), Q_(0, "m")), (Q_(0, "m"), Q_(2, "m"))], linear_momenta=[(Q_(0, "kg*m/s"), Q_(3, "kg*m/s")), (Q_(4, "kg*m/s"), Q_(0, "kg*m/s"))])
# (Quantity(0.0, "kilogram * meter ** 2 / second"), Quantity(0.0, "kilogram * meter ** 2 / second"), Quantity(-5.0, "kilogram * meter ** 2 / second"))
```

### momentum.rigid_body

Return the signed fixed-axis angular momentum $L=I\omega$.

```python
momentum.rigid_body(moment_of_inertia="2.5 kg*m^2", angular_velocity="4 rad/s")
# Quantity(10.0, "kilogram * meter ** 2 / second")
```

### momentum.average_torque

Return $\Delta\mathbf L/\Delta t$ for scalar or vector angular momenta. The
elapsed time must be positive.

```python
momentum.average_torque(initial_angular_momentum=(Q_(0, "kg*m**2/s"), Q_(0, "kg*m**2/s"), Q_(2, "kg*m**2/s")), final_angular_momentum=(Q_(0, "kg*m**2/s"), Q_(0, "kg*m**2/s"), Q_(8, "kg*m**2/s")), elapsed_time="2 s")
# (Quantity(0.0, "newton * meter"), Quantity(0.0, "newton * meter"), Quantity(3.0, "newton * meter"))
```

## Conservation of Angular Momentum

With no net external torque, $I_i\omega_i=I_f\omega_f$. Rotational kinetic
energy can change when the moment of inertia changes.

### conservation.final_angular_velocity

Return $\omega_f=I_i\omega_i/I_f$.

```python
conservation.final_angular_velocity(initial_moment_of_inertia="2 kg*m^2", initial_angular_velocity="600 rpm", final_moment_of_inertia="8 kg*m^2")
# Quantity(15.707963267948966, "radian / second")
```

### conservation.angular_velocity_from_angular_momentum

Return $\omega=L/I$ for a fixed-axis system, including a particle embedded in
a rotating body.

```python
conservation.angular_velocity_from_angular_momentum(angular_momentum="0.5 kg*m**2/s", final_moment_of_inertia="0.4005 kg*m**2")
# Quantity(1.2484394506866416, "radian / second")
```

### conservation.kinetic_energy_ratio

Return $K_f/K_i=I_i/I_f$ for a nonzero conserved angular momentum.

```python
conservation.kinetic_energy_ratio(initial_moment_of_inertia="2 kg*m^2", final_moment_of_inertia="8 kg*m^2")
# Quantity(0.25, "dimensionless")
```

### conservation.kinetic_energy_lost_fraction

Return $1-K_f/K_i$. A negative result indicates that rotational kinetic energy
increased.

```python
conservation.kinetic_energy_lost_fraction(initial_moment_of_inertia="2 kg*m^2", final_moment_of_inertia="8 kg*m^2")
# Quantity(0.75, "dimensionless")
```

### conservation.revolutions_during_drop

Return revolutions completed while falling horizontally through a height drop,
using conservation of angular momentum and $t=\sqrt{2(h_i-h_f)/g}$.

```python
conservation.revolutions_during_drop(initial_moment_of_inertia="21.6 kg*m^2", initial_angular_velocity="1 revolution/second", final_moment_of_inertia="5.4 kg*m^2", initial_height="3 m", final_height="1.8 m", gravity="9.8 m/s^2")
# Quantity(1.9794866372215738, "turn")
```

## Precession of a Gyroscope

In the slow-precession approximation, $\Omega=\tau/(I\omega)$. For gravity,
$\tau=rMg\sin\theta$.

### precession.gravitational_torque

Return the gravitational torque magnitude $\tau=rMg\sin\theta$.

```python
precession.gravitational_torque(mass="0.3 kg", center_of_mass_distance="0.05 m", angle_value="90 degree", gravity="9.8 m/s^2")
# Quantity(0.147, "newton * meter")
```

### precession.angular_velocity

Return the slow-precession angular velocity $\Omega=\tau/(I\omega)$. Signed
inputs use a consistent axis convention; the spin must be nonzero.

```python
precession.angular_velocity(torque="0.147 N*m", moment_of_inertia="0.000375 kg*m^2", spin_angular_velocity="20 revolution/second")
# Quantity(3.119436884601148, "radian / second")
```

### precession.period

Return the positive precession period $T=2\pi/|\Omega|$.

```python
precession.period(precession_angular_velocity="3.12 rad/s")
# Quantity(2.0138414446088415, "second")
```

### precession.gravitational_angular_velocity

Combine gravitational torque and the slow-precession relation.

```python
precession.gravitational_angular_velocity(mass="0.3 kg", center_of_mass_distance="0.05 m", moment_of_inertia="0.000375 kg*m^2", spin_angular_velocity="20 revolution/second", angle_value="90 degree", gravity="9.8 m/s^2")
# Quantity(3.119436884601148, "radian / second")
```

## Limitations and Assumptions

The models are classical and assume rigid bodies with a fixed rolling radius.
The slipping calculations assume sliding is already underway; they do not
choose a new friction direction after the motion reverses. The
precession formula assumes $\Omega\ll\omega$ and neglects nutation. Invalid,
inconsistent, or physically unreachable inputs raise an error instead of
producing a guessed answer.

## Worked Examples

### Curiosity rover wheel

A thin-walled wheel with $I=mR^2$ rolls from rest through 25 m on Mars. The
translational and rotational energies are equal, giving $v=\sqrt{gh}$.

```python
rolling.speed_from_height(mass="5 kg", radius="0.25 m", moment_of_inertia="0.3125 kg*m^2", height="25 m", gravity="3.71 m/s^2")
# Quantity(9.630680142129112, "meter / second")
```

### Coupled flywheels

A flywheel with inertia $I_0$ couples to one at rest with inertia $3I_0$. The
final inertia is $4I_0$, so the final rotation rate is one quarter of the
initial rate and one quarter of the initial kinetic energy remains.

```python
conservation.final_angular_velocity(initial_moment_of_inertia="2 kg*m^2", initial_angular_velocity="600 rpm", final_moment_of_inertia="8 kg*m^2")
# Quantity(15.707963267948966, "radian / second")
conservation.kinetic_energy_ratio(initial_moment_of_inertia="2 kg*m^2", final_moment_of_inertia="8 kg*m^2")
# Quantity(0.25, "dimensionless")
```
