# Physics & Hard Engineering (`22` distilled walls · `6` Diamond S3)

> Aerospace, civil, structural, nuclear, thermal & control-system disasters  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (12)

### `PHYS-009` — geotechnical_computational_mechanics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use standalone FEM to model post-failure slope runout, and do NOT use standalone MPM to model slope failure initiation.
- **WHEN:** Simulating full-lifecycle geotechnical slope failures or granular column collapses covering both small-strain initiation and large-deformation runout.
- **WHY:** FEM captures initiation accurately but suffers severe mesh distortion under large deformations during runout, whereas MPM handles indefinite deformations via free-moving material points but suffers boundary-condition limitations and reduced stress-distribution accuracy during initiation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") demonstrates across two granular column failures and two slope failures that neither standalone FEM nor standalone MPM accurately models both initiation and post-failure runout without sequential hybridization. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-010` — geotechnical_computational_mechanics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT execute the FEM-to-MPM handoff in a sequential hybrid slope-failure simulation before failure initiation has occurred OR after excessive FEM mesh distortion has already developed.
- **WHEN:** Performing sequential hybrid FEM-to-MPM state transfer for slope failure or granular column collapse modeling.
- **WHY:** Transferring too early pushes the initiation phase into MPM where stress accuracy and boundary conditions degrade; transferring too late carries distorted FEM mesh errors into the MPM runout simulation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") establishes from two granular column and two slope failure simulations that the FEM-to-MPM transfer time must fall strictly after the initiation mechanism and before excessive mesh distortion. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-014` — non_hermitian_quantum_numerics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume an accurate eigenvalue spectrum guarantees accurate non-Hermitian Hamiltonian time evolution, and do NOT trust numerical diagonalization or evolution of NHSE systems without checking the eigenvector condition number.
- **WHEN:** Numerically diagonalizing or time-evolving non-Hermitian Hamiltonians exhibiting the non-Hermitian skin effect (NHSE), such as Hatano-Nelson or symplectic Hatano-Nelson models, at moderate-to-large system sizes.
- **WHY:** Strong non-normality from the NHSE causes the condition number to scale exponentially with system size; rounding errors corrupt wave functions far earlier than eigenvalues, so wave-function instability breaks Hamiltonian evolution even when the computed spectrum remains accurate.
- **PROOF:** arXiv:2504.07812v3 ("Numerical instability of non-Hermitian Hamiltonian evolutions") compares high-precision calculations on Hatano-Nelson and symplectic Hatano-Nelson models against Kawabata et al. (Phys. Rev. X 13, 021007, 2023), showing exponential condition-number scaling and inaccurate evolution despite a reliable spectrum. ([source](http://arxiv.org/abs/2504.07812v3))

### `PHYS-018` — plasma_em_pic_simulation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT run Electromagnetic Particle-in-Cell (EM-PIC) simulations of relativistically drifting cold plasmas with standard grid Maxwell solvers and unfiltered high-|k| modes.
- **WHEN:** Simulating a cold plasma drifting at relativistic velocities in an EM-PIC code.
- **WHY:** Numerical dispersion in grid Maxwell solvers couples the drifting plasma's beam modes to electromagnetic modes in Fourier space, driving an unphysical instability; a spectral solver with a |k| low-pass filter suppresses this coupling without altering modes of physical interest or lowest-Brillouin-zone EM modes.
- **PROOF:** arXiv:1211.0953v2 ("Numerical instability due to relativistic plasma drift in EM-PIC simulations") derives the numerical dispersion relation and asymptotic growth rate matching 3D EM-PIC simulations, and shows that a spectral solver combined with a |k| low-pass filter eliminates the instability while preserving physical modes. ([source](http://arxiv.org/abs/1211.0953v2))

### `PHYS-023` — wireless_networked_control (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT model wireless broadcast average consensus assuming uncorrelated link outages when predicting convergence speed or jointly optimizing control and network parameters.
- **WHEN:** Finite, fixed relative formations of possibly mobile wireless nodes running average consensus over framed slotted ALOHA broadcast channels subject to path loss, interference, and Nakagami fading.
- **WHY:** Shared interference and fading geometry induce correlated packet outages across broadcast links, altering the L2-joint spectral and numerical radii that govern consensus convergence speed (making convergence faster under positive correlation than uncorrelated models predict) and miscalibrating joint control-network parameter choices.
- **PROOF:** "Analytical Derivation of Outage Correlation in Random Media Access with Application to Average Consensus in Wireless Networks: Extended Paper Version" (arXiv:2007.09120v1) analytically derives outage correlation under Nakagami fading and applies it to L2-joint spectral and numerical radii, demonstrating convergence speed diverges significantly from the uncorrelated-outage model. ([source](http://arxiv.org/abs/2007.09120v1))

### `PHYS-011` — geotechnical_seepage_soil_mechanics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT permit an excessive hydraulic gradient (too high a pressure difference across too short a seepage flow path) through or beneath a granular-soil dam embankment or foundation.
- **WHEN:** When a water-retaining dam creates a steep reservoir-to-tailwater pressure differential across a short flow path through granular soil.
- **WHY:** Per Darcy's Law, a high hydraulic gradient accelerates seepage water between soil grains; pore water pushes particles apart against gravity, destroying the inter-particle friction that provides granular soil its shear strength and triggering quicksand-like structural failure.
- **PROOF:** In Practical Engineering's 'How Quicksand Causes Dam Failures', Grady uses a clear acrylic dam cross-section model to show that raising the hydraulic gradient under Darcy's Law forces high-rate seepage between soil particles, stripping away inter-particle friction and soil shear strength. ([source](https://www.youtube.com/watch?v=eImtYyuQCZ8))

### `PHYS-012` — hydraulic_transients_pump_controls (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT allow pipeline pumps to stop abruptly without rotational inertia (such as flywheels) or controlled spin-down rates in large liquid pipelines.
- **WHEN:** When designing and specifying operational controls for pumped large-scale water pipelines susceptible to power loss or rapid shutdown.
- **WHY:** Instantaneous pump stoppage collapses the deceleration window for the entire fluid column, generating steep water-hammer pressure surges rather than gradual momentum dissipation.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady identifies adding flywheels to pumps so they spin down slowly—increasing the time over which momentum changes—alongside operational limits on valve opening/closing speeds as standard engineering controls against pipeline rupture. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-017` — pipeline_sizing_flow_velocity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT undersize pipeline diameters solely to save upfront pipe cost when conveying large volumetric flow rates in valved or pumped systems.
- **WHEN:** During hydraulic design of pressurized water pipelines that will experience valve closures or pump shutoffs.
- **WHY:** Reducing pipe diameter for a fixed flow rate forces higher fluid velocity, increasing the momentum change upon sudden flow stoppage and amplifying destructive hydraulic transient pressure spikes.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady shows on a fixed-diameter 30 m PVC test rig that higher flow velocities produce proportionally larger pressure spikes upon valve closure, noting that smaller, cheaper pipes raise flow velocity and worsen water hammer. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-022` — wave_celerity_surge_suppression (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT build rigid, high-wave-celerity confined piping networks without elastic surge-attenuation elements (such as air-bladder anti-surge devices, spring-loaded relief valves, or free-surface water towers).
- **WHEN:** When designing rigid-material or buried-ground water pipelines where high wave celerity prevents natural pipe-wall flex from absorbing pressure transients.
- **WHY:** In a rigid confined system, high wave celerity allows hydraulic pressure waves to propagate rapidly and reflect back and forth with minimal attenuation until cumulative pressure spikes break valves, joints, or pipe walls.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates on his 30 m rig that adding an air-bladder anti-surge device absorbs shock energy and reduces peak pressure, and cites spring-loaded relief valves and urban water towers (allowing a free surface to move) as necessary to attenuate waves in rigid buried pipe networks. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-001` — aerospace_avionics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER leave dead legacy flight-software routines active on a new launch vehicle when its trajectory exceeds the predecessor's kinematic bounds without integer-overflow protection.
- **WHEN:** Reusing inertial reference platform software from an earlier rocket (Ariane 4) on a launch vehicle (Ariane 5) with higher early-ascent horizontal velocity values.
- **WHY:** Higher horizontal velocity drives the legacy alignment calculation (Horizontal Bias, BH) past its integer representation limit; lacking overflow protection, unneeded code throws a runtime arithmetic exception in flight.
- **PROOF:** Ariane 5 Flight 501 (V88, 4 June 1996) executed dead Ariane 4 inertial alignment code calculating Horizontal Bias (BH); higher Ariane 5 horizontal velocity caused an unprotected integer overflow 37 seconds after launch, leading to a >US$370M loss. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-002` — aerospace_avionics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER configure an exception handler on a non-essential or alignment routine to halt the entire primary inertial navigation system during powered flight.
- **WHEN:** Real-time guidance execution during powered atmospheric ascent under high aerodynamic loads.
- **WHY:** Shutting down the whole inertial navigation system removes valid attitude and trajectory state; the launch vehicle immediately veers off its flight path, breaks apart under aerodynamic forces, and triggers automated flight termination.
- **PROOF:** On Ariane flight V88 (4 June 1996), an unhandled/inappropriately handled overflow exception halted the otherwise unaffected inertial navigation system, causing the rocket to veer off course 37 seconds post-launch, disintegrate under aerodynamic forces, and self-destruct with the four Cluster satellites. ([source](https://en.wikipedia.org/wiki/Ariane_flight_V88))

### `PHYS-020` — structural_aerodynamics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT keep a long-span suspension bridge in service relying solely on retrofit damping measures when wind induces persistent vertical deck oscillation from construction onward.
- **WHEN:** Long-span suspension bridges (third-longest main span class) exposed to moderate steady winds (~40 mph / 64 km/h) after exhibiting vertical deck galloping.
- **WHY:** Surface damping retrofits fail to eliminate the underlying aeroelastic instability; steady wind feeds energy into an alternating twisting (torsional) oscillation whose amplitude grows until the deck structurally tears apart.
- **PROOF:** The 1940 Tacoma Narrows Bridge ("Galloping Gertie") exhibited vertical wind-driven motion from deck construction onward that persisted despite several damping measures, before collapsing on November 7, 1940 in 40 mph (64 km/h) winds. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

## Tier A — Empirical Failure Modes & Postmortems (10)

### `PHYS-070` — alternator_isolation_switch_load_dump (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER shut down an operating machine using the battery isolation switch while the alternator field winding remains energized.
- **WHEN:** During shutdown of engine-driven equipment equipped with a battery isolation switch and an excited alternator charging circuit.
- **WHY:** Turning off the isolation switch forces the energized alternator to run on an open circuit without battery load, generating high voltages that destroy the rectifier and prevent batteries from charging.
- **PROOF:** fmea_dataset_filled.csv entry #30 (Electrical System / Charging and Ignition / Alternator, RPN 27): using the isolation switch to turn off the machine operates the alternator open-circuit with an energized field winding, producing high voltages and rectifier failure. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-036` — sensor_surge_ecu_overload (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER wire external sensors directly to an ECU power rail without overcurrent and short-circuit surge protection
- **WHEN:** When designing or servicing ECU-to-sensor power distribution circuits where sensor faults are only investigated after component failure
- **WHY:** A short circuit or power surge on a sensor line drives an electrical overload back into the ECU, blowing fuses and causing permanent internal ECU and component damage with severe operational impact (Severity 4, Detection 4, RPN 32)
- **PROOF:** fmea_dataset_combined.csv (#17 — Overloading from shorting of sensor power surge: Severity 4, Occurrence 2, Detection 4, RPN 32) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-065` — transmission_ecu_sensor_surge_short (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT run unprotected transmission sensor power lines that can short a power surge directly into the transmission Electronic Control Unit (ECU).
- **WHEN:** When operating or wiring power-train transmission ECUs without proactive surge isolation, where faults are only investigated after failure.
- **WHY:** A shorting sensor power surge overloads the transmission ECU rail, blowing fuses and inflicting permanent electrical damage on the ECU and connected components before fault detection occurs.
- **PROOF:** fmea_dataset_filled.csv entry #17 (Power Train / Transmission / Electronic control unit (ECU), Severity 4, Detection 4, RPN 32): shorting of a sensor power surge overloads the ECU, causing blown fuses or permanent ECU/component damage. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-040` — articulation_driveline_slip_joint_lubrication (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on visual inspection at 125-hour service intervals without actively re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During 125-hour preventative maintenance of articulated heavy equipment drivelines operating under cyclic axial slip and torque.
- **WHY:** Grease film in the articulation driveline slip joint thins out over 125-hour operating cycles; without active replenishment, metal-on-metal wear increases sliding friction and transmits elevated mechanical stress into connected driveline components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Articulation Driveline Wearing (Severity 3, RPN 18) from slip-joint lubrication wearing thin despite 125hr visual inspection. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-044` — charged_damper_precharge_loss (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT defer pressure testing of charged damping/accumulator assemblies to corrective post-failure maintenance or install them without charge verification.
- **WHEN:** On gas- or fluid-charged suspension and damping systems subject to seal wear and pressure-charge bleed-down.
- **WHY:** Wear-induced leakage or improper installation depletes internal charge pressure, eliminating damping so unattenuated impact energy transfers directly into structural mounts and causes severe secondary damage to adjacent components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Mechanical failure (Severity 3, RPN 18) from general wear/incorrect installation leading to loss of charge and 'No dampening in system, may cause severe damage to other components'. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-052` — fuel_filter_head_leak_ignition (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER skip 250-hour scheduled fuel filter change-outs or omit stall-speed, high-idle, and low-idle operational tests after servicing the filter and filter head.
- **WHEN:** Power-unit fuel systems reaching 250-hour service intervals or undergoing fuel filter replacement under pressurized operation.
- **WHY:** Mechanical damage to the fuel filter canister or filter head seating surface creates fuel leaks under operating pressure, starving the engine for power loss while spraying fuel onto hot engine components to cause a fire (Severity 4).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Fuel System / Fuel Filter, Failure Mode "Leaking" from damage to filter/filter head, Severity 4 ("Loss of power, fire"), requiring 250-hour change-out plus stall, high, and low idle tests. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-055` — power_unit_sensor_plug_sealant_omission (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely on bare visual inspections of power-unit sensor plugs without applying grease/sealant every 125 hours and running idle/stall operational tests every 250 hours.
- **WHEN:** Power-unit electrical sensors operating across 125-hour and 250-hour service intervals in environments exposed to moisture, dust, or fluid contaminants.
- **WHY:** Unsealed sensor terminals and plugs admit contaminating elements that corrode pin contacts beneath intact-looking housings, causing undetected signal degradation and loss of sensor function unless sealed every 125 hours and load-tested at 250 hours (RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Electrical System / Sensors, Failure Mode "Corrosion", RPN 18, requiring greasing/sealant on all connections and plugs every 125 hours and stall/high/low idle operational tests every 250 hours. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-067` — articulation_driveline_slip_joint_wear (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT exceed the 125-hour service interval without inspecting and re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During continuous operation of articulated power-train drivelines relying on sliding slip-joint lubrication films.
- **WHY:** As slip-joint lubrication wears thin, sliding friction and localized wear increase rapidly, transferring excessive mechanical stress into connected driveline and power-train components.
- **PROOF:** fmea_dataset_filled.csv entry #21 (Power Train / Drivelines / Articulation Driveline, RPN 18): thinning slip-joint lubrication causes wear and increased stress on connected components, requiring 125-hour inspection and lubrication. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-068` — hydraulic_accumulator_charge_loss (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER operate a hydraulic system with worn or improperly installed accumulator fittings without pressure-testing accumulator charge.
- **WHEN:** In pressurized hydraulic systems using accumulators for pulsation dampening and shock control during operation or corrective maintenance.
- **WHY:** Fitting wear or incorrect installation causes loss of accumulator charge and mechanical failure, eliminating hydraulic dampening so undamped pressure transients severely damage other connected components.
- **PROOF:** fmea_dataset_filled.csv entry #26 (Hydraulic System / Accumulators / Fittings, RPN 18): wear or incorrect installation leads to loss of charge, eliminating system dampening and causing severe damage to other components. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-024` — aerospace_tps_operations (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat prior non-fatal launches with external-tank insulating foam shedding as acceptable safety margin to continue flying without eliminating debris strikes on fragile thermal protection tiles.
- **WHEN:** Reusable orbital launch systems with foam-insulated cryogenic external tanks mounted adjacent to wing thermal protection system (TPS) tiles across multi-flight programs.
- **WHY:** Survival of prior minor or near-catastrophic debris hits reflects statistical luck in strike mass and location rather than structural tolerance; continuing operations without eliminating shedding eventually produces a strike energetic enough to breach the heat shield.
- **PROOF:** Prior Space Shuttle missions experienced external-tank foam shedding causing minor to near-catastrophic damage, normalizing the risk until a foam strike on Space Shuttle Columbia (STS-107) breached left-wing thermal protection tiles and killed all seven astronauts on February 1, 2003. ([source](https://en.wikipedia.org/wiki/Space_Shuttle_Columbia_disaster))
