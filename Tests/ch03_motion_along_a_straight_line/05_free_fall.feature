# OpenStax University Physics vol. 1, ch. 3.5 — Free Fall
# Exam sources: Exam_Physics_(PF)_Summer_2024 Q1 (time to hit ground; the uncertainty part
#               of that question is out of ch. 3 scope),
#               202506 Exam Q4 (two balls meeting),
#               201705 English Exam Q3 (local g from a drop test; the planet-radius part of
#               that problem belongs to ch. 13, Gravitation)

Feature: Free fall (1D vertical motion under gravity)
  The vertical axis y is positive upward. Air resistance is ignored. g is an
  explicit input (default 9.81 m/s^2; exam problems commonly use 9.82 m/s^2).
  Roots of the quadratic are returned as a list when more than one is
  mathematical, and the physical-only mode picks the meaningful one.

  Scenario: Time for a thrown stone to hit the ground
    Given h = 1.60 m
    And v0 = 4.20 m/s
    And g = 9.82 m/s^2
    When the time to reach the ground is computed
    Then the time is approximately 1.141 s
    And a single physical answer is returned

  Scenario: All mathematical roots are available on request
    Given h = 1.60 m
    And v0 = 4.20 m/s
    And g = 9.82 m/s^2
    When all roots of the fall are computed
    Then a list of 2 times is returned
    And the solution times are approximately [-0.286 s, 1.141 s]

  Scenario: Height at which two falling bodies meet
    Given v0 = 50 m/s
    And y_drop = 100 m
    And g = 9.81 m/s^2
    When the meeting point of the two balls is computed
    Then the meeting time is 2.00 s
    And the meeting height is approximately 80.4 m

  Scenario: Maximum height and time to apex
    Given v0 = 20.0 m/s
    And g = 9.81 m/s^2
    When the apex of the trajectory is computed
    Then the time to apex is approximately 2.04 s
    And the maximum height is approximately 20.39 m

  Scenario: Local gravitational acceleration from a drop test
    Given h = 1.80 m
    And t_fall = 0.87 s
    When the local gravitational acceleration is inferred
    Then the local gravitational acceleration is approximately 4.76 m/s^2

  Scenario: Fail hard when the body never reaches the requested height
    Given v0 = 5.0 m/s
    And g = 9.81 m/s^2
    And y_target = 10.0 m
    When the time to reach the height is computed
    Then an error is raised because the height is never reached
