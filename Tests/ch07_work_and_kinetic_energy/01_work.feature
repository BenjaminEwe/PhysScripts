# OpenStax University Physics vol. 1, ch. 7.1 — Work
#
# The constant-force setup follows Example 7.1. The spring and variable-force
# scenarios cover the position-dependent work in Sections 7.1 and 7.2.

Feature: Work done by forces
  Work is the line integral of force along displacement. A constant force uses
  the dot product of its magnitude and displacement; a spring force depends
  only on the initial and final positions. Work done by kinetic friction is
  negative when the object moves along the surface.

  Scenario: Constant force pushing a lawn mower at an angle
    Given force = 75.0 N
    And displacement = 25.0 m
    And angle = 30.0 degree
    When the work of a constant force is computed
    Then the work is approximately 1623.798 J

  Scenario: Work from a vector force and displacement
    Given force = (30.0 N, 40.0 N)
    And displacement = (2.0 m, 1.0 m)
    When the work of a vector force is computed
    Then the work is 100.0 J

  Scenario: Gravity does positive work when a book moves downward
    Given weight = 20.0 N
    And vertical_displacement = -1.0 m
    When the work of gravity is computed
    Then the work is 20.0 J

  Scenario: Kinetic friction over a two-segment path
    Given normal_force = 1000.0 N
    And coefficient = 0.6
    And path_length = 4.0 m
    When the work of friction is computed
    Then the work is approximately -2400.0 J

  Scenario: Spring constant inferred from work required to stretch it
    Given work_required = 0.54 J
    And stretch = 6.0 cm
    When the spring constant is inferred from the work
    Then the spring constant is 300.0 N/m

  Scenario: Additional work required to stretch a spring from 6 cm to 12 cm
    Given spring_constant = 300.0 N/m
    And initial_position = 6.0 cm
    And final_position = 12.0 cm
    When the work required to stretch the spring is computed
    Then the spring work is approximately 1.62 J

  Scenario: Work done by a linearly varying force
    Given force(x) = 2.0*x N
    And initial_position = 0.0 m
    And final_position = 3.0 m
    When the work of a variable force is computed
    Then the work is approximately 9.0 J

  Scenario: A negative mass-like force magnitude is rejected
    Given force = -75.0 N
    And displacement = 25.0 m
    And angle = 30.0 degree
    When the work of a constant force is computed
    Then an error is raised
