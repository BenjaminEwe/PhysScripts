# OpenStax University Physics vol. 2, ch. 2.3 — Heat Capacity and Equipartition of Energy

Feature: Heat capacities and internal energy from equipartition
  Each active quadratic degree of freedom contributes one half of $k_B T$ per
  molecule, or one half of $R T$ per mole.

  Scenario: Monatomic heat capacities
    Given degrees_of_freedom = 3
    When the molar heat capacities are computed
    Then the molar heat capacity at constant volume is approximately 12.47 J/(mol*K)
    And the molar heat capacity at constant pressure is approximately 20.79 J/(mol*K)
    And the heat capacity ratio is approximately 1.67

  Scenario: Diatomic heat capacities with rotation active
    Given degrees_of_freedom = 5
    When the molar heat capacities are computed
    Then the molar heat capacity at constant volume is approximately 20.79 J/(mol*K)
    And the molar heat capacity at constant pressure is approximately 29.10 J/(mol*K)
    And the heat capacity ratio is approximately 1.40

  Scenario: Heating xenon in a rigid container
    Given sample_mass = 0.125 kg
    And molar_mass = 131.3 g/mol
    And heat = 180 J
    And initial_temperature = 20 °C
    And degrees_of_freedom = 3
    When the final gas temperature from heat is computed
    Then the final gas temperature is approximately 308 K

  Scenario: Internal energy of a monatomic gas
    Given amount = 2.00 mol
    And temperature = 300 K
    And degrees_of_freedom = 3
    When the internal energy state is solved
    Then the internal energy is approximately 7.48e3 J

  Scenario: Heat required for a diatomic gas temperature change
    Given amount = 2.00 mol
    And degrees_of_freedom = 5
    And initial_temperature = 300 K
    And final_temperature = 350 K
    When the heat for the gas temperature change is computed
    Then the transferred heat is approximately 2.08e3 J

  Scenario: Degrees of freedom must be positive
    Given degrees_of_freedom = 0
    When the molar heat capacities are computed
    Then an error is raised because degrees of freedom must be positive
