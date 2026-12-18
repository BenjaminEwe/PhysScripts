# OpenStax University Physics vol. 1, ch. 10.7 — Newton's Second Law for Rotation

Feature: Newton's second law for rotation
  Net torque and moment of inertia determine angular acceleration through
  tau_net = I*alpha, analogously to F_net = m*a in translation.

  Scenario: Merry-go-round angular acceleration (OpenStax Example 10.16)
    Given net_torque = 375.0 N*m
    And moment_of_inertia = 56.25 kg*m^2
    When the rotational angular acceleration is computed
    Then the rotational angular acceleration is approximately 6.667 rad/s^2

  Scenario: Torque required for a angular acceleration
    Given moment_of_inertia = 0.50 kg*m^2
    And angular_acceleration = -6.0 rad/s^2
    When the required torque is computed
    Then the required torque is -3.0 N*m

  Scenario: Fail hard on a moment of inertia with wrong units
    Given net_torque = 12.0 N*m
    And moment_of_inertia = 3.0 kg
    When the rotational angular acceleration is computed
    Then an error is raised because moment of inertia needs kg*m^2
