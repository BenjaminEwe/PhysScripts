# OpenStax University Physics vol. 2, ch. 13.4 — Induced Electric Fields

Feature: Induced electric fields
  A changing magnetic flux induces a nonconservative electric field:
  ∮E·dl = -dΦ/dt. For a circular path of radius r with cylindrical symmetry:
  E = |dΦ/dt| / (2πr). For a long solenoid of radius R with n turns/m and
  current changing at dI/dt: inside (r < R) E = (r/2)·μ₀·n·|dI/dt|,
  outside (r > R) E = (R²/2r)·μ₀·n·|dI/dt|.

  Scenario: Induced electric field from a changing flux (circular symmetry)
    Given radius = 0.10 m
    And flux_rate = 0.001 Wb/s
    When the induced electric field from the flux rate is computed
    Then the induced electric field is approximately 0.00159 volt/meter

  Scenario: Induced electric field in a coil (Problem 47)
    Given radius = 0.075 m
    And flux_rate = 0.08835729338221293 Wb/s
    When the induced electric field from the flux rate is computed
    Then the induced electric field is approximately 0.1875 volt/meter

  Scenario: Induced electric field inside a solenoid (Example 13.8)
    Given radius = 0.02 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 2 A/s
    When the induced electric field inside the solenoid is computed
    Then the induced electric field is approximately 5.03e-5 volt/meter

  Scenario: Induced electric field outside a solenoid (Problem 54)
    Given radius = 0.04 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 2 A/s
    When the induced electric field outside the solenoid is computed
    Then the induced electric field is approximately 5.65e-5 volt/meter

  Scenario: Induced field scales linearly with radius inside a solenoid
    Given radius = 0.01 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 2 A/s
    When the induced electric field inside the solenoid is computed
    Then the induced electric field is approximately 2.51e-5 volt/meter

  Scenario: Zero current rate produces zero induced field
    Given radius = 0.02 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 0 A/s
    When the induced electric field inside the solenoid is computed
    Then the induced electric field is approximately 0 volt/meter

  Scenario: Fail hard when inside radius exceeds solenoid radius
    Given radius = 0.05 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 2 A/s
    When the induced electric field inside the solenoid is computed
    Then an error is raised because the radius must be less than the solenoid radius

  Scenario: Fail hard when outside radius is within solenoid radius
    Given radius = 0.02 m
    And solenoid_radius = 0.03 m
    And turns_per_length = 2000 1/m
    And current_rate = 2 A/s
    When the induced electric field outside the solenoid is computed
    Then an error is raised because the radius must be greater than the solenoid radius

  Scenario: Fail hard on zero radius
    Given radius = 0 m
    And flux_rate = 0.001 Wb/s
    When the induced electric field from the flux rate is computed
    Then an error is raised because the radius must be positive
