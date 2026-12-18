# OpenStax University Physics vol. 1, ch. 10.2 — Rotation with Constant Angular Acceleration

Feature: Constant angular acceleration
  The rotational kinematic equations relate theta0, theta, omega0, omega,
  alpha and t. Overdetermined inconsistent data and underdetermined input
  fail hard; genuinely quadratic time equations return all roots.

  Scenario: Fishing reel final angular velocity and angle (OpenStax Example 10.4)
    Given omega0 = 0 rad/s
    And alpha = 110 rad/s^2
    And t = 2.00 s
    When the rotational motion is solved
    Then the final angular velocity is 220 rad/s
    And the angular displacement is 220 radian
    And the revolutions is approximately 35.0 revolution

  Scenario: Bicycle wheel stopping time (OpenStax Example 10.2)
    Given omega0 = 250 rpm
    And omega = 0 rad/s
    And alpha = -87.3 rad/s^2
    When the rotational motion is solved
    Then the stopping time is approximately 0.300 s

  Scenario: Propeller acceleration and angle (OpenStax Example 10.6)
    Given omega0 = 30.0 rad/s
    And omega = 0 rad/s
    And t = 5.0 s
    When the rotational motion is solved
    Then the rotational angular acceleration is -6.0 rad/s^2
    And the angular displacement is 75.0 radian

  Scenario: All mathematical roots of a quadratic time equation
    Given theta = 2.0 radian
    And omega0 = 1.0 rad/s
    And alpha = 2.0 rad/s^2
    When all roots of the rotational motion are computed
    Then a list of 2 solutions is returned
    And the solution times are approximately [-2.0 s, 1.0 s]

  Scenario: Inconsistent constant-acceleration data are rejected
    Given omega0 = 0 rad/s
    And omega = 10 rad/s
    And alpha = 2 rad/s^2
    And t = 3 s
    When the rotational motion is solved
    Then an error is raised because the data are inconsistent

  Scenario: Insufficient data are rejected
    Given omega0 = 1 rad/s
    When the rotational motion is solved
    Then an error is raised because more rotational data are needed
