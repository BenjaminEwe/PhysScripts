# OpenStax University Physics vol. 1, ch. 15.6 — Forced Oscillations

Feature: Forced oscillations and resonance
  A damped oscillator driven by F(t) = F0 cos(omega t) settles into a steady
  state with amplitude
  A = (F0/m) / sqrt((omega0^2 - omega^2)^2 + (b omega / m)^2),
  where omega0 = sqrt(k/m). Resonance (a maximum of A) occurs at
  omega_R = sqrt(omega0^2 - b^2/(2 m^2)) when b^2 < 2 m^2 omega0^2; for
  stronger damping the amplitude has no interior maximum.

  Scenario: Steady-state amplitude off resonance
    Given force_amplitude = 1.00 N
    And mass = 1.00 kg
    And spring_constant = 100.0 N/m
    And damping_coefficient = 2.00 kg/s
    And driving_angular_frequency = 5.00 rad/s
    When the steady-state amplitude is computed
    Then the steady-state amplitude is approximately 0.0132 m

  Scenario: Steady-state amplitude at the natural frequency
    Given force_amplitude = 1.00 N
    And mass = 1.00 kg
    And spring_constant = 100.0 N/m
    And damping_coefficient = 2.00 kg/s
    And driving_angular_frequency = 10.00 rad/s
    When the steady-state amplitude is computed
    Then the steady-state amplitude is 0.0500 m

  Scenario: Resonant angular frequency
    Given mass = 1.00 kg
    And spring_constant = 100.0 N/m
    And damping_coefficient = 2.00 kg/s
    When the resonant angular frequency is computed
    Then the resonant angular frequency is approximately 9.8995 rad/s

  Scenario: Amplitude at resonance
    Given force_amplitude = 1.00 N
    And mass = 1.00 kg
    And spring_constant = 100.0 N/m
    And damping_coefficient = 2.00 kg/s
    When the amplitude at resonance is computed
    Then the amplitude at resonance is approximately 0.0503 m

  Scenario: Fail hard when the damping is too strong for a resonance
    Given mass = 1.00 kg
    And spring_constant = 100.0 N/m
    And damping_coefficient = 20.0 kg/s
    When the resonant angular frequency is computed
    Then an error is raised because the damping is too strong for a resonance
