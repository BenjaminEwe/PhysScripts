# OpenStax University Physics vol. 1, ch. 5.4 — Mass and Weight
#
# Exam/OpenStax sources: Example 5.8 "Clearing a Field" (a stone weighing
# 180 N is lifted with a given acceleration: weight -> mass -> applied
# force) and Check Your Understanding 5.6 (applied force 230.0 N -> what
# acceleration?). The apparent-weight scenarios are the standard elevator
# scale reading N = m(g + a) with a positive upward.

Feature: Mass, weight and apparent weight
  Weight is the gravitational force on a mass: w = m*g with a location-
  dependent g (default g = 9.81 m/s^2, Earth). Mass is intrinsic. The
  apparent weight (scale reading) of a mass with upward acceleration a in
  gravity g is N = m*(g + a); in free fall (a = -g) it is zero.

  Scenario: Weight of a mass on Earth
    Given mass = 5.0 kg
    When the weight is computed
    Then the weight is approximately 49.05 N

  Scenario: Weight on the Moon with a custom g
    Given mass = 5.0 kg
    And g = 1.62 m/s**2
    When the weight is computed
    Then the weight is approximately 8.10 N

  Scenario: Mass from a measured weight
    Given weight = 180.0 N
    When the mass from the weight is computed
    Then the mass is approximately 18.35 kg

  Scenario: Applied force lifting the stone of Example 5.8
    Given weight = 180.0 N
    And acceleration = 0.50 m/s**2
    When the lifting force is computed
    Then the lifting force is approximately 189.2 N

  Scenario: Acceleration from the applied force (Check Your Understanding 5.6)
    Given weight = 180.0 N
    And lifting_force = 230.0 N
    When the lifting acceleration is computed
    Then the acceleration is approximately 2.725 m/s**2

  Scenario: Lowering with an acceleration beyond free fall is impossible
    Given weight = 180.0 N
    And acceleration = -10.0 m/s**2
    When the lifting force is computed
    Then an error is raised

  Scenario: Apparent weight accelerating upward in an elevator
    Given mass = 70.0 kg
    And acceleration = 1.5 m/s**2
    When the apparent weight is computed
    Then the apparent weight is approximately 791.7 N

  Scenario: Apparent weight decelerating while descending
    Given mass = 70.0 kg
    And acceleration = -2.0 m/s**2
    When the apparent weight is computed
    Then the apparent weight is approximately 546.7 N

  Scenario: Apparent weight in free fall is zero
    Given mass = 70.0 kg
    And acceleration = -9.81 m/s**2
    When the apparent weight is computed
    Then the apparent weight is 0.0 N

  Scenario: Downward acceleration beyond free fall is rejected
    Given mass = 70.0 kg
    And acceleration = -10.0 m/s**2
    When the apparent weight is computed
    Then an error is raised
