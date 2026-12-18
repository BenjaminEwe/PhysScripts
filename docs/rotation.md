# Fixed-Axis Rotation

`physcripts.rotation` solves problems from OpenStax University Physics
vol. 1, chapter 10: rotational variables, constant angular acceleration,
angular/linear relationships, moments of inertia, torque, rotational dynamics,
and rotational work and power. Physical inputs and results are Pint quantities;
quantity strings such as `"20 cm"`, `"10000 rpm"`, and `"2 kg*m^2"` are accepted.
Use `radian` for a standalone angle (the strict parser treats bare `rad` as
ambiguous), while forms such as `rad/s` and `rad/s^2` are accepted.

```python
from physcripts import Q_
from physcripts.rotation import (
    constant_acceleration,
    dynamics,
    inertia,
    rotational_variables,
    torque,
    translational,
    work_power,
)
```

## Rotational Variables

Angular displacement is signed: $\Delta\theta=\theta_f-\theta_i$. Average
angular velocity and acceleration use a strictly positive elapsed time.

### rotational_variables.angular_displacement

Return the signed angular displacement between two angles.

```python
rotational_variables.angular_displacement(initial_angle="1 radian", final_angle="5.5 radian")
# Quantity(4.5, "radian")
```

### rotational_variables.average_angular_velocity

Return $\bar\omega=\Delta\theta/\Delta t$.

```python
rotational_variables.average_angular_velocity(initial_angle="0 radian", final_angle="20 radian", elapsed_time="4 s")
# Quantity(5.0, "radian / second")
```

### rotational_variables.average_angular_acceleration

Return $\bar\alpha=(\omega_f-\omega_i)/\Delta t$. Inputs may use rpm.

```python
rotational_variables.average_angular_acceleration(initial_angular_velocity="0 rpm", final_angular_velocity="250 rpm", elapsed_time="5 s")
# Quantity(5.235987755982988, "radian / second ** 2")
```

### rotational_variables.revolutions

Convert an angle to revolutions; one revolution is $2\pi$ radians.

```python
rotational_variables.revolutions(angle_value="125.66370614359174 radian")
# Quantity(20.000000000000004, "turn")
```

## Constant Angular Acceleration

The solver accepts any complete subset of `theta0`, `theta`, `omega0`, `omega`,
`alpha`, and `t`. `theta0` defaults to zero radians. It returns a `Solution`
with angular attributes, or a list of solutions when the equations have
multiple roots. Inconsistent or insufficient data raise `PhyscriptsError`
subclasses rather than guessing.

### constant_acceleration.solve

Solve the rotational analog of the SUVAT equations. The `Solution` properties
`displacement`, `angular_displacement`, and `revolutions` describe the angle
change.

```python
solution = constant_acceleration.solve(omega0="0 rad/s", alpha="110 rad/s^2", t="2 s")
solution.omega
# Quantity(220.0, "radian / second")
solution.revolutions
# Quantity(35.01408748021698, "turn")
```

## Angular and Translational Relations

For a point at fixed radius $r$, $s=r|\theta|$, $v=r\omega$,
$a_t=r\alpha$, and $a_c=r\omega^2$. Tangential and centripetal accelerations
are perpendicular.

### translational.arc_length

Return the arc-length magnitude at a fixed radius.

```python
translational.arc_length(radius="5 m", angle_value="50 radian")
# Quantity(250.0, "meter")
```

### translational.tangential_speed

Return tangential speed $v=r\omega$.

```python
translational.tangential_speed(radius="20 cm", angular_velocity_value="10000 rpm")
# Quantity(209.43951023931956, "meter / second")
```

### translational.tangential_acceleration

Return signed tangential acceleration $a_t=r\alpha$.

```python
translational.tangential_acceleration(radius="20 cm", angular_acceleration_value="-34.90658503988659 rad/s^2")
# Quantity(-6.981317007977319, "meter / second ** 2")
```

### translational.centripetal_acceleration

Return centripetal acceleration $a_c=r\omega^2$.

```python
translational.centripetal_acceleration(radius="20 cm", angular_velocity_value="10000 rpm")
# Quantity(219324.5422464302, "meter / second ** 2")
```

### translational.radius_from_acceleration

Infer radius from centripetal acceleration and angular velocity. This is the
calculation needed for the 202506 exam centrifuge question.

```python
translational.radius_from_acceleration(centripetal_acceleration_value="83385 m/s^2", angular_velocity_value="10000 rpm")
# Quantity(0.07603800208214702, "meter")
```

### translational.total_acceleration

Return a dictionary containing signed `tangential`, positive `centripetal`,
their magnitudes, the total `magnitude`, and the signed angle `direction` from
the inward centripetal direction toward the tangential direction.

```python
result = translational.total_acceleration(radius="20 cm", angular_velocity_value="698.1317007977318 rad/s", angular_acceleration_value="-34.90658503988659 rad/s^2")
result["magnitude"]
# Quantity(97477.57458174675, "meter / second ** 2")
result["direction"]
# Quantity(-7.161972426889786e-05, "radian")
```

## Moment of Inertia and Rotational Energy

For point masses, $I=\sum_i m_i r_i^2$. For a rigid rotor,
$K_{rot}=\frac12 I\omega^2$. Moments of inertia are reported in `kg*m^2`.

### inertia.point_masses

Sum point-mass contributions. Masses and distances must have equal nonzero
length; distances may be zero.

```python
inertia.point_masses(masses=["20 g", "20 g", "20 g", "20 g", "20 g", "20 g"], distances=["25 cm", "15 cm", "5 cm", "5 cm", "15 cm", "25 cm"])
# Quantity(0.0034999999999999996, "kilogram * meter ** 2")
```

### inertia.rod_about_center

Return $I=\frac{1}{12}ML^2$ for a uniform rod about its center.

```python
inertia.rod_about_center(mass="2 kg", length="0.5 m")
# Quantity(0.041666666666666664, "kilogram * meter ** 2")
```

### inertia.rod_about_end

Return $I=\frac{1}{3}ML^2$ for a uniform rod about one end.

```python
inertia.rod_about_end(mass="2 kg", length="0.5 m")
# Quantity(0.16666666666666666, "kilogram * meter ** 2")
```

### inertia.solid_cylinder

Return $I=\frac12 MR^2$ for a uniform solid cylinder about its symmetry axis.

```python
inertia.solid_cylinder(mass="500 kg", radius="0.25 m")
# Quantity(15.625, "kilogram * meter ** 2")
```

### inertia.hollow_cylinder

Return $I=\frac12 M(R_o^2+R_i^2)$ for a hollow cylinder. The outer radius must
exceed the inner radius.

```python
inertia.hollow_cylinder(mass="10 kg", inner_radius="0.1 m", outer_radius="0.2 m")
# Quantity(0.25000000000000006, "kilogram * meter ** 2")
```

### inertia.solid_sphere

Return $I=\frac25 MR^2$ for a uniform solid sphere about a diameter.

```python
inertia.solid_sphere(mass="1 kg", radius="0.2 m")
# Quantity(0.016000000000000004, "kilogram * meter ** 2")
```

### inertia.hollow_sphere

Return $I=\frac23 MR^2$ for a thin hollow sphere about a diameter.

```python
inertia.hollow_sphere(mass="1 kg", radius="0.2 m")
# Quantity(0.026666666666666672, "kilogram * meter ** 2")
```

### inertia.parallel_axis

Shift a known center-of-mass moment of inertia using $I=I_{cm}+Md^2$.

```python
inertia.parallel_axis(inertia_value="0.016 kg*m^2", mass="1 kg", distance="0.3 m")
# Quantity(0.106, "kilogram * meter ** 2")
```

### inertia.compound

Add the moments of inertia of the components of a compound body.

```python
inertia.compound(moments_of_inertia=["0.16666666666666666 kg*m^2", "0.106 kg*m^2"])
# Quantity(0.27266666666666667, "kilogram * meter ** 2")
```

### inertia.rotational_kinetic_energy

Return $K_{rot}=\frac12 I\omega^2$.

```python
inertia.rotational_kinetic_energy(inertia_value="0.0035 kg*m^2", angular_velocity_value="5 revolution/second")
# Quantity(1.7271807701906376, "joule")
```

### inertia.angular_velocity_from_energy

Return the positive angular-speed magnitude from $K_{rot}$ and $I$.

```python
inertia.angular_velocity_from_energy(inertia_value="2 kg*m^2", rotational_kinetic_energy_value="25 J")
# Quantity(5.0, "radian / second")
```

### inertia.angular_velocity_after_energy_loss

Subtract a nonnegative energy loss from the initial rotational energy and
preserve the initial rotation direction. An excessive loss raises
`UnreachableError`.

```python
inertia.angular_velocity_after_energy_loss(inertia_value="2 kg*m^2", initial_angular_velocity="10 rad/s", energy_lost="25 J")
# Quantity(8.660254037844387, "radian / second")
```

## Torque

The scalar magnitude is $\tau=rF\sin\theta$. The vector form is
$\boldsymbol{\tau}=\mathbf r\times\mathbf F$; two-component vectors are
embedded in the xy-plane.

### torque.magnitude

Return the nonnegative scalar torque magnitude. The default angle is 90 degrees.

```python
torque.magnitude(lever_arm="0.4 m", force="50 N", angle_value="30 degree")
# Quantity(9.999999999999998, "newton * meter")
```

### torque.vector

Return the three components of $\mathbf r\times\mathbf F$.

```python
torque.vector(position=(Q_(0.3, "m"), Q_(0.4, "m"), Q_(0, "m")), force=(Q_(0, "N"), Q_(10, "N"), Q_(0, "N")))
# (Quantity(0.0, "newton * meter"), Quantity(0.0, "newton * meter"), Quantity(3.0, "newton * meter"))
```

### torque.net

Sum signed scalar torques or identically shaped torque vectors.

```python
torque.net(torques=["1 N*m", "-2 N*m", "4 N*m"])
# Quantity(3.0, "newton * meter")
```

## Newton's Second Law for Rotation

The rotational equation is $\tau_{net}=I\alpha$.

### dynamics.angular_acceleration

Return $\alpha=\tau_{net}/I$.

```python
dynamics.angular_acceleration(net_torque="375 N*m", inertia="56.25 kg*m^2")
# Quantity(6.666666666666667, "radian / second ** 2")
```

### dynamics.required_torque

Return the torque $\tau=I\alpha$ required for an angular acceleration.

```python
dynamics.required_torque(inertia="0.5 kg*m^2", alpha="-6 rad/s^2")
# Quantity(-3.0, "newton * meter")
```

## Rotational Work and Power

For constant torque, $W=\tau\Delta\theta$. The work-energy theorem gives
$W=\Delta K_{rot}$, and instantaneous power is $P=\tau\omega$.

### work_power.work

Return work done by a constant torque over a signed angular displacement.

```python
work_power.work(constant_torque="10 N*m", angular_displacement_value="2 radian")
# Quantity(20.0, "joule")
```

### work_power.work_from_energy

Return final minus initial rotational kinetic energy.

```python
work_power.work_from_energy(inertia_value="2 kg*m^2", initial_angular_velocity="10 rad/s", final_angular_velocity="6 rad/s")
# Quantity(-64.0, "joule")
```

### work_power.power

Return instantaneous rotational power $P=\tau\omega$.

```python
work_power.power(torque="10 N*m", angular_velocity_value="20 rad/s")
# Quantity(200.0, "watt")
```

### work_power.average_power

Return average power $W/\Delta t$ over a strictly positive interval.

```python
work_power.average_power(work_value="100 J", elapsed_time="2 s")
# Quantity(50.0, "watt")
```

## Limitations and Assumptions

The models are classical, fixed-axis, and rigid-body models. The constant
acceleration solver assumes constant $\alpha$; the translational relations
assume a point at fixed radius. Angular-momentum conservation and rolling
motion belong to OpenStax chapter 11 and are not implemented here. Invalid,
inconsistent, or physically unreachable inputs raise an error instead of
producing a guessed answer.

## Worked Examples

### Merry-go-round distance

A rotor starting from rest with $\alpha=0.25\ \mathrm{rad/s^2}$ for 20 s
has angular displacement 50 rad. At radius 5 m, the point travels 250 m.

```python
solution = constant_acceleration.solve(omega0="0 rad/s", alpha="0.25 rad/s^2", t="20 s")
translational.arc_length(radius="5 m", angle_value=solution.displacement)
# Quantity(250.0, "meter")
```

### Centrifuge radius

At 10000 rpm with outward centripetal acceleration $8500g=83385\ \mathrm{m/s^2}$,
the radius is approximately 7.604 cm.

```python
translational.radius_from_acceleration(centripetal_acceleration_value="83385 m/s^2", angular_velocity_value="10000 rpm")
# Quantity(0.07603800208214702, "meter")
```
