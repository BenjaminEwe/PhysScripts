# OpenStax University Physics vol. 2, ch. 11.5 — Force and Torque on a Current Loop

Feature: Torque on a current loop in a magnetic field
  A planar loop of N turns, area A, carrying current I in a magnetic field B
  experiences a maximum torque τ = N I A B when the loop plane is parallel
  to the field. The magnetic moment is μ = N I A.

  Scenario: Magnetic moment of a single loop
    Given turns = 1
    And current = 2.0 A
    And area = 0.010 m^2
    When the magnetic moment of the current loop is computed
    Then the magnetic moment is approximately 0.020 A*m^2

  Scenario: Magnetic moment of a multi-turn coil
    Given turns = 50
    And current = 0.10 A
    And area = 0.0050 m^2
    When the magnetic moment of the current loop is computed
    Then the magnetic moment is approximately 0.025 A*m^2

  Scenario: Maximum torque on a current loop
    Given turns = 10
    And current = 2.0 A
    And area = 0.010 m^2
    And field = 0.50 T
    When the torque on the current loop is computed
    Then the torque on the loop is approximately 0.10 N*m

  Scenario: Torque from magnetic moment and field
    Given moment = 0.020 A*m^2
    And field = 0.50 T
    When the torque from the magnetic moment is computed
    Then the torque on the loop is approximately 0.010 N*m

  Scenario: Area from torque, turns, current, and field
    Given turns = 10
    And current = 2.0 A
    And field = 0.50 T
    And torque = 0.10 N*m
    When the area of the current loop is computed
    Then the loop area is approximately 0.010 m^2

  Scenario: Fail hard on zero turns
    Given turns = 0
    And current = 2.0 A
    And area = 0.010 m^2
    When the magnetic moment of the current loop is computed
    Then an error is raised because the turns must be positive
