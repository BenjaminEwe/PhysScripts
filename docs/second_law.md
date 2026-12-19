# The Second Law of Thermodynamics

`physcripts.second_law` solves problems from OpenStax *University Physics*
volume 2, chapter 4: heat engines, refrigerators, heat pumps, the Carnot
cycle, and entropy. Every physical input and result carries a
[Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.second_law import engines, carnot, entropy
```

## Heat Engines

A heat engine absorbs heat $Q_h$ from a hot reservoir, does work $W$, and
exhausts heat $Q_c$ to a cold reservoir. From energy conservation:

$$W = Q_h - Q_c$$

The efficiency is:

$$e = \frac{W}{Q_h} = 1 - \frac{Q_c}{Q_h}$$

### engines.heat_engine

Analyze a heat engine from the heat input and exhaust.

```python
engines.heat_engine(
    q_hot="1000 J",
    q_cold="600 J",
)
# ResultTable(
#   work: 400.0 J
#   efficiency: 0.4
#   q_hot: 1000.0 J
#   q_cold: 600.0 J
# )
```

### engines.engine_efficiency_from_temperatures

Return the maximum (Carnot) efficiency between two reservoirs:
$e = 1 - T_c/T_h$.

```python
engines.engine_efficiency_from_temperatures(
    t_hot="600 K",
    t_cold="300 K",
)
# Quantity(0.5, "")
```

## Refrigerators and Heat Pumps

A refrigerator removes heat $Q_c$ from a cold reservoir using work $W$,
dumping heat $Q_h = Q_c + W$ to a hot reservoir. Its coefficient of
performance is:

$$COP_R = \frac{Q_c}{W}$$

A heat pump delivers heat $Q_h$ to a hot reservoir using work $W$,
extracting heat $Q_c = Q_h - W$ from a cold reservoir. Its coefficient of
performance is:

$$COP_{HP} = \frac{Q_h}{W}$$

### engines.refrigerator

Analyze a refrigerator from the heat removed and work input.

```python
engines.refrigerator(
    q_cold="200 J",
    work="50 J",
)
# ResultTable(
#   q_hot: 250.0 J
#   cop: 4.0
#   q_cold: 200.0 J
#   work: 50.0 J
# )
```

### engines.heat_pump

Analyze a heat pump from the heat delivered and work input.

```python
engines.heat_pump(
    q_hot="300 J",
    work="100 J",
)
# ResultTable(
#   q_cold: 200.0 J
#   cop: 3.0
#   q_hot: 300.0 J
#   work: 100.0 J
# )
```

### engines.refrigerator_cop_from_temperatures

Return the maximum (Carnot) COP of a refrigerator: $COP_R = T_c/(T_h - T_c)$.

```python
engines.refrigerator_cop_from_temperatures(
    t_cold="270 K",
    t_hot="300 K",
)
# Quantity(9.0, "")
```

### engines.heat_pump_cop_from_temperatures

Return the maximum (Carnot) COP of a heat pump: $COP_{HP} = T_h/(T_h - T_c)$.

```python
engines.heat_pump_cop_from_temperatures(
    t_cold="270 K",
    t_hot="300 K",
)
# Quantity(10.0, "")
```

## The Carnot Cycle

The Carnot cycle is the most efficient possible cycle operating between
two reservoirs. It consists of two isothermal and two adiabatic steps.

### carnot.carnot_engine

Analyze a Carnot engine. The efficiency is $e = 1 - T_c/T_h$. If `q_hot`
is given, also computes the work output and heat exhausted.

```python
carnot.carnot_engine(
    t_hot="500 K",
    t_cold="300 K",
    q_hot="1000 J",
)
# ResultTable(
#   efficiency: 0.4
#   t_hot: 500.0 K
#   t_cold: 300.0 K
#   q_hot: 1000.0 J
#   work: 400.0 J
#   q_cold: 600.0 J
# )
```

### carnot.carnot_refrigerator

Analyze a Carnot refrigerator. The COP is $COP_R = T_c/(T_h - T_c)$.

```python
carnot.carnot_refrigerator(
    t_cold="270 K",
    t_hot="300 K",
)
# ResultTable(
#   cop: 9.0
#   t_cold: 270.0 K
#   t_hot: 300.0 K
# )
```

### carnot.carnot_heat_pump

Analyze a Carnot heat pump. The COP is $COP_{HP} = T_h/(T_h - T_c)$.

```python
carnot.carnot_heat_pump(
    t_cold="270 K",
    t_hot="300 K",
)
# ResultTable(
#   cop: 10.0
#   t_cold: 270.0 K
#   t_hot: 300.0 K
# )
```

## Entropy

Entropy $S$ is a state function. For a reversible process at constant
temperature:

$$\Delta S = \frac{Q}{T}$$

For a reversible process with varying temperature:

$$\Delta S = \int \frac{dQ_{rev}}{T}$$

For an ideal gas:

$$\Delta S = nC_V \ln\frac{T_f}{T_i} + nR \ln\frac{V_f}{V_i}
= nC_P \ln\frac{T_f}{T_i} - nR \ln\frac{P_f}{P_i}$$

### entropy.entropy_change_isothermal

Return the entropy change for a reversible isothermal process: $\Delta S = Q/T$.

```python
entropy.entropy_change_isothermal(
    heat="500 J",
    temperature="300 K",
)
# Quantity(1.6666666666666667, "joule / kelvin")
```

### entropy.entropy_change_phase_change

Return the entropy change for a phase transition at constant temperature.

```python
entropy.entropy_change_phase_change(
    heat="16700 J",
    temperature="273.15 K",
)
# Quantity(61.15056088167275, "joule / kelvin")
```

### entropy.entropy_change_ideal_gas

Return the entropy change for an ideal gas between two states. Supply
either volumes or pressures (they are redundant for an ideal gas).

```python
entropy.entropy_change_ideal_gas(
    amount="1 mol",
    degrees_of_freedom=3,
    initial_temperature="300 K",
    final_temperature="300 K",
    initial_volume="0.001 m^3",
    final_volume="0.002 m^3",
)
# Quantity(5.763, "joule / kelvin")
```

### entropy.entropy_change_temperature_change

Return the entropy change for an object heated/cooled reversibly with
constant specific heat: $\Delta S = mc \ln(T_f/T_i)$.

```python
entropy.entropy_change_temperature_change(
    mass="1 kg",
    specific_heat="4186 J/(kg*K)",
    initial_temperature="300 K",
    final_temperature="350 K",
)
# Quantity(645.2747457569035, "joule / kelvin")
```

## Limitations and Assumptions

* Temperatures must be in kelvin and positive.
* The Carnot efficiency and COP formulas are the maximum possible values;
  real engines are less efficient.
* The ideal gas entropy formula assumes an ideal gas with a fixed set of
  active quadratic degrees of freedom (see `kinetic_theory.equipartition`).
* The entropy change for an ideal gas requires either volumes or pressures,
  not both.

## Worked Examples

### Heat engine efficiency

A heat engine absorbs 1000 J from a hot reservoir and exhausts 600 J to a
cold reservoir. The work output is $W = 1000 - 600 = 400$ J and the
efficiency is $e = 400/1000 = 0.4$.

```python
engines.heat_engine(
    q_hot="1000 J",
    q_cold="600 J",
)
# ResultTable(
#   work: 400.0 J
#   efficiency: 0.4
#   q_hot: 1000.0 J
#   q_cold: 600.0 J
# )
```

### Carnot engine between 600 K and 300 K

A Carnot engine operates between a hot reservoir at 600 K and a cold
reservoir at 300 K. Its maximum efficiency is
$e = 1 - 300/600 = 0.5$.

```python
carnot.carnot_engine(
    t_hot="600 K",
    t_cold="300 K",
)
# ResultTable(
#   efficiency: 0.5
#   t_hot: 600.0 K
#   t_cold: 300.0 K
# )
```

### Entropy change when melting ice

50 g of ice at 0°C (273.15 K) is melted reversibly. The heat required is
$Q = mL_f = 0.050 \times 334000 = 16700$ J. The entropy change is
$\Delta S = Q/T = 16700/273.15 = 61.15$ J/K.

```python
entropy.entropy_change_phase_change(
    heat="16700 J",
    temperature="273.15 K",
)
# Quantity(61.15056088167275, "joule / kelvin")
```

### Entropy change for isothermal expansion of an ideal gas

One mole of monatomic gas expands isothermally at 300 K from 1 L to 2 L.
The entropy change is $\Delta S = nR \ln(V_f/V_i) = 1 \times 8.314 \times
\ln(2) = 5.76$ J/K.

```python
entropy.entropy_change_ideal_gas(
    amount="1 mol",
    degrees_of_freedom=3,
    initial_temperature="300 K",
    final_temperature="300 K",
    initial_volume="0.001 m^3",
    final_volume="0.002 m^3",
)
# Quantity(5.763, "joule / kelvin")
```
