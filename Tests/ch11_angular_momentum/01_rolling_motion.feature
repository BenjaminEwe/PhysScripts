# OpenStax University Physics vol. 1, ch. 11.1 — Rolling Motion

Feature: Rolling motion
  Rolling without slipping relates linear and angular variables through the
  radius. Energy includes both translational and rotational contributions.

  Scenario: Center-of-mass velocity without slipping
    Given radius = 0.25 m
    And angular_velocity = 20.0 rad/s
    When the rolling center-of-mass velocity is computed
    Then the rolling center-of-mass velocity is 5.0 m/s

  Scenario: Angular velocity from center-of-mass velocity
    Given radius = 0.25 m
    And center_of_mass_velocity = 5.0 m/s
    When the rolling angular velocity is computed
    Then the rolling angular velocity is 20.0 rad/s

  Scenario: Center-of-mass acceleration without slipping
    Given radius = 0.25 m
    And angular_acceleration = 4.0 rad/s**2
    When the rolling center-of-mass acceleration is computed
    Then the rolling center-of-mass acceleration is 1.0 m/s**2

  Scenario: Center-of-mass displacement without slipping
    Given radius = 0.25 m
    And angle = 10.0 radian
    When the rolling center-of-mass displacement is computed
    Then the rolling center-of-mass displacement is 2.5 m

  Scenario: Total kinetic energy of a rolling solid cylinder
    Given mass = 2.0 kg
    And radius = 0.5 m
    And moment_of_inertia = 0.25 kg*m**2
    And center_of_mass_velocity = 3.0 m/s
    When the rolling kinetic energy is computed
    Then the rolling kinetic energy is 13.5 J

  Scenario: Curiosity rover wheel rolling into a basin (OpenStax Example 11.3)
    Given mass = 5.0 kg
    And radius = 0.25 m
    And moment_of_inertia = 0.3125 kg*m**2
    And height = 25.0 m
    And gravity = 3.71 m/s**2
    When the rolling speed from height is computed
    Then the rolling speed from height is approximately 9.631 m/s

  Scenario: Solid sphere rolling without slipping down an incline
    Given mass = 2.0 kg
    And radius = 0.1 m
    And moment_of_inertia = 0.008 kg*m**2
    And incline_angle = 30.0 degree
    And gravity = 9.81 m/s**2
    When the rolling incline acceleration is computed
    Then the rolling incline acceleration is approximately 3.504 m/s**2

  Scenario: Static friction for a solid cylinder rolling down an incline
    Given mass = 2.0 kg
    And radius = 0.1 m
    And moment_of_inertia = 0.01 kg*m**2
    And incline_angle = 30.0 degree
    And gravity = 9.81 m/s**2
    When the rolling static friction is computed
    Then the rolling static friction is 3.27 N

  Scenario: Cylinder sliding and spinning with kinetic friction
    Given mass = 2.0 kg
    And radius = 0.1 m
    And moment_of_inertia = 0.01 kg*m**2
    And incline_angle = 30.0 degree
    And kinetic_coefficient = 0.2
    And gravity = 9.81 m/s**2
    When the slipping incline accelerations are computed
    Then the slipping linear acceleration is approximately 3.206 m/s**2
    And the slipping angular acceleration is approximately 33.983 rad/s**2

  Scenario: Bowling ball initially sliding without rotation (202506 Exam Q13)
    Given mass = 2.0 kg
    And radius = 0.1 m
    And moment_of_inertia = 0.008 kg*m**2
    And initial_velocity = 4.0 m/s
    And initial_angular_velocity = 0.0 rad/s
    And kinetic_coefficient = 0.2
    And gravity = 9.81 m/s**2
    When the horizontal slipping accelerations are computed
    Then the horizontal slipping linear acceleration is -1.962 m/s**2
    And the horizontal slipping angular acceleration is 49.05 rad/s**2

  Scenario: Fail hard when horizontal motion already rolls without slipping
    Given mass = 2.0 kg
    And radius = 0.5 m
    And moment_of_inertia = 0.25 kg*m**2
    And initial_velocity = 1.0 m/s
    And initial_angular_velocity = 2.0 rad/s
    And kinetic_coefficient = 0.2
    When the horizontal slipping accelerations are computed
    Then an error is raised because the initial motion already rolls without slipping

  Scenario: Fail hard on a zero rolling radius
    Given radius = 0.0 m
    And angular_velocity = 20.0 rad/s
    When the rolling center-of-mass velocity is computed
    Then an error is raised because the radius is not positive
