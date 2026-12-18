# OpenStax University Physics vol. 1, ch. 3.1 — Position, Displacement, and Average Velocity
# Exam sources: 202412 Exam Q2 (average velocity with uncertainty),
#               201705 English Exam Q2 (mean-of-endpoints property)

Feature: Position, displacement, distance traveled and average velocity in one dimension
  All inputs and results carry units (SI or convertible). The positive direction
  is defined by the user through the signs of the inputs. The tool must fail hard
  on physically invalid input rather than guess.

  Scenario: Total displacement vs. distance traveled for a multi-leg trip
    Given a body moves +2.0 m along a line, then -4.0 m along the same line
    When the displacement and the distance traveled are computed
    Then the total displacement is -2.0 m
    And the magnitude of the displacement is 2.0 m
    And the total distance traveled is 6.0 m

  Scenario: Average velocity from two positions and the elapsed time
    Given position x1 = 30.0 m at time t1 = 2.0 s
    And position x2 = 10.0 m at time t2 = 7.0 s
    When the average velocity over the interval is computed
    Then the average velocity is -4.0 m/s

  Scenario: Average velocity with input uncertainties propagated to the result
    Given two objects each travel the same distance L = 10.00 m with uncertainty 0.10 m
    And the first object covers it in t1 = 2 s and the second in t2 = 5 s (negligible uncertainty)
    When the average velocity of the two objects is computed with uncertainty propagation
    Then the average velocity is 3.50 m/s
    And the uncertainty on the average velocity is 0.035 m/s

  Scenario: Mean-of-endpoints shortcut holds for constant acceleration
    Given a body with constant acceleration a = 2.0 m/s^2, v0 = 0 m/s over t = 2.0 s
    When the average velocity over the interval is computed
    Then the average velocity is 2.0 m/s
    And the average velocity equals (v0 + v)/2 = (0 + 4.0)/2

  Scenario: Mean-of-endpoints shortcut must not be applied to non-constant acceleration
    Given a body with position x(t) = t^3 m
    When the average velocity over t = 0 s to t = 2.0 s is computed from x(t)
    Then the average velocity is 4.0 m/s
    And the result must not equal (v(0) + v(2.0))/2 = 6.0 m/s

  Scenario: Fail hard on a degenerate or invalid time interval
    Given x1 = 30.0 m at t1 = 5.0 s and x2 = 10.0 m at t2 = 5.0 s
    When the average velocity over the interval is computed
    Then an error is raised because the elapsed time is zero

  # Source: 202506 Exam Q5. Relative velocity along a line (formally treated in OpenStax
  # ch. 4.5, but solvable with ch. 3 average-velocity reasoning).
  Scenario: Boat speed relative to the water from up- and downstream travel times
    Given a river current of speed v0 and a boat with speed v relative to the water
    And the boat covers a distance L downstream (with the current) in time T
    And the boat covers the same distance L upstream (against the current) in time 2T
    When the boat's speed relative to the water is computed
    Then v = 3 v0
