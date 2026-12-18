# OpenStax University Physics vol. 1, ch. 4.2 — Acceleration Vector

Feature: Acceleration vector
  The average acceleration is the vector difference of the velocities divided
  by the elapsed time; the instantaneous acceleration is the time derivative of
  the velocity vector. Any acceleration can be decomposed into a tangential
  component (along the velocity, changing the speed) and a radial/centripetal
  component (perpendicular to the velocity, changing the direction):
  a_t = (a · v̂) v̂ and a_c = a − a_t.

  Scenario: Average acceleration vector
    Given v1 = (3 m/s, 4 m/s)
    And v2 = (0 m/s, 0 m/s)
    And t1 = 0 s
    And t2 = 2 s
    When the average acceleration vector is computed
    Then the x component is -1.5 m/s**2
    And the y component is -2 m/s**2
    And the magnitude is approximately 2.5 m/s**2

  Scenario: Turning at constant speed still accelerates
    Given v1 = (5 m/s, 0 m/s)
    And v2 = (0 m/s, 5 m/s)
    And t1 = 0 s
    And t2 = 1 s
    When the average acceleration vector is computed
    Then the magnitude is approximately 7.0711 m/s**2

  Scenario: Decompose an acceleration into tangential and radial parts
    Given velocity = (4 m/s, 3 m/s)
    And acceleration = (1 m/s**2, 1 m/s**2)
    When the acceleration is decomposed into tangential and radial components
    Then the tangential magnitude is approximately 1.4 m/s**2
    And the radial magnitude is approximately 0.2 m/s**2

  Scenario: Purely centripetal acceleration
    Given velocity = (5 m/s, 0 m/s)
    And acceleration = (0 m/s**2, -6.25 m/s**2)
    When the acceleration is decomposed into tangential and radial components
    Then the tangential magnitude is approximately 0 m/s**2
    And the radial magnitude is approximately 6.25 m/s**2

  Scenario: Instantaneous acceleration vector from a velocity function
    Given vx(t) = 4*t m/s
    And vy(t) = 3 m/s
    When the instantaneous acceleration vector at t = 2 s is computed
    Then the x component is 4 m/s**2
    And the y component is 0 m/s**2

  Scenario: Fail hard on mixing 2D and 3D velocities
    Given v1 = (3 m/s, 4 m/s)
    And v2 = (3 m/s, 4 m/s, 5 m/s)
    And t1 = 0 s
    And t2 = 1 s
    When the average acceleration vector is computed
    Then an error is raised because the vectors must have the same dimension
