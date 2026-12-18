# OpenStax University Physics vol. 1, ch. 13.5 — Kepler's Laws of Planetary Motion
# Exam sources: Exam_training_Physics_PF_10060_2025 Q10 (distance from a planet
#               to its star from the orbital period, Kepler's third law)

Feature: Kepler's laws of planetary motion
  Kepler's first law (orbits are ellipses) is geometry, not computation; the
  scriptable content is the third law, T^2 = 4 pi^2 a^3 / (G (M + m)), the
  second law expressed as the constant areal velocity dA/dt = r v_perp / 2,
  and the vis-viva equation v^2 = GM (2/r - 1/a) for the speed at distance r
  on an elliptical orbit of semi-major axis a.

  Scenario: Planet–star distance from the orbital period (10060_2025 Q10)
    Given M = 2.43e29 kg
    And m = 5.97e24 kg
    And T = 1039 day
    When the semi-major axis is computed
    Then the semi-major axis is approximately 1.49e11 m

  Scenario: Orbital period of Mars from its semi-major axis
    Given M = 1.99e30 kg
    And a = 2.28e11 m
    When the orbital period from the semi-major axis is computed
    Then the orbital period is approximately 5.94e7 s

  Scenario: Vis-viva speed at 1 AU on a Mars-like orbit
    Given M = 1.99e30 kg
    And a = 2.28e11 m
    And r = 1.496e11 m
    When the vis-viva speed is computed
    Then the vis-viva speed is approximately 3.45e4 m/s

  Scenario: Areal velocity (Kepler's second law)
    Given r = 1.496e11 m
    And v_perp = 2.98e4 m/s
    When the areal velocity is computed
    Then the areal velocity is approximately 2.23e15 m^2/s

  Scenario: Fail hard when the requested radius is outside the orbit
    Given M = 1.99e30 kg
    And a = 2.28e11 m
    And r = 5.00e11 m
    When the vis-viva speed is computed
    Then an error is raised because the radius lies outside the orbit
