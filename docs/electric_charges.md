# Electric Charges and Fields

`physcripts.electrostatics` solves problems from OpenStax *University Physics*
volume 2, chapter 5: Coulomb's law, electric fields from point charges, and
fields from continuous charge distributions. Every physical input and result
carries a [Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.electrostatics import (
    charge_distribution,
    coulomb,
    field,
)
```

## Coulomb's Law

The electrostatic force between two point charges:

$$F = k_e \frac{|q_1 q_2|}{r^2}, \qquad k_e = 8.988\times 10^9\ \mathrm{N\,m^2/C^2}.$$

### coulomb.force

Return the force magnitude between two point charges separated by `r`.

```python
coulomb.force(q1="2.0e-6 C", q2="3.0e-6 C", r="0.5 m")
# Quantity(0.215712, "newton")
```

### coulomb.separation

Return the separation that produces a given force between two charges.

```python
coulomb.separation(q1="1.0e-6 C", q2="2.0e-6 C", force_between="0.5 N")
# Quantity(0.18961519274963382, "meter")
```

### coulomb.charge_magnitude

Return the magnitude of the second charge given the first charge,
separation, and force.

```python
coulomb.charge_magnitude(q1="3.0e-6 C", r="0.4 m", force_between="0.5 N")
# Quantity(2.9673590303712535e-06, "coulomb")
```

## Electric Field from Point Charges

The electric field at distance $r$ from a point charge $q$:

$$E = k_e \frac{|q|}{r^2}.$$

### field.field_from_point_charge

Return the electric field magnitude at distance `r` from a point `charge`.

```python
field.field_from_point_charge(charge="5.0e-6 C", r="0.3 m")
# Quantity(499333.3333333333, "newton / coulomb")
```

### field.net_field_from_two_charges

Return the net field magnitude at a point on the line through two charges,
located at distances `r1` and `r2` from them. Same-sign charges partially
cancel between them; opposite-sign charges add.

```python
field.net_field_from_two_charges(q1="3.0e-6 C", q2="-3.0e-6 C", r1="0.2 m", r2="0.2 m")
# Quantity(1348200.0, "newton / coulomb")
```

### field.distance_for_field

Return the distance from a point charge where the field reaches a given
magnitude.

```python
field.distance_for_field(charge="1.0e-6 C", field_magnitude="100 N/C")
# Quantity(9.480506315593065, "meter")
```

### field.charge_for_field

Return the charge magnitude that produces a given field at a given distance.

```python
field.charge_for_field(r="0.5 m", field_magnitude="200 N/C")
# Quantity(5.563916806508857e-06, "coulomb")
```

## Continuous Charge Distributions

Charge densities for continuous distributions:

$$\lambda = \frac{Q}{L}, \qquad \sigma = \frac{Q}{A}, \qquad \rho = \frac{Q}{V}.$$

### charge_distribution.linear_charge_density

Return the linear charge density $\lambda = Q/L$ in C/m.

```python
charge_distribution.linear_charge_density(charge="5.0e-6 C", length="2.0 m")
# Quantity(2.5e-06, "coulomb / meter")
```

### charge_distribution.surface_charge_density

Return the surface charge density $\sigma = Q/A$ in C/m².

```python
charge_distribution.surface_charge_density(charge="1.0e-6 C", area="0.5 m**2")
# Quantity(2e-06, "coulomb / meter ** 2")
```

### charge_distribution.volume_charge_density

Return the volume charge density $\rho = Q/V$ in C/m³.

```python
charge_distribution.volume_charge_density(charge="2.0e-6 C", volume="0.1 m**3")
# Quantity(2e-05, "coulomb / meter ** 3")
```

### Fields from Infinite Geometries

For an infinite line charge with linear density $\lambda$:

$$E = \frac{2k_e\lambda}{r} = \frac{\lambda}{2\pi\varepsilon_0 r}.$$

For an infinite plane with surface density $\sigma$:

$$E = \frac{\sigma}{2\varepsilon_0} = 2\pi k_e \sigma.$$

### charge_distribution.field_from_infinite_line

Return the field magnitude at distance `r` from an infinite line charge.

```python
charge_distribution.field_from_infinite_line(lambda_="1.0e-6 C/m", r="0.1 m")
# Quantity(179760.0, "newton / coulomb")
```

### charge_distribution.field_from_infinite_plane

Return the field magnitude near an infinite charged plane.

```python
charge_distribution.field_from_infinite_plane(sigma="1.0e-6 C/m**2")
# Quantity(56548.667764616276, "newton / coulomb")
```

## Limitations and Assumptions

* Point-charge functions return magnitudes; direction requires vector
  subtraction or the superposition of field vectors.
* The two-charge net field assumes a collinear geometry with the field
  point between the charges. General vector superposition is not
  implemented.
* Infinite line and plane field formulas assume the standard symmetric
  geometries; finite distributions require integration.
* All charges are treated as point charges unless a continuous-distribution
  function is used.

## Worked Examples

### Force between two microcoulomb charges

Two charges of $1.0\ \mu\mathrm{C}$ each, separated by 1 cm, exert a force of
about 90 N.

```python
coulomb.force(q1="1.0e-6 C", q2="1.0e-6 C", r="0.01 m")
# Quantity(89.88, "newton")
```

### Field from a line charge vs. a point charge

At the same distance, an infinite line charge produces a much stronger field
than a point charge with the same charge per unit length would suggest,
because contributions from the entire line add together.

```python
# Point charge equivalent (just the charge within 1 m of the point)
field.field_from_point_charge(charge="1.0e-6 C", r="0.1 m")
# Quantity(898800.0, "newton / coulomb")

# Infinite line charge with the same linear density
charge_distribution.field_from_infinite_line(lambda_="1.0e-6 C/m", r="0.1 m")
# Quantity(179760.0, "newton / coulomb")
```
