# Kinetic Theory of Gases

`physcripts.kinetic_theory` solves problems from OpenStax *University Physics*
volume 2, chapter 2: ideal and van der Waals gases, molecular motion, heat
capacities, and the Maxwell–Boltzmann speed distribution. Every physical input
and result carries a [Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.kinetic_theory import (
    equipartition,
    ideal_gas,
    maxwell_boltzmann,
    molecular_mass,
    molecular_motion,
)
```

Absolute temperatures may be written in kelvin, degrees Celsius, or degrees
Fahrenheit. Pressures must be absolute pressures, and molar masses must be
expressed in kg/mol internally (grams per mole are converted automatically).

## Ideal Gas Law

The ideal-gas relation connects pressure $p$, volume $V$, absolute temperature
$T$, amount $n$, and molecule count $N$:

$$pV = nRT = Nk_BT.$$

### ideal_gas.solve

Solve from any sufficient subset of `pressure`, `volume`, `temperature`,
`amount`, and `molecules`. The returned `ResultTable` contains the complete
state; individual values can be accessed via attribute (`result.amount`) or
dictionary (`result["amount"]`) access. Supplied extra values are checked
for consistency.

```python
ideal_gas.solve(
    pressure="1 standard_atmosphere",
    volume="22.4 L",
    temperature="273 K",
)
# ResultTable(
#   pressure: 101325.0 Pa
#   volume: 0.022400000000000003 m³
#   temperature: 273.0 K
#   amount: 0.9999258563859831 mol
#   molecules: 6.0216942567199745×10²³
# )

ideal_gas.solve(
    pressure="1 standard_atmosphere",
    volume="22.4 L",
    temperature="273 K",
).amount
# Quantity(0.9999258563859831, "mole")
```

## Van der Waals Gas

The van der Waals equation adds molecular attraction $a$ and excluded volume
$b$:

$$(p + a n^2/V^2)(V - nb) = nRT.$$

### ideal_gas.van_der_waals_solve

Infer pressure, volume, or temperature and reject solutions with
$V \leq nb$. The returned `ResultTable` contains all solved variables;
individual values can be accessed via attribute or dictionary access.

```python
ideal_gas.van_der_waals_solve(
    volume="1 L",
    temperature="300 K",
    amount="1 mol",
    a="0.137 Pa*m^6/mol^2",
    b="3.86e-5 m^3/mol",
)
# ResultTable(
#   pressure: 2457485.942839578 Pa
#   volume: 0.0010000000000000002 m³
#   temperature: 300.0 K
#   amount: 1.0 mol
#   a: 0.137 m⁶⋅Pa/mol²
#   b: 3.86×10⁻⁵ m³/mol
# )

ideal_gas.van_der_waals_solve(
    volume="1 L",
    temperature="300 K",
    amount="1 mol",
    a="0.137 Pa*m^6/mol^2",
    b="3.86e-5 m^3/mol",
).pressure
# Quantity(2457485.942839578, "pascal")
```

## Molecular Mass and Density

### molecular_mass.molecular_mass

Return the mass of one molecule, $m=M/N_A$.

```python
molecular_mass.molecular_mass(molar_mass="28.0 g/mol")
# Quantity(4.649509388086771e-26, "kilogram")
```

### molecular_mass.average_molar_mass

Return the mole-fraction-weighted mean molar mass of a mixture. The fractions
must be dimensionless and sum to one.

```python
molecular_mass.average_molar_mass(
    molar_masses=["28.0 g/mol", "32.0 g/mol", "39.9 g/mol"],
    mole_fractions=[0.78, 0.21, 0.01],
)
# Quantity(0.028959000000000002, "kilogram / mole")
```

### molecular_mass.density

Return mass density $\rho=pM/(RT)$.

```python
molecular_mass.density(
    pressure="1 standard_atmosphere",
    molar_mass="28.959 g/mol",
    temperature="273 K",
)
# Quantity(1.2927166462090087, "kilogram / meter ** 3")
```

## Pressure, Temperature, and Molecular Motion

### molecular_motion.speed_state

Solve $\bar K=\tfrac12mv_{\rm rms}^2=\tfrac32k_BT$ from partial molecular
state data. Supply either `molecular_mass` or `molar_mass`; the result table
contains temperature, molecular mass, RMS speed, and average kinetic energy.

```python
molecular_motion.speed_state(
    temperature="20 °C",
    molar_mass="28.0 g/mol",
)
# ResultTable(
#   temperature: 293.15 K
#   molecular_mass: 4.649509388086771×10⁻²⁶ kg
#   rms_speed: 511.0267727657613 m/s
#   average_kinetic_energy: 6.071058815250014×10⁻²¹ J
# )

molecular_motion.speed_state(
    temperature="20 °C",
    molar_mass="28.0 g/mol",
).rms_speed
# Quantity(511.0267727657613, "meter / second")
```

### molecular_motion.rms_speed

Return $v_{\rm rms}=\sqrt{3k_BT/m}=\sqrt{3RT/M}$.

```python
molecular_motion.rms_speed(
    temperature="20 °C",
    molar_mass="28.0 g/mol",
)
# Quantity(511.0267727657613, "meter / second")
```

### molecular_motion.average_kinetic_energy

Return the average translational kinetic energy per molecule,
$\bar K=\tfrac32k_BT$. It depends on temperature, not molecular mass.

```python
molecular_motion.average_kinetic_energy(temperature="300 K")
# Quantity(6.2129205000000004e-21, "joule")
```

### molecular_motion.temperature_from_rms_speed

Infer absolute temperature from RMS speed and molecular or molar mass.

```python
molecular_motion.temperature_from_rms_speed(
    rms_speed="11.1 km/s",
    molecular_mass="6.64e-27 kg",
)
# Quantity(19751.9282598256, "kelvin")
```

## Partial Pressure and Humidity

### molecular_motion.mole_fraction

Return a component mole fraction $x_i=p_i/p_{\rm total}$.

```python
molecular_motion.mole_fraction(
    partial_pressure="470 pascal",
    total_pressure="1 standard_atmosphere",
)
# Quantity(0.00463853935356526, "dimensionless")
```

### molecular_motion.relative_humidity

Return relative humidity as the ratio of saturation pressure at the dew point
to saturation pressure at the air temperature.

```python
molecular_motion.relative_humidity(
    dew_point_saturation_pressure="1228 pascal",
    air_saturation_pressure="2338 pascal",
)
# Quantity(0.525235243798118, "dimensionless")
```

## Mean Free Path

For hard-sphere molecules of radius $r$, the mean free path is

$$\lambda = \frac{1}{4\sqrt{2}\pi(N/V)r^2}.$$

### molecular_motion.mean_free_path_from_pressure

Compute the number density from the ideal-gas law and return the mean free
path.

```python
molecular_motion.mean_free_path_from_pressure(
    pressure="1 standard_atmosphere",
    temperature="273 K",
    molecular_radius="1.00e-10 m",
)
# Quantity(2.093169777282111e-07, "meter")
```

### molecular_motion.mean_free_time

Return the mean time between collisions, $\tau=\lambda/v_{\rm rms}$.

```python
molecular_motion.mean_free_time(
    mean_free_path="2.09e-7 m",
    rms_speed="413 m/s",
)
# Quantity(5.060532687651332e-10, "second")
```

## Heat Capacity and Equipartition

Each active quadratic degree of freedom contributes $\tfrac12k_BT$ per molecule.
For $f$ active degrees of freedom,

$$C_{V,m}=\frac{fR}{2}, \qquad C_{P,m}=\frac{(f+2)R}{2}, \qquad
\gamma=\frac{C_{P,m}}{C_{V,m}}.$$

### equipartition.heat_capacities

Return a table with `molar_heat_capacity_cv`, `molar_heat_capacity_cp`, and
`heat_capacity_ratio`. Monatomic gases normally use $f=3$; diatomic gases with
rotation active but vibration inactive use $f=5$.

```python
equipartition.heat_capacities(degrees_of_freedom=3)
# ResultTable(
#   molar_heat_capacity_cv: 12.47169392722986 J/K/mol
#   molar_heat_capacity_cp: 20.7861565453831 J/K/mol
#   heat_capacity_ratio: 1.6666666666666667
# )

equipartition.heat_capacities(degrees_of_freedom=3).molar_heat_capacity_cv
# Quantity(12.47169392722986, "joule / kelvin / mole")
```

### equipartition.energy_state

Solve $U=\tfrac12nfRT$ from a sufficient subset of `amount`, `temperature`,
`degrees_of_freedom`, and `internal_energy`. The returned `ResultTable`
contains all four variables; extra contradictory values are checked.

```python
equipartition.energy_state(
    amount="2 mol",
    temperature="300 K",
    degrees_of_freedom=3,
)
# ResultTable(
#   amount: 2.0 mol
#   temperature: 300.0 K
#   degrees_of_freedom: 3.0
#   internal_energy: 7483.016356337937 J
# )

equipartition.energy_state(
    amount="2 mol",
    temperature="300 K",
    degrees_of_freedom=3,
).internal_energy
# Quantity(7483.016356337937, "joule")
```

### equipartition.internal_energy

Return internal energy $U=\tfrac12nfRT$.

```python
equipartition.internal_energy(
    amount="2 mol",
    temperature="300 K",
    degrees_of_freedom=3,
)
# Quantity(7483.016356337937, "joule")
```

### equipartition.final_temperature_from_heat

Return the final absolute temperature after signed heat input at fixed volume,
using $Q=nC_{V,m}\Delta T$.

```python
equipartition.final_temperature_from_heat(
    amount="0.952 mol",
    degrees_of_freedom=3,
    initial_temperature="20 °C",
    heat="180 J",
)
# Quantity(308.3103808877386, "kelvin")
```

## Maxwell–Boltzmann Distribution

The speed probability density is

$$f(v)=4\pi\left(\frac{m}{2\pi k_BT}\right)^{3/2}
v^2\exp\left(-\frac{mv^2}{2k_BT}\right).$$

### maxwell_boltzmann.characteristic_speeds

Return a table containing `most_probable_speed`, `mean_speed`, and `rms_speed`.
The RMS value reuses `molecular_motion.speed_state`.

```python
maxwell_boltzmann.characteristic_speeds(
    temperature="295 K",
    molar_mass="28.0 g/mol",
)
# ResultTable(
#   most_probable_speed: 418.56612998214433 m/s
#   mean_speed: 472.301301123644 m/s
#   rms_speed: 512.6367210338565 m/s
# )

maxwell_boltzmann.characteristic_speeds(
    temperature="295 K",
    molar_mass="28.0 g/mol",
).most_probable_speed
# Quantity(418.56612998214433, "meter / second")
```

### maxwell_boltzmann.speed_distribution

Return the probability density $f(v)$ in seconds per meter.

```python
maxwell_boltzmann.speed_distribution(
    speed="300 m/s",
    temperature="300 K",
    molar_mass="28.0 g/mol",
)
# Quantity(0.0016296909497242216, "second / meter")
```

### maxwell_boltzmann.fraction_between_speeds

Return the fraction of molecules in a finite speed interval using the analytic
cumulative distribution.

```python
maxwell_boltzmann.fraction_between_speeds(
    lower_speed="100 m/s",
    upper_speed="150 m/s",
    temperature="250 K",
    molar_mass="32.0 g/mol",
)
# Quantity(0.03357563772991751, "dimensionless")
```

### maxwell_boltzmann.cumulative_fraction

Return $P(V\leq v)$. The fraction is zero at zero speed and approaches one at
high speed.

```python
maxwell_boltzmann.cumulative_fraction(
    speed="0 m/s",
    temperature="300 K",
    molar_mass="28.0 g/mol",
)
# Quantity(0.0, "dimensionless")
```

## Limitations and Assumptions

* The ideal-gas model neglects molecular volume and intermolecular forces;
  the van der Waals model requires explicit $a$ and $b$ values.
* Molecular speeds are nonrelativistic. Absolute temperature and pressure must
  be positive, and temperatures at or below absolute zero are rejected.
* Equipartition assumes a fixed set of active quadratic degrees of freedom;
  vibrational and electronic modes are not inferred automatically.
* The mean-free-path model uses hard-sphere molecules. The Maxwell–Boltzmann
  distribution is the classical, noninteracting-gas distribution.
* Gas heating calculations assume no phase change or chemical reaction.

## Worked Examples

### Pressure after heating a tire

For a fixed amount and volume, $p_1/T_1=p_2/T_2$. The first solve determines
the amount; the second evaluates the final pressure.

```python
initial = ideal_gas.solve(
    pressure="2.40 standard_atmosphere",
    volume="1 m**3",
    temperature="18 °C",
)
final = ideal_gas.solve(
    volume=initial.volume,
    temperature="38 °C",
    amount=initial.amount,
)
final.pressure.to("standard_atmosphere")
# Quantity(2.5648634724368913, "standard_atmosphere")
```

### RMS speed of nitrogen molecules

At $20^\circ\mathrm{C}$, nitrogen with $M=28.0\ \mathrm{g/mol}$ has an RMS
speed of about $511\ \mathrm{m/s}$.

```python
molecular_motion.speed_state(
    temperature="20 °C",
    molar_mass="28.0 g/mol",
).rms_speed
# Quantity(511.0267727657613, "meter / second")
```

### Heating xenon in a rigid container

The amount is obtained from the sample mass and molar mass. A monatomic gas
has $f=3$, so the supplied 180 J raises its temperature to about 308 K.

```python
amount = molecular_mass.amount_from_mass(
    sample_mass="0.125 kg",
    molar_mass="131.3 g/mol",
)
equipartition.final_temperature_from_heat(
    amount=amount,
    degrees_of_freedom=3,
    initial_temperature="20 °C",
    heat="180 J",
)
# Quantity(308.3100898084255, "kelvin")
```

### Ratio of molecular speed distribution values

For nitrogen at 300 K, the distribution value near 300 m/s is about 5.74
times the value near 100 m/s.

```python
maxwell_boltzmann.distribution_ratio(
    speed1="300 m/s",
    speed2="100 m/s",
    temperature="300 K",
    molar_mass="28.0 g/mol",
)
# Quantity(5.744298428258553, "dimensionless")
```
