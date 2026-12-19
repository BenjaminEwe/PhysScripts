# OpenStax University Physics vol. 2, ch. 3.3 — First Law of Thermodynamics

Feature: First Law of Thermodynamics
  The First Law ΔU = Q - W relates heat, work, and internal energy change.
  Any two of the three quantities determine the third.

  Scenario: Heat added to a gas that does work
    Given internal_energy_change = 500 J
    And work = 200 J
    When the heat is computed
    Then the heat is approximately 700 J

  Scenario: Work done by a gas with heat input
    Given internal_energy_change = 300 J
    And heat = 500 J
    When the work is computed
    Then the work is approximately 200 J

  Scenario: Internal energy change from heat and work
    Given heat = 800 J
    And work = 300 J
    When the internal energy change is computed
    Then the internal energy change is approximately 500 J

  Scenario: Heat lost by a gas
    Given internal_energy_change = -200 J
    And work = -100 J
    When the heat is computed
    Then the heat is approximately -300 J

  Scenario: Work done on a gas during compression
    Given internal_energy_change = 400 J
    And heat = 100 J
    When the work is computed
    Then the work is approximately -300 J

  Scenario: First Law with insufficient data
    Given heat = 500 J
    When the first law is solved
    Then an error is raised because insufficient data were provided

  Scenario: Contradictory First Law data
    Given internal_energy_change = 500 J
    And heat = 700 J
    And work = 300 J
    When the first law is solved
    Then an error is raised because the data are inconsistent
