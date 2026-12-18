# OpenStax University Physics vol. 1, ch. 4.4 — Uniform Circular Motion
#
# Borrowed from the exam sets:
#   * 202506 Exam Q7: a centrifuge rotates at 10000 rpm and the centripetal
#     acceleration at the rotor's edge is 8500 g; the rotor radius is asked
#     (answer C: 7.6 cm).

Feature: Uniform circular motion
  For uniform circular motion of radius r, the relations v = ω·r,
  ω = 2π/T = 2πf and a_c = v²/r = ω²·r hold; a_c always points toward the
  centre. Angular velocity may be given as a period, a frequency, or a
  rotational speed in rpm.

  Scenario: Centrifuge rotor radius (202506 Q7)
    Given rotational_speed = 10000 rpm
    And centripetal_acceleration = 83385 m/s**2
    When the circular motion is solved
    Then the radius is approximately 0.07604 m

  Scenario: Car on a curve
    Given radius = 50 m
    And speed = 25 m/s
    When the circular motion is solved
    Then the centripetal acceleration is approximately 12.5 m/s**2
    And the circular period is approximately 12.566 s
    And the angular velocity is approximately 0.5 rad/s

  Scenario: From the period to speed and acceleration
    Given radius = 1.5 m
    And period = 2 s
    When the circular motion is solved
    Then the angular velocity is approximately 3.1416 rad/s
    And the circular speed is approximately 4.712 m/s
    And the centripetal acceleration is approximately 14.804 m/s**2

  Scenario: A point on the equator (Earth's rotation)
    Given radius = 6371 km
    And period = 24 h
    When the circular motion is solved
    Then the circular speed is approximately 463.3 m/s
    And the centripetal acceleration is approximately 0.0337 m/s**2

  Scenario: Rotational speed in rpm
    Given radius = 0.15 m
    And rotational_speed = 33.3333 rpm
    When the circular motion is solved
    Then the angular velocity is approximately 3.4907 rad/s
    And the circular speed is approximately 0.5236 m/s

  Scenario: Fail hard when the radius is not positive
    Given radius = -1 m
    And speed = 5 m/s
    When the circular motion is solved
    Then an error is raised because the radius must be positive

  Scenario: Fail hard when neither speed nor angular velocity is given
    Given radius = 5 m
    When the circular motion is solved
    Then an error is raised because the motion is underdetermined
