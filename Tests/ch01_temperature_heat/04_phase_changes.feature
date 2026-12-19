# OpenStax University Physics vol. 2, ch. 1.5 — Phase Changes
# The freezing scenario is 10060 Fysik (PG) Physics (PF) 20251222 Q10.

Feature: Phase changes
  A phase change at a fixed temperature requires Q = m*L. Freezing time also
  includes cooling the liquid to its freezing point and uses COP = Q_c/W.

  Scenario: Heat needed to melt three ice cubes
    Given mass = 0.018 kg
    And latent_heat = 334 kJ/kg
    When the phase-change heat is computed
    Then the phase-change heat is approximately 6.012 kJ

  Scenario: Mass evaporated from a known heat input
    Given heat = 2.00e3 J
    And latent_heat = 200 kJ/kg
    When the phase-change mass is computed
    Then the phase-change mass is approximately 10.0 g

  Scenario: Freeze one kilogram of water in a refrigerator
    Given mass = 1.00 kg
    And specific_heat = 4186 J/(kg*K)
    And latent_heat_fusion = 334 kJ/kg
    And initial_temperature = 20 °C
    And freezing_temperature = 0 °C
    And power = 150 W
    And cop = 2.50
    When the freezing time is computed
    Then the freezing time is approximately 18.6 minute

  Scenario: Fail hard when the liquid starts below its freezing point
    Given mass = 1.00 kg
    And specific_heat = 4186 J/(kg*K)
    And latent_heat_fusion = 334 kJ/kg
    And initial_temperature = -10 °C
    And freezing_temperature = 0 °C
    And power = 150 W
    And cop = 2.50
    When the freezing time is computed
    Then an error is raised because the initial temperature is below the freezing point
