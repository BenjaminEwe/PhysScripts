# OpenStax University Physics vol. 1, ch. 10.6 — Torque

Feature: Torque
  The scalar torque magnitude is r*F*sin(theta). Three-dimensional torque is
  the cross product r x F, and net torque is the signed sum of contributions.

  Scenario: Perpendicular force on a lever
    Given lever_arm = 0.25 m
    And force = 10.0 N
    And angle = 90 degree
    When the torque magnitude is computed
    Then the torque magnitude is 2.50 N*m

  Scenario: Oblique force on a lever
    Given lever_arm = 0.40 m
    And force = 50.0 N
    And angle = 30 degree
    When the torque magnitude is computed
    Then the torque magnitude is 10.0 N*m

  Scenario: Vector torque
    Given position = (0.30 m, 0.40 m, 0 m)
    And force = (0 N, 10.0 N, 0 N)
    When the vector torque is computed
    Then the x component is 0 N*m
    And the y component is 0 N*m
    And the z component is 3.0 N*m

  Scenario: Net torque
    Given torques = [1.0 N*m, -2.0 N*m, 4.0 N*m]
    When the net torque is computed
    Then the net torque is 3.0 N*m

  Scenario: Fail hard on incompatible vector dimensions
    Given position = (1.0 m, 2.0 m)
    And force = (1.0 N, 2.0 N, 3.0 N)
    When the vector torque is computed
    Then an error is raised because the vector dimensions differ
