# OpenStax University Physics vol. 2, ch. 9.5 — Electrical Energy and Power

Feature: Electric power and energy
  Electric power is P = V·I = I²R = V²/R. The energy used is E = P·t.
  The kilowatt-hour is 1 kW·h = 3.6e6 J.

  Scenario: Power consumed by a motor (Example 9.9a)
    Given voltage = 115 V
    And current = 20.00 A
    When the electric power is computed
    Then the power is approximately 2300 W

  Scenario: Power dissipated by a resistor from current and resistance
    Given current = 2.0 A
    And resistance = 10.0 ohm
    When the power dissipated is computed from current and resistance
    Then the power is approximately 40.0 W

  Scenario: Power dissipated by a resistor from voltage and resistance
    Given voltage = 120 V
    And resistance = 60.0 ohm
    When the power dissipated is computed from voltage and resistance
    Then the power is approximately 240 W

  Scenario: Energy used over a time interval
    Given power = 100 W
    And time = 5.0 h
    When the electrical energy is computed
    Then the energy is approximately 1.8e6 J

  Scenario: Energy in kilowatt-hours
    Given power = 100 W
    And time = 10.0 h
    When the energy in kilowatt-hours is computed
    Then the energy is approximately 1.0 kW*h

  Scenario: Maximum voltage for a power-rated resistor (Problem 56)
    Given resistance = 100 ohm
    And max_power = 0.50 W
    When the maximum voltage is computed
    Then the maximum voltage is approximately 7.07 V

  Scenario: Current from power and voltage
    Given power = 60 W
    And voltage = 120 V
    When the current is computed from power and voltage
    Then the current is approximately 0.5 A

  Scenario: Resistance from power and voltage
    Given power = 100 W
    And voltage = 120 V
    When the resistance is computed from power and voltage
    Then the resistance is approximately 144 ohm

  Scenario: Fail hard on negative power
    Given voltage = 120 V
    And current = -2.0 A
    When the electric power is computed
    Then an error is raised because the current must be nonnegative
