# Tests

Gherkin-style behaviour specifications for PhysScripts. These are executable-in-spirit
specs: each scenario describes inputs (with units), expected behaviour, and error
handling for one piece of functionality from the OpenStax University Physics curriculum
(`InputProblems/Curriculum.md`).

The implementation phase picks these up together with the corresponding GitHub issue
(one issue per chapter feature set). Until pytest/pytest-bdd can be installed
(see `AgentNotes.md`: `python3-pip`/`python3-venv` are missing and need sudo), these
`.feature` files serve as the specification of record.

## Layout

One directory per book/chapter, one `.feature` file per OpenStax section:

```
Tests/
  ch03_motion_along_a_straight_line/       (OpenStax University Physics vol. 1, ch. 3)
    01_position_displacement_average_velocity.feature
    02_instantaneous_velocity_and_speed.feature
    03_acceleration.feature
    04_motion_with_constant_acceleration.feature
    05_free_fall.feature
    06_velocity_displacement_from_acceleration.feature
```

## Conventions used across all chapter tests

* **Units everywhere.** Inputs and results carry units; common units (km/h, cm, min, t,
  kN, …) must be accepted and converted. (Pint or equivalent.)
* **Fail hard.** Invalid, insufficient or mutually inconsistent input raises a clear
  error instead of guessing (see `Implementation.md`).
* **Multiple answers.** When the physics genuinely yields several answers (e.g. a
  quadratic in time), a list of answers is returned; a "physical only" mode picks the
  meaningful root(s).
* **Comments cite sources.** Each scenario that is borrowed from an exam in
  `InputProblems/ProblemSets/` names the exam and question at the top of the file or
  above the scenario. Figures that could not be extracted from the exam PDFs are
  reconstructed from the question text as explicit tabulated data.
