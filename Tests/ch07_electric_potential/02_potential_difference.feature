# OpenStax University Physics vol. 2, ch. 7.2 — Electric Potential and Potential Difference

Feature: Electric potential, potential difference, and electron-volt
  Electric potential V = U/q (potential energy per unit charge).
  Potential difference: ΔV = V_B - V_A = ΔU/q.
  Energy: ΔU = q·ΔV.
  Electron-volt: 1 eV = 1.602e-19 J.
  Uniform field: V = E·d, so E = V/d.

  Scenario: Potential difference from potential energy change
    Given delta_U = 6.0e-6 J
    And q = 2.0e-6 C
    When the potential difference is computed
    Then the potential difference is approximately 3.0 V

  Scenario: Energy from potential difference (Example 7.4 motorcycle battery)
    Given q = 5000 C
    And delta_V = 12.0 V
    When the energy is computed
    Then the battery energy is approximately 60000 J

  Scenario: Energy from potential difference (Example 7.4 car battery)
    Given q = 60000 C
    And delta_V = 12.0 V
    When the energy is computed
    Then the battery energy is approximately 720000 J

  Scenario: Charge moved by a battery (Example 7.5 headlight)
    Given power = 30.0 W
    And delta_V = 12.0 V
    And time = 1.0 s
    When the charge moved is computed
    Then the charge moved is approximately 2.5 C

  Scenario: Number of electrons through a headlight (Example 7.5)
    Given charge = 2.5 C
    When the number of electrons is computed
    Then the electron count is approximately 1.56e19

  Scenario: Electron-volt conversion
    Given energy_eV = 100 eV
    When the energy in joules is computed
    Then the energy in joules is approximately 1.602e-17 J

  Scenario: Speed of electron accelerated through potential difference (Example 7.6)
    Given q = -1.602e-19 C
    And m = 9.109e-31 kg
    And delta_V = 100 V
    When the final speed from rest is computed
    Then the speed from rest is approximately 5.93e6 m/s

  Scenario: Maximum voltage between plates (Example 7.7)
    Given E_max = 3.0e6 V/m
    And d = 0.025 m
    When the maximum potential difference is computed
    Then the maximum potential difference is approximately 75000 V

  Scenario: Electric field between plates (Example 7.8)
    Given delta_V = 25000 V
    And d = 0.04 m
    When the uniform electric field is computed
    Then the uniform electric field is approximately 625000 V/m

  Scenario: Force on a charge in uniform field (Example 7.8)
    Given E = 625000 V/m
    And q = 1.0e-6 C
    When the force on the charge is computed
    Then the force on the charge is approximately 0.625 N

  Scenario: Potential difference from uniform field
    Given E = 1000 V/m
    And d = 0.5 m
    When the potential difference across the distance is computed
    Then the potential difference across the distance is approximately 500 V
