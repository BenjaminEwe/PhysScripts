# Flywheel energy storage — thin-ring approximation

Feature: Thin-ring flywheel stress, energy, and material limits
  A flywheel modeled as a thin rotating ring experiences tensile stress
  sigma = rho*v^2 = rho*R^2*omega^2.  The ring breaks when the stress reaches
  the material's ultimate tensile strength.  Kinetic energy is E = 1/2*m*v^2,
  with maximum specific energy sigma_max/(2*rho) and maximum energy density
  sigma_max/2.

  Scenario: Stress in a steel ring at speed
    Given density = 7850 kg/m^3
    And radius = 0.5 m
    And angular_velocity = 3000 rpm
    When the ring stress is computed
    Then the ring stress is approximately 1.94e8 pascal

  Scenario: Maximum speed of a carbon-fiber ring
    Given max_stress = 7e9 pascal
    And density = 1750 kg/m^3
    When the maximum linear speed is computed
    Then the maximum linear speed is approximately 2000 m/s

  Scenario: Specific energy limit of steel
    Given max_stress = 1e9 pascal
    And density = 7850 kg/m^3
    When the specific energy limit is computed
    Then the specific energy limit is approximately 63.7 kJ/kg

  Scenario: Specific energy limit of carbon fiber
    Given max_stress = 7e9 pascal
    And density = 1750 kg/m^3
    When the specific energy limit is computed
    Then the specific energy limit is approximately 2000 kJ/kg

  Scenario: Energy density limit equals half the ultimate strength
    Given max_stress = 7e9 pascal
    When the energy density limit is computed
    Then the energy density limit is approximately 3.5e9 J/m^3

  Scenario: Maximum kinetic energy of a steel flywheel
    Given mass = 220 g
    And max_stress = 1e9 pascal
    And density = 7850 kg/m^3
    When the maximum kinetic energy is computed
    Then the maximum kinetic energy is approximately 14 kJ

  Scenario: Required specific energy for a target flywheel
    Given energy = 0.137 megajoule
    And mass = 220 g
    When the required specific energy is computed
    Then the required specific energy is approximately 623 kJ/kg

  Scenario: Steel cannot meet the required specific energy
    Given required_specific_energy = 623 kJ/kg
    And max_stress = 1e9 pascal
    And density = 7850 kg/m^3
    When the material specific energy limit is compared
    Then the material is insufficient

  Scenario: Carbon fiber meets the required specific energy
    Given required_specific_energy = 623 kJ/kg
    And max_stress = 7e9 pascal
    And density = 1750 kg/m^3
    When the material specific energy limit is compared
    Then the material is sufficient

  Scenario: Tension in a rotating ring
    Given mass = 10 kg
    And radius = 0.5 m
    And angular_velocity = 1000 rpm
    When the ring tension is computed
    Then the ring tension is approximately 8.73e3 N

  Scenario: Tension from stress and cross-section
    Given stress = 1e8 pascal
    And cross_section = 1e-4 m^2
    When the tension from stress is computed
    Then the tension is approximately 1e4 N

  Scenario: Cross-section from mass and geometry
    Given mass = 10 kg
    And density = 7850 kg/m^3
    And radius = 0.5 m
    When the cross-section is computed
    Then the cross-section is approximately 4.06e-4 m^2

  Scenario: Kinetic energy from linear speed
    Given mass = 10 kg
    And linear_speed = 100 m/s
    When the ring kinetic energy is computed
    Then the ring kinetic energy is approximately 50 kJ

  Scenario: Kinetic energy from rotation
    Given mass = 10 kg
    And radius = 0.5 m
    And angular_velocity = 2000 rpm
    When the ring kinetic energy from rotation is computed
    Then the ring kinetic energy from rotation is approximately 54.8 kJ

  Scenario: Safety factor below one means failure
    Given max_stress = 1e9 pascal
    And operating_stress = 2e9 pascal
    When the safety factor is computed
    Then the safety factor is approximately 0.5

  Scenario: Maximum angular velocity before failure
    Given max_stress = 7e9 pascal
    And density = 1750 kg/m^3
    And radius = 0.5 m
    When the maximum angular velocity is computed
    Then the maximum angular velocity is approximately 4000 rad/s

  Scenario: Linear speed from stress
    Given density = 7850 kg/m^3
    And stress = 1e8 pascal
    When the linear speed from stress is computed
    Then the linear speed from stress is approximately 113 m/s

  Scenario: Angular velocity from stress
    Given density = 7850 kg/m^3
    And radius = 0.5 m
    And stress = 1e8 pascal
    When the angular velocity from stress is computed
    Then the angular velocity from stress is approximately 226 rad/s
