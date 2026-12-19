# OpenStax University Physics vol. 2, ch. 7.3 — Calculations of Electric Potential

Feature: Electric potential from point charges, dipoles, and continuous distributions
  Potential of a point charge: V = k q / r.
  Superposition: V_total = Σ k qᵢ / rᵢ (scalar sum).
  Dipole moment: p = q·d.
  Dipole potential (far field): V = k p cos(θ) / r².
  Ring of charge (on axis): V = k Q / √(R² + z²).
  Disk of charge (on axis): V = 2πkσ(√(R² + z²) - |z|).
  Infinite line charge: V = 2kλ ln(r_ref/r), with reference at r_ref.

  Scenario: Potential of a point charge
    Given q = 5.0e-6 C
    And r = 0.3 m
    When the electric potential at the point is computed
    Then the point-charge potential is approximately 149800 V

  Scenario: Potential of a negative point charge (Example 7.10)
    Given q = -3.0e-9 C
    And r = 0.05 m
    When the electric potential at the point is computed
    Then the point-charge potential is approximately -539 V

  Scenario: Charge on a Van de Graaff sphere (Example 7.11)
    Given V = 100000 V
    And R = 0.125 m
    When the charge on the sphere is computed
    Then the sphere charge is approximately 1.39e-6 C

  Scenario: Potential from multiple point charges (superposition)
    Given q1 = 2.0e-6 C
    And r1 = 0.1 m
    And q2 = -3.0e-6 C
    And r2 = 0.2 m
    When the net electric potential is computed
    Then the net potential is approximately 44940 V

  Scenario: Dipole moment
    Given q = 1.0e-6 C
    And d = 0.02 m
    When the dipole moment is computed
    Then the dipole moment is approximately 2.0e-8 C·m

  Scenario: Potential of a dipole on its axis (far field)
    Given p = 2.0e-8 C·m
    And r = 1.0 m
    And theta = 0 degree
    When the dipole potential is computed
    Then the dipole potential is approximately 180 V

  Scenario: Potential of a dipole perpendicular to its axis
    Given p = 2.0e-8 C·m
    And r = 1.0 m
    And theta = 90 degree
    When the dipole potential is computed
    Then the dipole potential is approximately 0 V

  Scenario: Potential on the axis of a ring of charge (Example 7.14)
    Given Q = 5.0e-6 C
    And R = 0.1 m
    And z = 0.2 m
    When the potential on the ring axis is computed
    Then the ring-axis potential is approximately 201000 V

  Scenario: Potential on the axis of a uniformly charged disk (Example 7.15)
    Given sigma = 1.0e-6 C/m^2
    And R = 0.1 m
    And z = 0.05 m
    When the potential on the disk axis is computed
    Then the disk-axis potential is approximately 3490 V

  Scenario: Potential of an infinite line charge with reference (Example 7.16)
    Given lambda = 1.0e-6 C/m
    And r = 0.1 m
    And r_ref = 1.0 m
    When the potential of the infinite line is computed
    Then the infinite-line potential is approximately 41390 V

  Scenario: Potential of a finite line charge (Example 7.13)
    Given lambda = 1.0e-6 C/m
    And L = 0.2 m
    And x = 0.1 m
    When the potential of the finite line is computed
    Then the finite-line potential is approximately 15840 V
