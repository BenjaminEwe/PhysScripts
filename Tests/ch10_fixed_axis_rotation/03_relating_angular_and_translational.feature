# OpenStax University Physics vol. 1, ch. 10.3 — Relating Angular and Translational Quantities

Feature: Angular and translational quantities
  For a point at radius r, s = r*theta, v = r*omega, a_t = r*alpha and
  a_c = r*omega^2. Tangential and centripetal accelerations are perpendicular.

  Scenario: Distance travelled on a merry-go-round
    Given radius = 5.0 m
    And angle = 50.0 radian
    When the arc length is computed
    Then the arc length is 250 m

  Scenario: Tangential speed of a centrifuge point
    Given radius = 20.0 cm
    And angular_velocity = 10000 rpm
    When the tangential speed is computed
    Then the tangential speed is approximately 209.44 m/s

  Scenario: Total acceleration of a slowing centrifuge (OpenStax Example 10.7)
    Given radius = 20.0 cm
    And initial_angular_velocity = 10000 rpm
    And final_angular_velocity = 0 rad/s
    And elapsed_time = 30.0 s
    And evaluation_time = 10.0 s
    When the total rotational acceleration is computed
    Then the tangential magnitude is approximately 6.981 m/s^2
    And the centripetal magnitude is approximately 9.748e4 m/s^2
    And the total acceleration magnitude is approximately 9.748e4 m/s^2
    And the acceleration direction is approximately -0.00410 degree

  Scenario: Centrifuge radius from the 202506 exam Q7
    Given rotational_speed = 10000 rpm
    And centripetal_acceleration = 83385 m/s^2
    When the centrifuge radius is computed
    Then the centrifuge radius is approximately 7.604 cm

  Scenario: Fail hard on a nonpositive radius
    Given radius = 0 m
    And angular_velocity = 10 rad/s
    When the tangential speed is computed
    Then an error is raised because radius must be positive
