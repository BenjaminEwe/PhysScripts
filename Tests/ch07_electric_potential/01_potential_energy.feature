# OpenStax University Physics vol. 2, ch. 7.1 — Electric Potential Energy

Feature: Electric potential energy of point charges
  The electric potential energy of two point charges is
  U = k q1 q2 / r, with k = 8.988e9 N·m^2/C^2.
  The potential energy of a system of N charges is
  U = (1/2) k Σᵢ Σⱼ qᵢ qⱼ / rᵢⱼ (sum over all pairs, factor 1/2 avoids double-counting).

  Scenario: Potential energy of two point charges
    Given q1 = 2.0e-6 C
    And q2 = 3.0e-6 C
    And r = 0.5 m
    When the electric potential energy of the two charges is computed
    Then the electric potential energy is approximately 0.108 J

  Scenario: Potential energy of opposite charges is negative
    Given q1 = 1.0e-6 C
    And q2 = -2.0e-6 C
    And r = 0.3 m
    When the electric potential energy of the two charges is computed
    Then the electric potential energy is approximately -0.0599 J

  Scenario: Potential energy change between two separations
    Given q1 = 5.0e-6 C
    And q2 = 5.0e-6 C
    And r_initial = 0.10 m
    And r_final = 0.15 m
    When the change in potential energy is computed
    Then the electric potential energy change is approximately -0.749 J

  Scenario: Potential energy of four charges at square vertices (Example 7.3)
    Given q1 = 1.0e-6 C
    And q2 = 1.0e-6 C
    And q3 = 1.0e-6 C
    And q4 = 1.0e-6 C
    And side = 0.01 m
    When the total potential energy of four charges at square vertices is computed
    Then the electric potential energy is approximately 4.87 J

  Scenario: Work done by electric field equals negative change in potential energy
    Given q1 = 5.0e-6 C
    And q2 = 5.0e-6 C
    And r_initial = 0.10 m
    And r_final = 0.15 m
    When the work done by the electric field is computed
    Then the work by the field is approximately 0.749 J

  Scenario: Fail hard on nonpositive separation
    Given q1 = 1.0e-6 C
    And q2 = 2.0e-6 C
    And r = 0 m
    When the electric potential energy of the two charges is computed
    Then an error is raised because the separation must be positive
