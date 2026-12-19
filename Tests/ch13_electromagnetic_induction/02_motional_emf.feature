# OpenStax University Physics vol. 2, ch. 13.3 — Motional Emf

Feature: Motional emf
  A conductor moving through a magnetic field has an emf induced along it.
  For a rod of length l moving at speed v perpendicular to a uniform field B:
  ε = B·l·v. For a rod rotating about one end: ε = ½·B·ω·r².
  For a coil rotating in a field: ε = N·B·A·ω·sin(ωt), peak ε₀ = N·B·A·ω.

  Scenario: Motional emf in a rod (Check Your Understanding 13.5)
    Given field = 1.5 T
    And length = 10 cm
    And speed = 10 m/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 1.5 volt

  Scenario: Motional emf in a small rod in Earth's field
    Given field = 50e-6 T
    And length = 1.0 m
    And speed = 3.0 m/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 0.00015 volt

  Scenario: Tethered satellite motional emf (Example 13.4)
    Given field = 50e-6 T
    And length = 20.0 km
    And speed = 7.80 km/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 7800 volt

  Scenario: Car antenna motional emf (Problem 37)
    Given field = 50e-6 T
    And length = 1.0 m
    And speed = 27.77777777777778 m/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 0.00139 volt

  Scenario: Rod moving perpendicular to a strong field (Problem 43)
    Given field = 0.25 T
    And length = 25 cm
    And speed = 5.0 m/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 0.3125 volt

  Scenario: EMF along a rotating rod (Example 13.5)
    Given field = 0.50 T
    And radius = 0.10 m
    And angular_velocity = 10 rad/s
    When the motional emf in the rotating rod is computed
    Then the motional emf is approximately 0.025 volt

  Scenario: Peak emf of a rotating coil (Example 13.6)
    Given field = 0.80 T
    And area = 0.007853981633974483 m^2
    And turns = 200
    And angular_velocity = 62.83185307179586 rad/s
    When the peak emf of the rotating coil is computed
    Then the peak emf is approximately 78.88 volt

  Scenario: Instantaneous emf of a rotating coil at t = 0
    Given field = 0.80 T
    And area = 0.007853981633974483 m^2
    And turns = 200
    And angular_velocity = 62.83185307179586 rad/s
    And time = 0 s
    When the instantaneous emf of the rotating coil is computed
    Then the instantaneous emf is approximately 0 volt

  Scenario: Zero speed produces zero motional emf
    Given field = 1.0 T
    And length = 1.0 m
    And speed = 0 m/s
    When the motional emf in the rod is computed
    Then the motional emf is approximately 0 volt

  Scenario: Fail hard on negative length
    Given field = 1.0 T
    And length = -1.0 m
    And speed = 5.0 m/s
    When the motional emf in the rod is computed
    Then an error is raised because the length must be positive

  Scenario: Fail hard on negative field
    Given field = -1.0 T
    And length = 1.0 m
    And speed = 5.0 m/s
    When the motional emf in the rod is computed
    Then an error is raised because the field must be nonnegative
