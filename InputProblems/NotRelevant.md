# Not relevant / re-routed problems

Problems from `InputProblems/ProblemSets/` that were evaluated during test creation and
deliberately left out of the tests, with the reasoning. Problems that *are* scriptable
but belong to a different chapter are listed under "Re-routed to another chapter" so
future test-creation runs can pick them up there without rescanning the PDFs.

Note: the exam PDFs are mostly vector figures, so any question whose data live only in
a figure could not be recovered with `pdftotext`. Those are marked below.

## Not relevant for scripting

### Exam_Physics_(PF)_Summer_2024, Q2 (and 202506-style uncertainty comparisons)
Uncertainty-contribution bookkeeping for the preceding free-fall result (which
quantities contribute most to the uncertainty in t). The underlying propagation rules
are a cross-cutting feature (see also 202412 Q2, which *is* covered as an uncertainty
scenario in the ch. 3 tests), not chapter-3 kinematics. Revisit only if a general
uncertainty-propagation module is built.

### Exam_Physics_(PF)_Summer_2024, Q4; 201705 English Exam Q1; 202506 Exam Q6
Conceptual figure-matching questions (car turning given velocity/acceleration arrows;
acceleration graph matching a velocity graph; vertical acceleration of a diving bird).
No computation is requested — the answer is a picture choice. The closest scriptable
kernel (differentiating/integrating tabulated motion data) is already covered by the
ch. 3 tests. 201705 Q1 and 202506 Q6 additionally depend on figures not extractable
from the PDF.

### 202506 Exam Q9 (curling stone friction coefficient)
Friction is ch. 6 material, and the numbers needed (initial speed, sliding distance)
are given only in a figure that pdftotext cannot extract. Re-routable to ch. 6 only if
the figure values can be recovered.

## Re-routed to another chapter

### Exam_Physics_(PF)_Summer_2024 Q5 / Exam_training_Physics_PF_10060_2025 Q4
Matching a projectile's impact point to its initial speed and angle from a figure.
Projectile motion is ch. 4 (Motion in Two and Three Dimensions). The underlying
computation (range for given speed/angle) is scriptable there; the figure-matching
form is not.
**Update (ch. 4 done):** the range computations are now covered in
`Tests/ch04_motion_in_two_and_three_dimensions/03_projectile_motion.feature`
(the figure-matching form itself remains out of scope).

### 10060 Fysik (PG) 20251222 Q3 (direction of average acceleration from a vector figure)
Two-dimensional vectors and a figure-only answer set: ch. 4 material, not recoverable
from the text.

### 201705 English Exam Q3 (astronaut drop test → planet radius)
Only the free-fall part (infer local g from drop height and fall time, 1.80 m / 0.87 s)
is chapter 3 — it is covered in `05_free_fall.feature`. The planet-radius part
(g = GM/R²) belongs to ch. 13 (Gravitation) and is deliberately left for that chapter.
**Update (ch. 13 done):** the planet-radius part is now covered in
`Tests/ch13_gravitation/02_gravitation_near_earths_surface.feature`.

### 202412 - Exam Q9 (satellite in an elliptical orbit → where is Earth?)
Conceptual Kepler's-first-law question: the answer is which marked point of a drawn
ellipse the focus sits at. The data live in a figure pdftotext cannot extract, and no
computation is requested. The scriptable Kepler content (third law, areal velocity,
vis-viva) is covered by the ch. 13 tests.

## Chapter 5 (Newton's Laws of Motion) evaluation notes

### 201705 English Exam Q4 (row of boxes pulled at 30° with friction)
The maximum number of boxes hinges on the kinematic friction coefficient and
on splitting the angled pull into components; friction is ch. 6 material.
Re-routable to ch. 6 once friction coefficients are supported.

### 201705 English Exam Q5 (conical pendulum, tension 2.4 N)
The tension of a mass in uniform horizontal circular motion is centripetal-
force dynamics (OpenStax UP1 ch. 6.3), not plain Newton's second law.
Re-routable to ch. 6 together with the other circular-dynamics problems.

### 201705 English Exam Q6 (compressed spring between two masses on a table)
Conceptual multiple-choice about how momentum and kinetic energy split
between the two masses. Momentum is ch. 9 material; no numeric answer is
requested. Re-routable to ch. 9 only in spirit (it is a concept question).

### 202506 Exam Q8 (two stacked blocks pulled with 20 N)
The center-of-mass acceleration part (a = F/(m1+m2); the block-on-block
friction is internal) is covered in
`Tests/ch05_newtons_laws/02_newtons_second_law.feature`. The static/kinetic
friction coefficients in the question are ch. 6 material and are not needed
for the center-of-mass answer.

### 10062 Exam_training Q8 (skier at constant speed, air resistance)
Equilibrium along the slope is ch. 5 thinking, but the question requires the
kinetic friction coefficient and the normal force on the incline; ch. 6
material. Re-routable to ch. 6.

### 10062 Exam_training Q9 (two boxes on a rough table, hanging mass, pulley)
Requires the kinetic friction coefficient. Re-routable to ch. 6.

### Exam_training_Physics_PF_10062_2025 Q1 (electric car, F = ma with uncertainties)
Covered: the F = ma computation with quadrature uncertainty propagation is
`Tests/ch05_newtons_laws/02_newtons_second_law.feature` ("Force from mass and
acceleration with uncertainties propagated").

### 10060 Fysik (PG) 20251222 Q7 (Airbus A330 takeoff run)
Covered: the F = ma step is in `Tests/ch05_newtons_laws/
02_newtons_second_law.feature`; the combined F = ma + runway-length problem
is already covered in `Tests/ch03_motion_along_a_straight_line/
04_motion_with_constant_acceleration.feature`.

### Not relevant for scripting (ch. 5 scan)
* 10062 Exam_training Q5 and 10060 20251222 Q2: "which forces belong in the
  free-body diagram" picture choices. No computation; the answer is a set of
  labelled arrows in a figure.
* 10060 20251222 Q16 (charged ball falling in an electric field): the
  kinematic part (infer a from h and t) is ch. 3 and covered there; the
  electric-field part belongs to University Physics 2, ch. 5.
* 202506 Exam Q7 (centrifuge radius from centripetal acceleration): pure
  circular-motion kinematics — scriptable with
  `physcripts.kinematics_2d.circular` from the ch. 4 module (radius from
  centripetal acceleration and angular velocity), no new ch. 5 content.

## Chapter 7 (Work and Kinetic Energy) evaluation notes

### Covered exam problems

* 10060 Fysik (PG) 20251222 Q8 (cyclist rolling uphill with tailwind): the
  wind work follows from the change in kinetic energy and gravitational work;
  covered in `03_work_energy_theorem.feature`.
* Exam_training_Physics_PF_10060_2025 Q6 (ski jumper's thermal energy): the
  energy lost to air resistance and sliding friction follows from gravitational
  work minus the change in kinetic energy; covered in the same feature file.

### Not relevant for scripting / re-routed

* 201705 English Exam Q6 (compressed spring between two masses): a conceptual
  comparison of momentum and kinetic-energy sharing. Momentum conservation is
  ch. 9 material; the spring-force part is already covered in ch. 5.
* 202506 Exam Q11 (two blocks and a compressed spring): finding block A's speed
  requires conservation of momentum, so it is re-routed to ch. 9 rather than
  treated as a standalone ch. 7 calculation.
* 202506 Exam Q12 (fusion kinetic-energy distribution): requires momentum
  conservation and belongs to ch. 9.
* Exam_training_Physics_PF_10060_2025 Q7 (bungee-jump energy curves): a
  figure-based conceptual identification of energy curves, primarily ch. 8
  potential energy and conservation of energy, rather than a numerical ch. 7
  computation.
* The gas-work and heat questions in the exam sets belong to University
  Physics 2 thermodynamics, not to this classical-mechanics chapter.

## Chapter 9 (Linear Momentum and Collisions) evaluation notes

### Covered exam problems

* 201705 English Exam Q7 (fully inelastic collision energy ratio): the
  equivalent calculation is covered by `collisions.perfectly_inelastic` and
  `collisions.kinetic_energy` in `02_collisions.feature`.
* 202506 Exam Q11 (spring-driven blocks separating from rest): covered by
  `collisions.remaining_velocity` in the spring-driven-blocks scenario.
* 202506 Exam Q12 (fusion kinetic-energy distribution): the underlying
  two-body momentum/energy calculation is covered by
  `collisions.explosion_from_energy`; the helium/neutron mass ratio and energy
  release can be supplied directly.

### Not relevant for scripting / re-routed

* 201705 English Exam Q6 (compressed spring between two masses) is a conceptual
  multiple-choice question rather than a numerical calculation. The underlying
  equal-and-opposite momentum and kinetic-energy sharing relations are covered
  by the chapter-9 momentum and energy helpers.
* 201705 English Exam Q8 (bullet embedding in a rotating cylinder) requires
  angular momentum and rotation, so it belongs to OpenStax chapters 10–11 rather
  than this linear-momentum chapter.
* Collision questions whose numerical data exist only in an unreadable figure
  remain outside the executable tests; the general scalar/vector solvers cover
  the scriptable physics when the values are supplied.

## Chapter 10 (Fixed-Axis Rotation) evaluation notes

### Covered exam problems and OpenStax examples

* 202506 Exam Q7 (centrifuge radius from 10000 rpm and 8500g) is covered in
  `Tests/ch10_fixed_axis_rotation/03_relating_angular_and_translational.feature`.
* 201705 English Exam Q8/Q9 (compound physical pendulum): the chapter-10
  moment-of-inertia part is covered by the general `parallel_axis`, `compound`,
  and rigid-body formulas. The figure-dependent attachment geometry and the
  chapter-15 oscillation-period calculation are not new chapter-10 scenarios.
* 201705 English Exam Q11/Q12 (bullet/cylinder rotational energy and torque):
  the general rotational-energy and torque calculations are covered. The bullet
  impact itself requires chapter-11 angular momentum, and the figure-dependent
  angle reference/sign convention is not guessed.
* OpenStax Examples 10.2, 10.4, 10.6, 10.7, 10.8, 10.9, and 10.16 provide the
  bicycle-wheel, fishing-reel, propeller, centrifuge, washer, helicopter, and
  merry-go-round scenarios in the chapter-10 feature files.

### Not relevant for scripting / re-routed

* 201705 English Exam Q8–Q12 and 10060 Fysik (PG) 20251222 Q9 depend on
  figure-only geometry, force pairs, angle references, or sign conventions;
  the general formulas are tested with explicit tabulated inputs instead.
* 202412 Exam Q4 (finite-amplitude ruler period) belongs to chapter 15 and
  requires an elliptic-integral period calculation, not the small-angle
  fixed-axis formulas implemented here.
* 202412 Exam Q20 (charged block on a string) belongs to electromagnetism and
  circular dynamics; 202506 Exam Q10 has its numerical data only in a figure;
  202506 Exam Q13 (rolling bowling ball) belongs to chapter 11 rolling motion.
* Exam_Physics_(PF)_Summer_2024 Q12 (pulley curve options) is figure-dependent.
  Its energy relation is covered generally by `work_power.work_from_energy`,
  but no figure-specific curve or numerical answer is inferred.
* Angular-momentum conservation questions, including the bullet impact and
  disk-combining problems, are re-routed to OpenStax chapter 11.

## Chapter 11 (Angular Momentum) evaluation notes

### Covered exam problems and OpenStax examples

* OpenStax Examples 11.3, 11.7, 11.8, 11.9, and 11.10 provide the rolling
  energy, coupled-flywheel, gymnast-dismount, bullet/disk, and gyroscope
  scenarios in the chapter-11 feature files.
* 201705 English Exam Q8 (bullet embedding in a cylinder): the conserved
  angular-momentum and particle-speed calculations are covered by
  `momentum.speed_from_angular_momentum` and the conservation helpers. The
  later maximum-height and angular-acceleration parts also require the
  figure-dependent angle and combined energy/rotation analysis, so no
  figure-specific answer is inferred.
* 202506 Exam Q13 (bowling ball released without rotation): the signs of the
  linear and angular accelerations during horizontal sliding are covered by
  `rolling.horizontal_slipping_accelerations`. The figure-specific force
  diagram and multiple-choice statements are not reproduced.

### Not relevant for scripting / re-routed

* Questions whose numerical data exist only in an unreadable figure remain
  outside the executable tests; the general particle, rigid-body, rolling,
  and conservation formulas are tested with explicit tabulated inputs instead.
* 201705 English Exam Q9/Q12 require the figure-dependent angle and a
  combined rotational-energy/torque analysis. The individual formulas are
  available, but the complete figure-specific problem is not guessed.

## University Physics 2, Chapter 1 (Temperature and Heat) evaluation notes

### Covered exam problems

* 10060 Fysik (PG) Physics (PF) 20251222 Q10 (freezing water with a
  refrigerator): cooling plus latent heat and COP are covered by
  `phase_change.time_to_freeze`.
* 202506 Exam Q14 (boiling water on a gas stove): specific heat and heating
  time are covered by `heat.for_temperature_change` and
  `heat.time_for_temperature_change`.
* 202506 Exam Q15 (saucepan conduction): `transfer.conduction_power` covers
  the numerical data given in the question text.
* 201705 English Exam Q13 (composite copper/aluminum rod): layered conduction
  and nitrogen evaporation are covered by `transfer.composite_conduction_power`,
  `transfer.composite_conduction_heat`, and `phase_change.mass_for_phase_change`.

### Not relevant for scripting / re-routed

* 202412 Exam Q11 (temperature versus time during heating) depends on a graph
  whose numerical coordinates are not recoverable from the PDF text. The
  general specific-heat and phase-change calculations are covered with
  explicit tabulated inputs instead.
* 202506 Exam Q18 (adiabatic compression of air in a ball) belongs to the later
  ideal-gas and first-law-of-thermodynamics chapters, not to this chapter's
  heat-transfer formulas.
* Ideal-gas bag expansion, heat-engine, heat-pump, and cyclic-process questions
  in the exam sets belong to later thermodynamics chapters and are not inferred
  from the temperature-and-heat formulas.

## University Physics 2, Chapter 2 (Kinetic Theory of Gases) evaluation notes

### Covered textbook computations

* Examples 2.1–2.5, 2.7, 2.8, and 2.10 are represented by the ideal-gas,
  molecular-motion, equipartition, and Maxwell–Boltzmann scenarios. Example 2.6
  is represented by the relative-humidity scenario using its tabulated saturation
  pressures. Example 2.9 is a calorimetry calculation whose energy balance also
  uses chapter 1 phase-change heat; its general gas-heating kernel is covered by
  the equipartition scenarios.
* The scriptable end-of-chapter problems are covered through the corresponding
  general relations rather than by duplicating every numerical problem. This
  includes gas-state inference, partial pressure, characteristic speeds, and
  finite-interval speed fractions.

### Not relevant for scripting / re-routed

* Conceptual Questions 1–13 and 15–16 ask for explanations, classifications, or
  qualitative comparisons rather than a numerical result. Questions 14 and 17
  have numerical content and are covered by the general calorimetry/equipartition
  relations.
* Problem 69 requires counting squares in a figure whose data are not available
  as explicit numerical input; it is excluded unless those data are supplied.
* Problems 79 and 94 also require hydrostatic pressure from fluid mechanics.
  They are re-routed to that later chapter rather than embedding a second pressure
  model in kinetic theory.
* Qualitative subparts of otherwise numerical problems are not standalone test
  scenarios. Their computable numerical portions are covered by the general
  functions.

## University Physics 2, Chapter 9 (Current and Resistance) evaluation notes

### Covered textbook computations

* Examples 9.1–9.4 (average current, drift velocity, current density) and
  Example 9.8 (Ohm's law with temperature-dependent resistance) are represented
  by the current, drift-velocity, current-density, and Ohm's-law scenarios.
* The scriptable end-of-chapter problems are covered through the corresponding
  general relations rather than by duplicating every numerical problem. This
  includes resistance from geometry, temperature-dependent resistance,
  power dissipated by resistors, and energy consumption.

### Not relevant for scripting / re-routed

* Conceptual Questions 1–12 ask for explanations, classifications, or
  qualitative comparisons rather than a numerical result.
* Problems 21–22 (Van de Graaff generator, CRT electron beam) require relativistic
  kinetic energy and particle-beam physics beyond this chapter's scope; the
  current-from-charge-rate relation is covered generally.
* Problems 24–27 (time-dependent current from charge functions) require
  differentiation of supplied functions. The instantaneous-current concept
  ($I = dQ/dt$) is not implemented as a separate solver; the average-current
  relation covers the scriptable core.
* Problems 30–32 (proton beam, radial current-density profiles) require
  vector calculus or integration over non-uniform current distributions.
  The uniform current-density relation $J = I/A$ is covered.
* Problems 53–54 (estimating resistance from tabulated V–I data) require
  linear regression or graph analysis. The Ohm's-law solver covers the
  underlying $V = IR$ relation with explicit values.
* Problem 61 (transmission-line power loss) requires series-circuit analysis
  with multiple resistances, which belongs to chapter 10 (Direct-Current
  Circuits).
* Problems 63–68 (superconductors, thermistors, wire drawing) involve
  qualitative reasoning or chapter 9.6 material (superconductivity) that is
  not a numerical computation.
* The exam PDFs in `InputProblems/ProblemSets/` are image-based (no text
  layer); no exam problems could be extracted for this chapter. Textbook
  examples and end-of-chapter problems were used instead.

## University Physics 2, Chapter 13 (Electromagnetic Induction) evaluation notes

Scope: sections 13.1–13.4 (Faraday's Law, Lenz's Law, Motional Emf, Induced
Electric Fields).

### Covered textbook computations

* Examples 13.1–13.8 are represented by the Faraday's-law, motional-emf, and
  induced-electric-field scenarios. Example 13.1 (square coil) covers
  `emf_from_field_rate` and `current_from_emf`. Example 13.2 (circular coil
  with exponentially decaying field) is covered by the general flux-change
  relations. Example 13.3 (solenoid with small coil) uses the same
  `emf_from_field_rate` kernel. Example 13.4 (tethered satellite) covers
  `rod_emf`. Examples 13.5–13.6 (rotating rod and rotating coil) cover
  `rotating_rod_emf` and `rotating_coil_peak_emf`/`rotating_coil_emf`.
  Examples 13.7–13.8 (induced electric field in a coil and in a solenoid)
  cover `induced_field_from_flux_rate` and the solenoid inside/outside
  formulas.
* Check Your Understanding 13.1 (field rate for heating power) is covered by
  `field_rate_for_power`. Check Your Understanding 13.5 (rod potential
  difference) is covered by `rod_emf`.
* End-of-chapter problems 24, 33, 37, 43, 47, and 54 are represented through
  the corresponding general relations.

### Not relevant for scripting / re-routed

* Lenz's-law conceptual questions (directions of induced current, problem
  36 and conceptual questions 11–15, 18–20, 23) ask for direction/polarity
  determinations using the right-hand rule. Only magnitudes are computed;
  direction is not returned.
* Problems 25–32, 34–35, 38–42, 44–46, 48–53 require figure-dependent
  geometry (coil orientations, rail configurations, field region boundaries)
  or multi-step circuit analysis with wire resistance. The general scalar
  relations are tested with explicit tabulated inputs instead.
* Problem 26 (square loop with copper wire) requires computing the wire
  resistance from resistivity and geometry before applying Ohm's law; the
  resistance step belongs to chapter 9 (Current and Resistance).
* Problem 32 (charge moved during field change) requires integrating current
  over time: $q = \int I\,dt = \Delta\Phi/R$. The charge-from-flux-change
  relation is a simple extension but was not separately implemented.
* Sections 13.5–13.7 (Eddy Currents, Electric Generators and Back Emf,
  Applications) are outside the curriculum scope (13.1–13.4). Generator
  peak-emf relations are covered by `rotating_coil_peak_emf` as a
  motional-emf application.
