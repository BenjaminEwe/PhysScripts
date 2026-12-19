# OpenStax University Physics vol. 1, ch. 11.4 — Precession of a Gyroscope

Feature: Gyroscope precession
  In the slow-precession approximation, Omega = tau/(I*omega), with
  gravitational torque tau = r*M*g*sin(theta).

  Scenario: Gravitational torque on a gyroscope
    Given mass = 0.3 kg
    And center_of_mass_distance = 0.05 m
    And angle = 90.0 degree
    And gravity = 9.8 m/s**2
    When the gravitational precession torque is computed
    Then the gravitational precession torque is 0.147 N*m

  Scenario: Precession angular velocity from torque
    Given torque = 0.147 N*m
    And moment_of_inertia = 0.000375 kg*m**2
    And spin_angular_velocity = 20.0 revolution/second
    When the precession angular velocity is computed
    Then the precession angular velocity is approximately 3.12 rad/s

  Scenario: Period of precession (OpenStax Example 11.10)
    Given precession_angular_velocity = 3.12 rad/s
    When the precession period is computed
    Then the precession period is approximately 2.013 s

  Scenario: Gravitational precession of the example gyroscope
    Given mass = 0.3 kg
    And center_of_mass_distance = 0.05 m
    And moment_of_inertia = 0.000375 kg*m**2
    And spin_angular_velocity = 20.0 revolution/second
    And angle = 90.0 degree
    And gravity = 9.8 m/s**2
    When the gravitational precession angular velocity is computed
    Then the gravitational precession angular velocity is approximately 3.12 rad/s

  Scenario: Fail hard when the gyroscope is not spinning
    Given torque = 0.147 N*m
    And moment_of_inertia = 0.000375 kg*m**2
    And spin_angular_velocity = 0.0 rad/s
    When the precession angular velocity is computed
    Then an error is raised because the spin angular velocity is zero
