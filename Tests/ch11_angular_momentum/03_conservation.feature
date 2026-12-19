# OpenStax University Physics vol. 1, ch. 11.3 — Conservation of Angular Momentum

Feature: Conservation of angular momentum
  With no net external torque, I_initial*omega_initial = I_final*omega_final.
  Rotational kinetic energy need not be conserved when the inertia changes.

  Scenario: Coupled flywheels final rotation rate (OpenStax Example 11.7)
    Given initial_moment_of_inertia = 2.0 kg*m**2
    And initial_angular_velocity = 600.0 revolution/minute
    And final_moment_of_inertia = 8.0 kg*m**2
    When the conserved final angular velocity is computed
    Then the conserved final angular velocity is 150.0 revolution/minute

  Scenario: Coupled flywheels final-to-initial energy ratio
    Given initial_moment_of_inertia = 2.0 kg*m**2
    And final_moment_of_inertia = 8.0 kg*m**2
    When the conserved kinetic energy ratio is computed
    Then the conserved kinetic energy ratio is 0.25

  Scenario: Coupled flywheels fraction of energy lost
    Given initial_moment_of_inertia = 2.0 kg*m**2
    And final_moment_of_inertia = 8.0 kg*m**2
    When the conserved kinetic energy lost fraction is computed
    Then the conserved kinetic energy lost fraction is 0.75

  Scenario: Bullet embedded in a disk (OpenStax Example 11.9)
    Given angular_momentum = 0.5 kg*m**2/s
    And final_moment_of_inertia = 0.4005 kg*m**2
    When the angular velocity from angular momentum is computed
    Then the angular velocity from angular momentum is approximately 1.248 rad/s

  Scenario: Gymnast revolutions during a horizontal dismount (OpenStax Example 11.8)
    Given initial_moment_of_inertia = 21.6 kg*m**2
    And initial_angular_velocity = 1.0 revolution/second
    And final_moment_of_inertia = 5.4 kg*m**2
    And initial_height = 3.0 m
    And final_height = 1.8 m
    And gravity = 9.8 m/s**2
    When the revolutions during the drop are computed
    Then the revolutions during the drop is approximately 1.979 turn

  Scenario: Fail hard when the final inertia is zero
    Given initial_moment_of_inertia = 2.0 kg*m**2
    And initial_angular_velocity = 600.0 revolution/minute
    And final_moment_of_inertia = 0.0 kg*m**2
    When the conserved final angular velocity is computed
    Then an error is raised because the final inertia is not positive
