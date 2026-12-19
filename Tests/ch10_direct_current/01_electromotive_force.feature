# OpenStax University Physics vol. 2, ch. 10.1 — Electromotive Force

Feature: EMF, internal resistance, and terminal voltage
  A real battery has an emf ε and an internal resistance r.
  The terminal voltage is V = ε − I·r. With a load resistor R,
  the current is I = ε/(R + r) and the terminal voltage is V = I·R.

  Scenario: Terminal voltage with a light load (Example 10.1a)
    Given emf = 12.00 V
    And internal_resistance = 0.100 ohm
    And load_resistance = 10.0 ohm
    When the battery circuit is solved
    Then the battery current is approximately 1.188 A
    And the terminal voltage is approximately 11.88 V

  Scenario: Terminal voltage with a heavy load (Example 10.1b)
    Given emf = 12.00 V
    And internal_resistance = 0.100 ohm
    And load_resistance = 1.00 ohm
    When the battery circuit is solved
    Then the battery current is approximately 10.91 A
    And the terminal voltage is approximately 10.91 V

  Scenario: Power dissipated by the load (Example 10.1c)
    Given emf = 12.00 V
    And internal_resistance = 0.100 ohm
    And load_resistance = 1.00 ohm
    When the battery circuit is solved
    Then the load power is approximately 119.0 W

  Scenario: Depleted battery with high internal resistance (Example 10.1d)
    Given emf = 12.00 V
    And internal_resistance = 1.00 ohm
    And load_resistance = 1.00 ohm
    When the battery circuit is solved
    Then the battery current is approximately 6.00 A
    And the terminal voltage is approximately 6.00 V
    And the load power is approximately 36.00 W

  Scenario: Solve for internal resistance from terminal voltage and current
    Given emf = 12.00 V
    And terminal_voltage = 10.0 V
    And current = 2.00 A
    When the battery circuit is solved
    Then the internal resistance is approximately 1.00 ohm

  Scenario: Solve for emf from terminal voltage, current, and internal resistance
    Given terminal_voltage = 10.0 V
    And current = 2.00 A
    And internal_resistance = 1.00 ohm
    When the battery circuit is solved
    Then the emf is approximately 12.00 V

  Scenario: Solve for load resistance from emf and current
    Given emf = 12.00 V
    And internal_resistance = 0.100 ohm
    And current = 1.00 A
    When the battery circuit is solved
    Then the load resistance is approximately 11.9 ohm
    And the terminal voltage is approximately 11.9 V

  Scenario: Fail hard on negative internal resistance
    Given emf = 12.00 V
    And internal_resistance = -0.100 ohm
    And load_resistance = 10.0 ohm
    When the battery circuit is solved
    Then an error is raised because the internal resistance must be non-negative

  Scenario: Fail hard on insufficient data
    Given emf = 12.00 V
    When the battery circuit is solved
    Then an error is raised because insufficient data was provided

  Scenario: Fail hard on contradictory data
    Given emf = 12.00 V
    And internal_resistance = 0.100 ohm
    And load_resistance = 10.0 ohm
    And current = 5.00 A
    When the battery circuit is solved
    Then an error is raised because the given data are inconsistent
