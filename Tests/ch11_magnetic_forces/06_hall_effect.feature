# OpenStax University Physics vol. 2, ch. 11.6 — The Hall Effect

Feature: The Hall effect
  When a current-carrying conductor of thickness t is placed in a magnetic
  field B perpendicular to the current, a transverse Hall voltage develops:
  V_H = I B / (n q t), where n is the carrier density and q is the carrier
  charge. Alternatively, V_H = v_d B d.

  Scenario: Hall voltage in a copper conductor
    Given current = 10.0 A
    And field = 0.50 T
    And carrier_density = 8.5e28 1/m^3
    And carrier_charge = 1.602e-19 C
    And thickness = 0.001 m
    When the Hall voltage is computed
    Then the Hall voltage is approximately 3.67e-7 V

  Scenario: Hall voltage from drift velocity
    Given drift_velocity = 1.0e-4 m/s
    And field = 0.50 T
    And width = 0.002 m
    When the Hall voltage from drift velocity is computed
    Then the Hall voltage is approximately 1.0e-7 V

  Scenario: Carrier density from Hall voltage
    Given current = 10.0 A
    And field = 0.50 T
    And carrier_charge = 1.602e-19 C
    And thickness = 0.001 m
    And voltage = 3.67e-7 V
    When the carrier density from the Hall voltage is computed
    Then the carrier density is approximately 8.5e28 1/m^3

  Scenario: Drift velocity from Hall voltage
    Given voltage = 1.0e-7 V
    And field = 0.50 T
    And width = 0.002 m
    When the drift velocity from the Hall voltage is computed
    Then the drift velocity is approximately 1.0e-4 m/s

  Scenario: Fail hard on zero carrier charge
    Given current = 10.0 A
    And field = 0.50 T
    And carrier_density = 8.5e28 1/m^3
    And carrier_charge = 0 C
    And thickness = 0.001 m
    When the Hall voltage is computed
    Then an error is raised because the carrier charge must be nonzero
