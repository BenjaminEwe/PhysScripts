# OpenStax University Physics vol. 1, ch. 3.2 — Instantaneous Velocity and Speed

Feature: Instantaneous velocity and speed in one dimension
  The instantaneous velocity is the time derivative of the position; the speed
  is its magnitude. Position functions are supplied as expressions in t with a
  unit. A derivative whose numerical estimate is unstable must fail hard.

  Scenario: Instantaneous velocity of a polynomial position function
    Given x(t) = 5.0*t^2 m
    When the instantaneous velocity at t = 2.0 s is computed
    Then the instantaneous velocity is 20.0 m/s

  Scenario: Speed is the magnitude of the velocity
    Given v = -12.0 m/s
    When the speed is computed
    Then the speed is 12.0 m/s

  Scenario: Velocity sign reflects direction of motion
    Given x(t) = 30.0 - 4.0*t m
    When the instantaneous velocity at t = 5.0 s is computed
    Then the instantaneous velocity is -4.0 m/s
    And the motion is in the negative direction

  Scenario: Average and instantaneous velocity agree at the midpoint of constant acceleration
    Given x(t) = 5.0*t^2 m
    When the average velocity over t = 1.0 s to t = 3.0 s is computed
    Then the average velocity is 20.0 m/s
    And the instantaneous velocity at t = 2.0 s is 20.0 m/s
