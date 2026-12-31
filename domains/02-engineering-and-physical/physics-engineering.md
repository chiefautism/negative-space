# Physics & Hard Engineering (`75` constraints)

> Aerospace, civil, structural, nuclear, thermal & control-system disasters  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `PHYS-009` — geotechnical_computational_mechanics (`PRIMARY`)
- **DON'T:** Do NOT use standalone FEM to model post-failure slope runout, and do NOT use standalone MPM to model slope failure initiation.
- **WHEN:** Simulating full-lifecycle geotechnical slope failures or granular column collapses covering both small-strain initiation and large-deformation runout.
- **WHY:** FEM captures initiation accurately but suffers severe mesh distortion under large deformations during runout, whereas MPM handles indefinite deformations via free-moving material points but suffers boundary-condition limitations and reduced stress-distribution accuracy during initiation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") demonstrates across two granular column failures and two slope failures that neither standalone FEM nor standalone MPM accurately models both initiation and post-failure runout without sequential hybridization. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-010` — geotechnical_computational_mechanics (`PRIMARY`)
- **DON'T:** Do NOT execute the FEM-to-MPM handoff in a sequential hybrid slope-failure simulation before failure initiation has occurred OR after excessive FEM mesh distortion has already developed.
- **WHEN:** Performing sequential hybrid FEM-to-MPM state transfer for slope failure or granular column collapse modeling.
- **WHY:** Transferring too early pushes the initiation phase into MPM where stress accuracy and boundary conditions degrade; transferring too late carries distorted FEM mesh errors into the MPM runout simulation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") establishes from two granular column and two slope failure simulations that the FEM-to-MPM transfer time must fall strictly after the initiation mechanism and before excessive mesh distortion. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-011` — geotechnical_seepage_soil_mechanics (`PRIMARY`)
- **DON'T:** Do NOT permit an excessive hydraulic gradient (too high a pressure difference across too short a seepage flow path) through or beneath a granular-soil dam embankment or foundation.
- **WHEN:** When a water-retaining dam creates a steep reservoir-to-tailwater pressure differential across a short flow path through granular soil.
- **WHY:** Per Darcy's Law, a high hydraulic gradient accelerates seepage water between soil grains; pore water pushes particles apart against gravity, destroying the inter-particle friction that provides granular soil its shear strength and triggering quicksand-like structural failure.
- **PROOF:** In Practical Engineering's 'How Quicksand Causes Dam Failures', Grady uses a clear acrylic dam cross-section model to show that raising the hydraulic gradient under Darcy's Law forces high-rate seepage between soil particles, stripping away inter-particle friction and soil shear strength. ([source](https://www.youtube.com/watch?v=eImtYyuQCZ8))

### `PHYS-012` — hydraulic_transients_pump_controls (`PRIMARY`)
- **DON'T:** Do NOT allow pipeline pumps to stop abruptly without rotational inertia (such as flywheels) or controlled spin-down rates in large liquid pipelines.
- **WHEN:** When designing and specifying operational controls for pumped large-scale water pipelines susceptible to power loss or rapid shutdown.
- **WHY:** Instantaneous pump stoppage collapses the deceleration window for the entire fluid column, generating steep water-hammer pressure surges rather than gradual momentum dissipation.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady identifies adding flywheels to pumps so they spin down slowly—increasing the time over which momentum changes—alongside operational limits on valve opening/closing speeds as standard engineering controls against pipeline rupture. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-013` — hydraulic_transients_water_hammer (`PRIMARY`)
- **DON'T:** Do NOT snap-close valves rapidly at the downstream end of long, large-diameter, or high-velocity liquid pipelines.
- **WHEN:** When shutting off flow in confined liquid-filled pipelines, particularly large-diameter transmission mains or high-flow lines.
- **WHY:** Because water is effectively incompressible, abruptly arresting millions of kilograms of moving fluid leaves its momentum nowhere to dissipate, converting kinetic energy into an extreme pressure shockwave against the valve and pipe walls that can rupture the pipeline like a bomb.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates both via momentum calculation (80 million kg of water in a 1 m diameter, 100 km pipeline—equivalent to ~10 freight trains) and on an instrumented 30 m PVC test pipeline that sudden valve closure produces violent pressure spikes whereas gentle closure sharply attenuates them. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-014` — non_hermitian_quantum_numerics (`PRIMARY`)
- **DON'T:** Do NOT assume an accurate eigenvalue spectrum guarantees accurate non-Hermitian Hamiltonian time evolution, and do NOT trust numerical diagonalization or evolution of NHSE systems without checking the eigenvector condition number.
- **WHEN:** Numerically diagonalizing or time-evolving non-Hermitian Hamiltonians exhibiting the non-Hermitian skin effect (NHSE), such as Hatano-Nelson or symplectic Hatano-Nelson models, at moderate-to-large system sizes.
- **WHY:** Strong non-normality from the NHSE causes the condition number to scale exponentially with system size; rounding errors corrupt wave functions far earlier than eigenvalues, so wave-function instability breaks Hamiltonian evolution even when the computed spectrum remains accurate.
- **PROOF:** arXiv:2504.07812v3 ("Numerical instability of non-Hermitian Hamiltonian evolutions") compares high-precision calculations on Hatano-Nelson and symplectic Hatano-Nelson models against Kawabata et al. (Phys. Rev. X 13, 021007, 2023), showing exponential condition-number scaling and inaccurate evolution despite a reliable spectrum. ([source](http://arxiv.org/abs/2504.07812v3))

### `PHYS-017` — pipeline_sizing_flow_velocity (`PRIMARY`)
- **DON'T:** Do NOT undersize pipeline diameters solely to save upfront pipe cost when conveying large volumetric flow rates in valved or pumped systems.
- **WHEN:** During hydraulic design of pressurized water pipelines that will experience valve closures or pump shutoffs.
- **WHY:** Reducing pipe diameter for a fixed flow rate forces higher fluid velocity, increasing the momentum change upon sudden flow stoppage and amplifying destructive hydraulic transient pressure spikes.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady shows on a fixed-diameter 30 m PVC test rig that higher flow velocities produce proportionally larger pressure spikes upon valve closure, noting that smaller, cheaper pipes raise flow velocity and worsen water hammer. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-018` — plasma_em_pic_simulation (`PRIMARY`)
- **DON'T:** Do NOT run Electromagnetic Particle-in-Cell (EM-PIC) simulations of relativistically drifting cold plasmas with standard grid Maxwell solvers and unfiltered high-|k| modes.
- **WHEN:** Simulating a cold plasma drifting at relativistic velocities in an EM-PIC code.
- **WHY:** Numerical dispersion in grid Maxwell solvers couples the drifting plasma's beam modes to electromagnetic modes in Fourier space, driving an unphysical instability; a spectral solver with a |k| low-pass filter suppresses this coupling without altering modes of physical interest or lowest-Brillouin-zone EM modes.
- **PROOF:** arXiv:1211.0953v2 ("Numerical instability due to relativistic plasma drift in EM-PIC simulations") derives the numerical dispersion relation and asymptotic growth rate matching 3D EM-PIC simulations, and shows that a spectral solver combined with a |k| low-pass filter eliminates the instability while preserving physical modes. ([source](http://arxiv.org/abs/1211.0953v2))

### `PHYS-022` — wave_celerity_surge_suppression (`PRIMARY`)
- **DON'T:** Do NOT build rigid, high-wave-celerity confined piping networks without elastic surge-attenuation elements (such as air-bladder anti-surge devices, spring-loaded relief valves, or free-surface water towers).
- **WHEN:** When designing rigid-material or buried-ground water pipelines where high wave celerity prevents natural pipe-wall flex from absorbing pressure transients.
- **WHY:** In a rigid confined system, high wave celerity allows hydraulic pressure waves to propagate rapidly and reflect back and forth with minimal attenuation until cumulative pressure spikes break valves, joints, or pipe walls.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates on his 30 m rig that adding an air-bladder anti-surge device absorbs shock energy and reduces peak pressure, and cites spring-loaded relief valves and urban water towers (allowing a free surface to move) as necessary to attenuate waves in rigid buried pipe networks. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-023` — wireless_networked_control (`PRIMARY`)
- **DON'T:** Do NOT model wireless broadcast average consensus assuming uncorrelated link outages when predicting convergence speed or jointly optimizing control and network parameters.
- **WHEN:** Finite, fixed relative formations of possibly mobile wireless nodes running average consensus over framed slotted ALOHA broadcast channels subject to path loss, interference, and Nakagami fading.
- **WHY:** Shared interference and fading geometry induce correlated packet outages across broadcast links, altering the L2-joint spectral and numerical radii that govern consensus convergence speed (making convergence faster under positive correlation than uncorrelated models predict) and miscalibrating joint control-network parameter choices.
- **PROOF:** "Analytical Derivation of Outage Correlation in Random Media Access with Application to Average Consensus in Wireless Networks: Extended Paper Version" (arXiv:2007.09120v1) analytically derives outage correlation under Nakagami fading and applies it to L2-joint spectral and numerical radii, demonstrating convergence speed diverges significantly from the uncorrelated-outage model. ([source](http://arxiv.org/abs/2007.09120v1))

### `PHYS-001` — aerospace_avionics (`ENCYC`)
- **DON'T:** NEVER leave dead legacy flight-software routines active on a new launch vehicle when its trajectory exceeds the predecessor's kinematic bounds without integer-overflow protection.
- **WHEN:** Reusing inertial reference platform software from an earlier rocket (Ariane 4) on a launch vehicle (Ariane 5) with higher early-ascent horizontal velocity values.
- **WHY:** Higher horizontal velocity drives the legacy alignment calculation (Horizontal Bias, BH) past its integer representation limit; lacking overflow protection, unneeded code throws a runtime arithmetic exception in flight.
- **PROOF:** Ariane 5 Flight 501 (V88, 4 June 1996) executed dead Ariane 4 inertial alignment code calculating Horizontal Bias (BH); higher Ariane 5 horizontal velocity caused an unprotected integer overflow 37 seconds after launch, leading to a >US$370M loss. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-002` — aerospace_avionics (`ENCYC`)
- **DON'T:** NEVER configure an exception handler on a non-essential or alignment routine to halt the entire primary inertial navigation system during powered flight.
- **WHEN:** Real-time guidance execution during powered atmospheric ascent under high aerodynamic loads.
- **WHY:** Shutting down the whole inertial navigation system removes valid attitude and trajectory state; the launch vehicle immediately veers off its flight path, breaks apart under aerodynamic forces, and triggers automated flight termination.
- **PROOF:** On Ariane flight V88 (4 June 1996), an unhandled/inappropriately handled overflow exception halted the otherwise unaffected inertial navigation system, causing the rocket to veer off course 37 seconds post-launch, disintegrate under aerodynamic forces, and self-destruct with the four Cluster satellites. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-003` — aerospace_engineering (`ENCYC`)
- **DON'T:** DO NOT cut unreinforced square apertures (such as sharp-cornered antenna or window cut-outs) into a pressurized aircraft airframe skin
- **WHEN:** In pressurized jet airframes exposed to cyclic cabin pressurization and flight loads
- **WHY:** Square cut-outs introduce dangerous stress concentrations at sharp corners in the pressurized airframe; repeated pressurization and flight cycles drive metal fatigue cracking from those stress risers until the airframe suffers catastrophic mid-flight structural failure.
- **PROOF:** de Havilland DH.106 Comet 1 (1952-1954): within a year of entering commercial service, two Comet aircraft suffered catastrophic mid-flight structural failure from metal fatigue traced to dangerous stress concentrations around square cut-outs for the automatic direction finder (ADF) antennas, forcing withdrawal from service and extensive structural reinforcement redesign. ([source](https://en.wikipedia.org/wiki/De_Havilland_Comet))

### `PHYS-004` — aerospace_propulsion (`ENCYC`)
- **DON'T:** NEVER launch a segmented solid rocket booster relying on rubber O-ring joint seals at ambient temperatures cold enough to stiffen the elastomer below its sealing compliance range.
- **WHEN:** Solid Rocket Booster (SRB) ignition and ascent in record-low launch-pad ambient temperatures where elastomeric joint seals lose resilience.
- **WHY:** Extreme cold stiffens the rubber O-rings, reducing their ability to deform and seal the segmented booster joint under combustion pressure; failure of both primary and secondary O-ring seals leads to structural breakup in flight.
- **PROOF:** Space Shuttle Challenger (STS-51-L) broke apart 73 seconds into flight at ~46,000 ft on January 28, 1986, killing all seven crew members after record-low launch-morning temperatures stiffened the primary and secondary rubber O-rings in the right Solid Rocket Booster joint. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Challenger_disaster))

### `PHYS-005` — aerospace_systems_integration (`ENCYC`)
- **DON'T:** DO NOT pass numerical navigation or thruster telemetry across agency-contractor interfaces using mixed unit systems (SI metric vs. US customary) without enforced conversion and interface verification.
- **WHEN:** Multi-organization spacecraft navigation and orbital insertion software pipelines bridging separate agency and prime-contractor engineering teams.
- **WHY:** Unreconciled unit mismatches silently bias computed orbital maneuvers, steering the spacecraft onto a trajectory too low in the Martian atmosphere where aerodynamic heating and forces destroy the probe.
- **PROOF:** NASA's Mars Climate Orbiter (launched Dec 11, 1998) was permanently lost on September 23, 1999 during orbital insertion after an SI-metric (NASA) vs. US-customary (Lockheed Martin) measurement mismatch placed it too close to Mars. ([source](https://en.wikipedia.org/wiki/Mars_Climate_Orbiter))

### `PHYS-006` — aerospace_tps_operations (`ENCYC`)
- **DON'T:** NEVER commit an orbital spacecraft to atmospheric re-entry after observed launch-debris impact on wing thermal protection tiles when engineers suspect serious damage without verifying heat-shield integrity.
- **WHEN:** Orbital mission phase prior to atmospheric re-entry following a confirmed ascent impact on wing leading-edge/TPS tiles.
- **WHY:** A breach in the thermal protection tiles exposes the orbiter's internal wing structure to hypersonic re-entry plasma; hot atmospheric gases penetrate the heat shield, destroy internal wing structure, and cause loss of aerodynamic stability and vehicle breakup.
- **PROOF:** During STS-107 launch, external-tank foam struck Space Shuttle Columbia's left-wing TPS tiles; although some engineers suspected serious damage, Columbia proceeded to re-entry on February 1, 2003, where hot gases penetrated the wing and destroyed the orbiter. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Columbia_disaster))

### `PHYS-007` — electrical_power_systems (`ENCYC`)
- **DON'T:** DO NOT rely on a single control-room alarm software system without fault-tolerant, independent operator alerting for transmission-line voltage drops on interconnected grids
- **WHEN:** When operating interconnected regional electricity transmission networks under heavy load where line voltage drops require prompt manual or automated load redistribution
- **WHY:** A software bug that silently suppresses or fails to display control-room alarms blinds operators to overloaded transmission lines dropping in voltage; without timely load redistribution, a localized line failure that could have been contained propagates across interconnected lines into a cascading regional grid collapse.
- **PROOF:** Northeast blackout of 2003 (August 14, 2003): a software bug in FirstEnergy's control-room alarm system left operators unaware of voltage drops on overloaded transmission lines and the need to redistribute load, causing a manageable local outage to cascade across the Northeast regional electricity distribution system and affect ~55 million people across eight U.S. states and Ontario. ([source](https://en.wikipedia.org/wiki/Northeast_blackout_of_2003))

### `PHYS-008` — flight_control_certification (`ENCYC`)
- **DON'T:** NEVER remove references to an active automated flight-control augmentation system from the aircrew flight manual during aircraft certification.
- **WHEN:** Certifying and fielding a commercial airliner variant equipped with a new automated pitch/flight-control augmentation feature (Boeing 737 MAX, 2016–2019).
- **WHY:** Excluding an active flight-control feature from the flight manual prevents aircrews from recognizing its authority, triggers, and failure behavior when a sensor or system fault causes repeated uncommanded inputs in flight.
- **PROOF:** In 2016, the FAA approved Boeing's request to omit MCAS (Maneuvering Characteristics Augmentation System) from the 737 MAX aircrew flight manual; MCAS contributed to the fatal crashes of Lion Air 610 (Oct 2018) and Ethiopian Airlines 302 (Mar 2019), killing 346 people and grounding 387 aircraft worldwide. ([source](https://en.wikipedia.org/wiki/Boeing_737_MAX_groundings))

### `PHYS-015` — nuclear_engineering (`ENCYC`)
- **DON'T:** DO NOT proceed with blackout-cooling simulation tests or initiate a reactor shutdown while a nuclear reactor is in an unstable state following an accidental power drop
- **WHEN:** During nuclear reactor testing or operation after an unintended drop in reactor power has placed the core into an unstable operating regime
- **WHY:** Executing a shutdown while the reactor is already unstable can interact with underlying reactor design flaws to produce an uncontrollable power surge instead of halting the reaction; the surge ruptures reactor components, causes loss of coolant, and triggers destructive steam explosions.
- **PROOF:** Chernobyl disaster (April 26, 1986, reactor 4): operators conducted a test simulating reactor cooling in blackout conditions after an accidental drop in reactor power, then shut down the reactor while unstable; underlying design flaws triggered an uncontrollable power surge, rupturing reactor components, losing coolant, and causing steam explosions (500,000+ response personnel; estimated US$700 billion total cost). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `PHYS-016` — nuclear_engineering (`ENCYC`)
- **DON'T:** DO NOT leave a nuclear plant's backup energy sources for post-shutdown cooling vulnerable to the same extreme seismic or flooding hazard that severs the external electrical grid
- **WHEN:** In nuclear power plants located in earthquake- and tsunami-prone regions, where active reactor cooling remains mandatory even after reactor shutdown
- **WHY:** Reactor shutdown does not eliminate the need for active cooling; when an earthquake and tsunami simultaneously knock out the offsite electrical grid and damage nearly all on-site backup power sources via common-mode failure, the resulting inability to cool the shut-down reactors compromises containment and releases radioactive contaminants into the environment.
- **PROOF:** Fukushima Daiichi nuclear accident (March 11, 2011): the Tōhoku earthquake and tsunami caused electrical grid failure and simultaneously damaged nearly all of the plant's backup energy sources, preventing sufficient cooling of the reactors after shutdown, compromising containment, and releasing radioactive contaminants. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `PHYS-019` — safety_critical_software (`ENCYC`)
- **DON'T:** NEVER allow unsynchronized concurrent execution (race conditions) in software paths controlling safety-critical physical dose or actuator delivery.
- **WHEN:** Real-time multitasking software directly controlling high-energy medical radiation therapy beams (Therac-25, 1982–1987).
- **WHY:** Concurrent programming race conditions corrupt control state during operator-machine sequencing, causing the accelerator to emit radiation up to 250x normal intensity without physical attenuation.
- **PROOF:** AECL's Therac-25 linear accelerator suffered at least six radiation overdose incidents between 1985 and 1987, including patient deaths, after race conditions delivered up to 250 times the normal radiation dose. ([source](https://en.wikipedia.org/wiki/Therac-25))

### `PHYS-020` — structural_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT keep a long-span suspension bridge in service relying solely on retrofit damping measures when wind induces persistent vertical deck oscillation from construction onward.
- **WHEN:** Long-span suspension bridges (third-longest main span class) exposed to moderate steady winds (~40 mph / 64 km/h) after exhibiting vertical deck galloping.
- **WHY:** Surface damping retrofits fail to eliminate the underlying aeroelastic instability; steady wind feeds energy into an alternating twisting (torsional) oscillation whose amplitude grows until the deck structurally tears apart.
- **PROOF:** The 1940 Tacoma Narrows Bridge ("Galloping Gertie") exhibited vertical wind-driven motion from deck construction onward that persisted despite several damping measures, before collapsing on November 7, 1940 in 40 mph (64 km/h) winds. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `PHYS-021` — structural_engineering (`ENCYC`)
- **DON'T:** DO NOT fire a general contractor to override their structural objections to load-bearing concrete column changes and replace them with a captive in-house builder to push through unvetted structural modifications
- **WHEN:** During construction and post-completion structural modifications of multi-story reinforced-concrete commercial buildings
- **WHY:** Removing an independent general contractor who refuses structurally questionable column alterations eliminates engineering resistance to unsafe modifications of load-bearing concrete support columns; combined with further unsafe modifications across the structure's lifespan, the columns fail under load, causing catastrophic collapse and criminal negligence liability.
- **PROOF:** Sampoong Department Store collapse (June 29, 1995, Seoul): chairman Lee Joon wanted changes to the concrete support columns that raised structural concerns, fired the general contractor when they resisted, completed construction with his in-house company, and made additional unsafe modifications over the building's lifespan; the building collapsed, killing 502 and injuring 937 (Lee Joon convicted of criminal negligence, 10 years 6 months reduced to 7 years 6 months on appeal). ([source](https://en.wikipedia.org/wiki/Sampoong_Department_Store_collapse))

## Tier A — Empirical Failure Modes & Postmortems (52)

### `PHYS-026` — engine_mount_vibration_wear (`PRIMARY`)
- **DON'T:** NEVER operate a power-unit engine with broken mounts, improper engine setup, or unmitigated overspeed and lubrication deficits
- **WHEN:** During continuous power-unit engine operation under load or high-RPM regimes where mount integrity and setup tolerances govern shaft alignment
- **WHY:** Broken mounts and incorrect engine setup induce excessive vibration, while overspeed, overheating, and poor lubrication accelerate abrasive wear on both pistons and cams, escalating from progressive power loss to catastrophic engine failure
- **PROOF:** fmea_dataset_combined.csv (#3 Piston & #4 Cam — Wearing components: Severity 4, Occurrence 2, Detection 3, RPN 24, Engine SOS controls) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-027` — ecu_mounting_impact_isolation (`PRIMARY`)
- **DON'T:** NEVER leave an ECU module loosely or improperly mounted in an unshielded impact zone without proactive inspection controls
- **WHEN:** When installing or servicing electronic control units on vibrating power units or mobile machinery exposed to mechanical shock
- **WHY:** Incorrect or loose mounting allows physical impacts and vibration to damage the ECU module internally, causing sudden loss of control function, uncommanded engine shutdown, and electrical fire while remaining undetected until failure
- **PROOF:** fmea_dataset_combined.csv (#6 — impacts to ecu module / incorrect or loose mounting: Severity 4, Occurrence 2, Detection 2, RPN 16, investigated only upon failure) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-028` — coolant_chemistry_radiator_blockage (`PRIMARY`)
- **DON'T:** NEVER substitute an unapproved or incompatible coolant formulation in a radiator-cooled power unit or skip debris-screen checks
- **WHEN:** During coolant top-ups, fluid replacement intervals, or operation in debris-laden environments between 125-hour radiator inspections
- **WHY:** Incorrect coolant chemically corrodes internal cooling passages while ingressing debris and contaminants accumulate in the radiator core, creating flow blockages that sharply reduce heat-rejection capacity
- **PROOF:** fmea_dataset_combined.csv (#8 — Blockages from debris/contaminants and incorrect coolant corrosion: Severity 3, Detection 3, RPN 9, 125-hour radiator check) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-029` — pressurized_coolant_tank_impact (`PRIMARY`)
- **DON'T:** NEVER mount an unguarded coolant expansion tank in an impact-exposed location or exceed the 500-hour filter and 2000-hour coolant intervals
- **WHEN:** On pressurized liquid-cooled power units operating in work zones prone to physical impacts or extending past 125-hour tank inspection windows
- **WHY:** Physical impact cracks the coolant tank wall, causing simultaneous loss of liquid coolant and loss of cooling-system pressurization, which collapses thermal margin unless caught by 125-hour inspections and Coolant SOS sampling
- **PROOF:** fmea_dataset_combined.csv (#9 — Coolant tank leaking from physical impact cracks: Occurrence 3, RPN 12; 125h tank inspection, 500h filter, 2000h coolant change) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-030` — maf_sensor_connector_corrosion (`PRIMARY`)
- **DON'T:** NEVER route a mass air flow sensor harness with unsealed terminals or plug connections in contaminant-exposed engine bays
- **WHEN:** Whenever a mass air flow sensor operates in dusty, humid, or chemically contaminated engine compartments without scheduled terminal checks
- **WHY:** Contaminant ingress corrodes the MAF sensor terminals and plug connections, corrupting airflow metering signals and causing smoky combustion, severe power loss, and unexpected engine shutdown with no proactive detection before failure
- **PROOF:** fmea_dataset_combined.csv (#10 — Mass air flow sensor corrosion of terminals/plugs: Occurrence 3, Detection 3, RPN 18, investigated only upon component failure) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-031` — lubrication_sump_fitting_leak (`PRIMARY`)
- **DON'T:** NEVER leave lubrication sump fittings under-torqued, cross-threaded, or physically damaged on a running power unit
- **WHEN:** After lubrication servicing or during daily operation of sump-lubricated engines reliant solely on daily visual leak checks
- **WHY:** Loose or damaged sump fittings leak engine oil out of the reservoir, starving bearings of lubrication and causing rapid engine overheating, excessive component wear, oil fire on hot surfaces, catastrophic seizure, and environmental spills
- **PROOF:** fmea_dataset_combined.csv (#11 — Lubrication System Sump leak from loose or damaged fittings: Severity 2, Occurrence 2, Detection 2, RPN 8) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-032` — lubrication_core_backpressure_starvation (`PRIMARY`)
- **DON'T:** NEVER allow contaminated engine oil or internal core corrosion to persist in a pressurized lubrication circuit without filtration monitoring
- **WHEN:** When operating engines with aged oil, moisture ingress, or reactive-only lubrication controls where blockage is only investigated after failure
- **WHY:** Contaminated oil and internal corrosion obstruct the lubrication core and oil passages, simultaneously generating destructive upstream hydraulic back-pressure and starving downstream engine components of oil flow
- **PROOF:** fmea_dataset_combined.csv (#12 — Blocked lubrication core from contaminated oil or internal corrosion: Occurrence 3, Detection 3, RPN 18, investigated upon failure) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-033` — fuel_additive_emissions_contamination (`PRIMARY`)
- **DON'T:** NEVER introduce low-grade fuel or unverified fuel additives into engines operating in harsh, particulate-heavy environments
- **WHEN:** During fueling and additive dosing in harsh operating environments where daily and 125-hour inspections provide low contamination detectability
- **WHY:** Poor-quality fuel and incompatible additives combine with harsh environmental contaminants to foul the fuel stream, degrading combustion cleanliness and emissions quality while escaping routine visual checks (Detection 4)
- **PROOF:** fmea_dataset_combined.csv (#14 — Contamination from poor quality fuel/additives and harsh environment: Detection 4, RPN 8) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-034` — sensor_installation_impact_wear (`PRIMARY`)
- **DON'T:** NEVER install engine or drivetrain sensors out of alignment or leave them exposed to direct mechanical impacts
- **WHEN:** During sensor mounting and field operation in high-impact machinery environments lacking proactive sensor-health diagnostics
- **WHY:** Incorrect installation geometry and physical impacts induce mechanical wear on sensor housings and sensing elements, causing complete loss of sensor function that goes undetected until total component failure (RPN 27)
- **PROOF:** fmea_dataset_combined.csv (#15 — Sensors wearing from physical impact and incorrect installation: Severity 3, Occurrence 3, Detection 3, RPN 27) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-035` — breather_cap_oil_mixing_degradation (`PRIMARY`)
- **DON'T:** NEVER run a lubricated assembly with a clogged breather cap, improperly stored lubricant, or mixed incompatible oil grades
- **WHEN:** During bulk oil storage, top-ups, and operation in dirty atmospheres between regular oil-change and Oil Sample Wear Test intervals
- **WHY:** A blocked breather cap traps pressure and moisture while poor storage and mixing incompatible oils break down additive chemistry and viscosity, accelerating component wear and frictional heating with poor early detectability (Detection 4)
- **PROOF:** fmea_dataset_combined.csv (#16 — Degradation of Lubrication from blocked breather cap, poor storage, or mixing oils: Detection 4, RPN 8) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-036` — sensor_surge_ecu_overload (`PRIMARY`)
- **DON'T:** NEVER wire external sensors directly to an ECU power rail without overcurrent and short-circuit surge protection
- **WHEN:** When designing or servicing ECU-to-sensor power distribution circuits where sensor faults are only investigated after component failure
- **WHY:** A short circuit or power surge on a sensor line drives an electrical overload back into the ECU, blowing fuses and causing permanent internal ECU and component damage with severe operational impact (Severity 4, Detection 4, RPN 32)
- **PROOF:** fmea_dataset_combined.csv (#17 — Overloading from shorting of sensor power surge: Severity 4, Occurrence 2, Detection 4, RPN 32) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-037` — planetary_gear_installation_oil_blindspot (`PRIMARY`)
- **DON'T:** NEVER rely solely on periodic oil-sample wear tests to compensate for unverified planetary gear-set installation or impact exposure
- **WHEN:** When assembling, maintaining, or operating planetary gear sets under shock loads without verified installation training and enhanced oil-sample analytics
- **WHY:** Incorrect installation and physical impacts induce severe gear-mesh wear that progresses to tooth stripping, bearing collapse, and structural deformation while routine oil-sample wear tests lag behind (Detection 4, RPN 36)
- **PROOF:** fmea_dataset_combined.csv (#18 — Planetary gear sets wearing from physical impact and incorrect installation: Severity 3, Occurrence 3, Detection 4, RPN 36) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-038` — retarder_valve_seal_and_fitting_integrity (`PRIMARY`)
- **DON'T:** DO NOT operate a retarder valve under reactive-only post-failure inspection or unverified fitting torque and seal seating.
- **WHEN:** During installation, seal replacement, or ongoing heavy-vehicle operation of hydraulic or pneumatic retarder valves.
- **WHY:** Loose fittings, improperly seated or degraded seals, and component wear cause fluid leakage across the retarder valve, leading to reduced or total loss of retarder function that goes undetected until failure occurs.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Retarder Valve Leaking (Severity 3, RPN 12) caused by loose fittings, incorrect installation, and degraded seals under 'Investigated upon component failure' controls. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-039` — axle_bolt_vibration_torque_retention (`PRIMARY`)
- **DON'T:** NEVER leave structural axle mounting bolts unmonitored without scheduled 500-hour torque verification in high-vibration duty cycles.
- **WHEN:** On heavy vehicles or machinery subjected to continuous chassis and driveline vibration without active bolt-retention controls.
- **WHY:** Excessive cyclic vibration overcomes fastener preload when no torque-check control exists, causing bolts to back out so the axle vibrates loose and triggers catastrophic vehicle breakdown.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Loose bolts (Severity 3, RPN 18) causing 'Axle vibrates loose' and vehicle breakdown under 'No current controls', requiring 500-hour service torque checks. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-040` — articulation_driveline_slip_joint_lubrication (`PRIMARY`)
- **DON'T:** DO NOT rely solely on visual inspection at 125-hour service intervals without actively re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During 125-hour preventative maintenance of articulated heavy equipment drivelines operating under cyclic axial slip and torque.
- **WHY:** Grease film in the articulation driveline slip joint thins out over 125-hour operating cycles; without active replenishment, metal-on-metal wear increases sliding friction and transmits elevated mechanical stress into connected driveline components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Articulation Driveline Wearing (Severity 3, RPN 18) from slip-joint lubrication wearing thin despite 125hr visual inspection. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-041` — driveshaft_alignment_and_impact_wear (`PRIMARY`)
- **DON'T:** DO NOT install a driveshaft without verifying concentric alignment or leave driveshafts in service after physical impact without runout inspection.
- **WHEN:** Following driveshaft assembly, replacement, or underbody debris/impact events on drivelines inspected only visually every 125 hours.
- **WHY:** Incorrect installation geometry or physical impact dents and bends induce localized wear and dynamic imbalance, generating excessive rotational vibration that propagates destructive cyclic loads through connected driveline components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Driveshaft Wearing (Severity 3, RPN 12) caused by physical impact and incorrect installation, producing excessive vibration to driveline components. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-042` — hydraulic_suspension_cylinder_seal_installation (`PRIMARY`)
- **DON'T:** DO NOT install hydraulic suspension cylinder seals without verifying gland/rod seating or rely solely on 500-hour Hydraulic SOS oil sampling to catch seal leaks.
- **WHEN:** During hydraulic suspension cylinder rebuilds, seal installation, and operation in impact-prone environments between 500-hour SOS oil checks.
- **WHY:** Incorrect seal installation, general wear, and physical impacts on the cylinder rod or barrel compromise the dynamic pressure seal, causing continuous hydraulic oil loss and degraded suspension cylinder efficiency before 500-hour oil sampling detects contamination.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Hydraulic System Suspension Cylinder Leaking (RPN 12) due to incorrect seal installation, physical impacts, and wear despite 500-hour Hydraulic SOS. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-043` — pressurized_hydraulic_leak_fire_hazard (`PRIMARY`)
- **DON'T:** NEVER tolerate minor hydraulic weepage or unverified hydraulic line/fitting installation near hot engine or exhaust components.
- **WHEN:** In pressurized hydraulic systems assembled or repaired in the field with 500-hour Hydraulic SOS and visual PM as the only controls.
- **WHY:** Incorrect installation or seal/hose wear under operating pressure causes hydraulic fluid leakage that drops system hydraulic pressure, disables actuated components, and creates a direct fire hazard if leaked or atomized oil contacts hot surfaces.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Hydraulic Leaking (Occurrence 3, RPN 12) from incorrect installation and wear resulting in 'Reduced hydraulic Pressure, Loss of function of components, Fire'. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-044` — charged_damper_precharge_loss (`PRIMARY`)
- **DON'T:** DO NOT defer pressure testing of charged damping/accumulator assemblies to corrective post-failure maintenance or install them without charge verification.
- **WHEN:** On gas- or fluid-charged suspension and damping systems subject to seal wear and pressure-charge bleed-down.
- **WHY:** Wear-induced leakage or improper installation depletes internal charge pressure, eliminating damping so unattenuated impact energy transfers directly into structural mounts and causes severe secondary damage to adjacent components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Mechanical failure (Severity 3, RPN 18) from general wear/incorrect installation leading to loss of charge and 'No dampening in system, may cause severe damage to other components'. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-045` — electrical_circuit_rated_capacity_overload (`PRIMARY`)
- **DON'T:** NEVER load electrical harnesses, fuses, or circuit breakers beyond their rated current capacity or rely on PM visual checks to prevent overload.
- **WHEN:** When adding auxiliary electrical loads, repairing wiring harnesses, or sizing fuses and circuit breakers on engine-controlled machinery.
- **WHY:** Exceeding rated conductor or protective-device capacity heats wires, blows fuses, or trips circuit breakers, causing sudden loss of critical electrical subsystems, cascading multi-component failures, and uncommanded engine shutdown.
- **PROOF:** FMEA Failure Records #28 & #29 (data/dataset/fmea_dataset_combined.csv): Fuses & Wires (RPN 18) and Circuit Breakers (Severity 3, RPN 12) Overloading from exceeding rated capacity, causing multiple component failure and engine shutdown. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-046` — flooded_battery_charging_and_electrolyte_maintenance (`PRIMARY`)
- **DON'T:** DO NOT subject serviceable lead-acid batteries to overcharging, undercharging, loose terminal connections, or skipped 125-hour distilled-water top-ups.
- **WHEN:** During charging cycles, terminal servicing, and 125-hour preventative maintenance intervals on heavy machinery batteries.
- **WHY:** Improper charging voltage, high-resistance terminal connections, and electrolyte depletion accelerate plate degradation and premature end of usable life, causing batteries to collapse rapidly under electrical load and fail engine starting.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Battery End of usable life (Occurrence 3, RPN 12) from overcharging/undercharging, poor connections, and lack of distilled water at 125-hour service. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-047` — park_brake_switch_corrosion_lockout (`PRIMARY`)
- **DON'T:** DO NOT leave park brake switch housings or exposed switch wiring unsealed against moisture and mechanical abrasion.
- **WHEN:** In harsh, wet, or debris-exposed operator cabs and chassis harnesses even when daily operational checks are performed.
- **WHY:** Moisture ingress and physical damage to the switch body or harness corrode electrical contacts and conductors, creating open or shorted states that prevent the operator from engaging or disengaging the parking brake.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Park Brake Switch Corrosion (Severity 3, RPN 18) from switch/wiring damage resulting in 'unable to set/ disengage park brake'. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-048` — ecm_drivetrain_sensor_cable_grounding_and_corrosion (`PRIMARY`)
- **DON'T:** NEVER route ECM engine speed or gears sensor cables unprotected from contaminants, abrasion, or adjacent conductors where wires can ground or cross.
- **WHEN:** On Engine Electronic Control Module (ECM) speed and transmission gears sensor harnesses checked only at 500-hour intervals.
- **WHY:** Contaminant ingress corrodes sensor connectors while insulation damage allows signal wires to short to ground or cross adjacent lines, corrupting speed and gear telemetry with false readings and triggering ECM warning lights.
- **PROOF:** FMEA Failure Records #38 & #39 (data/dataset/fmea_dataset_combined.csv): Gears Sensor & ECM Engine Speed Sensor Corrosion (RPN 12) from contaminants, physical damage, and grounding/crossing of cables causing false readings. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-049` — plc_diagnostic_interface_connector_and_config_integrity (`PRIMARY`)
- **DON'T:** DO NOT expose PLC diagnostic interface modules and connectors to unsealed contaminants or deploy port/interface configurations without verification.
- **WHEN:** Around vehicle PLC diagnostic ports and harnesses inspected only on 500-hour service schedules.
- **WHY:** Physical impact to the PLC module or connector pins, wire corrosion, and incorrect interface configuration sever communication buses, rendering technicians completely unable to retrieve fault codes or diagnostic telemetry.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Diagnostic Interfaces Corrosion (RPN 12) from physical damage to PLC module/connectors, wire corrosion, or incorrect configuration blocking diagnostic collection. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-050` — dcu_engine_health_gauge_false_reading_hazard (`PRIMARY`)
- **DON'T:** DO NOT share unshielded routing or omit strain/seal protection on DCU coolant temperature and engine oil pressure gauge cables.
- **WHEN:** On Data Collection Unit (DCU) sensor wiring for engine coolant temperature and oil pressure checked every 125 hours.
- **WHY:** Contaminant-induced corrosion, gauge damage, or cable grounding and cross-shorting alters signals read by the DCU, displaying false temperature and oil-pressure readings that can mask impending engine damage.
- **PROOF:** FMEA Failure Records #41 & #42 (data/dataset/fmea_dataset_combined.csv): DCU Engine Coolant Temperature Gauge & Engine Oil Pressure Gauge Corrosion (RPN 12) from contaminants, gauge damage, and cable grounding/crossing causing false readings. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-051` — camera_terminal_corrosion_blindness (`PRIMARY`)
- **DON'T:** NEVER deploy heavy-machinery vision cameras with unsealed terminals or unprotected wiring while relying solely on daily visual checks without logging failure and replacement intervals.
- **WHEN:** Operating mobile or heavy machinery whose safe movement depends on external camera feeds exposed to moisture, vibration, or impact.
- **WHY:** Physical damage to the camera housing or wiring and progressive corrosion of electrical terminals degrade signal integrity, reducing the ability to move machinery safely before daily visual checks catch internal terminal oxidation.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Sub-Component "Cameras", Failure Mode "Corrosion" caused by physical damage to camera/wiring and corrosion of terminals, Severity 2, RPN 12, reducing ability to move machinery safely. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-052` — fuel_filter_head_leak_ignition (`PRIMARY`)
- **DON'T:** NEVER skip 250-hour scheduled fuel filter change-outs or omit stall-speed, high-idle, and low-idle operational tests after servicing the filter and filter head.
- **WHEN:** Power-unit fuel systems reaching 250-hour service intervals or undergoing fuel filter replacement under pressurized operation.
- **WHY:** Mechanical damage to the fuel filter canister or filter head seating surface creates fuel leaks under operating pressure, starving the engine for power loss while spraying fuel onto hot engine components to cause a fire (Severity 4).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Fuel System / Fuel Filter, Failure Mode "Leaking" from damage to filter/filter head, Severity 4 ("Loss of power, fire"), requiring 250-hour change-out plus stall, high, and low idle tests. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-053` — fuel_injector_unmonitored_terminal_corrosion (`PRIMARY`)
- **DON'T:** NEVER leave fuel injector electrical terminals exposed to contaminating elements without scheduled functional verification at 500-hour service intervals.
- **WHEN:** Power-unit fuel injection systems operating in dusty, humid, or chemically contaminated environments where no continuous terminal-health control exists.
- **WHY:** With zero current controls in place, contaminating elements corrode exposed injector terminals and raise contact resistance, causing intermittent injection signals, cylinder misfiring, and power loss before detection (Detection 3, RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Fuel System / Injectors, Failure Mode "Corrosion" caused by exposure of terminals to contaminating elements, Current Controls "No current controls", Severity 3, RPN 18 ("Loss of power, misfiring"). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-054` — ecu_loose_mount_impact_shutdown (`PRIMARY`)
- **DON'T:** NEVER mount an Engine Control Unit (ECU) loosely or in an impact-exposed location under reactive-only failure monitoring.
- **WHEN:** Power-unit electrical systems subjected to mechanical shock, vibration, or service reassembly around the ECU enclosure.
- **WHY:** Incorrect or loose ECU mounting allows mechanical vibration and physical impacts to fracture seals or connectors, initiating module corrosion and electrical faults that trigger sudden engine shutdown or fire (Severity 4, RPN 16).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Electrical System / ECU, Failure Mode "Corrosion" caused by impacts to ECU module and incorrect or loose mounting, Current Controls "Investigated upon component failure", Severity 4 ("Loss of function, fire, engine shutdown"). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-055` — power_unit_sensor_plug_sealant_omission (`PRIMARY`)
- **DON'T:** NEVER rely on bare visual inspections of power-unit sensor plugs without applying grease/sealant every 125 hours and running idle/stall operational tests every 250 hours.
- **WHEN:** Power-unit electrical sensors operating across 125-hour and 250-hour service intervals in environments exposed to moisture, dust, or fluid contaminants.
- **WHY:** Unsealed sensor terminals and plugs admit contaminating elements that corrode pin contacts beneath intact-looking housings, causing undetected signal degradation and loss of sensor function unless sealed every 125 hours and load-tested at 250 hours (RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Electrical System / Sensors, Failure Mode "Corrosion", RPN 18, requiring greasing/sealant on all connections and plugs every 125 hours and stall/high/low idle operational tests every 250 hours. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-056` — radiator_incorrect_coolant_corrosion_blockage (`PRIMARY`)
- **DON'T:** NEVER substitute unapproved coolant formulations or allow debris into a power-unit cooling circuit between 125-hour radiator blockage checks.
- **WHEN:** Liquid-cooled power-unit radiators during coolant top-offs, flushes, or dusty field operation between 125-hour service intervals.
- **WHY:** Incorrect coolant chemistry corrodes internal cooling-system metals while suspended debris and corrosion scale accumulate in narrow radiator core passages, blocking coolant flow and reducing heat-rejection capacity (Severity 3, Detection 3).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Cooling System / Radiator, Failure Mode "Blockages", Severity 3, caused by debris/contaminants entering coolant and use of incorrect coolant corroding the cooling system. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-057` — coolant_tank_sos_only_blindness (`PRIMARY`)
- **DON'T:** NEVER rely solely on Coolant SOS fluid sampling to catch coolant tank leaks without 125-hour physical tank inspections, 500-hour filter changes, and 2000-hour coolant replacements.
- **WHEN:** Pressurized power-unit cooling systems subject to vibration or physical impacts across 125-hour, 500-hour, and 2000-hour maintenance cycles.
- **WHY:** Physical impacts crack the coolant reservoir wall and breach system pressurization, causing rapid loss of cooling fluid and pressure before periodic fluid chemistry sampling (Coolant SOS) registers any anomaly (Occurrence 3, RPN 12).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Cooling System / Coolant tank, Failure Mode "Leaking" from physical impact tank cracks, Current Controls "Coolant SOS", requiring 125-hour tank inspection, 500-hour filter change, and 2000-hour coolant change. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-058` — maf_sensor_unmonitored_terminal_corrosion (`PRIMARY`)
- **DON'T:** NEVER leave mass air flow (MAF) sensor terminals and plug connections uninspected until failure in contaminant-prone air intake environments.
- **WHEN:** Power-unit air intake systems operating in dusty, humid, or oil-mist environments where MAF diagnostics are purely reactive.
- **WHY:** Contaminants penetrate MAF plug connections and corrode terminals, corrupting intake airflow readings and fuel metering; this produces incomplete combustion (smokey engine), power loss, and unexpected engine shutdown before reactive investigation occurs (RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Air Intake System / Mass air flow sensor, Failure Mode "Corrosion" of terminals and plug connections, Current Controls "Investigated upon component failure", RPN 18 ("Loss of power, smokey engine, engine shutdown"). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-059` — lubrication_sump_fitting_leak_cascade (`PRIMARY`)
- **DON'T:** NEVER operate a power unit with loose or damaged lubrication sump fittings under the assumption that a minor seep only causes housekeeping mess.
- **WHEN:** Engine lubrication sumps after drain/service reassembly or under vibration where fittings can loosen or become damaged.
- **WHY:** Loose or damaged sump fittings bleed crankcase oil volume and pressure, triggering a multi-mode cascade: boundary-lubrication friction, excessive component wear, engine overheating, environmental damage, hot-surface oil fire, and catastrophic engine failure.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Lubrication System / Sump, Failure Mode "Leak" caused by loose or damaged fittings, leading to overheating engine, excessive wearing, fire, catastrophic engine failure, and environmental damage. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-060` — oil_cooler_blockage_dual_pressure_starvation (`PRIMARY`)
- **DON'T:** NEVER run an oil cooler with contaminated oil or unmitigated internal core corrosion under reactive-only failure monitoring.
- **WHEN:** Power-unit lubrication circuits carrying degraded/contaminated oil or operating with corroded heat-exchanger cores.
- **WHY:** Contaminants and internal core corrosion products plug oil-cooler passages, simultaneously starving downstream engine bearings of lubricating flow AND spiking upstream hydraulic back pressure to damage seals, pumps, or cooler internals (Occurrence 3, Detection 3, RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Lubrication System / Oil Cooler, Failure Mode "Blocked" from contaminated oil or internal core corrosion, causing system damage from back pressure and lack of oil flow to engine (RPN 18). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-061` — lubrication_line_impact_exposure (`PRIMARY`)
- **DON'T:** NEVER route exposed power-unit lubrication lines through impact-prone zones without physical protection and daily plus 125-hour line inspections.
- **WHEN:** Pressurized engine lubrication lines exposed to falling debris, tool strikes, or operational impacts during daily and 125-hour cycles.
- **WHY:** Physical impact crimps or ruptures pressurized lubrication lines, simultaneously starving moving engine internals (causing excessive component wear and engine failure) and spraying oil onto hot engine surfaces as a fire hazard (Severity 3, RPN 12).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Lubrication System / Lubrication lines, Failure Mode "Physical damage" from physical impact to lines, causing excessive component wear, engine failure, and possible fire hazard (Severity 3, RPN 12). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-062` — catalytic_converter_fuel_additive_poisoning (`PRIMARY`)
- **DON'T:** NEVER feed poor-quality fuel or unapproved fuel additives into catalytic-converter power units expecting daily or 125-hour visual checks to catch catalyst poisoning.
- **WHEN:** Power-unit exhaust systems equipped with catalytic converters operating in harsh environments or fueled from variable-quality fuel supplies.
- **WHY:** Fuel impurities, incompatible additives, and harsh exhaust contaminants chemically poison or foul the catalytic washcoat without visible external symptoms, degrading emissions quality with poor detectability (Detection 4, highest detection gap in dataset).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Exhaust System / Catalytic converter, Failure Mode "Contamination" from poor quality fuel/additives and harsh environment, Detection 4 (hardest to detect in dataset), reducing emissions quality. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-063` — upbox_sensor_misinstallation_wear_rpn27 (`PRIMARY`)
- **DON'T:** NEVER install Power Train Upbox sensors without alignment/clearance verification or leave them exposed to physical impact under reactive-only monitoring.
- **WHEN:** Power Train Upbox sensor installations and high-vibration drivetrain service where failure is currently investigated only post-failure.
- **WHY:** Incorrect installation geometry or physical impact causes mechanical rubbing and accelerated sensor wear that destroys sensor function; paired with zero preventive controls, this produces the single highest risk priority number (RPN 27, Severity 3, Occurrence 3, Detection 3).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Train / Upbox / Sensors, Failure Mode "Wearing" from physical impact and incorrect installation, Current Controls "Investigated upon component failure", RPN 27 (highest RPN in dataset). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-064` — dropbox_lubrication_breather_contamination (`PRIMARY`)
- **DON'T:** NEVER plug or allow blockage of a power-train dropbox breather cap, nor mix different oils or use poorly stored lubricant in the dropbox.
- **WHEN:** During operation, storage, and scheduled oil-change maintenance of power-train dropbox assemblies.
- **WHY:** Blocking the breather cap or introducing degraded, poorly stored, or mixed oils breaks down lubrication integrity, causing accelerated mechanical wear and excessive heating of internal dropbox components.
- **PROOF:** fmea_dataset_filled.csv entry #16 (Power Train / Dropbox / Lubrication, RPN 8): blocking of the breather cap, poor storage, or mixing of oils degrades lubrication and causes increased wear and heating of components. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-065` — transmission_ecu_sensor_surge_short (`PRIMARY`)
- **DON'T:** DO NOT run unprotected transmission sensor power lines that can short a power surge directly into the transmission Electronic Control Unit (ECU).
- **WHEN:** When operating or wiring power-train transmission ECUs without proactive surge isolation, where faults are only investigated after failure.
- **WHY:** A shorting sensor power surge overloads the transmission ECU rail, blowing fuses and inflicting permanent electrical damage on the ECU and connected components before fault detection occurs.
- **PROOF:** fmea_dataset_filled.csv entry #17 (Power Train / Transmission / Electronic control unit (ECU), Severity 4, Detection 4, RPN 32): shorting of a sensor power surge overloads the ECU, causing blown fuses or permanent ECU/component damage. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-066` — axle_bolt_vibration_torque_loss (`PRIMARY`)
- **DON'T:** DO NOT skip 500-hour torque verification on front and rear axle bolt connections in vibration-prone power-train equipment.
- **WHEN:** In heavy vehicle power trains operating under continuous component vibration with no active fastener-retention controls between 500-hour services.
- **WHY:** Excessive vibration progressively loosens unmonitored axle mounting bolts until the front or rear axle vibrates loose, resulting in sudden structural detachment risk and complete vehicle breakdown.
- **PROOF:** fmea_dataset_filled.csv entry #20 (Power Train / Axles / Front and rear axles, RPN 18): excessive vibration loosens axle bolts with no current controls, causing the axle to vibrate loose and vehicle breakdown; requires 500-hour torque checks. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-067` — articulation_driveline_slip_joint_wear (`PRIMARY`)
- **DON'T:** DO NOT exceed the 125-hour service interval without inspecting and re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During continuous operation of articulated power-train drivelines relying on sliding slip-joint lubrication films.
- **WHY:** As slip-joint lubrication wears thin, sliding friction and localized wear increase rapidly, transferring excessive mechanical stress into connected driveline and power-train components.
- **PROOF:** fmea_dataset_filled.csv entry #21 (Power Train / Drivelines / Articulation Driveline, RPN 18): thinning slip-joint lubrication causes wear and increased stress on connected components, requiring 125-hour inspection and lubrication. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-068` — hydraulic_accumulator_charge_loss (`PRIMARY`)
- **DON'T:** NEVER operate a hydraulic system with worn or improperly installed accumulator fittings without pressure-testing accumulator charge.
- **WHEN:** In pressurized hydraulic systems using accumulators for pulsation dampening and shock control during operation or corrective maintenance.
- **WHY:** Fitting wear or incorrect installation causes loss of accumulator charge and mechanical failure, eliminating hydraulic dampening so undamped pressure transients severely damage other connected components.
- **PROOF:** fmea_dataset_filled.csv entry #26 (Hydraulic System / Accumulators / Fittings, RPN 18): wear or incorrect installation leads to loss of charge, eliminating system dampening and causing severe damage to other components. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-069` — electrical_harness_breaker_overload (`PRIMARY`)
- **DON'T:** DO NOT load electrical wiring harness fuses, wires, or component-box circuit breakers beyond their rated current capacity.
- **WHEN:** When sizing, modifying, or operating vehicle electrical distribution circuits feeding multiple interconnected components.
- **WHY:** Overloading circuits beyond rated capacity blows fuses or trips circuit breakers and can trigger cascading partial or catastrophic multi-component failure and unexpected engine shutdown.
- **PROOF:** fmea_dataset_filled.csv entries #28 and #29 (Electrical System / Wiring Harness Fuses & Wires, RPN 18; Component Box Circuit Breakers, RPN 12): loading beyond rated capacity risks multiple component failure, blown fuses/tripped breakers, and engine shutdown. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-070` — alternator_isolation_switch_load_dump (`PRIMARY`)
- **DON'T:** NEVER shut down an operating machine using the battery isolation switch while the alternator field winding remains energized.
- **WHEN:** During shutdown of engine-driven equipment equipped with a battery isolation switch and an excited alternator charging circuit.
- **WHY:** Turning off the isolation switch forces the energized alternator to run on an open circuit without battery load, generating high voltages that destroy the rectifier and prevent batteries from charging.
- **PROOF:** fmea_dataset_filled.csv entry #30 (Electrical System / Charging and Ignition / Alternator, RPN 27): using the isolation switch to turn off the machine operates the alternator open-circuit with an energized field winding, producing high voltages and rectifier failure. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-071` — battery_electrolyte_charge_degradation (`PRIMARY`)
- **DON'T:** DO NOT neglect 125-hour distilled-water top-ups or allow overcharging, undercharging, and poor terminal connections on vehicle batteries.
- **WHEN:** During routine 125-hour service and operation of heavy-equipment DC charging and ignition battery banks under electrical load.
- **WHY:** Improper charge regulation, poor connections, and depleted electrolyte prematurely end usable battery life, causing machines to function poorly under electrical load, go flat rapidly, and become hard to start.
- **PROOF:** fmea_dataset_filled.csv entry #31 (Electrical System / Charging and Ignition / Batteries, RPN 12): poor maintenance, over/undercharging, and poor connections cause flat batteries and hard starting, requiring distilled water at 125-hour service. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-072` — hvac_evaporator_impact_leak (`PRIMARY`)
- **DON'T:** DO NOT leave an electrical air-conditioning evaporator case exposed to impact or defer inspections solely to 250-hour service intervals.
- **WHEN:** When operating equipment with an electrical air-conditioning evaporator inspected only at 250-hour service intervals or upon component failure.
- **WHY:** Physical impact damage to the evaporator case causes leaks and wearing that render the air-conditioning inoperable, while relying on 250-hour service intervals leaves impact-induced leaks undetected until failure occurs (Severity 2, Occurrence 3, Detection 2, RPN 12).
- **PROOF:** FMEA Failure (fmea_dataset_filled.csv): Electrical System Air-conditioning Evaporator wearing from case impact damage leading to leaks, checked every 250hr (RPN 12). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-073` — plc_alarm_circuit_overload (`PRIMARY`)
- **DON'T:** NEVER run PLC alarm and indicator light sensor cables where contaminants, physical sensor damage, grounding, or cable crossing can occur without electrical isolation.
- **WHEN:** When wiring alarm and light sub-components into a Programmable Logic Controller (PLC) electrical system in harsh or vibration-prone environments.
- **WHY:** Exposure to contaminants, physical damage to sensors, or grounding and crossing of cables produces false readings and electrical overloading on alarm and light lines, damaging both peripheral components and the PLC itself (Severity 2, Occurrence 2, Detection 2, RPN 8).
- **PROOF:** FMEA Failure (fmea_dataset_filled.csv): PLC Alarms and lights overloading caused by contaminant exposure, physical sensor damage, and cable grounding or crossing (RPN 8). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-074` — plc_park_brake_switch_corrosion (`PRIMARY`)
- **DON'T:** DO NOT rely on daily checks alone to protect PLC park brake switch wiring and switch assemblies from physical damage that initiates contact corrosion.
- **WHEN:** When a PLC-controlled park brake switch and its harness are exposed to mechanical wear or wiring damage in an electrical system.
- **WHY:** Damage to the switch or its wiring induces corrosion in the park brake switch circuit, preventing the controller from setting or disengaging the park brake and yielding low detectability even with daily checks (Severity 3, Occurrence 2, Detection 3, RPN 18).
- **PROOF:** FMEA Failure (fmea_dataset_filled.csv): PLC Park Brake Switch corrosion from wiring or switch damage causing inability to set or disengage park brake (Severity 3, Detection 3, RPN 18). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-075` — ecm_plc_sensor_corrosion_routing (`PRIMARY`)
- **DON'T:** NEVER route PLC gears sensors or Engine ECM speed sensors through contaminant-exposed paths with unshielded harnesses or 500-hour-only check intervals.
- **WHEN:** When operating PLC gears sensors or Engine ECM engine speed sensors that are only inspected at 500-hour service intervals.
- **WHY:** Exposure to contaminants, physical sensor damage, or grounding and crossing of cables causes sensor corrosion and false readings that trigger warning lights, while 500-hour inspection intervals result in poor detection capability (Severity 2, Occurrence 2, Detection 3, RPN 12).
- **PROOF:** FMEA Failure Records #38 and #39 (fmea_dataset_filled.csv): PLC Gears Sensor and Engine ECM Engine Speed Sensor corrosion from contaminants, sensor damage, and grounded or crossed cables checked at 500hr intervals (Detection 3, RPN 12). ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-024` — aerospace_tps_operations (`ENCYC`)
- **DON'T:** DO NOT treat prior non-fatal launches with external-tank insulating foam shedding as acceptable safety margin to continue flying without eliminating debris strikes on fragile thermal protection tiles.
- **WHEN:** Reusable orbital launch systems with foam-insulated cryogenic external tanks mounted adjacent to wing thermal protection system (TPS) tiles across multi-flight programs.
- **WHY:** Survival of prior minor or near-catastrophic debris hits reflects statistical luck in strike mass and location rather than structural tolerance; continuing operations without eliminating shedding eventually produces a strike energetic enough to breach the heat shield.
- **PROOF:** Prior Space Shuttle missions experienced external-tank foam shedding causing minor to near-catastrophic damage, normalizing the risk until a foam strike on Space Shuttle Columbia (STS-107) breached left-wing thermal protection tiles and killed all seven astronauts on February 1, 2003. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Columbia_disaster))

### `PHYS-025` — safety_critical_operations (`ENCYC`)
- **DON'T:** DO NOT dismiss field operator overdose or fault reports on software-controlled safety-critical equipment out of engineer confidence in the design.
- **WHEN:** Post-deployment clinical operation of computer-controlled radiation therapy accelerators when operators report unexpected patient injury or anomalous machine behavior.
- **WHY:** Dismissing operator anomalies prevents timely root-cause investigation of rare, non-deterministic software race conditions, leaving lethal failure modes active across subsequent patient treatments.
- **PROOF:** During the 1985–1987 Therac-25 accidents, AECL engineers dismissed end-user reports due to overconfidence, allowing at least six overdose events to occur before the software defects were resolved. ([source](https://en.wikipedia.org/wiki/Therac-25))
