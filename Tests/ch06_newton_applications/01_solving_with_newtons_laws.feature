# OpenStax University Physics vol. 1, ch. 6.1 — Solving Problems with Newton's Laws
#
# The setups follow the chapter's two-wire suspension, attached-block, and
# Atwood-machine examples. Pulleys and strings are ideal.

Feature: Solving problems with Newton's laws
  Connected objects are analyzed separately with Newton's second law. The
  string tension is shared by an ideal string, and the acceleration is the
  magnitude of each connected object's acceleration.

  Scenario: Symmetric wires supporting a traffic light
    Given mass = 15.0 kg
    And left_angle = 30.0 degree
    And right_angle = 30.0 degree
    When the suspended wire tensions are computed
    Then the left wire tension is approximately 147.15 N
    And the right wire tension is approximately 147.15 N

  Scenario: Block on a frictionless surface connected to a hanging block
    Given surface_mass = 5.0 kg
    And hanging_mass = 2.0 kg
    When the attached-block motion is computed
    Then the attached-block acceleration is approximately 2.802857 m/s**2
    And the attached-block tension is approximately 14.014286 N

  Scenario: Atwood machine with unequal masses
    Given mass1 = 5.0 kg
    And mass2 = 2.0 kg
    When the Atwood machine is solved
    Then the Atwood acceleration is approximately 4.204286 m/s**2
    And the Atwood tension is approximately 28.028571 N

  Scenario: Atwood machine with equal masses
    Given mass1 = 5.0 kg
    And mass2 = 5.0 kg
    When the Atwood machine is solved
    Then the Atwood acceleration is 0.0 m/s**2
    And the Atwood tension is approximately 49.05 N

  Scenario: A negative connected mass is rejected
    Given surface_mass = -5.0 kg
    And hanging_mass = 2.0 kg
    When the attached-block motion is computed
    Then an error is raised
