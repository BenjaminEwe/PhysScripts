# OpenStax University Physics vol. 1, ch. 7.4 — Power

Feature: Power
  Average power is work divided by elapsed time. Instantaneous power delivered
  by a force is the dot product of force and velocity, and constant power
  multiplied by time gives the work done.

  Scenario: Average power raising a barbell
    Given work = 2943.0 J
    And elapsed_time = 3.0 s
    When the average power is computed
    Then the average power is 981.0 W

  Scenario: Instantaneous power delivered by a horizontal force
    Given force = 20.0 N
    And velocity = 8.0 m/s
    When the instantaneous power is computed
    Then the instantaneous power is 160.0 W

  Scenario: Instantaneous power from vector force and velocity
    Given force = (20.0 N, 5.0 N)
    And velocity = (8.0 m/s, 2.0 m/s)
    When the instantaneous power is computed
    Then the instantaneous power is 170.0 W

  Scenario: Work done at constant power
    Given power = 500.0 W
    And elapsed_time = 60.0 s
    When the work from constant power is computed
    Then the work from constant power is 30000.0 J

  Scenario: A nonpositive elapsed time is rejected
    Given work = 2943.0 J
    And elapsed_time = 0.0 s
    When the average power is computed
    Then an error is raised
