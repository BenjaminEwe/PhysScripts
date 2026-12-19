# Electromagnetic Induction

`physcripts.electromagnetic_induction` solves problems from OpenStax *University
Physics* volume 2, chapter 13 (sections 13.1–13.4): Faraday's law, motional emf,
and induced electric fields. Every physical input and result carries a
[Pint](https://pint.readthedocs.io/) unit.

```python
from physcripts.electromagnetic_induction import faraday, motional, induced_field
```

## Faraday's Law and Magnetic Flux

The magnetic flux through a surface is $\Phi_B = BA\cos\theta$, where $\theta$
is the angle between the field and the area normal. Faraday's law gives the
induced emf magnitude $|\varepsilon| = N\,|d\Phi_B/dt|$. For a uniform field
perpendicular to a coil of area $A$ changing at rate $dB/dt$:
$|\varepsilon| = N A |dB/dt|$.

!!! note
    Lenz's law (the negative sign in Faraday's law) determines the *direction*
    of the induced emf — it opposes the change in flux. Only magnitudes are
    computed here; direction requires the right-hand rule and is not returned.

### faraday.flux

Magnetic flux through a surface: $\Phi_B = BA\cos\theta$.

```python
result = faraday.flux(field="0.50 T", area="0.01 m^2")
result
# 0.005 weber
```

With an angle to the surface normal:

```python
result = faraday.flux(field="1.0 T", area="0.5 m^2", angle="60 degree")
result
# 0.25000000000000006 weber
```

### faraday.emf_from_field_rate

Magnitude of the emf induced in a coil when a perpendicular uniform field
changes at a given rate: $|\varepsilon| = N A |dB/dt|$.

```python
result = faraday.emf_from_field_rate(turns=100, area="0.0025 m^2", field_rate="0.50 T/s")
result
# 0.125 volt
```

### faraday.emf_from_flux_change

Average magnitude of the emf induced when the flux through each of $N$ turns
changes from $\Phi_1$ to $\Phi_2$ over a time interval:
$|\varepsilon| = N |\Delta\Phi|/\Delta t$.

```python
result = faraday.emf_from_flux_change(turns=50, flux_initial="0.008835729338221293 weber", flux_final="0 weber", elapsed_time="0.10 s")
result
# 4.417864669110647 volt
```

### faraday.current_from_emf

Current driven by an induced emf through a resistance (Ohm's law):
$I = |\varepsilon|/R$.

```python
result = faraday.current_from_emf(emf="0.125 volt", resistance="2.0 ohm")
result
# 0.0625 ampere
```

### faraday.field_rate_for_power

Rate at which a perpendicular magnetic field must change to dissipate a given
power as heat in a coil. From $P = \varepsilon^2/R$ and
$|\varepsilon| = N A |dB/dt|$:
$|dB/dt| = \sqrt{P R} / (N A)$.

```python
result = faraday.field_rate_for_power(turns=50, area="0.005026548245743669 m^2", resistance="2.0 ohm", power="2.0 milliwatt")
result
# 0.25164606052243516 tesla / second
```

## Motional Emf

When a conductor moves through a magnetic field, an emf is induced along it.

### motional.rod_emf

Motional emf along a rod of length $l$ moving at speed $v$ perpendicular to a
uniform field $B$: $\varepsilon = B l v$.

```python
result = motional.rod_emf(field="1.5 T", length="10 cm", speed="10 m/s")
result
# 1.5000000000000002 volt
```

### motional.rotating_rod_emf

Motional emf along a rod of length $r$ rotating at angular velocity $\omega$
about one end in a perpendicular field:
$\varepsilon = \frac{1}{2} B \omega r^2$.

```python
result = motional.rotating_rod_emf(field="0.50 T", radius="0.10 m", angular_velocity="10 rad/s")
result
# 0.025000000000000005 volt
```

### motional.rotating_coil_peak_emf

Peak emf of a coil of $N$ turns and area $A$ rotating at angular velocity
$\omega$ in a uniform field: $\varepsilon_0 = N B A \omega$.

```python
result = motional.rotating_coil_peak_emf(field="0.80 T", area="0.007853981633974483 m^2", turns=200, angular_velocity="62.83185307179586 rad/s")
result
# 78.95683520871486 volt
```

### motional.rotating_coil_emf

Instantaneous emf of a rotating coil at time $t$:
$\varepsilon = N B A \omega \sin(\omega t)$.

```python
result = motional.rotating_coil_emf(field="0.80 T", area="0.007853981633974483 m^2", turns=200, angular_velocity="62.83185307179586 rad/s", time="0.01 s")
result
# 46.40966330336969 volt
```

## Induced Electric Fields

A changing magnetic flux induces a nonconservative electric field:
$\oint \vec{E} \cdot d\vec{l} = -d\Phi_B/dt$. For a circular path of radius $r$
with cylindrical symmetry: $E = |d\Phi_B/dt| / (2\pi r)$.

### induced_field.induced_field_from_flux_rate

Magnitude of the induced electric field at distance $r$ from the axis of a
cylindrically symmetric changing flux: $E = |d\Phi_B/dt| / (2\pi r)$.

```python
result = induced_field.induced_field_from_flux_rate(radius="0.10 m", flux_rate="0.001 Wb/s")
result
# 0.0015915494309189536 volt / meter
```

### induced_field.induced_field_inside_solenoid

Induced electric field inside a long solenoid of radius $R$ with $n$ turns per
unit length and current changing at rate $dI/dt$, at distance $r < R$ from the
axis: $E = \frac{r}{2} \mu_0 n |dI/dt|$.

```python
result = induced_field.induced_field_inside_solenoid(radius="0.02 m", solenoid_radius="0.03 m", turns_per_length="2000 1/m", current_rate="2 A/s")
result
# 5.026548245743669e-05 volt / meter
```

### induced_field.induced_field_outside_solenoid

Induced electric field outside a long solenoid at distance $r > R$ from the
axis: $E = \frac{R^2}{2r} \mu_0 n |dI/dt|$.

```python
result = induced_field.induced_field_outside_solenoid(radius="0.04 m", solenoid_radius="0.03 m", turns_per_length="2000 1/m", current_rate="2 A/s")
result
# 5.6548667764616275e-05 volt / meter
```

## Limitations and Assumptions

* All functions return **magnitudes**. The direction of induced emf, current,
  or electric field follows from Lenz's law and the right-hand rule and is not
  computed.
* The solenoid formulas assume the infinite-solenoid approximation: the
  magnetic field $B = \mu_0 n I$ is uniform inside and zero outside.
* The induced electric field formulas assume cylindrical symmetry about the
  solenoid (or coil) axis.
* The permeability of free space $\mu_0 = 4\pi \times 10^{-7}$ T·m/A is used
  (non-magnetic materials).
* Rotating-coil emf assumes the coil rotates at constant angular velocity in a
  uniform field, with the area normal initially perpendicular to the field.

## Worked Examples

### Square coil in a changing field (Example 13.1)

A square coil with 100 turns, sides 5.0 cm (area 0.0025 m²), sits in a uniform
field perpendicular to its face. The field decreases at 0.50 T/s. The induced
emf and current (through 2.0 Ω):

```python
emf = faraday.emf_from_field_rate(turns=100, area="0.0025 m^2", field_rate="0.50 T/s")
emf
# 0.125 volt

current = faraday.current_from_emf(emf=emf, resistance="2.0 ohm")
current
# 0.0625 ampere
```

### Tethered satellite (Example 13.4)

A 20.0-km conductor moving at orbital speed 7.80 km/s perpendicular to Earth's
field (~50 μT) generates a large motional emf:

```python
emf = motional.rod_emf(field="50e-6 T", length="20.0 km", speed="7.80 km/s")
emf
# 7800.0 volt
```

The emf is 7.8 kV — enough to power a small circuit.

### Rotating coil generator (Example 13.6)

A 200-turn coil of area 0.00785 m² (radius 5.0 cm) rotating at 62.8 rad/s
(600 rpm) in a 0.80 T field produces a peak emf:

```python
peak = motional.rotating_coil_peak_emf(field="0.80 T", area="0.007853981633974483 m^2", turns=200, angular_velocity="62.83185307179586 rad/s")
peak
# 78.95683520871486 volt
```

The instantaneous emf varies sinusoidally:

```python
emf = motional.rotating_coil_emf(field="0.80 T", area="0.007853981633974483 m^2", turns=200, angular_velocity="62.83185307179586 rad/s", time="0.01 s")
emf
# 46.40966330336969 volt
```

### Induced field inside and outside a solenoid (Example 13.8)

A long solenoid of radius 3.0 cm with 2000 turns/m carries a current changing
at 2 A/s. The induced electric field at 2.0 cm (inside) and 4.0 cm (outside):

```python
E_in = induced_field.induced_field_inside_solenoid(radius="0.02 m", solenoid_radius="0.03 m", turns_per_length="2000 1/m", current_rate="2 A/s")
E_in
# 5.026548245743669e-05 volt / meter

E_out = induced_field.induced_field_outside_solenoid(radius="0.04 m", solenoid_radius="0.03 m", turns_per_length="2000 1/m", current_rate="2 A/s")
E_out
# 5.6548667764616275e-05 volt / meter
```
