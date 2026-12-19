# OpenStax University Physics vol. 2, ch. 3.4 — Thermodynamic Processes

Feature: Thermodynamic processes for ideal gases
  Isobaric, isochoric, isothermal, and adiabatic processes for ideal gases.

  Scenario: Isobaric expansion of a monatomic gas
    Given pressure = 100000 pascal
    And initial_volume = 0.001 m^3
    And final_volume = 0.002 m^3
    And amount = 1 mol
    And degrees_of_freedom = 3
    When the isobaric process is analyzed
    Then the work is approximately 100 J
    And the internal energy change is approximately 150 J
    And the heat is approximately 250 J

  Scenario: Isochoric heating of a diatomic gas
    Given pressure_initial = 100000 pascal
    And pressure_final = 200000 pascal
    And amount = 1 mol
    And degrees_of_freedom = 5
    And initial_volume = 0.001 m^3
    When the isochoric process is analyzed
    Then the work is approximately 0 J
    And the internal energy change is approximately 250 J
    And the heat is approximately 250 J

  Scenario: Isothermal expansion of an ideal gas
    Given amount = 1 mol
    And temperature = 300 K
    And initial_volume = 0.001 m^3
    And final_volume = 0.002 m^3
    And degrees_of_freedom = 3
    When the isothermal process is analyzed
    Then the work is approximately 1729 J
    And the internal energy change is approximately 0 J
    And the heat is approximately 1729 J

  Scenario: Adiabatic expansion of a monatomic gas
    Given amount = 1 mol
    And degrees_of_freedom = 3
    And initial_temperature = 300 K
    And final_temperature = 200 K
    When the adiabatic process is analyzed
    Then the work is approximately 1247 J
    And the heat is approximately 0 J
    And the internal energy change is approximately -1247 J

  Scenario: Constant pressure work calculation
    Given pressure = 101325 pascal
    And initial_volume = 0.0224 m^3
    And final_volume = 0.0448 m^3
    When the constant pressure work is computed
    Then the work is approximately 2270 J

  Scenario: Isothermal work calculation
    Given amount = 2 mol
    And temperature = 273 K
    And initial_volume = 0.0224 m^3
    And final_volume = 0.0448 m^3
    When the isothermal work is computed
    Then the work is approximately 3147 J
