# OpenStax University Physics vol. 1, ch. 4.1 — Displacement and Velocity Vectors
#
# Vectors are written as tuples of components "(x, y)" or "(x, y, z)"; every
# component carries its own unit. Angles are measured from the positive x axis,
# counterclockwise positive.

Feature: Displacement and velocity vectors
  In two and three dimensions, displacement, velocity and acceleration are
  vector quantities: the displacement is the vector difference of the position
  vectors, the average velocity is the displacement divided by the elapsed
  time, and the instantaneous velocity is the time derivative of the position
  vector. The magnitude of the average velocity equals the average speed only
  when the path is a straight line.

  Scenario: Displacement vector between two positions in 2D
    Given r1 = (2 m, 3 m)
    And r2 = (8 m, -1 m)
    When the displacement vector between the positions is computed
    Then the x component is 6 m
    And the y component is -4 m
    And the magnitude is approximately 7.2111 m

  Scenario: Displacement vector in 3D
    Given r1 = (0 m, 0 m, 0 m)
    And r2 = (2 m, 3 m, 6 m)
    When the displacement vector between the positions is computed
    Then the magnitude is approximately 7.0 m

  Scenario: Average velocity vector
    Given r1 = (1 m, 2 m)
    And r2 = (9 m, 10 m)
    And t1 = 0 s
    And t2 = 2 s
    When the average velocity vector is computed
    Then the x component is 4 m/s
    And the y component is 4 m/s
    And the magnitude is approximately 5.6569 m/s

  Scenario: Direction of a vector as an angle from the +x axis
    Given r1 = (2 m, 3 m)
    And r2 = (8 m, -1 m)
    When the displacement vector between the positions is computed
    Then the direction is approximately -33.69 degree

  Scenario: Average speed on a straight-line path equals the velocity magnitude
    Given r1 = (1 m, 2 m)
    And r2 = (9 m, 10 m)
    And t1 = 0 s
    And t2 = 2 s
    When the average velocity vector is computed
    Then the magnitude is approximately 5.6569 m/s

  Scenario: Instantaneous velocity vector from a parametric position
    Given x(t) = 5*t^2 m
    And y(t) = 20*t m
    When the instantaneous velocity vector at t = 2 s is computed
    Then the x component is 20 m/s
    And the y component is 20 m/s
    And the magnitude is approximately 28.2843 m/s

  Scenario: Fail hard on a zero elapsed time
    Given r1 = (1 m, 2 m)
    And r2 = (9 m, 10 m)
    And t1 = 2 s
    And t2 = 2 s
    When the average velocity vector is computed
    Then an error is raised because the time interval must be positive

  Scenario: Fail hard on mixing 2D and 3D vectors
    Given r1 = (1 m, 2 m)
    And r2 = (1 m, 2 m, 3 m)
    When the displacement vector between the positions is computed
    Then an error is raised because the vectors must have the same dimension
