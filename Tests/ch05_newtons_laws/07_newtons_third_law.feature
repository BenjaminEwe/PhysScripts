# OpenStax University Physics vol. 1, ch. 5.5 — Newton's Third Law
#
# The canonical application: a row of blocks pushed along a frictionless
# surface. The blocks push on each other with contact forces that are
# third-law pairs (equal magnitude on both blocks). The block in front only
# knows about the contact force behind it, so the contact force between
# blocks i and i+1 is F * (mass of blocks i+1..n) / (total mass).

Feature: Contact forces in a pushed row of blocks
  When an applied force F pushes a row of n blocks (masses m_1..m_n) along
  a frictionless surface, all blocks share the acceleration
  a = F/(m_1 + ... + m_n), and the contact force between block i and
  block i+1 is F * (m_(i+1) + ... + m_n)/(m_1 + ... + m_n). Each contact
  force is one of a Newton's-third-law pair.

  Scenario: Two blocks pushed in a row
    Given applied_force = 12.0 N
    And masses = [2.0 kg, 4.0 kg]
    When the pushed-row forces are computed
    Then the acceleration is 2.0 m/s**2
    And the first contact force is 8.0 N

  Scenario: Three blocks pushed in a row
    Given applied_force = 24.0 N
    And masses = [1.0 kg, 2.0 kg, 3.0 kg]
    When the pushed-row forces are computed
    Then the acceleration is 4.0 m/s**2
    And the first contact force is 20.0 N
    And the second contact force is 12.0 N

  Scenario: Contact force equals the net force needed by the blocks in front
    Given applied_force = 12.0 N
    And masses = [2.0 kg, 4.0 kg]
    When the pushed-row forces are computed
    And the net force on the front block is computed
    Then the net force on the front block is 8.0 N

  Scenario: An empty row is rejected
    Given applied_force = 12.0 N
    And masses = []
    When the pushed-row forces are computed
    Then an error is raised
