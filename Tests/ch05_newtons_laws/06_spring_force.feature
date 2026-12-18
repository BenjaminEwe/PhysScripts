# OpenStax University Physics vol. 1, ch. 5.6 — Spring force (Hooke's law)
#
# Exam source: 202412 Exam Q7 (two people hold the ends of a horizontal
# spring of constant k and move apart by delta_x_A and delta_x_B: the spring
# is stretched by delta_x_A + delta_x_B, so each person feels a force of
# magnitude k*(delta_x_A + delta_x_B)).

Feature: Spring force
  A spring stretched or compressed by x from its relaxed length exerts a
  restoring force of magnitude F = k*|x| (Hooke's law, ch. 15 uses the same
  law for oscillations). When both ends of a spring are displaced — two
  people pulling apart — the stretch is the sum of the two end
  displacements.

  Scenario: Force of a stretched spring
    Given spring_constant = 200.0 N/m
    And stretch = 0.15 m
    When the spring force is computed
    Then the spring force is 30.0 N

  Scenario: Stretch from a given force
    Given spring_constant = 200.0 N/m
    And spring_force = 50.0 N
    When the spring stretch is computed
    Then the stretch is 0.25 m

  Scenario: Compression gives the same force magnitude
    Given spring_constant = 200.0 N/m
    And stretch = -0.15 m
    When the spring force is computed
    Then the spring force is 30.0 N

  Scenario: Unit conversions on input
    Given spring_constant = 2.0 N/cm
    And stretch = 15.0 cm
    When the spring force is computed
    Then the spring force is 30.0 N

  Scenario: Spring force between two people (202412 Q7)
    Given spring_constant = 300.0 N/m
    And displacement_a = 4.0 cm
    And displacement_b = 6.0 cm
    When the spring force between the two people is computed
    Then the spring force is 30.0 N

  Scenario: A nonpositive spring constant is rejected
    Given spring_constant = 0.0 N/m
    And stretch = 0.15 m
    When the spring force is computed
    Then an error is raised
