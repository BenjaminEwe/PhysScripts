# OpenStax University Physics vol. 1, ch. 6.3 — Centripetal Force
#
# The car case follows Example 6.15: friction supplies the centripetal force
# on an unbanked curve. Angular-velocity and banking cases exercise the other
# equivalent forms of the centripetal-force equations.

Feature: Centripetal force
  For uniform circular motion, F_c = m*v**2/r = m*omega**2*r. On a flat
  curve the required static coefficient is F_c/(m*g); a frictionless banked
  curve satisfies tan(theta) = v**2/(r*g).

  Scenario: Car rounding a flat curve
    Given mass = 900.0 kg
    And radius = 500.0 m
    And speed = 25.0 m/s
    When the centripetal force is computed
    Then the centripetal force is approximately 1125.0 N

  Scenario: Centripetal force from angular velocity
    Given mass = 2.0 kg
    And radius = 0.5 m
    And angular_velocity = 4.0 rad/s
    When the centripetal force is computed
    Then the centripetal force is approximately 16.0 N

  Scenario: Radius inferred from centripetal force
    Given force = 1125.0 N
    And mass = 900.0 kg
    And speed = 25.0 m/s
    When the circular radius from force is computed
    Then the circular radius from force is approximately 500.0 m

  Scenario: Minimum coefficient on an unbanked curve
    Given mass = 900.0 kg
    And radius = 500.0 m
    And speed = 25.0 m/s
    When the minimum static coefficient for the curve is computed
    Then the minimum static coefficient for the curve is approximately 0.127421

  Scenario: Frictionless banking angle
    Given radius = 500.0 m
    And speed = 25.0 m/s
    When the banked curve angle is computed
    Then the banked curve angle is approximately 0.126738 radian

  Scenario: Multiple descriptions of the motion are rejected
    Given mass = 900.0 kg
    And radius = 500.0 m
    And speed = 25.0 m/s
    And period = 100.0 s
    When the centripetal force is computed
    Then an error is raised

  Scenario: A negative radius is rejected
    Given mass = 900.0 kg
    And radius = -500.0 m
    And speed = 25.0 m/s
    When the centripetal force is computed
    Then an error is raised
