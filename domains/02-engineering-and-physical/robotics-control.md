# Robotics, Control & Autonomous Vehicles (`89` walls · `45` code-provable [50.6%] · `44` informal-only · `16` Diamond S3)

> Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (56)

### `ROBO-008` — control_barrier_functions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER formulate a torque-level quadrotor Control Barrier Function (CBF) without resolving the fourth-order mixed-relative-degree coupling between position safety constraints and body torques.
- **WHEN:** Synthesizing torque-optimizing CBF obstacle-avoidance controllers directly over full 6-DoF nonlinear rigid-body quadrotor dynamics.
- **WHY:** Position-space obstacle constraints exhibit fourth-order and mixed relative degree with respect to thrust and rotational torque inputs; naive low-order CBF derivatives fail to expose control torques cleanly, requiring integral high-order CBFs to retain direct torque authority and guarantee constraint satisfaction.
- **PROOF:** Integral high-order fourth-order CBF formulation validated on full nonlinear quadrotor dynamics in simulation and real flight (arXiv:2610.14522v1). ([source](http://arxiv.org/abs/2610.14522v1))

### `ROBO-034` — quadrotor_safety_control (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER decouple a high-level position safety filter from low-level attitude/torque control via reference modification in agile obstacle-rich quadrotor navigation.
- **WHEN:** Navigating cluttered environments under full nonlinear rigid-body quadrotor dynamics and torque-level actuation.
- **WHY:** A hierarchical safety filter that only alters position setpoints for an independent attitude tracker creates a dynamical mismatch between translational safety objectives and actual attitude evolution, leaving the safety layer without direct authority over body torques and allowing obstacle collisions.
- **PROOF:** Fourth-order Control Barrier Function (CBF) quadrotor flight experiments demonstrating reference-tracking hierarchical mismatch vs. torque-level CBF safety (arXiv:2610.14522v1). ([source](http://arxiv.org/abs/2610.14522v1))

### `ROBO-045` — state_estimation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rotate the Euler-angle covariance block using the same global rotation matrix used for Cartesian position.
- **WHEN:** Transforming a 6x6 covariance matrix for (x, y, z, roll, pitch, yaw) between coordinate frames G1 and G2.
- **WHY:** In robotics, position is typically defined in the global coordinate system while Euler angles are defined in the local coordinate system and behave non-intuitively under frame rotations, so applying the global position rotation matrix directly to Euler-angle variances corrupts orientation uncertainty.
- **PROOF:** 6-DoF pose covariance frame caveat for local Euler angles vs. global position (Robotics StackExchange #2557) ([source](https://robotics.stackexchange.com/a/2557))

### `ROBO-132` — fluid_structure_actuation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT drive a fluid-coupled syringe plunger with a bare constant force when air or a cap can occupy the needle while the plunger carries liquid-column armature.
- **WHEN:** Simulating force-controlled syringe actuation or compliant finger pushes on a plunger stabilized by static liquid-column added mass (inertance rho*L*A^2/a).
- **WHY:** Because the liquid-column armature is fixed in the model to prevent <8 us explicit instability, the plunger carries ~1 kg of phantom mass while air escapes unresisted, gathering momentum to slam the liquid meniscus, rebound below 101 kPa, and aspirate air back through the needle.
- **PROOF:** alloy docs/known_gaps/syringe-force-push-air-phase.md: a 2 N push on a 3 mL barrel with 0.3 mL air and 1.01 kg armature accelerated to 0.11 m/s in 60 ms, rammed the liquid, oscillated 50-205 kPa, and drew air back in below 101 kPa. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/syringe-force-push-air-phase.md))

### `ROBO-138` — gpu_float32_solver_stability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER step long chains of light ball-jointed bodies (>=6-10 links) on float32 GPU Newton solvers at default impratio, and NEVER override automatic CG fallback with explicit <option solver="Newton">.
- **WHEN:** Simulating necklaces, bead chains, or multi-link rigid ropes loaded via MJCF/URDF/USD on MuJoCo Warp (GPU or CPU warp route).
- **WHY:** Ill-conditioned mass matrices of long nested chains of tiny inertias under impact impulse blow up the single-precision Newton solver upon first contact, whereas double-precision CPU MuJoCo C or the CG solver remains finite unless <option solver=...> blocks screening.
- **PROOF:** alloy docs/known_gaps/robot-long-chain-first-contact.md: 10-30 8 mm steel beads on ball joints stayed finite in air and on CPU MuJoCo C, but went NONFINITE_Q/QD (INVALID) immediately at ground contact (t=0.047 s) on MuJoCo Warp Newton solver. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/robot-long-chain-first-contact.md))

### `ROBO-139` — inertial_navigation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER integrate raw angular-rate outputs from a saturated IMU into attitude quaternions without saturation-flag gating and attitude re-acquisition logic
- **WHEN:** When impulsive aerodynamic or mechanical torques push gyroscope rotation rates past full-scale limits and trigger IMU saturation flags
- **WHY:** Integrating a clipped constant threshold rate across an unverified IMU software saturation-flag persistence (~1 s instead of an assumed 15 ms) causes rapid unbounded drift in propagated orientation, flipping the estimated vehicle attitude (~165 degrees) nearly upside down.
- **PROOF:** ExoMars Schiaparelli EDM (Oct 19, 2016, ESA): ESA Inquiry Board (May 2017, DG-I/2017/546/TTN) confirmed parachute inflation triggered 2.5 Hz oscillations that saturated the IMU pitch axis; GNC integrated the clipped constant rate over the saturation-flag persistence time (assumed 15 ms, actually ~1 s), inducing a ~165-deg attitude error. ([source](https://www.esa.int/articles/schiaparelli-landing-investigation-completed))

### `ROBO-140` — gnc_software (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow sensor-fused altitude estimates below terrain level (negative AGL) to satisfy landing state-machine transitions without velocity/time plausibility guards
- **WHEN:** When radar altimeter slant-range updates are forced into a navigation filter after a consistency-check timeout alongside a corrupted attitude estimate
- **WHY:** Projecting valid radar ranges through an inverted (>90 deg) attitude cosine outputs a physically impossible negative altitude; if the energy/altitude landing predicate lacks lower bounds or time/velocity cross-checks, negative potential energy overwhelms kinetic energy and triggers surface-mode shutdown kilometers above ground.
- **PROOF:** ExoMars Schiaparelli EDM (Oct 19, 2016, ESA): ESA Inquiry Board (May 24, 2017) found the ~165-deg attitude error combined with radar Doppler measurements forced after a >5 s consistency timeout yielded negative altitude, causing chute release and 3 s (vs. 30 s) thruster shutoff at 3.7 km and a 540 km/h (~150 m/s) crash. ([source](https://www.esa.int/articles/schiaparelli-landing-investigation-completed))

### `ROBO-073` — robot_malfunction_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on mid-surgery robotic error messages and post-operative patient complications to survive summary judgment on strict malfunction liability
- **WHEN:** When litigating or defending strict malfunction liability claims arising from an intra-operative robotic system failure followed by medical complications
- **WHY:** Merely showing that a surgical robot displayed error messages, failed to restart, forced laparoscopic conversion, and preceded post-operative harm (such as gross hematuria, hospitalization, erectile dysfunction, and groin pain) does not establish the defect elements required to defeat summary judgment.
- **PROOF:** Mracek v. Bryn Mawr Hospital (3d Cir. Jan. 28, 2010, aff'g 610 F. Supp. 2d 401) — Third Circuit affirmed summary judgment for Intuitive Surgical on strict malfunction liability despite mid-prostatectomy da Vinci error lockup and post-op complications ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-076` — robotics_ip_commercialization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assign industrial robot IP under a fully integrated royalty-contingent purchase contract without explicit covenants to patent, manufacture, and market
- **WHEN:** When transferring ownership of a specialized robotic system design in exchange for an upfront payment plus contingent per-unit sales royalties
- **WHY:** A fully integrated Design Purchase Agreement that conditions additional compensation on unit sales imposes no implied obligation on the buyer to patent, manufacture, or market the robot, allowing the buyer to sell zero units for years with zero royalty liability.
- **PROOF:** Oliver v. Flow International Corp., 155 P.3d 140 (Wash. Ct. App. Dec. 18, 2006) — summary judgment affirmed for buyer who paid $150,000 upfront for Hydrogear's ultra-high-pressure water-jet tank-cleaning Robot and owed no royalties after selling zero units over three years ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-078` — drone_advisory_litigation_jurisdiction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER plead direct FACA claims, Declaratory Judgment Act claims, or direct APA claims against the FAA Drone Advisory Committee entity itself
- **WHEN:** When litigating transparency or statutory compliance disputes arising from FAA advisory bodies integrating drones into the National Airspace System
- **WHY:** Federal courts lack subject-matter jurisdiction over standalone FACA claims, DJA claims, and APA claims brought directly against the Drone Advisory Committee itself, resulting in threshold jurisdictional dismissal.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court dismissed EPIC's FACA claims, DJA claim, and APA claims against the DAC for lack of subject-matter jurisdiction ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-079` — drone_committee_open_meetings (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on APA open-meetings claims to challenge closed-door deliberations of FAA Drone Advisory Committee subcommittees or task groups
- **WHEN:** When seeking judicial review of secret or non-public meetings held by Drone Advisory Committee subcommittees (DACSC) or task groups
- **WHY:** Federal courts dismiss APA open-meetings claims targeting closed-door meetings of DAC subcommittees and task groups for lack of subject-matter jurisdiction, blocking litigation aimed at forcing open attendance.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court held it lacked subject-matter jurisdiction over EPIC's APA open-meetings claims challenging secret meetings of the DACSC and three 2017–2018 DAC task groups ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-080` — drone_subcommittee_public_records (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use APA public-records claims to compel document disclosures from Drone Advisory Committee subcommittees (DACSC) or task groups
- **WHEN:** When demanding records under FACA transparency rules from subordinate working bodies of an FAA UAS airspace-integration advisory committee
- **WHY:** Unlike claims targeting the parent Drone Advisory Committee's public-records duties, APA claims aimed at the public-records obligations of the DAC Subcommittee and DAC task groups fail to state a cognizable claim and are dismissed.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court held EPIC's complaint failed to state a claim as to the public-records obligations of the DACSC and the three DAC task groups ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-081` — drone_advisory_records_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume FACA jurisdictional bars shield the parent FAA Drone Advisory Committee's public-records obligations from APA judicial review
- **WHEN:** When FAA or DOT officials govern parent-level UAS National Airspace System advisory committees (such as the DAC) and withhold committee records
- **WHY:** Even though direct FACA, DJA, open-meetings, and subcommittee claims are dismissed, federal courts recognize a cognizable APA claim against agency defendants for the parent Drone Advisory Committee's failure to satisfy public-records obligations.
- **PROOF:** Elec. Privacy Info. Ctr. v. Drone Advisory Comm. (Feb. 25, 2019, Judge Rudolph Contreras) — court denied dismissal in part, holding EPIC stated a cognizable APA claim regarding the parent DAC's alleged failure to comply with public-records obligations ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-121` — nhtsa_ads_reporting_recalls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat autonomous driving software hotfixes for crash-related edge cases as routine silent OTA patches outside NHTSA recall and SGO reporting regimes.
- **WHEN:** When shipping over-the-air perception/planner fixes or filing crash updates for Level 3-5 ADS fleets.
- **WHY:** NHTSA classifies ADS software defects tied to edge-case hazards (such as flooded roads or construction zones) as formal vehicle recalls and enforces strict timelines under Standing General Order 2021-01; incomplete crash updates trigger federal consent orders, civil fines, and multi-year VMT/OTA audits.
- **PROOF:** NHTSA hit Cruise with a $1.5M civil penalty and multi-year corrective action plan (mandating VMT and software-update reporting) for incomplete Standing General Order 2021-01 crash filings after its Oct 2, 2023 pedestrian-dragging incident. ([source](https://www.nhtsa.gov/press-releases/consent-order-cruise-crash-reporting))

### `ROBO-122` — fmvss_exemption_fleet_caps (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a commercial robotaxi unit-economics model around steering-wheel-less custom vehicles exceeding 2,500 units/year before securing FMVSS rulemaking changes.
- **WHEN:** When planning manufacturing scale-up and fleet capex for purpose-built autonomous vehicles lacking traditional driver controls.
- **WHY:** Vehicles without steering wheels or pedals require temporary exemptions from Federal Motor Vehicle Safety Standards under 49 U.S.C. § 30114 and 49 CFR Part 555, which legally caps exempted deployment at 2,500 vehicles per year, capping fixed-cost amortization across the fleet.
- **PROOF:** Under 49 U.S.C. § 30114 and 49 CFR Part 555 (and NHTSA's Automated Vehicle Exemption Program used by operators like Zoox), commercial deployment of FMVSS-exempt non-traditional autonomous vehicles is capped at up to 2,500 vehicles annually. ([source](https://environmentalhealthsafetybrief.sidley.com/2026/08/04/nhtsa-announces-a-host-of-actions-on-autonomous-vehicles/))

### `ROBO-105` — betaflight_cell_count_detection (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set Betaflight's Maximum Cell Voltage to 4.2V or lower on standard LiPos, or leave it below 4.4V when plugging in 4.35V LiHV packs.
- **WHEN:** Configuring the Power and Battery tab for automatic cell-count detection on multi-cell packs, especially right after hot-off-the-charger plug-in.
- **WHY:** Betaflight guesses cell count solely by dividing total pack voltage at plug-in by Maximum Cell Voltage; plug-in voltage spikes or 4.35V LiHV cells exceed a tight limit and misidentify a 4S pack as 5S, corrupting per-cell OSD voltage and triggering false alarms.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') demonstrates live on the bench that changing Maximum Cell Voltage to 4.1V causes a 16.6V 4S battery (4.15V/cell) to be misread as a 5S battery at 3.3V/cell, recommending 4.25-4.3V for LiPo and 4.4V for LiHV. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-003` — adaptive_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume online Nelder-Mead simplex auto-tuning of servo PID gains converges to a true stationary optimum.
- **WHEN:** Adjusting PID parameters on the fly with Nelder-Mead hill-climbing while torque demand and target setpoints shift dynamically across tasks.
- **WHY:** Nelder-Mead is a local heuristic search method that chases changing setpoints and can converge to non-stationary points rather than true optimal gain parameters.
- **PROOF:** Online Nelder-Mead motor current-loop PID tuner convergence caveat (Robotics StackExchange #225) ([source](https://robotics.stackexchange.com/a/225))

### `ROBO-015` — ekf_slam (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER compute the EKF-SLAM innovation covariance S (or E) as J * P * J^T without adding a positive-definite measurement noise covariance R.
- **WHEN:** Running the EKF-SLAM observation update step, especially in simulation or under repeated landmark sightings where state uncertainty decreases along measured directions.
- **WHY:** As landmark and pose uncertainty shrinks in observed subspaces, P collapses along measurement directions and drives J * P * J^T toward zero; inverting the resulting singular innovation matrix produces rcond near eps or NaN in the Kalman gain K.
- **PROOF:** 2D EKF-SLAM slam2d/expectation singular Kalman gain failure (rcond near eps/NaN) fixed by E = J*P*J^T + R (Robotics StackExchange #1208). ([source](https://robotics.stackexchange.com/a/1208))

### `ROBO-017` — inverse_kinematics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume iterative gradient-following inverse kinematics yields joint-space-optimal motion or finds global alternative arm configurations.
- **WHEN:** Solving multi-DoF manipulator IK by stepping each joint proportionally to end-effector distance reduction.
- **WHY:** Local gradient following traces a curved, non-optimal trajectory in joint space while moving the end effector along a near-straight Cartesian line and converges greedily to whichever local IK solution is nearest, missing alternative valid solutions.
- **PROOF:** 2-DoF joint-space contour vs. Cartesian path gradient-following IK analysis (Robotics StackExchange #308) ([source](https://robotics.stackexchange.com/a/308))

### `ROBO-020` — manipulation_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER use position control or velocity control—relying on position error as a force proxy—to grip fragile objects of variable or unmeasured size.
- **WHEN:** Grasping fragile, non-uniform items (such as eggs) using actuators permitted to apply up to maximum torque to achieve commanded position or velocity.
- **WHY:** Using demanded-vs-actual position error to generate grip force is a fragile second-order effect: size variation crushes larger items or drops smaller ones, motor aging lowers torque and causes drops, and retuning PID gains for position/velocity accuracy crushes the object unless explicit Torque Control is used.
- **PROOF:** Fragile variable-size egg-gripping failure analysis under position vs. torque control (Robotics StackExchange #10062) ([source](https://robotics.stackexchange.com/a/10062))

### `ROBO-024` — mobile_robotics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT integrate accelerometer readings directly to determine absolute robot position over extended travel.
- **WHEN:** Using commercial accelerometers on a wheeled robot to compensate for encoder dead-reckoning uncertainty.
- **WHY:** Accelerometer inaccuracies accumulate rapidly when integrated over time into position estimates; accelerometers should instead be used to detect transient wheel slippage and correct wheel encoder tracking.
- **PROOF:** Accelerometer accumulated position error vs. wheel-slippage detection comparison (Robotics StackExchange #1234) ([source](https://robotics.stackexchange.com/a/1234))

### `ROBO-025` — mobile_robotics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT compute differential-drive odometry updates by assuming each wheel traveled in a straight line and averaging (x_left + x_right) / 2 during turns.
- **WHEN:** Updating (x, y, heading) from incremental left and right wheel displacements over dt when leftDelta != rightDelta.
- **WHY:** Unequal wheel travel rotates the chassis along a circular arc of radius R and angular sweep wd = (rightDelta - leftDelta) / wheelbase; straight-line midpoint averaging ignores continuous heading rotation across the step and introduces systematic pose error.
- **PROOF:** Differential-drive incremental arc kinematics formulation (Robotics StackExchange #1679) ([source](https://robotics.stackexchange.com/a/1679))

### `ROBO-027` — mobile_robotics_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER drive a differential-drive robot straight using a single coupled cross-wheel PWM PID loop without independent per-wheel closed-loop servo control.
- **WHEN:** Commanding mismatched DC motors via PWM power inputs (-1 to 1) with per-wheel encoder feedback to maintain straight-line motion.
- **WHY:** A single cross-wheel error loop only compensates instantaneous motor speed mismatch while leaving accumulated position error and Abbe/geometric path errors uncorrected, and forces tuning of an interdependent coupled system instead of two decoupled wheel servos.
- **PROOF:** Differential-drive dual-motor encoder PID analysis (Robotics StackExchange #1714) prescribing two decoupled motor-level position-demand servo loops. ([source](https://robotics.stackexchange.com/a/1714))

### `ROBO-028` — odometry_dead_reckoning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume equal left and right wheel encoder counts guarantee straight-line traversal or identical final robot pose.
- **WHEN:** Relying purely on wheel-encoder dead reckoning over finite travel distances (e.g., 1000 ticks per wheel) without relative or absolute external pose sensing.
- **WHY:** Shaft encoders measure only internal wheel rotation, ignoring wheel-ground slip, wheelbase/radius tolerances, and kinematic path-integration (Abbe) errors; identical encoder totals still accumulate heading drift and end at different global poses.
- **PROOF:** Differential-drive 1000-encoder-count pose-divergence analysis in Robotics StackExchange #1714. ([source](https://robotics.stackexchange.com/a/1714))

### `ROBO-033` — quadrotor_pid_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER raise quadrotor PID gains to force higher control bandwidth while sensor-side or control-side lag remains unmitigated.
- **WHEN:** Attempting to increase closed-loop stiffness or responsiveness on a multirotor flight controller with non-negligible IMU filtering delay or ESC/actuator response lag.
- **WHY:** Higher gains amplify delayed corrective torques against stale angular state measurements, shrinking phase margin and triggering oscillation or saturation before achieving higher bandwidth; bandwidth requires eliminating sensor/control lag and improving the plant model first.
- **PROOF:** Quadrotor attitude-loop stiffness and lag mitigation diagnosis (Robotics StackExchange #2316). ([source](https://robotics.stackexchange.com/a/2316))

### `ROBO-035` — quadrotor_trajectory_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely solely on differentially-flat polynomial trajectory planners or slow online optimization for agile flight on infeasible paths with low thrust-to-weight quadrotors.
- **WHEN:** Commanding high-speed agile maneuvers or sharp infeasible zigzag paths on small thrust-to-weight quadrotors (e.g., Crazyflie).
- **WHY:** Traditional controllers depend on smooth differentially-flat polynomial references or compute-heavy online optimization, lacking the reactivity to stay within tight actuation limits across non-smooth infeasible corners and degrading tracking accuracy by over 50% compared to direct observation-to-action RL policies.
- **PROOF:** SimpleFlight Crazyflie quadrotor study in OmniDrones and physical flight showing baseline flat/optimization controllers struggle on high-speed and infeasible zigzag trajectories (arXiv:2412.11764v4). ([source](http://arxiv.org/abs/2412.11764v4))

### `ROBO-043` — state_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit gyroscope and IMU bias states from the EKF state vector when fusing commercial inertial sensors with odometry and GPS.
- **WHEN:** Continuous robot pose estimation fusing IMU linear accelerations and gyro angular rates with wheel encoders and GPS.
- **WHY:** Unmodeled gyro and IMU biases corrupt the state propagation over time, causing the filter's pose and velocity estimates to diverge.
- **PROOF:** EKF state-augmentation requirement for commercial-grade IMU+gyro localization (Robotics StackExchange #386) ([source](https://robotics.stackexchange.com/a/386))

### `ROBO-044` — state_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER transform a state covariance matrix linearly as R * C when rotating a state vector X' = R * X between coordinate frames.
- **WHEN:** Transforming a measurement vector and its covariance matrix C from coordinate frame G1 to G2 in an EKF.
- **WHY:** Covariance is a quadratic second-moment operator, so linear state transformation X' = R * X requires congruence transformation C' = R * C * R^T; omitting the right-hand R^T produces an invalid, non-symmetric, or mis-scaled covariance matrix.
- **PROOF:** Covariance transformation derivation C' = E(X'X'^T) - E(X')E(X'^T) = R * C * R^T (Robotics StackExchange #2557) ([source](https://robotics.stackexchange.com/a/2557))

### `ROBO-046` — state_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT tune a multi-sensor or multi-state Kalman filter's Q and R matrices solely by setting the ratio from maximum allowed settling time.
- **WHEN:** Configuring process noise Q and measurement noise R across heterogeneous sensors or multiple states without experimental ground-truth data.
- **WHY:** Deriving the Q-to-R ratio from maximum settling time only enforces a minimum estimation responsiveness bound; it provides no principled weighting between different sensors or different states, yielding suboptimal fusion compared to characterizing noise against a fixed ground-truth state, reference sensor, or sensor datasheets.
- **PROOF:** Kalman filter Q/R tuning via settling-time ratio limitation (Robotics StackExchange #105) ([source](https://robotics.stackexchange.com/a/105))

### `ROBO-050` — uav_state_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER feed 1 Hz GPS measurements directly into a quadcopter stabilization loop, and DO NOT run a UAV attitude/position control loop at <= 50 Hz without multi-rate sensor fusion.
- **WHEN:** Controlling an unmanned aerial vehicle using 1 Hz GPS alongside 3-axis accelerometer, gyro, magnetometer, horizon sensor, and downward ultrasound.
- **WHY:** A 1 Hz GPS update is far too slow for flight stabilization—even 50 Hz sense-calculate-output loops cannot keep a quadcopter stable—leaving the controller without timely position/orientation/altitude estimates unless software filtering (e.g., a Kalman filter) fuses all raw sensors at full loop rate.
- **PROOF:** Multi-sensor UAV Kalman filter state reduction from 14-15 raw channels to 7 pose states (Robotics StackExchange #285) ([source](https://robotics.stackexchange.com/a/285))

### `ROBO-123` — remote_assistance_scaling_burn (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT size autonomous fleet remote-assistance staffing on steady-state average intervention rates rather than correlated city-wide outage peaks.
- **WHEN:** When engineering remote-operator staffing ratios, cellular fallback, and capital budgets for urban robotaxi fleets.
- **WHY:** Power grid outages, construction detours, and cellular congestion trigger simultaneous fleet-wide edge cases that saturate remote-assistance queues, stranding vehicles in dark intersections and inviting regulatory freezes while standalone R&D/ops cash burn crosses multi-billion-dollar thresholds.
- **PROOF:** GM 10-K filings disclosed >$10B in cumulative operating losses at Cruise since 2016 ($2.2B operating cash outflow in 2024 alone) before GM halted standalone robotaxi funding in Dec 2024 to save ~$1B/yr following Cruise's grounding and gridlock/remote-assistance scrutiny. ([source](https://www.publicnow.com/view/D85DA847E5755329F6C4E048ACE0BF9ED267A63E))

### `ROBO-131` — mujoco_constraint_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat MJCF <weld> or <connect> equality constraints as rigid kinematic joints under heavy loads or rotational acceleration without verifying inverse-mass compliance and step-size lag.
- **WHEN:** Welding tools, payloads, or multi-body assemblies with MJCF <weld> or <connect> equality rows in MuJoCo C or MuJoCo Warp simulations.
- **WHY:** MuJoCo equality constraints are spring-dampers whose steady-state deflection r = F*W*(1-d)/(d^2*k) grows with inverse-mass sum W (so lighter bodies stretch more) and whose direction is held fixed per step h, leaving a damping-induced velocity lag of roughly (5/3)*a*h^2 in curved motion that grows quadratically with rigid step size.
- **PROOF:** alloy docs/known_gaps/weld-stretch-under-load.md (ERR-11 rig & tests/precision/test_weld_stiff_law.py): default welds separated 7.0-70.0 mm at 3-30 kN (JOINT_FAIL), and even stiff welds lag by (5/3)*a*h^2 (0.066 mm at 8 rad/s). ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/weld-stretch-under-load.md))

### `ROBO-133` — fem_cutting_and_contact (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER press flat tool faces or misaligned knife edges against pre-split/virtual-node FEM soft material, and NEVER damage seam bonds without gating on blade-to-seam normal alignment.
- **WHEN:** Executing robotic slicing or tool contact tasks against seam-based or virtual-node FEM deformable models.
- **WHY:** Seam-based cutting models only cleave along pre-defined seam planes; flat faces or transverse blades cannot open orthogonal seams, crushing tetrahedra past inversion while naive edge-depth damage criteria sever unaligned bonds and spike gripper reaction torques.
- **PROOF:** alloy docs/known_gaps/soft-flat-tool-compression.md (JOBRK finding 1): pushing a knife onto flat-lying cucumber slices (seam normals 81-89 deg off) inverted tets up to 208% strain, rotated the knife 22 deg in grip, and broke 86-87% of bonds with |n . blade_normal| < 0.5. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/soft-flat-tool-compression.md))

### `ROBO-134` — deformable_fabric_grasping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT treat valid simulation health checks as proof of a successful multi-ply cloth pinch grasp when high pad normal forces crush coarse cloth meshes without sufficient self-contact thickness.
- **WHEN:** Simulating robotic pinching or lifting of stacked fabric plies using small gripper pads on coarse vertex meshes under heavy normal preload.
- **WHY:** When each pad bears on a single mesh vertex per ply, high normal force (100 N) collapses the multi-ply stack to a quarter of its free thickness (0.31 mm vs 1.22 mm) unless self-contact radius keeps plies separated, causing the closing pads to rise empty while reporting valid world health.
- **PROOF:** alloy docs/known_gaps/sewing-pinch-heavy-press.md (alloy.tasks.sew_ply_pinch): pressing two 16x6.4 mm pads at 100 N on 2-3 muslin plies (10 mm cells) yielded -0.93 to -0.80 mm carry (left on table) with no health flag, whereas a 1 mm self-contact radius lifted 9.81 mm (99%). ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/sewing-pinch-heavy-press.md))

### `ROBO-030` — pid_control (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT raise derivative gain (Kd) past the onset of high-frequency chatter, and DO NOT push Kp beyond the last value where Kd can arrest oscillations.
- **WHEN:** Alternating increases of Kp and Kd to critically damp P-induced oscillations before tuning integral gain Ki.
- **WHY:** Excessive Kd excites high-frequency chatter above the P-gain oscillation frequency, and once Kp exceeds the last stable P/D threshold, additional D damping cannot stop the oscillations.
- **PROOF:** Iterative P-then-D disturbance-response PID tuning boundary (Robotics StackExchange #174) ([source](https://robotics.stackexchange.com/a/174))

### `ROBO-031` — pid_control (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT apply integral gain (Ki) after a setpoint step without sufficient derivative damping (Kd) or overshoot margin.
- **WHEN:** Applying a positive setpoint step in a PID loop that accumulates integral += error * dt from zero.
- **WHY:** When error reaches zero at the setpoint, the accumulated integral term remains positive and continues driving positive actuator output, forcing the system to overshoot until negative error unwinds the integral unless Kd counters the overshoot.
- **PROOF:** Discrete PID integral accumulation overshoot behavior (Robotics StackExchange #500) ([source](https://robotics.stackexchange.com/a/500))

### `ROBO-032` — quadrotor_pid_control (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER stabilize quadrotor roll or pitch by holding one motor at fixed RPM while ramping the opposing motor upward with high proportional gain.
- **WHEN:** Testing or tuning dual-PID roll/pitch attitude control on a quadrotor (e.g., APM 2.6 on a 3DRobotics frame) on a rotating beam rig or in flight.
- **WHY:** Asymmetric one-sided motor ramping paired with excessive K_p drives the active motor steadily toward max RPM/thrust saturation while eroding bidirectional control authority over time until both motors saturate and attitude control fails.
- **PROOF:** APM 2.6 / 3DRobotics quadrotor beam-rig PID instability diagnosis (Robotics StackExchange #2316). ([source](https://robotics.stackexchange.com/a/2316))

### `ROBO-090` — plc_ladder_scan_execution (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT write to the same output coil from two different rungs in a top-to-bottom PLC ladder program.
- **WHEN:** Writing ladder logic routines where multiple operating modes or conditions control the same physical actuator or motor output.
- **WHY:** Because a PLC takes an input snapshot, scans rungs top to bottom, and updates all physical outputs together at the end of the scan, the last rung writing to a coil overwrites every earlier rung, causing upstream start/interlock logic to be silently ignored.
- **PROOF:** Basic Sparky ('How a PLC Works and How to Wire Inputs and Outputs'): cites the tank mixing station series failure where a pump had two output coils and only the last rung scanned took effect. ([source](https://www.youtube.com/watch?v=OyEqORCz9Eg))

### `ROBO-091` — plc_dc_io_sinking_sourcing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER pair a PNP sourcing sensor with a sourcing PLC input card or an NPN sinking sensor with a sinking PLC input card.
- **WHEN:** Wiring 24 V DC three-wire field sensors (brown +24 V, blue 0 V, black signal) to PLC digital input cards.
- **WHY:** A PNP sensor sources +24 V on its signal wire while an NPN sensor sinks the signal wire to 0 V; pairing same-polarity sensor and input card types prevents current from flowing across the input circuit, so the PLC never registers the sensor switching.
- **PROOF:** Basic Sparky ('How a PLC Works and How to Wire Inputs and Outputs'): warns that sinking/sourcing mismatch is one of the top three field wiring mistakes, causing the PLC input bit to never change despite a working sensor. ([source](https://www.youtube.com/watch?v=OyEqORCz9Eg))

### `ROBO-037` — safe_robot_learning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pack all failure-avoidance requirements for unstructured environments into a single monolithic base manipulation RL policy.
- **WHEN:** Learning everyday manipulation skills in unstructured environments where all potential safety failures cannot be enumerated beforehand.
- **WHY:** Encoding every conceivable failure mode into one monolithic policy balloons optimization complexity, prevents convergence to an optimal task policy, and breaks adaptability to novel unenumerated failures compared to modular base skills paired with dedicated failure-prevention skills and risk-based selection.
- **PROOF:** Modular base vs. failure-prevention RL skill library and risk-aware selection policy validated in simulation and real-world transfer (arXiv:2305.02807v1). ([source](http://arxiv.org/abs/2305.02807v1))

### `ROBO-074` — product_design_standards_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat compliance with published industry safety standards as a dispositive legal defense against negligent product-design duty claims
- **WHEN:** When designing, certifying, or defending physical electromechanical hardware in negligence-based product-design tort litigation
- **WHY:** Courts evaluate negligent-design duty under a risk-utility balancing test in which compliance with industry standards is only one relevant factor and is explicitly non-dispositive, leaving compliant designs exposed to liability if risk outweighs utility.
- **PROOF:** Jablonski v. Ford Motor Co., 2011 IL 110096 (Ill. Sup. Ct. Sept. 22, 2011) — Illinois Supreme Court held that duty analysis in negligent-product-design cases encompasses risk-utility balancing and industry-standard compliance is not dispositive ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ROBO-084` — plc_estop_safety_wiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire an emergency stop as a single-channel input to a standard PLC or rely on non-safety PLC logic to execute safety-critical stops.
- **WHEN:** Designing or wiring emergency stop circuits and HMI status integration on industrial machinery.
- **WHY:** A standard PLC is not safety-certified; if a contact sticks, the CPU faults, or program logic decides the E-Stop is fine, the machine fails to remove hazardous power, failing safety audits and endangering operators. The safety boundary must remain in a dedicated safety relay or safety PLC, with auxiliary outputs feeding the regular PLC for visualization only.
- **PROOF:** PLC Simulator ('E-Stop PLC Wiring: Dual Channel, Safety Relay and Reset'): explains that wiring an E-Stop as a single-channel input into a regular PLC is the most failed item on control safety inspections and leaves operators at risk because standard PLCs cannot enforce certified safety boundaries. ([source](https://www.youtube.com/watch?v=5aA5yBiBI8o))

### `ROBO-085` — plc_estop_safety_wiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a single-contact E-Stop button on Category 3 or higher machinery; always use a four-pole mushroom button with two independent normally closed contact pairs.
- **WHEN:** Selecting and wiring physical E-Stop actuators for Category 3 or higher machines under ISO 13849.
- **WHY:** A single-channel E-Stop cannot detect a welded or mechanically jammed contact. With dual-channel NC contacts monitored for agreement, if one channel sticks closed while the other opens, the safety relay or safety PLC detects the discrepancy and forces a safe state regardless.
- **PROOF:** PLC Simulator ('E-Stop PLC Wiring: Dual Channel, Safety Relay and Reset'): demonstrates ISO 13849 Category 3+ dual-channel discrepancy monitoring using a four-pole mushroom button with two NC contact pairs wired into a safety relay or safety PLC. ([source](https://www.youtube.com/watch?v=5aA5yBiBI8o))

### `ROBO-086` — plc_estop_safety_wiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wire motor power contactor coils through standard PLC outputs instead of the safety relay or safety PLC's safe-state outputs.
- **WHEN:** Wiring motor power contactors and drive enable circuits in an industrial control panel with an E-Stop circuit.
- **WHY:** If contactor coils are controlled solely by a standard PLC output, a ladder bug, latched bit, or shorted output transistor can keep motors energized during an emergency stop; interrupting contactor coils directly via safety outputs guarantees power drops at the contact level.
- **PROOF:** PLC Simulator ('E-Stop PLC Wiring: Dual Channel, Safety Relay and Reset'): specifies the standard hardware wiring pattern where safety-device safe-state outputs directly feed the motor contactors so regular PLC logic cannot override power removal. ([source](https://www.youtube.com/watch?v=5aA5yBiBI8o))

### `ROBO-088` — plc_safety_stop_categories (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assign Category 0 uncontrolled coasting or Category 2 live-drive stops without matching the machine's risk assessment and stored energy profile.
- **WHEN:** Specifying the E-Stop stop category during machine risk assessment and drive/contactor circuit design.
- **WHY:** Applying Category 0 to high-inertia rotating tools cuts power immediately and leaves blades or spindles coasting dangerously without controlled braking, whereas applying Category 2 to machines with stored energy leaves live drive power on—both mismatches violate risk assessments and fail safety audits.
- **PROOF:** PLC Simulator ('E-Stop PLC Wiring: Dual Channel, Safety Relay and Reset'): contrasts IEC stop Category 0 (immediate power cut/coasting), Category 1 (controlled deceleration then power removal for rotating tools/large motion), and Category 2 (controlled stop with power maintained for small machines without stored energy), warning that picking the wrong category fails audits. ([source](https://www.youtube.com/watch?v=5aA5yBiBI8o))

### `ROBO-089` — motor_control_three_wire_wiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire a machine's Stop pushbutton as a normally open (NO) contact instead of a normally closed (NC) contact.
- **WHEN:** Wiring physical three-wire DOL motor starters or PLC stop inputs on industrial equipment.
- **WHY:** With a normally open Stop button, a broken wire, loose terminal screw, or blown contact prevents the stop circuit from closing when pressed, leaving the motor latched and running uncontrollably instead of failing in the safe (stopped) direction.
- **PROOF:** PLC Simulator ('Start Stop Motor Control — Wiring + PLC Ladder Logic'): explains fail-safe three-wire DOL starter and PLC wiring where Stop must be wired normally closed rather than normally open. ([source](https://www.youtube.com/watch?v=K0PQphr7vgM))

### `ROBO-100` — plc_retentive_output_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure PLC output variables or valve Set coils as retentive across power cycles, or allow automatic restart on power return or E-Stop release.
- **WHEN:** Configuring variable persistence in CODESYS/PLCs and designing restart interlocks after power loss or E-Stop recovery.
- **WHY:** If valve Set coils retain their TRUE state across a momentary power failure or a run latch automatically re-engages when an E-Stop is twisted out, actuators and motors restart uncommanded while personnel may be reaching inside the machine, causing severe injury.
- **PROOF:** Basic Sparky ('PLC Alarms in Ladder Logic: Latch, Acknowledge, Reset and a Hard-Wired E-Stop'): warns against brief power dips or E-Stop releases restarting machinery while an operator's arm is inside, requiring Set coils to clear and demanding two deliberate actions (reset alarm, then press Start). ([source](https://www.youtube.com/watch?v=oO4yXjQrvm0))

### `ROBO-129` — surgical_teleoperation_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow master-console state transitions or force-feedback handlers to command slave instrument tip motion without hardware-gated operator-presence engagement checks.
- **WHEN:** Designing bilateral master-slave teleoperation loops and state-machine transitions for surgical or remote-manipulation robots.
- **WHY:** Software state anomalies during mode transitions or console hand-control synchronization can inject unexpected torques into master controllers that directly couple into slave instrument tip trajectories inside constrained patient anatomy before a surgeon can clutch out.
- **PROOF:** FDA Class II Recall Z-0315-2017 (Event ID 75473, 677 da Vinci Xi IS4000 systems with P5 software): Software design anomaly in da Vinci Xi P5 software caused unexpected master hand-control movement and potential uncommanded instrument tip movement under specific clinical circumstances. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=150460))

### `ROBO-007` — collaborative_manipulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER maintain static robot holding poses or apply unmonitored peel forces during collaborative composite layup on curved molds.
- **WHEN:** Mobile manipulators co-holding fiber-reinforced tacky adhesive sheets with human operators as manual pressing advances the attachment boundary across curved mandrel geometries.
- **WHY:** As contact conditions evolve during pressing, static grasp poses lose sheet tautness or induce excessive detachment stress, producing wrinkles, misalignment, or adhesive peel-off unless poses adapt to the moving attachment boundary under force and CBF stress/obstacle constraints.
- **PROOF:** Dual-mode CBF and position-based dynamics collaborative composite layup controller validated on curved mandrel surfaces (arXiv:2612.44311v1). ([source](http://arxiv.org/abs/2612.44311v1))

### `ROBO-102` — betaflight_hv_voltage_sensing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use Onboard ADC as the Betaflight voltage meter source on >6S builds (8S or 12S) when powering the flight controller through a voltage regulator.
- **WHEN:** Configuring high-voltage cinelifter, beast-class, or X-class FPV builds running 8S or 12S packs with a 12V regulator feeding the FC.
- **WHY:** Because most FCs only accept 2S-6S natively and read VBAT from the power input, feeding a regulated 12V supply makes Betaflight report a constant 12V indefinitely instead of true pack voltage, hiding battery depletion until crash; use ESC telemetry instead.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') details how an 8S/12S rig fed by a 12V BEC locks Onboard ADC VBAT at 12V constantly unless switched to an ESC Sensor. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-103` — fc_power_vbat_wiring (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a flight controller's power input and VBAT voltage-sense pins share the same voltage limit or jumper state without checking its pinout.
- **WHEN:** Wiring 4-in-1 ESC harnesses or external battery leads to an FC on high-cell-count builds (8S-12S) or unfamiliar flight controller boards.
- **WHY:** Boards like the BrainFPV Radix separate power input (8S max) from VBAT sensing (12S max) via a jumper; bridging or miswiring high pack voltage onto a lower-rated power pin or jumper configuration exceeds the regulator limit and destroys the FC.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') cites the BrainFPV Radix FC having an 8S max power pin, a 12S max VBAT sense pin, and a power/VBAT jumper that changes whether they are tied together. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-106` — long_range_lipo_telemetry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on battery voltage in the OSD to judge remaining range on long-distance FPV flights instead of tracking mAh consumed via current sensing.
- **WHEN:** Flying multi-kilometer long-range missions (e.g., 5 km out) where you must determine the exact halfway point to turn around safely.
- **WHY:** LiPo discharge curves are nonlinear—voltage drops quickly from 4.2V to ~3.9V, plateaus flatly around 3.9V-3.7V for most of the pack, then collapses abruptly at the end, stranding the quad kilometers away without enough energy to fly home.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') contrasts voltage's 3.9-3.7V plateau and abrupt 3.5V collapse against current integration (e.g., 500 mAh drawn of 1000 mAh capacity) for knowing when to turn back 5 km out. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-110` — micro_lipo_sag_cutoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER push a sagging 2S micro-quad pack down to 6.0V on the OSD during flight, even if it has been hovering around 6.7V under load.
- **WHEN:** Flying high-draw micro quads (like a 100-class quad) where heavy throttle sag keeps cruise OSD voltage near 6.7V.
- **WHY:** Once the sagging 2S pack reaches 6.0V (3.0V/cell) under load, there is no voltage margin left; thrust collapses instantaneously and the quad drops like a stone instead of giving a gradual descent.
- **PROOF:** CurryKitten ('Aurora 100 Follow up: lipo torture, PIDs with the OSD, Failsafe and flying') tortures an Aurora 100 2S pack hovering near 6.7V and observes that the moment it hit 6.0V on the OSD, the quad dropped like a stone. ([source](https://www.youtube.com/watch?v=ANhmv3U3n-c))

### `ROBO-111` — rc_failsafe_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER maiden a receiver—especially legacy FlySky or DSM setups—without bench-testing Stage 1/Stage 2 failsafe behavior by powering off the transmitter.
- **WHEN:** Setting up or flying a new bind-and-fly micro quad or unfamiliar RC protocol (such as FlySky or DSM2/DSMX) before outdoor flights.
- **WHY:** Some legacy receivers without configured failsafe hold last inputs and carry on flying away instead of dropping; Betaflight must either detect an abnormal signal or transition from brief hold (~1s) into motor-off Stage 2 drop/beep.
- **PROOF:** CurryKitten ('Aurora 100 Follow up: lipo torture, PIDs with the OSD, Failsafe and flying') tests shutting off his transmitter on the bench to verify the 1s hold followed by motor cut and beeper, warning that FlySky receivers historically lacked failsafe and would just carry on. ([source](https://www.youtube.com/watch?v=ANhmv3U3n-c))

### `ROBO-114` — fpv_vtx_bench_thermal_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure Betaflight tabs on a powered FPV drone before setting Video Transmitter power to Pit mode and clicking Save.
- **WHEN:** Connecting an FPV drone to `app.betaflight.com` on a desk or bench where the propellers are not spinning.
- **WHY:** The video transmitter broadcasts continuously even while the quad sits stationary on a desk; without in-flight airflow, full-power transmission rapidly conducts excessive heat into the board and can destroy it.
- **PROOF:** Alec Searle ("How I Set Up My First FPV Drone (Beginner Guide)") sets VTX power to `pit` and saves as the very first Betaflight Configurator action on his Air 65 freestyle quad to prevent desk overheating. ([source](https://www.youtube.com/watch?v=r8WMn2OeP4Q))

### `ROBO-115` — fpv_vtx_bench_cooling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on VTX Pit mode alone during long bench sessions without keeping a fan or active airflow blowing on the board.
- **WHEN:** Servicing or configuring an FPV flight controller and integrated VTX on the bench even after Pit mode is enabled.
- **WHY:** Pit mode only reduces how much heat is generated and conducted inside the drone rather than eliminating it, so a stationary board without prop wash or fan cooling can still overheat past safe limits and break.
- **PROOF:** Alec Searle ("How I Set Up My First FPV Drone (Beginner Guide)") warns that even after enabling `pit` mode in Betaflight, you must keep a fan blowing on the board (or blow on it periodically) so it does not overheat and break. ([source](https://www.youtube.com/watch?v=r8WMn2OeP4Q))

## Tier A — Empirical Failure Modes & Postmortems (32)

### `ROBO-051` — damage_aware_simulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER train, collect demonstrations for, or benchmark household manipulation policies in damage-blind simulators that omit mechanical, thermal, and fluid damage physics.
- **WHEN:** Sim-to-real training or safety evaluation of household manipulation policies (RL, imitation learning, or VLAs) in MuJoCo or Omniverse physics engines.
- **WHY:** Simulators without explicit conversion of contact forces, temperature changes, and liquid interactions into mechanical, thermal, and fluid damage signals reward policies that pass task-completion checks while breaking objects, causing thermal damage, or spilling fluids upon real-world transfer.
- **PROOF:** OopsieVerse / DamageSim benchmark across OmniGibson (Nvidia Omniverse) and RoboCasa (MuJoCo) exposing physical damage in state-of-the-art VLA policies (arXiv:2606.31993v1). ([source](http://arxiv.org/abs/2606.31993v1))

### `ROBO-052` — failure_diagnosis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely on visual observations alone without proprioceptive dynamics when diagnosing manipulation failures or localizing failure onset.
- **WHEN:** Detecting, categorizing, and identifying the earliest moment a closed-loop manipulation trajectory diverges from valid execution using Vision-Language Models (VLMs).
- **WHY:** External RGB frames lack the fine-grained temporal precision and internal state observability at action boundaries needed to detect subtle kinematic or physical deviations when they begin, delaying diagnosis until visible downstream failure occurs.
- **PROOF:** ProTracer framework and FailTime synchronized visual-proprioceptive benchmark demonstrating failure onset localization improvements over vision-only diagnosis (arXiv:2609.21369v2). ([source](http://arxiv.org/abs/2609.21369v2))

### `ROBO-054` — sim_to_real_rl (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely exclusively on deterministic simulation physics paired with manual heuristic domain randomization when training sim-to-real RL manipulation policies.
- **WHEN:** Training RL manipulation policies in real-time simulators for deployment on physical robots with modeling imprecision and sensor/actuator noise.
- **WHY:** Heuristic domain randomization requires task-dependent manual tuning of bounded parameters and leaves policies brittle to unmodeled real-world variance, whereas intrinsic stochasticity of real-time simulation (RT-IS) driven by hardware utilization injects task-agnostic stochasticity matching physical robot variance.
- **PROOF:** Real-Time Intrinsic Stochasticity (RT-IS) vs. conventional heuristic domain randomization experiments on simulated and physical manipulation robots (arXiv:2304.06056v2). ([source](http://arxiv.org/abs/2304.06056v2))

### `ROBO-055` — vla_safety_evaluation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER restrict safety evaluation of Vision-Language-Action (VLA) manipulation policies to execution-time collisions or terminal completion while ignoring initial-state and post-completion final-state hazards.
- **WHEN:** Benchmarking or auditing closed-loop vision-language-conditioned manipulation policies across multi-stage household/tabletop tasks.
- **WHY:** Nominal task completion frequently coexists with safety violations across three distinct lifecycle phases—unresolved Initial-State Hazards prior to target contact, unsafe Execution-Time interactions, and unstable Final-State Hazards left after completion—causing single-phase checks to miss severe policy-specific failure modes.
- **PROOF:** SafeStage 97-scenario lifecycle benchmark demonstrating distinct stage-specific violation profiles across VLA and world-model policies (arXiv:2609.21223v1). ([source](http://arxiv.org/abs/2609.21223v1))

### `ROBO-063` — av_crash_sim_collision_maximization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER optimize simulated traffic crash generators solely to maximize collision occurrence without conditioning on real-world human pre-impact behavior and crash-type priors.
- **WHEN:** When generating synthetic multi-agent traffic crash scenarios for closed-loop safety validation of autonomous vehicle planners.
- **WHY:** Generating adversarial traffic purely to raise collision counts ignores how human-involved crashes evolve before impact and how real crash types are distributed, distorting collision dynamics and geometry so AV safety evaluations test unrealistic accidents.
- **PROOF:** "Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation" — Existing collision-increasing scenario generators fail to reproduce real-world pre-impact evolution and crash-type distributions, motivating CrashSim's real-world-prior conditioning. ([source](http://arxiv.org/abs/2610.04366v1))

### `ROBO-067` — av_adversarial_full_state_search (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER train active black-box adversarial failure finders across an autonomous vehicle's entire state space via online interaction without first isolating low-confidence decision regions offline.
- **WHEN:** When stress-testing black-box autonomous vehicle controllers with limited simulation budget to discover likely collision and offroad failure events.
- **WHY:** Actively exploring the full unpruned state space via environment interaction wastes search effort in confident nominal regimes where perturbations rarely cause failures, whereas offline reward modeling focuses minimal disturbances directly on uncertain decision states.
- **PROOF:** "ReMAV: Reward Modeling of Autonomous Vehicles for Finding Likely Failure Events" — Using offline state-action reward modeling to prune the search space to uncertain states before applying minimal perturbations significantly outperforms baseline adversarial testers across three urban scenarios. ([source](http://arxiv.org/abs/2308.14550v2))

### `ROBO-069` — av_intersection_idm_noise_blindness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on deterministic baseline car-following controllers such as the Intelligent Driver Model (IDM) at four-way intersections without accounting for collision-inducing sensor noise.
- **WHEN:** When controlling an autonomous vehicle through high-risk four-way intersections with crossing intruders and perception sensor noise.
- **WHY:** IDM assumes nominal state estimates and ignores how intruder-conditioned sensor noise sequences induce collisions, leading to substantially higher intersection collision failure rates and traffic delays than planners that sample potential sensor-noise failure modes online.
- **PROOF:** "Robust Planning for Autonomous Vehicles with Diffusion-Based Failure Samplers" — Four-way intersection simulation experiments show the baseline Intelligent Driver Model suffers significantly higher failure and delay rates than a planner informed by sampled sensor-noise failure cases. ([source](http://arxiv.org/abs/2507.11991v1))

### `ROBO-070` — av_e2e_route_hijacking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely solely on local safety monitors (collision or lane-departure triggers) and continual replanning to protect vision-based end-to-end autonomous vehicles from physical visual attacks.
- **WHEN:** When operating vision-based end-to-end driving stacks without human operators in traffic behind vehicles capable of displaying dynamic rear visual patterns.
- **WHY:** Continual replanning and normal-driving safety checks only catch acute short-lived failures; an adversary running a closed-loop rear-camera feedback loop (JackZebra) selects adversarial display patches online as steering primitives to maintain temporal persistence across changing viewpoints, lighting, weather, and traffic, gradually diverting the vehicle to an attacker-chosen stop while it continues to drive normally.
- **PROOF:** Beyond Crash: Hijacking Your Autonomous Vehicle for Fun and Profit (JackZebra closed-loop route-hijacking evaluation in simulated and real-world scenarios) ([source](http://arxiv.org/abs/2602.07249v2))

### `ROBO-071` — av_closed_loop_patch_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT restrict physical adversarial robustness evaluations of vision-based driving policies to static, open-loop patches that only test for immediate crashes or traffic-rule violations.
- **WHEN:** When benchmarking or red-teaming end-to-end vision-based autonomous driving models in simulation or real-world scenarios for adversarial resilience.
- **WHY:** Static open-loop attacks induce transient perception or control errors that fail across changing viewpoints, lighting, weather, and victim replanning; testing only for acute failures misses closed-loop adversaries that convert patches into feedback-selected steering primitives based on observed victim behavior to achieve long-horizon route-integrity compromise.
- **PROOF:** Beyond Crash: Hijacking Your Autonomous Vehicle for Fun and Profit (JackZebra interactive patch-selection attack on end-to-end vision driving stacks) ([source](http://arxiv.org/abs/2602.07249v2))

### `ROBO-097` — plc_alarm_reset_interlocks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT allow a PLC alarm Reset command to clear a latched alarm while the underlying fault condition is still active.
- **WHEN:** Implementing alarm Acknowledge and Reset rungs in PLC ladder logic for motor trips and process interlocks.
- **WHY:** Allowing Reset to clear the latch unconditionally erases the fault banner and horn/lamp indication even though the overload or trip remains active, misleading operators into believing the machine is healthy and ready to restart.
- **PROOF:** Basic Sparky ('PLC Alarms in Ladder Logic: Latch, Acknowledge, Reset and a Hard-Wired E-Stop'): demonstrates that pressing Reset while an overload is still tripped must do nothing, listing premature alarm clearing as one of three critical alarm mistakes. ([source](https://www.youtube.com/watch?v=oO4yXjQrvm0))

### `ROBO-135` — coupled_solver_performance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER place an elastic VBD rod within contact reach of a lightweight MuJoCo robot link without accounting for sub-stepped exchange slowdown vs rigid-chain routing.
- **WHEN:** Simulating robot grippers manipulating cables or elastic rods when choosing between rod_vbd and MuJoCo chain routes.
- **WHY:** The cross-solver coupler enforces an exchange step <= 0.5*sqrt(m_lightest/k_contact); light gripper pads against stiff contact (2e6 N/m) force dozens of full MuJoCo steps and VBD coupling sweeps per control interval.
- **PROOF:** alloy docs/known_gaps/rod-vbd-beside-robot-cost.md: squeezing a 20-segment rod with 0.2 kg wrist pads required 64 solver exchanges per 10 ms step (158 us interval), running 95x slower on CPU (94.9 s vs 1.00 s) and 10-21x slower on L4 GPU than the chain route. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-vbd-beside-robot-cost.md))

### `ROBO-136` — robotic_cable_grasping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER expect a twisted rigid-chain cable held between rigid gripper pads to hold static twist indefinitely without high friction impedance (impratio) or explicit stick anchors.
- **WHEN:** Holding a twisted cable in a robotic pinch grasp on MuJoCo C or MuJoCo Warp over multi-second manipulation horizons.
- **WHY:** Solver friction compliance under sustained tangential twist torque permits micro-slip in contact patches; on GPU Warp without stick anchoring, numerical relaxation lets gripped cables unwind roughly 10x faster than on CPU MuJoCo C.
- **PROOF:** alloy docs/known_gaps/rod-chain-grip-slips.md (test_rods_grip.py rig): a 0.3 rad twisted cable crept back at ~0.14%/s on MuJoCo C (falling from 0.69% to 0.01% over 5 s as impratio increased) and ~2%/s on GPU MuJoCo Warp when stick anchors were disabled. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-chain-grip-slips.md))

### `ROBO-137` — robot_initialization_and_servos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER initialize articulated robots at zero joint angles with default zero position targets and assume uncommanded robots remain motionless or healthy checks catch resting drift.
- **WHEN:** Spawning standard robot models (Franka FR3/Panda, Unitree Go2/G1/H1-2) at q=0 without setting an in-range neutral pose or gravity-compensated initial targets.
- **WHY:** Source MJCF joint ranges can exclude q=0 (forcing immediate violent limit projection against a zero servo target), and finite position gains kp produce steady-state gravitational sag equal to torque / kp—neither of which violates solver health flags.
- **PROOF:** alloy docs/known_gaps/robots-at-rest-joint-drift.md: uncommanded FR3/Panda arms snapped +0.439/-0.117 rad into joint limits within 0.2 s while Go2/H1-2/G1 servos sagged 0.022-0.147 rad under gravity, all with sim.check()['ok'] == True. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/robots-at-rest-joint-drift.md))

### `ROBO-094` — plc_failsafe_nc_logic (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT treat normally closed Stop, E-Stop, or thermal overload inputs as FALSE-when-healthy inside PLC ladder logic.
- **WHEN:** Programming start-enable rungs and fault interlocks for fail-safe NC field inputs in a PLC.
- **WHY:** Because a fail-safe NC stop or overload continuously passes 24 V at rest, its PLC input bit is TRUE when healthy and FALSE when pressed or broken; assuming FALSE means healthy inverts the interlock and prevents the machine from starting or masks trips.
- **PROOF:** Basic Sparky ('How a PLC Works and How to Wire Inputs and Outputs'): identifies forgetting that a normally closed stop is TRUE when healthy as a classic beginner mistake that prevents the machine from ever starting. ([source](https://www.youtube.com/watch?v=OyEqORCz9Eg))

### `ROBO-098` — plc_oneshot_edge_detection (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER evaluate a dual-function Acknowledge/Reset pushbutton in PLC ladder logic without a rising-edge (one-shot) trigger.
- **WHEN:** Using a single physical or HMI button to both Acknowledge (silence horn) and Reset (clear) latched PLC alarms.
- **WHY:** Because a PLC scans every few milliseconds, evaluating a shared button without rising-edge detection causes a normal human button press held for multiple scans to immediately trigger Acknowledge on scan 1 and Reset on scan 2, bypassing the acknowledgment stage.
- **PROOF:** Basic Sparky ('PLC Alarms in Ladder Logic: Latch, Acknowledge, Reset and a Hard-Wired E-Stop'): explicitly requires a rising edge on a shared Reset button where first press acknowledges and second press clears, so holding the button does not execute both at once. ([source](https://www.youtube.com/watch?v=oO4yXjQrvm0))

### `ROBO-059` — visuomotor_sim_texture_swap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on simulator ray-tracing with texture-swap augmentation or ungrounded generative editing to synthesize RGB training data for sim-to-real visuomotor policies.
- **WHEN:** When training visuomotor manipulation policies (e.g., diffusion policy, pi_0.5, MolmoBot) entirely on simulated camera frames for zero-shot deployment across static and moving viewpoints.
- **WHY:** Simulated renders diverge visually from real camera streams, and existing image-editing, video-generation, and neural-rendering baselines suffer from weak geometric consistency across moving cameras and poor cross-scenario generalization, causing ray-tracing with texture-swap augmentation to transfer poorly compared to pixel-aligned rendering grounded in real reference images.
- **PROOF:** "RobotDLSS: Sim-to-Real Rendering from Reference Images" — Diffusion policy, pi_0.5, and MolmoBot trained purely on simulated data generalize significantly worse under ray-tracing with texture-swap augmentation than under reference-grounded pixel-aligned RobotDLSS synthesis. ([source](http://arxiv.org/abs/2612.14021v2))

### `ROBO-060` — sim_policy_eval_visual_matching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat hand-tuned visual matching in simulation as an accurate benchmark for evaluating real-robot visuomotor policies when real scene reference images exist.
- **WHEN:** When running closed-loop simulated evaluations (such as SIMPLER) to measure or compare the real-world performance of trained visuomotor manipulation policies.
- **WHY:** Hand-tuned visual matching fails to faithfully match the pixel-aligned photorealistic appearance of target real-world scenes and objects across viewpoints, biasing closed-loop policy evaluation relative to reference-grounded rendering.
- **PROOF:** "RobotDLSS: Sim-to-Real Rendering from Reference Images" — Reference-grounded pixel-aligned rendering outperforms hand-tuned visual matching in SIMPLER when evaluating real-robot policies in simulation. ([source](http://arxiv.org/abs/2612.14021v2))

### `ROBO-062` — av_crash_absolute_count_transfer (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust transferred spatiotemporal AV crash models for absolute crash-count predictions across unseen years or new cities even when zone-ranking accuracy appears stable.
- **WHEN:** When extrapolating a joint HV/AV Poisson crash model across temporal holdouts or geospatial splits into regions with zero observed AV crashes.
- **WHY:** Although a shared zone-time baseline scaled by fleet mileage with covariate multipliers preserves relative crash rankings across zones, temporal shifts and spatial configuration differences cause absolute predicted AV crash counts to drift significantly across years and geographies.
- **PROOF:** "Spatiotemporal Crash Prediction for Autonomous Vehicle Deployment: A Case Study in San Francisco" — Temporal holdouts and geospatial cross-city proxy splits across 65 San Francisco zones yield consistent zone risk rankings while absolute-count accuracy varies across years and spatial configurations. ([source](http://arxiv.org/abs/2612.31415v1))

### `ROBO-096` — plc_alarm_latching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave transient fault inputs such as motor thermal overloads unlatched in PLC alarm logic.
- **WHEN:** Programming alarm handling in CODESYS or ladder logic for self-resetting overloads, switches, and transient process faults.
- **WHY:** Self-resetting overloads or momentary sensor dropouts recover within seconds; without a software alarm latch that holds until a human acknowledges and resets it, the fault disappears from the HMI, leaving operators unable to diagnose repeated machine stops.
- **PROOF:** Basic Sparky ('PLC Alarms in Ladder Logic: Latch, Acknowledge, Reset and a Hard-Wired E-Stop'): warns that if a pump overload trips and resets itself a second later, an unlatched alarm vanishes before any operator knows what stopped the machine. ([source](https://www.youtube.com/watch?v=oO4yXjQrvm0))

### `ROBO-124` — faa_part_135_vs_part_108_bvlos (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat FAA Part 135 air carrier certification as a scalable national operating license for autonomous drone delivery expansion.
- **WHEN:** Planning regulatory roadmaps and multi-city commercial launch timelines for U.S. autonomous drone delivery networks.
- **WHY:** Shoe-horning autonomous drones into crewed regional-airline rules (Part 135) imposes heavy manual, maintenance, and oversight compliance without granting blanket BVLOS airspace access, bottlenecking every new market behind site-by-site waivers until Part 108 takes effect.
- **PROOF:** While Wing, Zipline, and Amazon Prime Air obtained 14 CFR Part 135 certificates originally built for regional passenger/cargo airlines, scaling under Part 135 still required cumbersome location-specific exemptions and waivers due to protracted delays in finalizing FAA Part 108 routine BVLOS rules. ([source](https://ifactoryapp.com/industries/delivery-operations-management/drone-delivery-amazon-prime-wing-zipline-faa-part-135))

### `ROBO-125` — drone_type_certification_hardware_freeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT couple rapid iterative drone hardware development with bespoke FAA Aircraft Type Certification without isolating a parallel certified fleet path.
- **WHEN:** Sequencing airframe engineering iterations, avionics upgrades, and FAA certification milestones for commercial delivery drones.
- **WHY:** Aircraft Type Certification freezes airframe, propulsion, and sense-and-avoid architectures for years; any mid-stream hardware fix for payload, acoustics, or range risks invalidating certification work and stalls commercial network rollout.
- **PROOF:** Operators like Amazon Prime Air (MK30) and Zipline (Platform 2) faced dual requirements for Part 135 operator certification and aircraft type certification to share the NAS, and Amazon ultimately contracted third-party capacity from Zipline to stand up quick-commerce 30-minute nodes. ([source](https://www.aboutamazon.com/news/company-news/amazon-zipline-drone-delivery-agreement))

### `ROBO-126` — safety_plc_ossd_io (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire active dual-channel OSSD safety sensors to a standard PLC input or a safety input with generic contact-bounce filtering enabled without matching OSSD pulse tolerances.
- **WHEN:** Integrating electro-sensitive protective equipment (light curtains, safety laser scanners, RFID switches) into Safety PLCs.
- **WHY:** Active OSSD sensors self-monitor for stuck-high +24V shorts and cross-faults by pulsing each output to 0V for hundreds of microseconds out of phase; a standard PLC or misconfigured filter either smooths over those drops (masking downstream faults) or trips false safety stops on every dark-test pulse.
- **PROOF:** Beckhoff Automation TwinSAFE Technical Note: Safety input cards (e.g., EL1904/EL1918) filter out OSSD microsecond dark-test drops rather than evaluating them; connecting OSSDs to standard PLCs or misconfigured filter profiles compromises PL e / Cat 4 integrity or causes nuisance trips. ([source](https://www.blog.beckhoffus.com/post/test-pulses-vs-ossd))

### `ROBO-127` — safety_plc_test_pulses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave Safety-PLC clocked test outputs enabled on channels wired to active solid-state OSSDs, nor leave them disabled on passive dry-contact E-stops.
- **WHEN:** Parameterizing dual-channel safety I/O terminals across mixed passive dry-contact and active OSSD field devices.
- **WHY:** Active OSSDs generate their own internal out-of-phase dark pulses—feeding PLC clocked pulses into them causes pulse-pattern collisions and fault lockouts—whereas disabling PLC test pulses on passive dry contacts renders external +24V shorts and cross-channel wiring crushes undetectable.
- **PROOF:** Beckhoff TwinSAFE ("Test Pulses vs OSSD") & Allied Technology DWG-GL-655: Passive contacts require clocked PLC +24V test pulses (e.g., EL1904/EL1918) to detect wire shorts/cross-faults, while active OSSD inputs must disable card test pulses and rely on the ESPE's internal staggered dark-test processor. ([source](https://allied-technology.com/glossary/ossd-dark-test-pulse-cross-fault-safety-io/))

### `ROBO-128` — cobot_power_force_limiting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify a Power-and-Force-Limited (PFL) cobot application solely from free-space transient collision force or joint-torque limits without evaluating quasi-static clamping and contact pressure.
- **WHEN:** Performing ISO/TS 15066 biomechanical risk assessments for collaborative robot cells carrying end-of-arm tooling or workpieces.
- **WHY:** Unconstrained transient impacts depend on inelastic kinetic energy transfer via effective mass (robot + payload + body part), whereas quasi-static pinching against a fixed fixture sustains static clamping force and sharp tool edges concentrate modest forces into extreme local pressures exceeding biomechanical injury limits.
- **PROOF:** SICK Collaborative Robot Safety Analysis (ISO/TS 15066 Annex A Table A.2): Specifies distinct biomechanical force and pressure limits across 29 body areas for transient (inertia/relative-speed) vs quasi-static (crushing/clamping) contact, requiring evaluation of effective mass, edges/tooling, and head exclusion. ([source](https://www.sick.com/fr/en/sick-sensor-blog/safety-for-collaborative-robot-applications/w/blog-safety-collaborative-robot-applications))

### `ROBO-130` — safety_output_hardware (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute standard PNP 24V DC semiconductor outputs for self-monitoring OSSD pairs on safety-rated protective equipment.
- **WHEN:** Selecting electronic output stages and safety-relay interfaces for machine guarding and robot workcells.
- **WHY:** A conventional 24V DC output lacks timed off-pulse readback circuitry; if an external 24V line shorts onto the signal wire or an output transistor fails shorted-high, neither the sensor nor a downstream safety relay can distinguish the fault from an active safe-to-run signal.
- **PROOF:** Safety-Products OSSD Engineering Note: Explains that conventional 24V DC outputs cannot detect external 24V short circuits; dual-channel OSSDs switch off out-of-phase while an internal readback input checks that voltage drops to 0V, faulting both outputs via dual processors if 24V persists. ([source](https://www.safety-products.de/ossd-outputs/))

### `ROBO-104` — betaflight_esc_telemetry_hw (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure Betaflight's ESC Sensor voltage source if your 4-in-1 ESC runs BLHeli_S firmware or lacks a wired telemetry TX line to an FC UART.
- **WHEN:** Setting up ESC-based voltage monitoring in Betaflight's Power and Battery tab when Onboard ADC is broken or unavailable.
- **WHY:** BLHeli_S ESCs do not support ESC telemetry at all—only BLHeli_32 (or telemetry-capable ESCs) with the dedicated telemetry/T/TX wire connected to an FC UART can report per-ESC and combined pack voltage, leaving the OSD with dead voltage readings.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') shows with a T-Motor F55A Pro BLHeli_32 pinout that ESC telemetry requires BLHeli_32 and a physical telemetry/T/TX wire routed to an FC UART, explicitly noting BLHeli_S does not apply. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-107` — tiny_whoop_voltage_warnings (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave standard 3.5V per-cell Betaflight warning thresholds enabled when flying 1S ~300mAh tiny whoop packs.
- **WHEN:** Configuring OSD low-battery warnings and minimum cell voltage for small 1S ~300mAh brushed or brushless tiny whoop builds.
- **WHY:** Small 1S 300mAh cells suffer heavy voltage sag under load and must be flown down to ~3.0-3.1V per cell for usable flight time; a 3.5V warning fires almost immediately, forcing premature landings or conditioning you to ignore low-battery alarms.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') states he lowers the warning cell voltage to 3.2-3.3V (and minimum to ~3.0V) exclusively for 1S 300mAh tiny whoops because 3.5V gives virtually no flight time under sag. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-108` — betaflight_minimum_cell_cutoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Betaflight's Minimum Cell Voltage setting acts as a low-voltage cutoff that lands or disarms the aircraft before battery destruction.
- **WHEN:** Setting Minimum Cell Voltage in the Betaflight Power and Battery tab expecting automated protection against over-discharging a pack.
- **WHY:** Minimum Cell Voltage only drives cell-count math and OSD/beeper warning states; the quadcopter keeps flying without throttle cut or auto-land until the battery completely dies in mid-air.
- **PROOF:** Joshua Bardwell ('Betaflight 4.3 Power and Battery Tab | COMPLETE WALKTHROUGH PART 7') explicitly corrects the misconception that Minimum Cell Voltage shuts down the quad, noting it will just keep flying until the battery dies. ([source](https://www.youtube.com/watch?v=Je6eFQKbPBw))

### `ROBO-112` — crash_recovery_beeper_limits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on a Betaflight Stage 2 failsafe motor-beeper to locate a downed quad in tall grass without a self-powered buzzer or backup.
- **WHEN:** Flying micro or freestyle quads over fields or brush where an impact can eject or unplug the main LiPo battery.
- **WHY:** Betaflight's failsafe beeper draws power from the main flight pack; if the battery disconnects on crash impact, the ESCs/FC go silent immediately and the craft cannot beep to guide recovery.
- **PROOF:** CurryKitten ('Aurora 100 Follow up: lipo torture, PIDs with the OSD, Failsafe and flying') demonstrates the failsafe motor-shutoff and beep mode for finding a lost quad, explicitly noting it works only "as long as the battery doesn't disconnect of course." ([source](https://www.youtube.com/watch?v=ANhmv3U3n-c))

### `ROBO-113` — betaflight_osd_layout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure a long Betaflight OSD craft name adjacent to the flight-mode indicator without checking the live OSD preview.
- **WHEN:** Customizing the craft name and OSD layout in Betaflight/MWOSD on micro quads with compact character grids.
- **WHY:** An overly long craft name overflows and collides directly with the flight-mode text field, garbling the mode indicator (e.g., merging into unreadable text like 'K kitten air') so you cannot verify whether Air Mode, Angle, or Horizon is active.
- **PROOF:** CurryKitten ('Aurora 100 Follow up: lipo torture, PIDs with the OSD, Failsafe and flying') discovers that setting his craft name to 'CurryKitten' had too many letters and blended into the flight mode indicator, showing 'K kitten air' in his goggles until shortened. ([source](https://www.youtube.com/watch?v=ANhmv3U3n-c))

### `ROBO-116` — fpv_vtx_preflight_power_restore (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT unplug from Betaflight for flight without resetting VTX power from Pit mode back to 200 or 400 and clicking Save.
- **WHEN:** Finishing Betaflight setup and OSD configuration right before disconnecting the USB cable to fly with FPV goggles.
- **WHY:** Leaving the VTX saved in bench Pit mode keeps transmit output severely throttled, causing immediate weak or fuzzy video and loss of usable range as soon as you launch and try to lock your goggles onto the signal.
- **PROOF:** Alec Searle ("How I Set Up My First FPV Drone (Beginner Guide)") explicitly returns to the Video Transmitter tab after OSD setup to change power from `pit` back to `200` or `400` and save before disconnecting. ([source](https://www.youtube.com/watch?v=r8WMn2OeP4Q))

### `ROBO-120` — betaflight_osd_layout_configuration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a toggled Betaflight OSD element is missing or leave the OSD tab without dragging stacked items apart and saving.
- **WHEN:** Enabling and arranging telemetry items in the Betaflight Configurator OSD tab (and enabling OSD in Configuration).
- **WHY:** Betaflight frequently places newly checked OSD readouts directly behind existing items on the preview grid so they appear invisible, and forgetting to Save (or Save and Reboot in Configuration) silently discards the entire setup on disconnect.
- **PROOF:** Alec Searle ("How I Set Up My First FPV Drone (Beginner Guide)") notes that newly enabled OSD elements often stack on top of existing ones on screen, requiring users to drag items to reveal hidden readouts and always click Save. ([source](https://www.youtube.com/watch?v=r8WMn2OeP4Q))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `ROBO-118` — fpv_radio_audible_arm_cue (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT set up an FPV radio profile without mapping an audible "Armed" track via Special Functions to the arm switch position.
- **WHEN:** Creating a new EdgeTX/RadioMaster model profile before binding and flying an FPV quad.
- **WHY:** Relying on silent switch positions leaves no immediate auditory warning if you accidentally bump or toggle the arm switch while handling the controller or wearing goggles, risking unexpected prop spin-up.
- **PROOF:** Alec Searle ("How I Set Up My First FPV Drone (Beginner Guide)") configures Page 10 Special Functions on his RadioMaster Pocket to `Play Track` ("armed") on switch `SA` down so the radio speaks "Armed" whenever the quad arms. ([source](https://www.youtube.com/watch?v=r8WMn2OeP4Q))
