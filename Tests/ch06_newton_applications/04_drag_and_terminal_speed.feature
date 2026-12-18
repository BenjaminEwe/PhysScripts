# OpenStax University Physics vol. 1, ch. 6.4 — Drag Force and Terminal Speed
#
# Covers the linear, quadratic, and Stokes force laws, terminal speeds, and
# the integrated linear-drag motion of a coasting boat and a falling object.

Feature: Drag force and terminal speed
  Linear drag is b*v, quadratic drag is (1/2)*rho*C_d*A*v**2, and Stokes drag
  is 6*pi*eta*r*v. At terminal speed drag balances weight. Linear drag also
  gives exponential velocity decay and a finite limiting coasting distance.

  Scenario: Linear drag on a motorboat
    Given speed = 10.0 m/s
    And drag_coefficient = 2.0 kg/s
    When the linear drag force is computed
    Then the linear drag force is approximately 20.0 N

  Scenario: Quadratic air drag on a skydiver
    Given speed = 50.0 m/s
    And air_density = 1.2 kg/m**3
    And drag_coefficient = 0.7
    And area = 0.5 m**2
    When the quadratic drag force is computed
    Then the quadratic drag force is approximately 525.0 N

  Scenario: Stokes drag on a small sphere
    Given speed = 0.01 m/s
    And radius = 0.001 m
    And viscosity = 0.001 kg/(m*s)
    When the Stokes drag force is computed
    Then the Stokes drag force is approximately 1.884956e-7 N

  Scenario: Terminal speed with linear drag
    Given mass = 2.0 kg
    And drag_coefficient = 4.0 kg/s
    When the linear terminal speed is computed
    Then the linear terminal speed is approximately 4.905 m/s

  Scenario: Terminal speed with quadratic drag
    Given mass = 85.0 kg
    And air_density = 1.2 kg/m**3
    And drag_coefficient = 0.7
    And area = 0.5 m**2
    When the quadratic terminal speed is computed
    Then the quadratic terminal speed is approximately 63.013604 m/s

  Scenario: Terminal speed with Stokes drag
    Given mass = 0.001 kg
    And radius = 0.001 m
    And viscosity = 0.1 kg/(m*s)
    When the Stokes terminal speed is computed
    Then the Stokes terminal speed is approximately 5.204367 m/s

  Scenario: Coasting boat velocity under linear drag
    Given initial_speed = 4.0 m/s
    And drag_coefficient = 0.4 kg/s
    And mass = 10.0 kg
    And t = 10.0 s
    When the linear decay velocity is computed
    Then the linear decay velocity is approximately 2.681280 m/s

  Scenario: Coasting boat distance under linear drag
    Given initial_speed = 4.0 m/s
    And drag_coefficient = 0.4 kg/s
    And mass = 10.0 kg
    And t = 10.0 s
    When the linear decay position is computed
    Then the linear decay position is approximately 32.967995 m

  Scenario: Falling object velocity with linear drag
    Given mass = 2.0 kg
    And drag_coefficient = 4.0 kg/s
    And t = 1.0 s
    When the linear fall velocity is computed
    Then the linear fall velocity is approximately 4.241180 m/s

  Scenario: Negative speed is rejected
    Given speed = -10.0 m/s
    And drag_coefficient = 2.0 kg/s
    When the linear drag force is computed
    Then an error is raised

  Scenario: Zero drag coefficient cannot have a finite terminal speed
    Given mass = 2.0 kg
    And drag_coefficient = 0.0 kg/s
    When the linear terminal speed is computed
    Then an error is raised
