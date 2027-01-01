# Orbital Mechanics & Spacecraft (`152` walls · `55` code-provable [36.2%] · `97` informal-only · `45` Diamond S3)

> Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (113)

### `SPACE-001` — aerospace_telemetry_anomaly_detection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do NOT evaluate aerospace time-series anomaly detection solely with non-window or misaligned point-wise metrics instead of window-level operational alarm metrics.
- **WHEN:** Benchmarking or selecting anomaly detection models for operational aerospace software telemetry monitoring.
- **WHY:** Misaligned non-window metrics fail to capture operator-critical alarm correctness, detection timeliness, and contiguous alarm credibility across telemetry windows.
- **PROOF:** In "Evaluating Large Language Models for Time Series Anomaly Detection in Aerospace Software", the authors reformulated evaluation at the window level on ATSADBench using Alarm Accuracy (AA), Alarm Latency (AL), and Alarm Contiguity (AC) specifically to align with operational needs. ([source](http://arxiv.org/abs/2601.12448v2))

### `SPACE-015` — interstellar_spacecraft_radiation_shielding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT model the interstellar medium (ISM) radiation environment on a relativistic spacecraft as a broad-spectrum isotropic flux as in conventional spacecraft design.
- **WHEN:** Assessing radiation exposure and shield geometry for relativistic interstellar spacecraft.
- **WHY:** Relativistic frame transformation concentrates stationary interstellar protons and electrons into a directional, nearly mono-energetic charged-particle beam striking the leading edge rather than uniform omnidirectional exposure.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", the authors show that in a relativistic interstellar spacecraft's reference frame (e.g., NASA Starlight or Breakthrough Starshot), the ISM manifests as a nearly mono-energetic beam of charged particles impinging on the leading edge. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-016` — interstellar_spacecraft_radiation_shielding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT assume that stopping primary ISM protons and electrons within a relativistic spacecraft's shield eliminates radiation dose to downstream on-board electronics.
- **WHEN:** Sizing leading-edge shielding and qualifying on-board device radiation tolerance against relativistic ISM particle impacts.
- **WHY:** Electronic and nuclear deceleration of incident charged ISM particles converts kinetic energy into penetrating secondary bremsstrahlung photons generated within the shield itself, contributing directly to internal device radiation doses.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", ISM protons and electrons stopping over characteristic shield depths via electronic and nuclear stopping mechanisms are shown to produce bremsstrahlung photons inside the spacecraft shield. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-065` — spin_stabilization_dynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT spin-stabilize a spacecraft with flexible energy-dissipating appendages around an unverified minimum-inertia axis.
- **WHEN:** When spinning an object in a low-friction orbital environment equipped with flexible whip antennas or similar structural appendages.
- **WHY:** Nutation excited in an ultra-low-friction space environment is damped by flexing of the antenna whips, dissipating rotational kinetic energy and driving the spacecraft to flip and spin around an axis perpendicular to the intended spin axis.
- **PROOF:** Explorer 1 unexpected perpendicular spin-axis transition from nutation damping by whip antennas ([source](https://space.stackexchange.com/questions/67977/has-a-space-mission-ever-failed-due-to-an-incorrect-understanding-of-physics))

### `SPACE-066` — radiation_instrumentation_saturation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER interpret a radiation detector dropping to zero counts in orbit as a benign low-radiation environment.
- **WHEN:** When operating orbital particle or radiation detectors through regions of unknown or potentially extreme ambient flux.
- **WHY:** Intense trapped radiation (such as the Van Allen belts) can overwhelm the detector until it stops registering counts altogether, causing sensor saturation to masquerade as an absence of radiation.
- **PROOF:** Explorer 1 Van Allen radiation belts discovery when the onboard detector stopped registering radiation ([source](https://space.stackexchange.com/questions/67977/has-a-space-mission-ever-failed-due-to-an-incorrect-understanding-of-physics))

### `SPACE-110` — solid_rocket_propellant_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT use a constant-area internal bore along the entire solid rocket booster when aerodynamic loads peak at Max-Q without tailoring a fast-burning forward grain (such as an 11-pointed star) to throttle thrust down.
- **WHEN:** When designing solid rocket propellant geometry for heavy launch vehicles that cannot actively throttle solid motors during ascent through maximum aerodynamic pressure.
- **WHY:** Solid motors cannot shut down or throttle electrically after ignition; without forward star-shaped vanes that boost liftoff thrust and then burn away to reduce surface area, peak thrust coincides with Max-Q and overstresses the ascending vehicle structure.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining the 11-pointed star grain cast into the forward Space Shuttle SRB segment. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-185` — entry_descent_landing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER gate a phase-transition sensor solely by an enable-altitude flag without flushing pre-arm transient latches upon entry to the active window
- **WHEN:** When mechanical deployments (landing-leg unfolding, pyro shocks) generate contact-bounce transients prior to terminal descent arming thresholds
- **WHY:** Hall Effect or contact switches routinely chatter for >=2 consecutive sample frames during deployment; if flight software samples pre-arm states and fails to reset its persistence latch when crossing the arming altitude (40 m), the very first valid frame commands engine cutoff mid-air.
- **PROOF:** Mars Polar Lander (Dec 3, 1999, NASA/JPL & LMA): JPL Special Review Board (Flag E) found landing-leg deployment induced >=2-sample spurious transients in Hall Effect touchdown sensors that were retained when touchdown sensing armed at 40 m, terminating descent thrust and accelerating the lander from 13 m/s to ~22 m/s impact (vs. 2.4 m/s nominal). ([source](https://science.nasa.gov/mission/mars-polar-lander-deep-space-2/))

### `SPACE-196` — launch_vehicle_avionics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER leave ground-hold alignment software tasks executing post-liftoff when porting inertial subsystems to a launcher with higher horizontal acceleration
- **WHEN:** When reusing inertial reference system (SRI) alignment code sized for rapid countdown holds on a new launch vehicle with steeper ascent kinematics
- **WHY:** Code that serves zero function after liftoff continues ingesting real-time velocity integrals; a ~5x increase in horizontal acceleration drives the legacy Horizontal Bias (BH) variable past its 16-bit signed integer bound at ~37 s post-ignition, turning dead legacy code into a fatal Ada Operand Error trigger.
- **PROOF:** Ariane 5 Flight 501 (June 4, 1996, ESA/CNES): Ariane 501 Inquiry Board Report (ESA-X-1819, July 19, 1996) & INRIA RR-3079 proved the Ariane 4 post-liftoff alignment routine (active 50 s from H0-3 s, ~40 s into flight) overflowed a 64-bit float to 16-bit signed integer Horizontal Bias (BH) conversion at H0+36.7 s because horizontal velocity built ~5x faster. ([source](https://docenti.ing.unipi.it/~a009435/issw/extra/esa-x-1819eng.pdf))

### `SPACE-197` — launch_vehicle_avionics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER transmit fail-stop processor diagnostic dumps onto the primary guidance data bus in the same word framing as valid inertial attitude telemetry
- **WHEN:** When an inertial navigation unit transitions to fail-stop exception handling on a shared flight-control bus without hardware/protocol validity framing
- **WHY:** If the flight control computer cannot distinguish an exception diagnostic memory dump from valid attitude/velocity words, it treats arbitrary diagnostic bit patterns as huge attitude errors and drives thrust-vectoring nozzles to full mechanical stops, tearing the launcher apart aerodynamically within ~2 seconds.
- **PROOF:** Ariane 5 Flight 501 (June 4, 1996, ESA/CNES): ESA Inquiry Board Report (ESA-X-1819) confirmed that upon Operand Error shutdown at H0+36.7 s, SRI 2 placed failure-diagnostic bit patterns on the data bus that the On-Board Computer decoded as valid flight data, commanding extreme booster/Vulcain nozzle deflections (>20 deg AoA) and breakup/self-destruct at ~H0+39 s (~3,700-4,000 m). ([source](https://docenti.ing.unipi.it/~a009435/issw/extra/esa-x-1819eng.pdf))

### `SPACE-199` — reentry_recovery_systems (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER house a tightly packed cylindrical parachute container inside a 1-atm pressurized crew cabin without equalizing shell differential pressure upon lid jettison
- **WHEN:** When a descent module's primary parachute container sits inside a sea-level-pressurized hull and vents to thin atmosphere at ~9.5 km deployment altitude
- **WHY:** Jettisoning the container lid drops internal bay pressure to high-altitude ambient while 1-atm cabin pressure presses inward across the outer shell, elastically squeezing the cylinder and jamming the tightly packed canopy.
- **PROOF:** Soyuz 1 (April 24, 1967, TsKBEM / Utkin State Commission): Upon lid release at ~9.5 km, 1-atm cabin pressure compressed the cylindrical container walls around the 1,000 m² primary parachute, raising extraction friction above drogue pull force and killing Vladimir Komarov on 40 m/s (144 km/h) impact. ([source](https://www.thespacereview.com/article/3229/2))

### `SPACE-205` — attitude_control_fault_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER deploy Safe-Hold Mode RCS thruster control parameter updates without verifying sign polarity against spacecraft inertia axes and cross-checking tracker-vs-gyro arbitration
- **WHEN:** When an attitude control system slews between targets, rejects tracker data over false rotation estimates, and falls back to thruster-driven Safe-Hold Mode
- **WHY:** Countering phantom rotation spins reaction wheels up and imparts real angular momentum to the spacecraft; entering Safe-Hold Mode with inverted thruster control signs turns momentum dumping into runaway spin-up and structural breakup.
- **PROOF:** JAXA Hitomi / ASTRO-H (launched Feb 17, 2016, lost contact Mar 26, 2016, SLAC/KIPAC Hitomi team): Position-tracker estimation error reported phantom rotation while stationary, causing reaction wheels to spin up the satellite and enter Safe-Hold Mode; misconfigured RCS thrusters fired in the wrong direction, accelerating spin past structural limits until solar paddles sheared off. ([source](https://www6.slac.stanford.edu/news/2016-05-16-qa-hitomi-researchers-talk-about-x-ray-satellites-tragic-end-and-data-it-sent-home))

### `SPACE-208` — powered_descent_gnc (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER step propulsion thrust sharply downward into a brief attitude-hold phase paired with a tight angular-rate cap when pitching a lander from horizontal braking to vertical descent
- **WHEN:** When an autonomous planetary lander decelerating from ~1.68 km/s horizontal speed enters a ~10 s attitude-hold maneuver at ~7.4 km altitude to flip 90° vertical
- **WHY:** First-order guidance without continuous thrust regulation leaves velocity/attitude dispersions at attitude-hold entry, and a discontinuous thrust drop paired with an overly restrictive slew cap starves attitude recovery until the lander tumbles and exhausts altitude.
- **PROOF:** ISRO Chandrayaan-2 Vikram crash (Sep 7, 2019, Indian Express citing ISRO Chairman S. Somanath): First-order rough-braking guidance without instantaneous thrust regulation plus dropping thrust demand to 400×4 N in the 10 s attitude-hold phase at 7.42 km with a 10°/s slew limit caused Vikram to spin >410° (vs 55° calibrated) before terminal descent; Chandrayaan-3 used 740×4 N, second-order guidance, and a 25°/s rate cap. ([source](https://indianexpress.com/article/explained/explained-sci-tech/chandrayaan-3-lander-descent-phases-8902275/))

### `SPACE-210` — powered_descent_gnc (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER fuse raw or saturated IMU rotation-rate outputs into an attitude-dependent radar altimeter height estimator without saturation gating and physical altitude bounds
- **WHEN:** When supersonic parachute opening induces high rotational oscillations that exceed an Inertial Measurement Unit's angular-rate measurement range
- **WHY:** Even a 1-second IMU saturation clips angular rates and corrupts integrated attitude orientation; projecting valid Doppler radar slant range through the erroneous attitude yields negative ground-level altitude, triggering premature chute jettison and engine cutoff miles above the surface.
- **PROOF:** ESA ExoMars Schiaparelli crash (Oct 19, 2016, ESA Schiaparelli investigation): After parachute deployment at 12 km (1,730 km/h) and heatshield release at 7.8 km, ~1 s IMU saturation corrupted the GNC attitude estimate; combined with valid Doppler radar measurements, the computer calculated a negative altitude, prematurely releasing parachute/backshell, firing thrusters briefly, and activating ground systems at ~3.7 km altitude. ([source](https://exploration.esa.int/web/mars/-/58590-schiaparelli-landing-investigation-makes-progress))

### `SPACE-054` — avionics_fault_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate an immediate ascent abort solely because nearly every panel warning light illuminates and telemetry scrambles after an electrical transient.
- **WHEN:** During powered ascent when lightning strikes or power-bus transients knock primary fuel cells offline onto batteries and drop an AC inverter or instrumentation conditioning unit.
- **WHY:** Under-voltage on the 28-volt DC bus under launch loads and AC inverter loss can starve the Signal Conditioning Equipment (SCE) that translates raw sensor signals into display and telemetry voltages, creating a deceptive cockpit-wide failure signature even when the primary vehicle hardware remains undamaged and fuel cells can be restored once SCE is switched to auxiliary power.
- **PROOF:** Apollo 12 launch lightning strikes (EECOM John Aaron and LMP Alan Bean switching SCE to AUX to restore CSM telemetry and bring all three fuel cells back online) ([source](https://space.stackexchange.com/questions/17808/what-does-switch-sce-to-aux-mean))

### `SPACE-070` — commercial_shuttle_manifest_policy_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a scheduled "Firm Launch Date" under a NASA Launch Services Agreement for a shared government vehicle as immunity against executive-branch commercial manifest bans.
- **WHEN:** When a commercial telecommunications satellite operator contracts with NASA under a multi-year Launch Services Agreement for shared Space Shuttle flights without "Shuttle unique" or national-security/foreign-policy status.
- **WHY:** Following a catastrophic launch failure (Challenger 51-L), a Presidential directive can order NASA to discontinue commercial satellite Shuttle launches except for Shuttle-unique or national-security/foreign-policy payloads, stranding scheduled commercial payloads like ASC-2 ($26,838,000 launch fee) and leaving Count I subject to dismissal for failure to state a claim.
- **PROOF:** American Satellite Co. v. United States (Ct. Cl. June 26, 1990): after NASA scheduled a Jan. 27, 1987 Firm Launch Date for ASC-2 under LSA No. 1306-002, the Sept. 25, 1986 Presidential directive ended commercial Shuttle launches and the Court of Claims dismissed Count I under RUSCC 12(b)(4). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-072` — satellite_carrier_copyright_exemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sue an FCC-licensed satellite and microwave common carrier for copyright public performance on partial summary judgment on the premise that out-of-market TV retransmission strips its statutory carrier exemption.
- **WHEN:** When a copyright holder challenges an FCC-licensed communications common carrier that converts broadcast television signals to microwave and relays them via satellite outside the stations' local service areas.
- **WHY:** Treating satellite/microwave common-carrier signal retransmission as an unexempt public performance under copyright law failed at the appellate level, where the Second Circuit reversed partial summary judgment that had denied the carrier exemption.
- **PROOF:** Eastern Microwave, Inc. v. Doubleday Sports, Inc., 691 F.2d 125 (2d Cir. Oct. 13, 1982): Second Circuit reversed partial summary judgment holding that an FCC-licensed common carrier retransmitting TV signals via microwave and satellite was not an exempt carrier. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-073` — upper_stage_motor_warranty_scope (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on an express warranty limited to "defects in material, labor, and manufacture" and drawing/spec compliance to recover from an upper-stage motor vendor when satellites fail to reach geostationary orbit.
- **WHEN:** When procuring solid upper-stage motors (such as Star 48 motors for a Shuttle Payload Assist Module) to propel satellites to ~22,000 nmi geosynchronous orbit without an express mission-performance warranty.
- **WHY:** Two satellites failing to reach their intended geosynchronous orbit does not by itself prove breach of a warranty restricted to manufacturing/material/labor defects and contract drawing compliance; if the vendor complied with specifications and no manufacturing defect is proven at trial, warranty recovery fails completely.
- **PROOF:** McDonnell Douglas Corp. v. Thiokol Corp., 124 F.3d 1173 (9th Cir. Sept. 15, 1997): after two satellites launched with Star 48 PAM motors failed to reach geosynchronous orbit, McDonnell Douglas lost an 11-day bench trial and the Ninth Circuit affirmed judgment for Thiokol. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-074` — geostationary_slot_lease_insolvency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat leased geostationary orbital slots or late-stage Chapter 11 slot-lessor settlements as secure once a satellite communications operator faces involuntary bankruptcy and Chapter 7 conversion.
- **WHEN:** When a satellite operator leasing geostationary orbital slots from an external slot-holder (such as Tongasat) enters involuntary Chapter 11 and subsequently converts to Chapter 7 liquidation.
- **WHY:** Conversion to Chapter 7 replaces the Chapter 11 trustee and can derail an unexecuted settlement with the slot lessor, leaving the estate entangled in >$2.4M claims, declaratory actions alleging pre-petition slot-lease termination, automatic-stay violation counterclaims, and ~$425,000 preference litigation.
- **PROOF:** In the Matter of Rimsat, Ltd., 224 B.R. 685 (Bankr. N.D. Ind. Sept. 11, 1997): on the date Rimsat converted from Chapter 11 to Chapter 7, a near-settlement with slot lessor Tongasat (>$2.4M claim, pre-petition termination suit, stay counterclaim, ~$425k preference claim) had not closed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-075` — nasa_launch_contract_foia_disclosure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Contract Line Item Prices (CLINs) in a NASA commercial launch vehicle procurement contract are automatically protected from public release under FOIA Exemption 4.
- **WHEN:** When a launch vehicle contractor sells rockets and launch services (such as Delta II) to NASA and later challenges a FOIA disclosure decision via a reverse-FOIA APA suit.
- **WHY:** Even when a contractor argues that CLIN pricing constitutes privileged commercial or financial information or trade secrets under FOIA Exemption 4, NASA's administrative decision to release those CLINs can survive arbitrary-and-capricious APA review on summary judgment, exposing unit launch pricing to competitors.
- **PROOF:** McDonnell Douglas Corp. v. NASA, 895 F. Supp. 319 (D.D.C. June 30, 1995): court denied McDonnell Douglas Aerospace's summary judgment motion and granted summary judgment to NASA permitting FOIA release of Delta II Contract Line Item Prices (CLINs). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-076` — intergovernmental_launch_patent_jurisdiction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file patent infringement claims against a foreign spacecraft builder in federal district court when the spacecraft is launched from a U.S. spaceport under an intergovernmental agreement.
- **WHEN:** When a patent holder asserts U.S. spacecraft-control patents against a foreign contractor building scientific satellites for a foreign government for launch from Cape Canaveral under a bilateral U.S. agreement.
- **WHY:** Under 28 U.S.C. § 1498(a), U.S. involvement in launching the foreign spacecraft pursuant to a written intergovernmental agreement causes the patented system to be "used by or for the United States," divesting federal district courts of subject-matter jurisdiction in favor of the exclusive jurisdiction of the Court of Claims.
- **PROOF:** Hughes Aircraft Co. v. Messerschmitt-Boelkow-Blohm, GmbH, 625 F.2d 580 (5th Cir. Sept. 8, 1980): Fifth Circuit affirmed summary judgment that spin-stabilized control patents on German-built Helios solar-orbiting spacecraft launched from Cape Canaveral fell under 28 U.S.C. § 1498(a) exclusive Court of Claims jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-138` — fcc_five_year_deorbit_compliance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design a propellantless smallsat constellation above ~550 km or assume foreign ITU filings exempt the system from the FCC 5-year deorbit rule.
- **WHEN:** Selecting orbital altitude, propulsion hardware, and RF licensing jurisdiction for commercial LEO smallsat constellations.
- **WHY:** Because the FCC binds foreign-licensed operators seeking U.S. RF market access to the 5-year limit, skipping propulsion forces deployment below ~550 km where severe atmospheric drag shortens satellite life and inflates constellation replenishment CapEx.
- **PROOF:** Under the FCC 5-Year Deorbit Rule (replacing the 25-year voluntary guideline), all LEO satellites under 2,000 km—including foreign-licensed operators seeking U.S. market access—must deorbit within 5 years of mission completion, confining unpropelled passive-drag sats to roughly <400-550 km. ([source](https://www.fcc.gov/document/fcc-adopts-new-5-year-rule-deorbiting-satellites-0))

### `SPACE-145` — pyrotechnic_ordnance_initiation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER command simultaneous dual-initiator firing (< 10 microseconds skew) into a shared Y-shaped Primer Chamber Assembly (Y-PCA) pyrovalve expecting higher ignition reliability.
- **WHEN:** Designing redundant dual-initiator pyrotechnic valve firing circuits and primer chamber assemblies for spacecraft propulsion.
- **WHY:** Counter-intuitively, firing two redundant initiators within 10 µs creates colliding shock/combustion gas fronts inside a common Y-shaped manifold that choke or misdirect thermal energy transfer to the booster charge, turning a redundancy feature into a common-cause no-fire failure unless skew exceeds single-fire flow duration (> 2 ms).
- **PROOF:** NASA NESC LLIS Entry 2045 (May 10, 2009): Investigation of four spacecraft propulsion pyrovalve no-fire test failures showed simultaneous dual firing (< 10 µs skew) in CONAX aluminum Y-PCAs disrupted combustion gas flow and failed to ignite the booster charge; NESC found simultaneous dual firing is less robust than single fire and mandated single fire or dual skew > 2 ms. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=2045))

### `SPACE-151` — cryogenic_ignition_dynamics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume residual inert helium in pyrophoric TEA-TEB rocket igniter lines softens engine restarts without testing diluent-concentration overpressure dynamics.
- **WHEN:** Formulating gas-generator restart sequences for LOX/RP-1 or LOX/LH2 rocket engines using helium-pressurized TEA-TEB ignition.
- **WHY:** Residual helium left in igniter lines after initial start alters two-phase mixing and ignition delay in the gas generator, counter-intuitively driving higher peak reaction pressures rather than gentler ignition and causing structural hard-start failures.
- **PROOF:** NASA NESC 2021 Technical Update (NASA/TM-20210018852, WSTF Parr-vessel testing): Experiments injecting TEA-TEB into O2 with varying helium diluent proved that increasing helium (and excess O2) diluent *decreased* combustion efficiency while *increasing* TEA-TEB/O2 reaction pressure, explaining launch-vehicle gas-generator hard-start restart anomalies. ([source](https://www.nasa.gov/wp-content/uploads/2015/04/techup2021_web_120621_2page.pdf))

### `SPACE-155` — spacecraft_reaction_wheels (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave all-steel reaction-wheel rotors ungrounded assuming 1-2 V rotor potentials are electrically benign
- **WHEN:** When designing orbital reaction wheels or momentum wheels operating above EHL lift-off (>500 rpm) in space plasma
- **WHY:** Above ~500 rpm, the elastohydrodynamic (EHD) oil film acts as a 5-60 MOhm insulator isolating the rotor. During CME shock fronts (4.7 m spacecraft enveloped in ~7 us), chassis charging and 1-6 V differentials exceed the ~45-60 kV/mm oil breakdown threshold across a 0.02-0.11 um gap, causing EDM craters with Rockwell C65 martensite rims, ball speed variation, retainer windup, and cage fracture.
- **PROOF:** Bialke & Hansell (ESMATS 2017, UTC/ITHACO 4-year RRCA on FUSE & Kepler): FUSE RW-X/RW-Y failed during top-20 geomagnetic storms (Ap = 104, random p = 0.00015%, 1 in 688,000), Kepler RW2 friction jumped with the July 12, 2012 CME arrival, and +-6 V in lab Trial 9B caused a 20 mN-m friction spike in 28 min (72 hybrid ceramic-ball RWAs had zero events). ([source](https://www.esmats.eu/esmatspapers/pastpapers/pdfs/2017/bialke.pdf))

### `SPACE-158` — spacecraft_reaction_wheels (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT specify tight 52% raceway curvature in reaction-wheel bearings purely to increase static load capacity
- **WHEN:** When selecting ball-to-race conformity and operating speed regimes for boundary-lubricated R4 space bearings
- **WHY:** Tighter 52% curvature improves theoretical Hertzian load capacity over 54% curvature but amplifies ball-speed variation and torque irregularities that shear and deplete scant lubricant faster. Likewise, higher speeds (1000 rpm) can fail in fewer total revolutions than 500 rpm despite thicker EHD films, precipitating dry cage instability and retainer fracture.
- **PROOF:** NASA NESC 40-motor vacuum test (Dube et al., 45th Aerospace Mechanisms Symp. 2020, R4 bearings, 2.9 kg preload = 855 MPa): 5 of 6 failures had 52% curvature (440C steel failed at 436M revs vs 5.30-5.37B revs for Si3N4 hybrid at 3000 rpm / 60 C), and 3 of 4 steel failures occurred at 1000 rpm at lower revs than 14 surviving 500 rpm motors. ([source](https://www.esmats.eu/amspapers/pastpapers/pdfs/2020/dube.pdf))

### `SPACE-160` — hypergolic_valve_cavitation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on post-decontamination teardown measurements or ambient qualification alone for Teflon-seated NTO oxidizer thruster poppets.
- **WHEN:** Qualifying or investigating hypergolic NTO RCS thrusters with soft Teflon valve poppets exposed to high thermal soakback and tight orifice clearances.
- **WHY:** NTO seeping behind an inadequately retained Teflon poppet combines with thermal soakback to extrude the polymer into the flow path, shrinking the orifice and lowering the temperature at which NTO vaporizes and cavitates into two-phase flow—choking chamber pressure and tripping fail-off FDIR—while post-test decontamination retracts the swollen Teflon and erases the geometric failure signature.
- **PROOF:** NASA Starliner CFT Program Investigation Report (Feb 5, 2026, Sec. 4.5.6): 5 SM RCS thrusters triggered fail-off FDIR during ISS rendezvous on June 6, 2024, causing temporary loss of 6DOF control; Summer 2024 WSTF testing reproduced persistent thrust degradation and CT/borescope inspection confirmed NTO-side Teflon poppet extrusion that partially retracted after decontamination. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-174` — test_induced_failure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER raise pre-flight leak-check or proof-test pressure to force a seal pass without testing whether the test medium damages adjacent barriers.
- **WHEN:** Modifying ground acceptance or leak-check pressures to clear marginal hardware through checkout
- **WHY:** Aggressive verification pressures physically punch blow-holes through thermal putty or protective barriers, manufacturing the exact focused hot-gas impingement paths they were meant to detect while reporting a passing seal check.
- **PROOF:** Rogers Commission Report Vol. 1 Ch. 6 (1986): Raising SRB nozzle leak-check stabilization pressure from 50 psi to 100 psi (STS-9) and 200 psi (STS-51-D/51-G) drove nozzle O-ring erosion/blow-by from 12% to 56% to 88% of flights by blowing holes in zinc chromate putty; Lawrence Mulloy admitted the test caused blow holes. ([source](https://www.nasa.gov/history/rogersrep/v1ch6.htm))

### `SPACE-176` — anomaly_tracking_closure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT close unresolved safety constraints in anomaly tracking databases solely because they stayed open past an administrative age limit.
- **WHEN:** Triaging long-lived safety action items in closed-loop anomaly and problem-assessment systems
- **WHY:** Administrative closure while redesigns remain unfinished strips automated hold flags from readiness reviews, silently removing active launch constraints from senior review boards right before failure.
- **PROOF:** Rogers Commission Report Vol. 1 Ch. 6 (1986): After STS-51-B nozzle primary O-ring erosion hit .171 in. (Apr. 1985), Mulloy imposed a July 1985 launch constraint and waived it 6 times; after a Dec. 1985 Marshall request to close items open >6 months, Thiokol sought closure Dec. 10 and the Problem Assessment System marked it closed Jan. 23, 1986, dropping it from the STS-51-L FRR. ([source](https://www.nasa.gov/history/rogersrep/v1ch6.htm))

### `SPACE-177` — risk_governance_waivers (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enforce a 'hard numbers required to stop' standard that forces engineers to prove an unprecedented anomaly is fatal before halting operations.
- **WHEN:** Evaluating in-flight or pre-launch anomalies that fall outside certified design expectations and empirical test data
- **WHY:** Treating every survived anomaly as positive proof of safety shifts the burden onto dissenting engineers to prove certain catastrophe with nonexistent data, systematically defeating precautionary stops.
- **PROOF:** CAIB Report Vol. 6 (Oct. 2003, pp. 262–267): Diane Vaughan and Dr. Sheila Widnall testified that NASA's 'must have the numbers' norm converted every survived foam strike or O-ring erosion into data proving safety, leaving 37 engineers without hard impact numbers powerless when Columbia's Coke-cooler-sized foam strike hit. ([source](https://www.nasa.gov/wp-content/uploads/static/history/columbia/reports/CAIBreportv6.pdf))

### `SPACE-184` — optics_metrology_verification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust a single specialized metrology jig to figure precision hardware while dismissing discordant independent tests under schedule pressure without a full-up test.
- **WHEN:** Certifying custom high-precision optical or sensor hardware whose end-to-end system test is deferred or omitted
- **WHY:** An undetected setup defect in the sole trusted metrology rig drives automated fabrication cleanly to the wrong specification, while confirmation bias dismisses contradictory secondary measurements until post-launch failure.
- **PROOF:** NASA SP-4219 Ch. 16 & HIORP Final Report (1990–1991): Perkin-Elmer trusted a misassembled Reflective Null Corrector to polish Hubble's 2.4 m primary mirror to conic constant -1.0139 instead of -1.0023 (~2 µm too flat at edges), dismissed discordant interferometric checks with no full-up optical test, and Hughes Danbury later settled out of court with DOJ. ([source](https://www.nasa.gov/history/SP-4219/Chapter16.html))

### `SPACE-189` — pyrotechnic_avionics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER specify directional acceleration sensors using prose alone ("descending X axial deceleration") without an avionics-level coordinate vector diagram
- **WHEN:** When flowing system-level entry-sequencing requirements down to PCB-mounted directional mechanical G-switches across modified vehicle frames
- **WHY:** Mechanical spring-mass G-switches close only along one signed deceleration axis; prose descriptions without explicit system-to-board vector diagrams allow PCB designers to flip switch footprints 180 degrees relative to entry drag, making spring compression physically impossible during atmospheric braking.
- **PROOF:** Genesis Sample Return Capsule (Sept 8, 2004, NASA/JPL/LMSS): Genesis MIB Section 4.0 & Root Cause 2.1 found the "descending X axial deceleration" requirement lacked an AU coordinate figure, inverting four G-switches on the AU relay cards and causing a 193 mph (311 kph) UTTR impact. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-195` — aerospace_gse_operations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER normalize "every-other-hole" partial bolting on ground-handling flanges adjacent to full-complement structural plates without physical blanking caps on unused holes
- **WHEN:** When ground-handling procedures intentionally leave half of a flange's threaded bolt holes empty right next to a structural adapter-plate joint requiring all bolts
- **WHY:** Normalizing empty threaded holes habituates engineers to visually and verbally discount missing-fastener callouts: an engineer told "there are empty holes with threads" naturally assumes the speaker means the intentional 44-of-88 handling skips rather than 24 missing structural adapter bolts.
- **PROOF:** NOAA-N Prime (Sept 6, 2003, NASA/LMSS Sunnyvale): NASA MIB Figure 5-20 & Section 5.5 documented that installing only 44 of 88 bolts on the TIROS-to-adapter ring was normal handling practice, causing the Responsible Test Engineer to dismiss a Technician Supervisor's warning about empty threaded holes before the 24-bolt failure. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/65776main_noaa_np_mishap.pdf?emrc=8ee322))

### `SPACE-201` — reentry_recovery_systems (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trigger backup parachute deployment solely on excess descent velocity without independently severing the primary drogue chute first
- **WHEN:** When a recovery system couples primary braking-drogue release to main-canopy inflation and activates a reserve chute via descent-rate sensors
- **WHY:** If the main canopy jams inside its container, the primary drogue never detaches and flails directly above the capsule, snaring and collapsing the reserve parachute as it deploys underneath.
- **PROOF:** Soyuz 1 (April 24, 1967, Utkin sub-commission): After a 17 s drogue phase slowed the capsule to 40 m/s, main chute jam prevented drogue jettison; the 570 m² backup chute unfurled into the flailing drogue, tangled, and failed to inflate. ([source](https://www.thespacereview.com/article/3229/2))

### `SPACE-203` — pyrotechnic_separation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount a mechanically latched cabin pressure-equalization valve on a pyrotechnic module-separation shock path without shock isolation and crew pressure-suit redundancy
- **WHEN:** When explosive bolts fire to separate spacecraft service/orbital modules from an unsuited crewed descent capsule above the atmosphere
- **WHY:** Pyrotechnic separation shock impulses can unlatch valves designed to open only post-parachute inside the atmosphere, venting cabin air to vacuum faster than human crews can manually crank the valve closed.
- **PROOF:** Soyuz 11 (June 30, 1971, NASA History): Nine minutes after the 187-second retro-burn at ~80 miles altitude, explosive separation bolts jarred open the pressure-equalization valve, venting cabin air in <1 minute and killing Georgi Dobrovolski, Vladislav Volkov, and Viktor Patsayev within 2 minutes before manual closure (taking several minutes) could succeed. ([source](https://www.nasa.gov/history/50-years-ago-remembering-the-crew-of-soyuz-11/))

### `SPACE-212` — fault_tolerant_avionics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER emit diagnostic error dumps onto the same unframed telemetry channel as flight-control data, nor keep legacy pre-launch alignment tasks active post-liftoff across identical redundant computers
- **WHEN:** When non-diversified dual inertial reference units share unvalidated bus framing with an On-Board Computer (OBC) while running a vestigial post-liftoff task
- **WHY:** A systematic physical excursion crashes both identical units milliseconds apart on common-mode software failure, and if the OBC lacks separated exception-handling channels, it interprets raw diagnostic bus patterns as steering commands and slams engine nozzles hard over.
- **PROOF:** Ariane 5 Flight 501 (June 4, 1996, INRIA RR-3079 / Inquiry Board): An unneeded Ariane-4 alignment task kept running ~40 s post-liftoff crashed backup SRI 1, followed 72 ms later by primary SRI 2; SRI 2's diagnostic bit pattern was parsed by the OBC as regular flight data, commanding full booster and Vulcain nozzle deflections (>20° angle of attack) and disintegrating the vehicle at T+39 s. ([source](https://www-roc.inria.fr/novaltis/research_reports/RR-3079.pdf))

### `SPACE-173` — flight_readiness_review (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate environmental risk correlations by plotting only missions that suffered anomalies while omitting zero-incident baseline flights.
- **WHEN:** Analyzing field failure telemetry against environmental variables prior to launch or release approval
- **WHY:** Conditioning plots on failure-only flights strips out the denominator of normal operations, making a sharp step-function collapse below an environmental threshold look like uniform random noise across the observed range.
- **PROOF:** Rogers Commission Report Vol. 1 Ch. 6 (1986): On Jan. 27, 1986 before STS-51-L Challenger, NASA and Morton Thiokol plotted O-ring thermal distress solely across damaged flights (53°F–75°F), hiding that only 3 of 20 flights ≥66°F had distress versus 4 of 4 flights ≤63°F. ([source](https://www.nasa.gov/history/rogersrep/v1ch6.htm))

### `SPACE-009` — autonomous_rendezvous_and_proximity_operations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT grow sampling-based spacecraft trajectory trees (such as FMT*) across arbitrary collision-free CWH states without restricting expansion to actively-safe samples.
- **WHEN:** Planning real-time, impulsively-actuated spacecraft rendezvous and proximity trajectories in near-circular orbits under Clohessy-Wiltshire-Hill (CWH) dynamics with potential thruster failures.
- **WHY:** If a tree vertex is merely collision-free rather than actively safe, a thruster failure along the coasting arc leaves the spacecraft without a feasible single-burn circularization maneuver to avoid collision.
- **PROOF:** In "Fast, Safe, and Propellant-Efficient Spacecraft Planning under Clohessy-Wiltshire-Hill Dynamics", modified FMT* enforces theoretical safety guarantees only by restricting tree growth to actively-safe samples admitting a one-burn orbit-circularization collision avoidance maneuver under potential thruster failures. ([source](http://arxiv.org/abs/1601.00042v1))

### `SPACE-014` — high_precision_orbit_propagation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT omit secondary perturbations—specifically Earth radiation pressure, Earth tides, and relativistic effects—when building a high-precision Earth-orbiting satellite ephemeris propagator comparable to HPOP.
- **WHEN:** Numerically integrating two-body equations of motion (e.g., via Fehlberg adaptive embedded Runge-Kutta) for high-precision Earth-orbiting satellite ephemeris determination.
- **WHY:** Primary perturbations alone (gravity field, atmospheric drag, third-body gravity, solar radiation pressure) omit subtle orbital accelerations from Earth radiation pressure, Earth tides, and relativistic effects required to match HPOP-grade ephemeris accuracy.
- **PROOF:** In "Mathematical Modelling and a Numerical Solution for High Precision Satellite Ephemeris Determination", achieving HPOP-comparable fidelity in the Satellite Ephemeris Determiner (SED) explicitly required incorporating Earth radiation pressure, Earth tides, and relativistic effects alongside full gravitational field, atmospheric drag, third-body gravity, and solar radiation pressure. ([source](http://arxiv.org/abs/2311.15028v1))

### `SPACE-038` — satellite_telemetry_anomaly_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not collapse realistic multivariate satellite telemetry anomaly detection into a flat single-stage model that omits per-channel modeling, intra-channel stacking, and cross-channel aggregation.
- **WHEN:** Detecting subtle anomalies across heterogeneous multivariate telemetry channels in ESA-scale satellite missions.
- **WHY:** Subtle anomalies span both intra-channel temporal shapelets/statistics and cross-channel dependencies; skipping hierarchical per-channel stacking and cross-channel aggregation loses discriminative signal across levels.
- **PROOF:** arXiv:2605.06681v1 ("A Hierarchical Ensemble Pipeline for Anomaly Detection in ESA Satellite Telemetry") achieves strong generalization on subtle anomalies in ESA-ADB by combining shapelet-based and statistical feature extraction, per-channel modeling, intra-channel stacking, and final cross-channel aggregation. ([source](http://arxiv.org/abs/2605.06681v1))

### `SPACE-045` — unsupervised_anomaly_thresholding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not deploy LSTM telemetry anomaly detectors in live spacecraft operations using rigid parametric or static thresholds without unsupervised nonparametric dynamic thresholding and false-positive mitigation.
- **WHEN:** Operationalizing LSTM sequence-prediction residuals for live spacecraft anomaly alerting to operations engineers (e.g., SMAP pilot).
- **WHY:** Without unsupervised nonparametric dynamic thresholding and false-positive mitigation, raw prediction-error alarms generate excessive false positives that increase rather than lessen the monitoring burden on operations engineers.
- **PROOF:** arXiv:1802.04431v3 ("Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding") demonstrates during a pilot implementation on NASA SMAP telemetry that complementary unsupervised nonparametric dynamic thresholding and explicit false-positive mitigation strategies are required alongside LSTM predictions to lessen operations engineers' monitoring burden. ([source](http://arxiv.org/abs/1802.04431v3))

### `SPACE-058` — range_safety_blast_footprint (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume a rocket failure 12 to 13 seconds into ascent has cleared the launch complex enough to spare pad infrastructure and nearby facilities.
- **WHEN:** During early first-stage ascent (around T+12 to 13 seconds, roughly 1,500 to 2,000 ft altitude) immediately following a static-fire-duration milestone.
- **WHY:** At 1,500 to 2,000 ft above the pad, the vehicle remains nearly overhead with almost its full propellant load; structural breakup or explosion disperses tons of burning wreckage and unburnt propellant across a wide ballistic umbrella directly onto the pad and surrounding blockhouse area, maximizing ground destruction.
- **PROOF:** 1997 Delta II GPS IIR-1 launch explosion at T+13 seconds (debris raining across the pad and vehicles parked outside the blockhouse) ([source](https://space.stackexchange.com/questions/24816/will-the-falcon-heavy-be-far-enough-in-12-seconds-to-not-cause-damage))

### `SPACE-093` — rocket_engine_ground_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER test-fire a vacuum-optimized upper-stage rocket engine on a sea-level test stand with its large vacuum nozzle extension attached.
- **WHEN:** When conducting static hot-fire qualification of an upper-stage engine (such as Firefly's Lightning engine) at ambient sea-level atmospheric pressure.
- **WHY:** Sea-level atmospheric pressure over-expands the high-area-ratio vacuum exhaust inside the bell, causing destructive flow separation and violent side loads that tear apart or crush the thin vacuum nozzle extension.
- **PROOF:** Scott Manley's analysis of Firefly Alpha's Flight 2 stage-one/stage-two test-stand firing, noting the Lightning second-stage engine must be tested without its large vacuum nozzle extension because sea-level pressure would destroy it. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-095` — interstage_mechanical_clearance_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT design interstage push-out separation geometries with tight radial clearance around a fragile upper-stage engine bell or nozzle extension.
- **WHEN:** When packaging a large vacuum-class upper-stage nozzle inside a cylindrical interstage pushed apart by internal separation mechanisms.
- **WHY:** Any minor lateral tip-off, structural flex, or off-axis separation impulse during staging causes the fragile nozzle extension to strike the interstage wall on exit, cracking or shearing off the bell and kicking the stage into an unstable spiral oscillation.
- **PROOF:** Scott Manley's frame-by-frame inspection of Firefly Alpha Flight 2 onboard interstage camera footage, highlighting dangerously tight clearance between the engine bell cone and interstage wall during push-out separation. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-096` — cryogenic_tank_structural_load_path (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT react interstage stage-separation pusher loads directly into the thin upper dome of a propellant tank, especially on linerless carbon-fiber stages.
- **WHEN:** When mounting internal separation actuators or bracing hardware between the top dome of a lower-stage propellant tank and the upper stage.
- **WHY:** Concentrated axial reaction forces applied directly to the curved tank dome risk buckling or damaging the pressure vessel, whereas lateral bracing transfers separation loads safely into the stiffer cylindrical tank walls.
- **PROOF:** Scott Manley's inspection of Firefly Alpha's Flight 2 internal interstage view, pointing out the bracing structure atop the linerless carbon-fiber tank designed to transfer staging loads sideways to the tank walls rather than into the top of the tank. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-097` — hot_gas_stage_separation_plume_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT deploy hot-gas stage separation adjacent to a fragile vacuum nozzle extension without containing gas-eruption transients and plume impingement.
- **WHEN:** During orbital staging when replacing mechanical pushers with hot-gas separation systems around an upper-stage engine bell.
- **WHY:** An anomalous hollow-shell gas puff and secondary eruption inside the interstage imparts a violent asymmetric kick to the upper stage, tearing off the nozzle extension and inducing spiral oscillations while depriving the engine of vacuum exhaust expansion.
- **PROOF:** Scott Manley's comparison of Firefly Alpha's 2019 pusher-mechanism payload guide vs. later hot-gas stage separation and Flight 6 separation footage showing a ~100 m anomalous hollow-shell gas puff, secondary eruption, glinting debris, missing nozzle extension, and spiraling second stage. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-109` — solid_rocket_motor_grain_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER cast segmented solid rocket booster propellant without an ablative inhibitor heat-shield layer covering both flat end faces at every inter-segment gap.
- **WHEN:** When manufacturing and stacking multi-segment solid rocket motors where physical gaps exist between cylindrical propellant casting sections.
- **WHY:** If hot combustion gases flow into the gap between booster segments, uninhibited propellant end faces ignite, generating unplanned extra combustion surface area that spikes chamber pressure beyond the ~60-atmosphere design limit while exposing segment joints to direct thermal attack.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining Thiokol Space Shuttle SRB segment end-face ablative inhibitors. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-114` — solid_rocket_structural_joints (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on an uncaptured clevis-tang mechanical joint with only two O-rings on a bending segmented booster without a forward capture flap, third O-ring, and external pin retainer ring.
- **WHEN:** When a segmented cylindrical solid rocket booster experiences 3–4 Hz launch bending oscillations and severe aerodynamic wind shear during ascent.
- **WHY:** While clevis-tang pins carry axial load, tensile bending loads physically peel the outer clevis wall away from the tang, widening the sealing gap; under high wind shear (e.g., 37 seconds into Challenger), the reopened joint vents a flame jet that breaches the external tank and aft strut.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", detailing Challenger's joint peeling under 37 s wind shear and the post-accident capture-flap/3rd-O-ring/retainer-ring redesign. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-115` — solid_rocket_thermal_barriers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER expose segmented solid rocket field-joint O-rings directly to internal chamber gases without a pressure-actuated insulation barrier (such as a J-slit) bridging the segment gap.
- **WHEN:** When designing the internal insulation geometry across field joints between segmented solid rocket motor casing sections.
- **WHY:** Treating elastomeric O-rings as the sole primary barrier against hot propellant gas leaves zero thermal margin if bending opens a micro-gap; a J-slit gap in the internal insulation uses chamber pressure to force an insulation flap across the joint, blocking gas before it reaches the O-rings.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining the post-Challenger J-slit internal insulation redesign. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-116` — booster_avionics_instrumentation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT omit independent rate gyroscopes on strap-on solid rocket boosters by relying solely on the core vehicle's inertial measurement units.
- **WHEN:** When instrumenting multi-body launch stacks with high-thrust side-mounted solid boosters (delivering two-thirds of liftoff thrust) attached via struts to a central tank or core.
- **WHY:** Core-stage sensors alone cannot isolate individual booster deflection or asymmetric structural failure; independent rate gyros inside each SRB nose cone revealed diverging angular rates between the left and right boosters seconds before Challenger broke up.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", noting how independent SRB rate gyroscopes were critical to diagnosing the Challenger breakup. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-119` — launch_vehicle_tvc_control_authority (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume positive thrust-to-weight ratio after an early engine shutdown guarantees safe ascent when core engines use single-axis gimbals.
- **WHEN:** When designing or evaluating engine-out controllability on multi-engine launch vehicles (such as Ariane 4's four single-axis-gimbaled Viking core engines with strap-on boosters).
- **WHY:** Losing one core engine removes one degree of freedom of gimbal control authority while creating severe off-center thrust; even though Ariane 4 V36 had 7 of 8 engines and cleared the tower to supersonic speeds, the remaining single-axis gimbals saturated within ~1 minute and forced vehicle destruction.
- **PROOF:** Scott Manley, "The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes", analyzing Ariane 4 flight V36's single-axis gimbal loss of control after one Viking engine shut down. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-127` — orbital_rendezvous_recontact_avoidance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT initiate any orbital departure burn without verifying that start, midpoint, and end trajectories remain clear of the station across subsequent orbits.
- **WHEN:** When planning separation maneuvers from a forward docking port on an orbiting space station in low Earth orbit.
- **WHY:** Unlike terrestrial motion, accelerating forward in orbit lifts a spacecraft into a higher orbit where kinetic energy converts to potential energy, slowing orbital velocity so the vehicle loops up over the station and swings back toward a collision one orbit later.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') explaining how Dragon 2 pushing backward from the forward IDA rose above the ISS, slowed down, and curved back underneath. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-129` — spacecraft_deorbit_thruster_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT execute a long primary deorbit burn with angled side-mounted thrusters when axial nose-cap thrusters can be pointed along the velocity vector.
- **WHEN:** When performing an ~11-minute, ~0.1 m/s^2 deorbit deceleration burn on a crew capsule whose side thrusters angle outward around the heat shield.
- **WHY:** Thrusters angled outward to clear the heat shield suffer cosine losses proportional to the thrust-angle offset, wasting propellant and reducing net deceleration compared to nose-mounted thrusters aligned directly with the flight path.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') explaining why Dragon 2 points nose-forward and fires four nose-cap thrusters instead of angled side thrusters for its 11-minute deorbit burn. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-130` — capsule_parachute_recovery_sequencing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT deploy main recovery parachutes before drogue chutes have slowed the capsule below ~150 mph, and DO NOT allow instantaneous main-chute inflation.
- **WHEN:** During atmospheric descent of a returning orbital capsule after surviving ~6 g peak reentry deceleration.
- **WHY:** Deploying main parachutes at supersonic/transonic reentry velocities or snapping them open instantaneously induces destructive deceleration spikes; staged drogue deceleration to ~150 mph followed by gradual main-chute inflation bounds g-loads.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') detailing Dragon 2's drogue chutes slowing descent to ~150 mph before releasing and letting four main chutes inflate gradually. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-142` — edl_gnc_sensor_fusion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER allow saturated IMU angular-rate samples to be integrated unchecked into an EDL navigation filter alongside radar altimetry without saturation gating and altitude-rate plausibility bounds.
- **WHEN:** Designing entry, descent, and landing (EDL) guidance, navigation, and control (GNC) state estimators that fuse high-rate IMUs with terrain-relative altimeters.
- **WHY:** Even a 1-second IMU saturation clips angular-rate integration during high-dynamic events like parachute inflation, causing the Kalman filter's attitude/velocity covariance propagation to diverge so severely that valid radar altimetry is overwhelmed or misinterpreted as negative altitude, triggering terminal landing-mode transitions kilometers above the surface.
- **PROOF:** ESA ExoMars Schiaparelli inquiry (Nov 23, 2016): ~1 s IMU saturation during parachute-deployment oscillations at Mars corrupted GNC state fusion into computing a negative (below-ground) altitude while actually at ~3.7 km, immediately triggering parachute/backshell jettison, brief braking thruster firing, and ground-system activation, resulting in free-fall impact. ([source](https://exploration.esa.int/web/mars/-/58590-schiaparelli-landing-investigation-makes-progress))

### `SPACE-143` — terrain_relative_altimetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT reject raw terrain-relative altimeter step jumps via trajectory-deviation outlier filters, nor retarget landing sites post-CDR without re-simulating full approach relief.
- **WHEN:** Implementing sensor fault-detection/isolation filters for planetary or lunar powered-descent altimeters over rough topography.
- **WHY:** Outlier filters tuned against smooth pre-flight nominal altitude profiles cannot distinguish a genuine multi-kilometer crater-rim cliff from a failed sensor; once the filter locks out real altimeter updates, dead-reckoning drifts to zero-altitude estimation kilometers above the ground, exhausting propellant in a premature hover.
- **PROOF:** ispace HAKUTO-R Mission 1 investigation (May 26, 2023): Crossing a ~3 km crater-rim cliff caused a sharp altimeter jump; software misclassified the deviation from pre-computed expectations (for a landing site modified after the Feb 2021 CDR) as a sensor fault and intercepted sensor updates, estimating 0 m altitude at ~5 km and hovering at <1 m/s until propellant exhaustion. ([source](https://www.ispace-inc.com/2023/05/26/ispace-announces-results-of-the-hakuto-r-mission-1-lunar-landing/))

### `SPACE-148` — propellant_slosh_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER approve reduced launch-vehicle flight control stability margins using linear slosh models or absence of instability in prior flight telemetry without nonlinear time-domain stressing cases.
- **WHEN:** Certifying launch vehicle flight control system (FCS) gain and phase margins for crewed or unbaffled liquid stages.
- **WHY:** Linear frequency-domain slosh approximations miss amplitude-dependent damping drop-offs and unfavorable tank phasing; unexcited nominal flights provide false confidence until a wind gust or staging transient excites a lightly damped limit-cycle oscillation that overwhelms control authority.
- **PROOF:** NASA NESC 2022 Technical Update (NESC/TB-22-05, NESC/TB-22-06, NASA/TM-20220009857): Liquid-fueled launch vehicles with unbaffled tanks exhibit wave-amplitude-dependent slosh damping and elusive ascent instability boundaries that flight telemetry without targeted excitation cannot validate, requiring coupled nonlinear time-domain stressing simulations across parameter variations. ([source](https://www.nasa.gov/wp-content/uploads/2023/06/techup-2022-web-031523-2page-1.pdf))

### `SPACE-150` — hypergolic_pressurant_evolution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on 1960s low-pressure gas-solubility tables for helium-pressurized hypergolic MMH/NTO propulsion systems without modeling transient bubble evolution across feed-system pressure drops.
- **WHEN:** Designing or operating helium-pressurized MMH/NTO (MON-3) bipropellant spacecraft thrusters across wide pressure and thermal ranges.
- **WHY:** At higher tank pressures and lower temperatures, more helium dissolves into hypergolic propellants; when propellant crosses orifices or valve pressure drops, supersaturated helium nucleates into two-phase bubble flow that does not rapidly redissolve, destabilizing chamber pressure and damaging thrusters.
- **PROOF:** NASA NESC 2022 Technical Update (NESC/TB-22-07, NASA/TM-20210023030, NASA/TM-20220013195): Testing across 100–1000 psia and -18 to 80 °C showed legacy 1960s tables missed high-pressure flight solubility regimes where dissolved helium evolves out of solution across feed-system pressure drops as persistent bubbles, triggering damaging combustion-feed-coupled chugging. ([source](https://www.nasa.gov/wp-content/uploads/2023/06/techup-2022-web-031523-2page-1.pdf))

### `SPACE-152` — star_tracker_attitude_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER model star-tracker attitude noise in precision optical-navigation or terminal-intercept simulations purely as white noise, nor lock noise models before analyzing in-flight calibration data.
- **WHEN:** Validating autonomous optical guidance or precision pointing architectures coupled to star-tracker attitude filters.
- **WHY:** Kalman attitude filters effectively smooth zero-mean white noise, creating illusory Monte Carlo performance margins; however, low-frequency time-correlated star-tracker drifts pass straight through the filter bandwidth and directly bias terminal target-line-of-sight pointing.
- **PROOF:** NASA NESC 2022 Technical Update (DART SmartNav terminal 4-hour intercept review): Analysis of in-flight data from a similar star tracker showed DART impact accuracy was insensitive to white noise yet highly vulnerable to time-correlated random-walk noise that the onboard attitude filter could not attenuate, prompting an immediate freeze on model edits until in-flight calibration. ([source](https://www.nasa.gov/wp-content/uploads/2023/06/techup-2022-web-031523-2page-1.pdf))

### `SPACE-154` — powered_descent_guidance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT design multi-phase powered-descent controllers with narrow phase-handoff parameter envelopes that fail to absorb upstream over-deceleration or thrust dispersions.
- **WHEN:** Architecting staged planetary or lunar powered-descent guidance laws with discrete braking-to-terminal phase transitions.
- **WHY:** Engineers instinctively guard against under-thrusting, yet excessive deceleration in an earlier phase shifts altitude-velocity state vectors outside the downstream fine-braking controller's capture basin, saturating attitude authority and causing crash impact even when total delta-v capacity is sufficient.
- **PROOF:** ISRO Chandrayaan-2 Vikram lander parliamentary/post-flight disclosure (Sept 6, 2019 descent): After nominal rough braking from 30 km (1,683 m/s) to 7.4 km (146 m/s), velocity reduction in the second phase exceeded the designed value, pushing initial conditions at fine-braking handoff outside designed parameters and causing a hard landing within 500 m of target. ([source](https://www.space.com/india-admits-moon-lander-crash.html))

### `SPACE-198` — launch_vehicle_avionics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on dual hot-standby hardware running identical software and fail-stop exception handlers to survive deterministic trajectory-driven software faults
- **WHEN:** When primary and backup inertial reference computers execute identical unprotected code against identical real-time ascent sensor streams
- **WHY:** Hardware hot-standby redundancy only masks random physical hardware failures; a deterministic arithmetic exception driven by trajectory kinematics kills the backup unit one 72 ms cycle before or alongside the active unit, leaving the flight computer with zero valid attitude sources.
- **PROOF:** Ariane 5 Flight 501 (June 4, 1996, ESA/CNES): Ariane 501 Inquiry Board Report (ESA-X-1819) & INRIA RR-3079 documented that backup SRI 1 failed during the preceding 72 ms data cycle for the exact same BH operand exception as active SRI 2, defeating dual-unit redundancy on common-mode kinematic input. ([source](https://cgi.cse.unsw.edu.au/~cs2111/ClassicalB/PDF/the-ariane-flight-failure.pdf))

### `SPACE-068` — captive_reinsurance_arbitration_stay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file a parallel state-court declaratory judgment action to resolve facultative reinsurance obligations for an aerospace/satellite captive insurer while an underlying international arbitration is pending.
- **WHEN:** When facultative reinsurers dispute coverage under aviation/aerospace/satellite liability policies issued through a manufacturer's wholly owned captive insurer that is already engaged in international arbitration.
- **WHY:** Overlapping factual and coverage issues plus discovery complications between the court action and the international arbitration justify staying the declaratory judgment suit until arbitration concludes, as appellate review defers to the trial court's stay discretion.
- **PROOF:** Certain Underwriters at Lloyd's, London v. The Boeing Co. & Astro Ltd., 895 N.E.2d 940 (Ill. App. Ct. June 30, 2008): circuit court stayed Reinsurers' declaratory judgment action against Boeing and captive insurer Astro pending international arbitration, and the Illinois Appellate Court affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-069` — transponder_equipment_lease_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on summary judgment to enforce multi-million-dollar damages under a pre-launch satellite transponder bridge-loan and equipment-lease structure when determinative transaction questions remain open.
- **WHEN:** When financing pre-launch satellite transponder purchases ($19M total with periodic bridge loans and a 10-year equipment lease acting as a security arrangement) and moving for summary judgment damages.
- **WHY:** Multi-party equipment-lease security arrangements for unlaunched transponders generate dense evidentiary disputes across thousands of record pages; if even determinative factors leave unanswered factual questions, an appellate court will vacate a multi-million-dollar summary judgment award.
- **PROOF:** Nationwide Life Insurance v. Bankers Leasing Ass'n (2d Cir. July 1, 1999): Second Circuit vacated a $5,478,207 summary judgment damages award arising from a $19M Lifetime/GE Americom two-transponder purchase and BLA 10-year equipment lease despite a 2,331-page appendix. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-071` — launch_vehicle_defect_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a government launch provider's continued flight scheduling or public silence confirms that contractor-reported solid rocket booster design defects have been resolved or disclosed.
- **WHEN:** When flying commercial satellites as shared payloads on a government launch vehicle whose solid-propellant booster contractor has privately briefed the agency on potential design flaws.
- **WHY:** Even after a propulsion contractor presents faulty solid-propellant booster design information to launch-agency headquarters, the agency may neither mandate design changes before subsequent flights nor inform commercial payload customers or the public, exposing shared-manifest spacecraft to catastrophic launch-system failure.
- **PROOF:** American Satellite Co. v. United States (Ct. Cl. June 26, 1990): Contel ASC alleged Morton Thiokol presented faulty solid-booster design data to NASA HQ on Aug. 19, 1985 (prior to ASC-1's Aug. 27, 1985 launch), yet NASA required no changes and did not notify Contel ASC before Challenger 51-L failed on Jan. 28, 1986. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-077` — mss_spectrum_milestone_sharing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on satellite-sharing agreements with a competing licensee to satisfy initial FCC buildout milestone conditions on a 2 GHz Mobile Satellite Service (MSS) license.
- **WHEN:** When FCC-authorized 2 GHz MSS licensees face strict first-milestone deadlines intended to ensure speedy delivery of satellite service and attempt to meet them via capacity/satellite-sharing contracts.
- **WHY:** The FCC enforces milestone conditions strictly to prevent spectrum warehousing and ensure speedy deployment; entering satellite-sharing agreements with another licensee (such as ICO) rather than meeting independent construction/buildout obligations is rejected as non-compliant, and the D.C. Circuit will uphold the FCC's rejection.
- **PROOF:** ICO Global Communications (Holdings) Ltd. v. FCC, 428 F.3d 264 (D.C. Cir. Oct. 28, 2005): D.C. Circuit affirmed the FCC's Constellation/Mobile Order (19 FCC Rcd 11,631) finding that satellite-sharing agreements with ICO failed to satisfy the first 2 GHz MSS license milestone. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-078` — satellite_service_acceleration_damages (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold payment for rendered satellite communications services on the assumption that a Non-Exclusive Service Agreement bars contract acceleration damages as a matter of law.
- **WHEN:** When a satellite communications customer refuses to pay after the provider has performed its obligations under a Non-Exclusive Service Agreement and seeks partial summary judgment against acceleration damages.
- **WHY:** Challenging a satellite provider's right to recover contract acceleration damages as unavailable as a matter of law under a Non-Exclusive Service Agreement failed on partial summary judgment, leaving the defaulting customer exposed to accelerated multi-period contract liability.
- **PROOF:** Intelsat USA Sales Corp. v. Juch-Tech, Inc., Civ. A. No. 10-2095 (D.D.C. June 30, 2014): court denied defendant customer Juch-Tech's motion for partial summary judgment seeking to bar Intelsat Sales from recovering contract acceleration damages under the Non-Exclusive Service Agreement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-100` — orbital_deorbit_safety_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER inject a heavy, reentry-survivable upper stage into a sustained Earth orbit before proving reliable in-space engine relight capability.
- **WHEN:** During orbital flight-test planning for large reusable upper stages equipped with heat shields and structures built to survive atmospheric reentry.
- **WHY:** If an engine or power bus fails in orbit and prevents a controlled deorbit burn, a massive reentry-hardened vehicle remains stranded in orbit as an uncontrolled, high-risk reentering ground-impact hazard.
- **PROOF:** Scott Manley's analysis of SpaceX's Starship program through Flight 14, explaining why SpaceX deliberately restrained earlier flights to suborbital trajectories until confident they could restart engines to deorbit a reentry-survivable upper stage under control. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-102` — fault_isolation_after_engine_out (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT clear an upper stage for an orbital insertion burn merely because the engine that shut down during ascent is not used for in-orbit or deorbit burns.
- **WHEN:** During a real-time flight-director go/no-go review after an uncommanded shutdown of a vacuum-optimized ascent engine prior to cutoff.
- **WHY:** An unexplained engine shutdown can be caused by a shared electrical power outage or energetic failure that collaterally damaged adjacent plumbing, avionics, or sea-level engines required later to execute the controlled deorbit burn.
- **PROOF:** Scott Manley's analysis of Starship Flight 14's vacuum Raptor failure less than a minute before cutoff, noting that even though vacuum engines aren't used in orbit, engineers had to rule out a power outage or collateral damage to nearby systems before committing to orbit. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-117` — range_safety_flight_termination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit a full-length linear flight termination charge along solid rocket booster casings even when the core stage has its own destruct system.
- **WHEN:** When designing range safety flight termination systems (FTS) for vehicles using large strap-on solid rocket boosters.
- **WHY:** Solid boosters cannot be commanded to shut down and will continue burning and flying under their own power even after catastrophic stack breakup; following Challenger's destruction, both boosters flew onward independently until split lengthwise by their linear FTS charges.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", describing the exterior electrical tunnel FTS charge used to split the intact Challenger SRBs after breakup. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-122` — launch_failure_root_cause_investigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close a rocket engine failure investigation on a plausible assembly defect until you replicate the exact stall in ground testing.
- **WHEN:** When investigating an upper-stage engine startup failure after finding minor manufacturing contamination during teardown.
- **WHY:** Stopping at an unverified culprit like plastic scouring fragments led engineers to add a plumbing bake-out while missing a leaking check valve, causing the exact same RL10 startup stall to destroy the Hughes Galaxy 1R payload in August 1992.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') on the Centaur RL10 investigation that failed to prevent the August 1992 Hughes Galaxy 1R loss. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-123` — cryogenic_helium_chilldown_valving (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust standard one-way check valves on cold helium chill-down exhaust ports without verifying zero air backflow under cryogenic operating conditions.
- **WHEN:** When purging and chilling down liquid-hydrogen upper-stage engines with cold helium prior to ignition.
- **WHY:** Under cryogenic operating conditions, imperfect one-way check valves allow ambient air to leak backward into the engine, where liquid-hydrogen temperatures freeze it into solid nitrogen and oxygen ice that jams the turbine blades.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') explaining how leaking chill-down check valves caused N2 and O2 ice formation inside RL10 turbopumps. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-134` — electric_turbopump_harness_qualification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on static ground continuity checks or resin potting compound alone to retain high-current motor connectors under launch vibration.
- **WHEN:** When qualifying electrical connectors feeding battery-powered propellant pump motors on orbital launch vehicles.
- **WHY:** A connection that tests solid on the ground can become intermittent under ascent vibration, spiking electrical resistance and generating enough heat to melt the plastic potting resin, unplugging the connector, cutting pump power, and shutting down the engine.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') summarizing Rocket Lab's flight failure investigation where vibration caused an intermittent connection to melt potting resin and disconnect the propellant pump motor. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-135` — rideshare_manifest_and_delay_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign standard rideshare launch agreements assuming symmetric delay remedies or unlimited payload rebooking flexibility across launch windows.
- **WHEN:** Negotiating rideshare launch contracts and modeling revenue start dates for smallsat payloads dependent on launch dates.
- **WHY:** Asymmetric rideshare manifests shift schedule carry cost entirely onto the satellite operator: a minor payload readiness slip forfeits 5-10% per rebook up to a hard count cap, whereas the launch provider can delay up to 365 days past the slot window before owing an interest-free refund.
- **PROOF:** SpaceX SmallSat Rideshare Program terms impose a 5% to 10% rebooking fee and cap the number of customer-initiated rebookings per payload, while allowing customer termination for SpaceX launch delays only after delays exceed 365 days past the end of the designated launch slot—refunding monies paid without interest. ([source](https://web.unica.it/unica/protected/550735/0/def/ref/MAT284794/))

### `SPACE-136` — earth_observation_government_monopsony (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model U.S. defense Earth-observation IDIQ awards or reported RPO backlog as committed recurring SaaS ARR against fixed constellation depreciation.
- **WHEN:** Forecasting top-line cash flows, debt covenants, and constellation replenishment CapEx for commercial Earth-observation operators.
- **WHY:** Government monopsony contracts (NRO EOCL, NGA IDIQs) execute via 6-to-12-month funded task orders subject to appropriations timing and modification/cancellation, creating severe quarterly revenue lumpiness against fixed orbital depreciation schedules.
- **PROOF:** Planet Labs EX-99.1 discloses short-cycle task orders like a $21.9M 1-year NGA Luno B IDIQ extension and $7.5M 6-month U.S. Navy renewal, while BlackSky's 2025 10-K (bksy-20251231.htm) explicitly warns backlog is not a guarantee of future revenue and NRO/EOCL budget timing realignments alter near-term forecasts. ([source](https://www.sec.gov/Archives/edgar/data/1753539/000175353926000049/bksy-20251231.htm))

### `SPACE-137` — earth_observation_capacity_cannibalization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell dedicated satellite tasking capacity to sovereign defense buyers without pricing the opportunity cost of cannibalized multi-tenant imagery inventory.
- **WHEN:** Structuring Earth-observation pricing tiers between multi-tenant commercial data subscriptions and sovereign dedicated-capacity leases.
- **WHY:** Multi-tenant EO models rely on selling the same pixel stream repeatedly at near-zero marginal cost; granting sovereign defense buyers exclusive orbital tasking over high-demand regions reverts the platform into a capacity-capped hardware lease.
- **PROOF:** Planet Labs (SEC Form 8-K EX-99.1) leaned on sovereign and defense dedicated-capacity deals—including an eight-figure 1-year international Defense & Intelligence dedicated capacity contract across Pelican, SkySat, and PlanetScope plus a 2-year 7-figure Greek deal via ESA—to offset soft broad commercial enterprise demand. ([source](https://www.sec.gov/Archives/edgar/data/1836833/000119312526257401/pl-ex99_1.htm))

### `SPACE-139` — spectrum_milestone_surety_bonds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT separate launch-manifest contingency planning from FCC spectrum deployment milestones backed by Treasury surety bonds.
- **WHEN:** Managing FCC spectrum license compliance, launch schedules, and balance-sheet collateral for LEO/MEO satellite constellations.
- **WHY:** Rideshare slips or launcher anomalies compound into an existential regulatory cliff: missing the FCC deployment percentage forfeits the core RF spectrum asset while simultaneously triggering a U.S. Treasury surety-bond draw against distressed cash.
- **PROOF:** Under FCC satellite licensing rules (Federal Register 2025-22019 / DOC-428637A2), licensees must hit statutory constellation deployment percentages by fixed deadlines backed by surety/performance bonds; missing milestones triggers license revocation, spectrum forfeiture, and U.S. Treasury bond collection. ([source](https://www.federalregister.gov/documents/2025/12/05/2025-22019/space-modernization-for-the-21st-century))

### `SPACE-140` — space_insurance_rate_and_capacity_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER budget satellite launch and in-orbit insurance using trailing soft-market loss ratios or assume unlimited per-risk market capacity.
- **WHEN:** Structuring project finance, insurance coverage limits, and launch CapEx budgets for GEO or high-value LEO spacecraft.
- **WHY:** The global space insurance premium pool ($550M-$625M) is smaller than a single mega-satellite claim, so one or two anomalies (such as ViaSat-3, Inmarsat-6, or SpainSat NG-2 swinging 2025 loss ratios from 15% to 75%) trigger abrupt carrier exits, rate spikes, and syndication shortfalls.
- **PROOF:** Back-to-back 2023 losses—ViaSat-3 F1 (~$420M Viasat recovery / ~$770M insured loss estimate) and Inmarsat-6 F2 (~$348M payout)—drove the 2023 space insurance loss ratio past 200% against a global GWP pool of only ~$550M-$625M, with single-risk capacity capped around $300M-$500M and carriers like HDI Global stepping back. ([source](https://growthmarketreports.com/report/space-insurance-market-global-industry-analysis))

### `SPACE-141` — satellite_partial_loss_insurance_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave novel high-throughput satellite deployments partially self-insured or rely on ambiguous constructive-total-loss (CTL) triggers for mechanical subsystem failures.
- **WHEN:** Negotiating launch-plus-in-orbit space insurance policies and debt-financing covenants for novel spacecraft architectures.
- **WHY:** A partial mechanical failure (such as an unfurled reflector) can destroy >90% of commercial revenue capacity while keeping the bus alive; without tight CTL throughput thresholds and full insured limits, the operator absorbs massive unhedged CapEx impairment.
- **PROOF:** Viasat's ViaSat-3 F1 (SEC Form 8-K EX-99.1 / Inmarsat FY23 Consolidated FS) suffered a mechanical reflector deployment failure wiping out over 90% of planned throughput capacity on a partially insured asset, while Inmarsat-6 F2's orbit-raising battery failure required a ~$348M full-policy claim. ([source](https://www.sec.gov/Archives/edgar/data/797721/000119312523254650/d546192dex991.htm))

### `SPACE-144` — spacecraft_clock_sync (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ingest Mission Elapsed Time (MET) or countdown timing coefficients across a launch-vehicle/spacecraft interface without independent epoch validation and orbital-burn time-window guards.
- **WHEN:** Architecting launch-vehicle-to-spacecraft timing handoff and autonomous post-separation orbital insertion sequencing.
- **WHY:** An unvalidated cross-vehicle clock or coefficient read silently corrupts every downstream time-indexed burn table; because separation occurs on a suborbital trajectory, a multi-hour MET offset prevents timely orbital insertion before propellant reserves are exhausted by recovery attitude/orbit maneuvers.
- **PROOF:** NASA/Boeing Starliner OFT-1 anomaly (launched Dec 20, 2019 on Atlas V): Starliner pulled the wrong timing coefficient from Atlas V systems, offsetting its onboard MET clock by 11 hours; the autonomous orbital insertion burn missed its window, forcing excessive propellant consumption by compensating systems and aborting ISS docking after 2 days. ([source](https://spacepolicyonline.com/news/nasa-boeing-team-to-look-for-root-cause-of-starliners-mission-elapsed-timer-issue/))

### `SPACE-156` — spacecraft_reaction_wheels (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on initial run-in bearing impedance or 300-500 mV terrestrial shaft limits for multi-year space bearings
- **WHEN:** When qualifying lubricated steel bearings for multi-year GEO or deep-space missions under >1 MeV electron flux
- **WHY:** On-orbit running expels conductive grease thickener from the ball track, raising bearing resistance nearly 100x and elevating breakdown voltage so larger charge packets accumulate. Even 0.38 V GEO deep charging or 27-316 nJ micro-discharges in 100 nm EHL films (~10^7 V/m at 1 V) decompose hydrocarbons, liberate hydrogen (embrittling steel), and cumulatively pit races until seizure years later.
- **PROOF:** Bialke (ESMATS 2017) measured R4 bearing resistance climbing from 5 MOhm to 60 MOhm over 100 h run-in (nearly 100x higher resistivity without grease thickener) and 3000 rpm breakdown reaching 23 V; MDPI Aerospace 12(2):98 (2025) computes 0.38 V GEO charging (>300 mV NEMA MG-1) and cumulative EDM damage down to 27 nJ per shock. ([source](https://www.mdpi.com/2226-4310/12/2/98))

### `SPACE-161` — flight_test_anomaly_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close hardware anomaly investigations by attributing component failures to a concurrent off-nominal software duty cycle without ground-testing the hardware.
- **WHEN:** Triaging multiple subsystem failures that occur alongside an obvious mission-profile or software timing error during a flight test.
- **WHY:** When a conspicuous software bug drives actuators beyond qualified pulse counts, teams write off simultaneous hardware faults as artifacts of the off-nominal profile—masking underlying physical defects like poppet extrusion or thermal instability until they recur on nominal crewed flights.
- **PROOF:** NASA Starliner CFT Program Investigation Report (Feb 5, 2026, pp. 264, 293): on OFT-1 (Dec 20, 2019), Starliner's MET clock latched at L-10:23:53 instead of L-0, driving excessive RCS firings and 10 thruster failures (9 high Pc-sensor temp, 1 high solenoid temp); teams blamed the MET anomaly without post-OFT thruster ground testing, allowing SM RCS fail-offs to recur on OFT-2 and CFT. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-162` — propellant_seal_compatibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on elastomeric O-rings or polymeric Teflon seals as primary barriers against NTO vapor permeation in adjacent pressurant manifolds.
- **WHEN:** Designing nitrogen tetroxide (NTO) propulsion doghouses where helium pressurant manifolds share flanges or vent paths near oxidizer valves.
- **WHY:** NTO vapor permeates across polymeric Teflon seals and imperfect flange tolerances into adjacent EPDM helium O-rings; combined with poor gland fill/squeeze tolerances and repressurization cycles that shift the sealing surface, chemical degradation turns polymeric barriers into controlled leaks across multiple manifolds.
- **PROOF:** NASA Starliner CFT Program Investigation Report (Feb 5, 2026, Sec. 4.6.4, p. 85): 7 of 8 Service Module helium manifolds leaked during the June-Sept 2024 CFT mission; investigators identified NTO vapor permeation across Teflon thruster flange seals degrading EPDM O-rings alongside insufficient gland fill and squeeze tolerances. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-163` — telemetry_observability_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify a propulsion system with an expendable service module using low-rate chamber-pressure telemetry without high-rate onboard storage.
- **WHEN:** Architecting fault detection (FDIR) and flight-test instrumentation for disposable propulsion modules that burn up before post-flight inspection.
- **WHY:** Because the hardware cannot be recovered after reentry, low-frequency chamber-pressure telemetry aliases rapid transient drops from cavitation or valve sticking into indistinguishable sensor spikes—forcing engineers to guess between transducer faults and physical thruster degradation across flights.
- **PROOF:** NASA Starliner CFT Program Investigation Report (Feb 5, 2026, Exec. Summary p. 3, Sec. 4.5 p. 27): low thruster chamber-pressure sample rates and lack of onboard data storage on OFT-1 and OFT-2 prevented diagnosis of thruster fail-offs on an expendable SM that burns up prior to landing, enabling launch of CFT with unresolved hardware flaws. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-164` — fault_tolerance_safety_reviews (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defer Phase I safety reviews past Preliminary Design Review or normalize single-fault-tolerant deorbit architectures via orbital safe-haven workarounds.
- **WHEN:** Certifying crewed spacecraft propulsion systems under shared-assurance contracts where two-fault tolerance is required for reentry.
- **WHY:** Holding Phase I hazard reviews after PDR locks in 1-fault-tolerant hardware layouts that cannot be retrofitted without major redesign, while stacked variances and reliance on an orbital safe haven (such as the ISS) mask the fact that losing a single remaining thruster during descent reduces crew survival to zero fault tolerance.
- **PROOF:** NASA Starliner CFT Program Investigation Report (Feb 5, 2026, pp. 3, 24, 97-98): SM Propulsion PDR occurred in Jan 2012—a year before Phase I Safety Review (May 2013)—leaving a missing two-fault-tolerance deorbit capability undetected until CFT pre-launch; meanwhile Variance CCTS-VR-0001 waived CM RCS to 1FT, and a CM thruster failure during descent (suspected carbazic acid + CO2 corrosion) dropped descent control to zero fault tolerance. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-167` — hil_test_reverification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a full-scale hardware-in-the-loop test as valid verification after fixing a sensor wiring mistake discovered during that test without re-running it.
- **WHEN:** Conducting integrated flight-software and sensor deployment tests where test-harness wiring errors mask anomalous transient signals.
- **WHY:** A miswired sensor channel breaks the physical signal path during the integrated test, hiding genuine switch-bounce bugs that only appear on live hardware; fixing the harness afterward without repeating the full-scale deployment test leaves flight software unverified against real transient physics.
- **PROOF:** NASA Young Report (March 28, 2000) & NASA LLIS Lesson 938 (Mars Polar Lander, Dec 3, 1999): a preflight full-scale test of MPL's landing software had miswired touchdown sensors that masked the leg-deployment transient defect; technicians corrected the wiring afterward but never repeated the full-scale test. ([source](https://llis.nasa.gov/lesson/938))

### `SPACE-168` — verification_method_substitution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER replace a planned physical-stimulus test (such as centrifuge acceleration) with a unit test without verifying that the substitute tests physical polarity.
- **WHEN:** Tailoring verification matrices under cost-capped schedules where component-level continuity checks are substituted for environmental stimulus tests.
- **WHY:** An electrical unit test verifies only circuit continuity and switch actuation under bench stimulus, not the physical sign of the inertial sensing vector; when engineering drawings invert the sensor footprint, drawing inspections certify that hardware matches the wrong drawing while continuity passes.
- **PROOF:** NASA Genesis Mishap Investigation Board Report (pp. 23-30, Root Cause 1.1 & 4.1, Sept 8, 2004 crash at 193 mph / 311 kph): a planned centrifuge test for the SRC-AU G-switches was deleted and summarized in two review slides as "SRC AU 3-g test approach validated; moved to unit test; separate test not required," but the unit test verified only continuity while relay-card drawings inverted the G-switches 180 degrees. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-169` — heritage_hardware_adaptation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER waive end-to-end functional polarity verification on heritage avionics whenever PCB layouts, mounting orientations, or subassemblies are modified.
- **WHEN:** Adapting flight-proven avionics from a prior mission onto a new spacecraft sample return capsule with redesigned relay cards.
- **WHY:** Heritage status creates misplaced confidence that suppresses independent drawing reviews and Red Team scrutiny; changing board geometry or mounting frames can silently flip an asymmetric inertial sensor 180 degrees relative to the deceleration vector while preserving identical part numbers and schematics.
- **PROOF:** NASA Genesis MIB Report (Sec. 4.1 & 5.1, Root Cause 4.1, pp. 24-30): Genesis adapted Stardust SRC-AU avionics, but LMSS modified the relay-card layout and inverted both redundant A-side and B-side G-switches 180 degrees; technicians built the boards exactly to the flawed drawings, preventing the entry sequence timer from ever closing during atmospheric braking. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-170` — systems_engineering_alignment_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restrict Pointing and Alignment control documents to optical instruments while excluding internal directional sensors such as mechanical G-switches.
- **WHEN:** Defining spacecraft-level alignment sign conventions, closeout photo checklists, and end-to-end EDL systems engineering verification.
- **WHY:** Sensors omitted from the master alignment/phasing control document fall outside the formal polarity audit chain during CDR and closeout inspection—allowing a 180-degree mechanical mounting inversion inside a sealed avionics box to pass assembly closeout photos without any alignment sign check.
- **PROOF:** NASA Genesis MIB Report (Sec. 5.1, Root Cause 5.1 & Contributing Factor 2.1, pp. 29-30): Genesis's G-switch sensors were not identified as having a critical alignment in the Pointing and Alignment Document (Phasing Plan), and no Systems Engineer was assigned to the end-to-end EDL function, leaving the inverted relay-card switches unflagged through closeout. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-175` — risk_governance_waivers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant a single-point-failure waiver outside formal configuration-control boards while leaving redundant criticality labels intact in working trackers.
- **WHEN:** Reclassifying a subsystem from redundant to single-point-failure critical under active flight schedules
- **WHY:** Informal waivers paired with stale redundancy labels let decision-makers mentally credit backup hardware that ceases to function under operating loads, permitting launches under an illusory fail-safe posture.
- **PROOF:** Rogers Commission Report Vol. 1 Ch. 6 (1986): Marshall reclassified the SRB field joint from Criticality 1R to Criticality 1 on Dec. 17, 1982, yet NASA Levels I/II signed a waiver on Mar. 28, 1983 outside the Program Requirements Control Board six days before STS-6 while tracking docs kept 1R and managers (Lunney, Mulloy) assumed secondary sealing. ([source](https://www.nasa.gov/history/rogersrep/v1ch6.htm))

### `SPACE-179` — heritage_hardware_reuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse heritage seal materials qualified for short-duration flights on multi-month orbital vehicles without assembled-level permeation testing.
- **WHEN:** Adapting legacy propulsion flanges or softgoods to multi-month human spaceflight duty and ground-wetting timelines
- **WHY:** Seals chemically incompatible with hypergolic oxidizers survive 20-minute flights intact, yet multi-year ground propellant wetting and orbital heat allow vapor permeation and seal degradation across shared manifolds.
- **PROOF:** NASA Starliner CFT Investigation Report (Feb. 5, 2026, pp. 3, 85–88): Seven of eight Starliner Service Module helium manifolds leaked during the June 2024 mission because NTO permeated incompatible O-rings designed originally for ~20-minute missions, while NASA lacked CDR insight into seal material selection and no assembled-level permeation test was required. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-180` — contractor_oversight_insight (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign commercial service contracts that exclude real-time subcontractor support and block customer access to vendor component models.
- **WHEN:** Structuring prime-subcontractor agreements for safety-critical commercial spacecraft subsystems
- **WHY:** Proprietary firewalls restrict prime engineers to interface knowledge and bar the customer from validating vendor physics models, paralyzing joint anomaly troubleshooting when a component fails in orbit.
- **PROOF:** NASA Starliner CFT Investigation Report (Feb. 5, 2026, pp. 59, 112–113, 130–131): Aerojet-Rocketdyne's doghouse thermal model was withheld from NASA accreditation under contract terms, and Boeing's subcontractor contracts omitted real-time CFT mission support, delaying SM RCS anomaly diagnosis after 5 thrusters triggered fail-off FDIR. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-181` — fault_tolerance_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT defer ground qualification gaps to uncrewed flight tests unless telemetry sampling rates and storage are verified to capture transient physics.
- **WHEN:** Substituting orbital demonstration flights for expensive integrated ground qualification campaigns
- **WHY:** Aliased, low-rate flight telemetry fails to resolve sub-100 ms thruster pulses and thermal soakback spikes, letting teams declare test objectives satisfied while misdiagnosing incipient hardware failure modes.
- **PROOF:** NASA Starliner CFT Investigation Report (Feb. 5, 2026, pp. 3, 102–104): NASA and Boeing deferred SM RCS duty-cycle qualification gaps (PCB-19-383) to OFT-1 and OFT-2, yet chamber pressure sample rates missed <100 ms RCS pulses, causing misdiagnosis before CFT lost 5 of 28 SM RCS thrusters and temporary 6DOF control. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-182` — anomaly_tracking_closure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT close recurring flight anomalies as 'Unexplained' with use-as-is rationale simply because the expendable module was jettisoned before inspection.
- **WHEN:** Dispositioning in-flight anomalies on non-recoverable spacecraft service modules or upper stages prior to crewed flight
- **WHY:** Attributing uninspected leaks or thermal spikes to speculative debris without reproducing the failure on ground hardware leaves systemic valve and seal defects intact to strike the crewed mission.
- **PROOF:** NASA Starliner CFT Investigation Report (Feb. 5, 2026, pp. 62, 88, 108): After OFT-2 (2022) exhibited helium leaks and valve over-temperature exceedances on the jettisoned Service Module, NASA/Boeing closed them as Unexplained Anomalies (PCB-23-053) without ground hot-fire recreation, and both recurred on June 2024 CFT. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-183` — fault_tolerance_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT close safety-critical fault-tolerance hazard controls by citing an entire design review presentation instead of pinned schematic and Monte Carlo cases.
- **WHEN:** Auditing hazard-report closure evidence across coupled guidance, propulsion, and pressurant subsystems
- **WHY:** Domain reviewers checking a monolithic review deck verify only their own discipline's metrics and miss common-cause plumbing vulnerabilities across adjacent subsystems, hiding zero-fault-tolerance flaws until pad checkout.
- **PROOF:** NASA Starliner CFT Investigation Report (Feb. 5, 2026, pp. 3, 94–100): Starliner lacked required two-fault tolerance for deorbit from 2014–2024 because Hazard Report CCTS-16.01 closed Cause 9 Control 1 against an entire GN&C CDR deck lacking helium manifold failure cases, even after Boeing flight controllers emailed warnings in 2016, 2017, and 2021. ([source](https://www.nasa.gov/wp-content/uploads/2026/02/nasa-report-with-redactions-021926.pdf?emrc=76e561))

### `SPACE-186` — propulsion_thermal_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute bang-bang PWM thruster pulsing for proportional throttling or leave secondary parallel propellant tanks unheated and unsensored
- **WHEN:** When designing multi-tank descent propulsion with long compliant feed lines exposed to cryogenic deep-space cruise temperatures
- **WHY:** High-frequency PWM valve cycling (+/-10 ms) drives water-hammer waves that excite feed-line resonances and dislodge particulate debris, while an unheated, uninstrumented second tank can locally freeze or slush hydrazine across outlet screens, causing asymmetric drain and fatal center-of-mass shift.
- **PROOF:** Mars Polar Lander (Dec 3, 1999, NASA/JPL): JPL SRB Sections 5.2.1.3 & 6.2.3 found 12 pulse-modulated 60-lbf engines (+/-10 ms PWM) risked water-hammer resonance in compliant 321 stainless feed lines while the second hydrazine tank lacked heaters/sensors as Tank 1 outlet lines cooled from 13 C to 4.6 C near -20 C bosses. ([source](https://science.nasa.gov/mission/mars-polar-lander-deep-space-2/))

### `SPACE-187` — entry_descent_landing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reject valid Doppler radar returns in favor of un-updated pre-entry velocity propagation, nor close fault-tree risks via verbal software descriptions
- **WHEN:** When landing radar locks onto sloped terrain during terminal descent and cross-checks against pre-entry Kalman-propagated velocity estimates
- **WHY:** Martian slopes introduce ~0.2 m/s horizontal velocity error per degree; flawed miscompare thresholds can discard real radar data and leave the lander descending on stale pre-entry inertia, while closing fault-tree branches on verbal descriptions instead of code/HIL inspection hides active flight defects days before entry.
- **PROOF:** Mars Polar Lander (Dec 3, 1999, NASA/JPL & LMA): JPL SRB Sections 1.2.2 & 6.2.3 documented a 0.2 m/s-per-degree terrain-slope radar bias plus a miscompare-rejection flaw, and revealed the MSST closed the premature touchdown-trigger fault-tree item on Dec 1, 1999 (IOM 3130-CWW-001) based on inaccurate LMA verbal assurances. ([source](https://science.nasa.gov/mission/mars-polar-lander-deep-space-2/))

### `SPACE-188` — spacecraft_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER seal secondary planetary probes inside aeroshells without external electrical test access or delete powered shock and low-pressure RF tests
- **WHEN:** When encapsulating autonomous piggyback probes months prior to launch for high-g planetary impact and thin-atmosphere RF transmission
- **WHY:** Removing umbilical test access blinds teams to functional failures across thermal-vac, vibration, and 11-month cruise; without powered 30,000-60,000 g qualification and 6-torr CO2 RF ionization testing, structural battery/oscillator failure or antenna corona blackout becomes untraceable post-separation.
- **PROOF:** Deep Space 2 microprobes (Dec 3, 1999, NASA/JPL): JPL SRB Sections 3.3.2 & 3.4.2 found both probes sealed inside aeroshells with zero electrical test access post-integration, powered 60,000 g/30,000 g impact tests deleted in June 1998, and antennas never tested in a 6-torr CO2 Mars atmosphere. ([source](https://science.nasa.gov/mission/mars-polar-lander-deep-space-2/))

### `SPACE-190` — spacecraft_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT approve replacing a physical directional stimulus test (centrifuge/shake) with a "unit test" without auditing whether the replacement tests vector polarity
- **WHEN:** When cost-capped schedules replace dynamic system-level qualification tests with board-level acceptance tests summarized in milestone slide bullets
- **WHY:** An electrical continuity unit test confirms switch wiring is intact while remaining completely blind to 180-degree mechanical orientation errors; cryptic review bullets hide the loss of physical vector-polarity verification behind apparent verification closure.
- **PROOF:** Genesis SRC (Sept 8, 2004, NASA/JPL/LMSS): Genesis MIB Root Cause 1.1 & 2.3 documented that deleting the 3-g centrifuge test was surfaced only as a cryptic slide bullet ("SRC AU 3-g test approach validated; moved to unit test; separate test not required"), while the unit test checked electrical continuity only. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-191` — spacecraft_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude non-optical orientation-sensitive sensors from Phasing and Alignment Verification Plans, nor rely on high-speed chart CDRs and unclosed Red Team handoffs
- **WHEN:** When drafting spacecraft Alignment Criteria Documents or running compressed Red Team and Critical Design Reviews on entry capsules
- **WHY:** Alignment plans typically cover star trackers and sun sensors while omitting G-switches treated as passive electronics; paired with 148-slide 4-hour CDRs, 3-day Red Teams, and non-binding Focus Group handoffs, inverted pyrotechnic initiation sensors pass every formal review unchallenged.
- **PROOF:** Genesis SRC (Sept 8, 2004, NASA/JPL/LMSS): Genesis MIB Root Causes 3.2-3.4 & 5.1 found the Pointing and Alignment Document excluded G-switches, the SRC-AU CDR was a 4-hour/148-page chart review, the June 2000 Red Team had only 3 days, and an Oct 2000 EDL action item was never closed. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-192` — heritage_hardware_reuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER verify heritage avionics sensor polarity via visual drawing comparison alone while bypassing formal mechanical-discipline change control
- **WHEN:** When adapting heritage Stardust-class electronics assemblies into a new capsule chassis with different mounting orientation or verification ownership
- **WHY:** Visual similarity checks across CAD assembly sheets fail to catch rotated chassis-to-box mounting coordinates and omit independent multi-discipline verification; bypassing formal change control permanently locks the inverted footprint into both redundant Avionics Units (AU A and AU B).
- **PROOF:** Genesis SRC (Sept 8, 2004, NASA/JPL/LMSS): Genesis MIB Root Causes 2.3, 2.4 & 4.1 found an electrical engineer bypassed Level 3 Change Control (no CR or Technical Memorandum) and "verified" G-switch orientation solely by visually comparing drawings to Stardust heritage without mechanical review. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/149414main_genesis_mib.pdf))

### `SPACE-193` — entry_descent_landing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit transonic/supersonic parachute wake-oscillation spikes (>=Mach 1.4-2.0) and actual IMU persistence timing from EDL Hardware-in-the-Loop fault injection
- **WHEN:** When qualifying planetary entry GNC software using Monte Carlo models and subsonic drop tests for supersonic parachute deployment
- **WHY:** Non-linear, non-stationary parachute wake oscillations escalate severely between Mach 1.4 and Mach 2.0; if acceptance testing never characterizes actual IMU saturation persistence or injects prolonged multi-axis rate-saturation spikes into radar-coupled GNC loops, the negative-altitude shutdown trap escapes pre-flight verification.
- **PROOF:** ExoMars Schiaparelli EDM (Oct 19, 2016, ESA): ESA Inquiry Board (May 2017) noted non-linear parachute forces escalate sharply above Mach 1.4 (Schiaparelli deployed at Mach 2.05 from 12 km at 1730 km/h), while cancelled subsonic drop tests and untested IMU persistence masked the >1 s saturation cascade. ([source](https://exploration.esa.int/web/mars/-/58590-schiaparelli-landing-investigation-makes-progress))

### `SPACE-204` — inertial_sensor_integration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design flight-critical angular-rate sensor harnesses and mounting plates so sensors forced 180° upside down past alignment pins still mate cleanly with color-coded cables
- **WHEN:** When inertial rate sensors rely on alignment pins alone while electrical connectors are symmetric and mounting plates lack mated directional reference markings
- **WHY:** Forcing a sensor 180° inverted past alignment pins with non-standard tools leaves no electrical mismatch or open circuit; inverted angular-rate polarity drives violent divergent flight-control swings seconds after liftoff.
- **PROOF:** Proton-M / GLONASS-M crash (July 2, 2013, Baikonur Pad 24, Roscosmos Deputy Head Alexander Lopatin inquiry): Khrunichev technicians forced 3 of 6 first-stage DUS angular velocity sensors 180° upside down past alignment pins (leaving plate damage confirmed by State Commission tests); color-coded cables mated identically and the mounting plate lacked a matching upward arrow, destroying 3 GLONASS-M satellites 17 seconds post-liftoff. ([source](https://www.spacesafetymagazine.com/space-disasters/rocket-failure/roscosmos-official-proton-downed-due-upside-sensors/))

### `SPACE-211` — flight_software_numerics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disable overflow or range-exception guards on conversions of externally coupled physical variables in order to meet an arbitrary CPU utilization ceiling
- **WHEN:** When legacy inertial software is reused on a higher-acceleration launch vehicle while keeping an 80% processor-load budget cap on data-conversion paths
- **WHY:** Variables coupled to external vehicle physics such as horizontal velocity scale with the new trajectory rather than legacy limits; unguarded float-to-integer truncation throws a fatal runtime exception as soon as the physical envelope exceeds legacy bounds.
- **PROOF:** ESA/CNES Ariane 5 Flight 501 (June 4, 1996, Inquiry Board / INRIA RR-3079): To meet an 80% maximum SRI processor workload target, Ada conversion of Horizontal Bias (BH) from 64-bit float to 16-bit signed integer ([-2^15, +2^15]) ran unprotected; Ariane 5's steeper, faster trajectory overflowed BH, raising an unhandled Operand Error and causing loss of the launcher (~1.9B FF / $0.37B) 39 seconds after liftoff. ([source](https://www-roc.inria.fr/novaltis/research_reports/RR-3079.pdf))

### `SPACE-213` — thrust_vector_actuation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on electrical continuity checks or split-stage acceptance tests that fail to verify physical nozzle-deflection polarity against guidance commands on upper-stage TVC actuators
- **WHEN:** When integrating dual-lane electromechanical Thrust Vector Control (TVC) actuators on an upper stage following ambiguous wiring procedures
- **WHY:** Inverted control-lane connections pass intermediate electrical checks whenever acceptance tests omit end-to-end physical gimbal polarity verification against closed-loop guidance signs, turning stage ignition into positive-feedback tumble.
- **PROOF:** ESA/Arianespace Vega Flight VV17 failure (Nov 17, 2020, Independent Enquiry Commission): Misleading integration procedures caused inverted routing of control lanes to the 4th-stage AVUM electromechanical TVC actuators; inconsistencies between requirements and prescribed controls let the inversion pass all acceptance tests until AVUM ignition 8 minutes after liftoff lost SEOSAT-Ingenio and TARANIS. ([source](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/seosat-ingenio/loss-of-vega-flight-vv17-independent-enquiry-commission-announces-conclusions))

### `SPACE-214` — flight_test_envelope_interlocks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on pilot checklist timing to guard a flight-critical aerodynamic surface lock across a regime where actuators cannot hold the surface
- **WHEN:** When designing deployable reentry or drag-brake locks whose actuators cannot resist transonic aerodynamic opening moments
- **WHY:** Under high boost vibration and time pressure, a crew can unlock early; once disengaged in the transonic regime, upward tail-lift opening moments immediately overpower the retraction actuators, pivoting the surface uncommanded and fracturing primary hinges in shear overload.
- **PROOF:** NTSB AAR-15/02 (2015) on Scaled Composites SpaceShipTwo N339SS (Oct 31, 2014): copilot unlocked the feather at 0.82 Mach (9.8 s post-release) instead of 1.4 Mach; 1.1–1.7 s after lock release, transonic opening moments overcame pneumatic actuators and broke the vehicle apart at ~13 s post-release, killing one pilot. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1502.pdf))

### `SPACE-215` — envelope_expansion_discipline (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT clear subsequent envelope-expansion flights after an uncommanded surface deflection without quantifying actuator torque margin against aerodynamic loads
- **WHEN:** When telemetry from an earlier test flight shows any brief, self-arresting uncommanded control-surface motion near a Mach or dynamic-pressure boundary
- **WHY:** Even a sub-second twitch proves aerodynamic opening moments already exceeded 100% of actuator holding capability in that regime; a slight trajectory or dynamic-pressure shift on the next flight converts that transient excursion into runaway structural failure.
- **PROOF:** NTSB AAR-15/02 (2015) found that on SpaceShipTwo flight PF02, decelerating through the transonic region at lower-than-nominal altitude while unlocked produced a 0.8-degree uncommanded feather motion for under 1 second—a precursor left unaddressed before the fatal Oct 31, 2014 PF04 breakup. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1502.pdf))

### `SPACE-216` — certification_hazard_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue or accept regulatory waivers for human-error hazard analysis based on unverified assumptions of simulator training and checklist compliance
- **WHEN:** When certifying crewed experimental space vehicles under 14 CFR 437.55 or equivalent single-point human-error rules
- **WHY:** Simulators rehearse muscle memory in benign 1-g acoustics and vibration; under real boost G-loads (2.4–2.5 Nx), buffet, and 13-to-14-second callout windows, experienced test pilots still make single-action timing errors that defeat procedural-only mitigations.
- **PROOF:** NTSB AAR-15/02 (2015) found FAA/AST issued three waivers (July 2013, May 2014, Oct 2014) exempting Scaled Composites from 14 CFR 437.55(a) human-error and software hazard analysis without verifying whether simulator training actually prevented a catastrophic single-error feather unlock. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1502.pdf))

### `SPACE-121` — cryogenic_turbopump_fod_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT clean propellant plumbing with plastic scouring pads without a high-temperature bake-out before turbopump integration.
- **WHEN:** When preparing internal feed lines upstream of tight-clearance expander-cycle turbopumps like the RL10.
- **WHY:** Tiny plastic fragments shed from scouring pads lodge in the tight gap between turbine blades and the pipe wall, creating frictional drag that slows or completely arrests slow-starting waste-heat-driven hydrogen turbopumps.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') detailing Centaur RL10 factory teardowns that found scouring-pad plastic fragments in engine plumbing. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-146` — vacuum_tribology_mechanisms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT qualify molybdenum disulfide (MoS2) dry-lubricated, preloaded titanium mechanisms via ambient-air testing or un-vibrated vacuum deployments.
- **WHEN:** Selecting solid-film lubricants, contact materials, and ground-test profiles for one-shot deep-space deployment mechanisms.
- **WHY:** MoS2 degrades rapidly under humid air actuation while surface oxides and moisture artificially lower titanium friction during ground tests; once in hard vacuum after launch vibration and long-duration preload, bare metal asperities undergo atomic adhesion, galling, or cold welding that stalls deployment drive torque.
- **PROOF:** NASA JPL LLIS Entry 492 (Galileo High Gain Antenna failure, April 1991, JPL D-9932): Preload, vibration testing, four cross-country trips, and upper-stage ignition stripped MoS2 dry lube from V-groove Inconel/titanium pins; ambient ground oxides/contaminants masked the friction, and un-vibrated vacuum tests missed pin walkout, causing vacuum galling/cold welding that jammed the HGA. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=492))

### `SPACE-147` — pyroshock_qualification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute random-vibration qualification for powered-on pyroshock testing, nor trust Shock Response Spectra (SRS) from near-field (< 15 cm) accelerometers without saturation screening.
- **WHEN:** Qualifying avionics, relays, crystal oscillators, and optics mounted near separation clamps, explosive bolts, or line charges.
- **WHY:** Random vibration lacks the 10 kHz–1 MHz energy that excites micro-component internal resonances, while unpowered shock tests completely miss momentary relay chatter/logic upsets; simultaneously, nonlinear accelerometer clipping corrupts SRS input profiles across all frequency bands.
- **PROOF:** NASA JPL LLIS Entry 780 (TM 4322A PT-TE-1408A): Pyroshock spans 300 g–300,000 g and 100 Hz–1 MHz over 10 µs–20 ms, shattering crystals/ceramics/solder joints and causing transient relay chatter that self-recovers unless powered-on; near-field (< 6 in / 15 cm) or mid-field (< 2 ft / 60 cm) accelerometers hard-bottom or resonance-saturate, invalidating the entire SRS. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=780))

### `SPACE-153` — inertial_sensor_lifecycle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT monitor ring-laser-gyro (RLG) IMU Laser Intensity Monitor (LIM) telemetry without temperature detrending, nor run MIMUs continuously during benign cruise when all-stellar attitude estimation suffices.
- **WHEN:** Operating ring-laser-gyro (RLG) IMUs on multi-year Earth, lunar, or deep-space missions and forecasting end-of-life (EOL).
- **WHY:** Thermal variations mask early neon-depletion laser power decay in raw LIM telemetry until sudden lasing cessation, while continuous powered operation during quiescent cruise wastes finite RLG operating hours needed for critical orbital maneuvers.
- **PROOF:** NASA NESC 2022 Technical Update (NASA/TM-20220012239, 12-mission MIMU study): Neon-depletion EOL in Honeywell MIMU RLGs is temperature- and run-time-dependent, halts completely when powered off for months, and is heralded by the derivative of smoothed temperature-detrended LIM rather than raw LIM thresholds; missions preserved life via stellar-only/gyroless modes. ([source](https://www.nasa.gov/wp-content/uploads/2023/06/techup-2022-web-031523-2page-1.pdf))

### `SPACE-159` — spacecraft_reaction_wheels (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat temporary torque recovery after rest or heat-soak as bearing health once viscous drag vanishes
- **WHEN:** When triaging anomalous Coulombic friction spikes or 1.4-2.4 kHz acoustic signatures in flight reaction wheels
- **WHY:** During lubricant starvation, speed-proportional viscous torque drops while speed-independent Coulombic torque climbs, marking the transition to dry-cage instability. Unpowered resting or thermal soaking only redistributes trace residual oil briefly; resuming biased rotation triggers violent cage instability and irreversible cage fracture within hours.
- **PROOF:** Dube et al. (NASA LaRC / NESC 2020) observed viscous torque collapsing to zero on Motor 40 prior to dry-cage instability (12-20 dB acoustic spikes at 1400-2400 Hz); 37-day rests plus 30-day 60 C heat soaks on failed motors 33, 36, and 29 yielded only 45 h, 7 h, and 260,000 revs before probable cage fracture/re-failure. ([source](https://www.esmats.eu/amspapers/pastpapers/pdfs/2020/dube.pdf))

### `SPACE-194` — aerospace_gse_operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pause or abort a shared Mechanical Ground Support Equipment (MGSE) reconfiguration mid-task without immediately installing a configuration-incomplete Red Tag
- **WHEN:** When multiple spacecraft programs share staging bays, Turnover Carts (TOCs), or adapter plates and interrupt hardware conversions due to parallel equipment holds
- **WHY:** An unbolted adapter ring sitting flush on a Turn-Over Cart looks structurally seated; when a separate crew clears the original air-jack Red Tag days later (Sept 4-5) without knowing bolts were pulled during an aborted swap, mating and tilting the satellite drops it onto the cleanroom floor.
- **PROOF:** NOAA-N Prime (Sept 6, 2003, NASA/LMSS Sunnyvale): NASA MIB Section 5.4.2 & Finding L-5 traced the 24 missing Turn-Over Cart (TOC) adapter-plate bolts to a DMSP crew who removed them on Aug 27, 2003, aborted upon noticing an air-jack Red Tag, and left zero incomplete-configuration tag or log. ([source](https://www.nasa.gov/wp-content/uploads/2015/01/65776main_noaa_np_mishap.pdf?emrc=8ee322))

### `SPACE-200` — manufacturing_quality_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cure exterior thermal-protection synthetic resins in a high-temperature autoclave with parachute compartment lids unmounted or unmasked
- **WHEN:** When production schedules push a spacecraft descent module into high-temperature resin polymerization before parachute bay covers are delivered
- **WHY:** Synthetic thermal-protection resins migrate and polymerize inside uncovered parachute containers, turning smooth walls grainy, bumpy, and sticky so drogue chutes cannot pull out tightly packed canopies.
- **PROOF:** Soyuz 1 (1967, TsKBEM Podlipki plant, Boris Chertok investigation): Descent Modules No. 4 and No. 5 (Soyuz-1 and Soyuz-2) were baked in the autoclave without parachute covers, polymerizing sticky resin onto the container interior walls. ([source](https://www.thespacereview.com/article/3229/2))

## Tier A — Empirical Failure Modes & Postmortems (39)

### `SPACE-079` — orbital_debris_policy_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER model LEO debris evolution or 25-year PMD policies assuming static launch allocations without endogenous orbital-shell substitution.
- **WHEN:** When projecting multi-shell LEO debris populations under fragmentation shocks, falling launch costs, or new disposal mandates.
- **WHY:** Commercial, civil government, and defense operators reallocate new launches across orbital shells as relative shell characteristics, launch prices, and peer congestion shift, inducing materially different debris distributions than models without behavioral substitution channels.
- **PROOF:** An integrated debris environment assessment model (arXiv:2205.05205v1), combining 2007-2020 launch and environment data with a Particle-in-a-Box model and two-stage budgeting shell-choice model ([source](http://arxiv.org/abs/2205.05205v1))

### `SPACE-080` — constellation_astronomical_interference (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on geographically remote observatory sites or LEO space-telescope placement to escape satellite constellation optical and radio interference.
- **WHEN:** When siting optical or radio astronomy facilities, planetary defense surveys, or space-based telescopes operating in low Earth orbit.
- **WHY:** LEO constellations have global coverage that leaves no location on Earth uncontaminated, reflecting sunlight onto optical instruments and radiating into radio observatory bands across both ground-based facilities and LEO-hosted space telescopes.
- **PROOF:** Call to Protect the Dark and Quiet Sky from Harmful Interference by Satellite Constellations (arXiv:2412.08244v2) ([source](http://arxiv.org/abs/2412.08244v2))

### `SPACE-083` — orbital_debris_economics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume internalizing external collision costs via launch fees or slot pricing alone prevents runaway Kessler syndrome in Earth orbit.
- **WHEN:** When designing market-based orbital congestion pricing or regulatory internalization mechanisms under endogenous satellite launch incentives.
- **WHY:** Dynamic physico-economic modeling demonstrates that even when operators internalize the marginal collision risk each launch imposes on all other satellites, autocatalytic debris generation can still drive the orbital environment into runaway Kessler collapse.
- **PROOF:** The Economics of Orbit Use: Open Access, External Costs, and Runaway Debris Growth (arXiv:2202.07442v2) ([source](http://arxiv.org/abs/2202.07442v2))

### `SPACE-085` — orbital_collision_risk_features (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER prioritize radar cross-section size or instantaneous orbital velocity over apogee and orbital period when triaging systemic Kessler risk.
- **WHEN:** When analyzing Space-Track Two-Line Element (TLE) catalogs and historical collision records to rank orbital debris threats by altitude regime.
- **WHY:** Correlation mining of 2004-2023 Space-Track TLE and collision data shows apogee and orbital period correlate most strongly with Kessler risk due to high-orbit navigational constraints, whereas velocity and RCS size show negligible direct correlation with collision incidence.
- **PROOF:** Chain Reactions in Space: Analyzing the Impact of Satellite Collisions and Debris Accumulation (arXiv:2512.22429v1) ([source](http://arxiv.org/abs/2512.22429v1))

### `SPACE-091` — space_debris_radar_waveforms (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT deploy nested Barker-coded pulsed waveforms instead of amplitude-modulated chirps for orbital space debris radar detection with digital matched filtering.
- **WHEN:** When operating a pulsed space-debris tracking radar (e.g., 10 ns amplitude-modulated pulse synthesis) against high-velocity orbital targets producing strong Doppler shifts and requiring fine range separation.
- **WHY:** Under digital matched filtering, nested Barker codes exhibit worse Doppler-shift resilience, coarser range resolution, and a higher peak-to-sidelobe ratio than amplitude-modulated chirps, causing Doppler-induced correlation loss and high range sidelobes that degrade or mask weak debris returns.
- **PROOF:** Design of pulsed waveforms for space debris detection with ATLAS (arXiv:2107.02311v1): experimental receiver tests and simulations at 10 ns pulse resolution confirmed amplitude-modulated chirps outperform nested Barker codes in Doppler resilience, range resolution, and peak-to-sidelobe ratio. ([source](http://arxiv.org/abs/2107.02311v1))

### `SPACE-166` — edl_sensor_state_machine (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER sample or latch binary touchdown-switch states prior to terminal-descent arming altitude without clearing pre-arming buffers and debouncing transients.
- **WHEN:** Designing entry-descent-landing (EDL) software that transitions from pyrotechnic leg deployment on parachute to powered terminal descent.
- **WHY:** Pyrotechnic leg unfolding induces mechanical shock and contact bounce in Hall-effect touchdown switches; if software reads un-cleared pre-arming registers or lacks transient immunity when touchdown logic activates at terminal radar cutoff (~40 m), it interprets the stale deployment spike as ground contact and shuts down descent engines midair.
- **PROOF:** NASA Mars Program Independent Assessment Team (Young Report, March 28, 2000, on the Dec 3, 1999 loss of the $165M Mars Polar Lander): Hall-effect leg-deployment transients on parachute were most likely latched as a false touchdown signal, shutting off descent engines ~40 m above Mars for a ~22 m/s (50 mph) impact. ([source](https://astronautix.com/mars-polar-lander-false-touchdown/))

### `SPACE-055` — ground_transport_tribology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT transport lubricated deployable spacecraft mechanisms across long distances by road without re-verifying or re-applying dry lubricants prior to launch.
- **WHEN:** When precision deployable antennas or articulated mechanisms undergo cross-country truck shipment to a launch site, particularly across repeated round-trips caused by launch delays.
- **WHY:** Sustained road vibration during cross-country trucking wears away or displaces lubricant on stowed deployment joints and actuators; once in space, unlubricated friction causes the mechanism to bind and fail to unfurl, permanently degrading high-rate communications.
- **PROOF:** NASA JPL Galileo High-Gain Antenna (HGA) deployment failure following 1985-1989 cross-country truck shipments between JPL and Kennedy Space Center after the Challenger delay ([source](https://space.stackexchange.com/questions/44058/have-any-satellites-been-lost-or-damaged-on-their-way-to-the-launch-site-ground))

### `SPACE-089` — cmos_interconnect_radiation_hardening (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute tungsten (W) for copper (Cu) in CMOS local interconnects when assuming neutrons below 4 MeV are below the SEU threshold.
- **WHEN:** When designing or qualifying CMOS semiconductor memory exposed to 1-14 MeV neutron radiation environments in aerospace electronics.
- **WHY:** Geant4 rectangular parallelepiped simulations show that tungsten local metallization reacts with neutrons below 4 MeV to generate secondary alpha particles that trigger SEUs, whereas copper structures do not exhibit this sub-4 MeV secondary-alpha upset mechanism.
- **PROOF:** The effect of heavy metal in CMOS on neutron induced single event upset simulated with Geant4 (arXiv:1505.00852v1) ([source](http://arxiv.org/abs/1505.00852v1))

### `SPACE-202` — verification_and_testing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept unpressurized atmospheric drop tests or hull-compromised precursor flights as qualification for a pressurized-cabin parachute bay
- **WHEN:** When qualifying a spacecraft parachute container via drop-test articles or uncrewed precursor vehicles whose cabin-pressure integrity differs from crewed flight
- **WHY:** Open test rigs or hull-breached precursors equalize pressure across the container shell, completely masking elastic wall compression and extraction friction that only manifest under a full 1-atm cabin pressure differential.
- **PROOF:** Soyuz 1 (1967, Utkin State Commission): At least four drop tests passed without jamming, and three precursor flights hid the flaw because one exploded before reentry, one never lifted off, and one had a bottom hull hole equalizing pressure. ([source](https://www.thespacereview.com/article/3229/2))

### `SPACE-062` — spacecraft_attitude_jitter (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT spin up or brake internal spacecraft mechanical recorders during precision optical imaging in zero-gravity without synchronized thruster counter-torques.
- **WHEN:** During low-light planetary flyby imaging on three-axis-stabilized deep-space probes equipped with internal start-stop Digital Tape Recorders (DTR).
- **WHY:** In a zero-gravity environment, angular-momentum changes from starting and stopping tape-recorder reels couple directly into the spacecraft bus, adding rotational jitter onto the attitude control system's natural limit-cycle motion and smearing long-exposure frames unless flight software fires offsetting thruster pulses.
- **PROOF:** Voyager Neptune Travel Guide (PDF p. 140) and 1973 NASA frame-imaging report documenting flight-software thruster counter-firings for DTR start/stop smear compensation at Uranus and Neptune ([source](https://space.stackexchange.com/questions/10223/did-the-designers-of-voyager-neglect-the-angular-momentum-of-the-tape-recorders))

### `SPACE-081` — orbital_capacity_stability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER evaluate LEO orbital capacity solely from aggregate launch volume without computing shell-distribution equilibrium stability and perturbation bounds.
- **WHEN:** When assessing multi-shell LEO congestion across active satellites, derelict spacecraft, and debris near Kessler instability thresholds.
- **WHY:** In three-species source-sink dynamics (MOCAT-3), the launch-rate distribution across shells alters equilibrium stability and shrinks the maximum debris perturbation the orbit can absorb before transitioning into runaway Kessler syndrome.
- **PROOF:** A Dynamical Systems Analysis of the Effects of the Launch Rate Distribution on the Stability of a Source-Sink Orbital Debris Model (arXiv:2212.01000v1, MOCAT-3) ([source](http://arxiv.org/abs/2212.01000v1))

### `SPACE-086` — active_debris_removal_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER deploy non-robust nominal attitude controllers on CubeSat tugs docked to decommissioned satellites with flexible appendages.
- **WHEN:** When stabilizing and detumbling uncooperative derelict satellites using attached CubeSats equipped with staged ion electrospray engines.
- **WHY:** Coupling CubeSat actuators to an uncooperative target with multiple flexile appendages introduces severe dynamic inertia and structural uncertainty, requiring robust control synthesis such as mu-synthesis to maintain attitude stability.
- **PROOF:** Control of Decommissioned Satellites and Space Debris Using CubeSats with Ion Electrospray Engines (arXiv:2608.30215v1) ([source](http://arxiv.org/abs/2608.30215v1))

### `SPACE-087` — sub_catastrophic_debris_threshold (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat 1 cm-scale orbital debris as non-catastrophic to active spacecraft or spent upper stages during shielding and conjunction planning.
- **WHEN:** When evaluating orbital collision lethality, debris catalog completeness, and optical survey detection limits for satellites and upper stages.
- **WHY:** Even a small 1 cm hypervelocity debris particle carries sufficient kinetic energy to trigger catastrophic breakup of a parent spacecraft or upper stage into hundreds of newly trackable fragments.
- **PROOF:** Space Debris -- Optical Measurements (arXiv:2012.12549v1) ([source](http://arxiv.org/abs/2012.12549v1))

### `SPACE-090` — radiation_hardened_dnn_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely exclusively on software-level DNN robustness training to protect onboard neural inference from hardware single event upsets.
- **WHEN:** When deploying floating-point deep neural networks (such as ResNet) on safety- or security-sensitive processors exposed to SEU bit flips.
- **WHY:** Hardware SEU-induced parameter perturbations (SIPP) flip sensitive floating-point weight bits unevenly across network layers and depths, degrading ResNet accuracy by 28% unless targeted hardware/bit-level SRAM remedies (0.24-bit overhead per parameter, reducing loss to 0.27%) are applied.
- **PROOF:** When Single Event Upset Meets Deep Neural Networks: Observations, Explorations, and Remedies (arXiv:1909.04697v1) ([source](http://arxiv.org/abs/1909.04697v1))

### `SPACE-092` — laser_ranging_interferometry_radiation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat raw LEO inter-satellite Laser Ranging Interferometer (LRI) phase measurements as immune to radiation transients or omit template-based SEU subtraction before Earth mass-distribution recovery.
- **WHEN:** When processing near-infrared inter-satellite phase observables from a low-Earth-orbit Laser Ranging Processor (LRP) for precision gravity/mass-distribution missions like GRACE Follow-On.
- **WHY:** Radiation-induced Single Event Upsets (SEUs) inside the LRP phase measurement pipeline inject discrete phase disturbances into the ranging data (29 events observed over four years of GRACE-FO LRI operation); leaving them unmodeled corrupts inter-satellite distance variations unless LRP phase-processing dynamics are simulated and SEU parameters are fitted via templates and subtracted.
- **PROOF:** Disturbances from Single Event Upsets in the GRACE Follow-On Laser Ranging Interferometer (arXiv:2302.07681v1): 29 radiation-induced SEU phase disturbances identified and characterized over four years of GRACE-FO LRI operations using LRP simulation and template-based fitting. ([source](http://arxiv.org/abs/2302.07681v1))

### `SPACE-107` — orbital_payload_deployment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT deploy large batches of satellites (e.g., 26 Starlinks at ~1 m/s) in rapid succession once in a sustained orbit without increasing inter-deployment time intervals.
- **WHEN:** When ejecting multi-satellite dispenser stacks after reaching a sustained orbital altitude (e.g., ~275 km) rather than on a short suborbital arc.
- **WHY:** Unlike suborbital flights where payloads quickly re-enter the atmosphere, satellites released into sustained orbit remain in proximity long-term, causing severe orbital congestion unless spaced out in time and ejected retrograde (~1 m/s) to drop into a slightly lower, faster orbit.
- **PROOF:** Scott Manley, "Orbit Day - Starship Finally Takes A Big Leap", analyzing Starship's 26-satellite V3 Starlink PEZ-dispenser deployment at 275 km. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-128` — orbital_coelliptic_departure_staging (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT begin aggressive phasing or deorbit burns until the departing spacecraft is established in a lower co-elliptic orbit safely clear of the station.
- **WHEN:** After undocking from a forward station port and arcing over the top and back underneath the station.
- **WHY:** Aggressive burns executed prior to reaching a nested lower co-elliptic orbit (with perigee and apogee fixed below the station's) risk intersecting the station's path; the lower co-elliptic orbit naturally moves the capsule ahead until safe clearance is achieved.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') describing Dragon 2 converting into a lower co-elliptic orbit beneath the ISS before firing engines aggressively. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-149` — propellant_slosh_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT extrapolate spherical-tank slosh suppression hardware or hydrostatic level gauging into cylindrical launch/spacecraft tanks operating across depleted-ullage or microgravity phases.
- **WHEN:** Designing propellant management devices (PMDs), slosh baffles, and propellant mass gauging for cylindrical tanks.
- **WHY:** Cylindrical tank geometry alters slosh natural frequencies and fluid-wall adhesion compared to spherical tanks, while zero-g/low-g capillary forces pull liquid away from point-level sensors, causing both unmodeled attitude disturbances and severe propellant-remaining estimation errors.
- **PROOF:** NASA Ames / Flight Opportunities Propellant Management Report: Liquid propellant comprises ~90% of initial launch-vehicle mass, creating growing ullage space where engine vibration drives violent waves in cylindrical tanks (where spherical suppression methods fail) and unsettled microgravity liquid clings to walls, necessitating modal/active gauging (demonstrating 1% resolution). ([source](https://www.nasa.gov/centers-and-facilities/ames/keeping-spacecraft-on-course-with-propellant-management-technologies/))

### `SPACE-206` — attitude_determination_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume star trackers stay continuously locked throughout narrow-FOV payload visibility when tracker Earth-occultation avoidance cones exceed science telescope FOV
- **WHEN:** When star trackers are offset from the primary science boresight and carry ~20° Earth stray-light or occultation cone limits during low-Earth-elevation passes
- **WHY:** Trackers drop out before the payload target is occulted, handing control to uncalibrated gyroscopes whose per-observation drift-rate bias accumulates pointing errors that snap sharply upon tracker re-acquisition at egress.
- **PROOF:** JAXA Hitomi-MEMO-2016-001 Issue 2.1 (ISAS/JAXA, Sep 20, 2016): Hitomi's two STTs (tilted 5° from Z-axis) had ~20° Earth-occultation/stray-light cones, forcing IRU-only gyro control during low-elevation passes; uncalibrated gyro drift caused real attitude jumps up to 24.9–35.4 arcsec at STT egress in DET coordinates (e.g., G21.5-0.9 and RXJ1856.5-3754). ([source](https://heasarc.gsfc.nasa.gov/docs/hitomi/calib/caldb_doc/jaxa_hitomi_memo_2016-001_v21.pdf))

### `SPACE-207` — attitude_determination_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER reconstruct spacecraft attitude across star-tracker blackout intervals using a unidirectional backward-in-time Kalman filter without forward-backward smoothing
- **WHEN:** When ground attitude reconstruction integrates gyro rates across periodic orbital star-tracker occultation gaps
- **WHY:** Integrating backward in time from post-egress tracker lock concentrates maximum accumulated gyro-drift uncertainty right at the STT IN->OUT ingress boundary, injecting spurious attitude discontinuity jumps into sky coordinates.
- **PROOF:** JAXA Hitomi-MEMO-2016-001 Issue 2.1 (ISAS/JAXA, Sep 20, 2016): Hitomi's 1st pipeline (Jun–Aug 2016) used backward-only Kalman attitude estimation, introducing artificial SKY-coordinate jumps at STT ingress (Crab OBSID 100044010 degraded to 20.6 arcsec when STT unavailable); forward+backward weighted smoothing in the 2nd pipeline (Sep 2016) reduced this error to 9.1 arcsec. ([source](https://heasarc.gsfc.nasa.gov/docs/hitomi/calib/caldb_doc/jaxa_hitomi_memo_2016-001_v21.pdf))

### `SPACE-209` — powered_descent_gnc (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT pair coarse 20% thruster quantization and a fifth non-throttleable center engine with a narrow 500×500 m autonomous lunar landing dispersion target
- **WHEN:** When autonomous powered descent executes on pre-loaded state targets with sparse sensor updates and zero ground-in-the-loop override
- **WHY:** Coarse thrust steps and unthrottleable central-engine perturbations amplify trajectory dispersions beyond tight box boundaries while low-cadence velocity/altitude measurements delay corrective feedback past recovery margins.
- **PROOF:** ISRO Chandrayaan-2 Failure Analysis Committee (FAC) findings (2019, AstrotalkUK / Spacewatch.Global): FAC identified inadequate velocity/altitude/attitude update precision, coarse 20% throttling increments, and a 500×500 m box; Chandrayaan-3 removed the 5th non-throttleable engine, refined throttling to 10% steps, expanded the landing box to 2,400×4,000 m, and raised lander mass from 1,471 kg to 1,726 kg. ([source](https://astrotalkuk.org/tag/india/))

### `SPACE-052` — contingency_rescue_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mount an accelerated crew-rescue launch using a sister vehicle before isolating and mitigating the ascent-debris hazard that crippled the stranded vehicle.
- **WHEN:** When a crewed spacecraft suffers suspected critical thermal-protection damage during ascent and planners evaluate rushing a second launch vehicle from the pad for on-orbit retrieval.
- **WHY:** Launching a sister vehicle on an accelerated schedule with modified flight software leaves the underlying ascent-debris mechanism (such as External Tank foam shedding) unfixed, exposing the rescue crew to the exact same catastrophic damage mode while the original vehicle's damage extent remains unverified.
- **PROOF:** Columbia Accident Investigation Board (CAIB) Report Section 6.4 "Possibility of Rescue or Repair" and Appendix D-13 "STS-107 In-flight Options Assessment" (Atlantis rescue feasibility study) ([source](https://space.stackexchange.com/questions/10546/what-would-nasa-have-done-if-they-knew-columbia-was-catastrophically-damaged))

### `SPACE-053` — mishap_evidence_preservation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow Mission Control personnel to exit the control room or dispose of physical notes and trash during a loss-of-vehicle contingency before area security is enforced.
- **WHEN:** Immediately upon declaration of an in-flight spacecraft contingency or vehicle loss inside a mission operations center.
- **WHY:** Uncontrolled departures or routine housekeeping discard ephemeral console notes, printouts, and even trash alongside unarchived operational artifacts, permanently destroying forensic evidence needed by the mishap investigation board.
- **PROOF:** NASA Shuttle Flight Control Operations Handbook, Standard Operation Procedure 2.8 (JSC Contingency Plan, Table 2.8-2 Item 11 "Ensure area security", invoked during the 2003 STS-107 Columbia breakup) ([source](https://space.stackexchange.com/questions/38018/during-the-space-shuttle-columbia-disaster-of-2003-why-did-the-flight-director))

### `SPACE-056` — flight_test_instrumentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove onboard flight-test structural data recorders solely for mass savings when real-time downlink telemetry omits high-rate strain and thermal sensor channels.
- **WHEN:** During fleet transitions from early flight-test vehicles to routine operational supply missions where mass margins are tight.
- **WHY:** Operational telemetry downlinks lack the bandwidth to transmit hundreds of ascent and reentry strain gauges and temperature probes; removing the onboard recorder eliminates the sole source of forensic structural and thermal failure data if the vehicle is lost, even though a non-hardened recorder can still survive breakup.
- **PROOF:** Space Shuttle Columbia STS-107 MADS (Modular Auxiliary Data System) / OEX (Orbiter EXperiments) magnetic-tape recorder recovery, which was the sole orbiter recorder and slated for post-flight removal to save weight ([source](https://space.stackexchange.com/questions/30677/do-rockets-launch-vehicles-or-spacecraft-contain-a-black-box))

### `SPACE-060` — cryogenic_propellant_loading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute ad-hoc manual valve workarounds during cryogenic tanking without independent propellant-mass accounting prior to terminal countdown.
- **WHEN:** During External Tank liquid-oxygen (LOX) loading operations when ground operators bypass or troubleshoot a malfunctioning propellant-loading valve.
- **WHY:** Workaround valve lineups can silently back-flow or drain thousands of kilograms of oxidizer out of the flight tank without triggering an immediate abort; if subtle off-nominal telemetry indications are ignored late in terminal count, the vehicle can lift off too short on oxidizer to reach orbit, forcing an ascent abort.
- **PROOF:** STS-061C External Tank LOX loading incident (14,000 lbm / 6,350 kg of O2 inadvertently drained during a valve workaround, caught only after a T-30 s recycle to T-20 minutes) ([source](https://space.stackexchange.com/questions/61049/what-were-the-most-impactful-non-fatal-failures-on-sts-missions))

### `SPACE-061` — propulsion_pad_abort (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ignore sluggish fuel-valve actuation during staggered multi-engine ignition sequences on the pad, and do not assume engine-controller shutdown isolates propellant leaks.
- **WHEN:** During pre-liftoff staggered engine startup and automatic pad-abort shutdown sequences on multi-engine liquid-hydrogen launch vehicles.
- **WHY:** When the first engine's Main Fuel Valve moves sluggishly and triggers an automated controller shutdown while subsequent engines have already entered startup, hydrogen continues leaking past the sluggish valve and ignites on the pad, creating an active fire hazard and acute uncertainty over crew egress safety.
- **PROOF:** STS-041D pad abort (SSME 3 sluggish Main Fuel Valve shutdown during SSME 2 startup, leaking hydrogen and causing a pad fire with crew aboard) ([source](https://space.stackexchange.com/questions/61049/what-were-the-most-impactful-non-fatal-failures-on-sts-missions))

### `SPACE-064` — mishap_root_cause_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close out a cryogenic-tank insulation shedding investigation by blaming technician application defects without testing cyclic thermal-loading physics.
- **WHEN:** After external cryogenic tank foam detaches during ascent and post-mishap teams inspect manufacturing workmanship at the tank fabrication facility.
- **WHY:** Retraining technicians and enforcing exhaustive defect-free foam application fails to prevent repeat shedding if the true mechanism is cryogenic propellant filling thermal cycles cracking multi-layer foam assemblies, causing massive foam loss to recur on the very next return-to-flight launch.
- **PROOF:** STS-107 Columbia foam-shedding misdiagnosis (blaming Michoud foam technicians before STS-114 Discovery shed another massive chunk of multi-layer foam due to cryogenic tanking thermal cycles, per Wayne Hale) ([source](https://space.stackexchange.com/questions/63498/has-the-cause-of-a-rocket-failure-ever-been-mis-identified-such-that-another-la))

### `SPACE-098` — launch_forensics_camera_optics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use interlaced-scan optical or thermal tracking cameras for rocket staging anomaly and debris forensics.
- **WHEN:** When recording high-speed stage separation, debris ejection, or thermal hotspots from ground-based panning tracking stations.
- **WHY:** Interlaced sensors capture odd horizontal lines on one scan cycle and even lines on the next; under rapid camera panning, every single hotspot or debris fragment doubles into horizontal comb ghosts, corrupting debris counts and trajectory reconstruction.
- **PROOF:** Scott Manley's analysis of Firefly Alpha Flight 6 thermal tracking video, demonstrating that doubled-up debris hotspots were odd/even scan-cycle interlacing artifacts caused by camera panning motion. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-101` — suborbital_staging_go_nogo_window (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commit a developmental heavy upper stage to a single-decision orbital trajectory without an intermediate suborbital hold-and-verify gate.
- **WHEN:** When designing ascent profiles and landing-zone contingencies for test flights carrying developmental upper-stage engines or payloads.
- **WHY:** Without an initial suborbital trajectory and a dedicated post-cutoff assessment window backed by suborbital landing zones, an ascent engine anomaly leaves flight directors with no safe abort path short of uncontrolled orbital decay.
- **PROOF:** Scott Manley's breakdown of Starship Flight 14's mission profile, which initially placed the vehicle on a suborbital trajectory with a ~15-minute go/no-go decision window and three upper-stage landing zones (two orbital, one suborbital) to allow early termination. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-103` — booster_ocean_scuttling_after_splashdown (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave soft-landed orbital rocket boosters intact and afloat in open ocean waters after water touchdown.
- **WHEN:** Following an offshore soft water landing of a first-stage booster whose large propellant tanks remain intact and buoyant.
- **WHY:** Intact hollow propellant tanks keep the expended booster floating on the ocean surface as a massive, pressurized maritime navigation hazard, requiring flight-termination charges to scuttle the hull immediately after splashdown.
- **PROOF:** Scott Manley's observation of Starship Flight 14's booster soft landing in the Gulf of Mexico, where flight termination charges detonated right after touchdown specifically to prevent the booster from floating as had occurred on past flights. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-124` — cryogenic_engine_ground_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run ground engine-reproduction tests back-to-back without simulating realistic pre-ignition thermal hold and soak pauses.
- **WHEN:** When attempting to reproduce an anomalous cryogenic upper-stage startup stall on a ground test stand.
- **WHY:** Immediate test starts can outrun slow leak-and-freeze failure modes; the RL10 air-backflow ice stall only reproduced on the ground when the test team paused for lunch after chill-down, giving air enough time to leak back and freeze.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') recounting the RL10 test team only replicating the failure after taking a lunch break. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-157` — spacecraft_reaction_wheels (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume spacecraft radiation shielding against deep charging prevents electrical-discharge bearing wearout
- **WHEN:** When designing spacecraft chassis grounding and electrostatic protection around high-speed rotating actuators
- **WHY:** Even if >2.5 mm aluminum shielding blocks <1 MeV deep-charging electrons from reaching the rotor, differential surface charging during Earth-shadow transitions or geomagnetic substorms injects ESD return currents into the structural ground. This transiently floats the stator reference ground relative to the isolated rotor, driving EDM breakdown across the bearing film.
- **PROOF:** MDPI Aerospace 12(2):98 (2025, Section 2.2.2) models how surface ESD currents injected into the satellite structural ground float the flywheel stator reference ground (U2), creating stator-to-rotor shaft voltage across the EHL oil film independently of 2.5 mm Al deep-charging shielding. ([source](https://www.mdpi.com/2226-4310/12/2/98))

### `SPACE-165` — spacecraft_rf_command_link (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a spacecraft command transceiver without narrowband RF front-end filtering tuned to reject adjacent-band terrestrial interference.
- **WHEN:** Designing S-band or TDRS forward command links expected to serve as the manual override path when autonomous onboard guidance fails.
- **WHY:** Without a tight front-end bandpass filter, out-of-band RF noise saturates the receiver during orbital phases—severing ground command uplink at the exact moment an autonomous software fault (such as a latched MET clock or bad valve-mapping table) requires urgent manual burns or an in-orbit software patch.
- **PROOF:** NASA/Boeing OFT-1 Investigation Update (July 7, 2020, Space.com summary of 80 corrective actions): after Starliner's MET clock fault missed the Dec 20, 2019 orbit-insertion burn, ground controllers were temporarily blocked from commanding a manual burn because an overly wide transceiver passband admitted TDRS forward-link interference; a separate valve-mapping software bug also required an emergency in-orbit patch to avert an in-space collision. ([source](https://www.space.com/nasa-boeing-starliner-test-flight-investigation-complete.html))

### `SPACE-172` — independent_metrology_cross_check (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify a flight-critical aspheric optical surface from a single novel metrology instrument while dismissing contradicting auxiliary tests as setup noise.
- **WHEN:** Figuring primary optics where an unverified master reflective null corrector disagrees with secondary refractive or inverse null tests.
- **WHY:** A misassembled null corrector produces an ultra-smooth, zero-residual interferogram against the wrong conic curve—creating an illusion of perfection—so teams dismiss lower-precision auxiliary tests that actually expose the true spherical aberration as defective test setups.
- **PROOF:** Hubble Space Telescope Optical Systems Failure Report Synopsis (OPTI 521 / Allen Board, Nov 1990, Univ. of Arizona): Perkin-Elmer certified the 2.4-m primary mirror (0.4-wave rms wavefront error at 632.8 nm) using only its novel Reflective Null Corrector and discounted both a Feb 1981 inverse null corrector interferogram and a May 1981 refractive null corrector test that revealed the spherical aberration before launch. ([source](https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/10/521-synopsis-Tianquan-Su.pdf))

### `SPACE-178` — organizational_communication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT present life-critical structural or thermal damage assessments solely via nested-bullet slide decks instead of full technical prose reports.
- **WHEN:** Briefing senior leadership on uncertain, high-consequence engineering anomalies during active operations
- **WHY:** Slideware flattens complex causal caveats into ~40-word bullet fragments and irregular abbreviations, visually masking catastrophic uncertainty inside routine executive formatting.
- **PROOF:** CAIB Report Vol. 1 (Aug. 2003, via betterpresenting.com): The Board blamed NASA's over-reliance on PowerPoint over ink-and-paper technical papers, finding engineers' Columbia wing-damage slide so crammed with nested bullets and irregular shorthand that a senior manager could read it without realizing it described a life-threatening situation. ([source](https://www.betterpresenting.com/the_book/shuttle/))

### `SPACE-063` — propulsion_telemetry_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an RS-25 Major Component Failure (MCF) status flag in the Engine Status Word as either an immediate Engine Limit Exceeded abort or a self-contained root-cause diagnosis.
- **WHEN:** When monitoring Vehicle Data Table (VDT) telemetry from Space Shuttle Main Engine / RS-25 controllers during hot-fire tests or ascent.
- **WHY:** The MCF bit aggregates diverse non-catastrophic faults—from redundant electronics, command voting channels, and sensor qualification failures to purge issues and Thrust Limiting mode—without identifying which subsystem faulted or necessarily precluding continued engine operation, unlike the separate Engine Limit Exceeded state.
- **PROOF:** Space Launch System (SLS) core-stage Green Run hot-fire test termination at ~50 s ("MCF on Engine 4") and RS-25 Vehicle Data Table Engine Status Word (ESW) 3-level Self-Test Status specification ([source](https://space.stackexchange.com/questions/49655/what-is-a-major-component-failure-referred-to-in-news-reports-about-the-unsucc))

### `SPACE-104` — broadcast_telemetry_video_synchronization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat on-screen broadcast telemetry graphics as time-synchronized with live rocket video feeds when diagnosing millisecond staging or engine-out events.
- **WHEN:** When analyzing engine shutdown, hot-staging ignition sequences, or attitude-correction timing from launch webcast feeds.
- **WHY:** Stream telemetry overlays routinely lead or lag optical camera feeds, causing observers to misattribute plume shutdowns, gimbal kicks, and engine-out events unless verified directly against exhaust gas clearing and vehicle attitude shifts.
- **PROOF:** Scott Manley's Starship Flight 14 slow-motion review, explicitly noting that the on-screen display was out of sync with the video during hot-staging and that telemetry ran ahead of the visible vacuum-engine shutdown and gimbal attitude correction. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-105` — rolling_shutter_plume_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT interpret horizontal banding across rocket exhaust plumes in rolling-shutter CMOS video as steady-state spatial flame structure.
- **WHEN:** When inspecting slow-motion optical footage of booster relight and supersonic exhaust plumes captured on rolling-shutter cameras.
- **WHY:** A rolling shutter samples different horizontal sensor rows at sequential instants in time, aliasing high-frequency acoustic density waves (sound waves) in the exhaust plume into false horizontal banding across the frame.
- **PROOF:** Scott Manley's slow-motion breakdown of Starship Flight 14 booster relight footage, explaining that horizontal banding in the plume was a moving-shutter scan timing effect sampling acoustic density waves in the exhaust. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-171` — optical_metrology_null_corrector (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER insert ad-hoc shims or spacers into a master metrology fixture when precision adjustment screws run out of travel without diagnosing the optical beam path.
- **WHEN:** Calibrating a custom reflective null corrector (RNC) with laser-interferometer metering rods to figure a large aspheric telescope mirror.
- **WHY:** If anti-reflective coating flakes off a metering-rod field cap, the interferometer beam reflects off the stray shiny cap edge instead of the rod end—producing a false focus null that drives adjustment screws past their travel limits; adding washers or spacers satisfies the bogus interferometer reading and builds a systematic error directly into the mirror figure.
- **PROOF:** NASA Hubble Space Telescope Optical Systems Failure Report (Allen Board, Nov 1990, via Untaught Archive): anti-reflective coating flaked off a metering-rod field cap in Perkin-Elmer's RNC, causing the interferometer beam to reflect off the cap; technicians inserted spacers when screws ran out of travel, displacing the field lens by 1.3 mm and polishing Hubble's 2.4-m mirror perimeter ~2.2 microns too flat (10x out of spec). ([source](https://untaughtarchive.com/blog/hubble-mirror-flaw/))
