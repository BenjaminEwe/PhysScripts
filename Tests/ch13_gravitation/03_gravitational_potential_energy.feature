# OpenStax University Physics vol. 1, ch. 13.3 — Gravitational Potential Energy and Total Energy

Feature: Gravitational potential energy and escape speed
  With U = 0 at infinite separation, the potential energy of two masses a
  distance r apart is U = -G m1 m2 / r. Escape speed from a distance r from a
  mass M is sqrt(2GM/r). Energy conservation (K + U constant) gives the speed
  acquired in free fall between two distances; it fails hard when the body
  cannot reach the requested distance.

  Scenario: Potential energy of a satellite
    Given m1 = 5.97e24 kg
    And m2 = 1000 kg
    And r = 6.77e6 m
    When the gravitational potential energy is computed
    Then the gravitational potential energy is approximately -5.89e10 J

  Scenario: Change in potential energy lifting a satellite
    Given m1 = 5.97e24 kg
    And m2 = 1000 kg
    And r_start = 6.37e6 m
    And r_end = 6.77e6 m
    When the change in gravitational potential energy is computed
    Then the change in potential energy is approximately 3.70e9 J

  Scenario: Escape speed from Earth's surface
    Given M = 5.97e24 kg
    And R = 6.37e6 m
    When the escape speed is computed
    Then the escape speed is approximately 1.12e4 m/s

  Scenario: Escape speed from the Moon
    Given M = 7.36e22 kg
    And R = 1.74e6 m
    When the escape speed is computed
    Then the escape speed is approximately 2.38e3 m/s

  Scenario: Escape speed from a measured surface gravity
    Given g = 9.82 m/s^2
    And R = 6.37e6 m
    When the escape speed from the surface gravity is computed
    Then the escape speed is approximately 1.12e4 m/s

  Scenario: Speed gained falling inward, from energy conservation
    Given M = 5.97e24 kg
    And r_start = 1.00e7 m
    And v_start = 0 m/s
    And r_end = 6.77e6 m
    When the speed from energy conservation is computed
    Then the speed from energy conservation is approximately 6.17e3 m/s

  Scenario: Fail hard when the body cannot climb that far
    Given M = 5.97e24 kg
    And r_start = 6.77e6 m
    And v_start = 0 m/s
    And r_end = 1.00e7 m
    When the speed from energy conservation is computed
    Then an error is raised because the distance is unreachable
