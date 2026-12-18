# OpenStax University Physics vol. 1, ch. 4.3 — Projectile Motion
#
# Borrowed from the exam sets:
#   * "Summer 2024" Q5 / "Exam training 10060 (PF) 2025" Q4 (re-routed from
#     ch. 3, see NotRelevant.md): candidate throws at 10, 11, 12 m/s and 40,
#     50, 60 degrees — the scriptable kernel is computing the impact range for
#     a given speed and angle (the figure matching itself is not scriptable).
#
# The launch point is at height `launch_height` above the landing level
# (default 0). Angles are measured from the horizontal; air resistance is
# ignored; g defaults to 9.81 m/s^2 and is always an explicit parameter.

Feature: Projectile motion
  A projectile launched with speed v0 at angle θ from the horizontal moves
  with constant horizontal velocity v0·cosθ and vertical motion under gravity
  v0·sinθ − g·t. The trajectory is a parabola; complementary launch angles
  (θ and 90° − θ) give the same range on level ground.

  Scenario: Time of flight, maximum height and range on level ground
    Given launch_speed = 20 m/s
    And launch_angle = 30 degree
    When the projectile motion is solved
    Then the time of flight is approximately 2.039 s
    And the peak height is approximately 5.097 m
    And the range is approximately 35.312 m

  Scenario: Position and velocity at a given time
    Given launch_speed = 20 m/s
    And launch_angle = 30 degree
    When the projectile state at t = 1 s is computed
    Then the x coordinate is approximately 17.321 m
    And the y coordinate is approximately 5.095 m
    And the horizontal velocity is approximately 17.321 m/s
    And the vertical velocity is approximately 0.19 m/s

  Scenario: Trajectory height at a horizontal position
    Given launch_speed = 20 m/s
    And launch_angle = 30 degree
    When the trajectory height at x = 17.3205 m is computed
    Then the trajectory height is approximately 5.097 m

  Scenario: Complementary launch angles give the same range
    Given launch_speed = 20 m/s
    And target_range = 35.312 m
    When the launch angles for the target range are computed
    Then the launch angles are approximately [30 degree, 60 degree]

  Scenario: Impact range of a candidate exam throw (Summer 2024 Q5)
    Given launch_speed = 10 m/s
    And launch_angle = 40 degree
    When the projectile motion is solved
    Then the range is approximately 10.039 m

  Scenario: Impact range of another candidate exam throw (Summer 2024 Q5)
    Given launch_speed = 12 m/s
    And launch_angle = 50 degree
    When the projectile motion is solved
    Then the range is approximately 14.456 m

  Scenario: Launched from a cliff
    Given launch_speed = 15 m/s
    And launch_angle = 40 degree
    And launch_height = 20 m
    When the projectile motion is solved
    Then the time of flight is approximately 3.230 s
    And the range is approximately 37.109 m

  Scenario: Fail hard when the target range is unreachable
    Given launch_speed = 10 m/s
    And target_range = 50 m
    When the launch angles for the target range are computed
    Then an error is raised because the range exceeds the maximum range

  Scenario: Fail hard on a negative launch height
    Given launch_speed = 15 m/s
    And launch_angle = 40 degree
    And launch_height = -1 m
    When the projectile motion is solved
    Then an error is raised because the launch height must not be negative
