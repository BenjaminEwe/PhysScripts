# Oscillations

`physcripts.oscillations` solves oscillation problems from OpenStax University
Physics vol. 1, chapter 15: simple harmonic motion, energy in harmonic
oscillators, pendulums, damped oscillations, and forced oscillations with
resonance. Every result is a [Pint](https://pint.readthedocs.io/) quantity
with a unit.

Inputs carry their unit in the value itself: pass strings like `"50.0 N/m"`,
`"2.00 kg"` or `"0.100 m"` (see [Input Formats](index.md#input-formats)).
Pint `Quantity` objects and plain numbers are also accepted everywhere.
Inputs are converted to base units internally, so results come out in natural
units (m, m/s, s, J) even when inputs use cm, grams or N/cm.

```python
from physcripts.oscillations import damped, energy, forced, pendulums, shm
```

## Simple Harmonic Motion

### shm.solve

Unify the mass–spring and frequency relations $\omega=\sqrt{k/m}$,
$\omega T=2\pi$, and $\omega=2\pi f$. Supply either material parameter to
solve for the complete mass–spring state, or omit both to solve only the
motion relations. The result is a `ResultTable`; supplied redundant values are
checked for consistency.

```python
full = shm.solve(mass="2.00 kg", spring_constant="50.0 N/m")
full.angular_frequency
# Quantity(5.0, "1 / second")
full.period
# Quantity(1.2566370614359172, "second")
full.frequency
# Quantity(0.7957747154594766, "1 / second")

inverse = shm.solve(mass="2.00 kg", angular_frequency="5.0 rad/s")
inverse.spring_constant
# Quantity(50.0, "newton / meter")

motion = shm.solve(angular_frequency="25.0 rad/s")
motion.period
# Quantity(0.25132741228718347, "second")
motion.frequency
# Quantity(3.9788735772973833, "1 / second")
```

`omega` is accepted as an alias for `angular_frequency`. Missing input raises
`InsufficientDataError` with usable combinations; contradictory extra input
raises `InconsistentDataError`. The older `angular_frequency`, `period`,
`frequency`, and `period_from_angular_frequency` names remain as adapters to
this solver.

### shm.phase_constant

Phase constant $\phi$ of $x(t) = A\cos(\omega t + \phi)$. From the initial
position and velocity: $\cos\phi = x_0/A$ and the sign of $v_0$ fixes the
sign of $\phi$.

```python
shm.phase_constant(amplitude="0.100 m", initial_position="0.050 m", initial_velocity="0.400 m/s")
# <Quantity(-1.0471975511965979, 'radian')>
```

With only the initial position given, both $+\phi$ and $-\phi$ fit, so the
two candidates are returned as a list:

```python
shm.phase_constant(amplitude="0.100 m", initial_position="0.050 m")
# [<Quantity(1.0471975511965979, 'radian')>, <Quantity(-1.0471975511965979, 'radian')>]
```

!!! note
    The initial position must lie within the amplitude ($|x_0| \le A$);
    anything else raises an error instead of guessing.

### shm.evaluate

Position, velocity and acceleration of the oscillator at time $t$:
$x = A\cos(\omega t + \phi)$, $v = -A\omega\sin(\omega t + \phi)$ and
$a = -\omega^2 x$. Returns a dict with the keys `"position"`, `"velocity"`
and `"acceleration"`.

```python
shm.evaluate(amplitude="0.100 m", angular_frequency="5.00 rad/s", phase_constant="-1.047 radian", t="0.100 s")
# {'position': <Quantity(0.08540887450367343, 'meter')>,
#  'velocity': <Quantity(0.2600636535550365, 'meter / second')>,
#  'acceleration': <Quantity(-2.1352218625918358, 'meter / second ** 2')>}
```

### shm.max_speed

Maximum speed of the oscillator, reached at the equilibrium position:
$v_{\max} = A\omega$.

```python
shm.max_speed(amplitude="0.100 m", angular_frequency="5.00 rad/s")
# <Quantity(0.5, 'meter / second')>
```

## Energy in Simple Harmonic Motion

### energy.total_energy

Total mechanical energy of the oscillator, constant over the motion:
$E = \tfrac{1}{2} k A^2$.

```python
energy.total_energy(spring_constant="50.0 N/m", amplitude="0.100 m")
# <Quantity(0.25000000000000006, 'kilogram * meter ** 2 / second ** 2')>  (≈ 0.250 J)
```

### energy.potential_energy

Spring potential energy at displacement $x$: $U = \tfrac{1}{2} k x^2$.

```python
energy.potential_energy(spring_constant="50.0 N/m", displacement="0.060 m")
# <Quantity(0.09, 'kilogram * meter ** 2 / second ** 2')>  (= 0.090 J)
```

### energy.kinetic_energy

Kinetic energy at displacement $x$, by energy conservation:
$K = \tfrac{1}{2} k (A^2 - x^2)$.

```python
energy.kinetic_energy(mass="2.00 kg", spring_constant="50.0 N/m", amplitude="0.100 m", displacement="0.060 m")
# <Quantity(0.16000000000000006, 'kilogram * meter ** 2 / second ** 2')>  (≈ 0.160 J)
```

!!! note
    The displacement cannot exceed the amplitude; otherwise an error is
    raised, since such a state is physically unreachable.

### energy.speed

Speed at displacement $x$, from energy conservation:
$v = \sqrt{k(A^2 - x^2)/m}$.

```python
energy.speed(mass="2.00 kg", spring_constant="50.0 N/m", amplitude="0.100 m", displacement="0.060 m")
# <Quantity(0.4000000000000001, 'meter / second')>  (≈ 0.400 m/s)
```

## Pendulums

All pendulum formulas are the small-angle approximations.

### pendulums.simple_period

Small-angle period of a simple pendulum of length $L$:
$T = 2\pi\sqrt{L/g}$. The gravitational acceleration defaults to
$g = 9.81\ \mathrm{m/s^2}$ (Earth).

```python
pendulums.simple_period(length="1.00 m")
# <Quantity(2.0060666807106475, 'second')>
```

Pass `gravitational_acceleration` for another body:

```python
pendulums.simple_period(length="1.00 m", gravitational_acceleration="1.62 m/s**2")
# <Quantity(4.93653659795374, 'second')>  (on the Moon)
```

### pendulums.simple_length

Length of a simple pendulum with a given small-angle period (the inverse
problem): $L = g T^2/(4\pi^2)$.

```python
pendulums.simple_length(period="2.00 s")
# <Quantity(0.9939608115313336, 'meter')>
```

### pendulums.physical_period

Small-angle period of a physical pendulum with moment of inertia $I$ about
the pivot, mass $m$ and centre of mass a distance $d$ from the pivot:
$T = 2\pi\sqrt{I/(mgd)}$.

```python
pendulums.physical_period(moment_of_inertia="0.3333 kg*m**2", mass="1.00 kg", distance_to_pivot="0.50 m", gravitational_acceleration="9.82 m/s**2")
# <Quantity(1.6370305307978292, 'second')>
```

### pendulums.torsional_period

Period of a torsional pendulum with moment of inertia $I$ and torsion
constant $\kappa$: $T = 2\pi\sqrt{I/\kappa}$.

```python
pendulums.torsional_period(moment_of_inertia="0.250 kg*m**2", torsion_constant="0.100 N*m/rad")
# <Quantity(9.934588265796101, 'second')>
```

## Damped Oscillations

A damped oscillator (mass $m$, spring constant $k$, damping coefficient $b$)
obeys $m\ddot{x} + b\dot{x} + kx = 0$.

### damped.regime

Damping regime, by comparing $b$ with the critical damping coefficient
$2\sqrt{mk}$: `"underdamped"`, `"critically damped"` or `"overdamped"`.

```python
damped.regime(mass="0.20 kg", spring_constant="5.0 N/m", damping_coefficient="0.10 kg/s")
# 'underdamped'

damped.regime(mass="0.20 kg", spring_constant="5.0 N/m", damping_coefficient="10.0 kg/s")
# 'overdamped'
```

### damped.envelope_time_constant

Time constant of the amplitude envelope: $\tau = 2m/b$.

```python
damped.envelope_time_constant(mass="0.20 kg", damping_coefficient="0.10 kg/s")
# <Quantity(4.0, 'second')>
```

### damped.amplitude

Amplitude envelope at time $t$: $A(t) = A_0 e^{-bt/(2m)}$.

```python
damped.amplitude(initial_amplitude="0.50 m", mass="0.20 kg", damping_coefficient="0.10 kg/s", t="2.00 s")
# <Quantity(0.3032653298563167, 'meter')>
```

### damped.amplitude_half_life

Time for the amplitude envelope to fall to half its initial value:
$t_{1/2} = (2m/b)\ln 2$.

```python
damped.amplitude_half_life(mass="0.20 kg", damping_coefficient="0.10 kg/s")
# <Quantity(2.772588722239781, 'second')>
```

### damped.damped_angular_frequency

Angular frequency of the underdamped oscillation:
$\omega_d = \sqrt{k/m - (b/2m)^2}$.

```python
damped.damped_angular_frequency(mass="0.20 kg", spring_constant="5.0 N/m", damping_coefficient="0.10 kg/s")
# <Quantity(4.993746088859544, '1 / second')>
```

!!! note
    A critically damped or overdamped system does not oscillate, so
    `damped.damped_angular_frequency` raises an error for $b \ge 2\sqrt{mk}$.

## Forced Oscillations and Resonance

### forced.steady_state_amplitude

Steady-state amplitude of a damped oscillator driven by
$F(t) = F_0\cos(\omega t)$:

$$A = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (b\omega/m)^2}},
\qquad \omega_0 = \sqrt{k/m}$$

```python
forced.steady_state_amplitude(force_amplitude="1.00 N", mass="1.00 kg", spring_constant="100.0 N/m", damping_coefficient="2.00 kg/s", driving_angular_frequency="5.00 rad/s")
# <Quantity(0.013216372009101795, 'meter')>
```

### forced.resonant_angular_frequency

Driving angular frequency that maximises the steady-state amplitude:
$\omega_R = \sqrt{k/m - b^2/(2m^2)}$.

```python
forced.resonant_angular_frequency(mass="1.00 kg", spring_constant="100.0 N/m", damping_coefficient="2.00 kg/s")
# <Quantity(9.899494936611665, '1 / second')>
```

!!! note
    When the damping is too strong ($b^2 \ge 2mk$) the amplitude has no
    interior maximum — it falls monotonically with the driving frequency —
    and `forced.resonant_angular_frequency` raises an error.

### forced.amplitude_at_resonance

Steady-state amplitude evaluated at the resonant driving frequency.

```python
forced.amplitude_at_resonance(force_amplitude="1.00 N", mass="1.00 kg", spring_constant="100.0 N/m", damping_coefficient="2.00 kg/s")
# <Quantity(0.050251890762960605, 'meter')>
```

## Worked Examples

### Period of a ruler swinging on one end

A ruler of length 1.00 m and mass 0.100 kg is pivoted at one end and swings
as a physical pendulum ($g = 9.82\ \mathrm{m/s^2}$, small angles). What is
its period? (This is the setup of Question 4 of the December 2024 exam,
where the answer options included $T = 1.64$ s.)

The moment of inertia of a uniform rod of mass $m$ and length $L$ about its
end is $I = mL^2/3 \approx 0.0333\ \mathrm{kg\,m^2}$, and its centre of mass
is a distance $d = L/2 = 0.50$ m from the pivot:

```python
from physcripts.oscillations import pendulums

pendulums.physical_period(
    moment_of_inertia="0.0333333 kg*m**2",
    mass="0.100 kg",
    distance_to_pivot="0.50 m",
    gravitational_acceleration="9.82 m/s**2",
)
# <Quantity(1.6371115699073462, 'second')>  (≈ 1.64 s)
```

### Speed of a mass on a spring

A 0.500 kg mass on a spring of constant $k = 200$ N/m oscillates with
amplitude 0.100 m. How much energy does the system carry, how fast does the
mass move at the equilibrium point, and how fast at $x = 0.060$ m?

```python
from physcripts.oscillations import energy, shm

A = "0.100 m"
k = "200.0 N/m"
m = "0.500 kg"

energy.total_energy(spring_constant=k, amplitude=A)
# <Quantity(1.0000000000000002, 'kilogram * meter ** 2 / second ** 2')>  (≈ 1.00 J)

shm.max_speed(amplitude=A, angular_frequency=shm.angular_frequency(spring_constant=k, mass=m))
# <Quantity(2.0, 'meter / second')>

energy.speed(mass=m, spring_constant=k, amplitude=A, displacement="0.060 m")
# <Quantity(1.6000000000000003, 'meter / second')>  (≈ 1.60 m/s)
```

The total energy is 1.00 J, all of it kinetic at the equilibrium point
($v_{\max} = 2.00$ m/s) and partly kinetic at $x = 0.060$ m
($v = 1.60$ m/s).
