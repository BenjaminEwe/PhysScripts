# OpenStax University Physics vol. 2, ch. 2.2 — Pressure, Temperature, and RMS Speed

Feature: Molecular mass, thermal motion, and collision scales
  Molecular calculations relate macroscopic gas measurements to molecular mass,
  average kinetic energy, RMS speed, partial pressure, and mean free path.

  Scenario: Molecular mass of nitrogen
    Given molar_mass = 28.0 g/mol
    When the molecular mass is computed
    Then the molecular mass is approximately 4.65e-26 kg

  Scenario: Average energy and RMS speed of nitrogen molecules
    Given temperature = 20 °C
    And molar_mass = 28.0 g/mol
    When the molecular motion state is solved
    Then the average molecular kinetic energy is approximately 6.07e-21 J
    And the rms molecular speed is approximately 511 m/s

  Scenario: Average molecular kinetic energy depends only on temperature
    Given temperature = 300 K
    When the average molecular kinetic energy is computed
    Then the average molecular kinetic energy is approximately 6.21e-21 J

  Scenario: Temperature required for helium escape speed
    Given rms_speed = 11.1 km/s
    And molecular_mass = 6.64e-27 kg
    When the temperature from RMS speed is computed
    Then the temperature from RMS speed is approximately 1.98e4 K

  Scenario: Mole fraction from a partial pressure
    Given total_pressure = 1 standard_atmosphere
    And partial_pressure = 470 pascal
    When the mole fraction is computed
    Then the mole fraction is approximately 0.00464

  Scenario: Relative humidity from saturation pressures
    Given dew_point_saturation_pressure = 1228 pascal
    And air_saturation_pressure = 2338 pascal
    When the relative humidity is computed
    Then the relative humidity is approximately 0.525

  Scenario: Mean free path and mean free time of argon
    Given pressure = 1 standard_atmosphere
    And temperature = 273 K
    And molecular_radius = 1.00e-10 m
    And molar_mass = 39.9 g/mol
    When the argon mean free path and time are computed
    Then the mean free path is approximately 2.09e-7 m
    And the mean free time is approximately 5.07e-10 s

  Scenario: Absolute zero cannot produce a molecular speed
    Given temperature = -273.15 °C
    And molar_mass = 28.0 g/mol
    When the RMS molecular speed is computed
    Then an error is raised because temperature must be above absolute zero

  Scenario: Molecular mass must be positive
    Given temperature = 300 K
    And molar_mass = 0 g/mol
    When the RMS molecular speed is computed
    Then an error is raised because molar mass must be positive
