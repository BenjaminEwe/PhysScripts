# OpenStax University Physics vol. 2, ch. 2.4 — Distribution of Molecular Speeds

Feature: Maxwell-Boltzmann molecular speed distribution
  The distribution gives a probability density per unit speed; fractions over
  finite intervals are obtained from its cumulative distribution.

  Scenario: Characteristic speeds of nitrogen
    Given temperature = 295 K
    And molar_mass = 28.0 g/mol
    When the characteristic molecular speeds are computed
    Then the most probable speed is approximately 418.6 m/s
    And the mean molecular speed is approximately 472.3 m/s
    And the rms molecular speed is approximately 512.6 m/s

  Scenario: Ratio of molecular speed distribution values
    Given temperature = 300 K
    And molar_mass = 28.0 g/mol
    And speed1 = 300 m/s
    And speed2 = 100 m/s
    When the molecular speed distribution ratio is computed
    Then the distribution ratio is approximately 5.74

  Scenario: Distribution value at a molecular speed
    Given temperature = 300 K
    And molar_mass = 28.0 g/mol
    And speed = 300 m/s
    When the molecular speed distribution is computed
    Then the distribution value is approximately 0.00163 s/m

  Scenario: Fraction of molecules between two speeds
    Given temperature = 250 K
    And molar_mass = 32.0 g/mol
    And lower_speed = 100 m/s
    And upper_speed = 150 m/s
    When the fraction between molecular speeds is computed
    Then the fraction between molecular speeds is approximately 0.0336

  Scenario: A zero-width speed interval contains no molecules
    Given temperature = 250 K
    And molar_mass = 32.0 g/mol
    And lower_speed = 100 m/s
    And upper_speed = 100 m/s
    When the fraction between molecular speeds is computed
    Then the fraction between molecular speeds is 0

  Scenario: Reversed speed interval is rejected
    Given temperature = 250 K
    And molar_mass = 32.0 g/mol
    And lower_speed = 150 m/s
    And upper_speed = 100 m/s
    When the fraction between molecular speeds is computed
    Then an error is raised because the upper speed is below the lower speed

  Scenario: Cumulative fraction is zero at zero speed
    Given temperature = 300 K
    And molar_mass = 28.0 g/mol
    And speed = 0 m/s
    When the cumulative molecular speed fraction is computed
    Then the cumulative fraction is 0
