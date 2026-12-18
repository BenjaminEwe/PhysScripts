# OpenStax University Physics vol. 1, ch. 9.5–9.6 — Multiple dimensions and center of mass

Feature: Two-dimensional collisions and center of mass
  Momentum conservation applies independently to each vector component. The
  center of mass is the mass-weighted average position, velocity, and
  acceleration of a system.

  Scenario: Vector momentum of a particle
    Given mass = 2.0 kg
    And velocity = (3.0 m/s, 4.0 m/s)
    When the linear momentum is computed
    Then the x component is 6.0 kg*m/s
    And the y component is 8.0 kg*m/s
    And the magnitude is 10.0 kg*m/s

  Scenario: Two-dimensional perfectly inelastic collision
    Given masses = [2.0 kg, 3.0 kg]
    And the initial velocity vectors (3.0 m/s, 0.0 m/s), (0.0 m/s, 2.0 m/s)
    When the perfectly inelastic collision is solved
    Then the common final velocity x component is 1.2 m/s
    And the common final velocity y component is 1.2 m/s
    And the magnitude is approximately 1.697056 m/s
    And the direction is approximately 45.0 degree

  Scenario: Center of mass of particles on a line
    Given masses = [1.0 kg, 3.0 kg]
    And positions = [0.0 m, 4.0 m]
    When the center of mass position is computed
    Then the center of mass position is 3.0 m

  Scenario: Center of mass of particles in two dimensions
    Given masses = [1.0 kg, 3.0 kg]
    And the position vectors (0.0 m, 0.0 m), (4.0 m, 0.0 m)
    When the center of mass position is computed
    Then the center of mass position x component is 3.0 m
    And the center of mass position y component is 0.0 m

  Scenario: Velocity of the center of mass
    Given masses = [1.0 kg, 3.0 kg]
    And velocities = [0.0 m/s, 4.0 m/s]
    When the center of mass velocity is computed
    Then the center of mass velocity is 3.0 m/s

  Scenario: Acceleration of the center of mass
    Given net_force = (10.0 N, 20.0 N)
    And masses = [1.0 kg, 3.0 kg]
    When the center of mass acceleration is computed
    Then the center of mass acceleration x component is 2.5 m/s**2
    And the center of mass acceleration y component is 5.0 m/s**2

  Scenario: Center of mass of a uniform thin rod
    Given density = 2.0 kg/m
    And initial_position = 0.0 m
    And final_position = 4.0 m
    When the continuous center of mass position is computed
    Then the continuous center of mass position is 2.0 m

  Scenario: Mismatched vector dimensions are rejected
    Given mass = 2.0 kg
    And velocity = (3.0 m/s, 4.0 m/s, 1.0 m/s, 2.0 m/s)
    When the linear momentum is computed
    Then an error is raised
