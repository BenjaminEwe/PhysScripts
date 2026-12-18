# OpenStax University Physics vol. 1, ch. 3.2 — Instantaneous Velocity and Speed

Feature: Instantaneous velocity and speed in one dimension
  The instantaneous velocity is the time derivative of the position; the speed is
  its magnitude. Position functions are supplied as expressions or callables in
  Jupyter; results carry units and must fail hard on non-differentiable input
  rather than guess.

  Scenario: Instantaneous velocity of a polynomial position function
    Given position as a function of time x(t) = 5.0 t^2 m
    When the instantaneous velocity at t = 2.0 s is computed
    Then the velocity is 20.0 m/s

  Scenario: Speed is the magnitude of the velocity
    Given a body with velocity -12.0 m/s along the x-axis
    When the speed is computed
    Then the speed is 12.0 m/s

  Scenario: Velocity sign reflects direction of motion
    Given position as a function of time x(t) = 30.0 - 4.0 t m
    When the instantaneous velocity at t = 5.0 s is computed
    Then the velocity is -4.0 m/s
    And the body is reported as moving in the negative direction

  Scenario: Average and instantaneous velocity agree only at the tangent point
    Given position as a function of time x(t) = 5.0 t^2 m
    When the average velocity over t = 1.0 s to t = 3.0 s is computed
    Then the average velocity is 20.0 m/s
    And the instantaneous velocity at t = 2.0 s is 20.0 m/s
