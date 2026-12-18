# OpenStax University Physics vol. 1, ch. 3.3 — Average and Instantaneous Acceleration
# Exam source: Exam_training_Physics_PF_10060_2025 Q2 (braking car, mixed units)

Feature: Average and instantaneous acceleration in one dimension
  Acceleration is the time derivative of velocity; the average acceleration is
  the change in velocity divided by the elapsed time. Inputs and results carry
  units, and a zero-length interval fails hard.

  Scenario: Average acceleration from two velocities and the elapsed time
    Given v1 = 5.0 m/s
    And t1 = 0 s
    And v2 = 15.0 m/s
    And t2 = 2.0 s
    When the average acceleration over the interval is computed
    Then the average acceleration is 5.0 m/s^2

  Scenario: Average acceleration with a decrease in speed (mixed input units)
    Given v1 = 220 km/h
    And t1 = 0 s
    And v2 = 0 m/s
    And t2 = 4.60 s
    When the average acceleration over the interval is computed
    Then the average acceleration is approximately -13.29 m/s^2

  Scenario: Instantaneous acceleration of a velocity function
    Given v(t) = 3.0*t^2 m/s
    When the instantaneous acceleration at t = 2.0 s is computed
    Then the instantaneous acceleration is 12.0 m/s^2

  Scenario: Fail hard on a degenerate time interval
    Given v1 = 5.0 m/s
    And t1 = 3.0 s
    And v2 = 9.0 m/s
    And t2 = 3.0 s
    When the average acceleration over the interval is computed
    Then an error is raised because the elapsed time is zero
