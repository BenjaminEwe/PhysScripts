# OpenStax University Physics vol. 2, ch. 9.2 — Model of Conduction in Metals

Feature: Drift velocity and current density in a conductor
  The current through a wire relates to drift velocity by
  I = n q v_d A, where n is the free charge number density, q is the
  carrier charge, v_d is the drift velocity, and A is the cross-sectional
  area. Current density is J = I/A = n q v_d.

  Scenario: Current density from current and wire diameter (Example 9.4)
    Given current = 0.87 A
    And diameter = 2.588 mm
    When the current density is computed
    Then the current density is approximately 1.65e5 A/m^2

  Scenario: Drift velocity in a copper wire (Example 9.3)
    Given current = 20.0 A
    And diameter = 2.053 mm
    And number_density = 8.49e28 1/m^3
    And carrier_charge = 1.602e-19 C
    When the drift velocity is computed
    Then the drift velocity magnitude is approximately 4.44e-4 m/s

  Scenario: Current from current density and area
    Given current_density = 1.0e4 A/m^2
    And diameter = 1.0 mm
    When the current is computed from the current density
    Then the current is approximately 0.00785 A

  Scenario: Drift velocity from current density
    Given current_density = 1.0e5 A/m^2
    And number_density = 8.49e28 1/m^3
    And carrier_charge = 1.602e-19 C
    When the drift velocity is computed from the current density
    Then the drift velocity magnitude is approximately 7.35e-6 m/s

  Scenario: Number density from mass density and molar mass
    Given mass_density = 8960 kg/m^3
    And molar_mass = 63.54 g/mol
    And free_electrons_per_atom = 1
    When the free electron number density is computed
    Then the number density is approximately 8.49e28 1/m^3

  Scenario: Fail hard on zero diameter
    Given current = 1.0 A
    And diameter = 0 m
    When the current density is computed
    Then an error is raised because the diameter must be positive
