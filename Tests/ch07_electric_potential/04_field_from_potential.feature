# OpenStax University Physics vol. 2, ch. 7.4 — Determining Field from Potential

Feature: Electric field from the gradient of electric potential
  For a uniform field: E = -ΔV/Δx (magnitude E = |ΔV|/d).
  In Cartesian coordinates: E_x = -∂V/∂x, E_y = -∂V/∂y, E_z = -∂V/∂z.
  In spherical coordinates (radial): E_r = -∂V/∂r.
  The field points in the direction of decreasing potential.

  Scenario: Uniform field from potential difference (Example 7.7 inverse)
    Given delta_V = 75000 V
    And d = 0.025 m
    When the uniform electric field magnitude is computed
    Then the uniform field magnitude is approximately 3.0e6 V/m

  Scenario: Electric field of a point charge from its potential (Example 7.17)
    Given q = 5.0e-6 C
    And r = 0.3 m
    When the field from the point-charge potential is computed
    Then the point-charge field is approximately 499300 V/m

  Scenario: Electric field on the axis of a ring of charge from potential (Example 7.18)
    Given Q = 5.0e-6 C
    And R = 0.1 m
    And z = 0.2 m
    When the field on the ring axis from the potential is computed
    Then the ring-axis field is approximately 804000 V/m

  Scenario: Field points toward decreasing potential
    Given delta_V = -50 V
    And d = 0.1 m
    When the uniform electric field magnitude is computed
    Then the uniform field magnitude is approximately 500 V/m

  Scenario: Potential difference from field and distance (inverse)
    Given E = 2000 V/m
    And d = 0.05 m
    When the potential difference across the distance is computed
    Then the potential difference across the distance is approximately 100 V
