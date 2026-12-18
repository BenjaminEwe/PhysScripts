# OpenStax University Physics vol. 1, ch. 15.1 — Simple Harmonic Motion
#
# Scenario source: exam problems of the spring-block / oscillator kind seen in
# the InputProblems/ProblemSets exams (the physics, not the exact figures).

Feature: Simple harmonic motion
  A mass m on a spring of constant k oscillates with angular frequency
  omega = sqrt(k/m), period T = 2*pi*sqrt(m/k), frequency f = 1/T, and
  position x(t) = A*cos(omega*t + phi). The velocity is
  v(t) = -A*omega*sin(omega*t + phi) and the acceleration is
  a(t) = -omega^2 * x(t).

  Scenario: Angular frequency and period of a mass on a spring
    Given spring_constant = 50.0 N/m
    And mass = 2.00 kg
    When the angular frequency is computed
    Then the angular frequency is 5.00 rad/s
    When the period is computed
    Then the period is approximately 1.2566 s

  Scenario: Frequency of a stiffer spring
    Given spring_constant = 200.0 N/m
    And mass = 0.500 kg
    When the frequency is computed
    Then the frequency is approximately 3.183 Hz

  Scenario: Period from a given angular frequency
    Given omega = 25.0 rad/s
    When the period from the angular frequency is computed
    Then the period is approximately 0.2513 s

  Scenario: Phase constant from the initial position alone (two candidates)
    Given amplitude = 0.100 m
    And x0 = 0.050 m
    When the phase constants consistent with the initial position are computed
    Then a list of 2 phases is returned
    And the phase constants are approximately [1.047 radian, -1.047 radian]

  Scenario: Phase constant from initial position and initial velocity
    Given amplitude = 0.100 m
    And x0 = 0.050 m
    And v0 = 0.400 m/s
    When the phase constant is computed
    Then the phase constant is approximately -1.047 radian

  Scenario: Position, velocity and acceleration at a given time
    Given amplitude = 0.100 m
    And omega = 5.00 rad/s
    And phi = -1.047 radian
    When the SHM state at t = 0.100 s is computed
    Then the position at that time is approximately 0.0854 m
    And the velocity at that time is approximately 0.260 m/s
    And the acceleration at that time is approximately -2.135 m/s**2

  Scenario: Maximum speed of the oscillator
    Given amplitude = 0.100 m
    And omega = 5.00 rad/s
    When the maximum speed is computed
    Then the maximum speed is 0.500 m/s

  Scenario: Fail hard when the initial position exceeds the amplitude
    Given amplitude = 0.100 m
    And x0 = 0.150 m
    When the phase constants consistent with the initial position are computed
    Then an error is raised because the initial position must lie within the amplitude

  Scenario: Fail hard on a nonpositive spring constant
    Given spring_constant = 0 N/m
    And mass = 2.00 kg
    When the angular frequency is computed
    Then an error is raised because the spring constant must be positive
