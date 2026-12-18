# OpenStax University Physics vol. 1, ch. 15.5 — Damped Oscillations

Feature: Damped oscillations
  A damped oscillator (mass m, spring constant k, damping coefficient b)
  obeys m x'' + b x' + k x = 0. The amplitude decays as
  A(t) = A0 exp(-b t / (2 m)), the envelope time constant is tau = 2 m / b,
  the amplitude half-life is tau ln(2), and the damped angular frequency is
  omega_d = sqrt(k/m - (b/(2 m))^2), which exists only in the underdamped
  regime b < 2 sqrt(m k).

  Scenario: Underdamped regime
    Given mass = 0.20 kg
    And spring_constant = 5.0 N/m
    And damping_coefficient = 0.10 kg/s
    When the damping regime is determined
    Then the motion is underdamped

  Scenario: Critically damped regime
    Given mass = 0.20 kg
    And spring_constant = 5.0 N/m
    And damping_coefficient = 2.00 kg/s
    When the damping regime is determined
    Then the motion is critically damped

  Scenario: Overdamped regime
    Given mass = 0.20 kg
    And spring_constant = 5.0 N/m
    And damping_coefficient = 10.0 kg/s
    When the damping regime is determined
    Then the motion is overdamped

  Scenario: Envelope time constant
    Given mass = 0.20 kg
    And damping_coefficient = 0.10 kg/s
    When the envelope time constant is computed
    Then the time constant is 4.00 s

  Scenario: Amplitude decay
    Given amplitude0 = 0.50 m
    And mass = 0.20 kg
    And damping_coefficient = 0.10 kg/s
    When the damped amplitude at t = 2.00 s is computed
    Then the damped amplitude is approximately 0.3033 m

  Scenario: Half-life of the amplitude
    Given mass = 0.20 kg
    And damping_coefficient = 0.10 kg/s
    When the amplitude half-life is computed
    Then the half-life is approximately 2.7726 s

  Scenario: Damped angular frequency
    Given mass = 0.20 kg
    And spring_constant = 5.0 N/m
    And damping_coefficient = 0.10 kg/s
    When the damped angular frequency is computed
    Then the damped angular frequency is approximately 4.9937 rad/s

  Scenario: Fail hard on a damped-frequency request when overdamped
    Given mass = 0.20 kg
    And spring_constant = 5.0 N/m
    And damping_coefficient = 10.0 kg/s
    When the damped angular frequency is computed
    Then an error is raised because the system is not underdamped
