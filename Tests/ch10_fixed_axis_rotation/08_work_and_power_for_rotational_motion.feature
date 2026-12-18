# OpenStax University Physics vol. 1, ch. 10.8 — Work and Power for Rotational Motion

Feature: Rotational work and power
  Constant torque does work W = tau*Delta_theta. The work-energy theorem gives
  W = Delta K_rot, and instantaneous rotational power is P = tau*omega.

  Scenario: Work from constant torque
    Given torque = 10.0 N*m
    And angular_displacement = 2.0 radian
    When the rotational work is computed
    Then the rotational work is 20.0 J

  Scenario: Work-energy theorem for a slowing rotor
    Given moment_of_inertia = 2.0 kg*m^2
    And initial_angular_velocity = 10.0 rad/s
    And final_angular_velocity = 6.0 rad/s
    When the rotational work from energy is computed
    Then the rotational work is -64.0 J

  Scenario: Instantaneous rotational power
    Given torque = 10.0 N*m
    And angular_velocity = 20.0 rad/s
    When the rotational power is computed
    Then the rotational power is 200 W

  Scenario: Average rotational power
    Given work = 100.0 J
    And elapsed_time = 2.0 s
    When the average rotational power is computed
    Then the average rotational power is 50.0 W

  Scenario: Fail hard on a nonpositive power interval
    Given work = 100.0 J
    And elapsed_time = 0 s
    When the average rotational power is computed
    Then an error is raised because elapsed time must be positive
