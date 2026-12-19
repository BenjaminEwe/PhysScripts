# Current and Resistance

`physcripts.current_resistance` solves problems from OpenStax *University Physics*
volume 2, chapter 9: electric current, drift velocity, current density, resistivity,
resistance, Ohm's law, and electrical power. Every physical input and result
carries a [Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.current_resistance import (
    current,
    resistance,
    ohms_law,
    power,
)
```

## Electrical Current

The average current is the rate of flow of charge:

$$I = \frac{\Delta Q}{\Delta t}.$$

### current.average_current

Return the average current from a total charge and time interval.

```python
current.average_current(charge="720 C", time="4.00 s")
# Quantity(180.0, "ampere")
```

### current.charge_flowed

Return the charge that flows in a given time: $Q = I t$.

```python
current.charge_flowed(current="5.00e-3 A", time="3.00 s")
# Quantity(0.015, "coulomb")
```

### current.time_for_charge

Return the time for a given charge to flow: $t = Q / I$.

```python
current.time_for_charge(current="180 A", charge="1.00 C")
# Quantity(0.005555555555555556, "second")
```

## Model of Conduction in Metals

The current relates to the drift velocity of charge carriers by
$I = n q v_d A$, where $n$ is the free-charge number density, $q$ is the
carrier charge, $v_d$ is the drift velocity, and $A$ is the cross-sectional
area. Current density is $J = I/A = n q v_d$.

### current.current_density

Return the current density magnitude $J = I/A$. Provide `area` or `diameter`.

```python
current.current_density(current="0.87 A", diameter="2.588 mm")
# Quantity(165386.79351130643, "ampere / meter ** 2")
```

### current.current_from_density

Return the current from current density: $I = J A$. Provide `area` or `diameter`.

```python
current.current_from_density(current_density="1.0e4 A/m^2", diameter="1.0 mm")
# Quantity(0.007853981633974482, "ampere")
```

### current.drift_velocity

Return the drift speed magnitude $|v_d| = I / (n |q| A)$. Provide `area` or `diameter`.

```python
current.drift_velocity(
    current="20.0 A",
    number_density="8.49e28 1/m^3",
    carrier_charge="1.602e-19 C",
    diameter="2.053 mm",
)
# Quantity(0.00044421376655023534, "meter / second")
```

### current.drift_velocity_from_density

Return the drift speed magnitude from current density: $|v_d| = J / (n |q|)$.

```python
current.drift_velocity_from_density(
    current_density="1.0e5 A/m^2",
    number_density="8.49e28 1/m^3",
    carrier_charge="1.602e-19 C",
)
# Quantity(7.352411370357137e-06, "meter / second")
```

### current.number_density

Return the free-charge number density from mass density and molar mass:
$n = \rho_{\text{mass}} N_A f / M$.

```python
current.number_density(mass_density="8960 kg/m^3", molar_mass="63.54 g/mol")
# Quantity(8.491835064526282e+28, "1 / meter ** 3")
```

## Resistivity and Resistance

The resistance of a cylindrical conductor is $R = \rho L / A$, where $\rho$
is the resistivity, $L$ is the length, and $A$ is the cross-sectional area.
Resistivity depends on temperature approximately linearly:
$\rho(T) = \rho_0\,[1 + \alpha (T - T_0)]$.

### resistance.resistance

Return the resistance of a cylindrical conductor. Provide `area` or `diameter`.

```python
resistance.resistance(resistivity="1.72e-8 ohm*m", length="20.0 m", diameter="2.053 mm")
# Quantity(0.10391797193867999, "ohm")
```

### resistance.resistivity_from_resistance

Return the resistivity from resistance, length, and area: $\rho = R A / L$.

```python
resistance.resistivity_from_resistance(
    resistance="0.104 ohm", length="20.0 m", diameter="2.053 mm"
)
# Quantity(1.7213576887889385e-08, "meter * ohm")
```

### resistance.length_from_resistance

Return the length of a conductor from its resistance: $L = R A / \rho$.

```python
resistance.length_from_resistance(
    resistance="60.0 ohm", resistivity="5.60e-8 ohm*m", diameter="0.100 mm"
)
# Quantity(8.414980322115518, "meter")
```

### resistance.resistance_at_temperature

Return the resistance at a new temperature: $R = R_0 [1 + \alpha (T - T_0)]$.

```python
resistance.resistance_at_temperature(
    resistance0="20.0 ohm",
    temp_coeff="0.0045 1/K",
    temp0="20 °C",
    temperature="100 °C",
)
# Quantity(27.199999999999996, "ohm")
```

### resistance.temperature_for_resistance

Return the temperature at which a resistor reaches a target resistance.

```python
resistance.temperature_for_resistance(
    resistance="20.0 ohm",
    resistance0="10.0 ohm",
    temp_coeff="0.0039 1/K",
    temp0="20 °C",
)
# Quantity(549.5602564102564, "kelvin")
```

### resistance.resistivity_from_field_and_density

Return the resistivity from the microscopic form: $\rho = E / J$.

```python
resistance.resistivity_from_field_and_density(
    electric_field="0.01 V/m", current_density="5.81e5 A/m^2"
)
# Quantity(1.721170395869191e-08, "meter * ohm")
```

### resistance.conductivity

Return the electrical conductivity: $\sigma = 1 / \rho$.

```python
resistance.conductivity(resistivity="1.72e-8 ohm*m")
# Quantity(58139534.883720934, "siemens / meter")
```

## Ohm's Law

Ohm's law states $V = I R$. Any two of voltage, current, and resistance
determine the third.

### ohms_law.solve

Solve $V = I R$ from any two of `voltage`, `current`, and `resistance`.
Returns a `ResultTable` with all three quantities.

```python
result = ohms_law.solve(voltage="9.00 V", current="3.00e-3 A")
result.resistance
# Quantity(3000.0, "ohm")
```

## Electrical Energy and Power

Electric power has the equivalent forms $P = V I = I^2 R = V^2 / R$.
The energy used over a time interval is $E = P t$.

### power.power

Return the electric power: $P = V I$.

```python
power.power(voltage="115 V", current="20.00 A")
# Quantity(2300.0, "watt")
```

### power.power_from_current_resistance

Return the power dissipated by a resistor: $P = I^2 R$.

```python
power.power_from_current_resistance(current="2.0 A", resistance="10.0 ohm")
# Quantity(40.0, "watt")
```

### power.power_from_voltage_resistance

Return the power dissipated by a resistor: $P = V^2 / R$.

```python
power.power_from_voltage_resistance(voltage="120 V", resistance="60.0 ohm")
# Quantity(240.0, "watt")
```

### power.energy

Return the energy used: $E = P t$.

```python
power.energy(power="100 W", time="5.0 h")
# Quantity(1800000.0, "joule")
```

### power.energy_kwh

Return the energy used in kilowatt-hours.

```python
power.energy_kwh(power="100 W", time="10.0 h")
# Quantity(1.0, "hour * kilowatt")
```

### power.max_voltage_for_power

Return the maximum voltage for a power-rated resistor: $V = \sqrt{P_{\max} R}$.

```python
power.max_voltage_for_power(resistance="100 ohm", max_power="0.50 W")
# Quantity(7.0710678118654755, "volt")
```

### power.current_from_power_voltage

Return the current from power and voltage: $I = P / V$.

```python
power.current_from_power_voltage(power="60 W", voltage="120 V")
# Quantity(0.5, "ampere")
```

### power.resistance_from_power_voltage

Return the resistance from power and voltage: $R = V^2 / P$.

```python
power.resistance_from_power_voltage(power="100 W", voltage="120 V")
# Quantity(144.0, "ohm")
```

## Limitations and Assumptions

* Drift velocity functions return magnitudes; the direction depends on the
  sign of the charge carriers (electrons drift opposite to conventional current).
* The temperature dependence of resistivity uses a linear model valid for
  moderate temperature ranges. Large temperature changes may require more
  sophisticated models.
* Resistance functions assume a uniform cylindrical conductor. Non-uniform
  geometries require integration.
* Ohm's law applies to ohmic materials; diodes and other nonohmic devices
  do not follow $V = IR$.
* Power functions assume DC or AC RMS values for resistive loads.

## Worked Examples

### Drift velocity in a household wire

A 12-gauge copper wire (diameter 2.053 mm) carries 20.0 A. With one free
electron per copper atom ($n \approx 8.49\times 10^{28}\ \mathrm{m^{-3}}$),
the drift velocity is very small:

```python
current.drift_velocity(
    current="20.0 A",
    number_density="8.49e28 1/m^3",
    carrier_charge="1.602e-19 C",
    diameter="2.053 mm",
)
# Quantity(0.00044421376655023534, "meter / second")
```

### Power rating of a resistor

A 0.50 W resistor with resistance 100 Ω can safely dissipate at most
$P_{\max} = 0.50$ W. The maximum voltage is:

```python
power.max_voltage_for_power(resistance="100 ohm", max_power="0.50 W")
# Quantity(7.0710678118654755, "volt")
```
