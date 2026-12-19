# OpenStax University Physics vol. 2, ch. 7.5 — Equipotential Surfaces and Conductors

Feature: Equipotential surfaces and conductors
  Equipotential surfaces are perpendicular to electric field lines.
  A conductor in electrostatic equilibrium is an equipotential surface.
  The potential of a conducting sphere equals that of a point charge at its center (outside).
  Inside a conductor, the potential is constant and E = 0.
  For two connected conducting spheres: V1 = V2, so q1/R1 = q2/R2.

  Scenario: Potential at the surface of a conducting sphere
    Given q = 1.0e-6 C
    And R = 0.1 m
    When the potential at the sphere surface is computed
    Then the sphere-surface potential is approximately 89880 V

  Scenario: Potential inside a conducting sphere equals surface potential
    Given q = 1.0e-6 C
    And R = 0.1 m
    When the potential inside the sphere is computed
    Then the sphere-interior potential is approximately 89880 V

  Scenario: Potential outside a conducting sphere equals point-charge potential
    Given q = 1.0e-6 C
    And R = 0.1 m
    And r = 0.2 m
    When the potential outside the sphere is computed
    Then the sphere-exterior potential is approximately 44940 V

  Scenario: Electric field inside a conductor is zero
    Given q = 1.0e-6 C
    And R = 0.1 m
    When the field inside the sphere is computed
    Then the sphere-interior field is approximately 0 V/m

  Scenario: Electric field outside a conducting sphere equals point-charge field
    Given q = 1.0e-6 C
    And R = 0.1 m
    And r = 0.2 m
    When the field outside the sphere is computed
    Then the sphere-exterior field is approximately 224700 V/m

  Scenario: Charge ratio on two connected spheres (Example from ch. 7.5)
    Given R1 = 0.05 m
    And R2 = 0.10 m
    When the charge ratio q1/q2 is computed
    Then the charge ratio is approximately 0.5

  Scenario: Surface charge density ratio on connected spheres
    Given R1 = 0.05 m
    And R2 = 0.10 m
    When the surface charge density ratio sigma1/sigma2 is computed
    Then the density ratio is approximately 2.0
