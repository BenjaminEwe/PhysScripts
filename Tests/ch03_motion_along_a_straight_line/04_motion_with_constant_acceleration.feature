# OpenStax University Physics vol. 1, ch. 3.4 — Motion with Constant Acceleration
# Exam sources: Exam_training_Physics_PF_10060_2025 Q2 (braking car),
#               10060 Fysik (PG) 20251222 Q2 (piecewise constant acceleration) and Q7 (Airbus),
#               202412 Exam Q1 (initial velocity from deceleration to rest)

Feature: Constant-acceleration kinematics solver in one dimension
  Given any complete subset of {x0, x, v0, v, a, t} the remaining unknowns are
  determined. Inputs and results carry units (km/h, cm, min, etc. must be
  accepted and converted). Where an equation of motion is quadratic in the
  unknown, all physical roots are returned as a list. Inconsistent
  overdetermined input or insufficient input must fail hard, not guess.

  Scenario: Stopping distance of a braking car (mixed input units)
    Given a car moving at v0 = 220 km/h that brakes with constant acceleration
    And it comes to rest v = 0 m/s after t = 4.60 s
    When the motion is solved
    Then the acceleration is approximately -13.285 m/s^2
    And the distance traveled is approximately 141 m
    And the displacement equals the distance traveled because the car never reverses

  Scenario: Runway length for takeoff from force and mass
    Given an aircraft of mass m = 242 t at rest x0 = 0
    And a constant engine force F = 400 kN (all other forces ignored)
    And a takeoff speed of v = 280 km/h
    When the motion is solved
    Then the acceleration is approximately 1.653 m/s^2
    And the runway length needed (displacement) is approximately 1830 m

  Scenario: Initial velocity from a constant deceleration to rest
    Given a car brakes with constant acceleration a = -2.0 m/s^2
    And it comes to rest v = 0 m/s after braking for 6.0 s
    When the motion is solved
    Then the velocity at the start of the braking is 12.0 m/s

  Scenario: Distance covered under piecewise constant acceleration
    Given a body starts from rest
    And it accelerates at a = 1.00 m/s^2 for 1.00 s
    Then it accelerates at a = 0.500 m/s^2 for the next 1.00 s
    When each phase is solved as constant-acceleration motion
    Then the total distance covered is 1.75 m
    And the final speed is 1.50 m/s

  Scenario: Quadratic in time returns both physical roots as a list
    Given a stone thrown straight up from the ground at v0 = 10.0 m/s with g = 9.81 m/s^2
    When the times at which the stone is at height x = 3.0 m are solved
    Then a list of two answers is returned
    And the answers are approximately 0.366 s and 1.673 s

  Scenario: Fail hard on inconsistent overdetermined input
    Given x0 = 0 m, v0 = 0 m/s, a = 2.0 m/s^2, t = 3.0 s
    And the user also asserts x = 10 m
    When the motion is solved
    Then an error is raised because the given data are mutually inconsistent
    # (x must be 9.0 m, not 10 m)

  Scenario: Fail hard on insufficient input
    Given only x0 = 0 m and x = 100 m are given (no v0, v, a or t)
    When the motion is solved
    Then an error is raised listing which quantities are still needed
