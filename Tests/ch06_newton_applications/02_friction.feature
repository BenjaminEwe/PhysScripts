# OpenStax University Physics vol. 1, ch. 6.2 — Friction
#
# Includes the static/kinetic distinction from the accelerating-truck example
# and the incline calculation from the snowboarding example.

Feature: Static and kinetic friction
  Kinetic friction has magnitude mu_k*N. Static friction supplies only the
  force needed for equilibrium, up to mu_s*N; beyond that maximum the
  surfaces slip and kinetic friction applies.

  Scenario: Kinetic friction on a horizontal surface
    Given normal_force = 100.0 N
    And coefficient = 0.4
    When the kinetic friction force is computed
    Then the kinetic friction force is approximately 40.0 N

  Scenario: Maximum static friction
    Given normal_force = 100.0 N
    And coefficient = 0.5
    When the maximum static friction is computed
    Then the maximum static friction is approximately 50.0 N

  Scenario: Static friction balances a smaller applied force
    Given required_force = 40.0 N
    And normal_force = 100.0 N
    And coefficient = 0.5
    When the static friction force is computed
    Then the static friction force is approximately 40.0 N

  Scenario: Static friction cannot balance an excessive force
    Given required_force = 60.0 N
    And normal_force = 100.0 N
    And coefficient = 0.5
    When the static friction force is computed
    Then an error is raised

  Scenario: A crate transitions from static to kinetic friction
    Given required_force = 60.0 N
    And normal_force = 100.0 N
    And static_coefficient = 0.5
    And kinetic_coefficient = 0.4
    When the friction response is computed
    Then the friction regime is kinetic
    And the friction force is approximately 40.0 N
    And the surfaces slip

  Scenario: Static friction can prevent slipping
    Given required_force = 40.0 N
    And normal_force = 100.0 N
    And static_coefficient = 0.5
    And kinetic_coefficient = 0.4
    When the friction response is computed
    Then the friction regime is static
    And the friction force is approximately 40.0 N
    And the surfaces do not slip

  Scenario: Snowboarder accelerating down an incline
    Given mass = 50.0 kg
    And angle = 13.0 degree
    And coefficient = 0.1
    When the incline acceleration with friction is computed
    Then the incline acceleration with friction is approximately 1.250913 m/s**2

  Scenario: A negative friction coefficient is rejected
    Given normal_force = 100.0 N
    And coefficient = -0.1
    When the kinetic friction force is computed
    Then an error is raised
