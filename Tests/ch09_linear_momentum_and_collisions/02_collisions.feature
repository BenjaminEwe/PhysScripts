# OpenStax University Physics vol. 1, ch. 9.3–9.4 — Conservation and types of collisions

Feature: Conservation of momentum and collisions
  A closed system conserves total momentum. Perfectly inelastic objects move
  together after collision, while a one-dimensional elastic collision also
  conserves kinetic energy.

  Scenario: Carts sticking together
    Given masses = [2.0 kg, 3.0 kg]
    And initial_velocities = [3.0 m/s, -1.0 m/s]
    When the perfectly inelastic collision is solved
    Then the common final velocity is 0.6 m/s
    And the kinetic energy loss is 9.6 J

  Scenario: Kinetic energy change of a system
    Given masses = [2.0 kg, 3.0 kg]
    And initial_velocities = [3.0 m/s, -1.0 m/s]
    And final_velocities = [0.6 m/s, 0.6 m/s]
    When the kinetic energy change is computed
    Then the kinetic energy change is -9.6 J

  Scenario: Spring-driven blocks separate from rest
    Given masses = [2.0 kg, 6.0 kg]
    And initial_velocities = [0.0 m/s, 0.0 m/s]
    And final_masses = [2.0 kg, 6.0 kg]
    And final_velocities = [unknown, 1.0 m/s]
    When the unknown final velocity is computed
    Then the unknown final velocity is -3.0 m/s

  Scenario: Perfectly inelastic collision energy ratio
    Given masses = [1.0 kg, 4.0 kg]
    And initial_velocities = [1.0 m/s, -1.0 m/s]
    When the perfectly inelastic collision is solved
    Then the common final velocity is -0.6 m/s
    And the kinetic energy loss is 1.6 J

  Scenario: Elastic collision of unequal masses
    Given mass1 = 1.0 kg
    And mass2 = 3.0 kg
    And initial_velocity1 = 2.0 m/s
    And initial_velocity2 = 0.0 m/s
    When the elastic one-dimensional collision is solved
    Then the first final velocity is -1.0 m/s
    And the second final velocity is 1.0 m/s

  Scenario: Equal masses exchange velocities in an elastic collision
    Given mass1 = 2.0 kg
    And mass2 = 2.0 kg
    And initial_velocity1 = 4.0 m/s
    And initial_velocity2 = -1.0 m/s
    When the elastic one-dimensional collision is solved
    Then the first final velocity is -1.0 m/s
    And the second final velocity is 4.0 m/s

  Scenario: Two-body explosion with a known energy release
    Given masses = [4.0 kg, 1.0 kg]
    And total_kinetic_energy = 10.0 J
    When the two-body explosion is solved
    Then the first final velocity is -1.0 m/s
    And the second final velocity is 4.0 m/s
    And the first kinetic energy is 2.0 J
    And the second kinetic energy is 8.0 J

  Scenario: Unknown fragment velocity in a one-dimensional explosion
    Given masses = [1.0 kg, 2.0 kg, 2.0 kg]
    And initial_velocities = [0.0 m/s, 0.0 m/s, 0.0 m/s]
    And final_masses = [1.0 kg, 2.0 kg, 2.0 kg]
    And final_velocities = [3.0 m/s, -2.0 m/s, unknown]
    When the unknown final velocity is computed
    Then the unknown final velocity is 0.5 m/s

  Scenario: A negative mass is not a physical collision input
    Given mass1 = -1.0 kg
    And mass2 = 3.0 kg
    And initial_velocity1 = 2.0 m/s
    And initial_velocity2 = 0.0 m/s
    When the elastic one-dimensional collision is solved
    Then an error is raised
