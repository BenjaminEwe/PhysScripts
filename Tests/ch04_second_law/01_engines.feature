# OpenStax University Physics vol. 2, ch. 4.2-4.3 — Heat Engines, Refrigerators, Heat Pumps

Feature: Heat engines and refrigerators
  Heat engines convert heat from a hot reservoir into work.
  Refrigerators and heat pumps use work to move heat from cold to hot.

  Scenario: Heat engine efficiency
    Given q_hot = 1000 J
    And q_cold = 600 J
    When the heat engine is analyzed
    Then the work is approximately 400 J
    And the efficiency is approximately 0.4

  Scenario: Heat engine with high efficiency
    Given q_hot = 500 J
    And q_cold = 100 J
    When the heat engine is analyzed
    Then the work is approximately 400 J
    And the efficiency is approximately 0.8

  Scenario: Refrigerator coefficient of performance
    Given q_cold = 200 J
    And work = 50 J
    When the refrigerator is analyzed
    Then the q_hot is approximately 250 J
    And the cop is approximately 4

  Scenario: Heat pump coefficient of performance
    Given q_hot = 300 J
    And work = 100 J
    When the heat pump is analyzed
    Then the q_cold is approximately 200 J
    And the cop is approximately 3

  Scenario: Heat engine with insufficient data
    Given q_hot = 1000 J
    When the heat engine is analyzed
    Then an error is raised because insufficient data were provided

  Scenario: Heat engine with invalid temperatures
    Given q_hot = 100 J
    And q_cold = 200 J
    When the heat engine is analyzed
    Then an error is raised because the data are inconsistent
