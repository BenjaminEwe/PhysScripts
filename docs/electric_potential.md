# Electric Potential

`physcripts.electric_potential` solves problems from OpenStax *University Physics*
volume 2, chapter 7: electric potential energy, potential difference, potential
from point charges and continuous distributions, the field–potential relationship,
and conductors. Every physical input and result carries a
[Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.electric_potential import (
    conductors,
    field_from_potential,
    potential,
    potential_energy,
)
```

## Electric Potential Energy

The potential energy of two point charges (zero reference at infinity):

$$U = k_e \frac{q_1 q_2}{r}, \qquad k_e = 8.988\times 10^9\ \mathrm{N\,m^2/C^2}.$$

For a system of $N$ charges, $U = k_e \sum_{i<j} q_i q_j / r_{ij}$.

### potential_energy.potential_energy

Return the potential energy of two point charges.

```python
potential_energy.potential_energy(q1="2.0e-6 C", q2="3.0e-6 C", r="0.5 m")
# Quantity(0.10785600000000001, "joule")
```

### potential_energy.potential_energy_change

Return the change in potential energy when the separation changes.

```python
potential_energy.potential_energy_change(
    q1="5.0e-6 C", q2="5.0e-6 C", r_initial="0.10 m", r_final="0.15 m"
)
# Quantity(-0.7490000000000001, "joule")
```

### potential_energy.work_by_field

Return the work done by the electric field: $W = -\\Delta U$.

```python
potential_energy.work_by_field(
    q1="5.0e-6 C", q2="5.0e-6 C", r_initial="0.10 m", r_final="0.15 m"
)
# Quantity(0.7490000000000001, "joule")
```

### potential_energy.system_potential_energy_square

Return the total potential energy of four charges at the vertices of a square.

```python
potential_energy.system_potential_energy_square(
    charges=["1.0e-6 C", "1.0e-6 C", "1.0e-6 C", "1.0e-6 C"], side="0.01 m"
)
# Quantity(4.866295149860938, "joule")
```

## Potential and Potential Difference

Electric potential is potential energy per unit charge: $V = U/q$.
Potential difference: $\Delta V = \Delta U / q$. Energy: $\Delta U = q \Delta V$.

### potential.potential_difference

Return the potential difference from a potential energy change.

```python
potential.potential_difference(delta_U="6.0e-6 J", charge="2.0e-6 C")
# Quantity(3.0, "volt")
```

### potential.energy_from_potential_difference

Return the energy change from charge and potential difference.

```python
potential.energy_from_potential_difference(charge="5000 C", delta_V="12.0 V")
# Quantity(60000.0, "joule")
```

### potential.energy_from_eV

Convert electron-volts to joules: $1\ \mathrm{eV} = 1.602\times 10^{-19}\ \mathrm{J}$.

```python
potential.energy_from_eV("100 eV")
# Quantity(1.602e-17, "joule")
```

### potential.speed_from_potential_difference

Return the final speed of a particle accelerated from rest through a potential
difference (nonrelativistic): $v = \sqrt{2|q\Delta V|/m}$.

```python
potential.speed_from_potential_difference(
    mass="9.109e-31 kg", charge="-1.602e-19 C", delta_V="100 V"
)
# Quantity(5930767.5500370255, "meter / second")
```

## Potential from Point Charges and Distributions

### potential.potential_from_point_charge

Return the potential at distance `r` from a point charge: $V = k_e q / r$.

```python
potential.potential_from_point_charge(charge="5.0e-6 C", r="0.3 m")
# Quantity(149800.00000000003, "volt")
```

### potential.charge_from_potential

Return the charge that produces a given potential at distance `r`: $q = V r / k_e$.

```python
potential.charge_from_potential(potential="100000 V", r="0.125 m")
# Quantity(1.3907432131731198e-06, "coulomb")
```

### potential.net_potential_from_point_charges

Return the net potential from multiple point charges (scalar superposition).

```python
potential.net_potential_from_point_charges(
    [("2.0e-6 C", "0.1 m"), ("-3.0e-6 C", "0.2 m")]
)
# Quantity(44940.0, "volt")
```

### potential.dipole_moment

Return the dipole moment magnitude: $p = q d$.

```python
potential.dipole_moment(charge="1.0e-6 C", separation="0.02 m")
# Quantity(2e-08, "coulomb * meter")
```

### potential.dipole_potential

Return the dipole potential in the far field: $V = k_e p \cos\theta / r^2$.

```python
potential.dipole_potential(p="2.0e-8 C*m", r="1.0 m", theta="0 degree")
# Quantity(179.76, "volt")
```

### potential.potential_from_ring_charge

Return the potential on the axis of a uniformly charged ring:
$V = k_e Q / \sqrt{R^2 + z^2}$.

```python
potential.potential_from_ring_charge(charge="5.0e-6 C", radius="0.1 m", z="0.2 m")
# Quantity(200977.7898176811, "volt")
```

### potential.potential_from_disk_charge

Return the potential on the axis of a uniformly charged disk:
$V = 2\pi k_e \sigma (\sqrt{R^2 + z^2} - |z|)$.

```python
potential.potential_from_disk_charge(
    sigma="1.0e-6 C/m^2", radius="0.1 m", z="0.05 m"
)
# Quantity(3490.240003212899, "volt")
```

### potential.potential_from_infinite_line

Return the potential at distance `r` from an infinite line charge, with zero
reference at `r_ref`: $V = 2 k_e \lambda \ln(r_{\mathrm{ref}}/r)$.

```python
potential.potential_from_infinite_line(
    lambda_="1.0e-6 C/m", r="0.1 m", r_ref="1.0 m"
)
# Quantity(41391.26963166097, "volt")
```

### potential.potential_from_finite_line

Return the potential at perpendicular distance `x` from the center of a finite
line charge of length `L`.

```python
potential.potential_from_finite_line(
    lambda_="1.0e-6 C/m", length="0.2 m", x="0.1 m"
)
# Quantity(15843.571600263302, "volt")
```

## Uniform Field and Potential

For a uniform field: $V = E d$ and $E = |\Delta V| / d$.

### potential.uniform_field_potential

Return the potential difference across a uniform field: $V = E d$.

```python
potential.uniform_field_potential(E="1000 V/m", d="0.5 m")
# Quantity(500.0, "volt")
```

### potential.uniform_field_from_potential

Return the uniform field magnitude from potential difference: $E = |\Delta V|/d$.

```python
potential.uniform_field_from_potential(delta_V="25000 V", d="0.04 m")
# Quantity(625000.0, "volt / meter")
```

### potential.force_in_field

Return the force on a charge in a field: $F = |q E|$.

```python
potential.force_in_field(charge="1.0e-6 C", E="625000 V/m")
# Quantity(0.625, "newton")
```

## Field from Potential

The electric field is the negative gradient of the potential: $\mathbf{E} = -\nabla V$.

### field_from_potential.field_from_potential_uniform

Return the uniform field magnitude from potential difference: $E = |\Delta V|/d$.

```python
field_from_potential.field_from_potential_uniform(delta_V="75000 V", d="0.025 m")
# Quantity(3000000.0, "volt / meter")
```

### field_from_potential.field_from_point_charge_potential

Return the field of a point charge derived from its potential:
$E_r = -\partial V/\partial r = k_e q / r^2$.

```python
field_from_potential.field_from_point_charge_potential(charge="5.0e-6 C", r="0.3 m")
# Quantity(499333.33333333343, "volt / meter")
```

### field_from_potential.field_on_ring_axis_from_potential

Return the field on the axis of a charged ring derived from the potential:
$E_z = k_e Q z / (R^2 + z^2)^{3/2}$.

```python
field_from_potential.field_on_ring_axis_from_potential(
    charge="5.0e-6 C", radius="0.1 m", z="0.2 m"
)
# Quantity(803911.1592707243, "volt / meter")
```

## Conductors and Equipotential Surfaces

A conductor in electrostatic equilibrium is an equipotential surface.
The potential of a conducting sphere equals that of a point charge at its center
(outside), and is constant inside.

### conductors.sphere_surface_potential

Return the potential at the surface of a conducting sphere: $V = k_e q / R$.

```python
conductors.sphere_surface_potential(charge="1.0e-6 C", radius="0.1 m")
# Quantity(89880.0, "volt")
```

### conductors.sphere_interior_potential

Return the potential inside a conducting sphere (constant, equal to surface).

```python
conductors.sphere_interior_potential(charge="1.0e-6 C", radius="0.1 m")
# Quantity(89880.0, "volt")
```

### conductors.sphere_exterior_potential

Return the potential outside a conducting sphere at distance `r`:
$V = k_e q / r$.

```python
conductors.sphere_exterior_potential(charge="1.0e-6 C", radius="0.1 m", r="0.2 m")
# Quantity(44940.0, "volt")
```

### conductors.sphere_interior_field

Return the electric field inside a conductor (zero in electrostatic equilibrium).

```python
conductors.sphere_interior_field(charge="1.0e-6 C", radius="0.1 m")
# Quantity(0.0, "volt / meter")
```

### conductors.sphere_exterior_field

Return the field outside a conducting sphere: $E = k_e q / r^2$.

```python
conductors.sphere_exterior_field(charge="1.0e-6 C", radius="0.1 m", r="0.2 m")
# Quantity(224699.99999999994, "volt / meter")
```

### conductors.charge_ratio_connected_spheres

Return the charge ratio on two connected spheres at the same potential:
$q_1/q_2 = R_1/R_2$.

```python
conductors.charge_ratio_connected_spheres(radius1="0.05 m", radius2="0.10 m")
# 0.5
```

### conductors.surface_charge_density_ratio_connected_spheres

Return the surface charge density ratio on connected spheres:
$\sigma_1/\sigma_2 = R_2/R_1$.

```python
conductors.surface_charge_density_ratio_connected_spheres(
    radius1="0.05 m", radius2="0.10 m"
)
# 2.0
```

## Limitations and Assumptions

* Potential energy and potential use the zero reference at infinity for
  point charges and finite distributions. The infinite line charge requires
  an explicit finite reference distance.
* The dipole potential formula is a far-field approximation ($r \gg d$).
* Point-charge and ring/disk potentials assume the standard symmetric
  geometries; arbitrary distributions require numerical integration.
* Conductor functions assume isolated spheres; the connected-sphere ratios
  assume the spheres are sufficiently separated to be treated as isolated.
* The speed from potential difference is nonrelativistic; relativistic
  corrections are not included.

## Worked Examples

### Potential energy of two microcoulomb charges

Two charges of $2.0\ \mu\mathrm{C}$ and $3.0\ \mu\mathrm{C}$ separated by
$0.5\ \mathrm{m}$ have a potential energy of about $0.108\ \mathrm{J}$.

```python
potential_energy.potential_energy(q1="2.0e-6 C", q2="3.0e-6 C", r="0.5 m")
# Quantity(0.10785600000000001, "joule")
```

### Electron accelerated through 100 V

An electron accelerated from rest through $100\ \mathrm{V}$ reaches a speed of
about $5.93\times 10^6\ \mathrm{m/s}$.

```python
potential.speed_from_potential_difference(
    mass="9.109e-31 kg", charge="-1.602e-19 C", delta_V="100 V"
)
# Quantity(5930767.5500370255, "meter / second")
```

### Van de Graaff generator charge

A conducting sphere of radius $12.5\ \mathrm{cm}$ at $100\ \mathrm{kV}$ carries
a charge of about $1.39\ \mu\mathrm{C}$.

```python
potential.charge_from_potential(potential="100000 V", r="0.125 m")
# Quantity(1.3907432131731198e-06, "coulomb")
```
