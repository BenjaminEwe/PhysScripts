# OpenStax University Physics vol. 2, ch. 5.3 — Coulomb's Law

Feature: Coulomb's law for point charges
  The electrostatic force between two point charges is
  F = k |q1 q2| / r^2, with k = 8.988e9 N·m^2/C^2.
  Functions return magnitudes; r is the separation of the charges.

  Scenario: Force between two point charges
    Given q1 = 2.0e-6 C
    And q2 = 3.0e-6 C
    And r = 0.5 m
    When the Coulomb force between the two charges is computed
    Then the Coulomb force is approximately 0.216 N

  Scenario: Force between an electron and a proton
    Given q1 = -1.602e-19 C
    And q2 = 1.602e-19 C
    And r = 5.29e-11 m
    When the Coulomb force between the two charges is computed
    Then the Coulomb force is approximately 8.24e-8 N

  Scenario: Separation that produces a given force (inverse problem)
    Given q1 = 1.0e-6 C
    And q2 = 2.0e-6 C
    And F = 0.5 N
    When the separation of the two charges is computed
    Then the separation is approximately 0.190 m

  Scenario: Charge magnitude from force and separation
    Given q1 = 3.0e-6 C
    And r = 0.4 m
    And F = 0.5 N
    When the other charge magnitude is computed
    Then the other charge is approximately 2.78e-6 C

  Scenario: Force between two microcoulomb charges at 1 cm
    Given q1 = 1.0e-6 C
    And q2 = 1.0e-6 C
    And r = 0.01 m
    When the Coulomb force between the two charges is computed
    Then the Coulomb force is approximately 89.9 N

  Scenario: Fail hard on a nonpositive separation
    Given q1 = 1.0e-6 C
    And q2 = 2.0e-6 C
    And r = 0 m
    When the Coulomb force between the two charges is computed
    Then an error is raised because the separation must be positive

  Scenario: Zero charge produces zero force
    Given q1 = 0 C
    And q2 = 5.0e-6 C
    And r = 1.0 m
    When the Coulomb force between the two charges is computed
    Then the Coulomb force is approximately 0 N
