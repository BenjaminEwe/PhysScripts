# OpenStax University Physics vol. 1, ch. 10.4 — Moment of Inertia and Rotational Kinetic Energy

Feature: Moment of inertia and rotational kinetic energy
  A system of point masses has I = sum(m*r^2), and a rigid rotor has
  K = I*omega^2/2. Energy loss can make a requested final state unreachable.

  Scenario: Six washers on a massless rod (OpenStax Example 10.8)
    Given masses = [20.0 g, 20.0 g, 20.0 g, 20.0 g, 20.0 g, 20.0 g]
    And distances = [25.0 cm, 15.0 cm, 5.0 cm, 5.0 cm, 15.0 cm, 25.0 cm]
    When the particle moment of inertia is computed
    Then the moment of inertia is 0.00350 kg*m^2

  Scenario: Washer system rotational energy (OpenStax Example 10.8)
    Given moment_of_inertia = 0.00350 kg*m^2
    And angular_velocity = 5.0 revolution/second
    When the rotational kinetic energy is computed
    Then the rotational kinetic energy is approximately 1.727 J

  Scenario: Helicopter blade rotational energy (OpenStax Example 10.9)
    Given moment_of_inertia = 1066.6666666666665 kg*m^2
    And angular_velocity = 300 rpm
    When the rotational kinetic energy is computed
    Then the rotational kinetic energy is approximately 5.264e5 J

  Scenario: Angular velocity from rotational energy
    Given moment_of_inertia = 2.0 kg*m^2
    And rotational_kinetic_energy = 25.0 J
    When the angular velocity from energy is computed
    Then the angular velocity from energy is 5.0 rad/s

  Scenario: Angular velocity after an energy loss
    Given moment_of_inertia = 2.0 kg*m^2
    And initial_angular_velocity = 10.0 rad/s
    And energy_lost = 25.0 J
    When the angular velocity after energy loss is computed
    Then the final angular velocity after energy loss is approximately 8.660 rad/s

  Scenario: Fail hard when the energy loss exceeds the initial energy
    Given moment_of_inertia = 2.0 kg*m^2
    And initial_angular_velocity = 10.0 rad/s
    And energy_lost = 150.0 J
    When the angular velocity after energy loss is computed
    Then an error is raised because the final state is unreachable
