# OpenStax University Physics vol. 1, ch. 3.3 — Average and Instantaneous Acceleration

Feature: Average and instantaneous acceleration in one dimension
  Acceleration is the time derivative of velocity; the average acceleration is
  the change in velocity divided by the elapsed time. Inputs and results carry
  units.

  Scenario: Average acceleration from two velocities and the elapsed time
    Given velocity v1 = 5.0 m/s at t1 = 0 s
    And velocity v2 = 15.0 m/s at t2 = 2.0 s
    When the average acceleration over the interval is computed
    Then the average acceleration is 5.0 m/s^2

  Scenario: Average acceleration with a decrease in speed (negative acceleration)
    Given velocity v1 = 220 km/h at t1 = 0 s
    And the body comes to rest v2 = 0 m/s at t2 = 4.60 s
    When the average acceleration over the interval is computed
    Then the average acceleration is -13.3 m/s^2

  Scenario: Instantaneous acceleration of a velocity function
    Given velocity as a function of time v(t) = 3.0 t^2 m/s
    When the instantaneous acceleration at t = 2.0 s is computed
    Then the acceleration is 12.0 m/s^2

  Scenario: Fail hard on a degenerate time interval
    Given v1 = 5.0 m/s at t1 = 3.0 s and v2 = 9.0 m/s at t2 = 3.0 s
    When the average acceleration over the interval is computed
    Then an error is raised because the elapsed time is zero
