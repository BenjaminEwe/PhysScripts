# OpenStax University Physics vol. 1, ch. 13.1 — Newton's Law of Universal Gravitation

Feature: Newton's law of universal gravitation
  The gravitational force between two (spherically symmetric) masses is
  F = G m1 m2 / r^2, with G = 6.674e-11 N·m^2/kg^2 (the OpenStax value).
  Functions return magnitudes; r is the separation of the centres.

  Scenario: Force between Earth and the Moon
    Given m1 = 5.97e24 kg
    And m2 = 7.36e22 kg
    And r = 3.84e5 km
    When the gravitational force between the two masses is computed
    Then the gravitational force is approximately 1.99e20 N

  Scenario: Force between two everyday masses is tiny
    Given m1 = 100 kg
    And m2 = 100 kg
    And r = 1.0 m
    When the gravitational force between the two masses is computed
    Then the gravitational force is approximately 6.67e-7 N

  Scenario: Separation that produces a given force (inverse problem)
    Given m1 = 5.97e24 kg
    And m2 = 1000 kg
    And F = 1000 N
    When the separation of the two masses is computed
    Then the separation is approximately 1.996e7 m

  Scenario: Gravitational field strength of a point mass
    Given M = 5.97e24 kg
    And r = 6.77e6 m
    When the gravitational field strength is computed
    Then the gravitational field is approximately 8.69 m/s^2

  Scenario: Moon's field at Earth (units converted from km)
    Given M = 7.36e22 kg
    And r = 3.84e5 km
    When the gravitational field strength is computed
    Then the gravitational field is approximately 3.33e-5 m/s^2

  Scenario: Fail hard on a nonpositive separation
    Given m1 = 5.97e24 kg
    And m2 = 7.36e22 kg
    And r = 0 m
    When the gravitational force between the two masses is computed
    Then an error is raised because the separation must be positive
