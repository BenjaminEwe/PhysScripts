# OpenStax University Physics vol. 1, ch. 3.6 — Finding Velocity and Displacement from Acceleration
# Exam sources: 10060 Fysik (PG) 20251222 Q2 (piecewise constant acceleration),
#               Exam_Physics_(PF)_Summer_2024 Q3 / Exam_training_Physics_PF_10060_2025 Q3
#               (position from a velocity--time graph; reconstructed here from tabulated
#               points because the exam figure cannot be extracted from the PDF)

Feature: Velocity and displacement from acceleration (and position from velocity)
  Acceleration may be given as a function a(t), as a piecewise-constant sequence,
  or as tabulated samples. Integration proceeds from initial conditions v(t0) = v0,
  x(t0) = x0, which must be supplied; missing initial conditions must fail hard.
  Results carry units.

  Scenario: Velocity and displacement from constant acceleration
    Given a(t) = 2.0 m/s^2 with v0 = 0 m/s and x0 = 0 m at t0 = 0 s
    When v(t) and x(t) are formed by integration and evaluated at t = 3.0 s
    Then v(3.0 s) = 6.0 m/s
    And x(3.0 s) = 9.0 m

  Scenario: Integration across piecewise constant acceleration
    Given a body starts from rest at t0 = 0 s
    And a(t) = 1.00 m/s^2 for 0 <= t < 1.00 s
    And a(t) = 0.500 m/s^2 for 1.00 s <= t <= 2.00 s
    When v(t) and x(t) are formed by integration and evaluated at t = 2.00 s
    Then v(2.00 s) = 1.50 m/s
    And x(2.00 s) = 1.75 m

  Scenario: Position from tabulated velocity samples (velocity--time graph)
    Given x(0 s) = 10.0 m
    And velocity samples v(t): (0 s, 0 m/s), (2 s, 4 m/s), (6 s, 4 m/s), (10 s, 0 m/s)
    With v(t) interpolated linearly between samples
    When the position at t = 10 s is computed by integrating v(t)
    Then the displacement over the interval is 28.0 m
    And the position is x(10 s) = 38.0 m

  Scenario: Velocity change from tabulated acceleration samples
    Given v(0 s) is unknown but the body is at rest at t = 8.0 s
    And acceleration samples a(t): constant -2.0 m/s^2 from t = 2.0 s to t = 8.0 s
    And a(t) = 0 outside that interval
    When the velocity at t = 0 s is computed by integrating a(t) backwards
    Then v(0 s) = 12.0 m/s

  Scenario: Fail hard when initial conditions are missing
    Given a(t) = 2.0 m/s^2 but neither v0 nor x0 is supplied
    When v(t) and x(t) are formed by integration
    Then an error is raised explaining that initial conditions are required
