# Physics & Hard Engineering (`103` walls · `56` code-provable [54.4%] · `47` informal-only · `40` Diamond S3)

> Aerospace, civil, structural, nuclear, thermal & control-system disasters  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (82)

### `PHYS-009` — geotechnical_computational_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT use standalone FEM to model post-failure slope runout, and do NOT use standalone MPM to model slope failure initiation.
- **WHEN:** Simulating full-lifecycle geotechnical slope failures or granular column collapses covering both small-strain initiation and large-deformation runout.
- **WHY:** FEM captures initiation accurately but suffers severe mesh distortion under large deformations during runout, whereas MPM handles indefinite deformations via free-moving material points but suffers boundary-condition limitations and reduced stress-distribution accuracy during initiation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") demonstrates across two granular column failures and two slope failures that neither standalone FEM nor standalone MPM accurately models both initiation and post-failure runout without sequential hybridization. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-010` — geotechnical_computational_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT execute the FEM-to-MPM handoff in a sequential hybrid slope-failure simulation before failure initiation has occurred OR after excessive FEM mesh distortion has already developed.
- **WHEN:** Performing sequential hybrid FEM-to-MPM state transfer for slope failure or granular column collapse modeling.
- **WHY:** Transferring too early pushes the initiation phase into MPM where stress accuracy and boundary conditions degrade; transferring too late carries distorted FEM mesh errors into the MPM runout simulation.
- **PROOF:** arXiv:2407.05185v1 ("Sequential hybrid finite element and material point method to simulate slope failures") establishes from two granular column and two slope failure simulations that the FEM-to-MPM transfer time must fall strictly after the initiation mechanism and before excessive mesh distortion. ([source](http://arxiv.org/abs/2407.05185v1))

### `PHYS-014` — non_hermitian_quantum_numerics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT assume an accurate eigenvalue spectrum guarantees accurate non-Hermitian Hamiltonian time evolution, and do NOT trust numerical diagonalization or evolution of NHSE systems without checking the eigenvector condition number.
- **WHEN:** Numerically diagonalizing or time-evolving non-Hermitian Hamiltonians exhibiting the non-Hermitian skin effect (NHSE), such as Hatano-Nelson or symplectic Hatano-Nelson models, at moderate-to-large system sizes.
- **WHY:** Strong non-normality from the NHSE causes the condition number to scale exponentially with system size; rounding errors corrupt wave functions far earlier than eigenvalues, so wave-function instability breaks Hamiltonian evolution even when the computed spectrum remains accurate.
- **PROOF:** arXiv:2504.07812v3 ("Numerical instability of non-Hermitian Hamiltonian evolutions") compares high-precision calculations on Hatano-Nelson and symplectic Hatano-Nelson models against Kawabata et al. (Phys. Rev. X 13, 021007, 2023), showing exponential condition-number scaling and inaccurate evolution despite a reliable spectrum. ([source](http://arxiv.org/abs/2504.07812v3))

### `PHYS-018` — plasma_em_pic_simulation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT run Electromagnetic Particle-in-Cell (EM-PIC) simulations of relativistically drifting cold plasmas with standard grid Maxwell solvers and unfiltered high-|k| modes.
- **WHEN:** Simulating a cold plasma drifting at relativistic velocities in an EM-PIC code.
- **WHY:** Numerical dispersion in grid Maxwell solvers couples the drifting plasma's beam modes to electromagnetic modes in Fourier space, driving an unphysical instability; a spectral solver with a |k| low-pass filter suppresses this coupling without altering modes of physical interest or lowest-Brillouin-zone EM modes.
- **PROOF:** arXiv:1211.0953v2 ("Numerical instability due to relativistic plasma drift in EM-PIC simulations") derives the numerical dispersion relation and asymptotic growth rate matching 3D EM-PIC simulations, and shows that a spectral solver combined with a |k| low-pass filter eliminates the instability while preserving physical modes. ([source](http://arxiv.org/abs/1211.0953v2))

### `PHYS-023` — wireless_networked_control (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT model wireless broadcast average consensus assuming uncorrelated link outages when predicting convergence speed or jointly optimizing control and network parameters.
- **WHEN:** Finite, fixed relative formations of possibly mobile wireless nodes running average consensus over framed slotted ALOHA broadcast channels subject to path loss, interference, and Nakagami fading.
- **WHY:** Shared interference and fading geometry induce correlated packet outages across broadcast links, altering the L2-joint spectral and numerical radii that govern consensus convergence speed (making convergence faster under positive correlation than uncorrelated models predict) and miscalibrating joint control-network parameter choices.
- **PROOF:** "Analytical Derivation of Outage Correlation in Random Media Access with Application to Average Consensus in Wireless Networks: Extended Paper Version" (arXiv:2007.09120v1) analytically derives outage correlation under Nakagami fading and applies it to L2-joint spectral and numerical radii, demonstrating convergence speed diverges significantly from the uncorrelated-outage model. ([source](http://arxiv.org/abs/2007.09120v1))

### `PHYS-072` — pwr_loca_diagnosis_subcooling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER throttle High-Pressure Injection (HPI) based solely on rising pressurizer water level while reactor coolant subcooling margin is zero or collapsing.
- **WHEN:** Diagnosing a PWR transient involving an unisolated steam-space leak (such as a stuck-open PORV) where pressurizer level climbs while primary pressure drops.
- **WHY:** Steam escaping from the top of the pressurizer depressurizes the primary circuit to saturation, causing water inside the hot core to flash into steam voids. Those expanding voids displace liquid upward into the pressurizer, creating a high pressurizer-level reading even as the reactor core boils dry.
- **PROOF:** NRC NUREG-0578 and NUREG-0737 post-TMI-2 evaluations showing that saturated boiling in the reactor vessel swelled liquid into the pressurizer during an unisolated PORV steam leak, deceiving operators into shutting off ECCS injection. ([source](https://www.nrc.gov/sites/default/files/ramp_files/codes/rascal/documentation/technical-documents/Technical%20Reference/NUREG-1228.pdf))

### `PHYS-074` — reactor_physics_reactivity_insertion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER design control rods with a low-absorption graphite follower separated by a water-filled telescope gap in an over-moderated core.
- **WHEN:** Engineering emergency shutdown (scram) absorber assemblies in graphite-moderated, light-water-cooled reactors where water provides stronger thermal neutron capture than the follower.
- **WHY:** When a rod is fully withdrawn, a column of neutron-absorbing water sits in the bottom of the fuel channel beneath the graphite displacer. Driving the rod downward on a scram command replaces that bottom water column with lower-absorption graphite before the boron-carbide absorber arrives, injecting prompt positive reactivity instead of shutting the core down.
- **PROOF:** IAEA INSAG-7 investigation of the Chernobyl RBMK AZ-5 scram transient, identifying the 4.5-meter graphite displacer and 1.25-meter water-filled gap as the cause of the "positive scram effect" at the bottom of the core. ([source](https://www-pub.iaea.org/MTcd/publications/PDF/Pub913e_web.pdf))

### `PHYS-075` — reactor_physics_void_feedback (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER operate a graphite-moderated, light-water-cooled reactor in a low-absorber core configuration where steam voiding yields a net positive reactivity coefficient.
- **WHEN:** Establishing operating reactivity envelopes, core loading patterns, and low-power test limits in solid-moderated two-phase reactors.
- **WHY:** Because the solid graphite matrix already thermalizes neutrons, boiling water into steam voids removes parasitic neutron absorption without sacrificing moderation. Any local power increase generates more steam, which adds positive reactivity and drives an autocatalytic thermal-neutronic power runaway.
- **PROOF:** IAEA INSAG-7 and EPJ-N thermal-neutronic analyses of the RBMK design, establishing that light water functions primarily as a neutron absorber while graphite moderates, producing a strongly positive void coefficient at low power and high burnup. ([source](https://www.epj-n.org/articles/epjn/full_html/2021/01/epjn200018/epjn200018.html))

### `PHYS-077` — nuclear_criticality_safety (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER introduce enriched fissile solutions into a large non-favorable-geometry vessel surrounded by a water cooling jacket on the assumption that heat removal stabilizes the batch.
- **WHEN:** Designing chemical precipitation, mixing, and cooling hardware for enriched uranium or plutonium process streams.
- **WHY:** A large-diameter tank lowers neutron leakage compared to a slender geometry-safe column, while its water cooling jacket simultaneously acts as an external neutron reflector and heat sink. Instead of boiling dry and self-terminating, the cooled reflected vessel sustains an intermittent chain reaction for hours.
- **PROOF:** NRC and ISIS evaluations of the September 30, 1999 Tokaimura JCO criticality accident, where pouring ~16 kg of ~18.8% U-235 uranyl nitrate (vs. ~2.4 kg safe limit) into a water-jacketed precipitation tank sustained criticality for ~20 hours. ([source](https://www.nrc.gov/docs/ML0037/ML003707067.pdf))

### `PHYS-078` — bwr_thermal_hydraulic_stability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely solely on core-average neutron flux scrams to protect a BWR against thermal-hydraulic instability during natural-circulation transitions.
- **WHEN:** Evaluating BWR stability protection following recirculation pump trips or feedwater heating perturbations without regional Oscillation Power Range Monitors (OPRMs).
- **WHY:** Under low-flow natural circulation and subcooled feedwater perturbations, two-phase pressure-drop delays couple with void reactivity feedback to excite out-of-phase regional density-wave oscillations. Opposite halves of the core surge and drop 180 degrees out of phase, risking local fuel dryout while core-average flux monitors see largely canceling signals.
- **PROOF:** NRC Information Notice 1988-039 and NRC/IAEA analyses of the March 9, 1988 LaSalle Unit 2 event, where a dual-recirculation pump trip and feedwater temperature perturbation triggered large regional density-wave power oscillations, driving deployment of OPRMs. ([source](https://www.nrc.gov/docs/ML0311/ML031150269.pdf))

### `PHYS-081` — pwr_boron_dilution_reactivity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER restart an idle PWR reactor coolant pump after shutdown, boron-dilution, or reflux-condensation transients without verifying loop-seal boron mixing.
- **WHEN:** Managing PWR shutdown cooling, CVCS dilution recovery, or post-LOCA natural circulation where stagnant cold-leg loop seals exist.
- **WHY:** Clean demineralized water from seal injection, makeup, or steam-generator reflux condensation can accumulate as a stratified, unborated plug inside an idle cold-leg loop seal. Restarting a reactor coolant pump drives that coherent unborated slug rapidly into the core before turbulent mixing dilutes it, triggering a sharp prompt reactivity insertion.
- **PROOF:** NRC/IAEA NUREG/CR-5819 ("Probability and Consequences of Rapid Boron Dilution in a PWR"), evaluating unborated slug formation, mixing mechanisms, and core-damage reactivity consequences from historical occurrences. ([source](https://inis.iaea.org/records/sabcc-qse83))

### `PHYS-106` — vbd_cloth_soft_body_dynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume cloth or soft bodies with VBD self-contact enabled obey physical free-fall or high-speed kinematics without checking the solver's per-step reach velocity cap.
- **WHEN:** Simulating dropping, snapping, or high-speed manipulation of cloth or soft solids in Vertex Block Descent (VBD) with self-contact active.
- **WHY:** VBD self-contact limits per-step travel to 0.85*(margin + gap)/step, silently clamping motion (e.g. to 3 m/s, or even lower on fine meshes where 0.75 * median_edge_length binds), while outer control dt values above 1.25 ms leave the internal cloth physics step unchanged.
- **PROOF:** alloy docs/known_gaps/vbd-self-contact-speed-cap.md: a 0.3 m sheet dropped from 1.6 m caps at 3.00 m/s instead of 3.68-3.92 m/s free fall across Scene dt 10/1.25/0.625 ms unless step < 0.85*h/3 m/s or self_contact=False. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/vbd-self-contact-speed-cap.md))

### `PHYS-108` — vbd_rigid_body_integration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER apply significant torques or rely on sustained rolling/spinning kinematics for rigid bodies stepped on stock SolverVBD using first-order quaternion inertial targets.
- **WHEN:** Stepping spinning, rolling, or torque-loaded thin rigid bodies (such as cables or capsules with small axial inertia) on stock SolverVBD rather than exp-map or MuJoCo routes.
- **WHY:** The first-order Cayley-like target normalize(q + dt/2 * omega * q) maps requested rotation x = dt^2*tau/I to 2*atan(x/2) (under-rotating and wrapping light bodies) and bleeds (omega*dt)^2 / 12 of rotational energy every step regardless of contact stiffness or friction.
- **PROOF:** alloy docs/known_gaps/vbd-rigid-first-order-rotation.md: a 12-segment rod twisted only 0.51 and 0.21 of TL/(GJ) at 0.01/0.03 Nm, and rolling down a 20 deg incline lost 15% energy (0.830 expected accel) independently of contact stiffness or damping. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/vbd-rigid-first-order-rotation.md))

### `PHYS-132` — hyperbaric_thermodynamics_and_gas_physiology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER size deep saturation diver bailout reserves or recovery timelines assuming air-equivalent respiratory heat loss or ignoring the ambient-pressure regulator floor in cold heliox.
- **WHEN:** When a saturation diver's umbilical (hot water and heliox supply) is severed or lost at depths around 90 msw (10 bar) in cold seawater (4-5 C).
- **WHY:** Heliox has 4-5x higher thermal capacity and 5-6x higher thermal conductivity than air, so ~70% of body heat is lost warming and humidifying cold inhaled gas inside the lungs—causing silent cooling without shivering that drops core temperature to 27-29 C (unconsciousness), while usable bailout gas degrades ~10 bar above ambient (~20 bar at 90 m).
- **PROOF:** Dreyer et al. (2022, PMC8956028) physiological reconstruction of the 2012 Bibby Topaz 90 msw umbilical severance (33 min stranded): inhaling ~6,000 L of 5 C heliox 86/14 in the first 15 min extracted core heat to 27.2-28.8 C (Stage 2-3 hypothermia), while 2x12 L 300-bar bottles became hard to breathe below ~20 bar. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC8956028/))

### `PHYS-141` — medical_device_software (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER allow radiotherapy treatment-planning polygon parsers to accept multi-loop or bridged shielding-block contours silently without enforcing winding-order invariants.
- **WHEN:** When digitizing multiple shielding blocks within a single radiotherapy field under a TPS limit on discrete block objects.
- **WHY:** Bridging separate blocks into a single polygon whose inner and outer boundary loops share the same winding direction (both clockwise) breaks scatter/attenuation integration, artificially halving calculated central-axis depth dose and doubling irradiation time while rendering an identical, visually normal block diagram.
- **PROOF:** From August 2000 to March 2001 at Instituto Oncológico Nacional (ION) in Panama, physicists bypassed the Multidata RTP/2 v2.11 External Beam 4-block limit by digitizing 4-5 blocks as one two-loop clockwise polygon; IAEA tests (Pub 1114, Aug 2001) proved same-direction double loops halved calculated 10 cm depth dose for 5% transmission blocks and doubled Co-60 treatment times, overdosing 28 patients by up to ~100% with 8 deaths by May 2001 (5 radiation-related). ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1114_scr.pdf))

### `PHYS-144` — embedded_concurrency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER clear a multi-cycle hardware-settling guard flag inside an inner delay subroutine while asynchronous operator-edit tasks mutate shared prescription variables.
- **WHEN:** When an embedded state machine executes multi-second magnet or actuator settling loops concurrently with keyboard/UI edit handlers sharing global mode state.
- **WHY:** Clearing the transition-active flag on the first pass of an inner delay loop (Ptime) blinds subsequent iterations to edits during the remaining settling window; when fast editing finishes before the loop exits, the outer routine sees stale "entry complete" status and fires with mismatched turntable and magnet settings.
- **PROOF:** In the March 21 and April 11, 1986 Tyler, Texas Therac-25 fatal overdoses, the operator typed X-ray mode, cursor-upped to edit to electron mode, and returned to the command line within the 8-second Magnet delay; because Ptime cleared the bending-magnet flag on its first pass, Magnet and Datent missed the edit, set Tphase=3, and fired an unscanned 25 MeV beam (16,500-25,000 rads in <1 s) (Leveson & Turner, IEEE Computer 1993). ([source](https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_3.html))

### `PHYS-145` — embedded_integer_safety (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER encode an active safety-interlock check-required flag as an incrementing integer counter that wraps modulo 2^N back to the zero bypass state.
- **WHEN:** When a polling monitor loop updates a shared interlock-enable byte read by a concurrent housekeeping limit-check task.
- **WHY:** During normal setup pauses, polling loops execute hundreds of cycles; an 8-bit counter overflows from 255 to 0 every 256th cycle, and if the housekeeping check interprets zero as "consistent/skip check," operator confirmation during that 1-in-256 window silently disables the collimator interlock.
- **PROOF:** In the January 17, 1987 Yakima, Washington Therac-25 fatality, Set Up Test incremented the 1-byte Class3 variable each pass while Hkeper/Lmtchk skipped Chkcol whenever Class3==0; when the operator pressed "set" at the exact 256th-cycle rollover, bit 9 of F$mal remained clear and the machine fired an unscanned 25 MeV beam off the stainless-steel field-light mirror (Leveson & Turner, Safeware App. A). ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `PHYS-148` — structural_steel_connections (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER split a continuous multi-tier tension hanger rod into offset upper-to-lower rod segments bearing on an intermediate box beam without doubling the connection design capacity.
- **WHEN:** When a shop-drawing revision replaces a single continuous hanger rod passing through stacked floor beams with staggered upper and lower rods anchored onto the same flange.
- **WHY:** Although each hanger rod still carries identical axial tension, splitting the rod forces the upper box beam's bottom flange and longitudinal weld seam to transfer 100% of the lower tier's dead plus live load in addition to its own tier load, doubling the shear and flange-prying demand at the upper connection.
- **PROOF:** Hyatt Regency Kansas City collapse (July 17, 1981; 113 dead, 186 injured): NBS BSS 143 proved splitting the continuous 1.25-inch ASTM A36 hanger rods into interrupted segments doubled fourth-floor box-beam connection design load to 40.7 kips (21.4 kips actual at collapse), dropping ultimate capacity to 31% of Kansas City Building Code requirements (18.6 kips average vs. 68 kips code-required). ([source](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf))

### `PHYS-151` — reinforced_concrete_flat_plate (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER cast lower-strength floor-slab concrete through a primary tower column joint without confining column ties able to resist lateral pull-out from an attached exterior deck.
- **WHEN:** When an exterior podium, plaza, or pool-deck slab and embedded beams frame directly into the perimeter basement or first-story columns of a multi-story concrete tower.
- **WHY:** When the exterior deck collapses and tears away, embedded slab and beam bars rip concrete out of the unconfined lower-strength joint core, stripping lateral confinement from longitudinal column bars carrying upper-story gravity loads so the bars buckle and initiate vertical collapse.
- **PROOF:** Champlain Towers South collapse (2021): NIST NCST full-scale joint replica tests under 650,000 pounds column load proved that when pool-deck beams A at grid lines K-9.1 and L-9.1 broke away, lower-strength floor concrete and missing column ties in the joint core caused joint crushing, longitudinal column bar buckling, and collapse of the 12-story Middle and East tower sections. ([source](https://www.nist.gov/news-events/news/2026/06/nist-releases-technical-findings-what-caused-2021-partial-collapse))

### `PHYS-152` — post_tensioned_bridge_nodes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER re-tension an inclined post-tensioned truss diagonal to close widening cracks at its deck node when the tendon axis drives shear parallel to the failed cold joint.
- **WHEN:** When progressive diagonal or horizontal cracking appears at a concrete truss-to-deck nodal cold joint after falsework removal or pier placement.
- **WHY:** Because of the shallow diagonal inclination, axial post-tensioning resolves into a horizontal shear driving force larger than the normal vertical clamping force across the interface, accelerating cold-joint slip along the cracked plane into sudden blowout.
- **PROOF:** FIU Pedestrian Bridge collapse, Miami FL (March 15, 2018; 6 dead, 10 injured): NTSB HAR-19/02 Section 2.4.4 determined that re-tensioning PT rods in diagonal member 11 on March 15 imposed a detrimental horizontal driving force ~1.6x the beneficial vertical clamping force across node 11/12, triggering shear-friction blowout of the 174-foot span onto SW 8th Street. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1902.pdf))

### `PHYS-153` — post_tensioned_bridge_nodes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER include transient live loads or apply maximum Strength I load factors when computing permanent net compressive clamping force Pc in AASHTO LRFD interface shear resistance.
- **WHEN:** When sizing interface shear reinforcement Avf across concrete cold joints at truss nodes, composite girders, or precast-to-cast-in-place deck joints under AASHTO LRFD Article 5.8.4.1.
- **WHY:** Amplifying non-permanent clamping forces fabricates phantom frictional shear resistance that vanishes during unloaded or construction states, severely under-sizing vertical dowel reinforcement across the cold joint.
- **PROOF:** FIU Pedestrian Bridge collapse (2018): NTSB HAR-19/02 found FIGG Bridge Engineers violated AASHTO LRFD Article 5.8.4.1 by including pedestrian live load and maximum Strength I load factors in Pc, providing only eight #7 rebars (4.8 in^2) at node 11/12 where FHWA post-collapse checks showed an additional 13 in^2 of interface shear steel was required. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1902.pdf))

### `PHYS-155` — tall_building_wind_bracing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER credit an active or power-dependent tuned mass damper to rescue under-strength lateral connections, nor assume static face-wind code tables bound vortex-shedding across-wind moments.
- **WHEN:** When designing tall, slender, or asymmetrically supported towers using simplified static pressure tables or base-only wind-tunnel balance forces without high-frequency surface pressure data.
- **WHY:** Grid power outages during severe hurricanes disable powered damping mechanisms at peak wind demand, while static face-wind tables miss across-wind vortex-shedding dynamic moments that Database-Assisted Design proved can exceed along-wind overturning moments.
- **PROOF:** Citicorp Center crisis (1978) & NIST DAD reanalysis (2019): Crediting Citicorp's powered tuned mass damper only raised collapse threshold from a 16-year to a 55-year storm (and failed if power went out during Hurricane Ella); NIST's 2019 DAD study (500 pressure sensors at 1,000 Hz) proved 1970 NYC static face-wind tables (20–35 psf) missed dominant across-wind vortex-shedding overturning moments. ([source](https://www.nist.gov/blogs/taking-measure/blown-away-revisiting-famous-engineering-case))

### `PHYS-129` — composite_pressure_vessel_manufacturing (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER grind down outer plies or machine off excess radial thickness on a thick-walled carbon-fiber pressure hull to force-fit it into rigid titanium end-ring C-channels.
- **WHEN:** When fabricating multi-layer autoclave-cured carbon-fiber composite pressure cylinders that exceed nominal design wall thickness due to interlaminar porosity.
- **WHY:** Localized interlaminar porosity inflates cured layer thickness beyond design tolerances; grinding outer fibers flush severs load-bearing hoop plies at wrinkle sites while residual adhesive voids act as pre-existing disbondment nuclei that cleave a thick shell into thinner, buckling-prone sub-laminates under external hydrostatic compression.
- **PROOF:** NTSB MIR-25-36 (2025) on the June 18, 2023 OceanGate Titan implosion at 3,363 m: v2 cylinder ends measured 5.166-5.175 in (vs 5.0 in titanium C-channel width) due to ~2.7% porosity, outer wrinkles were ground flush, and adhesive voids up to 0.6 in seeded layer 1/2 and 3/4 delaminations. ([source](https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx))

### `PHYS-131` — composite_pressure_vessel_diagnostics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT evaluate pressure-vessel strain gage health by plotting strain side-by-side against time rather than directly against hydrostatic depth across sequential dives.
- **WHEN:** When post-processing pressure-hull strain telemetry after an audible acoustic event or suspect dive on a laminated submersible.
- **WHY:** An end-intersecting interlaminar delamination causes the separated inner and outer composite layers to deflect differently at low external pressure (<500 m) before closing together into near-linear behavior at deep pressure; time-series plots obscure this shallow-depth hysteresis, hiding active hull delamination across subsequent dives.
- **PROOF:** NTSB MIR-25-36 (2025) re-plotted OceanGate Titan strain vs depth after Dive 80's "loud bang" (July 15, 2022) and uncovered non-linear hoop-strain curves below 500 m on Dives 81, 82, and 83—invisible in OceanGate's strain-vs-time plots—preceding Dive 88's implosion. ([source](https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx))

### `PHYS-079` — containment_sump_debris_transport (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER qualify post-LOCA containment sump strainers using clean-water head-loss correlations or neglect fiber-particulate-chemical precipitate synergy.
- **WHEN:** Designing and testing PWR emergency core cooling containment recirculation sumps under NRC GSI-191 and GL 2004-02.
- **WHY:** LOCA jet forces shred fibrous insulation and coatings into a compressible mat on strainer screens that acts as a depth filter for fine particulates and chemical precipitates. Even a thin fiber bed traps fines and creates an exponential pressure-drop spike that flash-boils suction water and strips safety pumps of NPSH.
- **PROOF:** NRC GSI-191 and Generic Letter 2004-02 evaluations demonstrating that post-LOCA insulation, coatings, and latent debris accumulate on PWR sump strainers and starve ECCS pumps of Net Positive Suction Head (NPSH). ([source](https://www.nrc.gov/sr0933/section-3-new-generic-issues/issue-191-assessment-debris-accumulation-pwr-sump-performance))

### `PHYS-089` — post_tensioned_tendons (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume void-free low-bleed thixotropic grouting prevents post-tensioned tendon strand corrosion
- **WHEN:** Specifying, grouting, and inspecting bonded post-tensioned concrete bridge tendons
- **WHY:** Thixotropic grouts subjected to over-watering or mixing segregation separate inside completely filled ducts into soft, high-moisture chalky paste with depleted pH, breaking down the passive iron-oxide film on steel strands without any air-void pocket.
- **PROOF:** FHWA/state-DOT forensic studies (Ringling Causeway & Niles Channel bridges): even without air voids, segregated prepackaged low-bleed grouts formed wet-plastic/chalky zones (50%–70% moisture) that drove active strand corrosion >0.1 µA/cm² and tendon snapping. ([source](https://www.intrans.iastate.edu/wp-content/uploads/sites/11/2018/08/LAU_ISU022616.pdf))

### `PHYS-093` — hyperbaric_decompression_physics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model multi-atmosphere explosive decompression across a chamber aperture solely as barotrauma while ignoring intravascular lipoprotein precipitation
- **WHEN:** Evaluating hyperbaric vessel failure modes, chamber blowdown valves, or emergency decompression lethality thresholds at multi-bar pressures
- **WHY:** Extreme pressure drops below vapor-gas equilibrium trigger rapid phase ebullition in vivo that denatures blood-borne lipid complexes and ruptures vessels violently rather than causing simple nitrogen bubble formation.
- **PROOF:** Forensic pathology analysis (Giertsen et al.) of the 1983 Byford Dolphin 9-to-1 atm decompression through a ~24-inch (60 cm) crescent trunk gap documented instantaneous blood boiling that denatured plasma lipoproteins, dropping massive intravascular fat emboli alongside Boyle's-law gas expansion. ([source](https://dn720006.ca.archive.org/0/items/byford-dolphin/Byford%20Dolphin_text.pdf))

### `PHYS-094` — isobaric_counterdiffusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute abrupt unbuffered switches between nitrogen-rich and helium-rich breathing gases even while holding ambient saturation pressure constant
- **WHEN:** Planning mixed-gas switches in saturation habitats, deep trimix decompression stops, or chamber atmospheres without changing depth
- **WHY:** Counter-current inert gas transport across inner-ear labyrinth membranes or lipid tissues causes transient local partial-pressure sum to exceed ambient pressure, nucleating debilitating gas bubbles at constant depth.
- **PROOF:** NOAA diving standards and UHMS/USN documentation establish that helium diffuses ~2.5-2.65x faster than nitrogen while nitrogen is far more lipid-soluble; unbuffered switches spike tissue supersaturation via isobaric counterdiffusion, causing vestibular DCS unless bounded by NOAA's Rule of Fifths. ([source](https://www.omao.noaa.gov/sites/default/files/2025-06/2025%20NDSSM%20NOAA%20Diving%20Standards%20and%20Safety%20Manual%20.pdf))

### `PHYS-123` — encased_tendon_corrosion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER encase primary high-strength steel stay cables inside mildly prestressed concrete shells exposed to cyclic traffic and marine chloride aerosols
- **WHEN:** Designing or inspecting long-span cable-stayed bridges in coastal or de-icing salt environments where tendon durability depends on barrier encapsulation
- **WHY:** Low initial prestress cannot prevent tensile micro-cracking under live traffic and creep; cracks admit moisture and chlorides while the concrete shell traps corrosive electrolytes against high-strength steel and blinds visual and NDT inspection.
- **PROOF:** Forensic reports on Genoa's Polcevera Viaduct / Morandi Bridge (August 14, 2018): Pier 9 stay cables encased in concrete shells with ~10 MPa initial compression micro-cracked under traffic and creep, trapping marine chlorides and reducing strand tensile strength from ~1800 MPa to ~1100 MPa before a 210 m span collapsed. ([source](https://www.movesolutions.it/post/the-morandi-bridge-collapse-and-what-it-changed))

### `PHYS-128` — embankment_hydraulic_fracturing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER backfill deep, steep-sided key trenches in jointed rock abutments with erodible compacted silt lacking downstream protective filters
- **WHEN:** Engineering earthfill dam cutoff trenches and core materials across fractured volcanic or karstic abutment rock during initial reservoir impoundment
- **WHY:** Differential settlement against steep rock trench walls induces soil arching that drops lateral confining stress inside the core; pressurized water entering unsealed rock joints hydraulically splits the silt core and carves a runaway piping tunnel.
- **PROOF:** Independent Panel to Review Cause of Teton Dam Failure (June 5, 1976): steep key trenches in jointed rhyolite caused soil arching that lowered minor principal stress in the windblown loess silt core below filling reservoir pressure, triggering hydraulic fracturing, piping, and total dam breach. ([source](https://www.usbr.gov/pn/snakeriver/dams/uppersnake/teton/1976failure.pdf))

### `PHYS-135` — nuclear_criticality (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer fissile solutions by volume into an unpoisoned batch vessel surrounded by a water cooling jacket when bypassing a geometry-safe buffer column.
- **WHEN:** When processing enriched uranium (>5% 235U) or plutonium solutions in batch conversion tanks equipped with water cooling jackets.
- **WHY:** Wide batch vessels lack favorable surface-to-volume neutron leakage, and a surrounding water cooling jacket acts as an active neutron reflector that moderates and returns escaping fast neutrons into the fissile solution, sustaining a chain reaction for hours even after pouring stops.
- **PROOF:** In the September 30, 1999 Tokaimura JCO criticality accident (18.8% 235U uranyl nitrate, 2.4 kg U licensed mass limit), workers dissolved U3O8 in stainless-steel buckets and poured ~40 L (~16 kg U) directly into a 450 mm x 610 mm precipitation tank; its external water cooling jacket acted as a neutron reflector, sustaining 5x10^17 to 5x10^18 fissions over ~20 hours until workers drained the cooling water with argon gas and fed 17 L of 25 g/L boron solution (IAEA-TOAC, Nov 1999). ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/TOAC_web.pdf))

### `PHYS-138` — nuclear_materials_corrosion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume primary coolant leaking onto a >500 deg F carbon-steel reactor vessel head flashes cleanly to benign dry boron crystals without liquid-phase corrosion.
- **WHEN:** When evaluating Primary Water Stress Corrosion Cracking (PWSCC) leakage through Alloy 600 CRDM penetrations on low-alloy carbon-steel PWR heads.
- **WHY:** Despite bulk head temperatures above 500 deg F, porous crystalline boron deposits and thermal gradients sustain an aerated liquid/slurry boric-acid boundary layer that wastes carbon steel at rates approaching ~4 inches/year while the opaque crust hides the cavity underneath.
- **PROOF:** At the 873 MWe Babcock & Wilcox Davis-Besse PWR (March 2002), PWSCC in Alloy 600 CRDM nozzles leaked borated primary coolant onto the carbon-steel RPV head; industry assessments had assumed >500 deg F steam flashing left harmless dry boron crystals (versus ~4 in/yr liquid wastage), yet localized wet/dry boric-acid corrosion carved a cavity down to the thin stainless-steel cladding, causing a 2-year shutdown and $600M in repairs/lost revenue (MIT 22.091 Lec 21, 2008). ([source](https://ocw.mit.edu/courses/22-091-nuclear-reactor-safety-spring-2008/11aa2b738227449b41cb659620d7da1b_MIT22_091S08_lec21.pdf))

### `PHYS-142` — radioactive_source_engineering (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER encapsulate multi-terabecquerel teletherapy or irradiator sources as water-soluble cesium chloride (CsCl) salt powder when an insoluble ceramic or metallic matrix is viable.
- **WHEN:** When specifying or licensing high-activity (>1 TBq) Category 1 or 2 sealed gamma sources for teletherapy, irradiators, or gauges.
- **WHY:** Once the thin 1 mm stainless-steel beam window is breached, compacted CsCl salt crumbles into hygroscopic powder that dissolves in sweat and rainwater, converting a localized 4.56 Gy/h external gamma point source into a dispersible airborne, dermal, and ingestion contamination catastrophe.
- **PROOF:** In September 1987 in Goiânia, Brazil, scavengers breached an abandoned Cesapan F-3000 teletherapy head containing 50.9 TBq (1,375 Ci; 93 g) of compacted soluble CsCl salt inside an international capsule with a 1 mm window; crumbling blue-glowing fragments contaminated 7 urban sites (up to 2 Sv/h at 1 m), caused internal intakes up to 1.0 GBq (6-year-old L.F.2), required monitoring 112,000 residents (249 contaminated), and killed 4 people (IAEA STI/PUB/815, 1988). ([source](https://www-pub.iaea.org/mtcd/publications/pdf/pub815_web.pdf))

### `PHYS-147` — legacy_software_reuse (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat years of injury-free operation of legacy control software on a hardware-interlocked machine as proof that reused code is race-free on a software-only platform.
- **WHEN:** When porting field-proven control software or UI state machines from a hardware-interlocked predecessor onto a stripped-down computer-controlled successor.
- **WHY:** Independent hardware interlocks silently catch and neutralize lethal software race conditions in the legacy system—converting catastrophic failures into harmless nuisance trips—so removing hardware safeguards during modernization exposes latent software bugs directly to physical energy paths.
- **PROOF:** Leveson & Turner (Safeware App. A) documented that Therac-20 reused software routines containing the same latent editing/race bugs found in Therac-25, yet Therac-20's independent mechanical and electrical hardware interlocks blew fuses and blocked unsafe beams harmlessly—masking the software defects across clinical use until Therac-25 removed those hardware interlocks. ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `PHYS-103` — capacitor_dielectric_absorption (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER remove a temporary short-circuiting strap from a high-voltage capacitor bank after reading 0 V and treat the terminals as permanently de-energized without leaving a physical shorting bar clamped
- **WHEN:** discharging, storing, shipping, or servicing high-voltage filter and pulsed-power capacitor banks
- **WHY:** Slow molecular dipole relaxation (dielectric absorption/"soakage") causes open-circuited capacitor voltage to rebound minutes or hours after an initial 0 V multimeter reading, regenerating lethal shock energy across unshorted terminals.
- **PROOF:** DOE/OSTI Electrical Safety Criteria for R&D Activities warning that brief short-circuiting leaves absorbed dielectric polarization undissipated, allowing capacitor terminals to re-establish up to 10-15% of their original high voltage once the short is removed. ([source](https://www.osti.gov/servlets/purl/5582399))

### `PHYS-139` — condition_monitoring (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss accelerated containment filter fouling or brown iron-oxide stains in boron deposits simply because total coolant leak rate meets technical specifications.
- **WHEN:** When containment air coolers foul monthly or radiation-monitor filters clog every few days with brown-stained boron deposits.
- **WHY:** Plant-wide volumetric RCS leak-rate limits cannot distinguish benign valve packing weepage from a tiny, chronic pressure-boundary leak concentrating corrosive acid on carbon steel; brown iron-oxide staining in airborne boron crystals is a direct chemical signature of active structural steel wastage.
- **PROOF:** Between 1998 and 2002 at Davis-Besse, containment air coolers clogged with boron crystals (requiring monthly instead of annual cleaning) and containment radiation monitor filters clogged every 2-3 days with brown iron-oxide stains and boron crystals, while total RCS leakage rose 10x yet stayed within technical specification limits—masking active RPV head dissolution until March 2002 (MIT 22.091 Lec 21, 2008). ([source](https://ocw.mit.edu/courses/22-091-nuclear-reactor-safety-spring-2008/11aa2b738227449b41cb659620d7da1b_MIT22_091S08_lec21.pdf))

### `PHYS-011` — geotechnical_seepage_soil_mechanics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT permit an excessive hydraulic gradient (too high a pressure difference across too short a seepage flow path) through or beneath a granular-soil dam embankment or foundation.
- **WHEN:** When a water-retaining dam creates a steep reservoir-to-tailwater pressure differential across a short flow path through granular soil.
- **WHY:** Per Darcy's Law, a high hydraulic gradient accelerates seepage water between soil grains; pore water pushes particles apart against gravity, destroying the inter-particle friction that provides granular soil its shear strength and triggering quicksand-like structural failure.
- **PROOF:** In Practical Engineering's 'How Quicksand Causes Dam Failures', Grady uses a clear acrylic dam cross-section model to show that raising the hydraulic gradient under Darcy's Law forces high-rate seepage between soil particles, stripping away inter-particle friction and soil shear strength. ([source](https://www.youtube.com/watch?v=eImtYyuQCZ8))

### `PHYS-012` — hydraulic_transients_pump_controls (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT allow pipeline pumps to stop abruptly without rotational inertia (such as flywheels) or controlled spin-down rates in large liquid pipelines.
- **WHEN:** When designing and specifying operational controls for pumped large-scale water pipelines susceptible to power loss or rapid shutdown.
- **WHY:** Instantaneous pump stoppage collapses the deceleration window for the entire fluid column, generating steep water-hammer pressure surges rather than gradual momentum dissipation.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady identifies adding flywheels to pumps so they spin down slowly—increasing the time over which momentum changes—alongside operational limits on valve opening/closing speeds as standard engineering controls against pipeline rupture. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-017` — pipeline_sizing_flow_velocity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT undersize pipeline diameters solely to save upfront pipe cost when conveying large volumetric flow rates in valved or pumped systems.
- **WHEN:** During hydraulic design of pressurized water pipelines that will experience valve closures or pump shutoffs.
- **WHY:** Reducing pipe diameter for a fixed flow rate forces higher fluid velocity, increasing the momentum change upon sudden flow stoppage and amplifying destructive hydraulic transient pressure spikes.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady shows on a fixed-diameter 30 m PVC test rig that higher flow velocities produce proportionally larger pressure spikes upon valve closure, noting that smaller, cheaper pipes raise flow velocity and worsen water hammer. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-022` — wave_celerity_surge_suppression (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do NOT build rigid, high-wave-celerity confined piping networks without elastic surge-attenuation elements (such as air-bladder anti-surge devices, spring-loaded relief valves, or free-surface water towers).
- **WHEN:** When designing rigid-material or buried-ground water pipelines where high wave celerity prevents natural pipe-wall flex from absorbing pressure transients.
- **WHY:** In a rigid confined system, high wave celerity allows hydraulic pressure waves to propagate rapidly and reflect back and forth with minimal attenuation until cumulative pressure spikes break valves, joints, or pipe walls.
- **PROOF:** In Practical Engineering's 'What is Water Hammer?', Grady demonstrates on his 30 m rig that adding an air-bladder anti-surge device absorbs shock energy and reduces peak pressure, and cites spring-loaded relief valves and urban water towers (allowing a free surface to move) as necessary to attenuate waves in rigid buried pipe networks. ([source](https://www.youtube.com/watch?v=xoLmVFAFjn4))

### `PHYS-076` — reactor_kinetics_xenon_transients (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER sustain low-power operation through a deep Xenon-135 poisoning transient by withdrawing manual control rods beyond minimum operational reactivity margin limits.
- **WHEN:** Recovering a thermal reactor after an abrupt power reduction when fission-product Xe-135 builds up and suppresses core reactivity.
- **WHY:** Pulling nearly all control rods to override Xe-135 eliminates shutdown reactivity margin, skews axial flux toward less-poisoned core regions, and places followers/absorbers in delayed-insertion positions. Once power rises and Xe-135 burns out, massive excess reactivity is unleashed in an unstable core.
- **PROOF:** IAEA INSAG-7 and World Nuclear analyses of Chernobyl Unit 4, detailing how operators compensated for Xe-135 accumulation after an unexpected power drop by pulling nearly all manual control rods completely out of the active core zone. ([source](https://world-nuclear.org/information-library/appendices/chernobyl-accident-appendix-1-sequence-of-events))

### `PHYS-080` — rpv_fracture_mechanics_pts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER inject cold ECCS water into a stagnant or low-flow PWR cold leg at high primary pressure without modeling buoyant thermal-plume stratification on irradiated vessel welds.
- **WHEN:** Analyzing PWR small-break LOCAs, steamline breaks, or stuck-open relief transients for Pressurized Thermal Shock (PTS) vessel integrity.
- **WHY:** Dense cold safety-injection water does not mix uniformly into stagnant hot coolant; it streams along the bottom of the cold leg and downcomer wall as an unmixed cold plume. Severe thermal contraction tensile stresses coincide with full primary pressure on neutron-embrittled beltline welds, risking brittle cleavage fracture of the vessel wall.
- **PROOF:** NRC NUREG-1809 ("Thermal-Hydraulic Evaluation of Pressurized Thermal Shock") and IAEA PTS analyses modeling cold-water injection plumes, asymmetric wall cooling, and brittle fracture risk in irradiated RPV materials. ([source](https://www.nrc.gov/docs/ML0503/ML050390012.pdf))

### `PHYS-082` — two_phase_water_hammer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER admit subcooled water into horizontal steam-filled piping or allow steam pockets to trap liquid slugs in feedwater and safety headers.
- **WHEN:** Designing and operating PWR steam-generator feedwater rings, auxiliary feedwater headers, and ECCS/RHR steam-water interfaces under NUREG-0927.
- **WHY:** Direct-contact condensation between stratified steam and cold water isolates a steam bubble between liquid plugs; rapid interfacial condensation collapses the bubble near-instantaneously, slamming water columns together at acoustic velocities. Resulting impulse pressures vastly exceed steady-state design ratings, fracturing valves, pipes, and structural restraints.
- **PROOF:** NRC NUREG-0927 ("Evaluation of Water Hammer Occurrence in Nuclear Power Plants"), documenting historical LERs where steam-condensation void collapse generated destructive dynamic loads in feedwater and ECCS piping. ([source](https://www.nrc.gov/docs/ml0710/ml071030267.pdf))

### `PHYS-083` — spillway_hydraulics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER allow protruding downstream joint offsets or unsealed cracks in high-velocity concrete spillway chutes
- **WHEN:** Designing, inspecting, or maintaining steep concrete spillway chutes subject to high-velocity open-channel discharge
- **WHY:** High-velocity water impacting a slight upward downstream slab offset or open joint converts kinetic energy directly into stagnation pressure, acting as a hydraulic ram that drives pressurized water under the slab rather than letting it pass over the surface.
- **PROOF:** Independent Forensic Team (IFT) Report on the Jan 2017 Oroville Dam spillway incident (Jan 5, 2018): open offsets and cracks converted high-velocity chute flow into hydrodynamic stagnation pressure, forcefully injecting water underneath the concrete chute slabs. ([source](https://www.usbr.gov/tsc/techreferences/hydraulics_lab/pubs/DSO/DSO-2021-08.pdf))

### `PHYS-084` — spillway_hydraulics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT size spillway chute underdrains solely for groundwater seepage without stagnation-injection capacity
- **WHEN:** Engineering sub-slab drainage networks and uplift anchors beneath concrete chute spillways
- **WHY:** When surface joints inject stagnation-pressurized spillway water faster than sub-slab drains can evacuate (or when drain clogging occurs), the underdrain network itself pressurizes to near-stagnation head and lifts slabs off their anchors.
- **PROOF:** Oroville Dam IFT Report (Jan 5, 2018): water injected through top-surface cracks overwhelmed sub-slab drain pipe capacity and encountered localized clogging, causing underdrain stagnation pressure buildup that exceeded slab dead weight and steel dowel/anchor capacity. ([source](https://www.friendsoftheriver.org/wp-content/uploads/2018/02/Independent-Forensic-Team-Report-Final-01-05-18.pdf))

### `PHYS-085` — truss_bridge_connections (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit truss gusset plates from bridge load-rating calculations or dead-load rehabilitation reviews
- **WHEN:** Performing load ratings, deck-overlay rehabilitations, or construction staging approvals on steel truss bridges
- **WHY:** Assuming gusset plates automatically exceed primary truss-member capacity leaves design-undersized connection plates unrated while cumulative dead-load modifications and localized construction staging silently consume all remaining buckling/yield margin.
- **PROOF:** NTSB Highway Accident Report NTSB/HAR-08/03 (I-35W Bridge, Aug 1, 2007): U10 gusset plates were designed at only 50% of required thickness; excluding gusset plates from load ratings hid the deficit as deck overlays, concrete barriers, and staged construction loads pushed U10 to collapse. ([source](https://www.ntsb.gov/investigations/Pages/HWY07MH024.aspx))

### `PHYS-107` — vbd_collision_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on default fixed per-element VBD self-contact buffers in dense multi-layer cloth folds or large-reach scenes without monitoring collision-count overflow.
- **WHEN:** Simulating layered cloth, tight folds, or deformable contact pairs using Newton VBD fixed particle_vertex_contact_buffer_size (32) and particle_edge_contact_buffer_size (64) allocations.
- **WHY:** Fixed per-vertex and per-edge contact buffers count all candidate pairs but silently drop every pair past capacity; dropped pairs are never resolved, allowing surfaces to pass straight through each other while basic check() calls can still report ok.
- **PROOF:** alloy docs/known_gaps/vbd-self-contact-buffer-overflow.md: with 7.35 mm reach on a skin/fat pad, 1,890 vertices (up to 85/32) and 4,527 edges (up to 151/64) overflowed fixed buffers, letting skin penetrate 1.02 mm into fat. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/vbd-self-contact-buffer-overflow.md))

### `PHYS-110` — multiphase_sph_mpm_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume SPH liquids and MPM granular powders or pastes wet, percolate, dissolve, or experience capillary adhesion and Terzaghi effective stress relief in coupled multi-material scenes.
- **WHEN:** Co-simulating liquids (SPH) alongside powders, batters, or pastes (MPM) in mixing, pouring, or cooking tasks.
- **WHY:** The SPH-MPM coupler models the paste strictly as an impermeable moving surface wall with wall viscosity off by default; fluid never enters inter-particle pores, carries full hydrostatic pressure against dry grains, and exerts pressure without skin drag.
- **PROOF:** alloy docs/known_gaps/sph-mpm-mixing.md: Archimedes buoyancy and hydrostatic column weight hold within 0.65-5%, yet flour in milk behaves as dry impervious grains with zero wetting, contact angle, or default wall skin friction. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/sph-mpm-mixing.md))

### `PHYS-111` — soft_body_impact_dissipation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on contact-record damping or material-card restitution to control the bounce of rigid bodies impacting VBD tetrahedral soft solids.
- **WHEN:** Dropping rigid objects or tools onto VBD tetrahedral foam, silicone, or tissue pads where rebound height affects grasp or placement dynamics.
- **WHY:** VBD tetrahedral elasticity lacks bulk volumetric material damping, so impact strain energy is stored elastically and returned almost intact as rebound; contact-record damping only acts across a thin surface layer and leaves restitution unchanged across 0.2x-3x scaling.
- **PROOF:** alloy docs/known_gaps/soft-solid-bounce.md: dropping a 0.515 kg wood platen 1 mm onto a silicone pad (card restitution 0.2) rebounded at e = 0.89 (x1 damping), 0.88 (x0.2), and 0.88 (x3). ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/soft-solid-bounce.md))

### `PHYS-112` — vertex_contact_discretization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER place a tetrahedral soft solid flush at z=0 on a support or rest rigid objects smaller than the mesh vertex spacing onto coarse soft-solid meshes without lifting by one particle radius.
- **WHEN:** Initializing or dropping small rigid objects onto coarse VBD soft solids whose contact geometry uses one sphere per surface vertex (r = 1/5 shortest edge).
- **WHY:** A flush pad starts with its bottom vertex spheres embedded one radius r into the ground, causing violent initial ejection, while small rigid objects fall between adjacent surface vertices and concentrate their entire weight onto one vertex sphere until penetration exceeds health's r limit.
- **PROOF:** alloy docs/known_gaps/soft-small-body-rests-on-one-particle.md (ab_drop4 probe): a flush silicone pad launched 3.6 cm upward within 0.09 s, and an 80 g 27 mm steel ball sank 3.36 mm into a single 2.5 mm radius vertex particle, triggering PEN_FAIL. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/soft-small-body-rests-on-one-particle.md))

### `PHYS-114` — thin_rod_torsional_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on either rigid-chain rods or backward-Euler Cosserat VBD rods to capture real high-frequency torsional ringing dynamics in thin cables.
- **WHEN:** Simulating dynamic snap-back, whipping, or release of twisted thin wires and cables where transient torsional frequency matters rather than just static T*L/(G*J) equilibrium.
- **WHY:** Rigid-chain twist DOFs require huge stability armatures (~2,000x the link's physical axial inertia) that artificially inflate torsional inertia, whereas backward Euler integration in VBD Cosserat rods introduces heavy numerical damping across production step sizes.
- **PROOF:** alloy docs/known_gaps/rod-twist-dynamics.md: a 2 mm radius rod twisted 0.5 rad (486 Hz first mode) rang 2.58x too slowly on chain even at 25 us steps due to 1,923x stability armature, while VBD backward Euler damped the mode out in ~2 steps at 1.25 ms. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-twist-dynamics.md))

### `PHYS-116` — elastoplastic_rod_mechanics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER load an elastic-perfectly-plastic J2 wire close to its fully plastic moment M_p under explicit rest-shape updates and expect rapid convergence or sub-percent curvature accuracy.
- **WHEN:** Simulating bending or forming of yielding metal wires above ~0.9*M_p using explicit per-step rest-shape updates with low or zero strain hardening.
- **WHY:** Explicit rest updates contract by (1 - k_t / k), so as tangent stiffness k_t -> 0 near M_p settling stalls asymptotically, and the flat moment-curvature slope (dM/dkappa -> 0) magnifies tiny 0.35% fibre-section moment errors into multi-percent curvature errors.
- **PROOF:** alloy docs/known_gaps/rod-plastic-near-full-yield.md (test_rod_plastic.py rig): at 1.65*M_y (0.97*M_p), a copper-like wire had -17% curvature error after 0.4 s hold and still +1.9% (+3.2% residual) after 1.6 s, despite 0.35% moment fidelity. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-plastic-near-full-yield.md))

### `PHYS-117` — cross_solver_collision_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER drop thin elastic rods or wires onto coarse tetrahedral soft bodies without verifying that wire diameter plus twice vertex sphere radius exceeds the soft mesh surface spacing.
- **WHEN:** Simulating sutures, wires, or thin cables resting on or pressed into coarse vertex-contact soft solids (soft_vbd).
- **WHY:** Because soft solids collide strictly via spherical particles centered at surface mesh vertices with no triangle-face collision primitive, any rod thinner than the inter-sphere gap slips right through undetected without triggering penetration warnings.
- **PROOF:** alloy docs/known_gaps/rod-on-soft-body-falls-through.md: a 1.5 mm radius copper wire dropped onto a silicone pad (12.5 mm vertex spacing, 2.5 mm vertex radius) left a 4.5 mm collision-free gap and fell straight through to the floor at 0.15 s with sim.check()['ok'] == True. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-on-soft-body-falls-through.md))

### `PHYS-120` — flat_slab_punching_shear (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT treat localized flat-slab punching-shear distress as isolated when no alternate load paths exist between columns and an adjacent tower
- **WHEN:** Inspecting reinforced concrete flat-plate slabs or plaza decks exhibiting localized slab-column cracking or corrosion-driven spalling near primary building frames
- **WHY:** Once a single punching-shear joint loses capacity, its gravity load redistributes silently onto adjacent marginal connections over days or weeks; when the deck detaches, tearing forces across structural ties can trigger instantaneous progressive collapse of the connected tower.
- **PROOF:** NIST NCST investigation of Champlain Towers South (June 24, 2021): pool-deck slab-column connection K-13.1 failed in punching shear ~3 weeks prior (early June 2021) and L-13.1 ~1 week prior, shedding dead load onto understrength neighboring joints until the deck dropped and triggered progressive tower collapse. ([source](https://www.nist.gov/news-events/news/2026/06/nist-releases-technical-findings-what-caused-2021-partial-collapse))

### `PHYS-121` — rehabilitation_dead_load (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER install heavy waterproofing overlays, sand setting beds, pavers, or enlarged planters atop aging flat slabs without recalculating punching-shear margins
- **WHEN:** Authoring waterproofing, drainage, or hardscape rehabilitation specifications on elevated concrete parking or pool decks suffering water intrusion
- **WHY:** Remedial assemblies designed to arrest reinforcement corrosion add substantial sustained dead load directly to vulnerable slab-column perimeters, shrinking punching-shear safety factors below unity faster than corrosion repair restores capacity.
- **PROOF:** NIST NCST investigation of Champlain Towers South (built 1981, collapsed June 24, 2021): a 15-year pool-deck rehabilitation added a waterproofing membrane, sand setting bed, and pavers atop the original sloping topping alongside heavier north-side planters on already understrength slab-column joints. ([source](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24))

### `PHYS-124` — structural_redundancy_topology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT design balanced cable-stayed viaduct frames where rupture of a single primary stay cable destroys static equilibrium without alternate load paths
- **WHEN:** Selecting stay-cable spacing and pylon load-transfer topology for long-span bridges carrying heavy commercial truck traffic
- **WHY:** Replacing multi-stay parallel fan cables with sparse primary stays eliminates cable-loss redundancy and creates very high-cycle corrosion-fatigue failure modes where losing one member triggers progressive collapse of the entire balanced frame.
- **PROOF:** Polcevera Viaduct / Morandi Bridge forensic analysis (August 14, 2018): each A-frame pylon carried its deck on only four rigid concrete-encased stays (two per side); corrosion-fatigue failure of the single south stay on Pier 9 immediately collapsed global equilibrium across a 210-meter section. ([source](https://ascelibrary.org/doi/10.1061/%28ASCE%29BE.1943-5592.0001807))

### `PHYS-127` — spillway_stagnation_uplift (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER construct thin spillway concrete chute slabs directly over embedded underdrains where unsealed joints can admit high-velocity stagnation uplift pressure
- **WHEN:** Designing or inspecting high-velocity concrete dam spillway chutes overlying erodible rock foundations and sub-slab drainage systems
- **WHY:** High-velocity flow entering open joints converts kinetic energy into intense sub-slab stagnation pressure; thinned concrete sections over drain pipes act as weak diaphragms, blowing upward well below design flood discharge and exposing bedrock to rapid scour.
- **PROOF:** Independent Forensic Team (IFT) report on Oroville Dam spillway (February 7, 2017): at ~52,500 cfs (far below ~300,000 cfs design), high-velocity water injected into joints/cracks generated stagnation uplift that blew out slabs thinned to 7 inches or less over underdrains, prompting 188,000 evacuations. ([source](http://npdp.stanford.edu/sites/default/files/other_materials/independent_forensic_team_report_final_01-05-18_-_copy.pdf))

### `PHYS-149` — structural_steel_connections (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER seat a high-load hanger rod washer and nut directly across the longitudinal toe-to-toe weld seam of a hollow twin-channel box beam without internal web stiffeners or bearing plates.
- **WHEN:** When suspending heavy walkway or platform loads via threaded rods passing vertically through holes drilled along the centerline seam of two channels welded toe-to-toe.
- **WHY:** Concentrated upward nut bearing bends the unstiffened channel flanges inward and upward, subjecting the longitudinal groove weld to severe prying tension until the weld fractures and lets the washer and nut slip-stick and pull straight through the buckled flanges.
- **PROOF:** Hyatt Regency Kansas City collapse (1981): NBS BSS 143 debris and mockup testing documented collapse initiation at fourth-floor connection 9UE via upward rotation of MC8x8.5 channel bottom flanges, localized web yielding above the fillet line, and fracture of the lower longitudinal weld seam back past the inner rod hole at 18.2 to 19.3 kips (vs. 68 kips AISC-compliant capacity). ([source](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf))

### `PHYS-125` — truss_gusset_buckling (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT stage heavy repaving aggregates, equipment, or dead-load overlays over truss bridge panel nodes without independently recalculating gusset plate buckling capacity
- **WHEN:** Planning deck rehabilitation, overlay placement, or construction material staging atop legacy steel deck-truss highway bridges
- **WHY:** Factor-of-two gusset plate sizing errors can remain hidden under decades of normal traffic near yield, then buckle abruptly when concentrated temporary construction stockpiles land directly above the understrength node.
- **PROOF:** NTSB/HAR-08/03 (I-35W Mississippi River Bridge, August 1, 2007): 1960s designer Sverdrup & Parcel sized U10 gusset plates at 0.5 inches instead of ~1 inch; repaving sand, gravel, and equipment stockpiled directly over node U10 pushed the undersized U10W gussets into buckling collapse. ([source](https://www.ntsb.gov/safety/safety-recs/recletters/H08_1.pdf))

### `PHYS-126` — unshored_post_tensioning (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER retension post-tensioning rods inside an unshored, actively cracking concrete truss node whose member-to-deck interface rests on a cold joint
- **WHEN:** Diagnosing or remediating growing nodal cracking on single-plane, non-redundant post-tensioned concrete trusses over live traffic
- **WHY:** In a single-plane truss lacking alternate load paths, tightening post-tensioning tendons across a cracked cold joint injects additional shear and axial force directly into an overstressed shear-friction plane, precipitating sudden brittle blowout.
- **PROOF:** NTSB/HAR-19/02 (FIU Pedestrian Bridge, March 15, 2018): FIGG Bridge Engineers underestimated shear-friction capacity at the member 11/12 deck cold joint; after wide cracks formed Feb 24 and March 10, retensioning member 11 PT rods without shoring triggered immediate shear blowout of the 174-foot span. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1902.pdf))

### `PHYS-071` — reactor_instrumentation_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire safety-relief valve position indicators to coil energization or command-signal state instead of direct physical stem or acoustic flow sensing.
- **WHEN:** Designing control room position annunciation for Pilot-Operated Relief Valves (PORVs) and safety isolation valves in pressurized coolant circuits.
- **WHY:** De-energizing a solenoid coil only confirms that a close command was issued, not that the valve disk seated. A failed spring or entrained debris holds the valve mechanically open while control room lights read "closed," misleading operators into misdiagnosing a small-break LOCA and throttling coolant injection.
- **PROOF:** NRC NUREG-0578 and NUREG-0737 investigations of the March 28, 1979 Three Mile Island Unit 2 accident, where a de-energized PORV solenoid displayed "closed" in the control room while the valve remained mechanically stuck open for hours. ([source](https://www.nrc.gov/docs/ML1122/ML11221A325.pdf))

### `PHYS-073` — primary_boundary_corrosion_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat leaked boric acid deposits on an insulated carbon-steel PWR vessel head as benign or self-sealing around Alloy 600 CRDM nozzles.
- **WHEN:** Managing PWR reactor pressure vessel heads with Alloy 600 Control Rod Drive Mechanism (CRDM) penetrations under GL 88-05 and NRC Bulletins 2001-01/2002-01.
- **WHY:** Primary water stress-corrosion cracking (PWSCC) in Alloy 600 nozzles leaks borated coolant into the penetration annulus, where flashing and aeration form concentrated acidic boric-acid pools trapped beneath head insulation. This aggressively wastes away low-alloy carbon steel until only a thin, unbacked stainless-steel liner retains primary pressure.
- **PROOF:** NRC NUREG-1823 and NUREG/CR-6875 reports on the February-March 2002 Davis-Besse RPV head degradation, where Alloy 600 CRDM nozzle leaks pooled concentrated boric acid on carbon steel, corroding a massive cavity down to the thin stainless-steel cladding. ([source](https://www.nrc.gov/reading-rm/doc-collections/nuregs/staff/sr1823/sr1823.pdf))

### `PHYS-087` — bridge_pier_ship_impact (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave non-redundant bridge piers protected only by legacy fendering in ultra-large-vessel channels
- **WHEN:** Assessing vessel-collision vulnerability of legacy long-span bridges spanning active commercial shipping lanes
- **WHY:** Vessel displacement and kinetic energy in modern ultra-large container ships vastly exceed 1960s–1970s AASHTO pier-protection criteria, enabling an errant vessel to shear through legacy timber/small-dolphin fenders and destroy fracture-critical main piers.
- **PROOF:** NTSB Report on the March 26, 2024 Francis Scott Key Bridge collapse: 1969 AASHTO fendering and small Dolphins 1 and 2 near Pier 17 could not arrest the 984-foot containership Dali after a blackout cascade, causing immediate progressive truss-span collapse. ([source](https://www.ntsb.gov/investigations/Pages/DCA24MM031.aspx))

### `PHYS-088` — bridge_pier_ship_impact (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume channel geometry and pilotage eliminate catastrophic pier strikes after vessel blackouts
- **WHEN:** Evaluating whether physical barrier retrofits are needed around bridge piers flanking navigable waterways
- **WHY:** A single shipboard electrical fault or propulsion/steering blackout renders pilotage and channel alignment irrelevant, leaving non-redundant piers defenseless unless independent physical dolphins or protective islands can deflect or absorb impact energy.
- **PROOF:** NTSB Francis Scott Key Bridge investigation & Safeguarding Bridges from Vessel Strikes recommendations: a tripped wire causing electrical blackout and steering loss sent the Dali directly into Pier 17, prompting NTSB calls for heavy-duty energy-absorbing dolphins/islands. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `PHYS-091` — composite_pressure_hulls (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on real-time acoustic emission monitoring to keep a cyclic carbon-fiber-epoxy pressure hull in service under deep hydrostatic compression
- **WHEN:** Designing or operating filament-wound or pre-preg carbon-fiber cylindrical hulls subjected to repeated external hydrostatic pressure cycles
- **WHY:** Unlike ductile steel or titanium spheres, cyclic external compression creates hidden interlaminar delaminations that abruptly slash local wall buckling resistance without proportional pre-implosion strain growth.
- **PROOF:** NTSB and USCG MBI investigations into OceanGate Titan (Dive 88, ~4,930 psi at ~3,880 m) found internal delaminations initiated on Dive 80 (loud bang on ascent) and Dive 82 were misread by acoustic/strain monitoring, culminating in local compressive buckling implosion. ([source](https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx))

### `PHYS-092` — composite_metal_interfaces (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT join a deep-submergence composite pressure cylinder to titanium end-rings using unvalidated structural adhesive bearing joints
- **WHEN:** Mating dissimilar-modulus composite pressure shells to metallic hemispherical domes or end flanges under multi-thousand-psi axial and radial hydrostatic loads
- **WHY:** Mismatch in radial Poisson expansion and axial compression concentrates shear and bearing stress at the bondline, extruding adhesive or initiating interfacial disbonding from minor surface-prep variance.
- **PROOF:** Federal OceanGate Titan investigations and earlier Boeing feasibility reviews documented extreme bearing stresses at the carbon-fiber-to-titanium adhesive interface exceeding standard composite-to-metal tolerances, risking creep, disbonding, and adhesive extrusion under cyclic deep-sea loading. ([source](https://media.defense.gov/2025/Aug/05/2003773004/-1/-1/0/SUBMERSIBLE%20TITAN%20MBI%20REPORT%20(04AUG2025).pdf))

### `PHYS-095` — submersible_life_support (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rate Baralyme or soda-lime CO2 scrubber endurance for cold-water submersibles from room-temperature chemical stoichiometry alone
- **WHEN:** Designing chemical carbon-dioxide scrubbing beds for thermally conductive metallic hulls or unheated lockout chambers in cold deep water
- **WHY:** Hydroxide-carbonate CO2 absorption kinetics are strongly temperature-dependent; cold metal walls act as a heat sink that quenches the exothermic scrubbing reaction, leaving toxic CO2 unabsorbed despite fresh absorbent.
- **PROOF:** NTSB/USCG investigation (NTSB M-75-5 through M-75-8) of the 1973 Johnson-Sea-Link entrapment at ~360 ft proved cold ambient water chilled the welded aluminum aft compartment enough to paralyze the exothermic Baralyme reaction, killing two occupants from hypercapnia before rated canister exhaustion. ([source](https://www.psubs.org/accidents/johnsealink.pdf))

### `PHYS-096` — submarine_ballast_blow_icing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave fine-mesh construction strainers inside high-pressure Main Ballast Tank blow reducers or omit air dehydration upstream of deep-blow valves
- **WHEN:** Engineering high-pressure pneumatic emergency buoyancy recovery systems discharging across large pressure drops at deep submergence
- **WHY:** Rapid adiabatic expansion plunges gas temperature well below freezing, instantaneously turning residual moisture into frost that plugs small-orifice strainers and starves ballast tanks of air.
- **PROOF:** During the USS Thresher (1963) Court of Inquiry, full-flow blow testing on sister submarine USS Tinosa proved moisture in un-dehydrated air froze across conical reducer strainers via adiabatic expansion cooling, choking off ballast-blow air in roughly 30 seconds. ([source](https://navyhistory.org/2019/08/declassify-the-thresher-data/))

### `PHYS-097` — mri_quench_venting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a superconducting MRI magnet without periodic moisture-seal integrity checks and clear-bore inspections of both primary and auxiliary cryogen quench vent paths
- **WHEN:** designing, commissioning, or maintaining cryostat quench vent piping on 1.5T and 3T superconducting MRI suites
- **WHY:** Sub-zero helium vapor acts as a cryopump across minor turret air leaks, silently accumulating solid ice plugs inside rooftop vent lines until a sudden quench (700:1 to 760:1 liquid-to-gas expansion) hits a sealed pipe and ruptures the cryostat or blows gas into the scan room.
- **PROOF:** FDA Class I device recalls on Siemens Healthineers and IMRIS 3T MRI scanners citing slow air leaks into the cold magnet turret that froze atmospheric moisture into solid ice plugs, blocking quench helium exhaust and risking explosive vessel overpressure. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=22026638&pc=LNH))

### `PHYS-099` — cryostat_pressure_relief (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave cryostat metallic burst disks uninspected past manufacturer fatigue intervals or rely on an unmonitored single-path rupture disk for quench overpressure protection
- **WHEN:** scheduling preventive maintenance on MRI superconducting magnet pressure-relief turrets and quench headers
- **WHY:** Thermal cycling and cyclic pressure fatigue shift burst-disk rupture thresholds or cause premature/failed actuation while ice or corrosion blocks secondary paths, converting rapid helium boil-off into an unvented mechanical explosion.
- **PROOF:** FDA MRI safety recall notices addressing metallic burst disks (typically calibrated to 10-26 psi) susceptible to fatigue or blocked auxiliary relief paths that fail to rupture cleanly during a quench, leading to catastrophic vessel overpressurization. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=162726))

### `PHYS-101` — cryogen_gas_stratification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount oxygen-deficiency hazard sensors solely at floor or breathing height in liquid helium labs, nor solely at ceiling height in liquid nitrogen or argon labs
- **WHEN:** designing fixed O2-depletion alarm placement for cryogenic dewars, cryostats, and transfer manifolds
- **WHY:** Buoyancy-driven stratification makes floor-mounted sensors blind to ceiling-accumulating helium plumes that displace oxygen downward onto standing workers, while ceiling-mounted sensors miss dense cold nitrogen pools asphyxiating personnel working low or in pits.
- **PROOF:** CERN and Fermilab cryogenic ODH engineering specifications showing helium warms above ~40 K and rapidly rises (0.179 kg/m3 at 300 K) to stratify at the ceiling, whereas cold nitrogen and argon vapors sink and pool at floor and pit levels. ([source](https://indico.cern.ch/event/1559456/contributions/6622429/attachments/3158014/5609991/02_Considerations%20for%20Cryo%20Safety.pdf))

### `PHYS-102` — odh_quantitative_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify a cryogenic room as safe using qualitative room-size heuristics instead of quantitative Oxygen Deficiency Hazard (ODH) fatality-rate (O_E) modeling across all failure modes
- **WHEN:** performing safety hazard analyses for enclosed laboratories housing liquid helium, nitrogen, or superconducting cryostats
- **WHY:** Steady-state boil-off estimates under normal operation grossly underestimate worst-case relief-valve lift or vacuum-jacket rupture rates, which can drop O2 concentration to lethal levels before passive or nominal building ventilation responds.
- **PROOF:** LBNL and IAEA ODH safety frameworks calculating quantitative fatality rate O_E from component counts (N_i), failure probabilities (P_i), room volume, and mechanical ventilation rates to assign ODH 0-4 alarm and respirator mandates. ([source](https://ehs.lbl.gov/service/cryogenic-liquid-safety/oxygen-deficiency-hazard-analysis/))

### `PHYS-104` — stored_energy_lethality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt DC power supplies or capacitor banks above 50 V from physical shorting bars and interlocks when stored energy equals or exceeds 10 J (shock) or 50 J (lethal)
- **WHEN:** classifying stored-energy electrical hazards in pulsed-power, laser-driver, and accelerator test stands
- **WHY:** Low-ESR capacitor banks discharge tens of joules in microseconds regardless of upstream supply current limits, delivering peak currents capable of inducing ventricular fibrillation and severe arc-blast burns even from compact benchtop supplies.
- **PROOF:** DOE-HDBK-1092 and Fermilab FESHM 9110 standards establishing that >50 V capacitor banks storing >=10 J constitute a shock hazard and >=50 J constitute a lethal electrocution hazard requiring engineered shorting switches and fastened conductors. ([source](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1092-2013.pdf))

### `PHYS-119` — bridge_vessel_collision_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave fracture-critical main-span piers over navigable channels evaluated only against historical vessel displacements from original construction
- **WHEN:** Managing legacy fracture-critical truss or cable-stayed bridges spanning commercial deep-draft shipping channels after vessel beams and displacements grow
- **WHY:** Existing timber/rubber fenders or small dolphins sized for legacy ships are overridden or bypassed by modern mega-vessels, leaving fracture-critical piers exposed to brittle lateral shear collapse at annual frequencies orders of magnitude above AASHTO risk limits.
- **PROOF:** NTSB MIR-25-40 / MIR-25-10 (March 26, 2024): AASHTO collapse risk modeling showed Baltimore's Francis Scott Key Bridge carried an annual collapse frequency of 0.0029 (~29x the 0.0001 acceptable threshold, ~1 in 340 years) under modern ship traffic when MV Dali struck unarmored Pier 17 and dropped the central truss spans. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2510.pdf))

### `PHYS-122` — as_built_rebar_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on original design drawings for structural capacity audits without field verification of column lap-splice lengths and rebar spacing over columns
- **WHEN:** Conducting 40-year recertifications or structural forensics on reinforced concrete flat-plate buildings built before modern detailing inspection regimes
- **WHY:** As-built deviations such as fewer top bars directly over column capitals and shortened column lap splices severely reduce punching-shear and axial transfer capacity, invalidating theoretical safety margins computed from nominal drawings.
- **PROOF:** NIST NCST replica testing (Univ. of Washington & Univ. of Minnesota) for Champlain Towers South (June 24, 2021): forensic examination found wider-than-specified top-bar spacing with fewer bars crossing over columns and longitudinal column lap splices shorter than design specifications. ([source](https://www.nist.gov/disaster-and-failure-studies/champlain-towers-south-collapse/news-and-updates))

### `PHYS-130` — structural_health_monitoring_composites (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calibrate acoustic-emission abort thresholds or retirement criteria for a composite pressure vessel using failure signatures from sub-scale or full-scale articles built with a different layup or curing process.
- **WHEN:** When relying on real-time acoustic emission hit counters to certify or monitor a thick composite pressure hull whose manufacturing process changed after prior test failures.
- **WHY:** Switching from wet winding to co-bonded pre-preg layers alters defect morphology and acoustic attenuation, so progressive adhesive-interface delamination emits lower-amplitude or fewer threshold-crossing hits than monolithic fiber fracture; resetting hit counts per dive and ignoring surface events masks fatal structural degradation until local buckling.
- **PROOF:** NTSB MIR-25-36 (2025) found OceanGate set Titan v2's 30-hit yellow / 50-hit red per-dive RTM limits from wet-wound v1 and wrinkled sub-scale models, disabled hit accumulation between dives, missed 3 dead sensors (channels 1, 3, 5 in 2022), and never triggered an abort despite fatal delamination after Dive 80. ([source](https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx))

### `PHYS-136` — radiation_instrumentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely exclusively on gamma-ray area monitors or standard film badges to detect criticality or confirm subcritical termination in fissile processing areas.
- **WHEN:** When instrumenting fuel-conversion buildings handling >5% 235U fissile material or staging post-event emergency re-entry.
- **WHY:** Self-sustaining solution criticality emits intense prompt and delayed neutron flux alongside gamma radiation; without dedicated neutron dose-rate monitors, responders misread delayed fission-product gamma decay as criticality termination and incur unmonitored neutron RBE doses.
- **PROOF:** IAEA's November 1999 Tokaimura report (IAEA-TOAC) documented that JCO's conversion building had area gamma alarms but zero neutron monitors in immediate processing areas; emergency responders arrived at 10:46 without dosimeters, continuous criticality was only confirmed at 17:05 when JNC measured ~4 mSv/h boundary neutron dose rates, and three workers incurred 10-20, 6-10, and 1.2-5.5 GyEq measured via neutron-activated 24Na in blood. ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/TOAC_web.pdf))

### `PHYS-143` — safety_critical_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER replace independent electromechanical hardware interlocks with software-only checks in a dual-mode accelerator whose raw beam current is 100x therapeutic electron levels.
- **WHEN:** When designing multi-mode high-energy radiation systems where X-ray target mode uses ~100x higher electron current than direct electron mode.
- **WHY:** Without physical turntable-position interlocks and a single-pulse hardware energy cutoff, any software race condition or memory corruption fires an unscanned raw 25 MeV beam delivering 16,500-25,000 rads in <1 second—faster than software polling or ion-chamber recovery can intervene.
- **PROOF:** AECL removed the Therac-20's hardware safety interlocks in the Therac-25 and gained FDA pre-market notification as substantially equivalent; when software race/overflow bugs misaligned the turntable, the raw 25 MeV beam delivered 15,000-25,000 rads (vs 200 rad therapeutic) across 6 overdoses (1985-1987), forcing a Class I recall and retrofit of a hardware single-pulse shutdown circuit and turntable potentiometer/interlock (Leveson & Turner, Safeware App. A). ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `PHYS-086` — truss_bridge_connections (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss visible bowing or out-of-plane distortion in truss gusset plates as benign fabrication variance
- **WHEN:** Conducting routine fracture-critical steel truss bridge inspections and reviewing historical inspection photos
- **WHY:** Out-of-plane gusset plate bowing at heavily loaded compression/shear nodes is an active inelastic buckling precursor rather than cosmetic plate waviness; ignoring it leaves an incipient node collapse unshored until live/construction load triggers failure.
- **PROOF:** NTSB/HAR-08/03 (I-35W Bridge collapse): photographs taken years before the Aug 1, 2007 collapse documented noticeable bowing/distortion of the U10 gusset plates, which bridge inspectors failed to recognize as active structural distress prior to failure. ([source](https://www.ntsb.gov/safety/safety-recs/recletters/H08_20_25.pdf))

### `PHYS-100` — mri_emergency_quench (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat the MRI Magnet Emergency Off quench button as an instantaneous magnetic-field cutoff capable of immediately freeing a victim pinned by a ferromagnetic projectile
- **WHEN:** responding to ferromagnetic projectile entrapment inside a superconducting MRI magnet bore
- **WHY:** Inductive energy dissipation in superconducting coils decays over tens of seconds rather than milliseconds, delaying extraction while risking cold-gas asphyxiation or room overpressure if the quench pipe has latent obstructions.
- **PROOF:** NIH/PubMed MRI adverse-event and projectile management analyses establishing that superconducting magnet quenches require many seconds for coil current decay, fail to eliminate immediate crushing trauma, and introduce acute cryogenic/overpressure risks if vent lines are compromised. ([source](https://pubmed.ncbi.nlm.nih.gov/42287587/))

### `PHYS-105` — pulsed_power_crowbar_sequencing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER service crowbar assemblies, local control chassis, or inductive-load capacitor bank cabling out of grounding sequence without verifying both main bank zero-voltage and isolated steering/auxiliary paths
- **WHEN:** maintaining pulsed-power crowbar switches, steering diode stacks, and inductive load circuits fed by HV capacitor banks
- **WHY:** Failed steering diodes, auxiliary control transformers, or trapped inductive ring-down transients isolate sections of the discharge bus from the main crowbar or ground hook, energizing disconnected leads when technicians shift harnesses.
- **PROOF:** Fermilab operational shock reports (including accelerator division chassis incidents and OSTI pulsed-power analyses) showing unsequenced maintenance on crowbar/diode paths and inductive loads leaves full DC or transient ring-down voltages on supposedly isolated cable ends. ([source](https://lss.fnal.gov/archive/2025/conf/fermilab-conf-25-0060-esh.pdf))

### `PHYS-150` — progressive_collapse_mechanics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a localized slab-column drop, jammed perimeter gate, or sudden single-column water funneling as benign cosmetic settlement in a flat-plate concrete structure.
- **WHEN:** When a flat-plate slab sags 0.5 to 2 inches locally around a column, detaches from surface planters, or redirects ceiling leaks down all four faces of a single column.
- **WHY:** After initial punching shear of one or two connections, surrounding slab bending and flat-arch compressive membrane action can temporarily hold the deck for days or weeks while invisibly overloading adjacent low-margin columns until cascading punching shear unseats the entire diaphragm.
- **PROOF:** Champlain Towers South collapse (2021): NIST NCST findings concluded two pool-deck slab-column connections (K-13.1 and L-13.1) failed in punching shear roughly 3 weeks and 1 week before June 24, 2021—causing a 0.5-inch then 1-inch gate drop, planter separation 11–17 hours prior, and water funneling down L-13.1—suspended temporarily by compressive membrane action before cascading across grid lines 15 and 11.1. ([source](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24))

## Tier A — Empirical Failure Modes & Postmortems (20)

### `PHYS-070` — alternator_isolation_switch_load_dump (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER shut down an operating machine using the battery isolation switch while the alternator field winding remains energized.
- **WHEN:** During shutdown of engine-driven equipment equipped with a battery isolation switch and an excited alternator charging circuit.
- **WHY:** Turning off the isolation switch forces the energized alternator to run on an open circuit without battery load, generating high voltages that destroy the rectifier and prevent batteries from charging.
- **PROOF:** fmea_dataset_filled.csv entry #30 (Electrical System / Charging and Ignition / Alternator, RPN 27): using the isolation switch to turn off the machine operates the alternator open-circuit with an energized field winding, producing high voltages and rectifier failure. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-154` — tall_building_wind_bracing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER approve a contractor value-engineering switch from full-penetration welded joints to bolted splices in diagonal chevron braces without re-checking all multi-directional wind-plus-gravity combinations.
- **WHEN:** When diagonal perimeter bracing simultaneously carries lateral wind overturning and substantial vertical gravity dead load (such as mid-side stilt-supported towers).
- **WHY:** Because vertical dead load pre-loads the diagonals while wind-induced tension subtracts from gravity compression on the windward face, a moderate 40% increase in member wind force can more than double net tension demand on bolted splice plates, slashing storm return-period safety from 500 years to 16 years.
- **PROOF:** Citicorp Center crisis, NYC (1978): Bethlehem Steel's unreviewed switch from full-penetration welds to bolted splices on the 59-story (280 m) tower's chevron braces—supporting half the gravity load on four mid-side stilts—caused a 40% quartering-wind brace force increase to more than double bolt tension, dropping collapse threshold to a 1-in-16-year storm until 50 mm plates were welded over >200 joints. ([source](https://robbievanleeuwen.github.io/engineering%20journalism/citicorp-center/))

### `PHYS-098` — mri_suite_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install an inward-opening RF-shielded door in MRI Zone IV without a calibrated blowout pressure-relief panel venting overpressure into Zone III
- **WHEN:** architecting RF-shielded Zone IV enclosures and emergency egress paths for superconducting MRI facilities
- **WHY:** A leaking or blocked quench discharge pressurizes Zone IV within seconds, pinning an inward-opening door tightly into its jamb so neither occupants nor outside rescuers can open it, trapping staff and patients in a rapidly asphyxiating cold helium atmosphere.
- **PROOF:** Monash University and MRI engineering safety documentation establishing that inward-swinging RF doors become impossible to open against positive Zone IV quench pressure (~700:1 helium expansion) unless pressure-relief blowout panels equalize room pressure. ([source](https://www.monash.edu/__data/assets/pdf_file/0012/972399/pqms3-mbi-ref-o001-magnetic-resonance-imaging-safety-guide.pdf))

### `PHYS-146` — sensor_saturation_hmi (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow high-dose-rate delivery software to display "zero dose delivered" or permit one-key "proceed" retries after an uncalibrated ion-chamber fault or unrecognized malfunction.
- **WHEN:** When transmission ion chambers or dose monitors can be driven past linear saturation by unattenuated beam currents.
- **WHY:** Extreme instantaneous dose rates (~100x nominal current) saturate ion chambers so they under-read and trigger opaque fault pauses while displaying zero delivered dose; conditioned to frequent benign low-dose-rate pauses, operators press Proceed repeatedly, stacking multiple lethal overdoses.
- **PROOF:** In the July 26, 1985 Hamilton, Ontario Therac-25 overdose, the console displayed "htilt" and zero dose after 5 seconds, prompting the operator to press "P" (proceed) four more times (5 exposures total); FDA cited AECL because software failed to warn when transmission ion chambers saturated beyond measurement limits and masked cryptic pauses like Malfunction 54 (Leveson & Turner, Safeware App. A). ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `PHYS-036` — sensor_surge_ecu_overload (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER wire external sensors directly to an ECU power rail without overcurrent and short-circuit surge protection
- **WHEN:** When designing or servicing ECU-to-sensor power distribution circuits where sensor faults are only investigated after component failure
- **WHY:** A short circuit or power surge on a sensor line drives an electrical overload back into the ECU, blowing fuses and causing permanent internal ECU and component damage with severe operational impact (Severity 4, Detection 4, RPN 32)
- **PROOF:** fmea_dataset_combined.csv (#17 — Overloading from shorting of sensor power surge: Severity 4, Occurrence 2, Detection 4, RPN 32) ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-065` — transmission_ecu_sensor_surge_short (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT run unprotected transmission sensor power lines that can short a power surge directly into the transmission Electronic Control Unit (ECU).
- **WHEN:** When operating or wiring power-train transmission ECUs without proactive surge isolation, where faults are only investigated after failure.
- **WHY:** A shorting sensor power surge overloads the transmission ECU rail, blowing fuses and inflicting permanent electrical damage on the ECU and connected components before fault detection occurs.
- **PROOF:** fmea_dataset_filled.csv entry #17 (Power Train / Transmission / Electronic control unit (ECU), Severity 4, Detection 4, RPN 32): shorting of a sensor power surge overloads the ECU, causing blown fuses or permanent ECU/component damage. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-109` — surface_film_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER expect rigid robot links, cloth, soft bodies, or MPM pastes to displace, float on, or be wetted by a height-field surface film unless explicitly registered as film tools or charts.
- **WHEN:** Mixing a chart-based SurfaceFlow height-field film with undeclared colliding bodies, robot grippers, cloth, or particle solvers in the same scene.
- **WHY:** A height-field surface film only queries geometry declared via Applicator, lumped films, or sph=True drops; all other solvers lack contact queries against the chart, so objects pass straight through without buoyancy or absorption while the film's mass ledger reports exact conservation.
- **PROOF:** alloy docs/known_gaps/surface-film-one-way.md (material-combination matrix finding F3): a block, cloth, paper, sponge, paste, or pusher landed onto 1 mm of water as if bare plate (to 0.1 mm), leaving every film cell depth unchanged. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/surface-film-one-way.md))

### `PHYS-113` — multi_solver_scene_composition (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER combine uncoupled cross-solver material pairs (such as MPM sand/paste with fabric cloth, soft bodies, or clamped elastic rods) or spawn liquids inside deformable containers or pastes.
- **WHEN:** Composing hybrid robotic manipulation scenes mixing MPM grains/pastes, VBD cloth/soft solids, paper/foil sheets, clamped cables, and SPH liquids.
- **WHY:** Distinct continuum and discrete solvers without implemented contact-exchange couplers cannot trade collision impulses—meaning objects would tunnel completely through each other or treat a second liquid on MPM as an impenetrable solid wall.
- **PROOF:** alloy docs/known_gaps/scene-pairs-not-built.md: alloy.build rejects these pairs with UnsupportedPairError even when spatially separated, or objects fall through one another if unguarded (e.g., fabric cloth over paper/foil sheets). ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/scene-pairs-not-built.md))

### `PHYS-115` — elastic_rod_self_contact (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT discretize elastic rods that undergo tight bends, hairpins, or coils with segment lengths larger than the rod's own diameter.
- **WHEN:** Routing or coiling elastic cables (rod_vbd) into tight U-turns, knots, or hairpins where non-neighboring segments compress together.
- **WHY:** Straight segments longer than the fold radius cannot articulate smoothly around a tight hairpin and instead bridge across it into overlap, compounded by weaker Jacobi self-contact iterations that hold the opposing segment fixed per pass.
- **PROOF:** alloy docs/known_gaps/rod-self-contact-segment-length.md: a 6 mm diameter USB cable in a hairpin failed sim.check() at 0.55 s with 5.7 mm penetration and ENERGY_JUMP at 8.7 mm segments (1.45 diameters), whereas 4.3 mm segments (0.72 diameters) held cleanly. ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-self-contact-segment-length.md))

### `PHYS-118` — cross_solver_rod_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT cross a MuJoCo rigid-chain rod over a VBD elastic rod and expect resting contact without significant interpenetration or PEN_FAIL freezes.
- **WHEN:** Simulating scenes containing multiple cables routed on different solvers (chain vs rod_vbd) that physically rest on or cross one another.
- **WHY:** Cross-solver rod contacts are mediated by an external coupler softer than either solver's native contact enforcement; reducing dt does not mitigate the sink depth, so thin underlying wires exceed the half-radius PEN_FAIL threshold.
- **PROOF:** alloy docs/known_gaps/rod-chain-on-elastic-rod-sinks.md: a 4 mm chain rod resting across a 1.5 mm clamped VBD copper wire sank 1.5 mm (100% radius) at both dt=0.01 and 0.005 s, latching PEN_FAIL at 0.285 s; across a 3 mm wire it sank 2.5 mm (84% radius). ([source](https://github.com/argonrobotics-ai/alloy/blob/main/docs/known_gaps/rod-chain-on-elastic-rod-sinks.md))

### `PHYS-133` — subsea_cable_fault_localization_and_repair (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an electrical shunt fault on a powered subsea fiber-optic cable can be pinpointed to a single visible break or repaired directly by standard work-class ROVs below 1,500 m.
- **WHEN:** When diagnosing a subsea cable power-feed anomaly (shunt fault) or mobilizing repair assets across shallow vs abyssal depths.
- **WHY:** Unlike clean fiber cuts, seawater ingress through outer insulation creates a resistive shunt fault with no obvious exterior scar on sonar or ROV video, widening the search zone and forcing operators to verify before cutting; furthermore, standard repair ROVs max out at 1,000-1,500 m, forcing 6,000-7,000 m repairs into blind 24-hour grapnel drags.
- **PROOF:** TeleGeography / ICPC (Darren Griffiths, Nov 19, 2026): subsea cable faults split ~50/50 between fiber cuts and electrical shunt faults that often show nothing visible on ROV cameras; ROVs cap at ~1,000-1,500 m while deep 6,000-7,000 m grapnel runs take ~24 hours each, with full shallow repairs taking 5-9 days (24-36 h jointing). ([source](https://resources.telegeography.com/fault-finding-understanding-cable-fault-mitigation-and-repair))

### `PHYS-140` — regulatory_risk_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant continued-operation deferrals based on axial-only crack models when Alloy 600 CRDM nozzles lack bare-metal circumferential inspection.
- **WHEN:** When reactors with high full-power-hour Alloy 600 susceptibility operate without unobstructed visual or ultrasonic J-groove weld coverage.
- **WHY:** PWSCC propagates circumferentially as well as axially, creating a non-isolable nozzle-ejection LOCA hazard, and empirical susceptibility rankings based on bulk head temperature cannot bound hidden boric-acid wastage beneath crusty deposits or insulation.
- **PROOF:** After both axial and circumferential CRDM nozzle cracks were found at Oconee 1 & 3 and Arkansas Unit 1 (Nov 2000-Apr 2001), NRC Bulletin 2001-01 ordered high-susceptibility plant inspections by Dec 31, 2001 and prepared a Davis-Besse shutdown order, but granted a deferral until Feb 16 / March 2002—when outage inspection uncovered severe RPV head degradation (MIT 22.091 Lec 21, 2008). ([source](https://ocw.mit.edu/courses/22-091-nuclear-reactor-safety-spring-2008/11aa2b738227449b41cb659620d7da1b_MIT22_091S08_lec21.pdf))

### `PHYS-040` — articulation_driveline_slip_joint_lubrication (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on visual inspection at 125-hour service intervals without actively re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During 125-hour preventative maintenance of articulated heavy equipment drivelines operating under cyclic axial slip and torque.
- **WHY:** Grease film in the articulation driveline slip joint thins out over 125-hour operating cycles; without active replenishment, metal-on-metal wear increases sliding friction and transmits elevated mechanical stress into connected driveline components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Articulation Driveline Wearing (Severity 3, RPN 18) from slip-joint lubrication wearing thin despite 125hr visual inspection. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-044` — charged_damper_precharge_loss (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT defer pressure testing of charged damping/accumulator assemblies to corrective post-failure maintenance or install them without charge verification.
- **WHEN:** On gas- or fluid-charged suspension and damping systems subject to seal wear and pressure-charge bleed-down.
- **WHY:** Wear-induced leakage or improper installation depletes internal charge pressure, eliminating damping so unattenuated impact energy transfers directly into structural mounts and causes severe secondary damage to adjacent components.
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_combined.csv): Mechanical failure (Severity 3, RPN 18) from general wear/incorrect installation leading to loss of charge and 'No dampening in system, may cause severe damage to other components'. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_combined.csv))

### `PHYS-052` — fuel_filter_head_leak_ignition (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER skip 250-hour scheduled fuel filter change-outs or omit stall-speed, high-idle, and low-idle operational tests after servicing the filter and filter head.
- **WHEN:** Power-unit fuel systems reaching 250-hour service intervals or undergoing fuel filter replacement under pressurized operation.
- **WHY:** Mechanical damage to the fuel filter canister or filter head seating surface creates fuel leaks under operating pressure, starving the engine for power loss while spraying fuel onto hot engine components to cause a fire (Severity 4).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Fuel System / Fuel Filter, Failure Mode "Leaking" from damage to filter/filter head, Severity 4 ("Loss of power, fire"), requiring 250-hour change-out plus stall, high, and low idle tests. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-055` — power_unit_sensor_plug_sealant_omission (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on bare visual inspections of power-unit sensor plugs without applying grease/sealant every 125 hours and running idle/stall operational tests every 250 hours.
- **WHEN:** Power-unit electrical sensors operating across 125-hour and 250-hour service intervals in environments exposed to moisture, dust, or fluid contaminants.
- **WHY:** Unsealed sensor terminals and plugs admit contaminating elements that corrode pin contacts beneath intact-looking housings, causing undetected signal degradation and loss of sensor function unless sealed every 125 hours and load-tested at 250 hours (RPN 18).
- **PROOF:** FMEA Failure (data/dataset/fmea_dataset_filled.csv): Power Unit / Electrical System / Sensors, Failure Mode "Corrosion", RPN 18, requiring greasing/sealant on all connections and plugs every 125 hours and stall/high/low idle operational tests every 250 hours. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-067` — articulation_driveline_slip_joint_wear (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exceed the 125-hour service interval without inspecting and re-lubricating articulation driveline slip joints and universal joints.
- **WHEN:** During continuous operation of articulated power-train drivelines relying on sliding slip-joint lubrication films.
- **WHY:** As slip-joint lubrication wears thin, sliding friction and localized wear increase rapidly, transferring excessive mechanical stress into connected driveline and power-train components.
- **PROOF:** fmea_dataset_filled.csv entry #21 (Power Train / Drivelines / Articulation Driveline, RPN 18): thinning slip-joint lubrication causes wear and increased stress on connected components, requiring 125-hour inspection and lubrication. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-068` — hydraulic_accumulator_charge_loss (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a hydraulic system with worn or improperly installed accumulator fittings without pressure-testing accumulator charge.
- **WHEN:** In pressurized hydraulic systems using accumulators for pulsation dampening and shock control during operation or corrective maintenance.
- **WHY:** Fitting wear or incorrect installation causes loss of accumulator charge and mechanical failure, eliminating hydraulic dampening so undamped pressure transients severely damage other connected components.
- **PROOF:** fmea_dataset_filled.csv entry #26 (Hydraulic System / Accumulators / Fittings, RPN 18): wear or incorrect installation leads to loss of charge, eliminating system dampening and causing severe damage to other components. ([source](https://github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA/blob/main/data/dataset/fmea_dataset_filled.csv))

### `PHYS-090` — post_tensioned_tendons (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT screen post-tensioned grout corrosion solely by chloride concentration and air-void borescoping
- **WHEN:** Conducting forensic chemical and electrochemical diagnostics on post-tensioned bridge ducts
- **WHY:** Free sulfates and altered pore-water pH inside moist, unhydrated chalky grout pockets depassivate high-strength steel strands even at negligible chloride levels, causing false-negative inspection clearances when only chlorides and air voids are checked.
- **PROOF:** FHWA & peer-reviewed PT tendon forensics (Ringling Causeway / Niles Channel): segregated grout pore-water analyses revealed dangerously high free-sulfate concentrations and half-cell potentials below -300 mV CSE despite low total chlorides and full duct fill. ([source](https://www.mdpi.com/2673-7108/3/4/29))

### `PHYS-137` — process_safety_engineering (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute manual bucket dissolution or mechanical tank stirring for nitrogen-purged buffer-column homogenization in fissile batch workflows.
- **WHEN:** When modifying dissolution, mixing, or batch-consolidation steps for intermittent specialty fuel campaigns (<2 months/year).
- **WHY:** Low-frequency campaigns foster informal shortcuts that collapse sequential criticality-safe mass controls across multiple small transfers into a single unmonitored vessel inventory, silently exceeding licensed mass limits by >6x before any single pour looks anomalous.
- **PROOF:** At JCO Tokaimura (licensed 3 t U/a facility operated ~2 months/year for Joyo fast reactor fuel), JCO modified procedures in Nov 1996 without STA approval to dissolve U3O8 in stainless-steel buckets, then bypassed the N2-purged buffer column in Sept 1999 by pouring 4 batches (~26 L) on Sept 29 and 3 batches on Sept 30 into the precipitation tank until ~40 L (~16 kg U vs 2.4 kg U limit) went critical at 10:35 (IAEA-TOAC, 1999). ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/TOAC_web.pdf))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `PHYS-134` — subsea_cable_recovery_mechanics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pay out excessive grapnel rope during deep subsea cable recovery or attempt to haul an unsevered shunt-damaged cable to the deck without first cutting it on the seabed.
- **WHEN:** When recovering a damaged-but-unbroken submarine cable using a cutting grapnel or ROV manipulator during marine repair operations.
- **WHY:** Paying out excessive grapnel rope dampens tension feedback at the vessel winch so operators cannot detect hook engagement or cable parting, while attempting to lift an unbroken cable induces uncontrolled catenary tension and kinking; additionally, lowering spliced bights too quickly causes looping and seabed self-kinking.
- **PROOF:** KIS-ORCA Submarine Cable Maintenance protocol: specifies tuning grapnel rope scope strictly to maintain seabed contact without losing tension sensitivity, cutting damaged-but-unbroken cables via ROV or cutting grapnel prior to recovery, and moving slowly while lowering final joints to prevent looping. ([source](https://kis-orca.org/subsea-cables/submarine-cable-maintenance/))
