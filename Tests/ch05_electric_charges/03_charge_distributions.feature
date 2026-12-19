# OpenStax University Physics vol. 2, ch. 5.5 — Calculating Electric Fields

Feature: Electric field from continuous charge distributions
  For continuous charge distributions, the field depends on the charge
  density and the geometry.  Key results include the field from an
  infinite line charge E = 2kλ/r and from an infinite plane E = σ/(2ε₀).

  Scenario: Linear charge density from total charge and length
    Given Q = 5.0e-6 C
    And L = 2.0 m
    When the linear charge density is computed
    Then the linear charge density is approximately 2.50e-6 C/m

  Scenario: Surface charge density from total charge and area
    Given Q = 1.0e-6 C
    And A = 0.5 m^2
    When the surface charge density is computed
    Then the surface charge density is approximately 2.00e-6 C/m^2

  Scenario: Volume charge density from total charge and volume
    Given Q = 2.0e-6 C
    And V = 0.1 m^3
    When the volume charge density is computed
    Then the volume charge density is approximately 2.00e-5 C/m^3

  Scenario: Field from an infinite line charge
    Given lambda = 1.0e-6 C/m
    And r = 0.1 m
    When the field from an infinite line charge is computed
    Then the field from the line charge is approximately 1.80e5 N/C

  Scenario: Field from an infinite charged plane
    Given sigma = 1.0e-6 C/m^2
    When the field from an infinite plane is computed
    Then the field from the plane is approximately 5.65e4 N/C

  Scenario: Linear charge density must be nonzero for field calculation
    Given lambda = 0 C/m
    And r = 0.1 m
    When the field from an infinite line charge is computed
    Then the field from the line charge is approximately 0 N/C

  Scenario: Fail hard on a nonpositive distance for line charge
    Given lambda = 1.0e-6 C/m
    And r = 0 m
    When the field from an infinite line charge is computed
    Then an error is raised because the distance must be positive
