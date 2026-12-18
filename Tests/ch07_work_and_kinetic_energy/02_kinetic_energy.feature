# OpenStax University Physics vol. 1, ch. 7.2 — Kinetic Energy

Feature: Kinetic energy
  The classical kinetic energy of a particle is K = 1/2 m v^2, equivalently
  p^2/(2m). A system's kinetic energy is the sum of its particles' energies,
  and the value depends on the frame of reference.

  Scenario: Kinetic energy of a running athlete
    Given mass = 80.0 kg
    And speed = 10.0 m/s
    When the translational kinetic energy is computed
    Then the translational kinetic energy is 4000.0 J

  Scenario: Kinetic energy expressed using momentum
    Given mass = 2.0 kg
    And momentum = 6.0 kg*m/s
    When the kinetic energy from momentum is computed
    Then the kinetic energy from momentum is 9.0 J

  Scenario: Total kinetic energy of a system of particles
    Given masses = [2.0 kg, 3.0 kg]
    And speeds = [4.0 m/s, 2.0 m/s]
    When the system kinetic energy is computed
    Then the system kinetic energy is 22.0 J

  Scenario: Kinetic energy relative to a moving frame
    Given mass = 75.0 kg
    And velocity = 16.5 m/s
    And frame_velocity = 15.0 m/s
    When the relative kinetic energy is computed
    Then the relative kinetic energy is approximately 84.375 J

  Scenario: A negative mass is rejected
    Given mass = -80.0 kg
    And speed = 10.0 m/s
    When the translational kinetic energy is computed
    Then an error is raised
