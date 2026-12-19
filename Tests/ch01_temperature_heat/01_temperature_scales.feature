# OpenStax University Physics vol. 2, ch. 1.2 — Thermometers and Temperature Scales

Feature: Thermometers and temperature scales
  Temperature conversions use absolute temperatures, while a temperature
  difference is independent of the scale used to express it.

  Scenario: Room temperature in Fahrenheit
    Given temperature = 20 °C
    When the temperature is converted to fahrenheit
    Then the converted temperature is approximately 68 °F

  Scenario: Fahrenheit to Kelvin
    Given temperature = 68 °F
    When the temperature is converted to kelvin
    Then the converted temperature is approximately 293.15 K

  Scenario: Kelvin to Celsius
    Given temperature = 293.15 K
    When the temperature is converted to celsius
    Then the converted temperature is approximately 20 °C

  Scenario: A Fahrenheit temperature difference in kelvin
    Given initial_temperature = 68 °F
    And final_temperature = 212 °F
    When the temperature difference is computed
    Then the temperature difference is approximately 80 K

  Scenario: Fail hard below absolute zero
    Given temperature = -300 °C
    When the temperature is converted to kelvin
    Then an error is raised because the temperature is below absolute zero
