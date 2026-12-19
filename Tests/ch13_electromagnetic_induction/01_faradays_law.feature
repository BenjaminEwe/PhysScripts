# OpenStax University Physics vol. 2, ch. 13.1–13.2 — Faraday's Law and Lenz's Law

Feature: Magnetic flux and Faraday's law
  The magnetic flux through a surface is Φ = B·A·cos(θ). Faraday's law gives
  the induced emf magnitude |ε| = N·|dΦ/dt|. For a uniform field perpendicular
  to a coil of area A changing at rate dB/dt: |ε| = N·A·|dB/dt|.

  Scenario: EMF induced in a square coil (Example 13.1)
    Given turns = 100
    And area = 0.0025 m^2
    And field_rate = 0.50 T/s
    When the induced emf from the field rate is computed
    Then the induced emf is approximately 0.125 volt

  Scenario: Current from induced emf (Example 13.1)
    Given emf = 0.125 volt
    And resistance = 2.0 ohm
    When the current from the induced emf is computed
    Then the induced current is approximately 0.0625 ampere

  Scenario: Field rate needed for a target heating power (Check Your Understanding 13.1)
    Given turns = 50
    And area = 0.005026548245743669 m^2
    And resistance = 2.0 ohm
    And power = 2.0 milliwatt
    When the field rate for the heating power is computed
    Then the field rate is approximately 0.25 T/s

  Scenario: EMF from flux change over time (Problem 24, 0.10 s)
    Given turns = 50
    And flux_initial = 0.008835729338221293 weber
    And flux_final = 0 weber
    And elapsed_time = 0.10 s
    When the average emf from the flux change is computed
    Then the induced emf is approximately 4.42 volt

  Scenario: EMF from flux change over time (Problem 24, 1.0 s)
    Given turns = 50
    And flux_initial = 0.008835729338221293 weber
    And flux_final = 0 weber
    And elapsed_time = 1.0 s
    When the average emf from the flux change is computed
    Then the induced emf is approximately 0.442 volt

  Scenario: EMF from flux change over time (Problem 24, 60 s)
    Given turns = 50
    And flux_initial = 0.008835729338221293 weber
    And flux_final = 0 weber
    And elapsed_time = 60 s
    When the average emf from the flux change is computed
    Then the induced emf is approximately 0.00736 volt

  Scenario: EMF in a loop with increasing field (Problem 33)
    Given turns = 1
    And flux_initial = 0 weber
    And flux_final = 0.0007853981633974482 weber
    And elapsed_time = 0.10 s
    When the average emf from the flux change is computed
    Then the induced emf is approximately 0.00785 volt

  Scenario: Magnetic flux through a surface at normal incidence
    Given field = 0.50 T
    And area = 0.01 m^2
    When the magnetic flux is computed
    Then the magnetic flux is approximately 0.005 weber

  Scenario: Magnetic flux at an angle to the surface normal
    Given field = 1.0 T
    And area = 0.5 m^2
    And angle = 60 degree
    When the magnetic flux is computed
    Then the magnetic flux is approximately 0.25 weber

  Scenario: Zero field produces zero flux and zero emf
    Given turns = 100
    And area = 0.01 m^2
    And field_rate = 0 T/s
    When the induced emf from the field rate is computed
    Then the induced emf is approximately 0 volt

  Scenario: Fail hard on negative turns
    Given turns = -10
    And area = 0.01 m^2
    And field_rate = 0.50 T/s
    When the induced emf from the field rate is computed
    Then an error is raised because the number of turns must be positive

  Scenario: Fail hard on zero area
    Given turns = 100
    And area = 0 m^2
    And field_rate = 0.50 T/s
    When the induced emf from the field rate is computed
    Then an error is raised because the area must be positive

  Scenario: Fail hard on zero elapsed time
    Given turns = 50
    And flux_initial = 0.01 weber
    And flux_final = 0 weber
    And elapsed_time = 0 s
    When the average emf from the flux change is computed
    Then an error is raised because the elapsed time must be positive
