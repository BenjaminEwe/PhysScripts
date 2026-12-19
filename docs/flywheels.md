# Flywheel Energy Storage

`physcripts.flywheels` models a flywheel as a **thin rotating ring** whose
radial thickness is much smaller than its radius, so all mass moves at the
same linear speed $v = R\omega$. Rotation puts the ring in tension; the ring
breaks when the tensile stress reaches the material's ultimate strength.

Every physical input and result carries a [Pint](https://pint.readthedocs.io/) unit.
Quantity strings such as `"7850 kg/m^3"`, `"1 gigapascal"`, and `"5000 rpm"` are accepted.

```python
from physcripts.flywheels import ring
```

## The Thin-Ring Model

For a thin ring of radius $R$, density $\rho$, and angular velocity $\omega$:

$$v = R\omega, \qquad \sigma = \rho v^2 = \rho R^2 \omega^2$$

The kinetic energy and its material limits are:

$$E = \tfrac{1}{2} m v^2, \qquad
\left(\frac{E}{m}\right)_{max} = \frac{\sigma_{max}}{2\rho}, \qquad
\left(\frac{E}{V}\right)_{max} = \frac{\sigma_{max}}{2}$$

!!! note
    The thin-ring approximation requires the radial thickness $\Delta R \ll R$.
    For thick rings or disks, the stress varies with radius and these formulas
    do not apply directly.

## Stress and Speed

### ring.stress_from_speed

Return the tensile stress $\sigma = \rho v^2$ in a thin rotating ring.

```python
ring.stress_from_speed(density="7850 kg/m^3", linear_speed="500 m/s")
# Quantity(1962500000.0, "pascal")
```

### ring.stress_from_angular_velocity

Return the tensile stress $\sigma = \rho R^2 \omega^2$ in a thin ring.

```python
ring.stress_from_angular_velocity(density="7850 kg/m^3", radius="0.5 m", angular_velocity="3000 rpm")
# Quantity(193690986.37137866, "pascal")
```

### ring.max_linear_speed

Return the failure speed $v_{max} = \sqrt{\sigma_{max}/\rho}$.

```python
ring.max_linear_speed(max_stress="7 gigapascal", density="1750 kg/m^3")
# Quantity(2000.0, "meter / second")
```

### ring.max_angular_velocity

Return the failure angular velocity $\omega_{max} = \sqrt{\sigma_{max}/(\rho R^2)}$.

```python
ring.max_angular_velocity(max_stress="7 gigapascal", density="1750 kg/m^3", radius="0.5 m")
# Quantity(4000.0, "radian / second")
```

### ring.linear_speed_from_stress

Return the linear speed $v = \sqrt{\sigma/\rho}$ at a given stress.

```python
ring.linear_speed_from_stress(density="7850 kg/m^3", stress="100 megapascal")
# Quantity(112.86652959662007, "meter / second")
```

### ring.angular_velocity_from_stress

Return the angular velocity $\omega = \sqrt{\sigma/(\rho R^2)}$.

```python
ring.angular_velocity_from_stress(density="7850 kg/m^3", radius="0.5 m", stress="100 megapascal")
# Quantity(225.73305919324014, "radian / second")
```

## Energy

### ring.kinetic_energy

Return the kinetic energy $E = \tfrac{1}{2} m v^2$.

```python
ring.kinetic_energy(mass="10 kg", linear_speed="100 m/s")
# Quantity(50000.0, "joule")
```

### ring.kinetic_energy_from_rotation

Return the kinetic energy $E = \tfrac{1}{2} m R^2 \omega^2$ of a thin ring.

```python
ring.kinetic_energy_from_rotation(mass="10 kg", radius="0.5 m", angular_velocity="2000 rpm")
# Quantity(54831.13556160753, "joule")
```

### ring.specific_energy_limit

Return the maximum energy per unit mass $(E/m)_{max} = \sigma_{max}/(2\rho)$.

```python
ring.specific_energy_limit(max_stress="1 gigapascal", density="7850 kg/m^3")
# Quantity(63694.267515923566, "joule / kilogram")
```

### ring.energy_density_limit

Return the maximum energy per unit volume $(E/V)_{max} = \sigma_{max}/2$.

```python
ring.energy_density_limit(max_stress="7 gigapascal")
# Quantity(3500000000.0, "joule / meter ** 3")
```

### ring.max_kinetic_energy

Return the maximum kinetic energy $E_{max} = \tfrac{1}{2} m \sigma_{max}/\rho$.

```python
ring.max_kinetic_energy(mass="220 g", max_stress="1 gigapascal", density="7850 kg/m^3")
# Quantity(14012.738853503184, "joule")
```

### ring.safety_factor

Return the safety factor $\sigma_{max}/\sigma$ for an operating stress.
A value below 1.0 means the ring would already have failed.

```python
ring.safety_factor(max_stress="1 gigapascal", operating_stress="500 megapascal")
# Quantity(2.0, "dimensionless")
```

## Tension and Geometry

### ring.tension_from_rotation

Return the total tension $T = m R \omega^2 / (2\pi)$ in a thin ring.

```python
ring.tension_from_rotation(mass="10 kg", radius="0.5 m", angular_velocity="1000 rpm")
# Quantity(8726.646259971645, "newton")
```

### ring.tension_from_stress

Return the tension $T = \sigma A$ from stress and cross-section.

```python
ring.tension_from_stress(stress="100 megapascal", cross_section="1e-4 m^2")
# Quantity(10000.0, "newton")
```

### ring.cross_section_from_mass

Return the cross-section $A = m/(\rho \, 2\pi R)$ of a thin ring.

```python
ring.cross_section_from_mass(mass="10 kg", density="7850 kg/m^3", radius="0.5 m")
# Quantity(0.00040549030087107095, "meter ** 2")
```

## Worked Examples

### Material selection for a target flywheel

A flywheel must store $0.137$ megajoules with a mass of $220$ grams. What
specific energy is required, and can steel or carbon fiber provide it?

```python
from physcripts import q
from physcripts.flywheels import ring

energy = q("0.137 megajoule")
mass = q("220 g")
required = (energy / mass).to("kJ/kg")
print(f"Required specific energy: {required:~P}")
# Required specific energy: 622.7272727272727 kilojoule / kilogram

steel_limit = ring.specific_energy_limit(max_stress="1 gigapascal", density="7850 kg/m^3")
carbon_limit = ring.specific_energy_limit(max_stress="7 gigapascal", density="1750 kg/m^3")
print(f"Steel limit:     {steel_limit.to('kJ/kg'):~P}")
# Steel limit:     63.69426751592356 kilojoule / kilogram
print(f"Carbon limit:    {carbon_limit.to('kJ/kg'):~P}")
# Carbon limit:    2000.0 kilojoule / kilogram

print(f"Steel sufficient:     {steel_limit >= required}")
# Steel sufficient:     False
print(f"Carbon sufficient:    {carbon_limit >= required}")
# Carbon sufficient:    True
```

Steel falls far short of the required $623\ \mathrm{kJ/kg}$, while carbon
fiber comfortably exceeds it.

### Maximum energy storage in a steel ring

A steel ring of mass $10\ \mathrm{kg}$ is made from material with ultimate
tensile strength $1\ \mathrm{GPa}$ and density $7850\ \mathrm{kg/m^3}$. What
is the maximum energy it can store?

```python
from physcripts.flywheels import ring

E_max = ring.max_kinetic_energy(mass="10 kg", max_stress="1 gigapascal", density="7850 kg/m^3")
print(f"Maximum energy: {E_max.to('kJ'):~P}")
# Maximum energy: 636.9426751592357 kilojoule

v_max = ring.max_linear_speed(max_stress="1 gigapascal", density="7850 kg/m^3")
print(f"Failure speed:  {v_max:~P}")
# Failure speed:  356.9153051241248 meter / second
```
