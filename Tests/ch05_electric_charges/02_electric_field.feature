# OpenStax University Physics vol. 2, ch. 5.4 — Electric Field

Feature: Electric field from point charges
  The electric field at distance r from a point charge q has magnitude
  E = k |q| / r^2.  The net field from multiple charges follows the
  superposition principle.

  Scenario: Electric field from a point charge
    Given q = 5.0e-6 C
    And r = 0.3 m
    When the electric field magnitude is computed
    Then the electric field is approximately 4.99e5 N/C

  Scenario: Electric field from an electron at atomic scale
    Given q = -1.602e-19 C
    And r = 5.29e-11 m
    When the electric field magnitude is computed
    Then the electric field is approximately 5.14e11 N/C

  Scenario: Net field from two equal positive charges at the midpoint
    Given q1 = 2.0e-6 C
    And q2 = 2.0e-6 C
    And r1 = 0.5 m
    And r2 = 0.5 m
    When the net electric field at the midpoint is computed
    Then the net electric field is approximately 0 N/C

  Scenario: Net field from two charges at an off-center point
    Given q1 = 3.0e-6 C
    And q2 = -3.0e-6 C
    And r1 = 0.2 m
    And r2 = 0.2 m
    When the net electric field magnitude is computed
    Then the net electric field is approximately 1.35e6 N/C

  Scenario: Distance at which the field reaches a target value
    Given q = 1.0e-6 C
    And E = 100 N/C
    When the distance from the charge is computed
    Then the distance is approximately 9.48 m

  Scenario: Charge producing a given field at a given distance
    Given r = 0.5 m
    And E = 200 N/C
    When the charge magnitude is computed
    Then the charge is approximately 5.56e-6 C

  Scenario: Fail hard on a nonpositive distance
    Given q = 1.0e-6 C
    And r = 0 m
    When the electric field magnitude is computed
    Then an error is raised because the distance must be positive
