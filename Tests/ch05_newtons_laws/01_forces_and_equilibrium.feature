# OpenStax University Physics vol. 1, ch. 5.1-5.2 — Forces and Newton's First Law
#
# Forces are vectors and add like other vectors; a body in equilibrium
# (at rest or moving with constant velocity) has zero net force, and the
# "balancing force" is the force that would have to be added to achieve it.

Feature: Force addition and equilibrium
  The net force on a body is the vector sum of all external forces,
  net = sum(F_i). A body is in equilibrium when the net force is zero;
  the balancing force is -net.

  Scenario: Net force of two skaters pushing a third
    Given the forces [(30.0 N, 0.0 N), (0.0 N, 40.0 N)]
    When the net force is computed
    Then the x component is 30.0 N
    And the y component is 40.0 N
    And the magnitude is 50.0 N

  Scenario: Balancing force for equilibrium
    Given the forces [(30.0 N, 0.0 N), (0.0 N, 40.0 N)]
    When the balancing force is computed
    Then the x component is -30.0 N
    And the y component is -40.0 N
    And the magnitude is 50.0 N

  Scenario: Already-balanced forces need no balancing force
    Given the forces [(5.0 N, 0.0 N), (-5.0 N, 0.0 N), (0.0 N, 2.0 N), (0.0 N, -2.0 N)]
    When the balancing force is computed
    Then the magnitude is 0.0 N

  Scenario: Forces along different axes in three dimensions
    Given the forces [(10.0 N, 0.0 N, 0.0 N), (0.0 N, 10.0 N, 0.0 N), (0.0 N, 0.0 N, 15.0 N)]
    When the net force is computed
    Then the x component is 10.0 N
    And the y component is 10.0 N
    And the z component is 15.0 N

  Scenario: Incompatible force dimensions are rejected
    Given the forces [(10.0 N, 0.0 N), (0.0 N, 10.0 N, 0.0 N)]
    When the net force is computed
    Then an error is raised
