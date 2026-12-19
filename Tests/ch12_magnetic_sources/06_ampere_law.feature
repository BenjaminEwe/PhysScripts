# OpenStax University Physics vol. 2, ch. 12.6–12.7 — Ampère's Law: Solenoid and Toroid

Feature: Magnetic field inside a solenoid and toroid
  A long solenoid with n = N/L turns per unit length produces B = μ₀nI inside.
  A toroid with N total windings produces B = μ₀NI/(2πr) at distance r from center.

  Scenario: Field inside a solenoid from turns per unit length
    Given current = 2.0 A
    And turns_per_length = 1000 1/m
    When the solenoid field is computed
    Then the magnetic field is approximately 2.51e-3 T

  Scenario: Field inside a solenoid from total turns and length
    Given current = 2.0 A
    And turns = 1000
    And length = 1.0 m
    When the solenoid field from total turns is computed
    Then the magnetic field is approximately 2.51e-3 T

  Scenario: Current in a solenoid from field
    Given field = 2.51e-3 T
    And turns_per_length = 1000 1/m
    When the solenoid current from field is computed
    Then the solenoid current is approximately 2.0 A

  Scenario: Field inside a toroid
    Given current = 2.0 A
    And turns = 500
    And radius = 0.10 m
    When the toroid field is computed
    Then the magnetic field is approximately 2.0e-3 T

  Scenario: Current in a toroid from field
    Given field = 2.0e-3 T
    And turns = 500
    And radius = 0.10 m
    When the toroid current from field is computed
    Then the toroid current is approximately 2.0 A

  Scenario: Zero current produces zero solenoid field
    Given current = 0 A
    And turns_per_length = 1000 1/m
    When the solenoid field is computed
    Then the magnetic field is approximately 0 T

  Scenario: Fail hard on negative turns per length
    Given current = 2.0 A
    And turns_per_length = -1000 1/m
    When the solenoid field is computed
    Then an error is raised because the turns per length must be positive

  Scenario: Fail hard on zero toroid radius
    Given current = 2.0 A
    And turns = 500
    And radius = 0 m
    When the toroid field is computed
    Then an error is raised because the radius must be positive
