# Robotics, Control & Autonomous Vehicles (`83` constraints)

> Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (60)

### `ROBO-003` — adaptive_control (`PRIMARY`)
- **DON'T:** DO NOT assume online Nelder-Mead simplex auto-tuning of servo PID gains converges to a true stationary optimum.
- **WHEN:** Adjusting PID parameters on the fly with Nelder-Mead hill-climbing while torque demand and target setpoints shift dynamically across tasks.
- **WHY:** Nelder-Mead is a local heuristic search method that chases changing setpoints and can converge to non-stationary points rather than true optimal gain parameters.
- **PROOF:** Online Nelder-Mead motor current-loop PID tuner convergence caveat (Robotics StackExchange #225) ([source](https://robotics.stackexchange.com/a/225))

### `ROBO-007` — collaborative_manipulation (`PRIMARY`)
- **DON'T:** NEVER maintain static robot holding poses or apply unmonitored peel forces during collaborative composite layup on curved molds.
- **WHEN:** Mobile manipulators co-holding fiber-reinforced tacky adhesive sheets with human operators as manual pressing advances the attachment boundary across curved mandrel geometries.
- **WHY:** As contact conditions evolve during pressing, static grasp poses lose sheet tautness or induce excessive detachment stress, producing wrinkles, misalignment, or adhesive peel-off unless poses adapt to the moving attachment boundary under force and CBF stress/obstacle constraints.
- **PROOF:** Dual-mode CBF and position-based dynamics collaborative composite layup controller validated on curved mandrel surfaces (arXiv:2612.44311v1). ([source](http://arxiv.org/abs/2612.44311v1))

### `ROBO-008` — control_barrier_functions (`PRIMARY`)
- **DON'T:** NEVER formulate a torque-level quadrotor Control Barrier Function (CBF) without resolving the fourth-order mixed-relative-degree coupling between position safety constraints and body torques.
- **WHEN:** Synthesizing torque-optimizing CBF obstacle-avoidance controllers directly over full 6-DoF nonlinear rigid-body quadrotor dynamics.
- **WHY:** Position-space obstacle constraints exhibit fourth-order and mixed relative degree with respect to thrust and rotational torque inputs; naive low-order CBF derivatives fail to expose control torques cleanly, requiring integral high-order CBFs to retain direct torque authority and guarantee constraint satisfaction.
- **PROOF:** Integral high-order fourth-order CBF formulation validated on full nonlinear quadrotor dynamics in simulation and real flight (arXiv:2610.14522v1). ([source](http://arxiv.org/abs/2610.14522v1))

### `ROBO-015` — ekf_slam (`PRIMARY`)
- **DON'T:** NEVER compute the EKF-SLAM innovation covariance S (or E) as J * P * J^T without adding a positive-definite measurement noise covariance R.
- **WHEN:** Running the EKF-SLAM observation update step, especially in simulation or under repeated landmark sightings where state uncertainty decreases along measured directions.
- **WHY:** As landmark and pose uncertainty shrinks in observed subspaces, P collapses along measurement directions and drives J * P * J^T toward zero; inverting the resulting singular innovation matrix produces rcond near eps or NaN in the Kalman gain K.
- **PROOF:** 2D EKF-SLAM slam2d/expectation singular Kalman gain failure (rcond near eps/NaN) fixed by E = J*P*J^T + R (Robotics StackExchange #1208). ([source](https://robotics.stackexchange.com/a/1208))

### `ROBO-017` — inverse_kinematics (`PRIMARY`)
- **DON'T:** DO NOT assume iterative gradient-following inverse kinematics yields joint-space-optimal motion or finds global alternative arm configurations.
- **WHEN:** Solving multi-DoF manipulator IK by stepping each joint proportionally to end-effector distance reduction.
- **WHY:** Local gradient following traces a curved, non-optimal trajectory in joint space while moving the end effector along a near-straight Cartesian line and converges greedily to whichever local IK solution is nearest, missing alternative valid solutions.
- **PROOF:** 2-DoF joint-space contour vs. Cartesian path gradient-following IK analysis (Robotics StackExchange #308) ([source](https://robotics.stackexchange.com/a/308))

### `ROBO-018` — inverse_kinematics (`PRIMARY`)
- **DON'T:** DO NOT use a single-step Jacobian inverse (Delta_theta = J^-1 * Delta_x) to solve large finite end-effector position displacements.
- **WHEN:** Applying J = df/dtheta for position-level inverse kinematics on a nonlinear manipulator arm.
- **WHY:** Inverting the Jacobian only provides exact velocity-level inverse kinematics; at the position level, Delta_theta = J^-1 * Delta_x is merely a local first-order linearization that breaks down whenever Delta_x is not small.
- **PROOF:** Forward-kinematics differential Jacobian linearization limit (Robotics StackExchange #522) ([source](https://robotics.stackexchange.com/a/522))

### `ROBO-019` — kalman_filtering (`PRIMARY`)
- **DON'T:** NEVER skip Jacobian linearization of a nonlinear odometry or velocity motion model when running an Extended Kalman Filter (EKF).
- **WHEN:** Predicting pose [x, y, theta]^T and propagating covariance across nonlinear SE(2) kinematics containing sin(theta) and cos(theta) terms in an EKF.
- **WHY:** Kalman filter optimality and closed-form Gaussian covariance propagation guarantees apply strictly to linear systems; omitting Jacobian linearization prevents valid first-order uncertainty propagation across curved heading transitions and corrupts EKF state estimation.
- **PROOF:** Thrun, Burgard, and Fox (Probabilistic Robotics, p. 206) and Robotics StackExchange EKF localization derivation requiring Jacobian linearization of nonlinear trigonometric state transitions. ([source](https://robotics.stackexchange.com/a/966))

### `ROBO-020` — manipulation_control (`PRIMARY`)
- **DON'T:** NEVER use position control or velocity control—relying on position error as a force proxy—to grip fragile objects of variable or unmeasured size.
- **WHEN:** Grasping fragile, non-uniform items (such as eggs) using actuators permitted to apply up to maximum torque to achieve commanded position or velocity.
- **WHY:** Using demanded-vs-actual position error to generate grip force is a fragile second-order effect: size variation crushes larger items or drops smaller ones, motor aging lowers torque and causes drops, and retuning PID gains for position/velocity accuracy crushes the object unless explicit Torque Control is used.
- **PROOF:** Fragile variable-size egg-gripping failure analysis under position vs. torque control (Robotics StackExchange #10062) ([source](https://robotics.stackexchange.com/a/10062))

### `ROBO-023` — mobile_robotics (`PRIMARY`)
- **DON'T:** NEVER rely solely on independent per-wheel encoder PID loops (dead reckoning) to drive a wheeled robot in a straight line when wheel slip can occur.
- **WHEN:** Running left and right PID loops on wheel quadrature encoders for straight-line travel on surfaces prone to slipping.
- **WHY:** Encoders only measure wheel rotation rather than ground motion, so wheel slip introduces hidden following error invisible to both wheel PID loops unless an independent sensor detects slip or measures true position to correct wheel setpoints.
- **PROOF:** Differential-drive two-wheel encoder PID dead-reckoning slip analysis (Robotics StackExchange #1234) ([source](https://robotics.stackexchange.com/a/1234))

### `ROBO-024` — mobile_robotics (`PRIMARY`)
- **DON'T:** DO NOT integrate accelerometer readings directly to determine absolute robot position over extended travel.
- **WHEN:** Using commercial accelerometers on a wheeled robot to compensate for encoder dead-reckoning uncertainty.
- **WHY:** Accelerometer inaccuracies accumulate rapidly when integrated over time into position estimates; accelerometers should instead be used to detect transient wheel slippage and correct wheel encoder tracking.
- **PROOF:** Accelerometer accumulated position error vs. wheel-slippage detection comparison (Robotics StackExchange #1234) ([source](https://robotics.stackexchange.com/a/1234))

### `ROBO-025` — mobile_robotics (`PRIMARY`)
- **DON'T:** DO NOT compute differential-drive odometry updates by assuming each wheel traveled in a straight line and averaging (x_left + x_right) / 2 during turns.
- **WHEN:** Updating (x, y, heading) from incremental left and right wheel displacements over dt when leftDelta != rightDelta.
- **WHY:** Unequal wheel travel rotates the chassis along a circular arc of radius R and angular sweep wd = (rightDelta - leftDelta) / wheelbase; straight-line midpoint averaging ignores continuous heading rotation across the step and introduces systematic pose error.
- **PROOF:** Differential-drive incremental arc kinematics formulation (Robotics StackExchange #1679) ([source](https://robotics.stackexchange.com/a/1679))

### `ROBO-026` — mobile_robotics (`PRIMARY`)
- **DON'T:** NEVER evaluate the differential-drive arc turning-radius formula R = wheelbase * (leftDelta + rightDelta) / (2 * (rightDelta - leftDelta)) without a straight-line threshold guard.
- **WHEN:** Running arc-based differential-drive odometry during straight or near-straight motion where |leftDelta - rightDelta| < 1e-6.
- **WHY:** As rightDelta - leftDelta approaches zero, the denominator vanishes and turning radius R diverges to infinity, causing division-by-zero or floating-point blow-up unless branched to straight-line integration.
- **PROOF:** Differential-drive odometry singularity guard fabs(leftDelta - rightDelta) < 1.0e-6 (Robotics StackExchange #1679) ([source](https://robotics.stackexchange.com/a/1679))

### `ROBO-027` — mobile_robotics_control (`PRIMARY`)
- **DON'T:** NEVER drive a differential-drive robot straight using a single coupled cross-wheel PWM PID loop without independent per-wheel closed-loop servo control.
- **WHEN:** Commanding mismatched DC motors via PWM power inputs (-1 to 1) with per-wheel encoder feedback to maintain straight-line motion.
- **WHY:** A single cross-wheel error loop only compensates instantaneous motor speed mismatch while leaving accumulated position error and Abbe/geometric path errors uncorrected, and forces tuning of an interdependent coupled system instead of two decoupled wheel servos.
- **PROOF:** Differential-drive dual-motor encoder PID analysis (Robotics StackExchange #1714) prescribing two decoupled motor-level position-demand servo loops. ([source](https://robotics.stackexchange.com/a/1714))

### `ROBO-028` — odometry_dead_reckoning (`PRIMARY`)
- **DON'T:** NEVER assume equal left and right wheel encoder counts guarantee straight-line traversal or identical final robot pose.
- **WHEN:** Relying purely on wheel-encoder dead reckoning over finite travel distances (e.g., 1000 ticks per wheel) without relative or absolute external pose sensing.
- **WHY:** Shaft encoders measure only internal wheel rotation, ignoring wheel-ground slip, wheelbase/radius tolerances, and kinematic path-integration (Abbe) errors; identical encoder totals still accumulate heading drift and end at different global poses.
- **PROOF:** Differential-drive 1000-encoder-count pose-divergence analysis in Robotics StackExchange #1714. ([source](https://robotics.stackexchange.com/a/1714))

### `ROBO-029` — pid_control (`PRIMARY`)
- **DON'T:** NEVER maintain or increase proportional gain (Kp) when a disturbance test produces growing-amplitude oscillations.
- **WHEN:** Probing a PID loop by manually displacing a mechanism from setpoint and releasing it during baseline gain tuning.
- **WHY:** Excessive Kp drives positive feedback instability so successive oscillation cycles grow larger rather than remaining steady or decaying, requiring immediate reduction of Kp.
- **PROOF:** Disturbance-response PID tuning rule for low-torque, low-gearing motors (Robotics StackExchange #174) ([source](https://robotics.stackexchange.com/a/174))

### `ROBO-030` — pid_control (`PRIMARY`)
- **DON'T:** DO NOT raise derivative gain (Kd) past the onset of high-frequency chatter, and DO NOT push Kp beyond the last value where Kd can arrest oscillations.
- **WHEN:** Alternating increases of Kp and Kd to critically damp P-induced oscillations before tuning integral gain Ki.
- **WHY:** Excessive Kd excites high-frequency chatter above the P-gain oscillation frequency, and once Kp exceeds the last stable P/D threshold, additional D damping cannot stop the oscillations.
- **PROOF:** Iterative P-then-D disturbance-response PID tuning boundary (Robotics StackExchange #174) ([source](https://robotics.stackexchange.com/a/174))

### `ROBO-031` — pid_control (`PRIMARY`)
- **DON'T:** DO NOT apply integral gain (Ki) after a setpoint step without sufficient derivative damping (Kd) or overshoot margin.
- **WHEN:** Applying a positive setpoint step in a PID loop that accumulates integral += error * dt from zero.
- **WHY:** When error reaches zero at the setpoint, the accumulated integral term remains positive and continues driving positive actuator output, forcing the system to overshoot until negative error unwinds the integral unless Kd counters the overshoot.
- **PROOF:** Discrete PID integral accumulation overshoot behavior (Robotics StackExchange #500) ([source](https://robotics.stackexchange.com/a/500))

### `ROBO-032` — quadrotor_pid_control (`PRIMARY`)
- **DON'T:** NEVER stabilize quadrotor roll or pitch by holding one motor at fixed RPM while ramping the opposing motor upward with high proportional gain.
- **WHEN:** Testing or tuning dual-PID roll/pitch attitude control on a quadrotor (e.g., APM 2.6 on a 3DRobotics frame) on a rotating beam rig or in flight.
- **WHY:** Asymmetric one-sided motor ramping paired with excessive K_p drives the active motor steadily toward max RPM/thrust saturation while eroding bidirectional control authority over time until both motors saturate and attitude control fails.
- **PROOF:** APM 2.6 / 3DRobotics quadrotor beam-rig PID instability diagnosis (Robotics StackExchange #2316). ([source](https://robotics.stackexchange.com/a/2316))

### `ROBO-033` — quadrotor_pid_control (`PRIMARY`)
- **DON'T:** NEVER raise quadrotor PID gains to force higher control bandwidth while sensor-side or control-side lag remains unmitigated.
- **WHEN:** Attempting to increase closed-loop stiffness or responsiveness on a multirotor flight controller with non-negligible IMU filtering delay or ESC/actuator response lag.
- **WHY:** Higher gains amplify delayed corrective torques against stale angular state measurements, shrinking phase margin and triggering oscillation or saturation before achieving higher bandwidth; bandwidth requires eliminating sensor/control lag and improving the plant model first.
- **PROOF:** Quadrotor attitude-loop stiffness and lag mitigation diagnosis (Robotics StackExchange #2316). ([source](https://robotics.stackexchange.com/a/2316))

### `ROBO-034` — quadrotor_safety_control (`PRIMARY`)
- **DON'T:** NEVER decouple a high-level position safety filter from low-level attitude/torque control via reference modification in agile obstacle-rich quadrotor navigation.
- **WHEN:** Navigating cluttered environments under full nonlinear rigid-body quadrotor dynamics and torque-level actuation.
- **WHY:** A hierarchical safety filter that only alters position setpoints for an independent attitude tracker creates a dynamical mismatch between translational safety objectives and actual attitude evolution, leaving the safety layer without direct authority over body torques and allowing obstacle collisions.
- **PROOF:** Fourth-order Control Barrier Function (CBF) quadrotor flight experiments demonstrating reference-tracking hierarchical mismatch vs. torque-level CBF safety (arXiv:2610.14522v1). ([source](http://arxiv.org/abs/2610.14522v1))

### `ROBO-035` — quadrotor_trajectory_control (`PRIMARY`)
- **DON'T:** NEVER rely solely on differentially-flat polynomial trajectory planners or slow online optimization for agile flight on infeasible paths with low thrust-to-weight quadrotors.
- **WHEN:** Commanding high-speed agile maneuvers or sharp infeasible zigzag paths on small thrust-to-weight quadrotors (e.g., Crazyflie).
- **WHY:** Traditional controllers depend on smooth differentially-flat polynomial references or compute-heavy online optimization, lacking the reactivity to stay within tight actuation limits across non-smooth infeasible corners and degrading tracking accuracy by over 50% compared to direct observation-to-action RL policies.
- **PROOF:** SimpleFlight Crazyflie quadrotor study in OmniDrones and physical flight showing baseline flat/optimization controllers struggle on high-speed and infeasible zigzag trajectories (arXiv:2412.11764v4). ([source](http://arxiv.org/abs/2412.11764v4))

### `ROBO-036` — real_world_robot_rl (`PRIMARY`)
- **DON'T:** Do not run unconstrained online RL post-training exploration on physical manipulation robots without an offline-trained world-model safety critic and self-recovery policy.
- **WHEN:** Executing offline-to-online RL post-training exploration on physical manipulation hardware near fragile objects or spillable liquids.
- **WHY:** Unshielded online exploration inevitably enters irreversible failure states requiring human intervention (e.g., spilling water or breaking glass), halting data collection and damaging hardware or environments before policy convergence.
- **PROOF:** "Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation" (arXiv:2601.07821v1) shows on FailureBench and real-world robots that integrating an offline-trained world-model safety critic and recovery policy (FARL) reduces Intervention-Requiring Failures by 73.1% while improving average task performance by 11.3%. ([source](http://arxiv.org/abs/2601.07821v1))

### `ROBO-037` — safe_robot_learning (`PRIMARY`)
- **DON'T:** NEVER pack all failure-avoidance requirements for unstructured environments into a single monolithic base manipulation RL policy.
- **WHEN:** Learning everyday manipulation skills in unstructured environments where all potential safety failures cannot be enumerated beforehand.
- **WHY:** Encoding every conceivable failure mode into one monolithic policy balloons optimization complexity, prevents convergence to an optimal task policy, and breaks adaptability to novel unenumerated failures compared to modular base skills paired with dedicated failure-prevention skills and risk-based selection.
- **PROOF:** Modular base vs. failure-prevention RL skill library and risk-aware selection policy validated in simulation and real-world transfer (arXiv:2305.02807v1). ([source](http://arxiv.org/abs/2305.02807v1))

### `ROBO-040` — slam_navigation (`PRIMARY`)
- **DON'T:** DO NOT treat a standalone localization EKF as sufficient when the robot must map an unknown environment.
- **WHEN:** Navigating an unknown outdoor or indoor environment where map construction is required alongside pose estimation.
- **WHY:** Estimating robot state x(t) is only half of the problem; a localization filter does not jointly build or update environment map geometry, which requires a full SLAM algorithm.
- **PROOF:** Localization vs. Simultaneous Localization and Mapping (SLAM) scope separation (Robotics StackExchange #386) ([source](https://robotics.stackexchange.com/a/386))

### `ROBO-042` — state_estimation (`PRIMARY`)
- **DON'T:** NEVER use a standard linear Kalman Filter to localize a mobile robot whose state couples Cartesian motion with heading and angular rate.
- **WHEN:** Fusing wheel encoders, IMU, and GPS to estimate [x, y, x_dot, y_dot, theta, theta_dot] on a differential-drive robot.
- **WHY:** Angular velocities and accelerations make the transition from x(t) to x(t+1) nonlinear, violating the linear Kalman Filter model and requiring a nonlinear estimator such as an Extended Kalman Filter (EKF).
- **PROOF:** Outdoor differential-drive localization state transition analysis x(t) = [x, y, x_dot, y_dot, theta, theta_dot] (Robotics StackExchange #386) ([source](https://robotics.stackexchange.com/a/386))

### `ROBO-043` — state_estimation (`PRIMARY`)
- **DON'T:** NEVER omit gyroscope and IMU bias states from the EKF state vector when fusing commercial inertial sensors with odometry and GPS.
- **WHEN:** Continuous robot pose estimation fusing IMU linear accelerations and gyro angular rates with wheel encoders and GPS.
- **WHY:** Unmodeled gyro and IMU biases corrupt the state propagation over time, causing the filter's pose and velocity estimates to diverge.
- **PROOF:** EKF state-augmentation requirement for commercial-grade IMU+gyro localization (Robotics StackExchange #386) ([source](https://robotics.stackexchange.com/a/386))

### `ROBO-044` — state_estimation (`PRIMARY`)
- **DON'T:** NEVER transform a state covariance matrix linearly as R * C when rotating a state vector X' = R * X between coordinate frames.
- **WHEN:** Transforming a measurement vector and its covariance matrix C from coordinate frame G1 to G2 in an EKF.
- **WHY:** Covariance is a quadratic second-moment operator, so linear state transformation X' = R * X requires congruence transformation C' = R * C * R^T; omitting the right-hand R^T produces an invalid, non-symmetric, or mis-scaled covariance matrix.
- **PROOF:** Covariance transformation derivation C' = E(X'X'^T) - E(X')E(X'^T) = R * C * R^T (Robotics StackExchange #2557) ([source](https://robotics.stackexchange.com/a/2557))

### `ROBO-045` — state_estimation (`PRIMARY`)
- **DON'T:** DO NOT rotate the Euler-angle covariance block using the same global rotation matrix used for Cartesian position.
- **WHEN:** Transforming a 6x6 covariance matrix for (x, y, z, roll, pitch, yaw) between coordinate frames G1 and G2.
- **WHY:** In robotics, position is typically defined in the global coordinate system while Euler angles are defined in the local coordinate system and behave non-intuitively under frame rotations, so applying the global position rotation matrix directly to Euler-angle variances corrupts orientation uncertainty.
- **PROOF:** 6-DoF pose covariance frame caveat for local Euler angles vs. global position (Robotics StackExchange #2557) ([source](https://robotics.stackexchange.com/a/2557))

### `ROBO-046` — state_estimation (`PRIMARY`)
- **DON'T:** DO NOT tune a multi-sensor or multi-state Kalman filter's Q and R matrices solely by setting the ratio from maximum allowed settling time.
- **WHEN:** Configuring process noise Q and measurement noise R across heterogeneous sensors or multiple states without experimental ground-truth data.
- **WHY:** Deriving the Q-to-R ratio from maximum settling time only enforces a minimum estimation responsiveness bound; it provides no principled weighting between different sensors or different states, yielding suboptimal fusion compared to characterizing noise against a fixed ground-truth state, reference sensor, or sensor datasheets.
- **PROOF:** Kalman filter Q/R tuning via settling-time ratio limitation (Robotics StackExchange #105) ([source](https://robotics.stackexchange.com/a/105))

### `ROBO-050` — uav_state_estimation (`PRIMARY`)
- **DON'T:** NEVER feed 1 Hz GPS measurements directly into a quadcopter stabilization loop, and DO NOT run a UAV attitude/position control loop at <= 50 Hz without multi-rate sensor fusion.
- **WHEN:** Controlling an unmanned aerial vehicle using 1 Hz GPS alongside 3-axis accelerometer, gyro, magnetometer, horizon sensor, and downward ultrasound.
- **WHY:** A 1 Hz GPS update is far too slow for flight stabilization—even 50 Hz sense-calculate-output loops cannot keep a quadcopter stable—leaving the controller without timely position/orientation/altitude estimates unless software filtering (e.g., a Kalman filter) fuses all raw sensors at full loop rate.
- **PROOF:** Multi-sensor UAV Kalman filter state reduction from 14-15 raw channels to 7 pose states (Robotics StackExchange #285) ([source](https://robotics.stackexchange.com/a/285))

### `ROBO-072` — surgical_robot_fault_recovery (`PRIMARY`)
- **DON'T:** DO NOT deploy a teleoperated surgical robot in an operating room without an immediately available manual non-robotic instrument fallback
- **WHEN:** During live minimally invasive procedures where a console-controlled surgical robot encounters runtime fault states
- **WHY:** In-procedure controller error lockups can remain unrecoverable even after an on-site manufacturer representative intervenes in the operating room, forcing immediate mid-case abandonment of the robot and conversion to conventional laparoscopic tools to complete the operation.
- **PROOF:** Mracek v. Bryn Mawr Hospital (3d Cir. Jan. 28, 2010) — da Vinci robot displayed 'error' messages during a June 9, 2005 prostatectomy, could not be restored by the surgical team or an Intuitive Surgical rep in the OR, and required switching to laparoscopic equipment ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-073` — robot_malfunction_liability (`PRIMARY`)
- **DON'T:** NEVER rely solely on mid-surgery robotic error messages and post-operative patient complications to survive summary judgment on strict malfunction liability
- **WHEN:** When litigating or defending strict malfunction liability claims arising from an intra-operative robotic system failure followed by medical complications
- **WHY:** Merely showing that a surgical robot displayed error messages, failed to restart, forced laparoscopic conversion, and preceded post-operative harm (such as gross hematuria, hospitalization, erectile dysfunction, and groin pain) does not establish the defect elements required to defeat summary judgment.
- **PROOF:** Mracek v. Bryn Mawr Hospital (3d Cir. Jan. 28, 2010, aff'g 610 F. Supp. 2d 401) — Third Circuit affirmed summary judgment for Intuitive Surgical on strict malfunction liability despite mid-prostatectomy da Vinci error lockup and post-op complications ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-074` — product_design_standards_liability (`PRIMARY`)
- **DON'T:** NEVER treat compliance with published industry safety standards as a dispositive legal defense against negligent product-design duty claims
- **WHEN:** When designing, certifying, or defending physical electromechanical hardware in negligence-based product-design tort litigation
- **WHY:** Courts evaluate negligent-design duty under a risk-utility balancing test in which compliance with industry standards is only one relevant factor and is explicitly non-dispositive, leaving compliant designs exposed to liability if risk outweighs utility.
- **PROOF:** Jablonski v. Ford Motor Co., 2011 IL 110096 (Ill. Sup. Ct. Sept. 22, 2011) — Illinois Supreme Court held that duty analysis in negligent-product-design cases encompasses risk-utility balancing and industry-standard compliance is not dispositive ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-075` — actuated_guard_fault_operation (`PRIMARY`)
- **DON'T:** DO NOT continue operating motorized cutting machinery after observing that its retractable safety guard sticks or returns slowly
- **WHEN:** During repeated field operation of powered hardware equipped with spring- or mechanically actuated blade or hazard guards
- **WHY:** Continuing to run equipment with a sticking guard leaves the active cutting element exposed between passes, causing severe operator injury while undermining subsequent negligence and breach-of-warranty claims when the user knowingly bypassed return or repair.
- **PROOF:** James A. McKinnon v. Skil Corporation, 638 F.2d 270 (1st Cir. Jan. 14, 1981) — professional floor installer observed sticking lower blade guard on Skil Model 559 Type 5 saw across prior uses without returning or complaining, was injured, and lost at jury verdict ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-076` — robotics_ip_commercialization (`PRIMARY`)
- **DON'T:** NEVER assign industrial robot IP under a fully integrated royalty-contingent purchase contract without explicit covenants to patent, manufacture, and market
- **WHEN:** When transferring ownership of a specialized robotic system design in exchange for an upfront payment plus contingent per-unit sales royalties
- **WHY:** A fully integrated Design Purchase Agreement that conditions additional compensation on unit sales imposes no implied obligation on the buyer to patent, manufacture, or market the robot, allowing the buyer to sell zero units for years with zero royalty liability.
- **PROOF:** Oliver v. Flow International Corp., 155 P.3d 140 (Wash. Ct. App. Dec. 18, 2006) — summary judgment affirmed for buyer who paid $150,000 upfront for Hydrogear's ultra-high-pressure water-jet tank-cleaning Robot and owed no royalties after selling zero units over three years ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-077` — surgical_robot_fda_controls (`PRIMARY`)
- **DON'T:** DO NOT operate or oversee electrified teleoperated surgical robot platforms without sufficient internal controls enforcing FDA regulatory compliance
- **WHEN:** When directors and senior officers manage FDA-regulated robotic surgical systems whose remotely actuated instruments carry electrical charges inside patients
- **WHY:** Knowingly failing to comply with FDA regulations and failing to maintain internal FDA-compliance controls—especially alongside insider stock sales—exposes leadership to surviving FRCP 23.1 and 12(b)(6) shareholder derivative fiduciary-duty lawsuits.
- **PROOF:** In re Intuitive Surgical Shareholder Derivative Litigation (N.D. Cal. Nov. 16, 2015) — Judge Davila denied defendants' FRCP 23.1 and 12(b)(6) motion to dismiss claims alleging knowing FDA noncompliance, inadequate internal controls on the da Vinci system, and insider trading ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-078` — drone_advisory_litigation_jurisdiction (`PRIMARY`)
- **DON'T:** NEVER plead direct FACA claims, Declaratory Judgment Act claims, or direct APA claims against the FAA Drone Advisory Committee entity itself
- **WHEN:** When litigating transparency or statutory compliance disputes arising from FAA advisory bodies integrating drones into the National Airspace System
- **WHY:** Federal courts lack subject-matter jurisdiction over standalone FACA claims, DJA claims, and APA claims brought directly against the Drone Advisory Committee itself, resulting in threshold jurisdictional dismissal.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court dismissed EPIC's FACA claims, DJA claim, and APA claims against the DAC for lack of subject-matter jurisdiction ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-079` — drone_committee_open_meetings (`PRIMARY`)
- **DON'T:** DO NOT rely on APA open-meetings claims to challenge closed-door deliberations of FAA Drone Advisory Committee subcommittees or task groups
- **WHEN:** When seeking judicial review of secret or non-public meetings held by Drone Advisory Committee subcommittees (DACSC) or task groups
- **WHY:** Federal courts dismiss APA open-meetings claims targeting closed-door meetings of DAC subcommittees and task groups for lack of subject-matter jurisdiction, blocking litigation aimed at forcing open attendance.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court held it lacked subject-matter jurisdiction over EPIC's APA open-meetings claims challenging secret meetings of the DACSC and three 2017–2018 DAC task groups ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-080` — drone_subcommittee_public_records (`PRIMARY`)
- **DON'T:** DO NOT use APA public-records claims to compel document disclosures from Drone Advisory Committee subcommittees (DACSC) or task groups
- **WHEN:** When demanding records under FACA transparency rules from subordinate working bodies of an FAA UAS airspace-integration advisory committee
- **WHY:** Unlike claims targeting the parent Drone Advisory Committee's public-records duties, APA claims aimed at the public-records obligations of the DAC Subcommittee and DAC task groups fail to state a cognizable claim and are dismissed.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court held EPIC's complaint failed to state a claim as to the public-records obligations of the DACSC and the three DAC task groups ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-081` — drone_advisory_records_exposure (`PRIMARY`)
- **DON'T:** NEVER assume FACA jurisdictional bars shield the parent FAA Drone Advisory Committee's public-records obligations from APA judicial review
- **WHEN:** When FAA or DOT officials govern parent-level UAS National Airspace System advisory committees (such as the DAC) and withhold committee records
- **WHY:** Even though direct FACA, DJA, open-meetings, and subcommittee claims are dismissed, federal courts recognize a cognizable APA claim against agency defendants for the parent Drone Advisory Committee's failure to satisfy public-records obligations.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court denied dismissal in part, holding EPIC stated a cognizable APA claim regarding the parent DAC's alleged failure to comply with public-records obligations ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-001` — actuators_and_materials (`ENCYC`)
- **DON'T:** NEVER model ferromagnetic, ferroelectric, elastomer, or shape-memory alloy components as memoryless single-valued functions.
- **WHEN:** Bidirectional actuation or sensing cycles involving phase transitions, internal friction, or magnetic/ferroelectric memory effects.
- **WHY:** Current state depends on past input history and direction of change, producing multi-valued hysteresis loops, strong nonlinearity, and irreversible thermodynamic energy dissipation that memoryless models fail to predict.
- **PROOF:** Ferromagnetic/ferroelectric hysteresis loops, rubber band deformation, and shape-memory alloys requiring history-dependent Preisach, Bouc–Wen, or Jiles–Atherton models. ([source](https://en.wikipedia.org/wiki/Hysteresis))

### `ROBO-002` — actuators_and_materials (`ENCYC`)
- **DON'T:** DO NOT assume slowing down the input sweep rate eliminates hysteresis offset in rate-independent hysteretic components.
- **WHEN:** Quasi-statically cycling rate-independent hysteretic materials (such as ferromagnetic cores) in an effort to eliminate loop lag.
- **WHY:** Only rate-dependent dynamic lag disappears as input variation slows; rate-independent hysteresis retains a persistent multi-valued loop and remanent memory regardless of sweep speed.
- **PROOF:** Rate-independent magnetic hysteresis loops versus rate-dependent dynamic lag. ([source](https://en.wikipedia.org/wiki/Hysteresis))

### `ROBO-004` — attitude_kinematics (`ENCYC`)
- **DON'T:** NEVER rely on a three-gimbal mechanical suspension for unrestricted 3-axis rotational freedom across full-attitude maneuvers.
- **WHEN:** Vehicle or payload rotation drives the axes of two of the three gimbals into a parallel configuration.
- **WHY:** Although all three individual gimbals still spin freely about their respective bearings, the two parallel axes span the same rotational direction, collapsing the mechanism into a degenerate 2D space and locking out rotation about the remaining orthogonal axis.
- **PROOF:** Three-dimensional three-gimbal mechanism degeneracy into a 2D rotational subspace under parallel-axis alignment. ([source](https://en.wikipedia.org/wiki/Gimbal_lock))

### `ROBO-005` — attitude_kinematics (`ENCYC`)
- **DON'T:** DO NOT parameterize 3D orientation with coordinate representations susceptible to gimbal-lock singularities without singularity protection.
- **WHEN:** Orientation coordinates approach critical alignment values of the remaining coordinate variables.
- **WHY:** At singular values of the other variables, one coordinate variable loses mathematical definition, removing 1 DOF from local attitude representation and control.
- **PROOF:** Coordinate-system generalization of gimbal lock where a variable loses definition at critical values of the other coordinates. ([source](https://en.wikipedia.org/wiki/Gimbal_lock))

### `ROBO-006` — autonomous_vehicle_operations (`ENCYC`)
- **DON'T:** NEVER assume autonomous self-drive mode legally shields a human safety backup driver from personal criminal liability during road testing.
- **WHEN:** Testing an autonomous vehicle on public roads in self-drive mode with a human safety backup driver seated at the controls.
- **WHY:** Even when prosecutors find the corporate vehicle developer not criminally responsible for a fatal collision, the human safety driver can be held individually criminally liable for failing to prevent the strike.
- **PROOF:** March 2019 Arizona prosecutorial ruling in the Death of Elaine Herzberg (Tempe Uber self-driving crash): Uber was ruled not criminally responsible while the backup driver was charged with negligent homicide and sentenced to three years' probation for endangerment. ([source](https://en.wikipedia.org/wiki/Death_of_Elaine_Herzberg))

### `ROBO-009` — control_theory (`ENCYC`)
- **DON'T:** NEVER implement single-threshold switching without intentional hysteresis on noisy or slowly varying process signals.
- **WHEN:** Switched controllers or comparators operating near a threshold where signal fluctuations cross the setpoint.
- **WHY:** Without history-dependent separation between turn-on and turn-off thresholds, minor oscillations repeatedly cross the single switching point and trigger rapid, unwanted repeated switching.
- **PROOF:** Thermostats and Schmitt triggers incorporating intentional hysteresis to prevent unwanted frequent switching. ([source](https://en.wikipedia.org/wiki/Hysteresis))

### `ROBO-010` — control_theory (`ENCYC`)
- **DON'T:** DO NOT leave a PID controller's integral term accumulating unchecked during large setpoint step changes.
- **WHEN:** Commanding a large step change in setpoint where a large error persists during the rise phase.
- **WHY:** The integrator accumulates a huge error sum during the rise; after the process variable crosses the setpoint, the accumulated integral remains positive and keeps driving the output upward until opposite-sign errors integrate long enough to unwind it, causing severe overshoot.
- **PROOF:** Integrator windup / reset windup overshoot dynamics in PID control loops. ([source](https://en.wikipedia.org/wiki/Integral_windup))

### `ROBO-011` — control_theory (`ENCYC`)
- **DON'T:** DO NOT use Bode plot stability rules on open-loop transfer functions that contain right-half-plane (RHP) singularities.
- **WHEN:** Assessing closed-loop stability of feedback systems whose open-loop transfer function has singularities in the right half of the complex plane.
- **WHY:** Standard Bode plots cannot handle open-loop transfer functions with right-half-plane singularities, whereas the Nyquist stability criterion explicitly accounts for them via contour encirclements.
- **PROOF:** Strecker–Nyquist stability criterion vs. Bode plot failure on transfer functions with RHP singularities. ([source](https://en.wikipedia.org/wiki/Nyquist_stability_criterion))

### `ROBO-012` — control_theory (`ENCYC`)
- **DON'T:** NEVER evaluate the graphical Nyquist stability criterion from an open-loop frequency response curve without knowing the exact count of open-loop right-half-plane singularities.
- **WHEN:** Using the open-loop Nyquist plot to determine closed-loop stability without explicitly solving for all poles and zeros.
- **WHY:** Although the Nyquist test avoids computing exact pole/zero locations, determining closed-loop stability from encirclements strictly requires knowing the count of each type of open-loop RHP singularity; omitting that count misclassifies unstable loops.
- **PROOF:** Strecker–Nyquist stability criterion requirement that the number of each type of RHP singularity be known. ([source](https://en.wikipedia.org/wiki/Nyquist_stability_criterion))

### `ROBO-013` — control_theory (`ENCYC`)
- **DON'T:** DO NOT apply the standard Nyquist stability criterion directly to nonlinear or time-varying feedback systems.
- **WHEN:** Feedback systems containing nonlinear operators or time-varying dynamics rather than LTI transfer functions.
- **WHY:** The Nyquist criterion is strictly restricted to linear time-invariant (LTI) systems; nonlinear or time-varying elements violate LTI frequency-response invariance and require nonlinear generalizations (circle criterion, scaled relative graph, or Lyapunov methods).
- **PROOF:** Linear time-invariant (LTI) restriction of the Strecker–Nyquist stability criterion (1930/1932), requiring the circle criterion, scaled relative graph, or Lyapunov methods for nonlinear operators. ([source](https://en.wikipedia.org/wiki/Nyquist_stability_criterion))

### `ROBO-014` — control_theory (`ENCYC`)
- **DON'T:** DO NOT rely on proportional-only (P) feedback without an integral (I) term when zero steady-state error is required under sustained load disturbances.
- **WHEN:** Controlling a process subject to persistent disturbances (such as a vehicle holding speed while climbing a hill).
- **WHY:** Proportional action responds solely to instantaneous error, so sustaining corrective actuator effort against a persistent disturbance leaves a lingering steady-state discrepancy unless an integral term accumulates past errors to eliminate it.
- **PROOF:** PID cruise-control hill-climb steady-state discrepancy elimination via integral action. ([source](https://en.wikipedia.org/wiki/PID_controller))

### `ROBO-016` — flight_control (`ENCYC`)
- **DON'T:** NEVER chase a lagging flight instrument (such as a vertical speed indicator) with continuous manual control reversals.
- **WHEN:** Human-in-the-loop vertical-rate tracking (e.g., targeting a 500 ft/min descent) where instrument response lags actual aircraft vertical speed.
- **WHY:** Because the VSI lags real vertical speed, the aircraft already slows below target descent rate while the pilot holds up-elevator waiting for the gauge; seeing the delayed gauge pass target prompts down-elevator overcorrection, adding pilot-response lag that reduces phase margin and couples into sustained porpoising oscillations.
- **PROOF:** MIL-HDBK-1797A Pilot-induced oscillation (PIO) vertical speed indicator (VSI) lag scenario and phase-margin erosion. ([source](https://en.wikipedia.org/wiki/Pilot-induced_oscillation))

### `ROBO-021` — mechanical_transmission (`ENCYC`)
- **DON'T:** NEVER specify literal zero backlash in reversing mechanical couplings, gear trains, or mechanical valve tappets.
- **WHEN:** Physical mechanical transmissions subject to lubrication requirements, manufacturing tolerances, load deflection, and thermal expansion.
- **WHY:** Eliminating all clearance removes the physical allowance required for lubricant films, thermal expansion, elastic deflection under load, and machining errors, causing mated parts to bind and jam.
- **PROOF:** Mated gear trains and valve-train mechanical tappets requiring specified lash clearance to operate without binding. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `ROBO-022` — mechanical_transmission (`ENCYC`)
- **DON'T:** DO NOT assume commanded direction reversals in a geared or coupled linkage immediately transmit force or motion to the driven element.
- **WHEN:** Reversing motion direction across mated gear teeth or mechanical couplings, especially as wear increases inter-part clearance.
- **WHY:** Upon reversal, the driving part must traverse the entire clearance gap ('lost motion' or slop) before applying appreciable force or displacement to the next part in sequence.
- **PROOF:** Direction-reversal lost-motion deadband in mated gear trains and railway couplings, worsened by cumulative mechanical wear. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `ROBO-038` — signal_processing (`ENCYC`)
- **DON'T:** NEVER sample a continuous signal or downsample a discrete signal without first applying a low-pass anti-aliasing filter (AAF) to strip frequencies above fs/2.
- **WHEN:** Sampling frequency fs is below twice the highest frequency component in the input signal (exceeding fs/2), or downsampling from a higher to a lower sampling rate.
- **WHY:** Components above fs/2 generate sample sequences identical to lower-frequency aliases; standard reconstruction interpolates using low-frequency components, injecting phantom low-frequency distortion or moiré artifacts absent from the original signal.
- **PROOF:** Temporal aliasing (stroboscopic effect) and spatial aliasing (moiré patterns) prevented by pre-sampling anti-aliasing filters at the Nyquist frequency fs/2. ([source](https://en.wikipedia.org/wiki/Aliasing))

### `ROBO-039` — signal_processing (`ENCYC`)
- **DON'T:** DO NOT assume sampling at 2x signal bandwidth guarantees exact reconstruction when the signal is not strictly band-limited.
- **WHEN:** Uniform periodic sampling of any continuous signal whose Fourier transform is non-zero outside a finite frequency region, without auxiliary signal constraints (such as compressed sensing).
- **WHY:** The theorem's exact-reconstruction guarantee holds strictly for functions with a finite-support Fourier transform; out-of-band spectral energy violates that condition and prevents exact recovery from uniform samples alone.
- **PROOF:** Nyquist–Shannon sampling theorem (first proven by Kinnosuke Ogura in 1920) finite-support Fourier transform requirement. ([source](https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem))

### `ROBO-041` — state_estimation (`ENCYC`)
- **DON'T:** NEVER rely on a standard Kalman filter as a minimum-mean-squared-error optimal estimator when noise is biased or non-Gaussian.
- **WHEN:** State estimation or sensor fusion where process or measurement errors have a non-zero mean bias or non-normal probability distribution.
- **WHY:** Kalman filtering derives its MMSE optimality and Gaussian covariance-weighted update strictly from the assumption that random errors are zero-mean Gaussian; violating those assumptions breaks optimality and distorts state updates.
- **PROOF:** Rudolf E. Kálmán's zero-mean normal (Gaussian) error optimality assumption for linear quadratic estimation. ([source](https://en.wikipedia.org/wiki/Kalman_filter))

### `ROBO-047` — structural_dynamics (`ENCYC`)
- **DON'T:** NEVER subject a lightly damped mechanical, electrical, or dynamic system to periodic external forces or vibrations at or near its natural/resonant frequency.
- **WHEN:** Systems with very little damping where an oscillating external force matches or approaches the resonant frequency (just below the natural frequency).
- **WHY:** The system absorbs and stores vibrational energy at a relative maximum amplitude response, amplifying even small periodic forces into large-amplitude oscillations that cause excessive vibration or structural failure.
- **PROOF:** Mechanical and dynamic system resonance energy-storage response under low damping ([source](https://en.wikipedia.org/wiki/Resonance))

### `ROBO-048` — system_identification (`ENCYC`)
- **DON'T:** NEVER select or deploy a parametric/polynomial model whose parameter count equals or exceeds the observation count, nor select models solely by training-set fit.
- **WHEN:** Model function-class complexity is oversized relative to dataset size, or model selection criteria optimize training-set performance rather than unseen-data generalization.
- **WHY:** Excess parameters absorb residual noise as underlying structure, allowing the model to memorize the training observations completely while failing severely on unseen data or future predictions.
- **PROOF:** Parameter-count >= observation-count memorization and polynomial overfitting in mathematical modeling. ([source](https://en.wikipedia.org/wiki/Overfitting))

### `ROBO-049` — system_identification (`ENCYC`)
- **DON'T:** DO NOT fit a linear model to data governed by nonlinear relationships.
- **WHEN:** Modeling nonlinear dynamics with a linear function class lacking the nonlinear terms or parameters of the true structure.
- **WHY:** The restricted linear model cannot capture the underlying nonlinear structure (underfitting), producing systematic error and poor predictive performance.
- **PROOF:** Underfitting of linear models applied to nonlinear data. ([source](https://en.wikipedia.org/wiki/Overfitting))

## Tier A — Empirical Failure Modes & Postmortems (21)

### `ROBO-051` — damage_aware_simulation (`PRIMARY`)
- **DON'T:** NEVER train, collect demonstrations for, or benchmark household manipulation policies in damage-blind simulators that omit mechanical, thermal, and fluid damage physics.
- **WHEN:** Sim-to-real training or safety evaluation of household manipulation policies (RL, imitation learning, or VLAs) in MuJoCo or Omniverse physics engines.
- **WHY:** Simulators without explicit conversion of contact forces, temperature changes, and liquid interactions into mechanical, thermal, and fluid damage signals reward policies that pass task-completion checks while breaking objects, causing thermal damage, or spilling fluids upon real-world transfer.
- **PROOF:** OopsieVerse / DamageSim benchmark across OmniGibson (Nvidia Omniverse) and RoboCasa (MuJoCo) exposing physical damage in state-of-the-art VLA policies (arXiv:2606.31993v1). ([source](http://arxiv.org/abs/2606.31993v1))

### `ROBO-052` — failure_diagnosis (`PRIMARY`)
- **DON'T:** NEVER rely on visual observations alone without proprioceptive dynamics when diagnosing manipulation failures or localizing failure onset.
- **WHEN:** Detecting, categorizing, and identifying the earliest moment a closed-loop manipulation trajectory diverges from valid execution using Vision-Language Models (VLMs).
- **WHY:** External RGB frames lack the fine-grained temporal precision and internal state observability at action boundaries needed to detect subtle kinematic or physical deviations when they begin, delaying diagnosis until visible downstream failure occurs.
- **PROOF:** ProTracer framework and FailTime synchronized visual-proprioceptive benchmark demonstrating failure onset localization improvements over vision-only diagnosis (arXiv:2609.21369v2). ([source](http://arxiv.org/abs/2609.21369v2))

### `ROBO-053` — robot_manipulation_safety (`PRIMARY`)
- **DON'T:** NEVER use nominal task-completion success rate as a proxy for physical safety in household robotic manipulation.
- **WHEN:** Evaluating or deploying manipulation policies and vision-language safety monitors across household policy rollouts involving object drops or collision hazards.
- **WHY:** Manipulation policies frequently achieve task goals via unsafe-success trajectories containing dropped objects or unintended collisions that binary success metrics never penalize, while zero-shot VLMs struggle to detect unsafe onset without multi-view fine-tuning.
- **PROOF:** SafeCasa household manipulation benchmark disentangling safe-success, safe-failure, unsafe-success, and unsafe-failure trajectories (arXiv:2611.38430v1). ([source](http://arxiv.org/abs/2611.38430v1))

### `ROBO-054` — sim_to_real_rl (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on deterministic simulation physics paired with manual heuristic domain randomization when training sim-to-real RL manipulation policies.
- **WHEN:** Training RL manipulation policies in real-time simulators for deployment on physical robots with modeling imprecision and sensor/actuator noise.
- **WHY:** Heuristic domain randomization requires task-dependent manual tuning of bounded parameters and leaves policies brittle to unmodeled real-world variance, whereas intrinsic stochasticity of real-time simulation (RT-IS) driven by hardware utilization injects task-agnostic stochasticity matching physical robot variance.
- **PROOF:** Real-Time Intrinsic Stochasticity (RT-IS) vs. conventional heuristic domain randomization experiments on simulated and physical manipulation robots (arXiv:2304.06056v2). ([source](http://arxiv.org/abs/2304.06056v2))

### `ROBO-055` — vla_safety_evaluation (`PRIMARY`)
- **DON'T:** NEVER restrict safety evaluation of Vision-Language-Action (VLA) manipulation policies to execution-time collisions or terminal completion while ignoring initial-state and post-completion final-state hazards.
- **WHEN:** Benchmarking or auditing closed-loop vision-language-conditioned manipulation policies across multi-stage household/tabletop tasks.
- **WHY:** Nominal task completion frequently coexists with safety violations across three distinct lifecycle phases—unresolved Initial-State Hazards prior to target contact, unsafe Execution-Time interactions, and unstable Final-State Hazards left after completion—causing single-phase checks to miss severe policy-specific failure modes.
- **PROOF:** SafeStage 97-scenario lifecycle benchmark demonstrating distinct stage-specific violation profiles across VLA and world-model policies (arXiv:2609.21223v1). ([source](http://arxiv.org/abs/2609.21223v1))

### `ROBO-058` — quadrotor_spectral_skill_transfer (`PRIMARY`)
- **DON'T:** NEVER deploy simulator-learned spectral skill representations zero-shot onto physical quadrotors without discovering orthogonal real-world skills when transition dynamics differ between sim and reality.
- **WHEN:** When transferring MDP spectral-decomposition linear state-action value representations from simulation to physical aerial robots such as Crazyflie 2.1 quadrotors across multiple tasks.
- **WHY:** Spectral decomposition yields skill representations that linearly represent state-action value functions only across tasks sharing identical transition dynamics; when real-world quadrotor dynamics diverge from the simulator, simulator-only skills fail to span the altered dynamics and sacrifice up to 30.2% controller performance unless orthogonal skills are learned from real data.
- **PROOF:** "Skill Transfer and Discovery for Sim-to-Real Learning: A Representation-Based Viewpoint" — Crazyflie 2.1 quadrotor transfer from simulation to hovering, takeoff, landing, and trajectory tracking shows orthogonal real-world skill discovery narrows the dynamics gap and improves real controller performance by up to 30.2%. ([source](http://arxiv.org/abs/2404.05051v1))

### `ROBO-059` — visuomotor_sim_texture_swap (`PRIMARY`)
- **DON'T:** NEVER rely solely on simulator ray-tracing with texture-swap augmentation or ungrounded generative editing to synthesize RGB training data for sim-to-real visuomotor policies.
- **WHEN:** When training visuomotor manipulation policies (e.g., diffusion policy, pi_0.5, MolmoBot) entirely on simulated camera frames for zero-shot deployment across static and moving viewpoints.
- **WHY:** Simulated renders diverge visually from real camera streams, and existing image-editing, video-generation, and neural-rendering baselines suffer from weak geometric consistency across moving cameras and poor cross-scenario generalization, causing ray-tracing with texture-swap augmentation to transfer poorly compared to pixel-aligned rendering grounded in real reference images.
- **PROOF:** "RobotDLSS: Sim-to-Real Rendering from Reference Images" — Diffusion policy, pi_0.5, and MolmoBot trained purely on simulated data generalize significantly worse under ray-tracing with texture-swap augmentation than under reference-grounded pixel-aligned RobotDLSS synthesis. ([source](http://arxiv.org/abs/2612.14021v2))

### `ROBO-060` — sim_policy_eval_visual_matching (`PRIMARY`)
- **DON'T:** NEVER treat hand-tuned visual matching in simulation as an accurate benchmark for evaluating real-robot visuomotor policies when real scene reference images exist.
- **WHEN:** When running closed-loop simulated evaluations (such as SIMPLER) to measure or compare the real-world performance of trained visuomotor manipulation policies.
- **WHY:** Hand-tuned visual matching fails to faithfully match the pixel-aligned photorealistic appearance of target real-world scenes and objects across viewpoints, biasing closed-loop policy evaluation relative to reference-grounded rendering.
- **PROOF:** "RobotDLSS: Sim-to-Real Rendering from Reference Images" — Reference-grounded pixel-aligned rendering outperforms hand-tuned visual matching in SIMPLER when evaluating real-robot policies in simulation. ([source](http://arxiv.org/abs/2612.14021v2))

### `ROBO-061` — av_relative_crash_risk_inference (`PRIMARY`)
- **DON'T:** NEVER estimate or claim relative per-mile crash risk between autonomous vehicles and human-driven vehicles from sparse AV crash logs without fine-grained vehicle exposure data.
- **WHEN:** When analyzing municipal autonomous testing permit crash records alongside human-driven vehicle crash databases without zone- and time-matched fleet mileage exposure.
- **WHY:** Sparse AV crash counts paired with missing fine-grained mileage exposure confound per-mile risk comparisons between AVs and human drivers across urban zones, preventing valid estimation of relative per-mile crash rates even when joint Poisson models can rank zone-level crash counts.
- **PROOF:** "Spatiotemporal Crash Prediction for Autonomous Vehicle Deployment: A Case Study in San Francisco" — Analysis of California AV testing permit crashes across 65 San Francisco zones restricts modeling to AV crash counts rather than relative per-mile AV-vs-HV risk due to limited fine-grained exposure data. ([source](http://arxiv.org/abs/2612.31415v1))

### `ROBO-062` — av_crash_absolute_count_transfer (`PRIMARY`)
- **DON'T:** NEVER trust transferred spatiotemporal AV crash models for absolute crash-count predictions across unseen years or new cities even when zone-ranking accuracy appears stable.
- **WHEN:** When extrapolating a joint HV/AV Poisson crash model across temporal holdouts or geospatial splits into regions with zero observed AV crashes.
- **WHY:** Although a shared zone-time baseline scaled by fleet mileage with covariate multipliers preserves relative crash rankings across zones, temporal shifts and spatial configuration differences cause absolute predicted AV crash counts to drift significantly across years and geographies.
- **PROOF:** "Spatiotemporal Crash Prediction for Autonomous Vehicle Deployment: A Case Study in San Francisco" — Temporal holdouts and geospatial cross-city proxy splits across 65 San Francisco zones yield consistent zone risk rankings while absolute-count accuracy varies across years and spatial configurations. ([source](http://arxiv.org/abs/2612.31415v1))

### `ROBO-063` — av_crash_sim_collision_maximization (`PRIMARY`)
- **DON'T:** NEVER optimize simulated traffic crash generators solely to maximize collision occurrence without conditioning on real-world human pre-impact behavior and crash-type priors.
- **WHEN:** When generating synthetic multi-agent traffic crash scenarios for closed-loop safety validation of autonomous vehicle planners.
- **WHY:** Generating adversarial traffic purely to raise collision counts ignores how human-involved crashes evolve before impact and how real crash types are distributed, distorting collision dynamics and geometry so AV safety evaluations test unrealistic accidents.
- **PROOF:** "Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation" — Existing collision-increasing scenario generators fail to reproduce real-world pre-impact evolution and crash-type distributions, motivating CrashSim's real-world-prior conditioning. ([source](http://arxiv.org/abs/2610.04366v1))

### `ROBO-064` — av_planner_eval_naturalistic_only (`PRIMARY`)
- **DON'T:** NEVER rely solely on naturalistic driving datasets like nuScenes to evaluate or compare the safety capabilities of autonomous vehicle motion planners.
- **WHEN:** When benchmarking autonomous vehicle planning stacks in closed-loop simulation to expose safety capability gaps prior to deployment.
- **WHY:** Naturalistic driving benchmarks rarely contain realistic crash and near-crash pre-impact dynamics, masking capability-level planner failures and failing to separate stronger from weaker planners in closed-loop safety tests.
- **PROOF:** "Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation" — Closed-loop evaluation of five AV planners shows the 4,000+ scenario nuCrash dataset exposes planner safety capability differences that nuScenes fails to surface. ([source](http://arxiv.org/abs/2610.04366v1))

### `ROBO-065` — world_action_zero_shot_sim2real (`PRIMARY`)
- **DON'T:** NEVER deploy a video-diffusion world-action model trained solely on synthetic simulation priors zero-shot onto physical manipulation hardware expecting high-reliability execution without real-robot data or fallback guards.
- **WHEN:** When deploying video-diffusion visuomotor world-action models (e.g., Cosmos Policy) trained purely on ~800 domain-randomized synthetic demonstrations per task to real manipulators (e.g., Franka).
- **WHY:** Even with extensive domain randomization and hundreds of motion-planned synthetic demonstrations per task, residual visual and physical sim-to-real discrepancies cap zero-shot physical manipulation reliability at 35% average success across lifting, drawer opening, and pick-and-place.
- **PROOF:** "Efficient Sim-to-Real Transfer of World-Action Models from Synthetic Priors" — Cosmos Policy trained on ~800 domain-randomized AnyTask synthetic demonstrations per task with zero real demonstrations attains only a 35% average success rate zero-shot on a Franka robot across lifting, drawer opening, and pick-and-place. ([source](http://arxiv.org/abs/2606.31101v1))

### `ROBO-066` — av_nominal_eval_confidence_blindspot (`PRIMARY`)
- **DON'T:** NEVER treat collision-free nominal rollouts in urban driving simulations as evidence that an autonomous vehicle policy is robust against minimal state or control disturbances.
- **WHEN:** When validating a black-box autonomous driving system across single- and multi-agent urban scenarios where standard unperturbed runs appear safe.
- **WHY:** Even when nominal driving performance looks strong, offline reward modeling over state-action pairs uncovers pockets of low-confidence driving decisions where minimal perturbation attacks trigger large spikes in collisions and offroad steering events.
- **PROOF:** "ReMAV: Reward Modeling of Autonomous Vehicles for Finding Likely Failure Events" — Minimal perturbation disturbances on reward-modeled low-confidence states in urban driving raise vehicle collisions by 35%, road object collisions by 23%, pedestrian collisions by 48%, and offroad steering by 50%. ([source](http://arxiv.org/abs/2308.14550v2))

### `ROBO-067` — av_adversarial_full_state_search (`PRIMARY`)
- **DON'T:** NEVER train active black-box adversarial failure finders across an autonomous vehicle's entire state space via online interaction without first isolating low-confidence decision regions offline.
- **WHEN:** When stress-testing black-box autonomous vehicle controllers with limited simulation budget to discover likely collision and offroad failure events.
- **WHY:** Actively exploring the full unpruned state space via environment interaction wastes search effort in confident nominal regimes where perturbations rarely cause failures, whereas offline reward modeling focuses minimal disturbances directly on uncertain decision states.
- **PROOF:** "ReMAV: Reward Modeling of Autonomous Vehicles for Finding Likely Failure Events" — Using offline state-action reward modeling to prune the search space to uncertain states before applying minimal perturbations significantly outperforms baseline adversarial testers across three urban scenarios. ([source](http://arxiv.org/abs/2308.14550v2))

### `ROBO-068` — av_online_multistep_diffusion_planner (`PRIMARY`)
- **DON'T:** NEVER run an un-distilled multi-step (e.g., 1000-step) denoising diffusion probabilistic failure sampler inside a real-time closed-loop intersection motion planner.
- **WHEN:** When sampling collision-causing sensor noise sequences conditioned on intruder relative position and velocity at every step of an online intersection planner.
- **WHY:** Iterative 1000-step denoising imposes excessive per-cycle inference latency that breaks real-time planning deadlines in intersection maneuvers, requiring adversarial distillation into a single-step diffusion sampler to retain failure-sampling quality at real-time speed.
- **PROOF:** "Robust Planning for Autonomous Vehicles with Diffusion-Based Failure Samplers" — A 1000-step DDPM trained to generate collision-causing sensor noise at four-way intersections must be GAN-distilled into a single-step diffusion model to achieve fast online inference for the robust planner. ([source](http://arxiv.org/abs/2507.11991v1))

### `ROBO-069` — av_intersection_idm_noise_blindness (`PRIMARY`)
- **DON'T:** NEVER rely on deterministic baseline car-following controllers such as the Intelligent Driver Model (IDM) at four-way intersections without accounting for collision-inducing sensor noise.
- **WHEN:** When controlling an autonomous vehicle through high-risk four-way intersections with crossing intruders and perception sensor noise.
- **WHY:** IDM assumes nominal state estimates and ignores how intruder-conditioned sensor noise sequences induce collisions, leading to substantially higher intersection collision failure rates and traffic delays than planners that sample potential sensor-noise failure modes online.
- **PROOF:** "Robust Planning for Autonomous Vehicles with Diffusion-Based Failure Samplers" — Four-way intersection simulation experiments show the baseline Intelligent Driver Model suffers significantly higher failure and delay rates than a planner informed by sampled sensor-noise failure cases. ([source](http://arxiv.org/abs/2507.11991v1))

### `ROBO-070` — av_e2e_route_hijacking (`PRIMARY`)
- **DON'T:** NEVER rely solely on local safety monitors (collision or lane-departure triggers) and continual replanning to protect vision-based end-to-end autonomous vehicles from physical visual attacks.
- **WHEN:** When operating vision-based end-to-end driving stacks without human operators in traffic behind vehicles capable of displaying dynamic rear visual patterns.
- **WHY:** Continual replanning and normal-driving safety checks only catch acute short-lived failures; an adversary running a closed-loop rear-camera feedback loop (JackZebra) selects adversarial display patches online as steering primitives to maintain temporal persistence across changing viewpoints, lighting, weather, and traffic, gradually diverting the vehicle to an attacker-chosen stop while it continues to drive normally.
- **PROOF:** Beyond Crash: Hijacking Your Autonomous Vehicle for Fun and Profit (JackZebra closed-loop route-hijacking evaluation in simulated and real-world scenarios) ([source](http://arxiv.org/abs/2602.07249v2))

### `ROBO-071` — av_closed_loop_patch_testing (`PRIMARY`)
- **DON'T:** DO NOT restrict physical adversarial robustness evaluations of vision-based driving policies to static, open-loop patches that only test for immediate crashes or traffic-rule violations.
- **WHEN:** When benchmarking or red-teaming end-to-end vision-based autonomous driving models in simulation or real-world scenarios for adversarial resilience.
- **WHY:** Static open-loop attacks induce transient perception or control errors that fail across changing viewpoints, lighting, weather, and victim replanning; testing only for acute failures misses closed-loop adversaries that convert patches into feedback-selected steering primitives based on observed victim behavior to achieve long-horizon route-integrity compromise.
- **PROOF:** Beyond Crash: Hijacking Your Autonomous Vehicle for Fun and Profit (JackZebra interactive patch-selection attack on end-to-end vision driving stacks) ([source](http://arxiv.org/abs/2602.07249v2))

### `ROBO-082` — pid_manual_tuning (`PRIMARY`)
- **DON'T:** DO NOT tune Ki or Kd before zeroing both constants and raising Kp enough to reach near the setpoint.
- **WHEN:** Manually tuning a PID controller from scratch on an unstable or unmodeled plant like an inverted pendulum.
- **WHY:** Keeping Kp too low prevents the plant from ever approaching the setpoint, and leaving nonzero Ki or Kd active from the start prevents isolating proportional behavior before tuning integral oscillation and derivative overshoot.
- **PROOF:** DigiKey talk 'How to Tune a PID Controller for an Inverted Pendulum | DigiKey (part 1)' demonstrates setting Ki and Kd to zero first, raising Kp from a low initial guess until the output approaches the 180-degree setpoint, and only then tuning Ki and Kd. ([source](https://www.youtube.com/watch?v=hRnofMxEf3Q))

### `ROBO-083` — pid_manual_tuning (`PRIMARY`)
- **DON'T:** DO NOT increase integral gain (Ki) beyond controlled setpoint oscillation into closed-loop instability.
- **WHEN:** Adjusting the integral gain Ki after proportional gain Kp has brought the system near the target setpoint.
- **WHY:** Adding excessive integral gain while tuning around the setpoint drives the feedback loop unstable rather than producing steady oscillation that derivative gain (Kd) can subsequently damp to remove overshoot.
- **PROOF:** DigiKey talk 'How to Tune a PID Controller for an Inverted Pendulum | DigiKey (part 1)' states to tune Ki 'so that we oscillate around the set point without causing the system to become unstable' before tuning Kd to remove overshoot. ([source](https://www.youtube.com/watch?v=hRnofMxEf3Q))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `ROBO-056` — control_theory (`ENCYC`)
- **DON'T:** DO NOT analyze or debug a closed-loop feedback system using one-way subsystem cause-and-effect reasoning.
- **WHEN:** Any coupled loop where system outputs are routed back as inputs so subsystem A influences subsystem B while B simultaneously influences A.
- **WHY:** Mutual coupling turns linear causal chains into circular arguments where cause and effect cannot be isolated locally, invalidating predictions unless the entire feedback loop is analyzed as a whole.
- **PROOF:** Circular causality breakdown in closed-loop feedback systems. ([source](https://en.wikipedia.org/wiki/Feedback))

### `ROBO-057` — flight_control (`ENCYC`)
- **DON'T:** DO NOT treat elevator pitch commands as decoupled from airspeed during manual climb or descent stabilization.
- **WHEN:** Manually regulating climb or descent rate in fixed-wing flight via elevator and power inputs.
- **WHY:** Applying up-elevator to climb simultaneously reduces airspeed while throttle changes do not register immediately on indicated airspeed, shifting aircraft response and inducing pilots to command alternating opposing overcorrections.
- **PROOF:** Aircraft-pilot coupling (porpoising) from up-elevator airspeed loss and delayed airspeed indication in MIL-HDBK-1797A Pilot-induced oscillation. ([source](https://en.wikipedia.org/wiki/Pilot-induced_oscillation))
