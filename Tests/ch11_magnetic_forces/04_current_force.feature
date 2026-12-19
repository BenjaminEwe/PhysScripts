# OpenStax University Physics vol. 2, ch. 11.4 — Magnetic Force on a Current-Carrying Conductor

Feature: Magnetic force on a current-carrying wire
  A straight wire of length L carrying current I in a magnetic field B
  experiences a force F = I L B when the wire is perpendicular to the field.

  Scenario: Force on a straight wire in a magnetic field
    Given current = 5.0 A
    And length = 0.20 m
    And field = 0.50 T
    When the force on the current-carrying wire is computed
    Then the magnetic force on the wire is approximately 0.50 N

  Scenario: Current from force, length, and field
    Given force = 0.50 N
    And length = 0.20 m
    And field = 0.50 T
    When the current in the wire is computed
    Then the wire current is approximately 5.0 A

  Scenario: Length from force, current, and field
    Given force = 0.50 N
    And current = 5.0 A
    And field = 0.50 T
    When the length of the wire is computed
    Then the wire length is approximately 0.20 m

  Scenario: Field from force on a current-carrying wire
    Given force = 0.50 N
    And current = 5.0 A
    And length = 0.20 m
    When the magnetic field from the wire force is computed
    Then the magnetic field is approximately 0.50 T

  Scenario: Zero current produces zero force
    Given current = 0 A
    And length = 0.20 m
    And field = 0.50 T
    When the force on the current-carrying wire is computed
    Then the magnetic force on the wire is approximately 0 N

  Scenario: Fail hard on negative length
    Given current = 5.0 A
    And length = -0.20 m
    And field = 0.50 T
    When the force on the current-carrying wire is computed
    Then an error is raised because the length must be positive
