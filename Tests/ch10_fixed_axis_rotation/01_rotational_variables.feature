# OpenStax University Physics vol. 1, ch. 10.1 — Rotational Variables

Feature: Rotational variables
  Angular position and velocity use signed angles and angular velocities.
  Pint converts revolutions and rpm to radians; elapsed time must be positive.

  Scenario: Angular displacement
    Given initial_angle = 1.0 radian
    And final_angle = 5.5 radian
    When the angular displacement is computed
    Then the angular displacement is 4.5 radian

  Scenario: Average angular velocity
    Given initial_angle = 0.0 radian
    And final_angle = 20.0 radian
    And elapsed_time = 4.0 s
    When the average angular velocity is computed
    Then the average angular velocity is 5.0 rad/s

  Scenario: Bicycle wheel average angular acceleration (OpenStax Example 10.2)
    Given initial_angular_velocity = 0 rpm
    And final_angular_velocity = 250 rpm
    And elapsed_time = 5.00 s
    When the average angular acceleration is computed
    Then the average angular acceleration is approximately 5.236 rad/s^2

  Scenario: Convert an angle to revolutions
    Given angle = 125.66370614359174 radian
    When the revolutions are computed
    Then the revolutions is 20.0 revolution

  Scenario: Fail hard on a nonpositive elapsed time
    Given initial_angle = 0.0 radian
    And final_angle = 2.0 radian
    And elapsed_time = 0 s
    When the average angular velocity is computed
    Then an error is raised because elapsed time must be positive
