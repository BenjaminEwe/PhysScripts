# OpenStax University Physics vol. 1, ch. 13.6 — Tidal Forces

Feature: Tidal forces
  Across a body of radius R at distance d from a mass M, the near and far
  sides differ in gravitational acceleration by approximately
  a_tide = 2 G M R / d^3 (R << d). The Roche limit is the distance at which a
  satellite of density rho_s orbiting a planet of radius R_p and density
  rho_p is torn apart: d = 2.44 R_p (rho_p / rho_s)^(1/3).

  Scenario: Tidal acceleration across Earth due to the Moon
    Given M = 7.36e22 kg
    And d = 3.84e8 m
    And R = 6.37e6 m
    When the tidal acceleration is computed
    Then the tidal acceleration is approximately 1.10e-6 m/s^2

  Scenario: Tidal acceleration across Earth due to the Sun
    Given M = 1.99e30 kg
    And d = 1.496e11 m
    And R = 6.37e6 m
    When the tidal acceleration is computed
    Then the tidal acceleration is approximately 5.05e-7 m/s^2

  Scenario: Roche limit of a low-density satellite around Earth
    Given R = 6.37e6 m
    And rho_planet = 5520 kg/m^3
    And rho_satellite = 1000 kg/m^3
    When the Roche limit is computed
    Then the Roche limit is approximately 2.75e7 m

  Scenario: Fail hard on a nonpositive distance
    Given M = 7.36e22 kg
    And d = 0 m
    And R = 6.37e6 m
    When the tidal acceleration is computed
    Then an error is raised because the distance must be positive
