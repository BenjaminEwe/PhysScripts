# OpenStax University Physics vol. 1, ch. 15.2 — Energy in Simple Harmonic Motion

Feature: Energy in simple harmonic oscillators
  Energy is conserved in SHM: E = 1/2 k A^2 = 1/2 m v^2 + 1/2 k x^2. The
  speed at displacement x follows from v^2 = k (A^2 - x^2) / m.

  Scenario: Total energy of an oscillating spring
    Given spring_constant = 50.0 N/m
    And amplitude = 0.100 m
    When the total energy is computed
    Then the total energy is 0.250 J

  Scenario: Potential energy at a displacement
    Given spring_constant = 50.0 N/m
    And displacement = 0.060 m
    When the potential energy is computed
    Then the potential energy is 0.090 J

  Scenario: Kinetic energy at a displacement (energy conservation)
    Given mass = 2.00 kg
    And spring_constant = 50.0 N/m
    And amplitude = 0.100 m
    And displacement = 0.060 m
    When the kinetic energy is computed
    Then the kinetic energy is 0.160 J

  Scenario: Speed at a displacement
    Given mass = 2.00 kg
    And spring_constant = 50.0 N/m
    And amplitude = 0.100 m
    And displacement = 0.060 m
    When the speed at the displacement is computed
    Then the speed at the displacement is 0.400 m/s

  Scenario: Speed with mixed units (grams, N/cm, cm)
    Given mass = 250 g
    And spring_constant = 0.50 N/cm
    And amplitude = 5.0 cm
    And displacement = 3.0 cm
    When the speed at the displacement is computed
    Then the speed at the displacement is approximately 0.566 m/s

  Scenario: Fail hard when the displacement exceeds the amplitude
    Given mass = 2.00 kg
    And spring_constant = 50.0 N/m
    And amplitude = 0.100 m
    And displacement = 0.200 m
    When the kinetic energy is computed
    Then an error is raised because the displacement cannot exceed the amplitude
