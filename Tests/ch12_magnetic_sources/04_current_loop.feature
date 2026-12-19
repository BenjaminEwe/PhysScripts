# OpenStax University Physics vol. 2, ch. 12.4 — Magnetic Field of a Current Loop

Feature: Magnetic field of a current loop
  A circular loop of N turns and radius R carrying current I produces:
  at the center B = μ₀NI/(2R), and on the axis at distance x:
  B = μ₀NIR²/(2(R²+x²)^(3/2)).

  Scenario: Field at the center of a single loop
    Given current = 2.0 A
    And radius = 0.10 m
    And turns = 1
    When the magnetic field at the loop center is computed
    Then the magnetic field is approximately 1.26e-5 T

  Scenario: Field at the center of a multi-turn loop
    Given current = 2.0 A
    And radius = 0.10 m
    And turns = 10
    When the magnetic field at the loop center is computed
    Then the magnetic field is approximately 1.26e-4 T

  Scenario: Field on the axis of a loop at the center (x = 0)
    Given current = 2.0 A
    And radius = 0.10 m
    And distance = 0 m
    And turns = 1
    When the magnetic field on the loop axis is computed
    Then the magnetic field is approximately 1.26e-5 T

  Scenario: Field on the axis of a loop at distance x
    Given current = 2.0 A
    And radius = 0.10 m
    And distance = 0.10 m
    And turns = 1
    When the magnetic field on the loop axis is computed
    Then the magnetic field is approximately 4.44e-6 T

  Scenario: Current from center field and radius
    Given field = 1.26e-5 T
    And radius = 0.10 m
    And turns = 1
    When the loop current from center field is computed
    Then the loop current is approximately 2.0 A

  Scenario: Radius from center field and current
    Given field = 1.26e-5 T
    And current = 2.0 A
    And turns = 1
    When the loop radius from center field is computed
    Then the loop radius is approximately 0.10 m

  Scenario: Zero current produces zero field at center
    Given current = 0 A
    And radius = 0.10 m
    And turns = 1
    When the magnetic field at the loop center is computed
    Then the magnetic field is approximately 0 T

  Scenario: Fail hard on negative radius
    Given current = 2.0 A
    And radius = -0.10 m
    And turns = 1
    When the magnetic field at the loop center is computed
    Then an error is raised because the radius must be positive
