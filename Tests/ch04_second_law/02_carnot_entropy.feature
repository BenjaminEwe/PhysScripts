# OpenStax University Physics vol. 2, ch. 4.5-4.6 — Carnot Cycle and Entropy

Feature: Carnot cycle and entropy
  The Carnot cycle achieves the maximum possible efficiency between two reservoirs.
  Entropy change quantifies the disorder change in a process.

  Scenario: Carnot engine efficiency
    Given t_hot = 600 K
    And t_cold = 300 K
    When the Carnot engine is analyzed
    Then the efficiency is approximately 0.5

  Scenario: Carnot engine with heat input
    Given t_hot = 500 K
    And t_cold = 300 K
    And q_hot = 1000 J
    When the Carnot engine is analyzed
    Then the efficiency is approximately 0.4
    And the work is approximately 400 J
    And the q_cold is approximately 600 J

  Scenario: Carnot refrigerator COP
    Given t_cold = 270 K
    And t_hot = 300 K
    When the Carnot refrigerator is analyzed
    Then the cop is approximately 9

  Scenario: Carnot heat pump COP
    Given t_cold = 270 K
    And t_hot = 300 K
    When the Carnot heat pump is analyzed
    Then the cop is approximately 10

  Scenario: Entropy change in isothermal process
    Given heat = 500 J
    And temperature = 300 K
    When the entropy change for an isothermal process is computed
    Then the entropy change is approximately 1.667 J/K

  Scenario: Entropy change for melting ice
    Given heat = 16700 J
    And temperature = 273.15 K
    When the entropy change for a phase change is computed
    Then the entropy change is approximately 61.15 J/K

  Scenario: Entropy change for ideal gas with volume change
    Given amount = 1 mol
    And degrees_of_freedom = 3
    And initial_temperature = 300 K
    And final_temperature = 300 K
    And initial_volume = 0.001 m^3
    And final_volume = 0.002 m^3
    When the entropy change for an ideal gas is computed
    Then the entropy change is approximately 5.76 J/K

  Scenario: Entropy change for ideal gas with pressure change
    Given amount = 1 mol
    And degrees_of_freedom = 3
    And initial_temperature = 300 K
    And final_temperature = 300 K
    And initial_pressure = 200000 pascal
    And final_pressure = 100000 pascal
    When the entropy change for an ideal gas is computed
    Then the entropy change is approximately 5.76 J/K

  Scenario: Entropy change for temperature change of an object
    Given mass = 1 kg
    And specific_heat = 4186 J/(kg*K)
    And initial_temperature = 300 K
    And final_temperature = 350 K
    When the entropy change for a temperature change is computed
    Then the entropy change is approximately 645.3 J/K

  Scenario: Carnot engine with invalid temperatures
    Given t_hot = 300 K
    And t_cold = 600 K
    When the Carnot engine is analyzed
    Then an error is raised because the data are inconsistent

  Scenario: Ideal gas entropy with insufficient data
    Given amount = 1 mol
    And degrees_of_freedom = 3
    And initial_temperature = 300 K
    And final_temperature = 300 K
    When the entropy change for an ideal gas is computed
    Then an error is raised because insufficient data were provided
