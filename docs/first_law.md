# The First Law of Thermodynamics

`physcripts.first_law` solves problems from OpenStax *University Physics*
volume 2, chapter 3: the First Law of Thermodynamics, work in thermodynamic
processes, and the four classic thermodynamic processes for ideal gases.
Every physical input and result carries a [Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.first_law import first_law, processes, work
```

## The First Law

The First Law of Thermodynamics states:

$$\Delta U = Q - W$$

where $\Delta U$ is the change in internal energy, $Q$ is the heat added *to*
the system, and $W$ is the work done *by* the system. Equivalently,
$Q = \Delta U + W$.

### first_law.solve

Solve from any two of `internal_energy_change`, `heat`, and `work`; the third
is inferred. The returned `ResultTable` contains all three values in joules.
Individual values can be accessed via attribute (`result.heat`) or dictionary
(`result["heat"]`) access.

```python
first_law.solve(
    internal_energy_change="500 J",
    work="200 J",
)
# ResultTable(
#   internal_energy_change: 500.0 J
#   heat: 700.0 J
#   work: 200.0 J
# )

first_law.solve(
    internal_energy_change="500 J",
    work="200 J",
).heat
# Quantity(700.0, "joule")
```

### first_law.heat_for_change

Return heat $Q = \Delta U + W$.

```python
first_law.heat_for_change(
    internal_energy_change="500 J",
    work="200 J",
)
# Quantity(700.0, "joule")
```

### first_law.work_for_change

Return work $W = Q - \Delta U$.

```python
first_law.work_for_change(
    internal_energy_change="300 J",
    heat="500 J",
)
# Quantity(200.0, "joule")
```

### first_law.internal_energy_change_from_heat_and_work

Return $\Delta U = Q - W$.

```python
first_law.internal_energy_change_from_heat_and_work(
    heat="800 J",
    work="300 J",
)
# Quantity(500.0, "joule")
```

## Work in Thermodynamic Processes

In thermodynamics, work done *by* a gas during expansion is $W = \int P\,dV$.
For a constant-pressure process this reduces to $W = P\Delta V$.

### work.constant_pressure_work

Return work done *by* a gas at constant pressure: $W = P\Delta V$. Positive
when the gas expands, negative when compressed.

```python
work.constant_pressure_work(
    pressure="101325 pascal",
    initial_volume="0.0224 m^3",
    final_volume="0.0448 m^3",
)
# Quantity(2269.68, "joule")
```

### work.variable_pressure_work

Integrate $W = \int_{V_i}^{V_f} P\,dV$ for a pressure function. The callable
takes a volume Quantity and returns a pressure Quantity.

### work.isothermal_work

Return work done *by* an ideal gas in an isothermal process:
$W = nRT \ln(V_f/V_i)$.

```python
work.isothermal_work(
    n="2 mol",
    temperature="273 K",
    initial_volume="0.0224 m^3",
    final_volume="0.0448 m^3",
)
# Quantity(3146.6778916176127, "joule")
```

### work.adiabatic_work

Return work done *by* an ideal gas in an adiabatic process:
$W = -n C_V \Delta T$.

## Thermodynamic Processes

The four classic processes for ideal gases, each returning a `ResultTable`
with `work`, `heat`, `internal_energy_change`, and `temperature_change`.

### processes.isobaric_process

Constant pressure. Work $W = P\Delta V$, heat $Q = nC_P\Delta T$, internal
energy change $\Delta U = nC_V\Delta T$.

```python
processes.isobaric_process(
    pressure="100000 pascal",
    initial_volume="0.001 m^3",
    final_volume="0.002 m^3",
    amount="1 mol",
    degrees_of_freedom=3,
)
# ResultTable(
#   work: 100.0 J
#   heat: 250.00000000000003 J
#   internal_energy_change: 150.0 J
#   temperature_change: 12.027235504272605 K
# )
```

### processes.isochoric_process

Constant volume. Work $W = 0$, heat $Q = nC_V\Delta T = \Delta U$.

```python
processes.isochoric_process(
    pressure_initial="100000 pascal",
    pressure_final="200000 pascal",
    amount="1 mol",
    degrees_of_freedom=5,
    initial_volume="0.001 m^3",
)
# ResultTable(
#   work: 0.0 J
#   heat: 250.00000000000003 J
#   internal_energy_change: 250.00000000000003 J
#   temperature_change: 12.027235504272605 K
# )
```

### processes.isothermal_process

Constant temperature. Work $W = nRT \ln(V_f/V_i)$, heat $Q = W$, internal
energy change $\Delta U = 0$.

```python
processes.isothermal_process(
    amount="1 mol",
    temperature="300 K",
    initial_volume="0.001 m^3",
    final_volume="0.002 m^3",
    degrees_of_freedom=3,
)
# ResultTable(
#   work: 1728.9438964931937 J
#   heat: 1728.9438964931937 J
#   internal_energy_change: 0.0 J
#   temperature_change: 0.0 K
# )
```

### processes.adiabatic_process

No heat exchange. Work $W = -nC_V\Delta T$, heat $Q = 0$, internal energy
change $\Delta U = nC_V\Delta T$.

```python
processes.adiabatic_process(
    amount="1 mol",
    degrees_of_freedom=3,
    initial_temperature="300 K",
    final_temperature="200 K",
)
# ResultTable(
#   work: 1247.169392722986 J
#   heat: 0.0 J
#   internal_energy_change: -1247.169392722986 J
#   temperature_change: -100.0 K
# )
```

## Sign Conventions

- `heat` > 0: heat added *to* the system; < 0: heat lost by the system
- `work` > 0: work done *by* the system (expansion); < 0: work done *on* the system (compression)
- `internal_energy_change` > 0: internal energy increases; < 0: decreases

## Limitations and Assumptions

* The process analyzers assume an ideal gas with a fixed set of active
  quadratic degrees of freedom (see `kinetic_theory.equipartition`).
* The variable-pressure work integrator uses adaptive Simpson integration;
  it does not require a network or extra package.
* Absolute temperatures and pressures must be positive.

## Worked Examples

### Heat added to a gas that does work

A gas receives 500 J of heat and does 200 J of work on its surroundings.
The internal energy change is $\Delta U = Q - W = 500 - 200 = 300$ J.

```python
first_law.internal_energy_change_from_heat_and_work(
    heat="500 J",
    work="200 J",
)
# Quantity(300.0, "joule")
```

### Isobaric expansion of a monatomic gas

One mole of monatomic gas ($f=3$) expands at 100000 Pa from 1 L to 2 L.
The work done is $W = P\Delta V = 100$ J. The temperature change follows
from the ideal gas law, and the heat and internal energy change follow
from the heat capacities.

```python
processes.isobaric_process(
    pressure="100000 pascal",
    initial_volume="0.001 m^3",
    final_volume="0.002 m^3",
    amount="1 mol",
    degrees_of_freedom=3,
)
# ResultTable(
#   work: 100.0 J
#   heat: 250.00000000000003 J
#   internal_energy_change: 150.0 J
#   temperature_change: 12.027235504272605 K
# )
```

### Adiabatic cooling of a monatomic gas

One mole of monatomic gas cools adiabatically from 300 K to 200 K.
Since $Q = 0$, the work done by the gas equals the loss in internal energy:
$W = -\Delta U = -nC_V\Delta T = 1247$ J.

```python
processes.adiabatic_process(
    amount="1 mol",
    degrees_of_freedom=3,
    initial_temperature="300 K",
    final_temperature="200 K",
)
# ResultTable(
#   work: 1247.169392722986 J
#   heat: 0.0 J
#   internal_energy_change: -1247.169392722986 J
#   temperature_change: -100.0 K
# )
```
