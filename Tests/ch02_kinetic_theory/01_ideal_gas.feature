# OpenStax University Physics vol. 2, ch. 2.1 — Molecular Model of an Ideal Gas

Feature: Ideal and van der Waals gas laws
  Gas state calculations use absolute pressure and temperature, with explicit
  units for every physical input.

  Scenario: Pressure after heating a tire at fixed amount and volume
    Given initial_pressure = 2.40 standard_atmosphere
    And initial_temperature = 18 °C
    And final_temperature = 38 °C
    When the pressure after heating at fixed amount and volume is computed
    Then the final pressure is approximately 2.56 standard_atmosphere

  Scenario: Molecules in one breath at STP
    Given pressure = 1 standard_atmosphere
    And volume = 500 milliliter
    And temperature = 273 K
    When the molecule count is computed
    Then the molecule count is approximately 1.34e22

  Scenario: Amount of gas in a molar volume at STP
    Given pressure = 1 standard_atmosphere
    And volume = 22.4 L
    And temperature = 273 K
    When the amount of gas is computed
    Then the amount of gas is approximately 1.00 mol

  Scenario: Mean molar mass and density of air
    Given pressure = 1 standard_atmosphere
    And temperature = 273 K
    And molar_masses = [28.0 g/mol, 32.0 g/mol, 39.9 g/mol]
    And mole_fractions = [0.78, 0.21, 0.01]
    When the mean molar mass and air density are computed
    Then the mean molar mass is approximately 28.96 g/mol
    And the air density is approximately 1.29 kg/m^3

  Scenario: Van der Waals pressure includes molecular volume and attraction
    Given amount = 1.00 mol
    And volume = 1.00 L
    And temperature = 300 K
    And a = 0.137 pascal*m^6/mol^2
    And b = 3.86e-5 m^3/mol
    When the van der Waals pressure is computed
    Then the van der Waals pressure is approximately 2.46e6 pascal

  Scenario: A volume inside the excluded molecular volume is unreachable
    Given pressure = 1 standard_atmosphere
    And volume = 1.00e-5 m^3
    And temperature = 300 K
    And amount = 1.00 mol
    And a = 0.137 pascal*m^6/mol^2
    And b = 3.86e-5 m^3/mol
    When the van der Waals state is solved
    Then an error is raised because the volume does not exceed the excluded volume

  Scenario: Negative pressure is rejected
    Given pressure = -1 standard_atmosphere
    And volume = 1 m^3
    And temperature = 300 K
    When the amount of gas is computed
    Then an error is raised because pressure must be positive

  Scenario: Contradictory extra gas-state data are rejected
    Given pressure = 1 standard_atmosphere
    And volume = 22.4 L
    And temperature = 273 K
    And amount = 2.00 mol
    When the gas state is solved
    Then an error is raised because the supplied data are inconsistent
