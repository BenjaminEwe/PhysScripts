# Sources of Magnetic Fields

`physcripts.magnetic_sources` solves problems from OpenStax *University Physics*
volume 2, chapter 12: magnetic fields produced by current-carrying wires, loops,
solenoids, and toroids. Every physical input and result carries a
[Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.magnetic_sources import straight_wire, current_loop, ampere_law
```

## Magnetic Field Due to a Long Straight Wire

A long straight wire carrying current $I$ produces a magnetic field at distance
$R$ of magnitude $B = \mu_0 I / (2\pi R)$. The field lines are concentric
circles around the wire.

### straight_wire.field

Magnetic field magnitude at distance $R$ from a long straight wire:
$B = \mu_0 I / (2\pi R)$.

```python
result = straight_wire.field(current="5.0 A", distance="0.10 m")
result
# 1e-05 tesla
```

### straight_wire.current_from_field

Current in a long straight wire given the field at distance $R$:
$I = 2\pi R B / \mu_0$.

```python
result = straight_wire.current_from_field(field_magnitude="1.0e-5 T", distance="0.10 m")
result
# 5.0 ampere
```

### straight_wire.distance_from_field

Distance from a long straight wire given the field and current:
$R = \mu_0 I / (2\pi B)$.

```python
result = straight_wire.distance_from_field(field_magnitude="1.0e-5 T", current="5.0 A")
result
# 0.09999999999999999 meter
```

## Magnetic Field of a Current Loop

A circular loop of $N$ turns and radius $R$ carrying current $I$ produces a
magnetic field along its axis.

### current_loop.field_at_center

Magnetic field at the center of a current loop: $B = \mu_0 N I / (2R)$.

```python
result = current_loop.field_at_center(current="2.0 A", radius="0.10 m", turns=1)
result
# 1.2566370614359172e-05 tesla
```

### current_loop.field_on_axis

Magnetic field on the axis of a current loop at distance $x$ from the center:
$B = \mu_0 N I R^2 / (2(R^2 + x^2)^{3/2})$.

```python
result = current_loop.field_on_axis(current="2.0 A", radius="0.10 m", distance="0.10 m", turns=1)
result
# 4.442882938158366e-06 tesla
```

### current_loop.current_from_center_field

Current in a loop given the field at its center: $I = 2 R B / (\mu_0 N)$.

```python
result = current_loop.current_from_center_field(field_magnitude="1.26e-5 T", radius="0.10 m", turns=1)
result
# 2.0053522829578814 ampere
```

### current_loop.radius_from_center_field

Radius of a loop given the field at its center and current:
$R = \mu_0 N I / (2 B)$.

```python
result = current_loop.radius_from_center_field(field_magnitude="1.26e-5 T", current="2.0 A", turns=1)
result
# 0.09973310011396169 meter
```

## Ampère's Law: Solenoid and Toroid

### ampere_law.solenoid_field

Magnetic field inside a long solenoid: $B = \mu_0 n I$ where $n$ is the number
of turns per unit length.

```python
result = ampere_law.solenoid_field(current="2.0 A", turns_per_length="1000 1/m")
result
# 0.0025132741228718345 tesla
```

### ampere_law.solenoid_field_from_total

Magnetic field inside a solenoid from total turns and length:
$B = \mu_0 (N/L) I$.

```python
result = ampere_law.solenoid_field_from_total(current="2.0 A", turns=1000, length="1.0 m")
result
# 0.0025132741228718345 tesla
```

### ampere_law.solenoid_current_from_field

Current in a solenoid given the interior field: $I = B / (\mu_0 n)$.

```python
result = ampere_law.solenoid_current_from_field(field_magnitude="2.51e-3 T", turns_per_length="1000 1/m")
result
# 1.9973945358032865 ampere
```

### ampere_law.toroid_field

Magnetic field inside a toroid at distance $r$ from the center:
$B = \mu_0 N I / (2\pi r)$.

```python
result = ampere_law.toroid_field(current="2.0 A", turns=500, radius="0.10 m")
result
# 0.002 tesla
```

### ampere_law.toroid_current_from_field

Current in a toroid given the interior field at radius $r$:
$I = 2\pi r B / (\mu_0 N)$.

```python
result = ampere_law.toroid_current_from_field(field_magnitude="2.0e-3 T", turns=500, radius="0.10 m")
result
# 2.0 ampere
```

## Limitations and Assumptions

* All calculations assume the simplest geometries: an infinitely long straight
  wire, a circular loop with the field evaluated at the center or on the axis,
  a long solenoid (field uniform inside, zero outside), and a toroid with the
  field evaluated at a given radius from the center.
* Direction of the magnetic field is determined by the right-hand rule and is
  not computed; only magnitudes are returned.
* The solenoid formula assumes a long, tightly wound solenoid where the field
  is uniform inside and negligible outside.
* The toroid formula assumes the radius $r$ is measured from the center of the
  toroid and is within the windings.
* The permeability of free space $\mu_0 = 4\pi \times 10^{-7}$ T·m/A is used
  (non-magnetic materials).

## Worked Examples

### Field around a power line (Section 12.2)

A power line carries 100 A. The magnetic field at 10 m distance:

```python
B = straight_wire.field(current="100 A", distance="10 m")
B
# 2e-06 tesla
```

The field is about 2 μT — comparable to the Earth's magnetic field.

### Helmholtz coil approximation (Section 12.4)

A single loop of radius 0.5 m carrying 10 A produces at its center:

```python
B = current_loop.field_at_center(current="10 A", radius="0.5 m", turns=1)
B
# 1.2566370614359173e-05 tesla
```

The field at the center is about 12.6 μT.

### Solenoid for MRI (Section 12.7)

A solenoid with 1000 turns per meter carrying 20 A produces an interior field:

```python
B = ampere_law.solenoid_field(current="20 A", turns_per_length="1000 1/m")
B
# 0.025132741228718345 tesla
```

The interior field is about 25 mT.
