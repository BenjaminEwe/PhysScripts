# OpenStax University Physics vol. 2, ch. 1.6 — Mechanisms of Heat Transfer
# The saucepan scenario is 202506 Exam Q15. The composite rod scenario is
# 201705 English Exam Q13; its figure-independent numerical data are explicit.

Feature: Mechanisms of heat transfer
  Conduction through layered slabs uses thermal resistances in series.
  Convection uses Newton's law of cooling, and radiation uses the net
  Stefan-Boltzmann exchange with the surroundings.

  Scenario: Conduction through a saucepan base
    Given thermal_conductivity = 50.2 W/(m*K)
    And area = 7.854e-3 m**2
    And thickness = 2.00 cm
    And hot_temperature = 150 °C
    And cold_temperature = 25 °C
    And elapsed_time = 1 s
    When the conduction power is computed
    Then the conduction power is approximately 2.46e3 W
    When the conduction heat is computed
    Then the conduction heat is approximately 2.46e3 J

  Scenario: Nitrogen evaporated by a composite metal rod
    Given thermal_conductivities = [386 W/(m*K), 220 W/(m*K)]
    And thicknesses = [0.40 m, 0.50 m]
    And area = 5.00 cm**2
    And hot_temperature = 25 °C
    And cold_temperature = 77 K
    And elapsed_time = 60 s
    And latent_heat = 200 kJ/kg
    When the composite conduction power is computed
    Then the composite conduction power is approximately 33.4 W
    When the composite conduction heat is computed
    Then the composite conduction heat is approximately 2.00e3 J
    When the evaporated mass is computed
    Then the evaporated mass is approximately 10.0 g

  Scenario: Convection from a surface to a fluid
    Given heat_transfer_coefficient = 10.0 W/(m**2*K)
    And area = 2.00 m**2
    And surface_temperature = 80 °C
    And fluid_temperature = 20 °C
    When the convection power is computed
    Then the convection power is approximately 1.20 kW

  Scenario: Net radiation between a surface and its surroundings
    Given emissivity = 0.80
    And area = 2.00 m**2
    And surface_temperature = 300 K
    And surroundings_temperature = 290 K
    When the radiation power is computed
    Then the radiation power is approximately 93.2 W

  Scenario: Fail hard on mismatched layer data
    Given thermal_conductivities = [386 W/(m*K)]
    And thicknesses = [0.40 m, 0.50 m]
    And area = 5.00 cm**2
    And hot_temperature = 25 °C
    And cold_temperature = 77 K
    When the composite conduction power is computed
    Then an error is raised because the layer lists must have the same length
