# OpenStax University Physics vol. 2, ch. 9.1 — Electrical Current

Feature: Electrical current is the rate of flow of charge
  The average current is I = ΔQ/Δt. The charge that flows is Q = I·t,
  and the time for a given charge is t = Q/I.

  Scenario: Average current from charge and time (Example 9.1)
    Given charge = 720 C
    And time = 4.00 s
    When the average current is computed
    Then the average current is approximately 180 A

  Scenario: Time for a given charge to flow
    Given charge = 1.00 C
    And current = 180 A
    When the time for the charge to flow is computed
    Then the time is approximately 0.00556 s

  Scenario: Charge that flows in a given time
    Given current = 5.00e-3 A
    And time = 3.00 s
    When the charge that flows is computed
    Then the charge is approximately 0.015 C

  Scenario: Current from a small charge over a short time
    Given charge = 1.00 C
    And time = 3.33 s
    When the average current is computed
    Then the average current is approximately 0.300 A

  Scenario: Fail hard on zero time
    Given charge = 10 C
    And time = 0 s
    When the average current is computed
    Then an error is raised because the time must be positive
