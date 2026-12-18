# OpenStax University Physics vol. 1, ch. 5.6 — Normal force and inclines
#
# Exam/OpenStax sources: Example 5.12 "Weight on an Incline" (skier, 60.0 kg,
# slope angle 20.0°, friction given as a plain 45.0 N opposing force — the
# friction *coefficient* is ch. 6 material) and Check Your Understanding 5.8
# (250-kg gun safe pushed up a 20.0° frictionless ramp by a 1150-N parallel
# force; part b adds a 120-N friction force, again given directly).

Feature: Normal force and motion on an incline
  For a mass m on a plane inclined at theta to the horizontal, the weight
  splits into a component m*g*sin(theta) parallel to the plane and
  m*g*cos(theta) perpendicular to it. With no other vertical forces the
  normal force is N = m*g*cos(theta). The acceleration along the plane is
  (driving force - m*g*sin(theta) - opposing force)/m.

  Scenario: Normal force on a horizontal surface
    Given mass = 25.0 kg
    When the normal force is computed
    Then the normal force is approximately 245.25 N

  Scenario: Weight components on an incline (Example 5.12 skier)
    Given mass = 60.0 kg
    And angle = 20.0 degree
    When the weight components on the incline are computed
    Then the weight component parallel to the incline is approximately 201.31 N
    And the weight component perpendicular to the incline is approximately 553.10 N

  Scenario: Normal force on a frictionless incline
    Given mass = 250.0 kg
    And angle = 20.0 degree
    When the normal force is computed
    Then the normal force is approximately 2304.60 N

  Scenario: Acceleration down a frictionless incline
    Given mass = 60.0 kg
    And angle = 20.0 degree
    When the incline acceleration is computed
    Then the acceleration is approximately 3.355 m/s**2

  Scenario: Skier with a given opposing friction force
    Given mass = 60.0 kg
    And angle = 20.0 degree
    And opposing_force = 45.0 N
    When the incline acceleration is computed
    Then the acceleration is approximately 2.605 m/s**2

  Scenario: Gun safe pushed up a ramp (Check Your Understanding 5.8)
    Given mass = 250.0 kg
    And angle = 20.0 degree
    And applied_force = 1150.0 N
    When the ramp acceleration is computed
    Then the acceleration is approximately 1.245 m/s**2

  Scenario: Gun safe with a given friction force
    Given mass = 250.0 kg
    And angle = 20.0 degree
    And applied_force = 1150.0 N
    And opposing_force = 120.0 N
    When the ramp acceleration is computed
    Then the acceleration is approximately 0.765 m/s**2

  Scenario: An incline of 90 degrees or more is rejected
    Given mass = 60.0 kg
    And angle = 90.0 degree
    When the incline acceleration is computed
    Then an error is raised

  Scenario: A negative opposing force is rejected
    Given mass = 60.0 kg
    And angle = 20.0 degree
    And opposing_force = -5.0 N
    When the incline acceleration is computed
    Then an error is raised
