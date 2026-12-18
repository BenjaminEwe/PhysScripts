# OpenStax University Physics vol. 1, ch. 3.1 — Position, Displacement, and Average Velocity
# Exam sources: 202412 Exam Q2 (average velocity with uncertainty; quadrature propagation
#               gives option D), 201705 English Exam Q2 (mean-of-endpoints property),
#               202506 Exam Q5 (boat in a river)

Feature: Position, displacement, distance traveled and average velocity in one dimension
  All inputs and results carry units. The positive direction is defined by the
  signs of the inputs. Invalid input fails hard instead of guessing.

  Scenario: Total displacement vs. distance traveled for a multi-leg trip
    Given displacement_legs = [+2.0 m, -4.0 m]
    When the displacement and the distance traveled are computed
    Then the total displacement is -2.0 m
    And the displacement magnitude is 2.0 m
    And the distance traveled is 6.0 m

  Scenario: Average velocity from two positions and the elapsed time
    Given x1 = 30.0 m
    And t1 = 2.0 s
    And x2 = 10.0 m
    And t2 = 7.0 s
    When the average velocity over the interval is computed
    Then the average velocity is -4.0 m/s
    And the average speed is 4.0 m/s

  Scenario: Average velocity with input uncertainties propagated to the result
    Given L = 10.00 ± 0.10 m
    And t1 = 2 s
    And t2 = 5 s
    When the average velocity of the two objects is computed with uncertainty propagation
    Then the average velocity is 3.50 m/s
    And the uncertainty on the average velocity is approximately 0.027 m/s

  Scenario: Mean-of-endpoints shortcut holds for constant acceleration
    Given v0 = 0 m/s
    And a = 2.0 m/s^2
    And t = 2.0 s
    When the average velocity is computed from the constant-acceleration motion
    Then the average velocity is 2.0 m/s
    And the average velocity equals the mean of v0 and v

  Scenario: Mean-of-endpoints shortcut must not be applied to non-constant acceleration
    Given x(t) = t^3 m
    When the average velocity over t = 0 s to t = 2.0 s is computed
    Then the average velocity is 4.0 m/s
    And the average velocity is not 6.0 m/s

  Scenario: Fail hard on a degenerate time interval
    Given x1 = 30.0 m
    And t1 = 5.0 s
    And x2 = 10.0 m
    And t2 = 5.0 s
    When the average velocity over the interval is computed
    Then an error is raised because the elapsed time is zero

  # Source: 202506 Exam Q5. Relative velocity along a line (formally ch. 4.5, but solvable
  # with ch. 3 average-velocity reasoning). The answer is v = 3 v0 whenever t_up = 2 t_down.
  Scenario: Boat speed relative to the water from up- and downstream travel times
    Given v_current = 2.0 m/s
    And t_downstream = 3.0 s
    And t_upstream = 6.0 s
    When the boat's speed relative to the water is computed
    Then the boat speed is 6.0 m/s
