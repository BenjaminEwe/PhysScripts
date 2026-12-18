# OpenStax University Physics vol. 1, ch. 7.3 — Work-Energy Theorem

Feature: Work-energy theorem
  The net work on a particle equals its change in kinetic energy. Given the
  initial speed and net work, the final speed follows without solving the
  equations of motion. A stopping force is the initial kinetic energy divided
  by the stopping distance.

  Scenario: Cart accelerated by a constant horizontal force
    Given mass = 20.0 kg
    And initial_speed = 0.0 m/s
    And net_work = 80.0 J
    When the final speed from the work-energy theorem is computed
    Then the work-energy final speed is approximately 2.828427 m/s

  Scenario: Final speed with a nonzero initial kinetic energy
    Given mass = 2.0 kg
    And initial_speed = 3.0 m/s
    And net_work = 9.0 J
    When the final speed from the work-energy theorem is computed
    Then the work-energy final speed is approximately 4.242641 m/s

  Scenario: Average stopping force of a car
    Given mass = 950.0 kg
    And initial_speed = 90.0 km/h
    And stopping_distance = 120.0 m
    When the average stopping force is computed
    Then the average stopping force is approximately 2473.958 N

  Scenario: Wind work on a cyclist rolling uphill
    Given mass = 70.0 kg
    And initial_speed = 45.0 km/h
    And final_speed = 30.0 km/h
    And height_change = 5.0 m
    And g = 9.82 m/s**2
    When the wind work from the work-energy theorem is computed
    Then the wind work is approximately 399.0 J

  Scenario: Thermal energy generated during a ski jump
    Given mass = 95.3 kg
    And initial_speed = 0.0 m/s
    And final_speed = 28.0 m/s
    And height_drop = 130.0 m
    And g = 9.81 m/s**2
    When the thermal energy from the work-energy theorem is computed
    Then the thermal energy is approximately 84.2 kJ

  Scenario: Fail hard when the requested final speed is unreachable
    Given mass = 1.0 kg
    And initial_speed = 1.0 m/s
    And net_work = -2.0 J
    When the final speed from the work-energy theorem is computed
    Then an error is raised because the final speed is unreachable
