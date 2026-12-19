# OpenStax University Physics vol. 2, ch. 12.2 — Magnetic Field Due to a Thin Straight Wire

Feature: Magnetic field due to a long straight current-carrying wire
  A long straight wire carrying current I produces a magnetic field at distance
  R of magnitude B = μ₀I/(2πR).

  Scenario: Field at a distance from a straight wire
    Given current = 5.0 A
    And distance = 0.10 m
    When the magnetic field from the straight wire is computed
    Then the magnetic field is approximately 1.0e-5 T

  Scenario: Current from field and distance
    Given field = 1.0e-5 T
    And distance = 0.10 m
    When the current in the straight wire is computed
    Then the wire current is approximately 5.0 A

  Scenario: Distance from field and current
    Given field = 1.0e-5 T
    And current = 5.0 A
    When the distance from the straight wire is computed
    Then the wire distance is approximately 0.10 m

  Scenario: Zero current produces zero field
    Given current = 0 A
    And distance = 0.10 m
    When the magnetic field from the straight wire is computed
    Then the magnetic field is approximately 0 T

  Scenario: Fail hard on negative distance
    Given current = 5.0 A
    And distance = -0.10 m
    When the magnetic field from the straight wire is computed
    Then an error is raised because the distance must be positive

  Scenario: Fail hard on zero distance
    Given current = 5.0 A
    And distance = 0 m
    When the magnetic field from the straight wire is computed
    Then an error is raised because the distance must be positive
