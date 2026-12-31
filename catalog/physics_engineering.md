# Physics & Hard Engineering — Negative-Space Constraints (`25` verified)

> Aerospace, civil, structural, nuclear, thermal & control-system disasters  
> **Compressed constraints:** `25` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `PHYS-001` — aerospace_avionics
- **DON'T:** NEVER leave dead legacy flight-software routines active on a new launch vehicle when its trajectory exceeds the predecessor's kinematic bounds without integer-overflow protection.
- **WHEN (Context/Regime):** Reusing inertial reference platform software from an earlier rocket (Ariane 4) on a launch vehicle (Ariane 5) with higher early-ascent horizontal velocity values.
- **WHY IT BREAKS:** Higher horizontal velocity drives the legacy alignment calculation (Horizontal Bias, BH) past its integer representation limit; lacking overflow protection, unneeded code throws a runtime arithmetic exception in flight.
- **PROOF:** Ariane 5 Flight 501 (V88, 4 June 1996) executed dead Ariane 4 inertial alignment code calculating Horizontal Bias (BH); higher Ariane 5 horizontal velocity caused an unprotected integer overflow 37 seconds after launch, leading to a >US$370M loss. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-002` — aerospace_avionics
- **DON'T:** NEVER configure an exception handler on a non-essential or alignment routine to halt the entire primary inertial navigation system during powered flight.
- **WHEN (Context/Regime):** Real-time guidance execution during powered atmospheric ascent under high aerodynamic loads.
- **WHY IT BREAKS:** Shutting down the whole inertial navigation system removes valid attitude and trajectory state; the launch vehicle immediately veers off its flight path, breaks apart under aerodynamic forces, and triggers automated flight termination.
- **PROOF:** On Ariane flight V88 (4 June 1996), an unhandled/inappropriately handled overflow exception halted the otherwise unaffected inertial navigation system, causing the rocket to veer off course 37 seconds post-launch, disintegrate under aerodynamic forces, and self-destruct with the four Cluster satellites. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-003` — aerospace_engineering
- **DON'T:** DO NOT cut unreinforced square apertures (such as sharp-cornered antenna or window cut-outs) into a pressurized aircraft airframe skin
- **WHEN (Context/Regime):** In pressurized jet airframes exposed to cyclic cabin pressurization and flight loads
- **WHY IT BREAKS:** Square cut-outs introduce dangerous stress concentrations at sharp corners in the pressurized airframe; repeated pressurization and flight cycles drive metal fatigue cracking from those stress risers until the airframe suffers catastrophic mid-flight structural failure.
- **PROOF:** de Havilland DH.106 Comet 1 (1952-1954): within a year of entering commercial service, two Comet aircraft suffered catastrophic mid-flight structural failure from metal fatigue traced to dangerous stress concentrations around square cut-outs for the automatic direction finder (ADF) antennas, forcing withdrawal from service and extensive structural reinforcement redesign. ([source](https://en.wikipedia.org/wiki/De_Havilland_Comet))

### `PHYS-004` — aerospace_propulsion
- **DON'T:** NEVER launch a segmented solid rocket booster relying on rubber O-ring joint seals at ambient temperatures cold enough to stiffen the elastomer below its sealing compliance range.
- **WHEN (Context/Regime):** Solid Rocket Booster (SRB) ignition and ascent in record-low launch-pad ambient temperatures where elastomeric joint seals lose resilience.
- **WHY IT BREAKS:** Extreme cold stiffens the rubber O-rings, reducing their ability to deform and seal the segmented booster joint under combustion pressure; failure of both primary and secondary O-ring seals leads to structural breakup in flight.
- **PROOF:** Space Shuttle Challenger (STS-51-L) broke apart 73 seconds into flight at ~46,000 ft on January 28, 1986, killing all seven crew members after record-low launch-morning temperatures stiffened the primary and secondary rubber O-rings in the right Solid Rocket Booster joint. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Challenger_disaster))

### `PHYS-005` — aerospace_systems_integration
- **DON'T:** DO NOT pass numerical navigation or thruster telemetry across agency-contractor interfaces using mixed unit systems (SI metric vs. US customary) without enforced conversion and interface verification.
- **WHEN (Context/Regime):** Multi-organization spacecraft navigation and orbital insertion software pipelines bridging separate agency and prime-contractor engineering teams.
- **WHY IT BREAKS:** Unreconciled unit mismatches silently bias computed orbital maneuvers, steering the spacecraft onto a trajectory too low in the Martian atmosphere where aerodynamic heating and forces destroy the probe.
- **PROOF:** NASA's Mars Climate Orbiter (launched Dec 11, 1998) was permanently lost on September 23, 1999 during orbital insertion after an SI-metric (NASA) vs. US-customary (Lockheed Martin) measurement mismatch placed it too close to Mars. ([source](https://en.wikipedia.org/wiki/Mars_Climate_Orbiter))

### `PHYS-006` — aerospace_tps_operations
- **DON'T:** NEVER commit an orbital spacecraft to atmospheric re-entry after observed launch-debris impact on wing thermal protection tiles when engineers suspect serious damage without verifying heat-shield integrity.
- **WHEN (Context/Regime):** Orbital mission phase prior to atmospheric re-entry following a confirmed ascent impact on wing leading-edge/TPS tiles.
- **WHY IT BREAKS:** A breach in the thermal protection tiles exposes the orbiter's internal wing structure to hypersonic re-entry plasma; hot atmospheric gases penetrate the heat shield, destroy internal wing structure, and cause loss of aerodynamic stability and vehicle breakup.
- **PROOF:** During STS-107 launch, external-tank foam struck Space Shuttle Columbia's left-wing TPS tiles; although some engineers suspected serious damage, Columbia proceeded to re-entry on February 1, 2003, where hot gases penetrated the wing and destroyed the orbiter. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Columbia_disaster))

### `PHYS-007` — electrical_power_systems
- **DON'T:** DO NOT rely on a single control-room alarm software system without fault-tolerant, independent operator alerting for transmission-line voltage drops on interconnected grids
- **WHEN (Context/Regime):** When operating interconnected regional electricity transmission networks under heavy load where line voltage drops require prompt manual or automated load redistribution
- **WHY IT BREAKS:** A software bug that silently suppresses or fails to display control-room alarms blinds operators to overloaded transmission lines dropping in voltage; without timely load redistribution, a localized line failure that could have been contained propagates across interconnected lines into a cascading regional grid collapse.
- **PROOF:** Northeast blackout of 2003 (August 14, 2003): a software bug in FirstEnergy's control-room alarm system left operators unaware of voltage drops on overloaded transmission lines and the need to redistribute load, causing a manageable local outage to cascade across the Northeast regional electricity distribution system and affect ~55 million people across eight U.S. states and Ontario. ([source](https://en.wikipedia.org/wiki/Northeast_blackout_of_2003))

### `PHYS-008` — flight_control_certification
- **DON'T:** NEVER remove references to an active automated flight-control augmentation system from the aircrew flight manual during aircraft certification.
- **WHEN (Context/Regime):** Certifying and fielding a commercial airliner variant equipped with a new automated pitch/flight-control augmentation feature (Boeing 737 MAX, 2016–2019).
- **WHY IT BREAKS:** Excluding an active flight-control feature from the flight manual prevents aircrews from recognizing its authority, triggers, and failure behavior when a sensor or system fault causes repeated uncommanded inputs in flight.
- **PROOF:** In 2016, the FAA approved Boeing's request to omit MCAS (Maneuvering Characteristics Augmentation System) from the 737 MAX aircrew flight manual; MCAS contributed to the fatal crashes of Lion Air 610 (Oct 2018) and Ethiopian Airlines 302 (Mar 2019), killing 346 people and grounding 387 aircraft worldwide. ([source](https://en.wikipedia.org/wiki/Boeing_737_MAX_groundings))

### `PHYS-009` — geotechnical_computational_mechanics
- **DON'T:** Do NOT use standalone FEM to model post-failure slope runout, and do NOT use standalone MPM to model slope failure initiation.
- **WHEN (Context/Regime):** Simulating full-lifecycle geotechnical slope failures or granular column collapses covering both small-strain initiation and large-deformation runout.
- **WHY IT BREAKS:** FEM captures initiation accurately but suffers severe mesh distortion under large deformations during runout, whereas MPM handles indefinite deformations via free-moving material points but suffers boundary-condition limitations and reduced stress-distribution accuracy during initiation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") demonstrates across two granular column failures and two slope failures that neither standalone FEM nor standalone MPM accurately models both initiation and post-failure runout without sequential hybridization. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-010` — geotechnical_computational_mechanics
- **DON'T:** Do NOT execute the FEM-to-MPM handoff in a sequential hybrid slope-failure simulation before failure initiation has occurred OR after excessive FEM mesh distortion has already developed.
- **WHEN (Context/Regime):** Performing sequential hybrid FEM-to-MPM state transfer for slope failure or granular column collapse modeling.
- **WHY IT BREAKS:** Transferring too early pushes the initiation phase into MPM where stress accuracy and boundary conditions degrade; transferring too late carries distorted FEM mesh errors into the MPM runout simulation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") establishes from two granular column and two slope failure simulations that the FEM-to-MPM transfer time must fall strictly after the initiation mechanism and before excessive mesh distortion. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-011` — geotechnical_seepage_soil_mechanics
- **DON'T:** Do NOT permit an excessive hydraulic gradient (too high a pressure difference across too short a seepage flow path) through or beneath a granular-soil dam embankment or foundation.
- **WHEN (Context/Regime):** When a water-retaining dam creates a steep reservoir-to-tailwater pressure differential across a short flow path through granular soil.
- **WHY IT BREAKS:** Per Darcy's Law, a high hydraulic gradient accelerates seepage water between soil grains; pore water pushes particles apart against gravity, destroying the inter-particle friction that provides granular soil its shear strength and triggering quicksand-like structural failure.
- **PROOF:** In Practical Engineering's 'How Quicksand Causes Dam Failures', Grady uses a clear acrylic dam cross-section model to show that raising the hydraulic gradient under Darcy's Law forces high-rate seepage between soil particles, stripping away inter-particle friction and soil shear strength. ([source](https://www.youtube.com/watch?v=eImtYyuQCZ8))

### `PHYS-012` — hydraulic_transients_pump_controls
- **DON'T:** Do NOT allow pipeline pumps to stop abruptly without rotational inertia (such as flywheels) or controlled spin-down rates in large liquid pipelines.
- **WHEN (Context/Regime):** When designing and specifying operational controls for pumped large-scale water pipelines susceptible to power loss or rapid shutdown.
- **WHY IT BREAKS:** Instantaneous pump stoppage collapses the deceleration window for the entire fluid column, generating steep water-hammer pressure surges rather than gradual momentum dissipation.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady identifies adding flywheels to pumps so they spin down slowly—increasing the time over which momentum changes—alongside operational limits on valve opening/closing speeds as standard engineering controls against pipeline rupture. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-013` — hydraulic_transients_water_hammer
- **DON'T:** Do NOT snap-close valves rapidly at the downstream end of long, large-diameter, or high-velocity liquid pipelines.
- **WHEN (Context/Regime):** When shutting off flow in confined liquid-filled pipelines, particularly large-diameter transmission mains or high-flow lines.
- **WHY IT BREAKS:** Because water is effectively incompressible, abruptly arresting millions of kilograms of moving fluid leaves its momentum nowhere to dissipate, converting kinetic energy into an extreme pressure shockwave against the valve and pipe walls that can rupture the pipeline like a bomb.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates both via momentum calculation (80 million kg of water in a 1 m diameter, 100 km pipeline—equivalent to ~10 freight trains) and on an instrumented 30 m PVC test pipeline that sudden valve closure produces violent pressure spikes whereas gentle closure sharply attenuates them. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-014` — non_hermitian_quantum_numerics
- **DON'T:** Do NOT assume an accurate eigenvalue spectrum guarantees accurate non-Hermitian Hamiltonian time evolution, and do NOT trust numerical diagonalization or evolution of NHSE systems without checking the eigenvector condition number.
- **WHEN (Context/Regime):** Numerically diagonalizing or time-evolving non-Hermitian Hamiltonians exhibiting the non-Hermitian skin effect (NHSE), such as Hatano-Nelson or symplectic Hatano-Nelson models, at moderate-to-large system sizes.
- **WHY IT BREAKS:** Strong non-normality from the NHSE causes the condition number to scale exponentially with system size; rounding errors corrupt wave functions far earlier than eigenvalues, so wave-function instability breaks Hamiltonian evolution even when the computed spectrum remains accurate.
- **PROOF:** arXiv:2504.07812v3 ("Numerical instability of non-Hermitian Hamiltonian evolutions") compares high-precision calculations on Hatano-Nelson and symplectic Hatano-Nelson models against Kawabata et al. (Phys. Rev. X 13, 021007, 2023), showing exponential condition-number scaling and inaccurate evolution despite a reliable spectrum. ([source](http://arxiv.org/abs/2504.07812v3))

### `PHYS-015` — nuclear_engineering
- **DON'T:** DO NOT proceed with blackout-cooling simulation tests or initiate a reactor shutdown while a nuclear reactor is in an unstable state following an accidental power drop
- **WHEN (Context/Regime):** During nuclear reactor testing or operation after an unintended drop in reactor power has placed the core into an unstable operating regime
- **WHY IT BREAKS:** Executing a shutdown while the reactor is already unstable can interact with underlying reactor design flaws to produce an uncontrollable power surge instead of halting the reaction; the surge ruptures reactor components, causes loss of coolant, and triggers destructive steam explosions.
- **PROOF:** Chernobyl disaster (April 26, 1986, reactor 4): operators conducted a test simulating reactor cooling in blackout conditions after an accidental drop in reactor power, then shut down the reactor while unstable; underlying design flaws triggered an uncontrollable power surge, rupturing reactor components, losing coolant, and causing steam explosions (500,000+ response personnel; estimated US$700 billion total cost). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `PHYS-016` — nuclear_engineering
- **DON'T:** DO NOT leave a nuclear plant's backup energy sources for post-shutdown cooling vulnerable to the same extreme seismic or flooding hazard that severs the external electrical grid
- **WHEN (Context/Regime):** In nuclear power plants located in earthquake- and tsunami-prone regions, where active reactor cooling remains mandatory even after reactor shutdown
- **WHY IT BREAKS:** Reactor shutdown does not eliminate the need for active cooling; when an earthquake and tsunami simultaneously knock out the offsite electrical grid and damage nearly all on-site backup power sources via common-mode failure, the resulting inability to cool the shut-down reactors compromises containment and releases radioactive contaminants into the environment.
- **PROOF:** Fukushima Daiichi nuclear accident (March 11, 2011): the Tōhoku earthquake and tsunami caused electrical grid failure and simultaneously damaged nearly all of the plant's backup energy sources, preventing sufficient cooling of the reactors after shutdown, compromising containment, and releasing radioactive contaminants. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `PHYS-017` — pipeline_sizing_flow_velocity
- **DON'T:** Do NOT undersize pipeline diameters solely to save upfront pipe cost when conveying large volumetric flow rates in valved or pumped systems.
- **WHEN (Context/Regime):** During hydraulic design of pressurized water pipelines that will experience valve closures or pump shutoffs.
- **WHY IT BREAKS:** Reducing pipe diameter for a fixed flow rate forces higher fluid velocity, increasing the momentum change upon sudden flow stoppage and amplifying destructive hydraulic transient pressure spikes.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady shows on a fixed-diameter 30 m PVC test rig that higher flow velocities produce proportionally larger pressure spikes upon valve closure, noting that smaller, cheaper pipes raise flow velocity and worsen water hammer. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-018` — plasma_em_pic_simulation
- **DON'T:** Do NOT run Electromagnetic Particle-in-Cell (EM-PIC) simulations of relativistically drifting cold plasmas with standard grid Maxwell solvers and unfiltered high-|k| modes.
- **WHEN (Context/Regime):** Simulating a cold plasma drifting at relativistic velocities in an EM-PIC code.
- **WHY IT BREAKS:** Numerical dispersion in grid Maxwell solvers couples the drifting plasma's beam modes to electromagnetic modes in Fourier space, driving an unphysical instability; a spectral solver with a |k| low-pass filter suppresses this coupling without altering modes of physical interest or lowest-Brillouin-zone EM modes.
- **PROOF:** arXiv:1211.0953v2 ("Numerical instability due to relativistic plasma drift in EM-PIC simulations") derives the numerical dispersion relation and asymptotic growth rate matching 3D EM-PIC simulations, and shows that a spectral solver combined with a |k| low-pass filter eliminates the instability while preserving physical modes. ([source](http://arxiv.org/abs/1211.0953v2))

### `PHYS-019` — safety_critical_software
- **DON'T:** NEVER allow unsynchronized concurrent execution (race conditions) in software paths controlling safety-critical physical dose or actuator delivery.
- **WHEN (Context/Regime):** Real-time multitasking software directly controlling high-energy medical radiation therapy beams (Therac-25, 1982–1987).
- **WHY IT BREAKS:** Concurrent programming race conditions corrupt control state during operator-machine sequencing, causing the accelerator to emit radiation up to 250x normal intensity without physical attenuation.
- **PROOF:** AECL's Therac-25 linear accelerator suffered at least six radiation overdose incidents between 1985 and 1987, including patient deaths, after race conditions delivered up to 250 times the normal radiation dose. ([source](https://en.wikipedia.org/wiki/Therac-25))

### `PHYS-020` — structural_aerodynamics
- **DON'T:** DO NOT keep a long-span suspension bridge in service relying solely on retrofit damping measures when wind induces persistent vertical deck oscillation from construction onward.
- **WHEN (Context/Regime):** Long-span suspension bridges (third-longest main span class) exposed to moderate steady winds (~40 mph / 64 km/h) after exhibiting vertical deck galloping.
- **WHY IT BREAKS:** Surface damping retrofits fail to eliminate the underlying aeroelastic instability; steady wind feeds energy into an alternating twisting (torsional) oscillation whose amplitude grows until the deck structurally tears apart.
- **PROOF:** The 1940 Tacoma Narrows Bridge ("Galloping Gertie") exhibited vertical wind-driven motion from deck construction onward that persisted despite several damping measures, before collapsing on November 7, 1940 in 40 mph (64 km/h) winds. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `PHYS-021` — structural_engineering
- **DON'T:** DO NOT fire a general contractor to override their structural objections to load-bearing concrete column changes and replace them with a captive in-house builder to push through unvetted structural modifications
- **WHEN (Context/Regime):** During construction and post-completion structural modifications of multi-story reinforced-concrete commercial buildings
- **WHY IT BREAKS:** Removing an independent general contractor who refuses structurally questionable column alterations eliminates engineering resistance to unsafe modifications of load-bearing concrete support columns; combined with further unsafe modifications across the structure's lifespan, the columns fail under load, causing catastrophic collapse and criminal negligence liability.
- **PROOF:** Sampoong Department Store collapse (June 29, 1995, Seoul): chairman Lee Joon wanted changes to the concrete support columns that raised structural concerns, fired the general contractor when they resisted, completed construction with his in-house company, and made additional unsafe modifications over the building's lifespan; the building collapsed, killing 502 and injuring 937 (Lee Joon convicted of criminal negligence, 10 years 6 months reduced to 7 years 6 months on appeal). ([source](https://en.wikipedia.org/wiki/Sampoong_Department_Store_collapse))

### `PHYS-022` — wave_celerity_surge_suppression
- **DON'T:** Do NOT build rigid, high-wave-celerity confined piping networks without elastic surge-attenuation elements (such as air-bladder anti-surge devices, spring-loaded relief valves, or free-surface water towers).
- **WHEN (Context/Regime):** When designing rigid-material or buried-ground water pipelines where high wave celerity prevents natural pipe-wall flex from absorbing pressure transients.
- **WHY IT BREAKS:** In a rigid confined system, high wave celerity allows hydraulic pressure waves to propagate rapidly and reflect back and forth with minimal attenuation until cumulative pressure spikes break valves, joints, or pipe walls.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates on his 30 m rig that adding an air-bladder anti-surge device absorbs shock energy and reduces peak pressure, and cites spring-loaded relief valves and urban water towers (allowing a free surface to move) as necessary to attenuate waves in rigid buried pipe networks. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-023` — wireless_networked_control
- **DON'T:** Do NOT model wireless broadcast average consensus assuming uncorrelated link outages when predicting convergence speed or jointly optimizing control and network parameters.
- **WHEN (Context/Regime):** Finite, fixed relative formations of possibly mobile wireless nodes running average consensus over framed slotted ALOHA broadcast channels subject to path loss, interference, and Nakagami fading.
- **WHY IT BREAKS:** Shared interference and fading geometry induce correlated packet outages across broadcast links, altering the L2-joint spectral and numerical radii that govern consensus convergence speed (making convergence faster under positive correlation than uncorrelated models predict) and miscalibrating joint control-network parameter choices.
- **PROOF:** "Analytical Derivation of Outage Correlation in Random Media Access with Application to Average Consensus in Wireless Networks: Extended Paper Version" (arXiv:2007.09120v1) analytically derives outage correlation under Nakagami fading and applies it to L2-joint spectral and numerical radii, demonstrating convergence speed diverges significantly from the uncorrelated-outage model. ([source](http://arxiv.org/abs/2007.09120v1))

## Tier A — Repeated Empirical Failure Modes & Postmortems (2)

### `PHYS-024` — aerospace_tps_operations
- **DON'T:** DO NOT treat prior non-fatal launches with external-tank insulating foam shedding as acceptable safety margin to continue flying without eliminating debris strikes on fragile thermal protection tiles.
- **WHEN (Context/Regime):** Reusable orbital launch systems with foam-insulated cryogenic external tanks mounted adjacent to wing thermal protection system (TPS) tiles across multi-flight programs.
- **WHY IT BREAKS:** Survival of prior minor or near-catastrophic debris hits reflects statistical luck in strike mass and location rather than structural tolerance; continuing operations without eliminating shedding eventually produces a strike energetic enough to breach the heat shield.
- **PROOF:** Prior Space Shuttle missions experienced external-tank foam shedding causing minor to near-catastrophic damage, normalizing the risk until a foam strike on Space Shuttle Columbia (STS-107) breached left-wing thermal protection tiles and killed all seven astronauts on February 1, 2003. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Columbia_disaster))

### `PHYS-025` — safety_critical_operations
- **DON'T:** DO NOT dismiss field operator overdose or fault reports on software-controlled safety-critical equipment out of engineer confidence in the design.
- **WHEN (Context/Regime):** Post-deployment clinical operation of computer-controlled radiation therapy accelerators when operators report unexpected patient injury or anomalous machine behavior.
- **WHY IT BREAKS:** Dismissing operator anomalies prevents timely root-cause investigation of rare, non-deterministic software race conditions, leaving lethal failure modes active across subsequent patient treatments.
- **PROOF:** During the 1985–1987 Therac-25 accidents, AECL engineers dismissed end-user reports due to overconfidence, allowing at least six overdose events to occur before the software defects were resolved. ([source](https://en.wikipedia.org/wiki/Therac-25))
