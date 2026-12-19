# Magnetic Forces and Fields

`physcripts.magnetic_forces` solves problems from OpenStax *University Physics*
volume 2, chapter 11: magnetic force on moving charges and current-carrying
conductors, torque on current loops, and the Hall effect. Every physical input
and result carries a [Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.magnetic_forces import lorentz_force, current_force, current_loop, hall_effect
```

## Magnetic Force on a Moving Charge

A charged particle moving with speed $v$ perpendicular to a uniform magnetic
field $B$ experiences a force of magnitude $F = |q| v B$. The force is
perpendicular to both the velocity and the field, causing the particle to move
in a circle of radius $r = mv/(|q|B)$ with period $T = 2\pi m/(|q|B)$.

### lorentz_force.force

Magnitude of the magnetic force on a moving charge (velocity perpendicular to
the field): $F = |q| v B$.

```python
result = lorentz_force.force(charge="1.602e-19 C", speed="2.0e6 m/s", field="0.50 T")
result
# 1.602e-13 newton
```

### lorentz_force.radius

Radius of the circular path of a charged particle in a uniform magnetic field:
$r = mv/(|q|B)$.

```python
result = lorentz_force.radius(
    mass="1.673e-27 kg", speed="2.0e6 m/s", charge="1.602e-19 C", field="0.50 T"
)
result
# 0.041772784019975036 meter
```

### lorentz_force.period

Period of circular motion (independent of speed): $T = 2\pi m/(|q|B)$.

```python
result = lorentz_force.period(mass="9.109e-31 kg", charge="-1.602e-19 C", field="0.10 T")
result
# 3.572630147509291e-10 second
```

### lorentz_force.speed_from_radius

Speed from the radius of circular motion: $v = |q|B r / m$.

```python
result = lorentz_force.speed_from_radius(
    mass="1.673e-27 kg", radius="0.0418 m", charge="1.602e-19 C", field="0.50 T"
)
result
# 2000857.4257497664 meter / second
```

### lorentz_force.charge_to_mass_ratio

Charge-to-mass ratio $|q|/m$ from the radius of circular motion:
$|q|/m = v/(B r)$.

```python
result = lorentz_force.charge_to_mass_ratio(radius="0.0418 m", speed="2.0e6 m/s", field="0.50 T")
result
# 95694.33492822966 coulomb / kilogram
```

## Magnetic Force on a Current-Carrying Conductor

A straight wire of length $L$ carrying current $I$ in a magnetic field $B$
experiences a force of magnitude $F = I L B$ when the wire is perpendicular to
the field.

### current_force.force

Magnitude of the magnetic force on a straight current-carrying wire:
$F = I L B$ (wire perpendicular to the field).

```python
result = current_force.force(current="5.0 A", length="0.20 m", field="0.50 T")
result
# 0.5 newton
```

### current_force.current_from_force

Current in a wire given the magnetic force, length, and field: $I = F/(L B)$.

```python
result = current_force.current_from_force(force_magnitude="0.50 N", length="0.20 m", field="0.50 T")
result
# 5.0 ampere
```

### current_force.length_from_force

Length of wire given the magnetic force, current, and field: $L = F/(I B)$.

```python
result = current_force.length_from_force(force_magnitude="0.50 N", current="5.0 A", field="0.50 T")
result
# 0.2 meter
```

### current_force.field_from_force

Magnetic field given the force on a current-carrying wire: $B = F/(I L)$.

```python
result = current_force.field_from_force(force_magnitude="0.50 N", current="5.0 A", length="0.20 m")
result
# 0.5 tesla
```

## Torque on a Current Loop

A planar loop of $N$ turns, area $A$, carrying current $I$ in a magnetic field
$B$ experiences a maximum torque $\tau = N I A B$ when the plane of the loop is
parallel to the field. The magnetic moment is $\mu = N I A$.

### current_loop.magnetic_moment

Magnetic dipole moment of a current loop: $\mu = N I A$.

```python
result = current_loop.magnetic_moment(turns=10, current="2.0 A", area="0.010 m^2")
result
# 0.2 ampere * meter ** 2
```

### current_loop.torque

Maximum torque on a current loop in a magnetic field:
$\tau = N I A B$ (loop plane parallel to the field).

```python
result = current_loop.torque(turns=10, current="2.0 A", area="0.010 m^2", field="0.50 T")
result
# 0.1 meter * newton
```

### current_loop.torque_from_moment

Maximum torque given the magnetic moment and field: $\tau = \mu B$.

```python
result = current_loop.torque_from_moment(moment="0.020 A*m^2", field="0.50 T")
result
# 0.01 meter * newton
```

### current_loop.area_from_torque

Area of a current loop given the torque, turns, current, and field:
$A = \tau/(N I B)$.

```python
result = current_loop.area_from_torque(
    turns=10, current="2.0 A", field="0.50 T", torque_magnitude="0.10 N*m"
)
result
# 0.01 meter ** 2
```

## The Hall Effect

When a current-carrying conductor of thickness $t$ is placed in a magnetic
field $B$ perpendicular to the current, a transverse voltage (Hall voltage)
develops across the conductor: $V_H = I B / (n q t)$, where $n$ is the charge
carrier density and $q$ is the carrier charge.

### hall_effect.hall_voltage

Hall voltage across a conductor: $V_H = I B / (n q t)$.

```python
result = hall_effect.hall_voltage(
    current="10.0 A",
    field="0.50 T",
    carrier_density="8.5e28 1/m^3",
    carrier_charge="1.602e-19 C",
    thickness="0.001 m",
)
result
# 3.671880737313652e-07 volt
```

### hall_effect.hall_voltage_from_drift

Hall voltage from drift velocity: $V_H = v_d B d$.

```python
result = hall_effect.hall_voltage_from_drift(
    drift_velocity="1.0e-4 m/s", field="0.50 T", width="0.002 m"
)
result
# 1e-07 volt
```

### hall_effect.carrier_density

Charge carrier density from the Hall voltage: $n = I B / (V_H q t)$.

```python
result = hall_effect.carrier_density(
    current="10.0 A",
    field="0.50 T",
    carrier_charge="1.602e-19 C",
    thickness="0.001 m",
    voltage="3.67e-7 V",
)
result
# 8.511706494291481e+28 1 / meter ** 3
```

### hall_effect.drift_velocity_from_hall

Drift velocity from the Hall voltage: $v_d = V_H / (B d)$.

```python
result = hall_effect.drift_velocity_from_hall(voltage="1.0e-7 V", field="0.50 T", width="0.002 m")
result
# 0.0001 meter / second
```

## Limitations and Assumptions

* All force, torque, and voltage calculations assume the simplest geometry:
  velocity, current, and loop plane are perpendicular (or parallel) to the
  magnetic field for maximum effect. Angled configurations require vector
  cross products which are not computed here.
* Direction of forces and torques is determined by the right-hand rule and is
  not computed; only magnitudes are returned.
* The Hall effect formulas assume a uniform current density and a rectangular
  conductor geometry.
* Charged-particle circular motion assumes a uniform magnetic field and
  non-relativistic speeds.

## Worked Examples

### Proton in a magnetic field (Section 11.3)

A proton moving at $2.0 \times 10^6$ m/s perpendicular to a 0.50 T magnetic
field:

```python
force = lorentz_force.force(charge="1.602e-19 C", speed="2.0e6 m/s", field="0.50 T")
radius = lorentz_force.radius(
    mass="1.673e-27 kg", speed="2.0e6 m/s", charge="1.602e-19 C", field="0.50 T"
)
force
# 1.602e-13 newton
radius
# 0.041772784019975036 meter
```

The proton experiences a force of about $1.6 \times 10^{-13}$ N and follows a
circular path of radius about 4.2 cm.

### Current loop as a magnetic dipole (Section 11.5)

A 10-turn coil with area 0.010 m² carrying 2.0 A in a 0.50 T field:

```python
mu = current_loop.magnetic_moment(turns=10, current="2.0 A", area="0.010 m^2")
tau = current_loop.torque(turns=10, current="2.0 A", area="0.010 m^2", field="0.50 T")
mu
# 0.2 ampere * meter ** 2
tau
# 0.1 meter * newton
```

The coil has a magnetic moment of 0.20 A·m² and experiences a maximum torque of
0.10 N·m.

### Hall effect in copper (Section 11.6)

A copper conductor carrying 10 A in a 0.50 T field, with thickness 1 mm:

```python
v_h = hall_effect.hall_voltage(
    current="10.0 A",
    field="0.50 T",
    carrier_density="8.5e28 1/m^3",
    carrier_charge="1.602e-19 C",
    thickness="0.001 m",
)
v_h
# 3.671880737313652e-07 volt
```

The Hall voltage is about 0.37 μV — a very small but measurable transverse
voltage that reveals the charge carrier density of the material.
