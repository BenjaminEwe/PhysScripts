# OpenStax University Physics vol. 1, ch. 3.4 — Motion with Constant Acceleration
# Exam sources: Exam_training_Physics_PF_10060_2025 Q2 (braking car),
#               10060 Fysik (PG) 20251222 Q2 (piecewise constant acceleration) and Q7 (Airbus),
#               202412 Exam Q1 (initial velocity from deceleration to rest)

Feature: Constant-acceleration kinematics solver in one dimension
  Given any complete subset of {x0, x, v0, v, a, t} the remaining unknowns are
  determined. Inputs and results carry units (km/h, t, kN, ... are accepted and
  converted). Where an equation of motion is quadratic in the unknown, one
  solution per root is returned as a list. Inconsistent overdetermined input or
  insufficient input must fail hard, not guess.

  Scenario: Stopping distance of a braking car (mixed input units)
    Given v0 = 220 km/h
    And v = 0 m/s
    And t = 4.60 s
    When the motion is solved
    Then the acceleration is approximately -13.29 m/s^2
    And the displacement is approximately 141 m
    And the distance traveled equals the displacement

  Scenario: Runway length for takeoff from force and mass
    Given x0 = 0 m
    And v0 = 0 m/s
    And F = 400 kN
    And m = 242 t
    And v = 280 km/h
    When the acceleration is computed from Newton's second law
    And the motion is solved
    Then the acceleration is approximately 1.653 m/s^2
    And the displacement is approximately 1830 m

  Scenario: Initial velocity from a constant deceleration to rest
    Given v = 0 m/s
    And a = -2.0 m/s^2
    And t = 6.0 s
    When the motion is solved
    Then the initial velocity is 12.0 m/s

  # Source: 10060 Fysik (PG) 20251222 Q2.
  Scenario: Distance covered under piecewise constant acceleration
    Given v0 = 0 m/s
    And x0 = 0 m
    And the acceleration segments [(1.00 m/s^2, 0 s, 1.00 s), (0.500 m/s^2, 1.00 s, 2.00 s)]
    When the motion is integrated and evaluated at t = 2.00 s
    Then the distance covered is 1.75 m
    And the final speed is 1.50 m/s

  Scenario: Quadratic in time returns one solution per root
    Given v0 = 10.0 m/s
    And a = -9.81 m/s^2
    And x = 3.0 m
    And x0 = 0 m
    When all roots of the motion are solved
    Then a list of 2 solutions is returned
    And the solution times are approximately [0.366 s, 1.673 s]

  Scenario: Fail hard on inconsistent overdetermined input
    Given x0 = 0 m
    And v0 = 0 m/s
    And a = 2.0 m/s^2
    And t = 3.0 s
    And x = 10 m
    When the motion is solved
    Then an error is raised because the given data are inconsistent

  Scenario: Fail hard on insufficient input
    Given x0 = 0 m
    And x = 100 m
    When the motion is solved
    Then an error is raised because the data are insufficient
