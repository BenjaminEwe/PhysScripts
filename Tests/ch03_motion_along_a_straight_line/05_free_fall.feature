# OpenStax University Physics vol. 1, ch. 3.5 — Free Fall
# Exam sources: Exam_Physics_(PF)_Summer_2024 Q1 (time to hit ground, with uncertainty),
#               202506 Exam Q4 (two balls meeting), 201705 English Exam Q3 (local g from a drop test;
#               the planet-radius part of that problem belongs to ch. 13, Gravitation)

Feature: Free fall (1D vertical motion under gravity)
  Vertical axis y is positive upward by default; the user may flip it. Air
  resistance is ignored. g is an input with a default of 9.81 m/s^2 (must accept
  other local values). Roots of the quadratic are returned as a list when more
  than one is physical.

  Scenario: Time for a thrown stone to hit the ground
    Given a stone thrown vertically upward from height h = 1.60 m above ground
    And initial speed v0 = 4.20 m/s and g = 9.82 m/s^2
    When the time to reach the ground (y = 0) is computed
    Then the physical answer is approximately 1.141 s
    And the negative root (approximately -0.286 s) is not returned in physical mode

  Scenario: All mathematical roots are available on request
    Given the same stone as in the previous scenario
    When all roots of the equation of motion are requested
    Then a list containing approximately 1.141 s and -0.286 s is returned

  Scenario: Height at which two falling bodies meet
    Given a ball thrown vertically upward from the ground at v0 = 50 m/s
    And at the same instant another ball is dropped from height 100 m above the ground
    And g = 9.81 m/s^2
    When the meeting point of the two balls is computed
    Then they meet at t = 2.00 s
    And they meet at height approximately 80.4 m

  Scenario: Maximum height and time to apex
    Given a ball thrown vertically upward from the ground at v0 = 20.0 m/s with g = 9.81 m/s^2
    When the apex of the trajectory is computed
    Then the time to apex is approximately 2.04 s
    And the maximum height is approximately 20.39 m

  Scenario: Local gravitational acceleration from a drop test
    Given a stone dropped from rest at height h = 1.80 m above a planet's surface
    And it impacts the surface t = 0.87 s later
    When the local gravitational acceleration is inferred
    Then g_local is approximately 4.76 m/s^2
    # Determining the planet radius from g_local is ch. 13 functionality, out of scope here.

  Scenario: Fail hard when the body never reaches the requested height
    Given a ball thrown vertically upward at v0 = 5.0 m/s with g = 9.81 m/s^2
    When the time to reach height 10.0 m is computed
    Then an error is raised because the trajectory never reaches that height
