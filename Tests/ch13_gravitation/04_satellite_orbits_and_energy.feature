# OpenStax University Physics vol. 1, ch. 13.4 — Satellite Orbits and Energy

Feature: Circular satellite orbits and their energies
  For a circular orbit of radius r around a central mass M:
  v = sqrt(GM/r), T = 2 pi sqrt(r^3/GM), K = GMm/2r, U = -GMm/r and
  E = K + U = -GMm/2r (so U = -2K). The orbit radius can also be found from
  the period; the altitude is measured from the body's surface.

  Scenario: Orbital speed at the altitude of the ISS
    Given M = 5.97e24 kg
    And r = 6.77e6 m
    When the circular orbit speed is computed
    Then the circular orbit speed is approximately 7.67e3 m/s

  Scenario: Orbital period at the altitude of the ISS
    Given M = 5.97e24 kg
    And r = 6.77e6 m
    When the circular orbit period is computed
    Then the circular orbit period is approximately 92.4 minute

  Scenario: Geostationary orbit altitude (period 24 h)
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    And T = 24 hour
    When the orbit altitude from the period is computed
    Then the orbit radius is approximately 4.22e7 m
    And the orbit altitude is approximately 3.59e7 m

  Scenario: Kinetic, potential and total energy of a satellite
    Given m = 1000 kg
    And M = 5.97e24 kg
    And r = 6.77e6 m
    When the orbital energies are computed
    Then the orbital kinetic energy is approximately 2.94e10 J
    And the orbital potential energy is approximately -5.89e10 J
    And the total orbital energy is approximately -2.94e10 J

  Scenario: Fail hard on a nonpositive orbit radius
    Given M = 5.97e24 kg
    And r = 0 m
    When the circular orbit speed is computed
    Then an error is raised because the orbit radius must be positive
