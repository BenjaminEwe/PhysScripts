# OpenStax University Physics vol. 1, ch. 9.1–9.2 — Momentum and impulse

Feature: Linear momentum and impulse
  Momentum is mass times velocity. Impulse is the integral of force over time,
  and equals the change in momentum. Signed one-dimensional velocities show
  direction; vector velocities conserve each component independently.

  Scenario: Momentum of a moving cart
    Given mass = 675.0 g
    And velocity = 0.75 m/s
    When the linear momentum is computed
    Then the linear momentum is 0.50625 kg*m/s

  Scenario: Total momentum of two carts
    Given masses = [675.0 g, 500.0 g]
    And velocities = [0.75 m/s, 1.33 m/s]
    When the total linear momentum is computed
    Then the total linear momentum is approximately 1.17125 kg*m/s

  Scenario: Momentum change when a ball rebounds
    Given mass = 0.25 kg
    And initial_velocity = -2.0 m/s
    And final_velocity = 2.0 m/s
    When the momentum change is computed
    Then the momentum change is 1.0 kg*m/s

  Scenario: Impulse from a constant force
    Given force = 200.0 N
    And elapsed_time = 0.05 s
    When the constant impulse is computed
    Then the impulse is 10.0 N*s

  Scenario: Impulse from a time-dependent force
    Given force(t) = 2.0*t N
    And initial_time = 0.0 s
    And final_time = 3.0 s
    When the variable impulse is computed
    Then the impulse is approximately 9.0 N*s

  Scenario: Impulse equals the momentum change
    Given initial_momentum = 2.0 kg*m/s
    And final_momentum = 5.0 kg*m/s
    When the impulse from the momentum change is computed
    Then the impulse is 3.0 N*s

  Scenario: Average force from impulse
    Given impulse = 10.0 N*s
    And elapsed_time = 0.05 s
    When the average force from impulse is computed
    Then the average force is 200.0 N

  Scenario: Average force during a ball rebound
    Given mass = 0.057 kg
    And initial_velocity = 15.0 m/s
    And final_velocity = -15.0 m/s
    And elapsed_time = 0.01 s
    When the average force from the momentum change is computed
    Then the average force is approximately -171.0 N

  Scenario: A negative mass is rejected
    Given mass = -1.0 kg
    And velocity = 2.0 m/s
    When the linear momentum is computed
    Then an error is raised
