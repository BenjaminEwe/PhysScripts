# OpenStax University Physics vol. 2, ch. 1.3 — Thermal Expansion

Feature: Thermal expansion
  Linear and area expansion use the coefficient of linear expansion alpha.
  Volume expansion uses the coefficient of volume expansion beta. Thermal
  stress is reported as a magnitude for a fully constrained object.

  Scenario: Linear expansion of a steel span
    Given length = 1275 m
    And linear_coefficient = 12e-6 1/K
    And initial_temperature = 0 °C
    And final_temperature = 40 °C
    When the linear expansion is computed
    Then the linear expansion is approximately 0.612 m
    When the final length is computed
    Then the final length is approximately 1275.612 m

  Scenario: Area expansion of a metal plate
    Given area = 2.00 m**2
    And linear_coefficient = 23e-6 1/K
    And initial_temperature = 20 °C
    And final_temperature = 50 °C
    When the area expansion is computed
    Then the area expansion is approximately 0.00276 m**2
    When the final area is computed
    Then the final area is approximately 2.00276 m**2

  Scenario: Volume expansion of a liquid
    Given volume = 1.00 L
    And volume_coefficient = 207e-6 1/K
    And initial_temperature = 20 °C
    And final_temperature = 50 °C
    When the volume expansion is computed
    Then the volume expansion is approximately 6.21e-6 m**3
    When the final volume is computed
    Then the final volume is approximately 0.00100621 m**3

  Scenario: Thermal stress in a constrained block
    Given young_modulus = 30.0 gigapascal
    And linear_coefficient = 12e-6 1/K
    And initial_temperature = 0 °C
    And final_temperature = 40 °C
    When the thermal stress is computed
    Then the thermal stress is approximately 14.4 megapascal

  Scenario: Fail hard on a negative expansion coefficient
    Given length = 1.00 m
    And linear_coefficient = -1e-6 1/K
    And initial_temperature = 0 °C
    And final_temperature = 40 °C
    When the linear expansion is computed
    Then an error is raised because the linear coefficient must be nonnegative
