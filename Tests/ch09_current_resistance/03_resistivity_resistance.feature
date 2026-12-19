# OpenStax University Physics vol. 2, ch. 9.3 — Resistivity and Resistance

Feature: Resistance of a conductor
  The resistance of a cylindrical conductor is R = ρL/A, where ρ is the
  resistivity, L is the length, and A is the cross-sectional area.
  Resistivity depends on temperature: ρ(T) = ρ₀[1 + α(T − T₀)].

  Scenario: Resistance of a copper wire (Problem 37)
    Given resistivity = 1.72e-8 ohm*m
    And length = 20.0 m
    And diameter = 2.053 mm
    When the resistance is computed
    Then the resistance is approximately 0.104 ohm

  Scenario: Resistance of a long copper wire (Problem 38)
    Given resistivity = 1.72e-8 ohm*m
    And length = 1000 m
    And diameter = 8.252 mm
    When the resistance is computed
    Then the resistance is approximately 0.322 ohm

  Scenario: Resistivity from resistance, length, and area
    Given resistance = 0.104 ohm
    And length = 20.0 m
    And diameter = 2.053 mm
    When the resistivity is computed
    Then the resistivity is approximately 1.72e-8 ohm*m

  Scenario: Length of tungsten filament for a given resistance (Problem 39)
    Given resistivity = 5.60e-8 ohm*m
    And resistance = 60.0 ohm
    And diameter = 0.100 mm
    When the length is computed
    Then the length is approximately 8.41 m

  Scenario: Resistance at an elevated temperature
    Given resistance0 = 20.0 ohm
    And temp_coeff = 0.0045 1/K
    And temp0 = 20 °C
    And temperature = 100 °C
    When the resistance at the new temperature is computed
    Then the resistance is approximately 27.2 ohm

  Scenario: Temperature to double the resistance (Problem 43)
    Given resistance0 = 10.0 ohm
    And temp_coeff = 0.0039 1/K
    And temp0 = 20 °C
    And target_resistance = 20.0 ohm
    When the temperature for the target resistance is computed
    Then the temperature is approximately 276.4 °C

  Scenario: Resistivity from electric field and current density
    Given electric_field = 0.01 V/m
    And current_density = 5.81e5 A/m^2
    When the resistivity is computed from field and current density
    Then the resistivity is approximately 1.72e-8 ohm*m

  Scenario: Conductivity from resistivity
    Given resistivity = 1.72e-8 ohm*m
    When the conductivity is computed
    Then the conductivity is approximately 5.81e7 S/m

  Scenario: Fail hard on zero length
    Given resistivity = 1.72e-8 ohm*m
    And length = 0 m
    And diameter = 2.053 mm
    When the resistance is computed
    Then an error is raised because the length must be positive
