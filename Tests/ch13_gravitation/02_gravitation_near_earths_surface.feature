# OpenStax University Physics vol. 1, ch. 13.2 — Gravitation Near Earth's Surface
# Exam sources: 201705 English Exam Q3 (the planet-radius part: g = GM/R^2 with g
#               inferred from a drop test; the free-fall part is covered in the
#               ch. 3 tests, see InputProblems/NotRelevant.md)

Feature: Gravitation near a body's surface
  Near the surface of a body of mass M and radius R the gravitational field
  is g = GM/R^2; at altitude h above the surface, g = GM/(R + h)^2. Functions
  also invert these relations (radius or mass from a measured g) and give the
  mean density of a uniform body.

  Scenario: Surface gravity of Earth
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    When the surface gravity is computed
    Then the surface gravity is approximately 9.82 m/s^2

  Scenario: Radius of an unknown planet from a drop test (201705 Q3)
    Given M = 1.07e24 kg
    And h = 1.80 m
    And t_fall = 0.87 s
    When the planet radius is inferred from the drop test
    Then the inferred surface gravity is approximately 4.756 m/s^2
    And the planet radius is approximately 3.87e6 m

  Scenario: Gravity at the altitude of the ISS
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    And h = 4.00e5 m
    When the surface gravity at altitude is computed
    Then the gravity at altitude is approximately 8.69 m/s^2

  Scenario: Altitude where gravity has dropped to half its surface value
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    And g_target = 4.91 m/s^2
    When the altitude where gravity drops to the target is computed
    Then the altitude is approximately 2.64e6 m

  Scenario: Fail hard when the target gravity exceeds the surface gravity
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    And g_target = 20.0 m/s^2
    When the altitude where gravity drops to the target is computed
    Then an error is raised because the target gravity is never reached

  Scenario: Mean density of a uniform body from its surface gravity
    Given g = 9.82 m/s^2
    And R = 6.37e6 m
    When the mean density is computed
    Then the mean density is approximately 5520 kg/m^3
