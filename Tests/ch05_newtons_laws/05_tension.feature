# OpenStax University Physics vol. 1, ch. 5.6 — Tension
#
# Exam source: 202412 Exam Q6 (an elevator of mass M accelerating upward
# with two people of mass m aboard: T2 = (M + 2m)(g + a); with one person
# removed T1 = (M + m)(g + a), so T2 - T1 = m(g + a)).

Feature: Tension in ropes and elevator cables
  A rope can only pull along its length. For a mass m hanging from a rope
  with upward acceleration a in gravity g, the tension is T = m*(g + a);
  at rest (a = 0) the tension equals the weight. A rope goes slack — and
  the problem has no solution — when the required tension would be
  negative, i.e. a < -g.

  Scenario: Tension holding a mass at rest
    Given mass = 5.0 kg
    When the tension is computed
    Then the tension is approximately 49.05 N

  Scenario: Tension pulling a mass upward with acceleration
    Given mass = 5.0 kg
    And acceleration = 2.0 m/s**2
    When the tension is computed
    Then the tension is approximately 59.05 N

  Scenario: Tension lowering a mass with downward acceleration
    Given mass = 5.0 kg
    And acceleration = -2.0 m/s**2
    When the tension is computed
    Then the tension is approximately 39.05 N

  Scenario: A rope goes slack below free-fall acceleration
    Given mass = 5.0 kg
    And acceleration = -10.0 m/s**2
    When the tension is computed
    Then an error is raised

  Scenario: Elevator cable with two people and with one person (202412 Q6)
    Given elevator_mass = 1200.0 kg
    And person_mass = 70.0 kg
    And acceleration = 1.2 m/s**2
    When the cable tensions with both people and with one person are computed
    Then the tension with both people is approximately 14753.4 N
    And the tension with one person is approximately 13982.7 N
    And the tension difference is approximately 770.7 N
