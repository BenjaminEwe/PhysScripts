# OpenStax University Physics vol. 1, ch. 15.4 — Pendulums
#
# The ruler scenario is borrowed from: 202412 - Exam.pdf, Question 4 (ruler of
# length 1.00 m pivoted at one end: I = m L^2 / 3, centre of mass at d = L/2;
# the exam's answer T = 1.64 s is the small-angle period).

Feature: Pendulums
  Simple pendulum: T = 2*pi*sqrt(L/g). Physical pendulum:
  T = 2*pi*sqrt(I/(m g d)), with d the distance from the pivot to the centre
  of mass. Torsional pendulum: T = 2*pi*sqrt(I/kappa). All formulas are the
  small-angle approximations.

  Scenario: Simple pendulum period
    Given length = 1.00 m
    When the simple pendulum period is computed
    Then the pendulum period is approximately 2.006 s

  Scenario: Pendulum on the Moon (different g)
    Given length = 1.00 m
    And g = 1.62 m/s**2
    When the simple pendulum period is computed
    Then the pendulum period is approximately 4.937 s

  Scenario: Length of a seconds pendulum (inverse problem)
    Given period = 2.00 s
    When the pendulum length is computed
    Then the pendulum length is approximately 0.994 m

  Scenario: Physical pendulum — ruler pivoted at one end (202412 Q4)
    Given moment_of_inertia = 0.3333 kg*m**2
    And mass = 1.00 kg
    And distance_to_pivot = 0.50 m
    And g = 9.82 m/s**2
    When the physical pendulum period is computed
    Then the physical pendulum period is approximately 1.64 s

  Scenario: Torsional pendulum
    Given moment_of_inertia = 0.250 kg*m**2
    And torsion_constant = 0.100 N*m/rad
    When the torsional pendulum period is computed
    Then the torsional period is approximately 9.935 s

  Scenario: Fail hard on a nonpositive pendulum length
    Given length = 0 m
    When the simple pendulum period is computed
    Then an error is raised because the length must be positive
