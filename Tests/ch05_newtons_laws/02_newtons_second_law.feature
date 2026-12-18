# OpenStax University Physics vol. 1, ch. 5.3 — Newton's Second Law
#
# Exam sources: 10060 Fysik (PG) 20251222 Q7 (Airbus A330: the full takeoff-
# run question combines F = ma with constant-acceleration kinematics and is
# already covered in Tests/ch03_motion_along_a_straight_line/
# 04_motion_with_constant_acceleration.feature; here the second law itself
# is exercised with the same numbers); Exam_training_Physics_PF_10062_2025 Q1
# (F = ma with uncertainty propagation); 202506 Exam Q8 (two stacked blocks
# pulled with a horizontal force — the friction between the blocks is
# internal to the system, so the center-of-mass acceleration is F/(m1+m2)
# by Newton's second law alone; the friction coefficients themselves are
# ch. 6 material and not needed here).

Feature: Newton's second law
  Newton's second law: net = m*acceleration, in scalar form (magnitudes) or
  component by component for vectors. For a composite system the internal
  forces cancel and the center-of-mass acceleration is net/(sum of masses).

  Scenario: Acceleration from net force and mass
    Given net_force = 400.0 kN
    And mass = 242.0 t
    When the acceleration is computed
    Then the acceleration is approximately 1.653 m/s**2

  Scenario: Force from mass and acceleration with uncertainties propagated
    Given mass = 1700 ± 100 kg
    And acceleration = 12 ± 1 m/s**2
    When the force is computed with uncertainty propagation
    Then the force is approximately 20400 N
    And the uncertainty on the force is approximately 2081 N

  Scenario: Mass from net force and acceleration
    Given net_force = 6000.0 N
    And acceleration = 3.0 m/s**2
    When the mass is computed
    Then the mass is 2000.0 kg

  Scenario: Second law in vector form
    Given net_force = (6.0 N, 8.0 N)
    And mass = 2.0 kg
    When the acceleration vector is computed
    Then the x component is 3.0 m/s**2
    And the y component is 4.0 m/s**2
    And the magnitude is 5.0 m/s**2

  Scenario: Center-of-mass acceleration of two stacked blocks pulled horizontally
    Given net_force = 20.0 N
    And masses = [1.0 kg, 1.0 kg]
    When the acceleration of the system is computed
    Then the acceleration is 10.0 m/s**2

  Scenario: Negative mass is rejected
    Given net_force = 10.0 N
    And mass = -2.0 kg
    When the acceleration is computed
    Then an error is raised
