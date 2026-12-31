# Orbital Mechanics & Spacecraft (`135` constraints)

> Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (91)

### `SPACE-001` — aerospace_telemetry_anomaly_detection (`PRIMARY`)
- **DON'T:** Do NOT evaluate aerospace time-series anomaly detection solely with non-window or misaligned point-wise metrics instead of window-level operational alarm metrics.
- **WHEN:** Benchmarking or selecting anomaly detection models for operational aerospace software telemetry monitoring.
- **WHY:** Misaligned non-window metrics fail to capture operator-critical alarm correctness, detection timeliness, and contiguous alarm credibility across telemetry windows.
- **PROOF:** In "Evaluating Large Language Models for Time Series Anomaly Detection in Aerospace Software", the authors reformulated evaluation at the window level on ATSADBench using Alarm Accuracy (AA), Alarm Latency (AL), and Alarm Contiguity (AC) specifically to align with operational needs. ([source](http://arxiv.org/abs/2601.12448v2))

### `SPACE-009` — autonomous_rendezvous_and_proximity_operations (`PRIMARY`)
- **DON'T:** Do NOT grow sampling-based spacecraft trajectory trees (such as FMT*) across arbitrary collision-free CWH states without restricting expansion to actively-safe samples.
- **WHEN:** Planning real-time, impulsively-actuated spacecraft rendezvous and proximity trajectories in near-circular orbits under Clohessy-Wiltshire-Hill (CWH) dynamics with potential thruster failures.
- **WHY:** If a tree vertex is merely collision-free rather than actively safe, a thruster failure along the coasting arc leaves the spacecraft without a feasible single-burn circularization maneuver to avoid collision.
- **PROOF:** In "Fast, Safe, and Propellant-Efficient Spacecraft Planning under Clohessy-Wiltshire-Hill Dynamics", modified FMT* enforces theoretical safety guarantees only by restricting tree growth to actively-safe samples admitting a one-burn orbit-circularization collision avoidance maneuver under potential thruster failures. ([source](http://arxiv.org/abs/1601.00042v1))

### `SPACE-014` — high_precision_orbit_propagation (`PRIMARY`)
- **DON'T:** Do NOT omit secondary perturbations—specifically Earth radiation pressure, Earth tides, and relativistic effects—when building a high-precision Earth-orbiting satellite ephemeris propagator comparable to HPOP.
- **WHEN:** Numerically integrating two-body equations of motion (e.g., via Fehlberg adaptive embedded Runge-Kutta) for high-precision Earth-orbiting satellite ephemeris determination.
- **WHY:** Primary perturbations alone (gravity field, atmospheric drag, third-body gravity, solar radiation pressure) omit subtle orbital accelerations from Earth radiation pressure, Earth tides, and relativistic effects required to match HPOP-grade ephemeris accuracy.
- **PROOF:** In "Mathematical Modelling and a Numerical Solution for High Precision Satellite Ephemeris Determination", achieving HPOP-comparable fidelity in the Satellite Ephemeris Determiner (SED) explicitly required incorporating Earth radiation pressure, Earth tides, and relativistic effects alongside full gravitational field, atmospheric drag, third-body gravity, and solar radiation pressure. ([source](http://arxiv.org/abs/2311.15028v1))

### `SPACE-015` — interstellar_spacecraft_radiation_shielding (`PRIMARY`)
- **DON'T:** Do NOT model the interstellar medium (ISM) radiation environment on a relativistic spacecraft as a broad-spectrum isotropic flux as in conventional spacecraft design.
- **WHEN:** Assessing radiation exposure and shield geometry for relativistic interstellar spacecraft.
- **WHY:** Relativistic frame transformation concentrates stationary interstellar protons and electrons into a directional, nearly mono-energetic charged-particle beam striking the leading edge rather than uniform omnidirectional exposure.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", the authors show that in a relativistic interstellar spacecraft's reference frame (e.g., NASA Starlight or Breakthrough Starshot), the ISM manifests as a nearly mono-energetic beam of charged particles impinging on the leading edge. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-016` — interstellar_spacecraft_radiation_shielding (`PRIMARY`)
- **DON'T:** Do NOT assume that stopping primary ISM protons and electrons within a relativistic spacecraft's shield eliminates radiation dose to downstream on-board electronics.
- **WHEN:** Sizing leading-edge shielding and qualifying on-board device radiation tolerance against relativistic ISM particle impacts.
- **WHY:** Electronic and nuclear deceleration of incident charged ISM particles converts kinetic energy into penetrating secondary bremsstrahlung photons generated within the shield itself, contributing directly to internal device radiation doses.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", ISM protons and electrons stopping over characteristic shield depths via electronic and nuclear stopping mechanisms are shown to produce bremsstrahlung photons inside the spacecraft shield. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-025` — onboard_realtime_telemetry_ml (`PRIMARY`)
- **DON'T:** Do not deploy Transformer-based anomaly detection models into compute-constrained or strict real-time spacecraft operations pipelines without verifying compute and latency budgets.
- **WHEN:** Selecting deep learning anomaly detectors for spacecraft operations subject to real-time processing, ease-of-deployment, or strict computational resource constraints.
- **WHY:** Transformer self-attention across local and global contexts incurs heavy computational cost that can exceed spacecraft or real-time operational budgets where CNNs or LSTMs remain deployable.
- **PROOF:** arXiv:2403.12864v2 ("A Comparison of Deep Learning Architectures for Spacecraft Anomaly Detection") evaluates CNNs, RNNs, LSTMs, and Transformers across multi-mission spacecraft datasets and finds that while Transformers achieve high accuracy on subtle long-duration anomalies, they require significant computational resources compared to CNNs and LSTMs, which balance accuracy and computational demands for real-time deployment. ([source](http://arxiv.org/abs/2403.12864v2))

### `SPACE-038` — satellite_telemetry_anomaly_detection (`PRIMARY`)
- **DON'T:** Do not collapse realistic multivariate satellite telemetry anomaly detection into a flat single-stage model that omits per-channel modeling, intra-channel stacking, and cross-channel aggregation.
- **WHEN:** Detecting subtle anomalies across heterogeneous multivariate telemetry channels in ESA-scale satellite missions.
- **WHY:** Subtle anomalies span both intra-channel temporal shapelets/statistics and cross-channel dependencies; skipping hierarchical per-channel stacking and cross-channel aggregation loses discriminative signal across levels.
- **PROOF:** arXiv:2605.06681v1 ("A Hierarchical Ensemble Pipeline for Anomaly Detection in ESA Satellite Telemetry") achieves strong generalization on subtle anomalies in ESA-ADB by combining shapelet-based and statistical feature extraction, per-channel modeling, intra-channel stacking, and final cross-channel aggregation. ([source](http://arxiv.org/abs/2605.06681v1))

### `SPACE-042` — spacecraft_operations_monitoring (`PRIMARY`)
- **DON'T:** Do not rely solely on expert-engineered spacecraft monitoring systems to cover all telemetry anomaly modes at modern mission scale and complexity.
- **WHEN:** Operating high-volume spacecraft telemetry monitoring pipelines (such as NASA SMAP or MSL Curiosity) with expanding channel counts and operational complexity.
- **WHY:** Manual expert-authored rules cannot scale economically with telemetry volume and complexity and leave unmodeled anomaly classes outside the targeted subset undetected, elevating operational risk.
- **PROOF:** arXiv:1802.04431v3 ("Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding") documents on NASA SMAP and MSL Curiosity telemetry that legacy spacecraft monitoring systems only target a subset of anomaly types and require costly expert knowledge to develop and maintain as scale and complexity grow. ([source](http://arxiv.org/abs/1802.04431v3))

### `SPACE-044` — spacecraft_telemetry_anomaly_detection (`PRIMARY`)
- **DON'T:** Do not rely solely on traditional domain-knowledge-based anomaly detection rules for high-dimensional on-orbit spacecraft multivariate time-series telemetry.
- **WHEN:** Monitoring on-orbit spacecraft multivariate time-series telemetry (such as NASA SMAP or MSL channels) characterized by high dimensionality and coupled variables.
- **WHY:** Static domain-knowledge rules fail to capture high-dimensional, dynamic correlations across telemetry variables and time steps, missing complex multivariate anomalies.
- **PROOF:** arXiv:2303.06879v1 ("Spacecraft Anomaly Detection with Attention Temporal Convolution Network") reports that traditional domain-knowledge-based spacecraft anomaly detection methods are ineffective under high dimensionality and complex variable correlations, whereas dynamic graph attention plus parallel TCNs outperform baselines on NASA SMAP/MSL datasets. ([source](http://arxiv.org/abs/2303.06879v1))

### `SPACE-045` — unsupervised_anomaly_thresholding (`PRIMARY`)
- **DON'T:** Do not deploy LSTM telemetry anomaly detectors in live spacecraft operations using rigid parametric or static thresholds without unsupervised nonparametric dynamic thresholding and false-positive mitigation.
- **WHEN:** Operationalizing LSTM sequence-prediction residuals for live spacecraft anomaly alerting to operations engineers (e.g., SMAP pilot).
- **WHY:** Without unsupervised nonparametric dynamic thresholding and false-positive mitigation, raw prediction-error alarms generate excessive false positives that increase rather than lessen the monitoring burden on operations engineers.
- **PROOF:** arXiv:1802.04431v3 ("Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding") demonstrates during a pilot implementation on NASA SMAP telemetry that complementary unsupervised nonparametric dynamic thresholding and explicit false-positive mitigation strategies are required alongside LSTM predictions to lessen operations engineers' monitoring burden. ([source](http://arxiv.org/abs/1802.04431v3))

### `SPACE-054` — avionics_fault_recovery (`PRIMARY`)
- **DON'T:** NEVER initiate an immediate ascent abort solely because nearly every panel warning light illuminates and telemetry scrambles after an electrical transient.
- **WHEN:** During powered ascent when lightning strikes or power-bus transients knock primary fuel cells offline onto batteries and drop an AC inverter or instrumentation conditioning unit.
- **WHY:** Under-voltage on the 28-volt DC bus under launch loads and AC inverter loss can starve the Signal Conditioning Equipment (SCE) that translates raw sensor signals into display and telemetry voltages, creating a deceptive cockpit-wide failure signature even when the primary vehicle hardware remains undamaged and fuel cells can be restored once SCE is switched to auxiliary power.
- **PROOF:** Apollo 12 launch lightning strikes (EECOM John Aaron and LMP Alan Bean switching SCE to AUX to restore CSM telemetry and bring all three fuel cells back online) ([source](https://space.stackexchange.com/questions/17808/what-does-switch-sce-to-aux-mean))

### `SPACE-058` — range_safety_blast_footprint (`PRIMARY`)
- **DON'T:** DO NOT assume a rocket failure 12 to 13 seconds into ascent has cleared the launch complex enough to spare pad infrastructure and nearby facilities.
- **WHEN:** During early first-stage ascent (around T+12 to 13 seconds, roughly 1,500 to 2,000 ft altitude) immediately following a static-fire-duration milestone.
- **WHY:** At 1,500 to 2,000 ft above the pad, the vehicle remains nearly overhead with almost its full propellant load; structural breakup or explosion disperses tons of burning wreckage and unburnt propellant across a wide ballistic umbrella directly onto the pad and surrounding blockhouse area, maximizing ground destruction.
- **PROOF:** 1997 Delta II GPS IIR-1 launch explosion at T+13 seconds (debris raining across the pad and vehicles parked outside the blockhouse) ([source](https://space.stackexchange.com/questions/24816/will-the-falcon-heavy-be-far-enough-in-12-seconds-to-not-cause-damage))

### `SPACE-059` — ascent_structural_margins (`PRIMARY`)
- **DON'T:** NEVER rely on nominal Max-Q aerodynamic load envelopes to guarantee safety when an earlier ascent anomaly has already compromised a primary pressure seal.
- **WHEN:** During transonic Max-Q passage accompanied by severe wind-shear turbulence and thrust ramp-up on vehicles with segmented solid rocket boosters.
- **WHY:** Structural load allowables assume intact joints; combined wind-gust, maneuvering, and thrust loads well within nominal design limits can dislodge burned slag temporarily plugging a breached primary and secondary O-ring, turning an intermittent leak into a continuous blowtorch into adjacent propellant tanks.
- **PROOF:** Space Shuttle Challenger STS-51L investigation report (Max-Q at 59 s, max wind-shear response at 61.724 s, continuous SRB joint flame breach at T+58 s burning through the hydrogen tank) ([source](https://space.stackexchange.com/questions/21171/has-max-q-historically-been-a-common-failure-point-in-rocket-launches))

### `SPACE-065` — spin_stabilization_dynamics (`PRIMARY`)
- **DON'T:** DO NOT spin-stabilize a spacecraft with flexible energy-dissipating appendages around an unverified minimum-inertia axis.
- **WHEN:** When spinning an object in a low-friction orbital environment equipped with flexible whip antennas or similar structural appendages.
- **WHY:** Nutation excited in an ultra-low-friction space environment is damped by flexing of the antenna whips, dissipating rotational kinetic energy and driving the spacecraft to flip and spin around an axis perpendicular to the intended spin axis.
- **PROOF:** Explorer 1 unexpected perpendicular spin-axis transition from nutation damping by whip antennas ([source](https://space.stackexchange.com/questions/67977/has-a-space-mission-ever-failed-due-to-an-incorrect-understanding-of-physics))

### `SPACE-066` — radiation_instrumentation_saturation (`PRIMARY`)
- **DON'T:** NEVER interpret a radiation detector dropping to zero counts in orbit as a benign low-radiation environment.
- **WHEN:** When operating orbital particle or radiation detectors through regions of unknown or potentially extreme ambient flux.
- **WHY:** Intense trapped radiation (such as the Van Allen belts) can overwhelm the detector until it stops registering counts altogether, causing sensor saturation to masquerade as an absence of radiation.
- **PROOF:** Explorer 1 Van Allen radiation belts discovery when the onboard detector stopped registering radiation ([source](https://space.stackexchange.com/questions/67977/has-a-space-mission-ever-failed-due-to-an-incorrect-understanding-of-physics))

### `SPACE-068` — captive_reinsurance_arbitration_stay (`PRIMARY`)
- **DON'T:** DO NOT file a parallel state-court declaratory judgment action to resolve facultative reinsurance obligations for an aerospace/satellite captive insurer while an underlying international arbitration is pending.
- **WHEN:** When facultative reinsurers dispute coverage under aviation/aerospace/satellite liability policies issued through a manufacturer's wholly owned captive insurer that is already engaged in international arbitration.
- **WHY:** Overlapping factual and coverage issues plus discovery complications between the court action and the international arbitration justify staying the declaratory judgment suit until arbitration concludes, as appellate review defers to the trial court's stay discretion.
- **PROOF:** Certain Underwriters at Lloyd's, London v. The Boeing Co. & Astro Ltd., 895 N.E.2d 940 (Ill. App. Ct. June 30, 2008): circuit court stayed Reinsurers' declaratory judgment action against Boeing and captive insurer Astro pending international arbitration, and the Illinois Appellate Court affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-069` — transponder_equipment_lease_litigation (`PRIMARY`)
- **DON'T:** DO NOT rely on summary judgment to enforce multi-million-dollar damages under a pre-launch satellite transponder bridge-loan and equipment-lease structure when determinative transaction questions remain open.
- **WHEN:** When financing pre-launch satellite transponder purchases ($19M total with periodic bridge loans and a 10-year equipment lease acting as a security arrangement) and moving for summary judgment damages.
- **WHY:** Multi-party equipment-lease security arrangements for unlaunched transponders generate dense evidentiary disputes across thousands of record pages; if even determinative factors leave unanswered factual questions, an appellate court will vacate a multi-million-dollar summary judgment award.
- **PROOF:** Nationwide Life Insurance v. Bankers Leasing Ass'n (2d Cir. July 1, 1999): Second Circuit vacated a $5,478,207 summary judgment damages award arising from a $19M Lifetime/GE Americom two-transponder purchase and BLA 10-year equipment lease despite a 2,331-page appendix. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-070` — commercial_shuttle_manifest_policy_risk (`PRIMARY`)
- **DON'T:** DO NOT treat a scheduled "Firm Launch Date" under a NASA Launch Services Agreement for a shared government vehicle as immunity against executive-branch commercial manifest bans.
- **WHEN:** When a commercial telecommunications satellite operator contracts with NASA under a multi-year Launch Services Agreement for shared Space Shuttle flights without "Shuttle unique" or national-security/foreign-policy status.
- **WHY:** Following a catastrophic launch failure (Challenger 51-L), a Presidential directive can order NASA to discontinue commercial satellite Shuttle launches except for Shuttle-unique or national-security/foreign-policy payloads, stranding scheduled commercial payloads like ASC-2 ($26,838,000 launch fee) and leaving Count I subject to dismissal for failure to state a claim.
- **PROOF:** American Satellite Co. v. United States (Ct. Cl. June 26, 1990): after NASA scheduled a Jan. 27, 1987 Firm Launch Date for ASC-2 under LSA No. 1306-002, the Sept. 25, 1986 Presidential directive ended commercial Shuttle launches and the Court of Claims dismissed Count I under RUSCC 12(b)(4). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-071` — launch_vehicle_defect_disclosure (`PRIMARY`)
- **DON'T:** DO NOT assume a government launch provider's continued flight scheduling or public silence confirms that contractor-reported solid rocket booster design defects have been resolved or disclosed.
- **WHEN:** When flying commercial satellites as shared payloads on a government launch vehicle whose solid-propellant booster contractor has privately briefed the agency on potential design flaws.
- **WHY:** Even after a propulsion contractor presents faulty solid-propellant booster design information to launch-agency headquarters, the agency may neither mandate design changes before subsequent flights nor inform commercial payload customers or the public, exposing shared-manifest spacecraft to catastrophic launch-system failure.
- **PROOF:** American Satellite Co. v. United States (Ct. Cl. June 26, 1990): Contel ASC alleged Morton Thiokol presented faulty solid-booster design data to NASA HQ on Aug. 19, 1985 (prior to ASC-1's Aug. 27, 1985 launch), yet NASA required no changes and did not notify Contel ASC before Challenger 51-L failed on Jan. 28, 1986. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-072` — satellite_carrier_copyright_exemption (`PRIMARY`)
- **DON'T:** DO NOT sue an FCC-licensed satellite and microwave common carrier for copyright public performance on partial summary judgment on the premise that out-of-market TV retransmission strips its statutory carrier exemption.
- **WHEN:** When a copyright holder challenges an FCC-licensed communications common carrier that converts broadcast television signals to microwave and relays them via satellite outside the stations' local service areas.
- **WHY:** Treating satellite/microwave common-carrier signal retransmission as an unexempt public performance under copyright law failed at the appellate level, where the Second Circuit reversed partial summary judgment that had denied the carrier exemption.
- **PROOF:** Eastern Microwave, Inc. v. Doubleday Sports, Inc., 691 F.2d 125 (2d Cir. Oct. 13, 1982): Second Circuit reversed partial summary judgment holding that an FCC-licensed common carrier retransmitting TV signals via microwave and satellite was not an exempt carrier. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-073` — upper_stage_motor_warranty_scope (`PRIMARY`)
- **DON'T:** NEVER rely on an express warranty limited to "defects in material, labor, and manufacture" and drawing/spec compliance to recover from an upper-stage motor vendor when satellites fail to reach geostationary orbit.
- **WHEN:** When procuring solid upper-stage motors (such as Star 48 motors for a Shuttle Payload Assist Module) to propel satellites to ~22,000 nmi geosynchronous orbit without an express mission-performance warranty.
- **WHY:** Two satellites failing to reach their intended geosynchronous orbit does not by itself prove breach of a warranty restricted to manufacturing/material/labor defects and contract drawing compliance; if the vendor complied with specifications and no manufacturing defect is proven at trial, warranty recovery fails completely.
- **PROOF:** McDonnell Douglas Corp. v. Thiokol Corp., 124 F.3d 1173 (9th Cir. Sept. 15, 1997): after two satellites launched with Star 48 PAM motors failed to reach geosynchronous orbit, McDonnell Douglas lost an 11-day bench trial and the Ninth Circuit affirmed judgment for Thiokol. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-074` — geostationary_slot_lease_insolvency (`PRIMARY`)
- **DON'T:** NEVER treat leased geostationary orbital slots or late-stage Chapter 11 slot-lessor settlements as secure once a satellite communications operator faces involuntary bankruptcy and Chapter 7 conversion.
- **WHEN:** When a satellite operator leasing geostationary orbital slots from an external slot-holder (such as Tongasat) enters involuntary Chapter 11 and subsequently converts to Chapter 7 liquidation.
- **WHY:** Conversion to Chapter 7 replaces the Chapter 11 trustee and can derail an unexecuted settlement with the slot lessor, leaving the estate entangled in >$2.4M claims, declaratory actions alleging pre-petition slot-lease termination, automatic-stay violation counterclaims, and ~$425,000 preference litigation.
- **PROOF:** In the Matter of Rimsat, Ltd., 224 B.R. 685 (Bankr. N.D. Ind. Sept. 11, 1997): on the date Rimsat converted from Chapter 11 to Chapter 7, a near-settlement with slot lessor Tongasat (>$2.4M claim, pre-petition termination suit, stay counterclaim, ~$425k preference claim) had not closed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-075` — nasa_launch_contract_foia_disclosure (`PRIMARY`)
- **DON'T:** NEVER assume Contract Line Item Prices (CLINs) in a NASA commercial launch vehicle procurement contract are automatically protected from public release under FOIA Exemption 4.
- **WHEN:** When a launch vehicle contractor sells rockets and launch services (such as Delta II) to NASA and later challenges a FOIA disclosure decision via a reverse-FOIA APA suit.
- **WHY:** Even when a contractor argues that CLIN pricing constitutes privileged commercial or financial information or trade secrets under FOIA Exemption 4, NASA's administrative decision to release those CLINs can survive arbitrary-and-capricious APA review on summary judgment, exposing unit launch pricing to competitors.
- **PROOF:** McDonnell Douglas Corp. v. NASA, 895 F. Supp. 319 (D.D.C. June 30, 1995): court denied McDonnell Douglas Aerospace's summary judgment motion and granted summary judgment to NASA permitting FOIA release of Delta II Contract Line Item Prices (CLINs). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-076` — intergovernmental_launch_patent_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT file patent infringement claims against a foreign spacecraft builder in federal district court when the spacecraft is launched from a U.S. spaceport under an intergovernmental agreement.
- **WHEN:** When a patent holder asserts U.S. spacecraft-control patents against a foreign contractor building scientific satellites for a foreign government for launch from Cape Canaveral under a bilateral U.S. agreement.
- **WHY:** Under 28 U.S.C. § 1498(a), U.S. involvement in launching the foreign spacecraft pursuant to a written intergovernmental agreement causes the patented system to be "used by or for the United States," divesting federal district courts of subject-matter jurisdiction in favor of the exclusive jurisdiction of the Court of Claims.
- **PROOF:** Hughes Aircraft Co. v. Messerschmitt-Boelkow-Blohm, GmbH, 625 F.2d 580 (5th Cir. Sept. 8, 1980): Fifth Circuit affirmed summary judgment that spin-stabilized control patents on German-built Helios solar-orbiting spacecraft launched from Cape Canaveral fell under 28 U.S.C. § 1498(a) exclusive Court of Claims jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-077` — mss_spectrum_milestone_sharing (`PRIMARY`)
- **DON'T:** DO NOT rely on satellite-sharing agreements with a competing licensee to satisfy initial FCC buildout milestone conditions on a 2 GHz Mobile Satellite Service (MSS) license.
- **WHEN:** When FCC-authorized 2 GHz MSS licensees face strict first-milestone deadlines intended to ensure speedy delivery of satellite service and attempt to meet them via capacity/satellite-sharing contracts.
- **WHY:** The FCC enforces milestone conditions strictly to prevent spectrum warehousing and ensure speedy deployment; entering satellite-sharing agreements with another licensee (such as ICO) rather than meeting independent construction/buildout obligations is rejected as non-compliant, and the D.C. Circuit will uphold the FCC's rejection.
- **PROOF:** ICO Global Communications (Holdings) Ltd. v. FCC, 428 F.3d 264 (D.C. Cir. Oct. 28, 2005): D.C. Circuit affirmed the FCC's Constellation/Mobile Order (19 FCC Rcd 11,631) finding that satellite-sharing agreements with ICO failed to satisfy the first 2 GHz MSS license milestone. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-078` — satellite_service_acceleration_damages (`PRIMARY`)
- **DON'T:** DO NOT withhold payment for rendered satellite communications services on the assumption that a Non-Exclusive Service Agreement bars contract acceleration damages as a matter of law.
- **WHEN:** When a satellite communications customer refuses to pay after the provider has performed its obligations under a Non-Exclusive Service Agreement and seeks partial summary judgment against acceleration damages.
- **WHY:** Challenging a satellite provider's right to recover contract acceleration damages as unavailable as a matter of law under a Non-Exclusive Service Agreement failed on partial summary judgment, leaving the defaulting customer exposed to accelerated multi-period contract liability.
- **PROOF:** Intelsat USA Sales Corp. v. Juch-Tech, Inc., Civ. A. No. 10-2095 (D.D.C. June 30, 2014): court denied defendant customer Juch-Tech's motion for partial summary judgment seeking to bar Intelsat Sales from recovering contract acceleration damages under the Non-Exclusive Service Agreement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SPACE-093` — rocket_engine_ground_testing (`PRIMARY`)
- **DON'T:** NEVER test-fire a vacuum-optimized upper-stage rocket engine on a sea-level test stand with its large vacuum nozzle extension attached.
- **WHEN:** When conducting static hot-fire qualification of an upper-stage engine (such as Firefly's Lightning engine) at ambient sea-level atmospheric pressure.
- **WHY:** Sea-level atmospheric pressure over-expands the high-area-ratio vacuum exhaust inside the bell, causing destructive flow separation and violent side loads that tear apart or crush the thin vacuum nozzle extension.
- **PROOF:** Scott Manley's analysis of Firefly Alpha's Flight 2 stage-one/stage-two test-stand firing, noting the Lightning second-stage engine must be tested without its large vacuum nozzle extension because sea-level pressure would destroy it. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-094` — stage_separation_interstage_clearance (`PRIMARY`)
- **DON'T:** DO NOT ignite an upper-stage vacuum engine while its nozzle extension remains confined inside the booster interstage structure.
- **WHEN:** During stage separation of a two-stage orbital launch vehicle before the second stage has achieved physical clearance out of the interstage.
- **WHY:** Acoustic overpressure and exhaust plume reflection inside the enclosed interstage cavity exert severe asymmetric loads on the thin, fragile vacuum nozzle extension, shattering or ripping it off prior to the orbital ascent burn.
- **PROOF:** Scott Manley's review of Firefly Alpha Flight 4, Flight 5, and Flight 6 interstage separation sequences, explaining why latches must release and push the stages apart before firing so the highly fragile nozzle is not damaged inside the interstage. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-095` — interstage_mechanical_clearance_design (`PRIMARY`)
- **DON'T:** DO NOT design interstage push-out separation geometries with tight radial clearance around a fragile upper-stage engine bell or nozzle extension.
- **WHEN:** When packaging a large vacuum-class upper-stage nozzle inside a cylindrical interstage pushed apart by internal separation mechanisms.
- **WHY:** Any minor lateral tip-off, structural flex, or off-axis separation impulse during staging causes the fragile nozzle extension to strike the interstage wall on exit, cracking or shearing off the bell and kicking the stage into an unstable spiral oscillation.
- **PROOF:** Scott Manley's frame-by-frame inspection of Firefly Alpha Flight 2 onboard interstage camera footage, highlighting dangerously tight clearance between the engine bell cone and interstage wall during push-out separation. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-096` — cryogenic_tank_structural_load_path (`PRIMARY`)
- **DON'T:** DO NOT react interstage stage-separation pusher loads directly into the thin upper dome of a propellant tank, especially on linerless carbon-fiber stages.
- **WHEN:** When mounting internal separation actuators or bracing hardware between the top dome of a lower-stage propellant tank and the upper stage.
- **WHY:** Concentrated axial reaction forces applied directly to the curved tank dome risk buckling or damaging the pressure vessel, whereas lateral bracing transfers separation loads safely into the stiffer cylindrical tank walls.
- **PROOF:** Scott Manley's inspection of Firefly Alpha's Flight 2 internal interstage view, pointing out the bracing structure atop the linerless carbon-fiber tank designed to transfer staging loads sideways to the tank walls rather than into the top of the tank. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-097` — hot_gas_stage_separation_plume_control (`PRIMARY`)
- **DON'T:** DO NOT deploy hot-gas stage separation adjacent to a fragile vacuum nozzle extension without containing gas-eruption transients and plume impingement.
- **WHEN:** During orbital staging when replacing mechanical pushers with hot-gas separation systems around an upper-stage engine bell.
- **WHY:** An anomalous hollow-shell gas puff and secondary eruption inside the interstage imparts a violent asymmetric kick to the upper stage, tearing off the nozzle extension and inducing spiral oscillations while depriving the engine of vacuum exhaust expansion.
- **PROOF:** Scott Manley's comparison of Firefly Alpha's 2019 pusher-mechanism payload guide vs. later hot-gas stage separation and Flight 6 separation footage showing a ~100 m anomalous hollow-shell gas puff, secondary eruption, glinting debris, missing nozzle extension, and spiraling second stage. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-100` — orbital_deorbit_safety_gating (`PRIMARY`)
- **DON'T:** NEVER inject a heavy, reentry-survivable upper stage into a sustained Earth orbit before proving reliable in-space engine relight capability.
- **WHEN:** During orbital flight-test planning for large reusable upper stages equipped with heat shields and structures built to survive atmospheric reentry.
- **WHY:** If an engine or power bus fails in orbit and prevents a controlled deorbit burn, a massive reentry-hardened vehicle remains stranded in orbit as an uncontrolled, high-risk reentering ground-impact hazard.
- **PROOF:** Scott Manley's analysis of SpaceX's Starship program through Flight 14, explaining why SpaceX deliberately restrained earlier flights to suborbital trajectories until confident they could restart engines to deorbit a reentry-survivable upper stage under control. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-102` — fault_isolation_after_engine_out (`PRIMARY`)
- **DON'T:** DO NOT clear an upper stage for an orbital insertion burn merely because the engine that shut down during ascent is not used for in-orbit or deorbit burns.
- **WHEN:** During a real-time flight-director go/no-go review after an uncommanded shutdown of a vacuum-optimized ascent engine prior to cutoff.
- **WHY:** An unexplained engine shutdown can be caused by a shared electrical power outage or energetic failure that collaterally damaged adjacent plumbing, avionics, or sea-level engines required later to execute the controlled deorbit burn.
- **PROOF:** Scott Manley's analysis of Starship Flight 14's vacuum Raptor failure less than a minute before cutoff, noting that even though vacuum engines aren't used in orbit, engineers had to rule out a power outage or collateral damage to nearby systems before committing to orbit. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-109` — solid_rocket_motor_grain_design (`PRIMARY`)
- **DON'T:** NEVER cast segmented solid rocket booster propellant without an ablative inhibitor heat-shield layer covering both flat end faces at every inter-segment gap.
- **WHEN:** When manufacturing and stacking multi-segment solid rocket motors where physical gaps exist between cylindrical propellant casting sections.
- **WHY:** If hot combustion gases flow into the gap between booster segments, uninhibited propellant end faces ignite, generating unplanned extra combustion surface area that spikes chamber pressure beyond the ~60-atmosphere design limit while exposing segment joints to direct thermal attack.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining Thiokol Space Shuttle SRB segment end-face ablative inhibitors. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-110` — solid_rocket_propellant_geometry (`PRIMARY`)
- **DON'T:** DO NOT use a constant-area internal bore along the entire solid rocket booster when aerodynamic loads peak at Max-Q without tailoring a fast-burning forward grain (such as an 11-pointed star) to throttle thrust down.
- **WHEN:** When designing solid rocket propellant geometry for heavy launch vehicles that cannot actively throttle solid motors during ascent through maximum aerodynamic pressure.
- **WHY:** Solid motors cannot shut down or throttle electrically after ignition; without forward star-shaped vanes that boost liftoff thrust and then burn away to reduce surface area, peak thrust coincides with Max-Q and overstresses the ascending vehicle structure.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining the 11-pointed star grain cast into the forward Space Shuttle SRB segment. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-111` — solid_rocket_ignition_safety (`PRIMARY`)
- **DON'T:** NEVER rely solely on electrical safing switches on a solid rocket booster pyrotechnic igniter during ground integration; DO NOT pull the mechanical safing pin until final pre-launch arming.
- **WHEN:** When integrating, handling, or testing a solid rocket booster on the launch pad or in the assembly building where stray electrical currents could reach the nose-cone igniter.
- **WHY:** Once the multi-stage pyrotechnic igniter fires hot gas down the core, a solid booster cannot be stopped for its entire ~2-minute burn; a physical pin must mechanically block the hot-gas channel from rotating into alignment until manually pulled days before launch.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", describing the Shuttle SRB nose-cone mechanical lockout pin on the multi-stage igniter. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-112` — solid_rocket_liner_qualification (`PRIMARY`)
- **DON'T:** NEVER substitute the internal thermal liner or insulation material inside a solid rocket motor casing (e.g., replacing asbestos insulation) without full-scale static hot-fire validation.
- **WHEN:** When re-engineering legacy solid rocket boosters (such as Shuttle SRBs to SLS) to eliminate hazardous materials like asbestos from the casing-to-propellant thermal barrier.
- **WHY:** The internal insulation shields the ~12 mm maraging steel casing from 60-atmosphere combustion gases and affects internal electrical/thermal behavior; unvalidated liner replacements risk burn-through or delamination during the two-minute full-duration burn.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining why SLS boosters required ground test firings after replacing legacy asbestos insulation. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-113` — solid_rocket_field_joint_sealing (`PRIMARY`)
- **DON'T:** NEVER launch a segmented solid rocket booster sealed by elastomeric O-rings in cold ambient conditions without active joint heaters or O-ring elastomers qualified for low-temperature resilience.
- **WHEN:** When operating clevis-tang segmented solid rocket boosters on launch days with cold ambient pad temperatures prior to ignition.
- **WHY:** Cold temperatures stiffen elastomeric O-rings so they cannot expand fast enough to fill joint gaps during ignition pressure transients and 3–4 Hz structural oscillations, letting hot gas blow past and erode the seals, as recorded in liftoff smoke puffs on Challenger.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", citing the Space Shuttle Challenger cold-weather O-ring failure and Richard Feynman's demonstration. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-114` — solid_rocket_structural_joints (`PRIMARY`)
- **DON'T:** DO NOT rely on an uncaptured clevis-tang mechanical joint with only two O-rings on a bending segmented booster without a forward capture flap, third O-ring, and external pin retainer ring.
- **WHEN:** When a segmented cylindrical solid rocket booster experiences 3–4 Hz launch bending oscillations and severe aerodynamic wind shear during ascent.
- **WHY:** While clevis-tang pins carry axial load, tensile bending loads physically peel the outer clevis wall away from the tang, widening the sealing gap; under high wind shear (e.g., 37 seconds into Challenger), the reopened joint vents a flame jet that breaches the external tank and aft strut.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", detailing Challenger's joint peeling under 37 s wind shear and the post-accident capture-flap/3rd-O-ring/retainer-ring redesign. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-115` — solid_rocket_thermal_barriers (`PRIMARY`)
- **DON'T:** NEVER expose segmented solid rocket field-joint O-rings directly to internal chamber gases without a pressure-actuated insulation barrier (such as a J-slit) bridging the segment gap.
- **WHEN:** When designing the internal insulation geometry across field joints between segmented solid rocket motor casing sections.
- **WHY:** Treating elastomeric O-rings as the sole primary barrier against hot propellant gas leaves zero thermal margin if bending opens a micro-gap; a J-slit gap in the internal insulation uses chamber pressure to force an insulation flap across the joint, blocking gas before it reaches the O-rings.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", explaining the post-Challenger J-slit internal insulation redesign. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-116` — booster_avionics_instrumentation (`PRIMARY`)
- **DON'T:** DO NOT omit independent rate gyroscopes on strap-on solid rocket boosters by relying solely on the core vehicle's inertial measurement units.
- **WHEN:** When instrumenting multi-body launch stacks with high-thrust side-mounted solid boosters (delivering two-thirds of liftoff thrust) attached via struts to a central tank or core.
- **WHY:** Core-stage sensors alone cannot isolate individual booster deflection or asymmetric structural failure; independent rate gyros inside each SRB nose cone revealed diverging angular rates between the left and right boosters seconds before Challenger broke up.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", noting how independent SRB rate gyroscopes were critical to diagnosing the Challenger breakup. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-117` — range_safety_flight_termination (`PRIMARY`)
- **DON'T:** NEVER omit a full-length linear flight termination charge along solid rocket booster casings even when the core stage has its own destruct system.
- **WHEN:** When designing range safety flight termination systems (FTS) for vehicles using large strap-on solid rocket boosters.
- **WHY:** Solid boosters cannot be commanded to shut down and will continue burning and flying under their own power even after catastrophic stack breakup; following Challenger's destruction, both boosters flew onward independently until split lengthwise by their linear FTS charges.
- **PROOF:** Scott Manley, "The Amazing Engineering Behind Solid Rocket Boosters", describing the exterior electrical tunnel FTS charge used to split the intact Challenger SRBs after breakup. ([source](https://www.youtube.com/watch?v=Eis3A2Ll9_E))

### `SPACE-118` — propulsion_fod_and_shift_handoff (`PRIMARY`)
- **DON'T:** NEVER use unserialized personal cloths or untracked wipers inside propulsion fluid lines, and NEVER leave temporary pipe plugs or rags in place across an unverified technician shift handoff.
- **WHEN:** When polishing, fitting, or waiting on supervisor sign-off for rocket engine turbopump or cooling plumbing before weekend or shift changes.
- **WHY:** If the initial technician is absent at the next shift, the incoming technician can unknowingly seal the line over the hidden cloth; on Ariane 4 V36, a handkerchief left in a Viking engine pipe blocked water cooling to the gas-generator turbine, overheating and killing the engine at liftoff.
- **PROOF:** Scott Manley, "The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes", recounting the Ariane 4 V36 Viking engine cloth-in-water-pipe failure that led to serial-numbered shop cloths. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-119` — launch_vehicle_tvc_control_authority (`PRIMARY`)
- **DON'T:** NEVER assume positive thrust-to-weight ratio after an early engine shutdown guarantees safe ascent when core engines use single-axis gimbals.
- **WHEN:** When designing or evaluating engine-out controllability on multi-engine launch vehicles (such as Ariane 4's four single-axis-gimbaled Viking core engines with strap-on boosters).
- **WHY:** Losing one core engine removes one degree of freedom of gimbal control authority while creating severe off-center thrust; even though Ariane 4 V36 had 7 of 8 engines and cleared the tower to supersonic speeds, the remaining single-axis gimbals saturated within ~1 minute and forced vehicle destruction.
- **PROOF:** Scott Manley, "The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes", analyzing Ariane 4 flight V36's single-axis gimbal loss of control after one Viking engine shut down. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-121` — cryogenic_turbopump_fod_control (`PRIMARY`)
- **DON'T:** DO NOT clean propellant plumbing with plastic scouring pads without a high-temperature bake-out before turbopump integration.
- **WHEN:** When preparing internal feed lines upstream of tight-clearance expander-cycle turbopumps like the RL10.
- **WHY:** Tiny plastic fragments shed from scouring pads lodge in the tight gap between turbine blades and the pipe wall, creating frictional drag that slows or completely arrests slow-starting waste-heat-driven hydrogen turbopumps.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') detailing Centaur RL10 factory teardowns that found scouring-pad plastic fragments in engine plumbing. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-122` — launch_failure_root_cause_investigation (`PRIMARY`)
- **DON'T:** NEVER close a rocket engine failure investigation on a plausible assembly defect until you replicate the exact stall in ground testing.
- **WHEN:** When investigating an upper-stage engine startup failure after finding minor manufacturing contamination during teardown.
- **WHY:** Stopping at an unverified culprit like plastic scouring fragments led engineers to add a plumbing bake-out while missing a leaking check valve, causing the exact same RL10 startup stall to destroy the Hughes Galaxy 1R payload in August 1992.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') on the Centaur RL10 investigation that failed to prevent the August 1992 Hughes Galaxy 1R loss. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-123` — cryogenic_helium_chilldown_valving (`PRIMARY`)
- **DON'T:** DO NOT trust standard one-way check valves on cold helium chill-down exhaust ports without verifying zero air backflow under cryogenic operating conditions.
- **WHEN:** When purging and chilling down liquid-hydrogen upper-stage engines with cold helium prior to ignition.
- **WHY:** Under cryogenic operating conditions, imperfect one-way check valves allow ambient air to leak backward into the engine, where liquid-hydrogen temperatures freeze it into solid nitrogen and oxygen ice that jams the turbine blades.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') explaining how leaking chill-down check valves caused N2 and O2 ice formation inside RL10 turbopumps. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-125` — launch_vehicle_fastener_integrity (`PRIMARY`)
- **DON'T:** DO NOT neglect basic mechanical fastener torque and retention checks on main engine assemblies even after solving complex cryogenic anomalies.
- **WHEN:** When returning a launch vehicle to flight following major upper-stage propulsion redesigns and fixes.
- **WHY:** Tunnel vision on high-profile failure modes lets mundane hardware defects slip through; a single loose screw on the Atlas main engine caused engine underperformance and another launch failure on the very next mission after the RL10 valve fix.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') noting the Atlas launch immediately after the RL10 check-valve fix failed due to a loose screw. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-126` — orbital_station_departure_plumes (`PRIMARY`)
- **DON'T:** NEVER fire departure thrusters directly toward a space station or point rocket exhaust plumes at its solar arrays after undocking.
- **WHEN:** When separating a crewed spacecraft like Dragon 2 from an orbital station's international docking adapter inside its keep-out sphere.
- **WHY:** Station structures and solar panels are treated as fragile hardware; direct thruster impingement imparts excessive structural stress and potential damage, requiring passive spring separation and natural orbital drift before main engine burns.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') detailing Dragon 2's ISS departure keep-out spheres and plume constraints on solar panels. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-127` — orbital_rendezvous_recontact_avoidance (`PRIMARY`)
- **DON'T:** DO NOT initiate any orbital departure burn without verifying that start, midpoint, and end trajectories remain clear of the station across subsequent orbits.
- **WHEN:** When planning separation maneuvers from a forward docking port on an orbiting space station in low Earth orbit.
- **WHY:** Unlike terrestrial motion, accelerating forward in orbit lifts a spacecraft into a higher orbit where kinetic energy converts to potential energy, slowing orbital velocity so the vehicle loops up over the station and swings back toward a collision one orbit later.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') explaining how Dragon 2 pushing backward from the forward IDA rose above the ISS, slowed down, and curved back underneath. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-129` — spacecraft_deorbit_thruster_geometry (`PRIMARY`)
- **DON'T:** DO NOT execute a long primary deorbit burn with angled side-mounted thrusters when axial nose-cap thrusters can be pointed along the velocity vector.
- **WHEN:** When performing an ~11-minute, ~0.1 m/s^2 deorbit deceleration burn on a crew capsule whose side thrusters angle outward around the heat shield.
- **WHY:** Thrusters angled outward to clear the heat shield suffer cosine losses proportional to the thrust-angle offset, wasting propellant and reducing net deceleration compared to nose-mounted thrusters aligned directly with the flight path.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') explaining why Dragon 2 points nose-forward and fires four nose-cap thrusters instead of angled side thrusters for its 11-minute deorbit burn. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-130` — capsule_parachute_recovery_sequencing (`PRIMARY`)
- **DON'T:** DO NOT deploy main recovery parachutes before drogue chutes have slowed the capsule below ~150 mph, and DO NOT allow instantaneous main-chute inflation.
- **WHEN:** During atmospheric descent of a returning orbital capsule after surviving ~6 g peak reentry deceleration.
- **WHY:** Deploying main parachutes at supersonic/transonic reentry velocities or snapping them open instantaneously induces destructive deceleration spikes; staged drogue deceleration to ~150 mph followed by gradual main-chute inflation bounds g-loads.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') detailing Dragon 2's drogue chutes slowing descent to ~150 mph before releasing and letting four main chutes inflate gradually. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-131` — hypergolic_spacecraft_splashdown_hazmat (`PRIMARY`)
- **DON'T:** NEVER approach a splashed-down hypergolic spacecraft or any orange smoke near a rocket, and ignore selfie impulses inside Notice to Mariners hazard zones.
- **WHEN:** During ocean splashdown and recovery of capsules carrying abort propellants like nitrogen tetroxide (NTO) and monomethylhydrazine (MMH).
- **WHY:** Aborted-unused hypergolic propellants remain onboard after reentry; NTO and MMH are explosive, liquid toxic carcinogens, and orange smoke signals lethal oxidizer vapors that endanger any boaters breaching the hazard perimeter.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') warning against tourist boats crowding Dragon 2 after splashdown due to residual NTO/MMH SuperDraco propellants. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-132` — hypergolic_capsule_postflight_egress (`PRIMARY`)
- **DON'T:** DO NOT open crew hatches or allow personnel inside recovered hypergolic spacecraft cavities without sensor sniffing and full nitrogen purging.
- **WHEN:** After hoisting a hypergolic-propelled capsule onto a recovery vessel following splashdown.
- **WHY:** Residual nitrogen tetroxide or monomethylhydrazine vapors can accumulate in external or structural cavities post-flight; opening hatches before vapor-sniffer clearance and nitrogen purging risks exposing astronauts and recovery crew to toxic carcinogens.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') describing Dragon 2 recovery teams detecting trace hypergolic vapors during sniff checks and nitrogen-purging all cavities before crew egress. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-134` — electric_turbopump_harness_qualification (`PRIMARY`)
- **DON'T:** DO NOT rely on static ground continuity checks or resin potting compound alone to retain high-current motor connectors under launch vibration.
- **WHEN:** When qualifying electrical connectors feeding battery-powered propellant pump motors on orbital launch vehicles.
- **WHY:** A connection that tests solid on the ground can become intermittent under ascent vibration, spiking electrical resistance and generating enough heat to melt the plastic potting resin, unplugging the connector, cutting pump power, and shutting down the engine.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') summarizing Rocket Lab's flight failure investigation where vibration caused an intermittent connection to melt potting resin and disconnect the propellant pump motor. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-135` — liquid_rocket_high_pressure_oxidizer_lines (`PRIMARY`)
- **DON'T:** DO NOT fly high-pressure liquid oxygen lines downstream of turbopumps without sufficient margin against transient pressure spikes and rupture.
- **WHEN:** When transitioning a liquid-fueled rocket engine from low-pressure turbopump feed to high-pressure main combustion chamber operation.
- **WHY:** A rupture in the high-pressure LOX feed line stops oxidizer delivery to the combustion chamber while high-pressure RP-1 continues spraying, collapsing thrust completely while aerodynamic drag starves the engine.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') citing Virgin Orbit's first launch failure investigation where a high-pressure oxygen line ruptured seconds after ignition. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-002` — atmospheric_entry_edl (`ENCYC`)
- **DON'T:** DO NOT deploy parachutes or air brakes on a reentering crewed spacecraft before atmospheric drag slows it to subsonic speed.
- **WHEN:** Controlled Entry, Descent, and Landing (EDL) of crewed vehicles entering from orbital (7.8 km/s) or interplanetary (up to 12.5 km/s) velocities.
- **WHY:** Supersonic and hypersonic atmospheric compression and drag impose intense mechanical stress and aerodynamic heating that exceed decelerator structural limits until atmospheric dissipation slows the vehicle to subsonic flow.
- **PROOF:** Crewed EDL deceleration requirements following Earth LEO (7.8 km/s) and Stardust-class (12.5 km/s) entries ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-003` — atmospheric_entry_edl (`ENCYC`)
- **DON'T:** NEVER design an orbital or interplanetary reentry architecture that relies solely on retrorockets to cancel entry velocity.
- **WHEN:** Controlled deceleration from orbital (~7.8 km/s) or hyperbolic (~12.5 km/s) kinetic energy regimes.
- **WHY:** The kinetic energy at 7.8–12.5 km/s is too large to expend practically with retrorockets throughout reentry, leaving atmospheric drag dissipation as the only viable primary brake.
- **PROOF:** LEO (7.8 km/s) and Stardust probe (12.5 km/s) atmospheric entry energy budgets ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-004` — atmospheric_entry_edl (`ENCYC`)
- **DON'T:** DO NOT expose structures with low compressive strength to unshielded hypersonic atmospheric entry.
- **WHEN:** Objects traversing planetary entry interfaces (120 km Earth, 250 km Venus, 80 km Mars) at hypersonic speeds.
- **WHY:** Frontal gas compression and atmospheric drag generate severe aerodynamic heating and mechanical loading, causing ablative mass loss, explosive failure of low-compressive-strength bodies, or complete disintegration.
- **PROOF:** Hypersonic entry ablation, structural explosion, and disintegration behavior across planetary entry interfaces ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-005` — atmospheric_entry_edl (`ENCYC`)
- **DON'T:** NEVER apply Earth's 120 km entry interface altitude to EDL guidance or aerothermal initiation at Venus or Mars.
- **WHEN:** Multi-planet EDL trajectory planning and entry-interface trigger design for Earth, Venus, or Mars.
- **WHY:** Entry interface begins ~130 km higher at Venus (250 km) and ~40 km lower at Mars (80 km) than at Earth (120 km), so reusing Earth's threshold mis-times the onset of aerodynamic drag and compression heating.
- **PROOF:** Planetary entry interface altitudes: Earth 120 km (75 mi), Venus 250 km (160 mi), Mars 80 km (50 mi) ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-006` — atmospheric_entry_edl (`ENCYC`)
- **DON'T:** DO NOT model hypersonic reentry heating as primarily skin-friction drag while neglecting frontal gas compression.
- **WHEN:** Thermal protection analysis for objects entering planetary atmospheres at hypersonic velocities.
- **WHY:** Aerodynamic heating is caused mostly by compression of the atmosphere directly in front of the object rather than drag friction alone, so omitting frontal compression underestimates thermal ablation and structural failure risk.
- **PROOF:** Aerothermal heating physics during 7.8–12.5 km/s atmospheric entries (LEO and Stardust) ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-007` — attitude_and_orbit_control (`ENCYC`)
- **DON'T:** NEVER attempt to use reaction wheels to impart translational delta-v or counteract orbital decay.
- **WHEN:** Spacecraft orbit maintenance, station-keeping, or translational maneuvering.
- **WHY:** By conservation of angular momentum, varying an internal flywheel's spin speed only rotates the spacecraft about its center of mass and cannot produce any net translational force.
- **PROOF:** Reaction wheel conservation of angular momentum mechanics vs. spacecraft translation requirements ([source](https://en.wikipedia.org/wiki/Reaction_wheel))

### `SPACE-008` — attitude_and_orbit_control (`ENCYC`)
- **DON'T:** DO NOT command attitude control on a momentum-biased spacecraft assuming a perpendicular disturbance torque produces pure rotation about the torque axis.
- **WHEN:** Attitude control with a reaction wheel spinning at constant or near-constant high speed to store angular momentum (momentum bias).
- **WHY:** High stored angular momentum alters rotational dynamics so a disturbance torque perpendicular to the wheel's spin axis induces gyroscopic precession of that axis about a perpendicular axis rather than direct rotation about the torque axis.
- **PROOF:** SCISAT-1 pitch momentum-bias configuration (wheel spin axis parallel to orbit-normal vector) ([source](https://en.wikipedia.org/wiki/Reaction_wheel))

### `SPACE-010` — crew_cabin_fire_safety (`ENCYC`)
- **DON'T:** NEVER pressurize a crewed spacecraft cabin with a high-pressure pure oxygen atmosphere alongside combustible interior materials (such as nylon) and unisolated electrical wiring.
- **WHEN:** During ground rehearsal tests or crewed operations inside a pressurized spacecraft cabin.
- **WHY:** An electrical fault provides an ignition source that spreads explosively through nylon and other combustibles in high-pressure pure oxygen, turning a minor spark into an unsurvivable cabin conflagration within seconds.
- **PROOF:** Apollo 1 cabin fire during a launch rehearsal test at Cape Kennedy LC-34 on January 27, 1967, which killed Gus Grissom, Ed White, and Roger B. Chaffee and destroyed the command module. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-011` — crew_egress_mechanics (`ENCYC`)
- **DON'T:** NEVER equip a pressurized crewed spacecraft cabin with an inward-opening plug door hatch that cannot open against positive internal differential pressure.
- **WHEN:** During any pressurized cabin emergency where internal cabin pressure exceeds ambient exterior pressure.
- **WHY:** Internal cabin overpressure—amplified by thermal expansion during a fire—pins an inward-opening plug hatch tightly against its frame, blocking both crew egress and external rescue until catastrophic incapacitation occurs.
- **PROOF:** Apollo 1 (January 27, 1967), where rescue of the three trapped astronauts was prevented because the plug door hatch could not be opened against the cabin's internal pressure. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-012` — cryogenic_oxygen_storage (`ENCYC`)
- **DON'T:** NEVER place potentially combustible polymers (such as Teflon) or unverified/damaged electrical wire insulation inside a pressurized oxygen tank equipped with internal stirring mechanisms.
- **WHEN:** During preflight testing and in-flight routine stirring of spacecraft oxygen storage tanks containing internal wiring and polymer components.
- **WHY:** Electrical actuation of tank stirrers across damaged insulation ignites combustible materials such as Teflon in pure oxygen, causing an internal overpressure explosion that ruptures the tank.
- **PROOF:** Apollo 13 (April 1970), where a routine oxygen tank stir ignited damaged wire insulation inside the tank, and the review board faulted preflight tank testing and Teflon inside the tank. ([source](https://en.wikipedia.org/wiki/Apollo_13))

### `SPACE-013` — eclss_cross_module_compatibility (`ENCYC`)
- **DON'T:** NEVER design docked crewed spacecraft modules with physically incompatible carbon dioxide scrubber cartridges when one module may serve as an emergency lifeboat.
- **WHEN:** When crew must evacuate a disabled primary module into an attached secondary module for multi-day emergency return.
- **WHY:** Exhausting the lifeboat module's native scrubber supplies while compatible-chemistry cartridges in the primary module cannot fit its slots creates lethal CO2 accumulation unless crew and ground teams improvise adapters under time pressure.
- **PROOF:** Apollo 13 (April 1970), where the Lunar Module (rated for two crew for two days) had to sustain three crew for four days, requiring improvised mid-flight adaptation of Command Module CO2 scrubber cartridges. ([source](https://en.wikipedia.org/wiki/Apollo_13))

### `SPACE-017` — launch_pad_safety (`ENCYC`)
- **DON'T:** NEVER permit military or technical personnel to gather around a fuelled multi-stage rocket on the launch pad during pre-launch preparations.
- **WHEN:** On-pad troubleshooting or countdown preparations on a fuelled multi-stage ballistic missile or launch vehicle.
- **WHY:** Any inadvertent upper-stage ignition on the pad ruptures the fuelled first stage beneath it, triggering an immediate propellant fire and blast with lethal exposure for everyone standing near the pad (74 killed on site, 4 in hospital).
- **PROOF:** Nedelin catastrophe during prototype R-16 ICBM preparations at Baikonur Cosmodrome (24 October 1960, 78 deaths) ([source](https://en.wikipedia.org/wiki/Nedelin_catastrophe))

### `SPACE-018` — launch_pad_safety (`ENCYC`)
- **DON'T:** NEVER leave an upper-stage engine ignition path capable of firing while the stacked multi-stage vehicle stands fuelled on the launch pad.
- **WHEN:** Pre-launch pad checkout of a stacked, fuelled two-stage rocket or ICBM.
- **WHY:** Premature ignition of the second-stage engine blasts directly into and ruptures the fuelled first-stage propellant tanks below, causing a catastrophic launch-pad fire and explosion.
- **PROOF:** Prototype R-16 ICBM second-stage on-pad ignition rupturing the first stage in the Nedelin catastrophe (Baikonur, 1960) ([source](https://en.wikipedia.org/wiki/Nedelin_catastrophe))

### `SPACE-019` — launch_pad_test_operations (`ENCYC`)
- **DON'T:** NEVER classify a crewed spacecraft cabin test inside a pressurized pure-oxygen environment as non-hazardous or waive emergency rescue preparedness solely because the launch vehicle is unfueled.
- **WHEN:** During plugs-out or launch rehearsal tests with crew sealed inside a pressurized pure-oxygen capsule atop an unfueled booster.
- **WHY:** Treating propellant absence as equivalent to zero hazard eliminates rapid fire-suppression and rescue readiness, leaving ground crews incapable of extracting astronauts if a cabin electrical fire erupts.
- **PROOF:** Apollo 1 launch rehearsal test (AS-204, January 27, 1967), where poor emergency preparedness resulted directly from treating the unfueled-rocket test as non-hazardous. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-020` — launch_range_safety (`ENCYC`)
- **DON'T:** NEVER site un-evacuated civilian settlements or occupied launch-center facilities within the near-pad impact zone adjacent to a launch complex.
- **WHEN:** During orbital rocket liftoff and initial ascent before downrange clearance is achieved, especially under an early guidance-system failure.
- **WHY:** A guidance fault seconds after liftoff diverts the fully fueled launch vehicle directly onto adjacent terrain near the launch-complex perimeter, causing catastrophic ground impact and civilian fatalities if settlements or buildings lie within reach.
- **PROOF:** Intelsat 708 launch failure (February 15, 1996), where a Long March 3B guidance-system failure shortly after liftoff at XSLC caused the rocket to hit a hillside near the main gate, damaging center buildings, flattening Mayelin Village, and killing at least six people. ([source](https://en.wikipedia.org/wiki/Intelsat_708))

### `SPACE-021` — launch_vehicles_propulsion (`ENCYC`)
- **DON'T:** NEVER fly a clustered multi-engine rocket booster without conducting full-stage ground static-fire tests first.
- **WHEN:** Development of densely clustered liquid-propellant first stages with complex fuel feeder manifolds, such as the 30-engine NK-15 Block A (45 MN thrust) on the Soviet N1.
- **WHY:** Unverified interactions between the 30-engine cluster and fuel feeder lines remain hidden until liftoff, causing flight-regime failures including a catastrophic pad-area explosion on N1 flight 2 that disabled Baikonur Site 110 for 18 months.
- **PROOF:** Soviet N1 rocket Block A (four consecutive launch failures 1969–1972; second launch explosion disabling Baikonur Site 110 for 18 months) ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-022` — launch_vehicles_propulsion (`ENCYC`)
- **DON'T:** DO NOT rely solely on an automated opposite-engine shutdown controller to compensate for failure-prone engines in a 30-engine booster cluster.
- **WHEN:** Ascent of a clustered booster (N1 Block A) where individual engines are failure-prone and an analog KORD computer shuts down diametrically opposite engines to hold attitude.
- **WHY:** Symmetry-preserving shutdowns cannot contain systemic hazards in complex fuel feeder networks or cascading engine failures across a 30-engine cluster, leading to total mission loss on all four N1 launch attempts.
- **PROOF:** Soviet N1 Block A KORD analog shutdown computer across 30 NK-15 engines (0-for-4 flight record) ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-023` — launch_vehicles_thermal_limits (`ENCYC`)
- **DON'T:** NEVER launch Solid Rocket Boosters at ambient temperatures below their 40 °F qualified sealing limit.
- **WHEN:** Cold-weather launch commit decisions where ambient temperature (18 °F on STS-51-L) falls below SRB qualification (40 °F).
- **WHY:** Below the 40 °F thermal qualification boundary, the starboard Solid Rocket Booster O-ring seal fails under ascent loads, causing structural breakup of the orbiter 73 seconds after launch.
- **PROOF:** Space Shuttle Challenger (STS-51-L), 28 January 1986, KSC LC-39B (18 °F launch vs. 40 °F qualification; starboard SRB O-ring failure at T+73 s) ([source](https://en.wikipedia.org/wiki/STS-51-L))

### `SPACE-024` — liquid_propulsion_structural_dynamics (`ENCYC`)
- **DON'T:** NEVER leave liquid-propellant rocket engine combustion/thrust dynamics coupled in phase with flexible vehicle structural acceleration and propellant feedline pressure/flow oscillations.
- **WHEN:** During powered ascent of flexible-structure liquid-propellant launch vehicles experiencing combustion instability.
- **WHY:** Unstable combustion varies engine thrust, which modulates longitudinal acceleration on the flexible airframe; structural flexing alters propellant feedline pressure and flow rate into the engine, closing a self-exciting feedback loop that overstresses the vehicle frame.
- **PROOF:** Pogo oscillation phenomenon in liquid-propellant rocket engines, where coupled thrust, structural acceleration, and propellant flow fluctuations create dangerous longitudinal frame stress. ([source](https://en.wikipedia.org/wiki/Pogo_oscillation))

### `SPACE-026` — orbital_debris_and_mmod (`ENCYC`)
- **DON'T:** NEVER treat Space Surveillance Network tracked catalogues as a complete measure of orbital debris collision risk.
- **WHEN:** Conjunction screening and spacecraft MMOD shielding design in Earth orbit.
- **WHY:** Tracking catalogues only cover objects large enough and in trackable orbits, omitting ~900,000 pieces in the 1–10 cm range and >128 million sub-centimeter fragments capable of damaging or destroying crewed and uncrewed spacecraft.
- **PROOF:** ESA Space Environment tracked count (40,230 objects, April 2025) vs. 2019 MMOD estimates (>128 million <1 cm; ~900,000 1–10 cm) ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-027` — orbital_debris_and_mmod (`ENCYC`)
- **DON'T:** DO NOT assume debris in high-apogee Molniya orbits is reliably tracked by Northern Hemisphere surveillance sensors.
- **WHEN:** Space situational awareness and collision-avoidance screening for Molniya-orbit payloads and derelict stages.
- **WHY:** Debris in Molniya orbits can pass too high above the Northern Hemisphere to be tracked by Space Surveillance Networks, creating uncatalogued collision hazards invisible to standard screening.
- **PROOF:** Kosmos Oko series debris tracking limitations in Molniya orbits ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-028` — orbital_debris_and_mmod (`ENCYC`)
- **DON'T:** NEVER vent liquids, unburned solid-rocket motor particles, or paint-shedding coatings in orbit assuming low-mass particulates are benign.
- **WHEN:** Spacecraft operations, solid rocket motor burns, fluid venting, and surface aging in near-Earth orbit.
- **WHY:** Expelled liquids solidify, unburned solid-rocket particles persist, and paint flecks detach into untrackable MMOD projectiles that impose unpriced, destructive collision risk as a negative externality on other spacecraft.
- **PROOF:** MMOD hypervelocity debris population and negative-externality risk documented in ESA Space Environment assessments ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-029` — orbital_debris_dynamics (`ENCYC`)
- **DON'T:** NEVER allow resident object density in low Earth orbit (LEO) to exceed the critical collisional-cascading threshold.
- **WHEN:** In congested low Earth orbit altitude shells where cumulative spacecraft and fragment spatial density drives non-negligible mutual collision probabilities.
- **WHY:** Mutual hypervelocity impacts shatter intact bodies into clouds of secondary fragments, triggering a self-sustaining ablation cascade that grows debris exponentially and can render orbital regions unusable for generations.
- **PROOF:** Kessler syndrome modeling (proposed by Donald J. Kessler and Burton G. Cour-Palais in 1978), warning that excessive LEO debris density threatens satellites, space missions, and the International Space Station. ([source](https://en.wikipedia.org/wiki/Kessler_syndrome))

### `SPACE-030` — orbital_debris_dynamics (`ENCYC`)
- **DON'T:** NEVER rely solely on halting new space-debris emissions to stabilize an already unstable low Earth orbit debris environment.
- **WHEN:** Once a LEO orbital shell has crossed into collisional instability where existing cataloged objects sustain mutual impact rates.
- **WHY:** Collisions among already-orbiting objects generate new fragments faster than natural atmospheric drag removes them from orbit, causing net debris growth even with zero new launches or releases.
- **PROOF:** Donald J. Kessler's 2009 modeling assessment, showing the LEO debris environment had already become unstable such that eliminating past debris sources alone would fail to prevent small-debris growth. ([source](https://en.wikipedia.org/wiki/Kessler_syndrome))

### `SPACE-031` — orbital_mechanics (`ENCYC`)
- **DON'T:** NEVER place an unpropelled spacecraft in a circular Earth orbit below ~150 km altitude expecting it to complete one full revolution.
- **WHEN:** Unpropelled circular Earth orbit insertion or post-cutoff coast below ~150 km altitude.
- **WHY:** Atmospheric drag absorbs orbital energy continuously around the orbit, shrinking periapsis so rapidly that the object burns, explodes, or breaks up in the atmosphere before completing a single revolution.
- **PROOF:** Earth Low Earth Orbit atmospheric drag circular survival floor (~150 km / 93 mi) ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-032` — orbital_mechanics (`ENCYC`)
- **DON'T:** NEVER set an unpropelled elliptical Earth orbit's perigee below ~90 km altitude if the vehicle must survive one revolution.
- **WHEN:** Unpropelled elliptical Earth orbits during insertion, aeropass, or orbital decay.
- **WHY:** Below a 90 km perigee, atmospheric drag strips enough orbital energy during periapsis passage that the vehicle burns up or breaks apart in the atmosphere before completing one elliptical revolution.
- **PROOF:** Earth elliptical orbit atmospheric drag perigee floor (~90 km / 56 mi) ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-033` — orbital_mechanics (`ENCYC`)
- **DON'T:** DO NOT omit drag-compensation or reboost budgets for multi-orbit spacecraft operating in Low Earth Orbit.
- **WHEN:** Multi-period satellite missions in Low Earth Orbit subject to fluid friction (atmospheric drag), gravitational anomalies, or electromagnetic energy absorption.
- **WHY:** Energy-absorbing forces steadily reduce periapsis distance over successive orbital periods; left unchecked, decay terminates the orbit through atmospheric heating, explosion, or breakup.
- **PROOF:** Low Earth Orbit atmospheric drag, gravitational anomaly, and electromagnetic orbital decay mechanics ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-034` — orbital_rendezvous_crew_safety (`ENCYC`)
- **DON'T:** NEVER commit astronauts to atmospheric reentry aboard a crew capsule after orbital-approach thruster malfunctions without an independent, certified backup return spacecraft.
- **WHEN:** When a crewed spacecraft suffers propulsion or attitude-thruster malfunctions during ISS rendezvous and proximity operations.
- **WHY:** Degraded thruster reliability compromises safe deorbit and reentry attitude control, forcing mission managers to return the vehicle uncrewed and stranding astronauts in orbit unless a separate vehicle can retrieve them.
- **PROOF:** Boeing Starliner Crew Flight Test (June 2024), where approach thruster malfunctions at the ISS forced NASA to return Starliner uncrewed in September 2024 and bring astronauts Sunita Williams and Barry Wilmore home on SpaceX Dragon in March 2025, resulting in a Type A mishap. ([source](https://en.wikipedia.org/wiki/Boeing_Starliner))

### `SPACE-035` — planetary_edl_propulsion (`ENCYC`)
- **DON'T:** NEVER permit planetary descent engine cutoff logic to terminate thrust prior to verified surface touchdown.
- **WHEN:** During the powered terminal descent phase of planetary Entry, Descent, and Landing (EDL) prior to physical ground contact.
- **WHY:** Cutting off retro-propulsion while the lander is still airborne drops the vehicle into unpowered free-fall, causing it to strike the planetary surface at lethal high velocity.
- **PROOF:** Mars Polar Lander (December 3, 1999, US$165 million mission), lost at Planum Australe after post-mortem analysis identified premature engine firing termination before surface contact as the most likely cause. ([source](https://en.wikipedia.org/wiki/Mars_Polar_Lander))

### `SPACE-036` — planetary_lander_deployment (`ENCYC`)
- **DON'T:** NEVER stow or mount a planetary lander's communications antenna underneath multi-petal deployable solar panels whose partial deployment can obstruct the RF path.
- **WHEN:** Following planetary Entry, Descent, and Landing (EDL) when an automated surface lander executes sequential petal deployment to expose power and RF hardware.
- **WHY:** If any overlying solar panel jams during deployment, it physically shields the underlying communications antenna, leaving an otherwise intact and functional lander permanently unable to transmit or receive commands.
- **PROOF:** Beagle 2 (Mars Express mission, December 25, 2003), which landed intact on Mars as later confirmed by MRO HiRISE imagery in 2015, but two of four solar panels failed to deploy and blocked its antenna. ([source](https://en.wikipedia.org/wiki/Beagle_2))

### `SPACE-037` — propulsion_cryogenics (`ENCYC`)
- **DON'T:** NEVER allow liquefied-gas rocket fuels such as liquid hydrogen or LNG to warm above their cryogenic storage temperatures.
- **WHEN:** Pre-launch storage and spaceflight feed of liquefied-gas fuels in rocket engines and cryogenic aircraft/spacecraft systems.
- **WHY:** Cryogenic fuels require extremely low temperatures to remain in a liquid state; losing cryogenic cooling prevents maintaining the dense liquid phase required by liquid-fuel feed systems.
- **PROOF:** Saturn V cryogenic liquid-hydrogen propulsion and Tupolev Tu-155 LNG cryogenic fuel system ([source](https://en.wikipedia.org/wiki/Cryogenic_fuel))

### `SPACE-039` — space_optics_metrology (`ENCYC`)
- **DON'T:** NEVER launch a large orbital optical telescope without verifying that primary mirror grinding is free of spherical aberration.
- **WHEN:** During ground optical fabrication and pre-launch acceptance verification of diffraction-limited spaceborne telescope mirrors.
- **WHY:** An incorrectly ground primary mirror introduces spherical aberration that severely degrades focal image quality across instruments; once in orbit, physical re-grinding is impossible and only costly crewed corrective-optics installation can restore performance.
- **PROOF:** Hubble Space Telescope (launched on STS-31 in 1990 with an incorrectly ground 2.4 m primary mirror exhibiting spherical aberration, requiring the STS-61 Space Shuttle servicing mission in 1993 to correct the optics). ([source](https://en.wikipedia.org/wiki/Hubble_Space_Telescope))

### `SPACE-040` — space_radiation_environment (`ENCYC`)
- **DON'T:** DO NOT operate satellites with unshielded sensitive electronics on orbits that spend significant time between 640 km and 58,000 km altitude.
- **WHEN:** Earth orbits dwelling near or within the inner/outer Van Allen radiation belts (640–58,000 km altitude).
- **WHY:** Earth's magnetic field traps energetic solar-wind electrons, protons, and alpha particles in this belt zone, exposing unshielded sensitive spacecraft components to damaging radiation over prolonged residence times.
- **PROOF:** Van Allen radiation belt measurements (1958) and satellite shielding requirements vs. rapid Apollo transit doses ([source](https://en.wikipedia.org/wiki/Van_Allen_radiation_belt))

### `SPACE-041` — space_radiation_environment (`ENCYC`)
- **DON'T:** NEVER assume Earth's trapped-particle environment consists solely of two static Van Allen radiation belts when sizing orbital radiation margins.
- **WHEN:** Long-duration satellite radiation budgeting within the 640–58,000 km magnetospheric zone.
- **WHY:** Dynamic solar-wind and magnetospheric interactions can generate a transient third radiation belt that persists for weeks, altering trapped particle fluxes beyond static two-belt models.
- **PROOF:** Van Allen Probes discovery of a transient third radiation belt persisting for four weeks in 2013 ([source](https://en.wikipedia.org/wiki/Van_Allen_radiation_belt))

### `SPACE-043` — spacecraft_power_eclss_coupling (`ENCYC`)
- **DON'T:** NEVER co-locate Service Module oxygen tanks without blast isolation or couple breathing air, fuel-cell electrical power, and propulsion exclusively to a single vulnerable tank bay without independent lifeboat reserves.
- **WHEN:** During deep-space or translunar flight when a spacecraft relies on Service Module oxygen stores for both crew respiration and fuel-cell power generation.
- **WHY:** An explosion in one oxygen tank breaches its paired tank and vents all Service Module oxygen to vacuum, simultaneously killing electrical power, propulsion, and Command Module life support and forcing a mission abort.
- **PROOF:** Apollo 13 (April 11–17, 1970), where a single oxygen tank explosion vented both Service Module oxygen tanks to space, disabling SM propulsion, electrical power, and life support and forcing Command Module shutdown. ([source](https://en.wikipedia.org/wiki/Apollo_13))

## Tier A — Empirical Failure Modes & Postmortems (42)

### `SPACE-051` — spacecraft_ground_handling (`PRIMARY`)
- **DON'T:** NEVER rotate or reposition an integrated spacecraft on a factory turnover fixture without a documented pre-move fastener verification.
- **WHEN:** During assembly, integration, and testing (AIT) when turning flight spacecraft hardware from vertical to horizontal orientations on ground support equipment.
- **WHY:** Undocumented removal of hold-down bolts leaves the flight structure mechanically unrestrained on its mounting fixture; rotating the fixture into a horizontal attitude causes the spacecraft to tip off onto the factory floor, inflicting major structural and instrument damage.
- **PROOF:** NOAA-N Prime Mishap Board investigation (Lockheed Martin Sunnyvale factory, September 6, 2003, where 24 hold-down bolts had been removed without documentation prior to rotation) ([source](https://space.stackexchange.com/questions/1783/was-the-noaa-n-prime-satellite-really-dropped-on-the-floor))

### `SPACE-052` — contingency_rescue_operations (`PRIMARY`)
- **DON'T:** DO NOT mount an accelerated crew-rescue launch using a sister vehicle before isolating and mitigating the ascent-debris hazard that crippled the stranded vehicle.
- **WHEN:** When a crewed spacecraft suffers suspected critical thermal-protection damage during ascent and planners evaluate rushing a second launch vehicle from the pad for on-orbit retrieval.
- **WHY:** Launching a sister vehicle on an accelerated schedule with modified flight software leaves the underlying ascent-debris mechanism (such as External Tank foam shedding) unfixed, exposing the rescue crew to the exact same catastrophic damage mode while the original vehicle's damage extent remains unverified.
- **PROOF:** Columbia Accident Investigation Board (CAIB) Report Section 6.4 "Possibility of Rescue or Repair" and Appendix D-13 "STS-107 In-flight Options Assessment" (Atlantis rescue feasibility study) ([source](https://space.stackexchange.com/questions/10546/what-would-nasa-have-done-if-they-knew-columbia-was-catastrophically-damaged))

### `SPACE-053` — mishap_evidence_preservation (`PRIMARY`)
- **DON'T:** DO NOT allow Mission Control personnel to exit the control room or dispose of physical notes and trash during a loss-of-vehicle contingency before area security is enforced.
- **WHEN:** Immediately upon declaration of an in-flight spacecraft contingency or vehicle loss inside a mission operations center.
- **WHY:** Uncontrolled departures or routine housekeeping discard ephemeral console notes, printouts, and even trash alongside unarchived operational artifacts, permanently destroying forensic evidence needed by the mishap investigation board.
- **PROOF:** NASA Shuttle Flight Control Operations Handbook, Standard Operation Procedure 2.8 (JSC Contingency Plan, Table 2.8-2 Item 11 "Ensure area security", invoked during the 2003 STS-107 Columbia breakup) ([source](https://space.stackexchange.com/questions/38018/during-the-space-shuttle-columbia-disaster-of-2003-why-did-the-flight-director))

### `SPACE-055` — ground_transport_tribology (`PRIMARY`)
- **DON'T:** DO NOT transport lubricated deployable spacecraft mechanisms across long distances by road without re-verifying or re-applying dry lubricants prior to launch.
- **WHEN:** When precision deployable antennas or articulated mechanisms undergo cross-country truck shipment to a launch site, particularly across repeated round-trips caused by launch delays.
- **WHY:** Sustained road vibration during cross-country trucking wears away or displaces lubricant on stowed deployment joints and actuators; once in space, unlubricated friction causes the mechanism to bind and fail to unfurl, permanently degrading high-rate communications.
- **PROOF:** NASA JPL Galileo High-Gain Antenna (HGA) deployment failure following 1985-1989 cross-country truck shipments between JPL and Kennedy Space Center after the Challenger delay ([source](https://space.stackexchange.com/questions/44058/have-any-satellites-been-lost-or-damaged-on-their-way-to-the-launch-site-ground))

### `SPACE-056` — flight_test_instrumentation (`PRIMARY`)
- **DON'T:** DO NOT remove onboard flight-test structural data recorders solely for mass savings when real-time downlink telemetry omits high-rate strain and thermal sensor channels.
- **WHEN:** During fleet transitions from early flight-test vehicles to routine operational supply missions where mass margins are tight.
- **WHY:** Operational telemetry downlinks lack the bandwidth to transmit hundreds of ascent and reentry strain gauges and temperature probes; removing the onboard recorder eliminates the sole source of forensic structural and thermal failure data if the vehicle is lost, even though a non-hardened recorder can still survive breakup.
- **PROOF:** Space Shuttle Columbia STS-107 MADS (Modular Auxiliary Data System) / OEX (Orbiter EXperiments) magnetic-tape recorder recovery, which was the sole orbiter recorder and slated for post-flight removal to save weight ([source](https://space.stackexchange.com/questions/30677/do-rockets-launch-vehicles-or-spacecraft-contain-a-black-box))

### `SPACE-057` — launch_campaign_integration (`PRIMARY`)
- **DON'T:** NEVER perform a pad static-fire test with a live flight payload integrated onto the launch vehicle merely to save pad rollback and restacking time.
- **WHEN:** During pre-launch static-fire campaigns close to T-0 when ground crews face schedule pressure to avoid lowering, destacking, and re-elevating the rocket.
- **WHY:** Skipping the conservative sequence of static-firing with a mass simulator or bare vehicle and stacking afterward saves only one to two days of pad operations while exposing an irreplaceable multi-million-dollar spacecraft to total destruction if propellant loading or engine ignition anomalies occur.
- **PROOF:** SpaceX Falcon 9 AMOS-6 pad explosion during pre-launch static-fire preparations with the flight satellite mounted on the vehicle ([source](https://space.stackexchange.com/questions/18020/why-was-amos-6-mounted-on-the-rocket-for-a-test-fire))

### `SPACE-060` — cryogenic_propellant_loading (`PRIMARY`)
- **DON'T:** DO NOT execute ad-hoc manual valve workarounds during cryogenic tanking without independent propellant-mass accounting prior to terminal countdown.
- **WHEN:** During External Tank liquid-oxygen (LOX) loading operations when ground operators bypass or troubleshoot a malfunctioning propellant-loading valve.
- **WHY:** Workaround valve lineups can silently back-flow or drain thousands of kilograms of oxidizer out of the flight tank without triggering an immediate abort; if subtle off-nominal telemetry indications are ignored late in terminal count, the vehicle can lift off too short on oxidizer to reach orbit, forcing an ascent abort.
- **PROOF:** STS-061C External Tank LOX loading incident (14,000 lbm / 6,350 kg of O2 inadvertently drained during a valve workaround, caught only after a T-30 s recycle to T-20 minutes) ([source](https://space.stackexchange.com/questions/61049/what-were-the-most-impactful-non-fatal-failures-on-sts-missions))

### `SPACE-061` — propulsion_pad_abort (`PRIMARY`)
- **DON'T:** DO NOT ignore sluggish fuel-valve actuation during staggered multi-engine ignition sequences on the pad, and do not assume engine-controller shutdown isolates propellant leaks.
- **WHEN:** During pre-liftoff staggered engine startup and automatic pad-abort shutdown sequences on multi-engine liquid-hydrogen launch vehicles.
- **WHY:** When the first engine's Main Fuel Valve moves sluggishly and triggers an automated controller shutdown while subsequent engines have already entered startup, hydrogen continues leaking past the sluggish valve and ignites on the pad, creating an active fire hazard and acute uncertainty over crew egress safety.
- **PROOF:** STS-041D pad abort (SSME 3 sluggish Main Fuel Valve shutdown during SSME 2 startup, leaking hydrogen and causing a pad fire with crew aboard) ([source](https://space.stackexchange.com/questions/61049/what-were-the-most-impactful-non-fatal-failures-on-sts-missions))

### `SPACE-062` — spacecraft_attitude_jitter (`PRIMARY`)
- **DON'T:** DO NOT spin up or brake internal spacecraft mechanical recorders during precision optical imaging in zero-gravity without synchronized thruster counter-torques.
- **WHEN:** During low-light planetary flyby imaging on three-axis-stabilized deep-space probes equipped with internal start-stop Digital Tape Recorders (DTR).
- **WHY:** In a zero-gravity environment, angular-momentum changes from starting and stopping tape-recorder reels couple directly into the spacecraft bus, adding rotational jitter onto the attitude control system's natural limit-cycle motion and smearing long-exposure frames unless flight software fires offsetting thruster pulses.
- **PROOF:** Voyager Neptune Travel Guide (PDF p. 140) and 1973 NASA frame-imaging report documenting flight-software thruster counter-firings for DTR start/stop smear compensation at Uranus and Neptune ([source](https://space.stackexchange.com/questions/10223/did-the-designers-of-voyager-neglect-the-angular-momentum-of-the-tape-recorders))

### `SPACE-063` — propulsion_telemetry_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT treat an RS-25 Major Component Failure (MCF) status flag in the Engine Status Word as either an immediate Engine Limit Exceeded abort or a self-contained root-cause diagnosis.
- **WHEN:** When monitoring Vehicle Data Table (VDT) telemetry from Space Shuttle Main Engine / RS-25 controllers during hot-fire tests or ascent.
- **WHY:** The MCF bit aggregates diverse non-catastrophic faults—from redundant electronics, command voting channels, and sensor qualification failures to purge issues and Thrust Limiting mode—without identifying which subsystem faulted or necessarily precluding continued engine operation, unlike the separate Engine Limit Exceeded state.
- **PROOF:** Space Launch System (SLS) core-stage Green Run hot-fire test termination at ~50 s ("MCF on Engine 4") and RS-25 Vehicle Data Table Engine Status Word (ESW) 3-level Self-Test Status specification ([source](https://space.stackexchange.com/questions/49655/what-is-a-major-component-failure-referred-to-in-news-reports-about-the-unsucc))

### `SPACE-064` — mishap_root_cause_analysis (`PRIMARY`)
- **DON'T:** NEVER close out a cryogenic-tank insulation shedding investigation by blaming technician application defects without testing cyclic thermal-loading physics.
- **WHEN:** After external cryogenic tank foam detaches during ascent and post-mishap teams inspect manufacturing workmanship at the tank fabrication facility.
- **WHY:** Retraining technicians and enforcing exhaustive defect-free foam application fails to prevent repeat shedding if the true mechanism is cryogenic propellant filling thermal cycles cracking multi-layer foam assemblies, causing massive foam loss to recur on the very next return-to-flight launch.
- **PROOF:** STS-107 Columbia foam-shedding misdiagnosis (blaming Michoud foam technicians before STS-114 Discovery shed another massive chunk of multi-layer foam due to cryogenic tanking thermal cycles, per Wayne Hale) ([source](https://space.stackexchange.com/questions/63498/has-the-cause-of-a-rocket-failure-ever-been-mis-identified-such-that-another-la))

### `SPACE-067` — srb_thrust_asymmetry_control (`PRIMARY`)
- **DON'T:** DO NOT assume a side-wall solid rocket booster breach is survivable merely because the plume vents away from tanks and struts.
- **WHEN:** During powered ascent of a multi-booster launch vehicle experiencing a growing SRB casing leak and diverging chamber pressures.
- **WHY:** As the breach enlarges, diverging SRB chamber pressures generate axial thrust mismatch (certified only to 85 klbf steady state on Shuttle SRBs) that combines with lateral vent force to saturate TVC gimbals against their hard stops and cause uncontrollable rotation.
- **PROOF:** Rogers Commission Report SRB chamber-pressure divergence plot and 85 klbf steady-state thrust mismatch certification limit (Challenger outboard-breach analysis) ([source](https://space.stackexchange.com/questions/44239/challenger-hypothetical-what-if-the-srb-breach-faced-outboard))

### `SPACE-079` — orbital_debris_policy_modeling (`PRIMARY`)
- **DON'T:** NEVER model LEO debris evolution or 25-year PMD policies assuming static launch allocations without endogenous orbital-shell substitution.
- **WHEN:** When projecting multi-shell LEO debris populations under fragmentation shocks, falling launch costs, or new disposal mandates.
- **WHY:** Commercial, civil government, and defense operators reallocate new launches across orbital shells as relative shell characteristics, launch prices, and peer congestion shift, inducing materially different debris distributions than models without behavioral substitution channels.
- **PROOF:** An integrated debris environment assessment model (arXiv:2205.05205v1), combining 2007-2020 launch and environment data with a Particle-in-a-Box model and two-stage budgeting shell-choice model ([source](http://arxiv.org/abs/2205.05205v1))

### `SPACE-080` — constellation_astronomical_interference (`PRIMARY`)
- **DON'T:** NEVER rely on geographically remote observatory sites or LEO space-telescope placement to escape satellite constellation optical and radio interference.
- **WHEN:** When siting optical or radio astronomy facilities, planetary defense surveys, or space-based telescopes operating in low Earth orbit.
- **WHY:** LEO constellations have global coverage that leaves no location on Earth uncontaminated, reflecting sunlight onto optical instruments and radiating into radio observatory bands across both ground-based facilities and LEO-hosted space telescopes.
- **PROOF:** Call to Protect the Dark and Quiet Sky from Harmful Interference by Satellite Constellations (arXiv:2412.08244v2) ([source](http://arxiv.org/abs/2412.08244v2))

### `SPACE-081` — orbital_capacity_stability (`PRIMARY`)
- **DON'T:** NEVER evaluate LEO orbital capacity solely from aggregate launch volume without computing shell-distribution equilibrium stability and perturbation bounds.
- **WHEN:** When assessing multi-shell LEO congestion across active satellites, derelict spacecraft, and debris near Kessler instability thresholds.
- **WHY:** In three-species source-sink dynamics (MOCAT-3), the launch-rate distribution across shells alters equilibrium stability and shrinks the maximum debris perturbation the orbit can absorb before transitioning into runaway Kessler syndrome.
- **PROOF:** A Dynamical Systems Analysis of the Effects of the Launch Rate Distribution on the Stability of a Source-Sink Orbital Debris Model (arXiv:2212.01000v1, MOCAT-3) ([source](http://arxiv.org/abs/2212.01000v1))

### `SPACE-082` — satellite_cybersecurity_risk (`PRIMARY`)
- **DON'T:** NEVER rely on static, time-invariant cybersecurity risk scores to schedule critical satellite maneuvers or allocate spacecraft defensive resources.
- **WHEN:** When performing mission security risk assessments across changing orbital regimes, tightening power margins, and degrading space weather conditions.
- **WHY:** Satellite exposure shifts continuously with orbital position, power budget constraints, and space environment deterioration, causing identical cyber exploits to inflict far greater mission damage during critical maneuvers than during routine operations.
- **PROOF:** Temporal Risk on Satellites (arXiv:2608.20575v1) ([source](http://arxiv.org/abs/2608.20575v1))

### `SPACE-083` — orbital_debris_economics (`PRIMARY`)
- **DON'T:** NEVER assume internalizing external collision costs via launch fees or slot pricing alone prevents runaway Kessler syndrome in Earth orbit.
- **WHEN:** When designing market-based orbital congestion pricing or regulatory internalization mechanisms under endogenous satellite launch incentives.
- **WHY:** Dynamic physico-economic modeling demonstrates that even when operators internalize the marginal collision risk each launch imposes on all other satellites, autocatalytic debris generation can still drive the orbital environment into runaway Kessler collapse.
- **PROOF:** The Economics of Orbit Use: Open Access, External Costs, and Runaway Debris Growth (arXiv:2202.07442v2) ([source](http://arxiv.org/abs/2202.07442v2))

### `SPACE-084` — kessler_onset_calibration (`PRIMARY`)
- **DON'T:** NEVER treat a deterministic Kessler syndrome onset date as robust without sweeping sensitivity across autocatalytic debris growth parameters.
- **WHEN:** When forecasting orbital usability horizons or setting multi-decade debris remediation deadlines with coupled economic-physical models.
- **WHY:** Once economic launch incentives are coupled to endogenous collision risk, the predicted onset of runaway debris growth spans 2040 to 2184 in baseline calibration depending heavily on small calibration differences in autocatalytic debris growth parameters.
- **PROOF:** The Economics of Orbit Use: Open Access, External Costs, and Runaway Debris Growth (arXiv:2202.07442v2), showing calibrated onset spanning 2040 to 2184 ([source](http://arxiv.org/abs/2202.07442v2))

### `SPACE-085` — orbital_collision_risk_features (`PRIMARY`)
- **DON'T:** NEVER prioritize radar cross-section size or instantaneous orbital velocity over apogee and orbital period when triaging systemic Kessler risk.
- **WHEN:** When analyzing Space-Track Two-Line Element (TLE) catalogs and historical collision records to rank orbital debris threats by altitude regime.
- **WHY:** Correlation mining of 2004-2023 Space-Track TLE and collision data shows apogee and orbital period correlate most strongly with Kessler risk due to high-orbit navigational constraints, whereas velocity and RCS size show negligible direct correlation with collision incidence.
- **PROOF:** Chain Reactions in Space: Analyzing the Impact of Satellite Collisions and Debris Accumulation (arXiv:2512.22429v1) ([source](http://arxiv.org/abs/2512.22429v1))

### `SPACE-086` — active_debris_removal_control (`PRIMARY`)
- **DON'T:** NEVER deploy non-robust nominal attitude controllers on CubeSat tugs docked to decommissioned satellites with flexible appendages.
- **WHEN:** When stabilizing and detumbling uncooperative derelict satellites using attached CubeSats equipped with staged ion electrospray engines.
- **WHY:** Coupling CubeSat actuators to an uncooperative target with multiple flexile appendages introduces severe dynamic inertia and structural uncertainty, requiring robust control synthesis such as mu-synthesis to maintain attitude stability.
- **PROOF:** Control of Decommissioned Satellites and Space Debris Using CubeSats with Ion Electrospray Engines (arXiv:2608.30215v1) ([source](http://arxiv.org/abs/2608.30215v1))

### `SPACE-087` — sub_catastrophic_debris_threshold (`PRIMARY`)
- **DON'T:** NEVER treat 1 cm-scale orbital debris as non-catastrophic to active spacecraft or spent upper stages during shielding and conjunction planning.
- **WHEN:** When evaluating orbital collision lethality, debris catalog completeness, and optical survey detection limits for satellites and upper stages.
- **WHY:** Even a small 1 cm hypervelocity debris particle carries sufficient kinetic energy to trigger catastrophic breakup of a parent spacecraft or upper stage into hundreds of newly trackable fragments.
- **PROOF:** Space Debris -- Optical Measurements (arXiv:2012.12549v1) ([source](http://arxiv.org/abs/2012.12549v1))

### `SPACE-088` — spacecraft_seu_detection (`PRIMARY`)
- **DON'T:** NEVER rely solely on reactive post-event SEU detection that lags bit-flip occurrence by hours in flight-critical spacecraft memory.
- **WHEN:** When operating semiconductor memory aboard space vehicles exposed to ionizing space radiation environments.
- **WHY:** Standard SEU detection only flags upsets several hours after occurrence, leaving corrupted flight memory unmitigated across that latency window unless proactive orbital-position prediction (such as CREMER) anticipates upsets in advance.
- **PROOF:** A Machine Learning Approach to Predicting Single Event Upsets (arXiv:2310.05878v1, CREMER) ([source](http://arxiv.org/abs/2310.05878v1))

### `SPACE-089` — cmos_interconnect_radiation_hardening (`PRIMARY`)
- **DON'T:** NEVER substitute tungsten (W) for copper (Cu) in CMOS local interconnects when assuming neutrons below 4 MeV are below the SEU threshold.
- **WHEN:** When designing or qualifying CMOS semiconductor memory exposed to 1-14 MeV neutron radiation environments in aerospace electronics.
- **WHY:** Geant4 rectangular parallelepiped simulations show that tungsten local metallization reacts with neutrons below 4 MeV to generate secondary alpha particles that trigger SEUs, whereas copper structures do not exhibit this sub-4 MeV secondary-alpha upset mechanism.
- **PROOF:** The effect of heavy metal in CMOS on neutron induced single event upset simulated with Geant4 (arXiv:1505.00852v1) ([source](http://arxiv.org/abs/1505.00852v1))

### `SPACE-090` — radiation_hardened_dnn_inference (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on software-level DNN robustness training to protect onboard neural inference from hardware single event upsets.
- **WHEN:** When deploying floating-point deep neural networks (such as ResNet) on safety- or security-sensitive processors exposed to SEU bit flips.
- **WHY:** Hardware SEU-induced parameter perturbations (SIPP) flip sensitive floating-point weight bits unevenly across network layers and depths, degrading ResNet accuracy by 28% unless targeted hardware/bit-level SRAM remedies (0.24-bit overhead per parameter, reducing loss to 0.27%) are applied.
- **PROOF:** When Single Event Upset Meets Deep Neural Networks: Observations, Explorations, and Remedies (arXiv:1909.04697v1) ([source](http://arxiv.org/abs/1909.04697v1))

### `SPACE-091` — space_debris_radar_waveforms (`PRIMARY`)
- **DON'T:** DO NOT deploy nested Barker-coded pulsed waveforms instead of amplitude-modulated chirps for orbital space debris radar detection with digital matched filtering.
- **WHEN:** When operating a pulsed space-debris tracking radar (e.g., 10 ns amplitude-modulated pulse synthesis) against high-velocity orbital targets producing strong Doppler shifts and requiring fine range separation.
- **WHY:** Under digital matched filtering, nested Barker codes exhibit worse Doppler-shift resilience, coarser range resolution, and a higher peak-to-sidelobe ratio than amplitude-modulated chirps, causing Doppler-induced correlation loss and high range sidelobes that degrade or mask weak debris returns.
- **PROOF:** Design of pulsed waveforms for space debris detection with ATLAS (arXiv:2107.02311v1): experimental receiver tests and simulations at 10 ns pulse resolution confirmed amplitude-modulated chirps outperform nested Barker codes in Doppler resilience, range resolution, and peak-to-sidelobe ratio. ([source](http://arxiv.org/abs/2107.02311v1))

### `SPACE-092` — laser_ranging_interferometry_radiation (`PRIMARY`)
- **DON'T:** NEVER treat raw LEO inter-satellite Laser Ranging Interferometer (LRI) phase measurements as immune to radiation transients or omit template-based SEU subtraction before Earth mass-distribution recovery.
- **WHEN:** When processing near-infrared inter-satellite phase observables from a low-Earth-orbit Laser Ranging Processor (LRP) for precision gravity/mass-distribution missions like GRACE Follow-On.
- **WHY:** Radiation-induced Single Event Upsets (SEUs) inside the LRP phase measurement pipeline inject discrete phase disturbances into the ranging data (29 events observed over four years of GRACE-FO LRI operation); leaving them unmodeled corrupts inter-satellite distance variations unless LRP phase-processing dynamics are simulated and SEU parameters are fitted via templates and subtracted.
- **PROOF:** Disturbances from Single Event Upsets in the GRACE Follow-On Laser Ranging Interferometer (arXiv:2302.07681v1): 29 radiation-induced SEU phase disturbances identified and characterized over four years of GRACE-FO LRI operations using LRP simulation and template-based fitting. ([source](http://arxiv.org/abs/2302.07681v1))

### `SPACE-098` — launch_forensics_camera_optics (`PRIMARY`)
- **DON'T:** NEVER use interlaced-scan optical or thermal tracking cameras for rocket staging anomaly and debris forensics.
- **WHEN:** When recording high-speed stage separation, debris ejection, or thermal hotspots from ground-based panning tracking stations.
- **WHY:** Interlaced sensors capture odd horizontal lines on one scan cycle and even lines on the next; under rapid camera panning, every single hotspot or debris fragment doubles into horizontal comb ghosts, corrupting debris counts and trajectory reconstruction.
- **PROOF:** Scott Manley's analysis of Firefly Alpha Flight 6 thermal tracking video, demonstrating that doubled-up debris hotspots were odd/even scan-cycle interlacing artifacts caused by camera panning motion. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-101` — suborbital_staging_go_nogo_window (`PRIMARY`)
- **DON'T:** DO NOT commit a developmental heavy upper stage to a single-decision orbital trajectory without an intermediate suborbital hold-and-verify gate.
- **WHEN:** When designing ascent profiles and landing-zone contingencies for test flights carrying developmental upper-stage engines or payloads.
- **WHY:** Without an initial suborbital trajectory and a dedicated post-cutoff assessment window backed by suborbital landing zones, an ascent engine anomaly leaves flight directors with no safe abort path short of uncontrolled orbital decay.
- **PROOF:** Scott Manley's breakdown of Starship Flight 14's mission profile, which initially placed the vehicle on a suborbital trajectory with a ~15-minute go/no-go decision window and three upper-stage landing zones (two orbital, one suborbital) to allow early termination. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-103` — booster_ocean_scuttling_after_splashdown (`PRIMARY`)
- **DON'T:** DO NOT leave soft-landed orbital rocket boosters intact and afloat in open ocean waters after water touchdown.
- **WHEN:** Following an offshore soft water landing of a first-stage booster whose large propellant tanks remain intact and buoyant.
- **WHY:** Intact hollow propellant tanks keep the expended booster floating on the ocean surface as a massive, pressurized maritime navigation hazard, requiring flight-termination charges to scuttle the hull immediately after splashdown.
- **PROOF:** Scott Manley's observation of Starship Flight 14's booster soft landing in the Gulf of Mexico, where flight termination charges detonated right after touchdown specifically to prevent the booster from floating as had occurred on past flights. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-104` — broadcast_telemetry_video_synchronization (`PRIMARY`)
- **DON'T:** DO NOT treat on-screen broadcast telemetry graphics as time-synchronized with live rocket video feeds when diagnosing millisecond staging or engine-out events.
- **WHEN:** When analyzing engine shutdown, hot-staging ignition sequences, or attitude-correction timing from launch webcast feeds.
- **WHY:** Stream telemetry overlays routinely lead or lag optical camera feeds, causing observers to misattribute plume shutdowns, gimbal kicks, and engine-out events unless verified directly against exhaust gas clearing and vehicle attitude shifts.
- **PROOF:** Scott Manley's Starship Flight 14 slow-motion review, explicitly noting that the on-screen display was out of sync with the video during hot-staging and that telemetry ran ahead of the visible vacuum-engine shutdown and gimbal attitude correction. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-105` — rolling_shutter_plume_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT interpret horizontal banding across rocket exhaust plumes in rolling-shutter CMOS video as steady-state spatial flame structure.
- **WHEN:** When inspecting slow-motion optical footage of booster relight and supersonic exhaust plumes captured on rolling-shutter cameras.
- **WHY:** A rolling shutter samples different horizontal sensor rows at sequential instants in time, aliasing high-frequency acoustic density waves (sound waves) in the exhaust plume into false horizontal banding across the frame.
- **PROOF:** Scott Manley's slow-motion breakdown of Starship Flight 14 booster relight footage, explaining that horizontal banding in the plume was a moving-shutter scan timing effect sampling acoustic density waves in the exhaust. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-107` — orbital_payload_deployment (`PRIMARY`)
- **DON'T:** DO NOT deploy large batches of satellites (e.g., 26 Starlinks at ~1 m/s) in rapid succession once in a sustained orbit without increasing inter-deployment time intervals.
- **WHEN:** When ejecting multi-satellite dispenser stacks after reaching a sustained orbital altitude (e.g., ~275 km) rather than on a short suborbital arc.
- **WHY:** Unlike suborbital flights where payloads quickly re-enter the atmosphere, satellites released into sustained orbit remain in proximity long-term, causing severe orbital congestion unless spaced out in time and ejected retrograde (~1 m/s) to drop into a slightly lower, faster orbit.
- **PROOF:** Scott Manley, "Orbit Day - Starship Finally Takes A Big Leap", analyzing Starship's 26-satellite V3 Starlink PEZ-dispenser deployment at 275 km. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-108` — orbital_flight_test_mission_ops (`PRIMARY`)
- **DON'T:** NEVER commit an experimental orbital test vehicle to a full multi-orbit duration without pre-computed early deorbit gates (e.g., orbit 2) and continuous anomaly monitoring.
- **WHEN:** When transitioning an experimental launch vehicle from suborbital hops to its first sustained multi-orbit flight test carrying an in-space engine relight risk.
- **WHY:** If telemetry reveals out-of-spec drift or unpredictable degradation during early orbits, waiting until the nominal end-of-mission deorbit opportunity (such as orbit 6) risks losing engine relight capability or control authority before descent can be executed.
- **PROOF:** Scott Manley, "Orbit Day - Starship Finally Takes A Big Leap", detailing SpaceX's orbit-2 (Indian Ocean/north of Hawaii) vs orbit-6 (west of Chile) contingency deorbit options. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))

### `SPACE-120` — launch_manifest_risk_management (`PRIMARY`)
- **DON'T:** DO NOT operate a commercial satellite mission without a built flight-ready backup spacecraft or post-seismic hardware re-qualification when manufacturing in earthquake-prone regions.
- **WHEN:** When building high-value GEO communications satellites (e.g., 2.5-ton spacecraft in Palo Alto) and booking single launches or dual-payload manifests.
- **WHY:** Facility earthquakes (like the 1989 Loma Prieta quake damaging Superbird-B) force manifest swaps onto unfamiliar vehicles, and even historically reliable launchers can suffer propulsion failures (Ariane 4 V36 FOD blockage and Atlas-Centaur AC-70 single-engine ignition failure destroying both BS-2X and Superbird-B).
- **PROOF:** Scott Manley, "The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes", covering the loss of Superbird-B and BS-2X across Loma Prieta, Ariane 4 V36, and Atlas-Centaur AC-70. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-124` — cryogenic_engine_ground_testing (`PRIMARY`)
- **DON'T:** DO NOT run ground engine-reproduction tests back-to-back without simulating realistic pre-ignition thermal hold and soak pauses.
- **WHEN:** When attempting to reproduce an anomalous cryogenic upper-stage startup stall on a ground test stand.
- **WHY:** Immediate test starts can outrun slow leak-and-freeze failure modes; the RL10 air-backflow ice stall only reproduced on the ground when the test team paused for lunch after chill-down, giving air enough time to leak back and freeze.
- **PROOF:** Scott Manley ('The Unluckiest Satellites - Earthquakes, Rockets and Clogged Pipes') recounting the RL10 test team only replicating the failure after taking a lunch break. ([source](https://www.youtube.com/watch?v=IxyT__Vcw0k))

### `SPACE-128` — orbital_coelliptic_departure_staging (`PRIMARY`)
- **DON'T:** DO NOT begin aggressive phasing or deorbit burns until the departing spacecraft is established in a lower co-elliptic orbit safely clear of the station.
- **WHEN:** After undocking from a forward station port and arcing over the top and back underneath the station.
- **WHY:** Aggressive burns executed prior to reaching a nested lower co-elliptic orbit (with perigee and apogee fixed below the station's) risk intersecting the station's path; the lower co-elliptic orbit naturally moves the capsule ahead until safe clearance is achieved.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') describing Dragon 2 converting into a lower co-elliptic orbit beneath the ISS before firing engines aggressively. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-133` — launch_range_hazard_corridor_control (`PRIMARY`)
- **DON'T:** DO NOT waive range clearance or press a terminal countdown when an unauthorized vessel enters the downrange splashdown corridor.
- **WHEN:** During final launch countdown operations from coastal pads after weather delays have already compressed the launch window.
- **WHY:** Any un-cleared boat inside the predicted splashdown hazard area creates an immediate range safety violation and forces a launch scrub if safety boats cannot clear the corridor before T-0.
- **PROOF:** Scott Manley ('NASA's Bob & Doug Return To Earth, Making History...') reporting Astra's Alaska test launch scrub after a 60-minute weather hold when a wayward boat entered the splashdown zone. ([source](https://www.youtube.com/watch?v=gQRZuQDRUdc))

### `SPACE-046` — aerospace_export_compliance (`ENCYC`)
- **DON'T:** NEVER transfer satellite or launch-vehicle failure-investigation technical data to foreign launch operators without prior government export-control authorization.
- **WHEN:** During joint post-failure engineering investigations between domestic satellite manufacturers and foreign launch-service providers.
- **WHY:** Sharing regulated technical root-cause findings across national borders violates export-control laws, triggering munitions reclassification (ITAR), market-wide export bans, and multi-million-dollar enforcement settlements.
- **PROOF:** Intelsat 708 and Apstar 2 investigations, where unauthorized transfer of report data to China led the U.S. to reclassify satellite technology as an ITAR-restricted munition, block exports to China, and fine Space Systems/Loral US$20 million in 2002. ([source](https://en.wikipedia.org/wiki/Intelsat_708))

### `SPACE-047` — aerospace_program_governance (`ENCYC`)
- **DON'T:** DO NOT withhold internal prime-contractor quality and deficiency audits from agency leadership and legislative oversight bodies.
- **WHEN:** During major human-spaceflight development programs facing oversight investigations after a catastrophic mishap.
- **WHY:** Concealing internal contractor audit reports destroys agency credibility and triggers severe political and oversight backlash upon public disclosure, even when the documented contractor flaws did not directly trigger the accident.
- **PROOF:** Apollo 1 congressional inquiry, where Senator Walter Mondale publicly revealed the undisclosed Phillips Report detailing problems with prime contractor North American Aviation, embarrassing NASA administrator James E. Webb. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-048` — aerospace_program_management (`ENCYC`)
- **DON'T:** NEVER concentrate a multi-year super-heavy launch vehicle program around a single chief designer without institutional technical succession.
- **WHEN:** Multi-year super-heavy launch development programs operating under schedule lag (N1 started October 1965, ~4 years behind Saturn V).
- **WHY:** Losing the central chief designer (Korolev in 1966) fractures technical leadership and verification discipline across complex multi-stage integration (Block A/B/V/G/D/L3), culminating in four launch failures and program cancellation.
- **PROOF:** Soviet N1-L3 lunar program derailed after Sergei Korolev's death (1966), suspended 1974 and canceled 1976 ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-049` — commercial_crew_procurement (`ENCYC`)
- **DON'T:** DO NOT assume fixed-price development contracts prevent multi-billion-dollar cost overruns or multi-year schedule slips on complex human-rated orbital spacecraft.
- **WHEN:** During multi-year human-spaceflight capsule procurement under fixed-price contracting structures when unresolved management and engineering defects persist.
- **WHY:** Contractual price caps do not eliminate underlying technical or organizational failures; instead, defects trigger repeated uncrewed re-flights, multi-year schedule erosion, and massive contractor cost overruns.
- **PROOF:** Boeing CST-100 Starliner (awarded a US$4.2 billion fixed-price contract in 2014 for 2017 operations; exceeded budget by at least US$2 billion by February 2025 after repeated engineering/management delays and partial-failure Orbital Flight Tests in 2019 and 2022). ([source](https://en.wikipedia.org/wiki/Boeing_Starliner))

### `SPACE-050` — launch_readiness_governance (`ENCYC`)
- **DON'T:** DO NOT authorize flight in an unqualified 'grey area' when hardware manufacturer engineers explicitly warn against operating outside tested limits.
- **WHEN:** Launch readiness reviews where contractors warn that environmental conditions (18 °F vs. 40 °F SRB limit) fall into an uncharacterized 'no man's land'.
- **WHY:** Overriding manufacturer qualification boundaries substitutes schedule pressure for empirical safety margins, masking fatal hardware failure modes and causing loss of crew (7 fatalities), orbiter destruction, and a 32-month program grounding.
- **PROOF:** Rogers Commission record and Morton-Thiokol engineer Bob Ebeling's pre-launch warning before STS-51-L (Challenger, 1986; 32-month Shuttle stand-down) ([source](https://en.wikipedia.org/wiki/STS-51-L))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `SPACE-099` — orbital_telemetry_vs_scripted_callouts (`PRIMARY`)
- **DON'T:** DO NOT announce nominal orbital insertion or payload deployment on live broadcasts from scripted timelines before verifying actual velocity and cutoff telemetry.
- **WHEN:** During second-stage engine cutoff (SECO) and payload separation milestones on an anomaly-affected orbital ascent.
- **WHY:** An engine missing its vacuum nozzle burns propellant at full rate with degraded exhaust acceleration, running past planned SECO until tank-depletion thresholds force shutdown short of orbital velocity while premature timeline callouts falsely announce orbit.
- **PROOF:** Scott Manley's breakdown of Firefly Alpha Flight 6, where onboard guidance ran tanks down past nominal SECO due to missing-nozzle performance loss while controllers initially called payload separation, then revised to a lower orbit, and finally reported Pacific Ocean impact. ([source](https://www.youtube.com/watch?v=6kimTg_G-Z4))

### `SPACE-106` — live_launch_social_rumor_verification (`PRIMARY`)
- **DON'T:** NEVER accept or amplify unverified social-media posts or premature stream commentary declaring an orbital abort while flight directors are still polling telemetry.
- **WHEN:** During live orbital hold windows following an ascent anomaly when official flight teams are actively evaluating vehicle health.
- **WHY:** Early commentary and social rumors frequently misread tentative crew discussions as final abort decisions, propagating false abort reports minutes before teams complete telemetry verification and issue the actual go/no-go command.
- **PROOF:** Scott Manley's recounting of Starship Flight 14's post-cutoff hold, where a premature SpaceX stream callout and social media posts declared the orbital burn canceled a minute before teams reversed course and proceeded. ([source](https://www.youtube.com/watch?v=BznLzTXhNaI))
