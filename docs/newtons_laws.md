# Newton's Laws

`physcripts.newtons_laws` solves force problems from OpenStax University
Physics vol. 1, chapter 5: adding forces and equilibrium, Newton's second
law, mass and weight, the third law via contact forces, normal forces and
incline planes, tension, and the spring force. Every result is a
[Pint](https://pint.readthedocs.io/) quantity with a unit.

Inputs carry their unit in the value itself: pass strings like `"400.0 kN"`,
`"242.0 t"` or `"20.0 degree"` (see [Input Formats](index.md#input-formats)).
Pint `Quantity` objects are accepted everywhere; vectors are tuples of
`Quantity` components, one per axis.

```python
from physcripts import Q_
from physcripts.newtons_laws import forces, incline, second_law, spring, tension, third_law, weight
```

## Adding Forces and Equilibrium

### forces.net_force

Vector sum of a list of force vectors: $\sum_i F_i$. All forces must have
the same number of components (2D or 3D).

```python
forces.net_force(forces=[(Q_(30.0, "N"), Q_(0.0, "N")), (Q_(0.0, "N"), Q_(40.0, "N"))])
# (Quantity(30.0, "newton"), Quantity(40.0, "newton"))
```

### forces.balancing_force

The force that must be added to a set of forces for equilibrium (Newton's
first law): $F_{bal} = -\sum_i F_i$. Zero when the forces are already
balanced.

```python
forces.balancing_force(forces=[(Q_(30.0, "N"), Q_(0.0, "N")), (Q_(0.0, "N"), Q_(40.0, "N"))])
# (Quantity(-30.0, "newton"), Quantity(-40.0, "newton"))
```

## Newton's Second Law

### second_law.acceleration

Acceleration from a net force and a mass: $a = F/m$. The net force may be a
scalar (one axis) or a vector; the result has the same shape.

```python
second_law.acceleration(net_force="400.0 kN", mass="242.0 t")
# Quantity(1.6528925619834711, "meter / second ** 2")
```

```python
second_law.acceleration(net_force=("6.0 N", "8.0 N"), mass="2.0 kg")
# (Quantity(3.0, "meter / second ** 2"), Quantity(4.0, "meter / second ** 2"))
```

### second_law.force

Net force from a mass and an acceleration: $F = m a$. Both inputs may be
`Measurement` objects (see [Kinematics (1D)](kinematics_1d.md#measurement)),
in which case the uncertainties propagate in quadrature.

```python
second_law.force(mass="2.0 kg", acceleration="3.0 m/s**2")
# Quantity(6.0, "kilogram * meter / second ** 2")
```

```python
from physcripts import Measurement
second_law.force(mass=Measurement("1700 ± 100 kg"), acceleration=Measurement("12 ± 1 m/s**2"))
# Measurement(20400.0 kg⋅m/s² ± 2080.865204668481 kg⋅m/s²)
```

### second_law.mass

Mass from a net force and the acceleration it produces: $m = F/a$. The
acceleration must be a nonzero scalar.

```python
second_law.mass(net_force="6000.0 N", acceleration="3.0 m/s**2")
# Quantity(2000.0, "kilogram")
```

### second_law.system_acceleration

Center-of-mass acceleration of a composite system driven by a single
external net force: $a = F/(m_1 + \dots + m_n)$. Internal forces (contact,
friction between the parts) cancel and are not needed.

```python
second_law.system_acceleration(net_force="20.0 N", masses=["1.0 kg", "1.0 kg"])
# Quantity(10.0, "meter / second ** 2")
```

## Mass and Weight

### weight.weight

Weight of a mass in gravity $g$: $w = m g$. The default is Earth surface
gravity, $g = 9.81\ \mathrm{m/s^2}$; pass `g` explicitly for other
locations.

```python
weight.weight(mass="5.0 kg")
# Quantity(49.050000000000004, "kilogram * meter / second ** 2")
```

```python
weight.weight(mass="5.0 kg", g="1.62 m/s**2")
# Quantity(8.100000000000001, "kilogram * meter / second ** 2")
```

### weight.mass_from_weight

Mass from a measured weight: $m = w/g$.

```python
weight.mass_from_weight(weight="180.0 N")
# Quantity(18.34862385321101, "kilogram")
```

### weight.lifting_force

Upward force needed to lift an object of the given weight with an upward
acceleration $a$: $F = w + m a$ with $m = w/g$ (OpenStax Example 5.8). A
negative acceleration (lowering) is allowed; if the required force would
have to pull downward, an error is raised.

```python
weight.lifting_force(weight="180.0 N", acceleration="0.50 m/s**2")
# Quantity(189.1743119266055, "kilogram * meter / second ** 2")
```

### weight.acceleration_from_lifting

Vertical acceleration produced by an upward applied force on an object of
the given weight: $a = (F - w)/m$ (OpenStax Check Your Understanding 5.6).
Negative results mean the object is being lowered.

```python
weight.acceleration_from_lifting(weight="180.0 N", applied_force="230.0 N")
# Quantity(2.725, "meter / second ** 2")
```

### weight.apparent_weight

What a scale reads for a mass with a vertical acceleration $a$ (positive
upward): $N = m(g + a)$. Free fall ($a = -g$) gives zero; $a < -g$ would
mean the object leaves the surface and is rejected.

```python
weight.apparent_weight(mass="70.0 kg", acceleration="1.5 m/s**2")
# Quantity(791.7, "kilogram * meter / second ** 2")
```

## Newton's Third Law

### third_law.pushed_row

A row of blocks pushed along a frictionless surface. Returns the shared
acceleration $a = F/(m_1 + \dots + m_n)$ and the contact force between each
neighbouring pair — third-law pairs. The contact force between blocks $i$
and $i+1$ is $F\,(m_{i+1} + \dots + m_n)/(m_1 + \dots + m_n)$.

```python
third_law.pushed_row(applied_force="12.0 N", masses=["2.0 kg", "4.0 kg"])
# {'acceleration': Quantity(2.0, "meter / second ** 2"),
#  'contact_forces': [Quantity(8.0, "kilogram * meter / second ** 2")]}
```

```python
third_law.pushed_row(applied_force="24.0 N", masses=["1.0 kg", "2.0 kg", "3.0 kg"])
# {'acceleration': Quantity(4.0, "meter / second ** 2"),
#  'contact_forces': [Quantity(20.0, "kilogram * meter / second ** 2"),
#                     Quantity(12.0, "kilogram * meter / second ** 2")]}
```

## Normal Force and Inclines

Angles are measured from the horizontal; the incline angle must lie between
0 and 90 degrees (exclusive). Friction is accepted only as a directly given
`opposing_force` — friction *coefficients* belong to a later chapter.

### incline.weight_components

Components of the weight on a plane inclined at $\theta$:
$m g \sin\theta$ parallel to the plane, $m g \cos\theta$ perpendicular.

```python
incline.weight_components(mass="60.0 kg", angle="20.0 degree")
# {'parallel': Quantity(201.3130563614886, "kilogram * meter / second ** 2"),
#  'perpendicular': Quantity(553.1030765945857, "kilogram * meter / second ** 2")}
```

### incline.normal_force

Normal force on a mass resting on a plane inclined at $\theta$:
$N = m g \cos\theta$. On a horizontal surface (the default, `angle=0`) it
equals the weight.

```python
incline.normal_force(mass="25.0 kg")
# Quantity(245.25, "kilogram * meter / second ** 2")
```

```python
incline.normal_force(mass="250.0 kg", angle="20.0 degree")
# Quantity(2304.5961524774402, "kilogram * meter / second ** 2")
```

### incline.incline_acceleration

Acceleration along an incline under gravity, opposed by an optional given
`opposing_force`: $a = (m g \sin\theta - f)/m$. Positive means down the
slope.

```python
incline.incline_acceleration(mass="60.0 kg", angle="20.0 degree")
# Quantity(3.35521760602481, "meter / second ** 2")
```

```python
incline.incline_acceleration(mass="60.0 kg", angle="20.0 degree", opposing_force="45.0 N")
# Quantity(2.60521760602481, "meter / second ** 2")
```

### incline.ramp_acceleration

Acceleration of a mass up an incline under an applied force parallel to the
plane: $a = (F - m g \sin\theta - f)/m$ (OpenStax Check Your Understanding
5.8).

```python
incline.ramp_acceleration(applied_force="1150.0 N", mass="250.0 kg", angle="20.0 degree")
# Quantity(1.2447823939751896, "meter / second ** 2")
```

```python
incline.ramp_acceleration(
    applied_force="1150.0 N", mass="250.0 kg", angle="20.0 degree", opposing_force="120.0 N"
)
# Quantity(0.7647823939751898, "meter / second ** 2")
```

## Tension

### tension.hanging_tension

Tension in a rope holding a mass at rest: $T = m g$.

```python
tension.hanging_tension(mass="5.0 kg")
# Quantity(49.050000000000004, "kilogram * meter / second ** 2")
```

### tension.vertical_tension

Tension in a rope pulling a mass vertically with an upward acceleration
$a$ (positive up, negative down): $T = m(g + a)$. A rope cannot push: if
the required tension would be negative ($a < -g$) the rope goes slack and
an error is raised.

```python
tension.vertical_tension(mass="5.0 kg", acceleration="2.0 m/s**2")
# Quantity(59.050000000000004, "kilogram * meter / second ** 2")
```

```python
tension.vertical_tension(mass="5.0 kg", acceleration="-2.0 m/s**2")
# Quantity(39.050000000000004, "kilogram * meter / second ** 2")
```

!!! note
    For an elevator of mass $M$ with passengers of total mass $m$
    accelerating at $a$, the cable tension is
    `vertical_tension(M + m, a)`; the change when passengers step off is
    $m(g + a)$.

## Spring Force

### spring.spring_force

Magnitude of the force of a spring stretched or compressed by $x$ from its
relaxed length (Hooke's law): $F = k|x|$. A negative `stretch`
(compression) gives the same magnitude.

```python
spring.spring_force(spring_constant="200.0 N/m", stretch="0.15 m")
# Quantity(30.0, "kilogram * meter / second ** 2")
```

### spring.spring_stretch

Stretch of a spring under a force of magnitude $F$: $x = F/k$.

```python
spring.spring_stretch(spring_constant="200.0 N/m", force="50.0 N")
# Quantity(0.25, "meter")
```

### spring.spring_force_between_ends

Force each end feels when both ends of a spring are displaced from the
relaxed position (two people pulling apart): the spring stretches by
$|\Delta x_A| + |\Delta x_B|$, so each end feels
$F = k(|\Delta x_A| + |\Delta x_B|)$.

```python
spring.spring_force_between_ends(
    spring_constant="300.0 N/m", displacement_a="4.0 cm", displacement_b="6.0 cm"
)
# Quantity(30.0, "kilogram * meter / second ** 2")
```

## Limitations and Assumptions

* Reference frames are assumed inertial (Earth-fixed frames to a very good
  approximation), and ropes, pulleys and springs are ideal (massless).
* Friction appears only as a directly given `opposing_force`; friction
  coefficients $\mu_s$, $\mu_k$ are chapter 6 material and not yet
  supported.
* The default gravitational acceleration is $g = 9.81\ \mathrm{m/s^2}$;
  pass `g` explicitly for other planets or altitudes.

## Worked Examples

### Runway length for an Airbus A330 takeoff

An A330 at full load (242 t) has two engines of 200 kN each. Ignoring all
other forces, how long must the runway be for a takeoff speed of
280 km/h? (10060 Fysik (PG) 20251222, Q7.)

---

Newton's second law gives the acceleration; a constant-acceleration
kinematics step gives the distance.

```python
a = second_law.acceleration(net_force="400.0 kN", mass="242.0 t")
# Quantity(1.6528925619834711, "meter / second ** 2")

from physcripts.kinematics_1d import suvat
suvat.solve(v0="0 m/s", v="280 km/h", a=a)
# Solution(x0=Quantity(0.0, "meter"), x=Quantity(1829.9382716049386, "meter"), ...)
```

The runway must be about 1830 m — answer B of the original multiple choice.

### Elevator cable tension with two people and with one

An elevator of mass 1200 kg accelerates upward at 1.2 m/s² with two people
of 70 kg each aboard. The cable pulls the full cab with tension
$T_2 = (M + 2m)(g + a)$; with one person stepping off it pulls with
$T_1 = (M + m)(g + a)$. How much does the tension change? (202412 Exam, Q6.)

---

```python
from physcripts.newtons_laws import tension
t2 = tension.vertical_tension(mass="1340.0 kg", acceleration="1.2 m/s**2")
# Quantity(14753.4, "kilogram * meter / second ** 2")
t1 = tension.vertical_tension(mass="1270.0 kg", acceleration="1.2 m/s**2")
# Quantity(13982.699999999999, "kilogram * meter / second ** 2")
(t2 - t1).to("N")
# Quantity(770.7000000000007, "newton")
```

The difference is exactly $m(g + a) = 70 \cdot (9.81 + 1.2)$ N: the
departing person takes their share $m(g+a)$ of the cable tension with them
(option G of the original question).

### Force diagram numbers for a gun safe on a ramp

A 250-kg safe is pushed up a frictionless 20.0° ramp by a 1150-N force
parallel to the ramp. What is its acceleration, and with an added 120-N
friction force? (OpenStax Check Your Understanding 5.8.)

---

```python
incline.ramp_acceleration(applied_force="1150.0 N", mass="250.0 kg", angle="20.0 degree")
# Quantity(1.2447823939751896, "meter / second ** 2")

incline.ramp_acceleration(
    applied_force="1150.0 N", mass="250.0 kg", angle="20.0 degree", opposing_force="120.0 N"
)
# Quantity(0.7647823939751898, "meter / second ** 2")
```
