# OpenStax University Physics vol. 2, ch. 9.4 — Ohm's Law

Feature: Ohm's law relates voltage, current, and resistance
  V = I·R. Any two of the three quantities determine the third.

  Scenario: Resistance from voltage and current (Example 9.8a)
    Given voltage = 9.00 V
    And current = 3.00e-3 A
    When the resistance is computed from Ohm's law
    Then the resistance is approximately 3000 ohm

  Scenario: Current from voltage and resistance (Problem 50)
    Given voltage = 1.5 V
    And resistance = 10.0 ohm
    When the current is computed from Ohm's law
    Then the current is approximately 0.15 A

  Scenario: Voltage from current and resistance
    Given current = 0.50 A
    And resistance = 40.0 ohm
    When the voltage is computed from Ohm's law
    Then the voltage is approximately 20.0 V

  Scenario: Current through a heated resistor (Example 9.8b)
    Given voltage = 9.00 V
    And resistance0 = 3000 ohm
    And temp_coeff = -0.0005 1/K
    And temp0 = 20 °C
    And temperature = 50 °C
    When the current through the heated resistor is computed
    Then the current is approximately 2.96e-3 A

  Scenario: Solve Ohm's law with all three given (verification)
    Given voltage = 12.0 V
    And current = 2.0 A
    And resistance = 6.0 ohm
    When the Ohm's law state is solved
    Then the solution is consistent

  Scenario: Fail hard on zero resistance for current
    Given voltage = 10 V
    And resistance = 0 ohm
    When the current is computed from Ohm's law
    Then an error is raised because the resistance must be positive
