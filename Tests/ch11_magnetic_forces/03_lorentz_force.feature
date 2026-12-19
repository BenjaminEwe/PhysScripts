# OpenStax University Physics vol. 2, ch. 11.3 — Motion of a Charged Particle in a Magnetic Field

Feature: Lorentz force and circular motion of a charged particle
  A charged particle moving perpendicular to a uniform magnetic field
  experiences a force F = |q| v B and moves in a circle of radius
  r = mv/(|q|B) with period T = 2πm/(|q|B).

  Scenario: Force on a proton moving perpendicular to a magnetic field
    Given charge = 1.602e-19 C
    And speed = 2.0e6 m/s
    And field = 0.50 T
    When the magnetic force on the moving charge is computed
    Then the magnetic force is approximately 1.602e-13 N

  Scenario: Force on an electron moving perpendicular to a magnetic field
    Given charge = -1.602e-19 C
    And speed = 1.0e7 m/s
    And field = 0.10 T
    When the magnetic force on the moving charge is computed
    Then the magnetic force is approximately 1.602e-13 N

  Scenario: Radius of circular path for a proton
    Given mass = 1.673e-27 kg
    And speed = 2.0e6 m/s
    And charge = 1.602e-19 C
    And field = 0.50 T
    When the radius of the circular path is computed
    Then the circular path radius is approximately 0.0418 m

  Scenario: Period of circular motion is independent of speed
    Given mass = 9.109e-31 kg
    And charge = -1.602e-19 C
    And field = 0.10 T
    When the period of circular motion is computed
    Then the circular motion period is approximately 3.58e-8 s

  Scenario: Speed from radius of circular path
    Given mass = 1.673e-27 kg
    And radius = 0.0418 m
    And charge = 1.602e-19 C
    And field = 0.50 T
    When the speed from the circular path radius is computed
    Then the charged particle speed is approximately 2.0e6 m/s

  Scenario: Charge-to-mass ratio from radius
    Given radius = 0.0418 m
    And speed = 2.0e6 m/s
    And field = 0.50 T
    When the charge-to-mass ratio is computed
    Then the charge-to-mass ratio is approximately 9.57e7 C/kg

  Scenario: Fail hard on zero charge for radius
    Given mass = 1.673e-27 kg
    And speed = 2.0e6 m/s
    And charge = 0 C
    And field = 0.50 T
    When the radius of the circular path is computed
    Then an error is raised because the charge must be nonzero

  Scenario: Fail hard on negative field
    Given charge = 1.602e-19 C
    And speed = 2.0e6 m/s
    And field = -0.50 T
    When the magnetic force on the moving charge is computed
    Then an error is raised because the field must be nonnegative
