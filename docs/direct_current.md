# Direct-Current Circuits

`physcripts.direct_current` solves problems from OpenStax *University Physics*
volume 2, chapter 10: electromotive force (emf), internal resistance, and
terminal voltage. Every physical input and result carries a
[Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.direct_current import emf
```

## Electromotive Force and Terminal Voltage

A real battery is modeled as an ideal emf source $\mathcal{E}$ in series with an
internal resistance $r$. When a load resistor $R$ is connected, the current is
$I = \mathcal{E}/(R + r)$ and the terminal voltage is

$$V = \mathcal{E} - I r = I R.$$

The power dissipated by the load is $P = I V = I^2 R$.

### emf.solve

Solve the battery circuit from a sufficient subset of the variables. Provide
any combination that determines all six quantities:

- `emf` — electromotive force $\mathcal{E}$ (V)
- `internal_resistance` — internal resistance $r$ (Ω, non-negative)
- `load_resistance` — load resistance $R$ (Ω, positive)
- `current` — circuit current $I$ (A, non-negative)
- `terminal_voltage` — terminal voltage $V$ (V)
- `power` — power dissipated by the load $P$ (W, non-negative)

Returns a `ResultTable` with all six quantities in SI units.

```python
result = emf.solve(
    emf="12.00 V",
    internal_resistance="0.100 ohm",
    load_resistance="10.0 ohm",
)
result.current
# Quantity(1.188118811881188, "ampere")
result.terminal_voltage
# Quantity(11.881188118811881, "volt")
result.power
# Quantity(14.116263111459661, "watt")
```

Solve for the internal resistance from terminal voltage and current:

```python
result = emf.solve(
    emf="12.00 V",
    terminal_voltage="10.0 V",
    current="2.00 A",
)
result.internal_resistance
# Quantity(1.0, "ohm")
```

## Limitations and Assumptions

* The battery is modeled as an ideal emf source in series with a constant
  internal resistance. Real batteries have more complex behavior.
* The load is a purely resistive resistor. Reactive components (capacitors,
  inductors) are not modeled.
* The internal resistance is assumed constant; in reality it varies with
  depletion, temperature, and current.
* The equations assume conventional current flow and DC steady state.

## Worked Examples

### Terminal voltage with a light load (Example 10.1a)

A battery with emf 12.00 V and internal resistance 0.100 Ω is connected to a
10.0 Ω load:

```python
result = emf.solve(
    emf="12.00 V",
    internal_resistance="0.100 ohm",
    load_resistance="10.0 ohm",
)
result.current
# Quantity(1.188118811881188, "ampere")
result.terminal_voltage
# Quantity(11.881188118811881, "volt")
```

The terminal voltage is only slightly lower than the emf, indicating a light
load.

### Depleted battery (Example 10.1d)

When the internal resistance grows to 1.00 Ω (equal to the load resistance),
the terminal voltage drops significantly:

```python
result = emf.solve(
    emf="12.00 V",
    internal_resistance="1.00 ohm",
    load_resistance="1.00 ohm",
)
result.current
# Quantity(6.0, "ampere")
result.terminal_voltage
# Quantity(6.0, "volt")
result.power
# Quantity(36.0, "watt")
```
