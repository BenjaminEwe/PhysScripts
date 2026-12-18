# OpenStax University Physics vol. 1, ch. 4.5 — Relative Motion in Two Dimensions
#
# The 1D upstream/downstream boat problem (202506 Q6) is already covered by the
# ch. 3 tests; the 2D river-crossing variants live here.

Feature: Relative motion in two dimensions
  Velocities transform between reference frames by vector addition:
  v_AC = v_AB + v_BC. A boat crossing a river with a straight-across heading
  is carried downstream by the current; to land straight across, the boat must
  head upstream by asin(v_current / v_boat), which is only possible when the
  boat is faster than the current.

  Scenario: Crossing with a straight-across heading
    Given boat_speed = 3 m/s
    And current_speed = 2 m/s
    And river_width = 60 m
    When the crossing with a straight-across heading is computed
    Then the crossing time is approximately 20 s
    And the drift is approximately 40 m
    And the ground speed is approximately 3.6056 m/s

  Scenario: Heading required to cross straight across
    Given boat_speed = 3 m/s
    And current_speed = 2 m/s
    And river_width = 60 m
    When the straight-across heading is computed
    Then the heading angle is approximately 41.81 degree
    And the crossing time is approximately 26.833 s

  Scenario: A boat slower than the current cannot cross straight
    Given boat_speed = 1 m/s
    And current_speed = 2 m/s
    And river_width = 60 m
    When the straight-across heading is computed
    Then an error is raised because the boat is slower than the current

  Scenario: Plane ground velocity from airspeed and wind
    Given velocity1 = (0 m/s, 200 m/s)
    And velocity2 = (20 m/s, 0 m/s)
    When the total velocity is computed
    Then the x component is 20 m/s
    And the y component is 200 m/s
    And the magnitude is approximately 200.998 m/s

  Scenario: Velocity of one object relative to another
    Given velocity1 = (5 m/s, 0 m/s)
    And velocity2 = (2 m/s, 3 m/s)
    When the relative velocity is computed
    Then the x component is 3 m/s
    And the y component is -3 m/s
    And the magnitude is approximately 4.2426 m/s

  Scenario: Fail hard on mixing 2D and 3D velocities
    Given velocity1 = (5 m/s, 0 m/s)
    And velocity2 = (2 m/s, 3 m/s, 1 m/s)
    When the total velocity is computed
    Then an error is raised because the vectors must have the same dimension
