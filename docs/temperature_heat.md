# Temperature and Heat

`physcripts.temperature_heat` solves problems from OpenStax University Physics
vol. 2, chapter 1: temperature scales, thermal expansion, specific heat and
calorimetry, phase changes, and heat transfer. Every result is a
[Pint](https://pint.readthedocs.io/) quantity with a unit.

Inputs carry their unit in the value itself: pass strings such as `"20 °C"`,
`"334 kJ/kg"`, or `"50.2 W/(m*K)"` (see [Input Formats](index.md#input-formats)).
Pint `Quantity` objects and plain numbers are also accepted where the quantity
is dimensionless. Absolute temperatures are converted to kelvin internally;
temperature differences are returned in kelvin.

```python
from physcripts.temperature_heat import constants, expansion, heat, phase_change, temperature, transfer
```

## Temperature Scales

Absolute temperatures relate through $T(K) = T(°C) + 273.15$ and
$T(°F) = \tfrac{9}{5}T(°C) + 32$. The `state` function parses any temperature
string and returns a `TemperatureState` whose attributes give the value in
each scale.

### temperature.state

Parse a temperature string (kelvin, Celsius, Fahrenheit, or any scale Pint
supports) and access the result via `.kelvin`, `.celsius`, or `.fahrenheit`.
Invalid scales in the input or attribute access raise an error listing the
valid options.

```python
t = temperature.state("45 celsius")
t.kelvin
# Quantity(318.15, "kelvin")
t.celsius
# Quantity(45.0, "degree_Celsius")
t.fahrenheit
# Quantity(112.99999999999993, "degree_Fahrenheit")
```

The input scale is detected automatically; any Pint-compatible temperature
unit works (e.g. `"293.15 K"`, `"68 °F"`, `"45 rankine"`).

!!! warning
    Temperatures below absolute zero raise an error. Use
    `temperature.difference` for a temperature interval rather than treating
    a Celsius or Fahrenheit reading as a difference.

### temperature.difference

Return the signed difference between two absolute temperatures in kelvin:
$\Delta T = T_f - T_i$. The result is the same whether the inputs are given in
kelvin, Celsius, or Fahrenheit.

```python
temperature.difference(final_temperature='212 °F', initial_temperature='68 °F')
# Quantity(80.0, "kelvin")
```

## Thermal Expansion

The formulas below use the small-temperature-change approximation. `alpha` is
the coefficient of linear expansion and `beta` is the coefficient of volume
expansion; both have units of $1/\mathrm{K}$.

### expansion.linear_change

Return $\Delta L = \alpha L\Delta T$.

```python
expansion.linear_change(length='1275 m', linear_coefficient='12e-6 1/K', initial_temperature='0 °C', final_temperature='40 °C')
# Quantity(0.6120000000000001, "meter")
```

### expansion.final_length

Return $L_f = L_i + \Delta L$.

```python
expansion.final_length(length='1275 m', linear_coefficient='12e-6 1/K', initial_temperature='0 °C', final_temperature='40 °C')
# Quantity(1275.612, "meter")
```

### expansion.area_change

Return $\Delta A \approx 2\alpha A\Delta T$ for an isotropic solid.

```python
expansion.area_change(area='2.00 m**2', linear_coefficient='23e-6 1/K', initial_temperature='20 °C', final_temperature='50 °C')
# Quantity(0.00276, "meter ** 2")
```

### expansion.final_area

Return the area after the approximate area change.

```python
expansion.final_area(area='2.00 m**2', linear_coefficient='23e-6 1/K', initial_temperature='20 °C', final_temperature='50 °C')
# Quantity(2.00276, "meter ** 2")
```

### expansion.volume_change

Return $\Delta V = \beta V\Delta T$.

```python
expansion.volume_change(volume='1.00 L', volume_coefficient='207e-6 1/K', initial_temperature='20 °C', final_temperature='50 °C')
# Quantity(6.2100000000000015e-06, "meter ** 3")
```

### expansion.final_volume

Return the volume after the volume change.

```python
expansion.final_volume(volume='1.00 L', volume_coefficient='207e-6 1/K', initial_temperature='20 °C', final_temperature='50 °C')
# Quantity(0.0010062100000000002, "meter ** 3")
```

### expansion.thermal_stress

Return the magnitude of thermal stress in a fully constrained object:
$|\sigma| = Y\alpha|\Delta T|$, where $Y$ is Young's modulus.

```python
expansion.thermal_stress(young_modulus='30.0 gigapascal', linear_coefficient='12e-6 1/K', initial_temperature='0 °C', final_temperature='40 °C')
# Quantity(14400000.0, "pascal")
```

## Heat and Calorimetry

### heat.for_temperature_change

Return the signed heat transfer $Q = mc(T_f-T_i)$. Cooling gives a negative
value; heating gives a positive value.

```python
heat.for_temperature_change(mass='2.3 kg', specific_heat='4190 J/(kg*K)', initial_temperature='15 °C', final_temperature='100 °C')
# Quantity(819145.0, "joule")
```

### heat.time_for_temperature_change

Return the positive duration needed to transfer that heat at constant `power`.

```python
heat.time_for_temperature_change(mass='2.3 kg', specific_heat='4190 J/(kg*K)', initial_temperature='15 °C', final_temperature='100 °C', power='1.5 kW')
# Quantity(546.0966666666667, "second")
```

### heat.temperature_change_from_heat

Return the signed temperature change $\Delta T = Q/(mc)$ in kelvin.

```python
heat.temperature_change_from_heat(mass='2.00 kg', specific_heat='500 J/(kg*K)', heat='10000 J')
# Quantity(10.0, "kelvin")
```

### heat.final_temperature_from_heat

Return the final absolute temperature after a signed heat input, without a
phase change.

```python
heat.final_temperature_from_heat(mass='2.00 kg', specific_heat='500 J/(kg*K)', initial_temperature='20 °C', heat='10000 J')
# Quantity(303.15, "kelvin")
```

### heat.equilibrium_temperature

Return the equilibrium temperature of thermally isolated objects without phase
changes. Heat capacities $mc$ weight the initial absolute temperatures:

$$T_f = \frac{\sum_i m_i c_i T_i}{\sum_i m_i c_i}.$$

```python
heat.equilibrium_temperature(masses=['0.250 kg', '0.500 kg'], specific_heats=['4186 J/(kg*K)', '900 J/(kg*K)'], initial_temperatures=['20 °C', '100 °C'])
# Quantity(317.2061309722686, "kelvin")
```

!!! note
    This calorimetry helper assumes no melting, freezing, or vaporization.
    Use the phase-change functions when a phase boundary is crossed.

## Phase Changes

### phase_change.for_phase_change

Return the heat magnitude $Q = mL$ for melting, freezing, evaporation, or
condensation. `latent_heat` is a positive magnitude in J/kg.

```python
phase_change.for_phase_change(mass='0.018 kg', latent_heat='334 kJ/kg')
# Quantity(6012.0, "joule")
```

### phase_change.mass_for_phase_change

Return the mass participating in a phase change for a nonnegative heat
magnitude: $m = Q/L$.

```python
phase_change.mass_for_phase_change(heat='2.00e3 J', latent_heat='200 kJ/kg')
# Quantity(0.01, "kilogram")
```

### phase_change.time_to_freeze

Return the time to cool a liquid to its freezing point and then freeze it.
The refrigerator removes heat at $\mathrm{COP}\,P$, so

$$t = \frac{mc(T_i-T_f) + mL_f}{\mathrm{COP}\,P}.$$

```python
phase_change.time_to_freeze(mass='1.00 kg', specific_heat='4186 J/(kg*K)', latent_heat_fusion='334 kJ/kg', initial_temperature='20 °C', freezing_temperature='0 °C', power='150 W', cop=2.50)
# Quantity(1113.92, "second")
```

!!! note
    The initial temperature must not be below the freezing point. Specific
    heat, latent heat, power, and COP are assumed constant during the process.

## Heat Transfer

### transfer.conduction_power

Return conductive power through a slab, $P = kA(T_h-T_c)/d$. The hot
temperature must not be colder than the cold temperature.

```python
transfer.conduction_power(thermal_conductivity='50.2 W/(m*K)', area='7.854e-3 m**2', thickness='2.00 cm', hot_temperature='150 °C', cold_temperature='25 °C')
# Quantity(2464.1925, "watt")
```

### transfer.conduction_heat

Return the energy conducted through a slab during `elapsed_time`.

```python
transfer.conduction_heat(thermal_conductivity='50.2 W/(m*K)', area='7.854e-3 m**2', thickness='2.00 cm', hot_temperature='150 °C', cold_temperature='25 °C', elapsed_time='1 s')
# Quantity(2464.1925, "joule")
```

### transfer.composite_conduction_power

Return power through layers in series with a common area. Thermal resistances
add: $P = A(T_h-T_c)/\sum_i(d_i/k_i)$.

```python
transfer.composite_conduction_power(thermal_conductivities=['386 W/(m*K)', '220 W/(m*K)'], thicknesses=['0.40 m', '0.50 m'], area='5.00 cm**2', hot_temperature='25 °C', cold_temperature='77 K')
# Quantity(33.41647330960854, "watt")
```

### transfer.composite_conduction_heat

Return energy conducted through layered slabs during `elapsed_time`.

```python
transfer.composite_conduction_heat(thermal_conductivities=['386 W/(m*K)', '220 W/(m*K)'], thicknesses=['0.40 m', '0.50 m'], area='5.00 cm**2', hot_temperature='25 °C', cold_temperature='77 K', elapsed_time='60 s')
# Quantity(2004.9883985765125, "joule")
```

!!! note
    The composite model neglects contact resistance and heat loss through the
    sides; each layer must have the same cross-sectional area.

### transfer.convection_power

Return signed convective power using Newton's law of cooling,
$P = hA(T_s-T_f)$. Positive power flows from the surface to the fluid.

```python
transfer.convection_power(heat_transfer_coefficient='10.0 W/(m**2*K)', area='2.00 m**2', surface_temperature='80 °C', fluid_temperature='20 °C')
# Quantity(1200.0, "watt")
```

### transfer.radiation_power

Return signed net radiative power using the Stefan-Boltzmann law:

$$P = e\sigma A(T_s^4-T_\mathrm{sur}^4).$$

Both temperatures are absolute, and `emissivity` must be between 0 and 1.
Positive power flows from the surface to the surroundings.

```python
transfer.radiation_power(emissivity=0.80, area='2.00 m**2', surface_temperature='300 K', surroundings_temperature='290 K')
# Quantity(93.19283039124177, "watt")
```

## Limitations and Assumptions

The expansion formulas are approximations for small temperature changes.
Specific heats, expansion coefficients, latent heats, and material constants
in `constants` are representative values; use measured values when a problem
specifies them. Calorimetry excludes work and heat exchange with the
surroundings unless those effects are included explicitly in the inputs.

## Worked Examples

### Freezing water in a refrigerator

This is 10060 Fysik (PG) Physics (PF) 20251222 Q10. One kilogram of water at
20 °C must be cooled to 0 °C and frozen. Cooling requires 83.72 kJ and freezing
requires another 334 kJ. With a 150 W refrigerator and COP 2.50, the heat
removal rate is 375 W:

```python
from physcripts.temperature_heat import phase_change

phase_change.time_to_freeze(mass='1.00 kg', specific_heat='4186 J/(kg*K)', latent_heat_fusion='334 kJ/kg', initial_temperature='20 °C', freezing_temperature='0 °C', power='150 W', cop=2.50)
# Quantity(1113.92, "second")  (≈ 18.6 min)
```

The result matches the 18.6 min answer option.

### Nitrogen evaporated by a composite rod

This is 201705 English Exam Q13. The copper and aluminum layers act as thermal
resistances in series. The temperature difference is $298.15-77=221.15$ K:

```python
from physcripts.temperature_heat import phase_change, transfer

layers_k = ['386 W/(m*K)', '220 W/(m*K)']
layers_d = ['0.40 m', '0.50 m']
power = transfer.composite_conduction_power(thermal_conductivities=layers_k, thicknesses=layers_d, area='5.00 cm**2', hot_temperature='25 °C', cold_temperature='77 K')
# Quantity(33.41647330960854, "watt")

energy = transfer.composite_conduction_heat(thermal_conductivities=layers_k, thicknesses=layers_d, area='5.00 cm**2', hot_temperature='25 °C', cold_temperature='77 K', elapsed_time='60 s')
# Quantity(2004.9883985765125, "joule")

phase_change.mass_for_phase_change(heat=energy, latent_heat='200 kJ/kg')
# Quantity(0.010024941992882563, "kilogram")  (≈ 10.0 g)
```

### Boiling water on a gas stove

This is 202506 Exam Q14. Heating 2.3 kg of water from 15 °C to 100 °C requires
819.145 kJ. At 1.5 kW, the required time is:

```python
from physcripts.temperature_heat import heat

heat.for_temperature_change(mass='2.3 kg', specific_heat='4190 J/(kg*K)', initial_temperature='15 °C', final_temperature='100 °C')
# Quantity(819145.0, "joule")

heat.time_for_temperature_change(mass='2.3 kg', specific_heat='4190 J/(kg*K)', initial_temperature='15 °C', final_temperature='100 °C', power='1.5 kW')
# Quantity(546.0966666666667, "second")  (≈ 9.10 min)
```
