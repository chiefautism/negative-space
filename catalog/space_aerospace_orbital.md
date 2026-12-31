# Orbital Mechanics, Spacecraft & Launch Systems — Negative-Space Constraints (`50` verified)

> Kessler syndrome, Apollo/Soyuz, pogo oscillation, upside-down G-switches & mirror flaws  
> **Compressed constraints:** `50` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (45)

### `SPACE-001` — aerospace_telemetry_anomaly_detection
- **DON'T:** Do NOT evaluate aerospace time-series anomaly detection solely with non-window or misaligned point-wise metrics instead of window-level operational alarm metrics.
- **WHEN (Context/Regime):** Benchmarking or selecting anomaly detection models for operational aerospace software telemetry monitoring.
- **WHY IT BREAKS:** Misaligned non-window metrics fail to capture operator-critical alarm correctness, detection timeliness, and contiguous alarm credibility across telemetry windows.
- **PROOF:** In "Evaluating Large Language Models for Time Series Anomaly Detection in Aerospace Software", the authors reformulated evaluation at the window level on ATSADBench using Alarm Accuracy (AA), Alarm Latency (AL), and Alarm Contiguity (AC) specifically to align with operational needs. ([source](http://arxiv.org/abs/2601.12448v2))

### `SPACE-002` — atmospheric_entry_edl
- **DON'T:** DO NOT deploy parachutes or air brakes on a reentering crewed spacecraft before atmospheric drag slows it to subsonic speed.
- **WHEN (Context/Regime):** Controlled Entry, Descent, and Landing (EDL) of crewed vehicles entering from orbital (7.8 km/s) or interplanetary (up to 12.5 km/s) velocities.
- **WHY IT BREAKS:** Supersonic and hypersonic atmospheric compression and drag impose intense mechanical stress and aerodynamic heating that exceed decelerator structural limits until atmospheric dissipation slows the vehicle to subsonic flow.
- **PROOF:** Crewed EDL deceleration requirements following Earth LEO (7.8 km/s) and Stardust-class (12.5 km/s) entries ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-003` — atmospheric_entry_edl
- **DON'T:** NEVER design an orbital or interplanetary reentry architecture that relies solely on retrorockets to cancel entry velocity.
- **WHEN (Context/Regime):** Controlled deceleration from orbital (~7.8 km/s) or hyperbolic (~12.5 km/s) kinetic energy regimes.
- **WHY IT BREAKS:** The kinetic energy at 7.8–12.5 km/s is too large to expend practically with retrorockets throughout reentry, leaving atmospheric drag dissipation as the only viable primary brake.
- **PROOF:** LEO (7.8 km/s) and Stardust probe (12.5 km/s) atmospheric entry energy budgets ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-004` — atmospheric_entry_edl
- **DON'T:** DO NOT expose structures with low compressive strength to unshielded hypersonic atmospheric entry.
- **WHEN (Context/Regime):** Objects traversing planetary entry interfaces (120 km Earth, 250 km Venus, 80 km Mars) at hypersonic speeds.
- **WHY IT BREAKS:** Frontal gas compression and atmospheric drag generate severe aerodynamic heating and mechanical loading, causing ablative mass loss, explosive failure of low-compressive-strength bodies, or complete disintegration.
- **PROOF:** Hypersonic entry ablation, structural explosion, and disintegration behavior across planetary entry interfaces ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-005` — atmospheric_entry_edl
- **DON'T:** NEVER apply Earth's 120 km entry interface altitude to EDL guidance or aerothermal initiation at Venus or Mars.
- **WHEN (Context/Regime):** Multi-planet EDL trajectory planning and entry-interface trigger design for Earth, Venus, or Mars.
- **WHY IT BREAKS:** Entry interface begins ~130 km higher at Venus (250 km) and ~40 km lower at Mars (80 km) than at Earth (120 km), so reusing Earth's threshold mis-times the onset of aerodynamic drag and compression heating.
- **PROOF:** Planetary entry interface altitudes: Earth 120 km (75 mi), Venus 250 km (160 mi), Mars 80 km (50 mi) ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-006` — atmospheric_entry_edl
- **DON'T:** DO NOT model hypersonic reentry heating as primarily skin-friction drag while neglecting frontal gas compression.
- **WHEN (Context/Regime):** Thermal protection analysis for objects entering planetary atmospheres at hypersonic velocities.
- **WHY IT BREAKS:** Aerodynamic heating is caused mostly by compression of the atmosphere directly in front of the object rather than drag friction alone, so omitting frontal compression underestimates thermal ablation and structural failure risk.
- **PROOF:** Aerothermal heating physics during 7.8–12.5 km/s atmospheric entries (LEO and Stardust) ([source](https://en.wikipedia.org/wiki/Atmospheric_entry))

### `SPACE-007` — attitude_and_orbit_control
- **DON'T:** NEVER attempt to use reaction wheels to impart translational delta-v or counteract orbital decay.
- **WHEN (Context/Regime):** Spacecraft orbit maintenance, station-keeping, or translational maneuvering.
- **WHY IT BREAKS:** By conservation of angular momentum, varying an internal flywheel's spin speed only rotates the spacecraft about its center of mass and cannot produce any net translational force.
- **PROOF:** Reaction wheel conservation of angular momentum mechanics vs. spacecraft translation requirements ([source](https://en.wikipedia.org/wiki/Reaction_wheel))

### `SPACE-008` — attitude_and_orbit_control
- **DON'T:** DO NOT command attitude control on a momentum-biased spacecraft assuming a perpendicular disturbance torque produces pure rotation about the torque axis.
- **WHEN (Context/Regime):** Attitude control with a reaction wheel spinning at constant or near-constant high speed to store angular momentum (momentum bias).
- **WHY IT BREAKS:** High stored angular momentum alters rotational dynamics so a disturbance torque perpendicular to the wheel's spin axis induces gyroscopic precession of that axis about a perpendicular axis rather than direct rotation about the torque axis.
- **PROOF:** SCISAT-1 pitch momentum-bias configuration (wheel spin axis parallel to orbit-normal vector) ([source](https://en.wikipedia.org/wiki/Reaction_wheel))

### `SPACE-009` — autonomous_rendezvous_and_proximity_operations
- **DON'T:** Do NOT grow sampling-based spacecraft trajectory trees (such as FMT*) across arbitrary collision-free CWH states without restricting expansion to actively-safe samples.
- **WHEN (Context/Regime):** Planning real-time, impulsively-actuated spacecraft rendezvous and proximity trajectories in near-circular orbits under Clohessy-Wiltshire-Hill (CWH) dynamics with potential thruster failures.
- **WHY IT BREAKS:** If a tree vertex is merely collision-free rather than actively safe, a thruster failure along the coasting arc leaves the spacecraft without a feasible single-burn circularization maneuver to avoid collision.
- **PROOF:** In "Fast, Safe, and Propellant-Efficient Spacecraft Planning under Clohessy-Wiltshire-Hill Dynamics", modified FMT* enforces theoretical safety guarantees only by restricting tree growth to actively-safe samples admitting a one-burn orbit-circularization collision avoidance maneuver under potential thruster failures. ([source](http://arxiv.org/abs/1601.00042v1))

### `SPACE-010` — crew_cabin_fire_safety
- **DON'T:** NEVER pressurize a crewed spacecraft cabin with a high-pressure pure oxygen atmosphere alongside combustible interior materials (such as nylon) and unisolated electrical wiring.
- **WHEN (Context/Regime):** During ground rehearsal tests or crewed operations inside a pressurized spacecraft cabin.
- **WHY IT BREAKS:** An electrical fault provides an ignition source that spreads explosively through nylon and other combustibles in high-pressure pure oxygen, turning a minor spark into an unsurvivable cabin conflagration within seconds.
- **PROOF:** Apollo 1 cabin fire during a launch rehearsal test at Cape Kennedy LC-34 on January 27, 1967, which killed Gus Grissom, Ed White, and Roger B. Chaffee and destroyed the command module. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-011` — crew_egress_mechanics
- **DON'T:** NEVER equip a pressurized crewed spacecraft cabin with an inward-opening plug door hatch that cannot open against positive internal differential pressure.
- **WHEN (Context/Regime):** During any pressurized cabin emergency where internal cabin pressure exceeds ambient exterior pressure.
- **WHY IT BREAKS:** Internal cabin overpressure—amplified by thermal expansion during a fire—pins an inward-opening plug hatch tightly against its frame, blocking both crew egress and external rescue until catastrophic incapacitation occurs.
- **PROOF:** Apollo 1 (January 27, 1967), where rescue of the three trapped astronauts was prevented because the plug door hatch could not be opened against the cabin's internal pressure. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-012` — cryogenic_oxygen_storage
- **DON'T:** NEVER place potentially combustible polymers (such as Teflon) or unverified/damaged electrical wire insulation inside a pressurized oxygen tank equipped with internal stirring mechanisms.
- **WHEN (Context/Regime):** During preflight testing and in-flight routine stirring of spacecraft oxygen storage tanks containing internal wiring and polymer components.
- **WHY IT BREAKS:** Electrical actuation of tank stirrers across damaged insulation ignites combustible materials such as Teflon in pure oxygen, causing an internal overpressure explosion that ruptures the tank.
- **PROOF:** Apollo 13 (April 1970), where a routine oxygen tank stir ignited damaged wire insulation inside the tank, and the review board faulted preflight tank testing and Teflon inside the tank. ([source](https://en.wikipedia.org/wiki/Apollo_13))

### `SPACE-013` — eclss_cross_module_compatibility
- **DON'T:** NEVER design docked crewed spacecraft modules with physically incompatible carbon dioxide scrubber cartridges when one module may serve as an emergency lifeboat.
- **WHEN (Context/Regime):** When crew must evacuate a disabled primary module into an attached secondary module for multi-day emergency return.
- **WHY IT BREAKS:** Exhausting the lifeboat module's native scrubber supplies while compatible-chemistry cartridges in the primary module cannot fit its slots creates lethal CO2 accumulation unless crew and ground teams improvise adapters under time pressure.
- **PROOF:** Apollo 13 (April 1970), where the Lunar Module (rated for two crew for two days) had to sustain three crew for four days, requiring improvised mid-flight adaptation of Command Module CO2 scrubber cartridges. ([source](https://en.wikipedia.org/wiki/Apollo_13))

### `SPACE-014` — high_precision_orbit_propagation
- **DON'T:** Do NOT omit secondary perturbations—specifically Earth radiation pressure, Earth tides, and relativistic effects—when building a high-precision Earth-orbiting satellite ephemeris propagator comparable to HPOP.
- **WHEN (Context/Regime):** Numerically integrating two-body equations of motion (e.g., via Fehlberg adaptive embedded Runge-Kutta) for high-precision Earth-orbiting satellite ephemeris determination.
- **WHY IT BREAKS:** Primary perturbations alone (gravity field, atmospheric drag, third-body gravity, solar radiation pressure) omit subtle orbital accelerations from Earth radiation pressure, Earth tides, and relativistic effects required to match HPOP-grade ephemeris accuracy.
- **PROOF:** In "Mathematical Modelling and a Numerical Solution for High Precision Satellite Ephemeris Determination", achieving HPOP-comparable fidelity in the Satellite Ephemeris Determiner (SED) explicitly required incorporating Earth radiation pressure, Earth tides, and relativistic effects alongside full gravitational field, atmospheric drag, third-body gravity, and solar radiation pressure. ([source](http://arxiv.org/abs/2311.15028v1))

### `SPACE-015` — interstellar_spacecraft_radiation_shielding
- **DON'T:** Do NOT model the interstellar medium (ISM) radiation environment on a relativistic spacecraft as a broad-spectrum isotropic flux as in conventional spacecraft design.
- **WHEN (Context/Regime):** Assessing radiation exposure and shield geometry for relativistic interstellar spacecraft.
- **WHY IT BREAKS:** Relativistic frame transformation concentrates stationary interstellar protons and electrons into a directional, nearly mono-energetic charged-particle beam striking the leading edge rather than uniform omnidirectional exposure.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", the authors show that in a relativistic interstellar spacecraft's reference frame (e.g., NASA Starlight or Breakthrough Starshot), the ISM manifests as a nearly mono-energetic beam of charged particles impinging on the leading edge. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-016` — interstellar_spacecraft_radiation_shielding
- **DON'T:** Do NOT assume that stopping primary ISM protons and electrons within a relativistic spacecraft's shield eliminates radiation dose to downstream on-board electronics.
- **WHEN (Context/Regime):** Sizing leading-edge shielding and qualifying on-board device radiation tolerance against relativistic ISM particle impacts.
- **WHY IT BREAKS:** Electronic and nuclear deceleration of incident charged ISM particles converts kinetic energy into penetrating secondary bremsstrahlung photons generated within the shield itself, contributing directly to internal device radiation doses.
- **PROOF:** In "Radiation Effects from ISM and Cosmic Ray Particle Impacts on Relativistic Spacecraft", ISM protons and electrons stopping over characteristic shield depths via electronic and nuclear stopping mechanisms are shown to produce bremsstrahlung photons inside the spacecraft shield. ([source](http://arxiv.org/abs/2201.02721v3))

### `SPACE-017` — launch_pad_safety
- **DON'T:** NEVER permit military or technical personnel to gather around a fuelled multi-stage rocket on the launch pad during pre-launch preparations.
- **WHEN (Context/Regime):** On-pad troubleshooting or countdown preparations on a fuelled multi-stage ballistic missile or launch vehicle.
- **WHY IT BREAKS:** Any inadvertent upper-stage ignition on the pad ruptures the fuelled first stage beneath it, triggering an immediate propellant fire and blast with lethal exposure for everyone standing near the pad (74 killed on site, 4 in hospital).
- **PROOF:** Nedelin catastrophe during prototype R-16 ICBM preparations at Baikonur Cosmodrome (24 October 1960, 78 deaths) ([source](https://en.wikipedia.org/wiki/Nedelin_catastrophe))

### `SPACE-018` — launch_pad_safety
- **DON'T:** NEVER leave an upper-stage engine ignition path capable of firing while the stacked multi-stage vehicle stands fuelled on the launch pad.
- **WHEN (Context/Regime):** Pre-launch pad checkout of a stacked, fuelled two-stage rocket or ICBM.
- **WHY IT BREAKS:** Premature ignition of the second-stage engine blasts directly into and ruptures the fuelled first-stage propellant tanks below, causing a catastrophic launch-pad fire and explosion.
- **PROOF:** Prototype R-16 ICBM second-stage on-pad ignition rupturing the first stage in the Nedelin catastrophe (Baikonur, 1960) ([source](https://en.wikipedia.org/wiki/Nedelin_catastrophe))

### `SPACE-019` — launch_pad_test_operations
- **DON'T:** NEVER classify a crewed spacecraft cabin test inside a pressurized pure-oxygen environment as non-hazardous or waive emergency rescue preparedness solely because the launch vehicle is unfueled.
- **WHEN (Context/Regime):** During plugs-out or launch rehearsal tests with crew sealed inside a pressurized pure-oxygen capsule atop an unfueled booster.
- **WHY IT BREAKS:** Treating propellant absence as equivalent to zero hazard eliminates rapid fire-suppression and rescue readiness, leaving ground crews incapable of extracting astronauts if a cabin electrical fire erupts.
- **PROOF:** Apollo 1 launch rehearsal test (AS-204, January 27, 1967), where poor emergency preparedness resulted directly from treating the unfueled-rocket test as non-hazardous. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-020` — launch_range_safety
- **DON'T:** NEVER site un-evacuated civilian settlements or occupied launch-center facilities within the near-pad impact zone adjacent to a launch complex.
- **WHEN (Context/Regime):** During orbital rocket liftoff and initial ascent before downrange clearance is achieved, especially under an early guidance-system failure.
- **WHY IT BREAKS:** A guidance fault seconds after liftoff diverts the fully fueled launch vehicle directly onto adjacent terrain near the launch-complex perimeter, causing catastrophic ground impact and civilian fatalities if settlements or buildings lie within reach.
- **PROOF:** Intelsat 708 launch failure (February 15, 1996), where a Long March 3B guidance-system failure shortly after liftoff at XSLC caused the rocket to hit a hillside near the main gate, damaging center buildings, flattening Mayelin Village, and killing at least six people. ([source](https://en.wikipedia.org/wiki/Intelsat_708))

### `SPACE-021` — launch_vehicles_propulsion
- **DON'T:** NEVER fly a clustered multi-engine rocket booster without conducting full-stage ground static-fire tests first.
- **WHEN (Context/Regime):** Development of densely clustered liquid-propellant first stages with complex fuel feeder manifolds, such as the 30-engine NK-15 Block A (45 MN thrust) on the Soviet N1.
- **WHY IT BREAKS:** Unverified interactions between the 30-engine cluster and fuel feeder lines remain hidden until liftoff, causing flight-regime failures including a catastrophic pad-area explosion on N1 flight 2 that disabled Baikonur Site 110 for 18 months.
- **PROOF:** Soviet N1 rocket Block A (four consecutive launch failures 1969–1972; second launch explosion disabling Baikonur Site 110 for 18 months) ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-022` — launch_vehicles_propulsion
- **DON'T:** DO NOT rely solely on an automated opposite-engine shutdown controller to compensate for failure-prone engines in a 30-engine booster cluster.
- **WHEN (Context/Regime):** Ascent of a clustered booster (N1 Block A) where individual engines are failure-prone and an analog KORD computer shuts down diametrically opposite engines to hold attitude.
- **WHY IT BREAKS:** Symmetry-preserving shutdowns cannot contain systemic hazards in complex fuel feeder networks or cascading engine failures across a 30-engine cluster, leading to total mission loss on all four N1 launch attempts.
- **PROOF:** Soviet N1 Block A KORD analog shutdown computer across 30 NK-15 engines (0-for-4 flight record) ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-023` — launch_vehicles_thermal_limits
- **DON'T:** NEVER launch Solid Rocket Boosters at ambient temperatures below their 40 °F qualified sealing limit.
- **WHEN (Context/Regime):** Cold-weather launch commit decisions where ambient temperature (18 °F on STS-51-L) falls below SRB qualification (40 °F).
- **WHY IT BREAKS:** Below the 40 °F thermal qualification boundary, the starboard Solid Rocket Booster O-ring seal fails under ascent loads, causing structural breakup of the orbiter 73 seconds after launch.
- **PROOF:** Space Shuttle Challenger (STS-51-L), 28 January 1986, KSC LC-39B (18 °F launch vs. 40 °F qualification; starboard SRB O-ring failure at T+73 s) ([source](https://en.wikipedia.org/wiki/STS-51-L))

### `SPACE-024` — liquid_propulsion_structural_dynamics
- **DON'T:** NEVER leave liquid-propellant rocket engine combustion/thrust dynamics coupled in phase with flexible vehicle structural acceleration and propellant feedline pressure/flow oscillations.
- **WHEN (Context/Regime):** During powered ascent of flexible-structure liquid-propellant launch vehicles experiencing combustion instability.
- **WHY IT BREAKS:** Unstable combustion varies engine thrust, which modulates longitudinal acceleration on the flexible airframe; structural flexing alters propellant feedline pressure and flow rate into the engine, closing a self-exciting feedback loop that overstresses the vehicle frame.
- **PROOF:** Pogo oscillation phenomenon in liquid-propellant rocket engines, where coupled thrust, structural acceleration, and propellant flow fluctuations create dangerous longitudinal frame stress. ([source](https://en.wikipedia.org/wiki/Pogo_oscillation))

### `SPACE-025` — onboard_realtime_telemetry_ml
- **DON'T:** Do not deploy Transformer-based anomaly detection models into compute-constrained or strict real-time spacecraft operations pipelines without verifying compute and latency budgets.
- **WHEN (Context/Regime):** Selecting deep learning anomaly detectors for spacecraft operations subject to real-time processing, ease-of-deployment, or strict computational resource constraints.
- **WHY IT BREAKS:** Transformer self-attention across local and global contexts incurs heavy computational cost that can exceed spacecraft or real-time operational budgets where CNNs or LSTMs remain deployable.
- **PROOF:** arXiv:2403.12864v2 ("A Comparison of Deep Learning Architectures for Spacecraft Anomaly Detection") evaluates CNNs, RNNs, LSTMs, and Transformers across multi-mission spacecraft datasets and finds that while Transformers achieve high accuracy on subtle long-duration anomalies, they require significant computational resources compared to CNNs and LSTMs, which balance accuracy and computational demands for real-time deployment. ([source](http://arxiv.org/abs/2403.12864v2))

### `SPACE-026` — orbital_debris_and_mmod
- **DON'T:** NEVER treat Space Surveillance Network tracked catalogues as a complete measure of orbital debris collision risk.
- **WHEN (Context/Regime):** Conjunction screening and spacecraft MMOD shielding design in Earth orbit.
- **WHY IT BREAKS:** Tracking catalogues only cover objects large enough and in trackable orbits, omitting ~900,000 pieces in the 1–10 cm range and >128 million sub-centimeter fragments capable of damaging or destroying crewed and uncrewed spacecraft.
- **PROOF:** ESA Space Environment tracked count (40,230 objects, April 2025) vs. 2019 MMOD estimates (>128 million <1 cm; ~900,000 1–10 cm) ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-027` — orbital_debris_and_mmod
- **DON'T:** DO NOT assume debris in high-apogee Molniya orbits is reliably tracked by Northern Hemisphere surveillance sensors.
- **WHEN (Context/Regime):** Space situational awareness and collision-avoidance screening for Molniya-orbit payloads and derelict stages.
- **WHY IT BREAKS:** Debris in Molniya orbits can pass too high above the Northern Hemisphere to be tracked by Space Surveillance Networks, creating uncatalogued collision hazards invisible to standard screening.
- **PROOF:** Kosmos Oko series debris tracking limitations in Molniya orbits ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-028` — orbital_debris_and_mmod
- **DON'T:** NEVER vent liquids, unburned solid-rocket motor particles, or paint-shedding coatings in orbit assuming low-mass particulates are benign.
- **WHEN (Context/Regime):** Spacecraft operations, solid rocket motor burns, fluid venting, and surface aging in near-Earth orbit.
- **WHY IT BREAKS:** Expelled liquids solidify, unburned solid-rocket particles persist, and paint flecks detach into untrackable MMOD projectiles that impose unpriced, destructive collision risk as a negative externality on other spacecraft.
- **PROOF:** MMOD hypervelocity debris population and negative-externality risk documented in ESA Space Environment assessments ([source](https://en.wikipedia.org/wiki/Space_debris))

### `SPACE-029` — orbital_debris_dynamics
- **DON'T:** NEVER allow resident object density in low Earth orbit (LEO) to exceed the critical collisional-cascading threshold.
- **WHEN (Context/Regime):** In congested low Earth orbit altitude shells where cumulative spacecraft and fragment spatial density drives non-negligible mutual collision probabilities.
- **WHY IT BREAKS:** Mutual hypervelocity impacts shatter intact bodies into clouds of secondary fragments, triggering a self-sustaining ablation cascade that grows debris exponentially and can render orbital regions unusable for generations.
- **PROOF:** Kessler syndrome modeling (proposed by Donald J. Kessler and Burton G. Cour-Palais in 1978), warning that excessive LEO debris density threatens satellites, space missions, and the International Space Station. ([source](https://en.wikipedia.org/wiki/Kessler_syndrome))

### `SPACE-030` — orbital_debris_dynamics
- **DON'T:** NEVER rely solely on halting new space-debris emissions to stabilize an already unstable low Earth orbit debris environment.
- **WHEN (Context/Regime):** Once a LEO orbital shell has crossed into collisional instability where existing cataloged objects sustain mutual impact rates.
- **WHY IT BREAKS:** Collisions among already-orbiting objects generate new fragments faster than natural atmospheric drag removes them from orbit, causing net debris growth even with zero new launches or releases.
- **PROOF:** Donald J. Kessler's 2009 modeling assessment, showing the LEO debris environment had already become unstable such that eliminating past debris sources alone would fail to prevent small-debris growth. ([source](https://en.wikipedia.org/wiki/Kessler_syndrome))

### `SPACE-031` — orbital_mechanics
- **DON'T:** NEVER place an unpropelled spacecraft in a circular Earth orbit below ~150 km altitude expecting it to complete one full revolution.
- **WHEN (Context/Regime):** Unpropelled circular Earth orbit insertion or post-cutoff coast below ~150 km altitude.
- **WHY IT BREAKS:** Atmospheric drag absorbs orbital energy continuously around the orbit, shrinking periapsis so rapidly that the object burns, explodes, or breaks up in the atmosphere before completing a single revolution.
- **PROOF:** Earth Low Earth Orbit atmospheric drag circular survival floor (~150 km / 93 mi) ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-032` — orbital_mechanics
- **DON'T:** NEVER set an unpropelled elliptical Earth orbit's perigee below ~90 km altitude if the vehicle must survive one revolution.
- **WHEN (Context/Regime):** Unpropelled elliptical Earth orbits during insertion, aeropass, or orbital decay.
- **WHY IT BREAKS:** Below a 90 km perigee, atmospheric drag strips enough orbital energy during periapsis passage that the vehicle burns up or breaks apart in the atmosphere before completing one elliptical revolution.
- **PROOF:** Earth elliptical orbit atmospheric drag perigee floor (~90 km / 56 mi) ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-033` — orbital_mechanics
- **DON'T:** DO NOT omit drag-compensation or reboost budgets for multi-orbit spacecraft operating in Low Earth Orbit.
- **WHEN (Context/Regime):** Multi-period satellite missions in Low Earth Orbit subject to fluid friction (atmospheric drag), gravitational anomalies, or electromagnetic energy absorption.
- **WHY IT BREAKS:** Energy-absorbing forces steadily reduce periapsis distance over successive orbital periods; left unchecked, decay terminates the orbit through atmospheric heating, explosion, or breakup.
- **PROOF:** Low Earth Orbit atmospheric drag, gravitational anomaly, and electromagnetic orbital decay mechanics ([source](https://en.wikipedia.org/wiki/Orbital_decay))

### `SPACE-034` — orbital_rendezvous_crew_safety
- **DON'T:** NEVER commit astronauts to atmospheric reentry aboard a crew capsule after orbital-approach thruster malfunctions without an independent, certified backup return spacecraft.
- **WHEN (Context/Regime):** When a crewed spacecraft suffers propulsion or attitude-thruster malfunctions during ISS rendezvous and proximity operations.
- **WHY IT BREAKS:** Degraded thruster reliability compromises safe deorbit and reentry attitude control, forcing mission managers to return the vehicle uncrewed and stranding astronauts in orbit unless a separate vehicle can retrieve them.
- **PROOF:** Boeing Starliner Crew Flight Test (June 2024), where approach thruster malfunctions at the ISS forced NASA to return Starliner uncrewed in September 2024 and bring astronauts Sunita Williams and Barry Wilmore home on SpaceX Dragon in March 2025, resulting in a Type A mishap. ([source](https://en.wikipedia.org/wiki/Boeing_Starliner))

### `SPACE-035` — planetary_edl_propulsion
- **DON'T:** NEVER permit planetary descent engine cutoff logic to terminate thrust prior to verified surface touchdown.
- **WHEN (Context/Regime):** During the powered terminal descent phase of planetary Entry, Descent, and Landing (EDL) prior to physical ground contact.
- **WHY IT BREAKS:** Cutting off retro-propulsion while the lander is still airborne drops the vehicle into unpowered free-fall, causing it to strike the planetary surface at lethal high velocity.
- **PROOF:** Mars Polar Lander (December 3, 1999, US$165 million mission), lost at Planum Australe after post-mortem analysis identified premature engine firing termination before surface contact as the most likely cause. ([source](https://en.wikipedia.org/wiki/Mars_Polar_Lander))

### `SPACE-036` — planetary_lander_deployment
- **DON'T:** NEVER stow or mount a planetary lander's communications antenna underneath multi-petal deployable solar panels whose partial deployment can obstruct the RF path.
- **WHEN (Context/Regime):** Following planetary Entry, Descent, and Landing (EDL) when an automated surface lander executes sequential petal deployment to expose power and RF hardware.
- **WHY IT BREAKS:** If any overlying solar panel jams during deployment, it physically shields the underlying communications antenna, leaving an otherwise intact and functional lander permanently unable to transmit or receive commands.
- **PROOF:** Beagle 2 (Mars Express mission, December 25, 2003), which landed intact on Mars as later confirmed by MRO HiRISE imagery in 2015, but two of four solar panels failed to deploy and blocked its antenna. ([source](https://en.wikipedia.org/wiki/Beagle_2))

### `SPACE-037` — propulsion_cryogenics
- **DON'T:** NEVER allow liquefied-gas rocket fuels such as liquid hydrogen or LNG to warm above their cryogenic storage temperatures.
- **WHEN (Context/Regime):** Pre-launch storage and spaceflight feed of liquefied-gas fuels in rocket engines and cryogenic aircraft/spacecraft systems.
- **WHY IT BREAKS:** Cryogenic fuels require extremely low temperatures to remain in a liquid state; losing cryogenic cooling prevents maintaining the dense liquid phase required by liquid-fuel feed systems.
- **PROOF:** Saturn V cryogenic liquid-hydrogen propulsion and Tupolev Tu-155 LNG cryogenic fuel system ([source](https://en.wikipedia.org/wiki/Cryogenic_fuel))

### `SPACE-038` — satellite_telemetry_anomaly_detection
- **DON'T:** Do not collapse realistic multivariate satellite telemetry anomaly detection into a flat single-stage model that omits per-channel modeling, intra-channel stacking, and cross-channel aggregation.
- **WHEN (Context/Regime):** Detecting subtle anomalies across heterogeneous multivariate telemetry channels in ESA-scale satellite missions.
- **WHY IT BREAKS:** Subtle anomalies span both intra-channel temporal shapelets/statistics and cross-channel dependencies; skipping hierarchical per-channel stacking and cross-channel aggregation loses discriminative signal across levels.
- **PROOF:** arXiv:2605.06681v1 ("A Hierarchical Ensemble Pipeline for Anomaly Detection in ESA Satellite Telemetry") achieves strong generalization on subtle anomalies in ESA-ADB by combining shapelet-based and statistical feature extraction, per-channel modeling, intra-channel stacking, and final cross-channel aggregation. ([source](http://arxiv.org/abs/2605.06681v1))

### `SPACE-039` — space_optics_metrology
- **DON'T:** NEVER launch a large orbital optical telescope without verifying that primary mirror grinding is free of spherical aberration.
- **WHEN (Context/Regime):** During ground optical fabrication and pre-launch acceptance verification of diffraction-limited spaceborne telescope mirrors.
- **WHY IT BREAKS:** An incorrectly ground primary mirror introduces spherical aberration that severely degrades focal image quality across instruments; once in orbit, physical re-grinding is impossible and only costly crewed corrective-optics installation can restore performance.
- **PROOF:** Hubble Space Telescope (launched on STS-31 in 1990 with an incorrectly ground 2.4 m primary mirror exhibiting spherical aberration, requiring the STS-61 Space Shuttle servicing mission in 1993 to correct the optics). ([source](https://en.wikipedia.org/wiki/Hubble_Space_Telescope))

### `SPACE-040` — space_radiation_environment
- **DON'T:** DO NOT operate satellites with unshielded sensitive electronics on orbits that spend significant time between 640 km and 58,000 km altitude.
- **WHEN (Context/Regime):** Earth orbits dwelling near or within the inner/outer Van Allen radiation belts (640–58,000 km altitude).
- **WHY IT BREAKS:** Earth's magnetic field traps energetic solar-wind electrons, protons, and alpha particles in this belt zone, exposing unshielded sensitive spacecraft components to damaging radiation over prolonged residence times.
- **PROOF:** Van Allen radiation belt measurements (1958) and satellite shielding requirements vs. rapid Apollo transit doses ([source](https://en.wikipedia.org/wiki/Van_Allen_radiation_belt))

### `SPACE-041` — space_radiation_environment
- **DON'T:** NEVER assume Earth's trapped-particle environment consists solely of two static Van Allen radiation belts when sizing orbital radiation margins.
- **WHEN (Context/Regime):** Long-duration satellite radiation budgeting within the 640–58,000 km magnetospheric zone.
- **WHY IT BREAKS:** Dynamic solar-wind and magnetospheric interactions can generate a transient third radiation belt that persists for weeks, altering trapped particle fluxes beyond static two-belt models.
- **PROOF:** Van Allen Probes discovery of a transient third radiation belt persisting for four weeks in 2013 ([source](https://en.wikipedia.org/wiki/Van_Allen_radiation_belt))

### `SPACE-042` — spacecraft_operations_monitoring
- **DON'T:** Do not rely solely on expert-engineered spacecraft monitoring systems to cover all telemetry anomaly modes at modern mission scale and complexity.
- **WHEN (Context/Regime):** Operating high-volume spacecraft telemetry monitoring pipelines (such as NASA SMAP or MSL Curiosity) with expanding channel counts and operational complexity.
- **WHY IT BREAKS:** Manual expert-authored rules cannot scale economically with telemetry volume and complexity and leave unmodeled anomaly classes outside the targeted subset undetected, elevating operational risk.
- **PROOF:** arXiv:1802.04431v3 ("Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding") documents on NASA SMAP and MSL Curiosity telemetry that legacy spacecraft monitoring systems only target a subset of anomaly types and require costly expert knowledge to develop and maintain as scale and complexity grow. ([source](http://arxiv.org/abs/1802.04431v3))

### `SPACE-043` — spacecraft_power_eclss_coupling
- **DON'T:** NEVER co-locate Service Module oxygen tanks without blast isolation or couple breathing air, fuel-cell electrical power, and propulsion exclusively to a single vulnerable tank bay without independent lifeboat reserves.
- **WHEN (Context/Regime):** During deep-space or translunar flight when a spacecraft relies on Service Module oxygen stores for both crew respiration and fuel-cell power generation.
- **WHY IT BREAKS:** An explosion in one oxygen tank breaches its paired tank and vents all Service Module oxygen to vacuum, simultaneously killing electrical power, propulsion, and Command Module life support and forcing a mission abort.
- **PROOF:** Apollo 13 (April 11–17, 1970), where a single oxygen tank explosion vented both Service Module oxygen tanks to space, disabling SM propulsion, electrical power, and life support and forcing Command Module shutdown. ([source](https://en.wikipedia.org/wiki/Apollo_13))

### `SPACE-044` — spacecraft_telemetry_anomaly_detection
- **DON'T:** Do not rely solely on traditional domain-knowledge-based anomaly detection rules for high-dimensional on-orbit spacecraft multivariate time-series telemetry.
- **WHEN (Context/Regime):** Monitoring on-orbit spacecraft multivariate time-series telemetry (such as NASA SMAP or MSL channels) characterized by high dimensionality and coupled variables.
- **WHY IT BREAKS:** Static domain-knowledge rules fail to capture high-dimensional, dynamic correlations across telemetry variables and time steps, missing complex multivariate anomalies.
- **PROOF:** arXiv:2303.06879v1 ("Spacecraft Anomaly Detection with Attention Temporal Convolution Network") reports that traditional domain-knowledge-based spacecraft anomaly detection methods are ineffective under high dimensionality and complex variable correlations, whereas dynamic graph attention plus parallel TCNs outperform baselines on NASA SMAP/MSL datasets. ([source](http://arxiv.org/abs/2303.06879v1))

### `SPACE-045` — unsupervised_anomaly_thresholding
- **DON'T:** Do not deploy LSTM telemetry anomaly detectors in live spacecraft operations using rigid parametric or static thresholds without unsupervised nonparametric dynamic thresholding and false-positive mitigation.
- **WHEN (Context/Regime):** Operationalizing LSTM sequence-prediction residuals for live spacecraft anomaly alerting to operations engineers (e.g., SMAP pilot).
- **WHY IT BREAKS:** Without unsupervised nonparametric dynamic thresholding and false-positive mitigation, raw prediction-error alarms generate excessive false positives that increase rather than lessen the monitoring burden on operations engineers.
- **PROOF:** arXiv:1802.04431v3 ("Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding") demonstrates during a pilot implementation on NASA SMAP telemetry that complementary unsupervised nonparametric dynamic thresholding and explicit false-positive mitigation strategies are required alongside LSTM predictions to lessen operations engineers' monitoring burden. ([source](http://arxiv.org/abs/1802.04431v3))

## Tier A — Repeated Empirical Failure Modes & Postmortems (5)

### `SPACE-046` — aerospace_export_compliance
- **DON'T:** NEVER transfer satellite or launch-vehicle failure-investigation technical data to foreign launch operators without prior government export-control authorization.
- **WHEN (Context/Regime):** During joint post-failure engineering investigations between domestic satellite manufacturers and foreign launch-service providers.
- **WHY IT BREAKS:** Sharing regulated technical root-cause findings across national borders violates export-control laws, triggering munitions reclassification (ITAR), market-wide export bans, and multi-million-dollar enforcement settlements.
- **PROOF:** Intelsat 708 and Apstar 2 investigations, where unauthorized transfer of report data to China led the U.S. to reclassify satellite technology as an ITAR-restricted munition, block exports to China, and fine Space Systems/Loral US$20 million in 2002. ([source](https://en.wikipedia.org/wiki/Intelsat_708))

### `SPACE-047` — aerospace_program_governance
- **DON'T:** DO NOT withhold internal prime-contractor quality and deficiency audits from agency leadership and legislative oversight bodies.
- **WHEN (Context/Regime):** During major human-spaceflight development programs facing oversight investigations after a catastrophic mishap.
- **WHY IT BREAKS:** Concealing internal contractor audit reports destroys agency credibility and triggers severe political and oversight backlash upon public disclosure, even when the documented contractor flaws did not directly trigger the accident.
- **PROOF:** Apollo 1 congressional inquiry, where Senator Walter Mondale publicly revealed the undisclosed Phillips Report detailing problems with prime contractor North American Aviation, embarrassing NASA administrator James E. Webb. ([source](https://en.wikipedia.org/wiki/Apollo_1))

### `SPACE-048` — aerospace_program_management
- **DON'T:** NEVER concentrate a multi-year super-heavy launch vehicle program around a single chief designer without institutional technical succession.
- **WHEN (Context/Regime):** Multi-year super-heavy launch development programs operating under schedule lag (N1 started October 1965, ~4 years behind Saturn V).
- **WHY IT BREAKS:** Losing the central chief designer (Korolev in 1966) fractures technical leadership and verification discipline across complex multi-stage integration (Block A/B/V/G/D/L3), culminating in four launch failures and program cancellation.
- **PROOF:** Soviet N1-L3 lunar program derailed after Sergei Korolev's death (1966), suspended 1974 and canceled 1976 ([source](https://en.wikipedia.org/wiki/N1_%28rocket%29))

### `SPACE-049` — commercial_crew_procurement
- **DON'T:** DO NOT assume fixed-price development contracts prevent multi-billion-dollar cost overruns or multi-year schedule slips on complex human-rated orbital spacecraft.
- **WHEN (Context/Regime):** During multi-year human-spaceflight capsule procurement under fixed-price contracting structures when unresolved management and engineering defects persist.
- **WHY IT BREAKS:** Contractual price caps do not eliminate underlying technical or organizational failures; instead, defects trigger repeated uncrewed re-flights, multi-year schedule erosion, and massive contractor cost overruns.
- **PROOF:** Boeing CST-100 Starliner (awarded a US$4.2 billion fixed-price contract in 2014 for 2017 operations; exceeded budget by at least US$2 billion by February 2025 after repeated engineering/management delays and partial-failure Orbital Flight Tests in 2019 and 2022). ([source](https://en.wikipedia.org/wiki/Boeing_Starliner))

### `SPACE-050` — launch_readiness_governance
- **DON'T:** DO NOT authorize flight in an unqualified 'grey area' when hardware manufacturer engineers explicitly warn against operating outside tested limits.
- **WHEN (Context/Regime):** Launch readiness reviews where contractors warn that environmental conditions (18 °F vs. 40 °F SRB limit) fall into an uncharacterized 'no man's land'.
- **WHY IT BREAKS:** Overriding manufacturer qualification boundaries substitutes schedule pressure for empirical safety margins, masking fatal hardware failure modes and causing loss of crew (7 fatalities), orbiter destruction, and a 32-month program grounding.
- **PROOF:** Rogers Commission record and Morton-Thiokol engineer Bob Ebeling's pre-launch warning before STS-51-L (Challenger, 1986; 32-month Shuttle stand-down) ([source](https://en.wikipedia.org/wiki/STS-51-L))
