# Kinematics (2D and 3D)

`physcripts.kinematics_2d` solves motion in two and three dimensions from
OpenStax University Physics vol. 1, chapter 4: displacement and velocity
vectors, the acceleration vector, projectile motion, uniform circular motion,
and relative motion. Every result is a [Pint](https://pint.readthedocs.io/)
quantity with a unit.

Vectors are written as tuples of Pint quantities, one per component:
`("6 m", "-4 m")` is a 2D vector, `("2 m", "3 m", "6 m")` a 3D one. Inputs
carry their unit in the value itself: pass strings like `"20 m/s"` or
`"40 degree"` (see [Input Formats](index.md#input-formats)); Pint `Quantity`
objects are accepted everywhere too. Angles are measured from the positive
x axis (counterclockwise positive) unless stated otherwise.

```python
from physcripts.kinematics_2d import acceleration, circular, displacement, projectile, relative, vectors
```

## Vectors

### vectors.components

The 2D vector with a given magnitude and direction:
$(v\cos\theta,\ v\sin\theta)$.

```python
vectors.components(magnitude="10 m/s", angle="40 degree")
# (Quantity(7.66044443118978, 'meter / second'), Quantity(6.4278760968653925, 'meter / second'))
```

### vectors.magnitude

The length of a vector.

```python
vectors.magnitude(("6 m", "-4 m"))
# Quantity(7.211102550927978, 'meter')
```

### vectors.angle

The direction of a 2D vector as an angle from the positive x axis, in the
range $(-180°, 180°]$.

```python
vectors.angle(("6 m", "-4 m"))
# Quantity(-0.5880026035475675, 'radian')  (≈ −33.69°)
```

### vectors.add and vectors.subtract

Vector sum and difference of two vectors of the same dimension.

```python
vectors.add(v1=("0 m/s", "200 m/s"), v2=("20 m/s", "0 m/s"))
# (Quantity(20.0, 'meter / second'), Quantity(200.0, 'meter / second'))
vectors.subtract(v1=("8 m", "-1 m"), v2=("2 m", "3 m"))
# (Quantity(6.0, 'meter'), Quantity(-4.0, 'meter'))
```

!!! warning
    2D and 3D vectors are never mixed: combining vectors of different
    dimensions raises an error instead of guessing.

## Displacement and Velocity Vectors

### displacement.displacement

Displacement vector between two positions: $\Delta\vec r = \vec r_2 - \vec r_1$.

```python
displacement.displacement(r1=("2 m", "3 m"), r2=("8 m", "-1 m"))
# (Quantity(6.0, 'meter'), Quantity(-4.0, 'meter'))
```

### displacement.average_velocity

Average velocity vector, $\Delta\vec r / \Delta t$. The magnitude of the
result equals the average speed only when the path is a straight line.

```python
displacement.average_velocity(r1=("1 m", "2 m"), r2=("9 m", "10 m"), t1="0 s", t2="2 s")
# (Quantity(4.0, 'meter / second'), Quantity(4.0, 'meter / second'))
```

### displacement.instantaneous_velocity

Instantaneous velocity vector of a parametric position, computed as a
numerical derivative. Each component is an expression in `t` (seconds)
followed by its output unit, e.g. `"5*t^2 m"`.

```python
displacement.instantaneous_velocity("5*t^2 m", "20*t m", t="2 s")
# (Quantity(19.999999999834962, 'meter / second'), Quantity(19.999999999953385, 'meter / second'))
# (≈ 20 m/s in each component; small deviations come from the numerical derivative)
```

## The Acceleration Vector

### acceleration.average_acceleration

Average acceleration vector, $\Delta\vec v / \Delta t$. A change of direction
alone is an acceleration, even at constant speed.

```python
acceleration.average_acceleration(v1=("3 m/s", "4 m/s"), v2=("0 m/s", "0 m/s"), t1="0 s", t2="2 s")
# (Quantity(-1.5, 'meter / second ** 2'), Quantity(-2.0, 'meter / second ** 2'))
```

### acceleration.instantaneous_acceleration

Instantaneous acceleration vector of a parametric velocity, computed as a
numerical derivative. Expressions have the same format as for
`displacement.instantaneous_velocity`.

```python
acceleration.instantaneous_acceleration("4*t m/s", "3 m/s", t="2 s")
# (Quantity(3.9999999999965983, 'meter / second ** 2'), Quantity(0.0, 'meter / second ** 2'))
# (≈ (4, 0) m/s²; the x value comes from the numerical derivative)
```

### acceleration.decompose

Split an acceleration into tangential and radial (centripetal) parts relative
to the current velocity: $\vec a_t = (\vec a\cdot\hat v)\hat v$ and
$\vec a_c = \vec a - \vec a_t$. Returns a dict with the vectors under
`"tangential"` and `"radial"` and their magnitudes under
`"tangential_magnitude"` and `"radial_magnitude"`.

```python
acceleration.decompose(velocity=("4 m/s", "3 m/s"), acceleration=("1 m/s**2", "1 m/s**2"))
# {'tangential': (Quantity(1.1199999999999999, 'meter / second ** 2'), Quantity(0.84, 'meter / second ** 2')),
#  'radial': (Quantity(-0.11999999999999988, 'meter / second ** 2'), Quantity(0.16000000000000003, 'meter / second ** 2')),
#  'tangential_magnitude': Quantity(1.4, 'meter / second ** 2'),
#  'radial_magnitude': Quantity(0.19999999999999996, 'meter / second ** 2')}
```

## Projectile Motion

The launch point sits `launch_height` above the landing level (default 0),
launch angles are measured from the horizontal, and air resistance is
ignored. `g` defaults to 9.81 m/s² and can be overridden.

### projectile.time_of_flight

Time at which the projectile returns to the landing level.

```python
projectile.time_of_flight(launch_speed="20 m/s", launch_angle="30 degree")
# Quantity(2.0387359836901116, 'second')
```

### projectile.max_height

Greatest height above the landing level.

```python
projectile.max_height(launch_speed="20 m/s", launch_angle="30 degree")
# Quantity(5.096839959225279, 'meter')
```

### projectile.range

Horizontal distance covered when the projectile lands.

```python
projectile.range(launch_speed="20 m/s", launch_angle="30 degree")
# Quantity(35.311943069701876, 'meter')
```

### projectile.state

Position and velocity at a time `t` after launch, as a dict with the keys
`"x"`, `"y"`, `"vx"` and `"vy"`.

```python
projectile.state(t="1 s", launch_speed="20 m/s", launch_angle="30 degree")
# {'x': Quantity(17.320508075688775, 'meter'),
#  'y': Quantity(5.094999999999998, 'meter'),
#  'vx': Quantity(17.320508075688775, 'meter / second'),
#  'vy': Quantity(0.18999999999999773, 'meter / second')}
```

### projectile.trajectory

Height of the trajectory at horizontal position `x`. The trajectory only
exists between launch (x = 0) and the landing point; anything outside raises
an error.

```python
projectile.trajectory(x="17.3205 m", launch_speed="20 m/s", launch_angle="30 degree")
# Quantity(5.0949999114114135, 'meter')
```

### projectile.angles_for_range

Launch angle(s) that hit a target range on level ground. There are generally
two complementary answers (returned as a list in degrees); for the maximum
range the single answer 45° is returned. A target beyond the maximum range
$v_0^2/g$ raises an error.

```python
projectile.angles_for_range(target_range="35.312 m", launch_speed="20 m/s")
# [Quantity(30.00007999745241, 'degree'), Quantity(59.9999200025476, 'degree')]
# (the target was rounded to 5 significant digits, hence the small deviations)
```

## Uniform Circular Motion

For radius $r$, the relations $v = \omega r$, $\omega = 2\pi/T = 2\pi f$ and
$a_c = v^2/r = \omega^2 r$ hold; $a_c$ always points toward the centre.

### circular.angular_velocity

Angular velocity from exactly one of `period`, `frequency` or
`rotational_speed` (e.g. `"10000 rpm"`).

```python
circular.angular_velocity(rotational_speed="10000 rpm")
# Quantity(1047.1975511965977, 'radian / second')
circular.angular_velocity(period="2 s")
# Quantity(3.141592653589793, 'radian / second')
```

### circular.speed

Circular speed $v = \omega r$, from the radius and the angular velocity
(given directly or via exactly one of `period`, `frequency`,
`rotational_speed`).

```python
circular.speed(radius="50 m", angular_velocity="0.5 rad/s")
# Quantity(25.0, 'meter / second')
```

### circular.centripetal_acceleration

Centripetal acceleration $a_c = v^2/r = \omega^2 r$, from the radius and the
speed or angular velocity.

```python
circular.centripetal_acceleration(radius="50 m", speed="25 m/s")
# Quantity(12.5, 'meter / second ** 2')
circular.centripetal_acceleration(radius="1.5 m", period="2 s")
# Quantity(14.804406601634037, 'meter / second ** 2')
```

### circular.radius

Radius $r = v^2/a_c = a_c/\omega^2$, from the centripetal acceleration and
the speed or angular velocity.

```python
circular.radius(centripetal_acceleration="83385 m/s**2", rotational_speed="10000 rpm")
# Quantity(0.07603800208214702, 'meter')
```

### circular.period

Period $T = 2\pi r/v$.

```python
circular.period(radius="50 m", speed="25 m/s")
# Quantity(12.566370614359172, 'second')
```

## Relative Motion

### relative.compose

Total velocity from two successive frame changes:
$\vec v_{AC} = \vec v_{AB} + \vec v_{BC}$.

```python
relative.compose(v1=("0 m/s", "200 m/s"), v2=("20 m/s", "0 m/s"))
# (Quantity(20.0, 'meter / second'), Quantity(200.0, 'meter / second'))
```

### relative.difference

Velocity of one object relative to another: $\vec v_1 - \vec v_2$.

```python
relative.difference(v1=("5 m/s", "0 m/s"), v2=("2 m/s", "3 m/s"))
# (Quantity(3.0, 'meter / second'), Quantity(-3.0, 'meter / second'))
```

### relative.crossing_with_straight_heading

Crossing a river while heading straight across (perpendicular to the
current): the crossing time, the downstream drift accumulated on the way, and
the magnitude of the ground velocity.

```python
relative.crossing_with_straight_heading(boat_speed="3 m/s", current_speed="2 m/s", river_width="60 m")
# {'crossing_time': Quantity(20.0, 'second'),
#  'drift': Quantity(40.0, 'meter'),
#  'ground_speed': Quantity(3.605551275463989, 'meter / second')}
```

### relative.straight_crossing_heading

The upstream heading $\theta = \arcsin(v_{\text{current}}/v_{\text{boat}})$
that lands the boat straight across, and the (longer) crossing time it costs.
Requires the boat to be faster than the current, otherwise an error is
raised.

```python
relative.straight_crossing_heading(boat_speed="3 m/s", current_speed="2 m/s", river_width="60 m")
# {'heading': Quantity(0.7297276562269663, 'radian'),
#  'crossing_time': Quantity(26.832815729997474, 'second')}
```

## Limitations and Assumptions

* Air resistance is ignored; gravity is uniform near the surface in
  projectile problems.
* All projectile and circular formulas are classical (non-relativistic).
* `g` defaults to 9.81 m/s²; exam problems occasionally use 9.82 m/s² — pass
  `g="9.82 m/s**2"` explicitly when needed.
* River-crossing helpers assume the current is uniform and parallel to the
  riverbank.

## Worked Examples

### Centrifuge rotor radius (202506 exam Q7)

A centrifuge rotates at 10000 rpm and the centripetal acceleration at the
outermost point of the rotor is 8500 times the gravitational acceleration.
What is the rotor's radius?

---

The centripetal acceleration is $a_c = 8500\,g = 8500 \times 9.81\ \text{m/s}^2
= 83385\ \text{m/s}^2$, and the radius follows from $r = a_c/\omega^2$:

```python
from physcripts.kinematics_2d import circular

circular.radius(centripetal_acceleration="83385 m/s**2", rotational_speed="10000 rpm")
# Quantity(0.07603800208214702, 'meter')  (≈ 7.60 cm)
```

### Throw from a cliff

A ball is thrown at 15 m/s, 40° above the horizontal, from a cliff 20 m above
the landing level. When and where does it land, and how high does it climb?

---

```python
from physcripts.kinematics_2d import projectile

projectile.time_of_flight(launch_speed="15 m/s", launch_angle="40 degree", launch_height="20 m")
# Quantity(3.228624413728112, 'second')
projectile.range(launch_speed="15 m/s", launch_angle="40 degree", launch_height="20 m")
# Quantity(37.09904686582033, 'meter')
projectile.max_height(launch_speed="15 m/s", launch_angle="40 degree", launch_height="20 m")
# Quantity(24.738255862001544, 'meter')
```

The ball lands 37.1 m out after 3.23 s, having peaked 24.7 m above the
landing level.
