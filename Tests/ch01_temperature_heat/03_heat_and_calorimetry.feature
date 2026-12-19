# OpenStax University Physics vol. 2, ch. 1.4 — Heat Transfer, Specific Heat, and Calorimetry
# The boiling-water scenario is 202506 Exam Q14; the freezer scenario is in
# 04_phase_changes.feature.

Feature: Heat transfer, specific heat, and calorimetry
  Heat for a temperature change is Q = m*c*(T_final - T_initial). In an
  isolated calorimeter without phase changes, heat capacities weight the
  initial absolute temperatures.

  Scenario: Heat required to boil water
    Given mass = 2.3 kg
    And specific_heat = 4190 J/(kg*K)
    And initial_temperature = 15 °C
    And final_temperature = 100 °C
    And power = 1.5 kW
    When the heat for the temperature change is computed
    Then the transferred heat is approximately 819 kJ
    When the heating time is computed
    Then the heating time is approximately 9.10 minute

  Scenario: Equilibrium of water and an aluminum pan
    Given masses = [0.250 kg, 0.500 kg]
    And specific_heats = [4186 J/(kg*K), 900 J/(kg*K)]
    And initial_temperatures = [20 °C, 100 °C]
    When the equilibrium temperature is computed
    Then the equilibrium temperature is approximately 317.206 K

  Scenario: Temperature change from a known heat input
    Given mass = 2.00 kg
    And specific_heat = 500 J/(kg*K)
    And heat = 10000 J
    When the temperature change from heat is computed
    Then the temperature change from heat is approximately 10 K

  Scenario: Final temperature from a known heat input
    Given mass = 2.00 kg
    And specific_heat = 500 J/(kg*K)
    And heat = 10000 J
    And initial_temperature = 20 °C
    When the final temperature from heat is computed
    Then the final temperature is approximately 303.15 K

  Scenario: Fail hard on a nonpositive mass
    Given mass = 0 kg
    And specific_heat = 500 J/(kg*K)
    And initial_temperature = 20 °C
    And final_temperature = 30 °C
    When the heat for the temperature change is computed
    Then an error is raised because the mass must be positive
