# OpenStax University Physics vol. 1, ch. 3.6 — Finding Velocity and Displacement from Acceleration
# Exam sources: 10060 Fysik (PG) 20251222 Q2 (piecewise constant acceleration),
#               Exam_Physics_(PF)_Summer_2024 Q3 / Exam_training_Physics_PF_10060_2025 Q3
#               (position from a velocity--time graph; reconstructed from tabulated points
#               because the exam figure cannot be extracted from the PDF)

Feature: Velocity and displacement from acceleration (and position from velocity)
  Acceleration may be given as a constant or as piecewise-constant segments;
  velocity as tabulated samples. Initial conditions (v0, x0 — or a reference
  point for backward integration) are required; missing ones fail hard.
  Results carry units.

  Scenario: Velocity and displacement from constant acceleration
    Given a = 2.0 m/s^2
    And v0 = 0 m/s
    And x0 = 0 m
    When the motion is integrated and evaluated at t = 3.0 s
    Then the velocity is 6.0 m/s
    And the position is 9.0 m

  Scenario: Integration across piecewise constant acceleration
    Given v0 = 0 m/s
    And x0 = 0 m
    And the acceleration segments [(1.00 m/s^2, 0 s, 1.00 s), (0.500 m/s^2, 1.00 s, 2.00 s)]
    When the motion is integrated and evaluated at t = 2.00 s
    Then the velocity is 1.50 m/s
    And the position is 1.75 m

  Scenario: Position from tabulated velocity samples (velocity--time graph)
    Given x0 = 10.0 m
    And the velocity samples [(0 s, 0 m/s), (2 s, 4 m/s), (6 s, 4 m/s), (10 s, 0 m/s)]
    When the position at t = 10 s is computed by integrating the velocity samples
    Then the displacement over the interval is 28.0 m
    And the position is 38.0 m

  Scenario: Velocity from a backward integration over an acceleration graph
    Given the acceleration segments [(0 m/s^2, 0 s, 2.0 s), (-2.0 m/s^2, 2.0 s, 8.0 s)]
    And v_ref = 0 m/s
    And t_ref = 8.0 s
    When the velocity at t = 0 s is computed by integrating the acceleration segments
    Then the velocity is 12.0 m/s

  Scenario: Fail hard when initial conditions are missing
    Given a = 2.0 m/s^2
    When the motion is integrated and evaluated at t = 3.0 s
    Then an error is raised because initial conditions are required
