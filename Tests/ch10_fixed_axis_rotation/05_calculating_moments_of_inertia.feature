# OpenStax University Physics vol. 1, ch. 10.5 — Calculating Moments of Inertia

Feature: Calculating moments of inertia
  Standard rigid-body formulas and the parallel-axis theorem give moments of
  inertia about new axes; compound bodies add their individual contributions.

  Scenario: Uniform rod about its center
    Given mass = 2.0 kg
    And length = 0.5 m
    When the rod center moment of inertia is computed
    Then the moment of inertia is approximately 0.041667 kg*m^2

  Scenario: Uniform rod about one end
    Given mass = 2.0 kg
    And length = 0.5 m
    When the rod end moment of inertia is computed
    Then the moment of inertia is approximately 0.166667 kg*m^2

  Scenario: Solid and hollow cylinders
    Given mass = 500 kg
    And radius = 0.25 m
    When the solid cylinder moment of inertia is computed
    Then the moment of inertia is 15.625 kg*m^2

  Scenario: Hollow cylinder moment of inertia
    Given mass = 10.0 kg
    And inner_radius = 0.10 m
    And outer_radius = 0.20 m
    When the hollow cylinder moment of inertia is computed
    Then the moment of inertia is 0.250 kg*m^2

  Scenario: Solid and hollow spheres
    Given mass = 1.0 kg
    And radius = 0.20 m
    When the solid sphere moment of inertia is computed
    Then the moment of inertia is 0.0160 kg*m^2

  Scenario: Hollow sphere moment of inertia
    Given mass = 1.0 kg
    And radius = 0.20 m
    When the hollow sphere moment of inertia is computed
    Then the moment of inertia is approximately 0.026667 kg*m^2

  Scenario: Parallel-axis theorem
    Given moment_of_inertia = 0.0160 kg*m^2
    And mass = 1.0 kg
    And distance = 0.30 m
    When the shifted moment of inertia is computed
    Then the moment of inertia is 0.1060 kg*m^2

  Scenario: Compound rod and sphere (OpenStax Example 10.12 style)
    Given moments_of_inertia = [0.16666666666666666 kg*m^2, 0.1060 kg*m^2]
    When the compound moment of inertia is computed
    Then the moment of inertia is approximately 0.272667 kg*m^2
