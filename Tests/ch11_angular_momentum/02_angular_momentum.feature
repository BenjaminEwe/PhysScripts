# OpenStax University Physics vol. 1, ch. 11.2 — Angular Momentum

Feature: Angular momentum
  A particle has angular momentum L = r x p about a chosen origin. A rigid
  body rotating about a fixed axis has signed angular momentum L = I*omega.

  Scenario: Vector angular momentum of a particle
    Given position = (2.0 m, 0.0 m, 0.0 m)
    And linear_momentum = (0.0 kg*m/s, 3.0 kg*m/s, 0.0 kg*m/s)
    When the particle angular momentum is computed
    Then the x component is 0.0 kg*m**2/s
    And the y component is 0.0 kg*m**2/s
    And the z component is 6.0 kg*m**2/s

  Scenario: Angular momentum sign from mass and velocity
    Given position = (0.0 m, 2.0 m, 0.0 m)
    And mass = 3.0 kg
    And velocity = (4.0 m/s, 0.0 m/s, 0.0 m/s)
    When the particle angular momentum from motion is computed
    Then the z component is -24.0 kg*m**2/s

  Scenario: Particle angular momentum magnitude with an angle
    Given position = 2.0 m
    And linear_momentum = 3.0 kg*m/s
    And angle = 30.0 degree
    When the particle angular momentum magnitude is computed
    Then the particle angular momentum magnitude is 3.0 kg*m**2/s

  Scenario: Total angular momentum of a particle system
    Given the position vectors (1.0 m, 0.0 m), (0.0 m, 2.0 m)
    And the linear momentum vectors (0.0 kg*m/s, 3.0 kg*m/s), (4.0 kg*m/s, 0.0 kg*m/s)
    When the total particle angular momentum is computed
    Then the x component is 0.0 kg*m**2/s
    And the y component is 0.0 kg*m**2/s
    And the z component is -5.0 kg*m**2/s

  Scenario: Angular momentum of a fixed-axis rigid body
    Given moment_of_inertia = 2.5 kg*m**2
    And angular_velocity = 4.0 rad/s
    When the rigid-body angular momentum is computed
    Then the rigid-body angular momentum is 10.0 kg*m**2/s

  Scenario: Average torque from an angular-momentum change
    Given initial_angular_momentum = (0.0 kg*m**2/s, 0.0 kg*m**2/s, 2.0 kg*m**2/s)
    And final_angular_momentum = (0.0 kg*m**2/s, 0.0 kg*m**2/s, 8.0 kg*m**2/s)
    And elapsed_time = 2.0 s
    When the average angular torque is computed
    Then the z component is 3.0 N*m

  Scenario: A particle moving along a line through the origin has zero angular momentum
    Given position = (1.0 m, 0.0 m, 0.0 m)
    And linear_momentum = (2.0 kg*m/s, 0.0 kg*m/s, 0.0 kg*m/s)
    When the particle angular momentum is computed
    Then the z component is 0.0 kg*m**2/s

  Scenario: Bullet speed from conserved angular momentum (201705 Exam Q8)
    Given mass = 0.01 kg
    And lever_arm = 0.05 m
    And angular_momentum = 0.150003 kg*m**2/s
    And angle = 90.0 degree
    When the particle speed from angular momentum is computed
    Then the particle speed from angular momentum is approximately 300.006 m/s

  Scenario: Fail hard when position and momentum are parallel
    Given mass = 0.01 kg
    And lever_arm = 0.05 m
    And angular_momentum = 0.150003 kg*m**2/s
    And angle = 0.0 degree
    When the particle speed from angular momentum is computed
    Then an error is raised because the lever arm is parallel to momentum

  Scenario: Fail hard on incompatible vector dimensions
    Given position = (1.0 m, 2.0 m)
    And linear_momentum = (1.0 kg*m/s, 2.0 kg*m/s, 3.0 kg*m/s)
    When the particle angular momentum is computed
    Then an error is raised because the vector dimensions differ
