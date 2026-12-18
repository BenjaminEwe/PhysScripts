# OpenStax University Physics vol. 1, ch. 9.7 — Rocket propulsion

Feature: Rocket propulsion
  The rocket equation gives the velocity change from ejecting exhaust at a
  relative speed. Gravity reduces the net velocity change during a finite
  burn, and thrust divided by instantaneous mass gives acceleration.

  Scenario: Thrust from the exhaust mass flow
    Given mass_flow_rate = 2.0 g/s
    And exhaust_speed = 3000.0 m/s
    When the rocket thrust is computed
    Then the rocket thrust is 6.0 N

  Scenario: Rocket equation in gravity-free space
    Given initial_mass = 1000.0 kg
    And final_mass = 400.0 kg
    And exhaust_speed = 3000.0 m/s
    When the rocket delta-v is computed
    Then the rocket delta-v is approximately 2748.872 m/s

  Scenario: Rocket equation with constant gravity
    Given initial_mass = 1000.0 kg
    And final_mass = 400.0 kg
    And exhaust_speed = 3000.0 m/s
    And burn_time = 100.0 s
    And g = 9.81 m/s**2
    When the rocket delta-v with gravity is computed
    Then the rocket delta-v with gravity is approximately 1767.872 m/s

  Scenario: Acceleration during a rocket burn
    Given initial_mass = 1000.0 kg
    And mass_flow_rate = 2.0 kg/s
    And exhaust_speed = 3000.0 m/s
    And t = 100.0 s
    And burn_time = 300.0 s
    When the rocket acceleration is computed
    Then the rocket acceleration is 7.5 m/s**2

  Scenario: Acceleration after the burn ends
    Given initial_mass = 1000.0 kg
    And mass_flow_rate = 2.0 kg/s
    And exhaust_speed = 3000.0 m/s
    And t = 400.0 s
    And burn_time = 300.0 s
    When the rocket acceleration is computed
    Then the rocket acceleration is 0.0 m/s**2

  Scenario: Final mass cannot exceed initial mass
    Given initial_mass = 400.0 kg
    And final_mass = 1000.0 kg
    And exhaust_speed = 3000.0 m/s
    When the rocket delta-v is computed
    Then an error is raised
