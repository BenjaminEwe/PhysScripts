# Gravitation

`physcripts.gravitation` solves gravitation problems from OpenStax University
Physics vol. 1, chapter 13: Newton's law of universal gravitation, gravity
near a body's surface, gravitational potential energy and escape speed,
circular satellite orbits, Kepler's laws, and tidal forces. Every result is
a [Pint](https://pint.readthedocs.io/) quantity with a unit.

Inputs carry their unit in the value itself: pass strings like `"5.97e24 kg"`,
`"3.84e5 km"` or `"1039 day"` (see [Input Formats](index.md#input-formats)).
Pint `Quantity` objects and plain numbers are also accepted everywhere.
Inputs are converted to base units internally, so results come out in
natural units (m, m/s, s, kg/m³) even when inputs use km, hours or days.

```python
from physcripts.gravitation import constants, energy, kepler, newton, orbits, surface, tidal
```

## Newton's Law of Gravitation

### newton.force

Magnitude of the gravitational attraction between two masses,
$F = G m_1 m_2 / r^2$, where r is the separation of their centres.

```python
newton.force(m1="5.97e24 kg", m2="7.36e22 kg", r="3.84e5 km")
# <Quantity(1.9887303385416666e+20, 'meter * kilogram / second ** 2')>  (≈ 1.99e20 N)
```

### newton.separation

The separation two masses need for a given attraction — the inverse problem:
$r = \sqrt{G m_1 m_2 / F}$.

```python
newton.separation(m1="5.97e24 kg", m2="1000 kg", force_between="1000 N")
# <Quantity(19960906.79302922, 'meter')>
```

### newton.field

Gravitational field strength a distance r from a mass M: $g = G M / r^2$.

```python
newton.field(mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(8.693270554557971, 'meter / second ** 2')>
```

## Gravity Near a Surface

### surface.surface_g

Gravitational acceleration at the surface of a body of mass M and radius R:
$g = G M / R^2$.

```python
surface.surface_g(mass=constants.M_EARTH, radius=constants.R_EARTH)
# <Quantity(9.819325774024136, 'meter / second ** 2')>
```

### surface.g_at_altitude

Gravitational acceleration at altitude h above the surface:
$g = G M / (R + h)^2$.

```python
surface.g_at_altitude(mass="5.97e24 kg", radius="6.37e6 m", altitude="4.00e5 m")
# <Quantity(8.693270554557971, 'meter / second ** 2')>
```

### surface.radius_from_g

Radius of a body from its mass and measured surface gravity:
$R = \sqrt{G M / g}$.

```python
surface.radius_from_g(mass="1.07e24 kg", g="4.756 m/s**2")
# <Quantity(3874931.8342304705, 'meter')>
```

### surface.mass_from_g

Mass of a body from its radius and surface gravity: $M = g R^2 / G$.

```python
surface.mass_from_g(radius="6.37e6 m", g="9.82 m/s**2")
# <Quantity(5.970409919089003e+24, 'kilogram')>
```

### surface.altitude_for_g

Altitude at which the field has dropped to a target value:
$h = \sqrt{G M / g} - R$. Raises `UnreachableError` when the target exceeds
the surface gravity.

```python
surface.altitude_for_g(mass="5.97e24 kg", radius="6.37e6 m", g_target="4.91 m/s**2")
# <Quantity(2638231.13079956, 'meter')>
```

### surface.density_from_g

Mean density of a uniform body from its surface gravity:
$\rho = 3 g / (4 \pi G R)$.

```python
surface.density_from_g(g="9.82 m/s**2", radius="6.37e6 m")
# <Quantity(5514.38702766898, 'kilogram / meter ** 3')>
```

## Potential Energy and Escape

### energy.potential_energy

Potential energy of two masses a distance r apart, with U = 0 at infinite
separation: $U = -G m_1 m_2 / r$.

```python
energy.potential_energy(m1="5.97e24 kg", m2="1000 kg", r="6.77e6 m")
# <Quantity(-58853441654.35746, 'meter ** 2 * kilogram / second ** 2')>  (≈ -5.89e10 J)
```

### energy.change

Change in potential energy when one mass moves from `r_start` to `r_end`:
$\Delta U = G m_1 m_2 (1/r_{start} - 1/r_{end})$; positive when the masses
are moved apart.

```python
energy.change(m1="5.97e24 kg", m2="1000 kg", r_start="6.37e6 m", r_end="6.77e6 m")
# <Quantity(3695663526.176297, 'meter ** 2 * kilogram / second ** 2')>  (≈ 3.70e9 J)
```

### energy.escape_velocity

Escape speed from a distance r (from the centre) of a mass M:
$v_{esc} = \sqrt{2 G M / r}$.

```python
energy.escape_velocity(mass="5.97e24 kg", r="6.37e6 m")
# <Quantity(11184.731126006896, 'meter / second')>
```

### energy.escape_velocity_from_g

The same escape speed written with the local gravitational acceleration,
$v_{esc} = \sqrt{2 g r}$ — handy when g was measured rather than derived
from M.

```python
energy.escape_velocity_from_g(g="9.82 m/s**2", r="6.37e6 m")
# <Quantity(11185.115108929367, 'meter / second')>
```

### energy.speed_from_conservation

Speed of a freely falling body at `r_end`, given its speed `v_start` at
`r_start`, by conservation of mechanical energy:
$v^2 = v_0^2 + 2 G M (1/r_{end} - 1/r_{start})$. Raises `UnreachableError`
when the body lacks the energy to reach `r_end`.

```python
energy.speed_from_conservation(
    mass_central="5.97e24 kg", r_start="1.00e7 m", v_start="0 m/s", r_end="6.77e6 m"
)
# <Quantity(6165.981131070294, 'meter / second')>
```

## Circular Orbits

### orbits.circular_speed

Speed of a circular orbit of radius r (from the centre of the central body):
$v = \sqrt{G M / r}$.

```python
orbits.circular_speed(central_mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(7671.599680272521, 'meter / second')>
```

### orbits.circular_period

Period of a circular orbit of radius r: $T = 2 \pi \sqrt{r^3 / (G M)}$.

```python
orbits.circular_period(central_mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(5544.758108141369, 'second')>  (≈ 92.4 min)
```

### orbits.radius_from_period

Radius of the circular orbit with a given period (Kepler's third law for a
circular orbit): $r = (G M T^2 / 4 \pi^2)^{1/3}$.

```python
orbits.radius_from_period(central_mass="5.97e24 kg", period="24 hour")
# <Quantity(42235349.65080284, 'meter')>
```

### orbits.altitude_from_period

Altitude above the surface of the central body at which a circular orbit has
the given period: the orbit radius minus the body radius.

```python
orbits.altitude_from_period(
    central_mass="5.97e24 kg", body_radius="6.37e6 m", period="24 hour"
)
# <Quantity(35865349.65080284, 'meter')>
```

### orbits.kinetic_energy, orbits.potential_energy, orbits.total_energy

Energies of a circular orbit: $K = G M m / (2 r)$, $U = -G M m / r = -2K$ and
$E = K + U = -G M m / (2 r)$ (negative: the orbit is bound).

```python
orbits.kinetic_energy(orbiting_mass="1000 kg", central_mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(29426720827.178726, 'meter ** 2 * kilogram / second ** 2')>
orbits.potential_energy(orbiting_mass="1000 kg", central_mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(-58853441654.35745, 'meter ** 2 * kilogram / second ** 2')>
orbits.total_energy(orbiting_mass="1000 kg", central_mass="5.97e24 kg", r="6.77e6 m")
# <Quantity(-29426720827.178726, 'meter ** 2 * kilogram / second ** 2')>
```

## Kepler's Laws

### kepler.semi_major_axis

Semi-major axis of an orbit with a given period (Kepler's third law),
$a = (G (M + m) T^2 / 4 \pi^2)^{1/3}$. `orbiting_mass` may be omitted when
the orbiting body is negligible compared to the central one.

```python
kepler.semi_major_axis(central_mass="2.43e29 kg", period="1039 day", orbiting_mass="5.97e24 kg")
# <Quantity(149039252239.3184, 'meter')>
```

### kepler.period

Period of an orbit with a given semi-major axis — the third law solved for
T: $T = \sqrt{4 \pi^2 a^3 / (G (M + m))}$.

```python
kepler.period(central_mass="1.99e30 kg", semi_major="2.28e11 m")
# <Quantity(59355709.344840765, 'second')>  (≈ 687 days)
```

### kepler.vis_viva_speed

Speed at distance r on an elliptical orbit of semi-major axis a (vis-viva
equation): $v = \sqrt{G M (2/r - 1/a)}$. Raises `UnreachableError` when r
lies outside the orbit (a bound orbit never goes beyond 2a).

```python
kepler.vis_viva_speed(central_mass="1.99e30 kg", r="1.496e11 m", semi_major="2.28e11 m")
# <Quantity(34540.67334618429, 'meter / second')>
```

### kepler.areal_velocity

Areal velocity (Kepler's second law): $dA/dt = r v_\perp / 2$, where
$v_\perp$ is the velocity component perpendicular to the radius vector.
Constant along the whole orbit.

```python
kepler.areal_velocity(r="1.496e11 m", v_perpendicular="2.98e4 m/s")
# <Quantity(2229040000000000.0, 'meter ** 2 / second')>
```

## Tidal Forces

### tidal.tidal_acceleration

Difference in gravitational acceleration between the near and far sides of a
body of radius R at distance d from a mass M (valid for R ≪ d):
$a_{tide} \approx 2 G M R / d^3$.

```python
tidal.tidal_acceleration(central_mass="7.36e22 kg", distance="3.84e8 m", body_radius="6.37e6 m")
# <Quantity(1.1051971887659143e-06, 'meter / second ** 2')>  (the Moon)
tidal.tidal_acceleration(central_mass="1.99e30 kg", distance="1.496e11 m", body_radius="6.37e6 m")
# <Quantity(5.053751999192408e-07, 'meter / second ** 2')>  (the Sun)
```

### tidal.roche_limit

Distance from a planet inside which a fluid satellite of the given density
is torn apart by tides: $d = 2.44 R_p (\rho_p / \rho_s)^{1/3}$.

```python
tidal.roche_limit(planet_radius="6.37e6 m", planet_density="5520 kg/m**3", satellite_density="1000 kg/m**3")
# <Quantity(27468964.27814697, 'meter')>
```

## Constants

`physcripts.gravitation.constants` holds the OpenStax values of G and the
masses and radii of Earth, the Moon and the Sun as Pint quantities
(`constants.G`, `constants.M_EARTH`, `constants.R_EARTH`, `constants.M_MOON`,
`constants.R_MOON`, `constants.M_SUN`, `constants.R_SUN`), e.g.
`<Quantity(6.674e-11, 'meter ** 3 / kilogram / second ** 2')>` for G.

## Limitations and Assumptions

* Bodies are treated as spherically symmetric point masses; r is always the
  separation of the centres.
* All results are magnitudes — superposition of several fields must be done
  component-wise by the caller.
* Circular-orbit and Kepler formulas assume a two-body problem; perturbations
  from other bodies are ignored.
* Kepler's first law (orbits are ellipses with the central body at one focus)
  is geometry rather than computation and is not scripted; the third law, the
  areal velocity and the vis-viva equation are.
* The tidal acceleration approximation requires the body's radius to be much
  smaller than its distance to the tide-raising mass.

## Worked Examples

### Radius of an unknown planet from a drop test

An astronaut on an unknown planet of mass $1.07 \times 10^{24}$ kg drops a
stone from 1.80 m; it hits the ground 0.87 s later. How big is the planet?
(201705 English Exam Q3.)

---

```python
from physcripts.gravitation import surface
from physcripts.kinematics_1d import freefall

g_local = freefall.local_g(drop_height="1.80 m", fall_time="0.87 s")
print(g_local)  # 4.756 m/s^2
surface.radius_from_g(mass="1.07e24 kg", g=g_local)
# <Quantity(3874833.022208828, 'meter')>  (≈ 3.87e6 m, answer B)
```

### Distance from a planet to its star

A planet of mass $5.97 \times 10^{24}$ kg orbits a star of mass
$2.43 \times 10^{29}$ kg with a period of 1039 days. How far away is the
star? (Exam_training_Physics_PF_10060_2025 Q10.)

---

```python
from physcripts.gravitation import kepler

a = kepler.semi_major_axis(central_mass="2.43e29 kg", period="1039 day", orbiting_mass="5.97e24 kg")
print(a)        # 1.49e11 m
print(a.to("km"))  # 1.49e8 km (answer H)
```
