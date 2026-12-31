# Metallurgy, Welding & CNC Machining (`84` constraints)

> Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `METAL-001` — automotive_seat_recliner_welding (`PRIMARY`)
- **DON'T:** Do not release front seat assemblies with unverified or marginal welds attaching the seat recliner mechanism to the front seat back frame.
- **WHEN:** During structural welding of the seat recliner mechanism to front seat back frames on passenger vehicles (such as the 2024 Tesla Model Y).
- **WHY:** A defective recliner-to-seat-back weld can fail under load so the seat back frame cannot properly restrain the occupant during a crash, increasing injury risk.
- **PROOF:** NHTSA Recall 24V886000 (Tesla recall SB-24-13-004) recalled 2024 Tesla Model Y vehicles because the weld attaching the seat recliner mechanism to the front seat backs could fail, requiring full seat assembly replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V886000))

### `METAL-002` — driveline_heat_treatment_qc (`PRIMARY`)
- **DON'T:** Do not install or release electric-vehicle drive shafts without verifying proper heat-treatment compliance across each shaft lot.
- **WHEN:** During metallurgical heat treatment and driveline component qualification for 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles.
- **WHY:** An improperly heat-treated drive shaft fails to achieve the required material strength and fractures under drivetrain load, causing immediate loss of drive power.
- **PROOF:** NHTSA Recall 24V057000 (Kia Recall SC295) on 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles requiring drive shaft replacement due to improper heat treatment. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V057000))

### `METAL-013` — sulfidation_corrosion_metallurgy (`PRIMARY`)
- **DON'T:** Do NOT rely on spot-checking only selected segments of high-temperature sulfur-bearing carbon steel piping, and do not leave low-silicon carbon steel in such service or defer replacement based on partial wall-thickness readings.
- **WHEN:** Inspecting and managing carbon steel refinery piping exposed to sulfur-containing hydrocarbons at high temperatures (e.g., 640°F).
- **WHY:** Sulfidation corrosion accelerates dramatically in pipe segments with low silicon content; because silicon varies across pipe spools, thickness measurements on sampled segments do not predict remaining wall thickness on adjacent uninspected segments.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: the ruptured 1976 carbon steel pipe was low in silicon and failed from sulfidation corrosion; despite a 2002 Chevron Salt Lake City failure and a 2009 recommendation to inspect every high-risk carbon steel segment, Chevron checked only some locations during a 2011 turnaround and deferred full replacement up to 5 years before an uninspected segment failed. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `METAL-018` — weld_inspection_ndt (`PRIMARY`)
- **DON'T:** Do not mistake solidification cracking for delayed cold hydrogen cracking or assume a weld that looks intact hours later could not have suffered hot shortness at the moment of freezing.
- **WHEN:** Diagnosing and timing inspection for centerline cracks in submerged arc and high-dilution welds.
- **WHY:** Unlike hydrogen-induced cracking—which initiates only after the weldment cools down—solidification cracking (hot shortness) occurs immediately during solidification as contraction stresses pull apart the liquid sulfide film at the last-to-freeze centerline.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" defect-timing contrast between submerged arc centerline cracking and cold hydrogen cracking. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-019` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not run high-dilution, deep and narrow single-pass welds (such as high-penetration submerged arc passes) on base metals containing sulfur contamination.
- **WHEN:** Welding steel or base metals with residual sulfur contamination using high-dilution processes like submerged arc welding (SAW).
- **WHY:** High dilution mixes excessive base-metal sulfides into one molten pool; as the weld freezes inward, sulfides are rejected to the hottest centerline (last to solidify), forming a continuous sulfide film that blocks columnar grain interlocking so cooling contraction immediately tears the weld down the center (solidification/centerline cracking).
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" welding metallurgy failure breakdown. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-020` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not weld sulfur-contaminated base material without ensuring sufficient manganese is present in the weld metal if sulfur cannot be removed beforehand.
- **WHEN:** Welding base material with unavoidable sulfur content where hot shortness / centerline cracking is a risk.
- **WHY:** Without manganese to react with free sulfur and form discrete manganese sulfide inclusions along individual grain boundaries, sulfur concentrates as a continuous liquid film along the weld centerline, preventing inter-grain bonding across the centerline and cracking upon solidification shrinkage.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" manganese-sulfide grain-boundary remediation mechanism. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-021` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not deposit oversized single weld passes when solidification cracking is a risk; restrict bead size and use smaller, shallower weld runs.
- **WHEN:** Executing weld passes on crack-susceptible or sulfur-bearing base materials.
- **WHY:** Large, deep weld beads dilute more base-metal impurities into a single last-freezing centerline pool while generating higher thermal contraction stress across the unbonded sulfide film, driving immediate centerline rupture.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" dilution-control guidance on weld bead geometry. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-003` — electrochemical_corrosion (`ENCYC`)
- **DON'T:** NEVER place two dissimilar metals in electrical contact while both are exposed to a shared electrolyte.
- **WHEN:** Two different metals sharing an electrical conduction path and immersed in or bridged by an electrolyte.
- **WHY:** Electrical contact plus an electrolyte creates an electrochemical galvanic cell that selectively oxidizes and corrodes one of the coupled metals.
- **PROOF:** Galvanic (bimetallic) corrosion of the anodic metal. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-004` — fatigue_fracture_mechanics (`ENCYC`)
- **DON'T:** NEVER rely on ductile plastic yielding to tolerate notches, holes, grooves, nicks, or scratches in components exposed to repeated low-level loading.
- **WHEN:** Ductile structural metals subjected to repeated low-level cyclic (fatigue) loading.
- **WHY:** Although ductile metals survive large static loads via local plastic yielding and stress redistribution, fatigue cracks always start at stress raisers and slowly grow under cyclic loading until the component fails.
- **PROOF:** Fatigue crack initiation and growth at stress raisers in ductile metals ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-005` — gearing_and_couplings (`ENCYC`)
- **DON'T:** NEVER specify or machine zero-backlash reversing gear trains or mechanical couplings without clearance allowance for thermal expansion, load deflection, manufacturing tolerances, and lubrication.
- **WHEN:** Reversing gear trains and mated mechanical couplings operating under thermal expansion, mechanical load deflection, lubricant films, and manufacturing tolerances.
- **WHY:** Thermal expansion, deflection under load, manufacturing errors, and lubricant film thickness consume the mating clearance; without intentional backlash, mated teeth bind and jam the mechanism.
- **PROOF:** Mechanical jamming in reversing gear trains and couplings caused by zero-clearance interference. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-006` — localized_corrosion (`ENCYC`)
- **DON'T:** NEVER permit localized depassivation of a small surface area on a passive metal component surrounded by a large intact surface in an electrolyte.
- **WHEN:** Passive metals exposed to an electrolyte where a small defect area depassivates adjacent to a vast passive area.
- **WHY:** The tiny depassivated spot becomes anodic (oxidation) while the potentially vast intact surface acts as the cathode (reduction), concentrating galvanic attack into deep holes with limited ion diffusion.
- **PROOF:** Pitting corrosion driven by small-anode / large-cathode localized galvanic coupling. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-007` — mechanical_joints_and_fatigue (`ENCYC`)
- **DON'T:** NEVER allow loaded contact joints—such as shrink fits, bearing seats, bolted parts, splines, or dovetail connections—to experience tangential oscillatory micro-motion, even at amplitudes as small as 3 nm.
- **WHEN:** Loaded contacting surfaces in shrink fits, bearing seats, bolted assemblies, splines, and dovetails undergoing tangential oscillation (3 nm to millimeter amplitudes).
- **WHY:** Small tangential movements shear off adhered contact asperities, generating wear debris, increased surface roughness, and micropits that act as stress concentrators and reduce component fatigue strength.
- **PROOF:** Fretting wear, surface micropitting, and reduced fatigue strength in loaded mechanical joints. ([source](https://en.wikipedia.org/wiki/Fretting))

### `METAL-008` — mechanical_valvetrains (`ENCYC`)
- **DON'T:** NEVER eliminate mechanical lash completely in a valve train equipped with mechanical tappets.
- **WHEN:** Valve trains operating with mechanical tappets across operating thermal and load cycles.
- **WHY:** A defined range of lash is physically required for mechanical-tappet valves to close and operate properly; eliminating lash removes thermal/mechanical slack and prevents proper valve operation.
- **PROOF:** Valve train malfunction from zero tappet lash. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-009` — metallurgy_heat_treatment (`ENCYC`)
- **DON'T:** DO NOT specify thermal heat treatment to strengthen pure copper, pure aluminum, or non-heat-treatable alloys such as low-carbon steel.
- **WHEN:** Strengthening processes for pure copper, pure aluminum, or low-carbon steel alloys not amenable to heat treatment.
- **WHY:** Pure copper and pure aluminum can be strengthened only via work hardening (dislocation generation and movement during plastic deformation), and alloys like low-carbon steel cannot be strengthened by thermal heat treatment.
- **PROOF:** Non-amenability of pure copper, pure aluminum, and low-carbon steel to strengthening heat treatment ([source](https://en.wikipedia.org/wiki/Work_hardening))

### `METAL-010` — pressure_vessels_and_pipelines (`ENCYC`)
- **DON'T:** NEVER assume removing external applied loads protects hydrogen-charged high-strength steels in pressure vessels or pipelines when residual tensile stress remains, nor equate high-strength steel resistance with mid-strength steel.
- **WHEN:** High-strength steels in gaseous dihydrogen pressure vessels/pipelines or aqueous corrosion near room temperature carrying manufacturing residual stress.
- **WHY:** Hydrogen embrittlement requires only diffusible hydrogen plus mechanical stress—applied or residual—and higher-strength steels are intrinsically more susceptible to crack initiation and propagation than mid-strength steels.
- **PROOF:** Hydrogen-assisted cracking (HIC) under residual stress in high-strength steels. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-011` — steel_heat_treatment (`ENCYC`)
- **DON'T:** DO NOT heat steel to 700 °C or above in atmospheres containing oxygen or hydrogen when surface hardness must be retained.
- **WHEN:** Heating steel to 700 °C or above in contact with gases containing oxygen or hydrogen.
- **WHY:** Carbon reacts at the steel surface with O2- or H2-bearing gases, driving outward interstitial carbon diffusion and dissolving internal carbides; removing hard carbide phases softens the gas-exposed surface.
- **PROOF:** High-temperature surface decarburization softening of steel (>= 700 °C) ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-012` — structural_mechanics_stress_concentration (`ENCYC`)
- **DON'T:** DO NOT leave holes, grooves, notches, sharp fillets, nicks, or scratches unmitigated in brittle structural components subjected to tensile loading.
- **WHEN:** Brittle materials under tensile load where geometric irregularities or surface damage interrupt stress flow (e.g., circular hole in an infinite plate under uniaxial stress has Kt = 3).
- **WHY:** Discontinuities concentrate local stress well above nominal far-field stress; because brittle materials cannot plastically yield to redistribute peak stress, they fracture directly at the stress concentration.
- **PROOF:** Brittle fracture at tensile stress raisers (e.g., uniaxial circular hole Kt = 3) ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-014` — surface_finishing_and_pickling (`ENCYC`)
- **DON'T:** NEVER perform poorly controlled electroplating, acid pickling/etching/cleaning, or excessive cathodic protection on stressed high-strength steels without preventing atomic hydrogen uptake.
- **WHEN:** Electroplating, acid pickling/etching/cleaning, or aqueous cathodic protection of high-strength steels near room temperature.
- **WHY:** Electrochemical reactions generate atomic hydrogen directly at the metal surface, which dissolves rapidly into the lattice at room temperature and combines with residual or applied stress to trigger brittle cracking.
- **PROOF:** Hydrogen embrittlement failure caused by electrochemical atomic hydrogen charging. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-015` — thermal_dimensional_engineering (`ENCYC`)
- **DON'T:** DO NOT treat the coefficient of linear thermal expansion as constant across large temperature changes.
- **WHEN:** Dimensional, strain, or clearance calculations spanning large temperature changes (outside phase transitions).
- **WHY:** While nearly constant over small temperature changes, higher thermal energy over larger temperature rises weakens intermolecular forces and allows greater atomic displacement, causing the thermal expansion coefficient to increase with temperature.
- **PROOF:** Non-linear temperature-dependent increase in linear thermal expansion coefficient ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-016` — thermal_phase_metallurgy (`ENCYC`)
- **DON'T:** DO NOT assume monotonic length, area, and volume expansion with rising temperature across material phase transitions.
- **WHEN:** Heating or cooling metals or materials through phase transitions.
- **WHY:** Monotonic thermal expansion driven by increased average molecular kinetic energy and weaker intermolecular forces applies outside phase transitions, where phase changes disrupt monotonic size and density scaling.
- **PROOF:** Non-monotonic dimensional and density behavior across phase transitions ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-017` — tribology_and_machining (`ENCYC`)
- **DON'T:** NEVER run metal-on-metal sliding surfaces under high compressive contact force with inadequate lubrication.
- **WHEN:** Sliding metal contacts subjected to high compressive normal force without adequate lubrication.
- **WHY:** Friction and solid-state adhesion cause subsurface crystal structure to slip and tear, gouging or chipping the substrate while transferring balled-up or friction-welded lumps onto the mating surface.
- **PROOF:** Adhesive galling, subsurface crystal tearing, and friction welding of sliding metal surfaces. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-022` — welding_and_thermal_cycles (`ENCYC`)
- **DON'T:** NEVER ignore differential cooling contraction across localized weld heat zones or rigid part fixturing during welding.
- **WHEN:** Weldments subjected to localized welding heat where expansion is absorbed by molten metal or part placement constraints, followed by uneven cooling.
- **WHY:** Because areas of the weldment cool and contract by different amounts after expansion was accommodated while molten or constrained, permanent unintended residual stresses remain after cooling and can cause premature structural failure.
- **PROOF:** Premature structural failure from locked-in weldment residual stresses. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-023` — welding_metallurgy (`ENCYC`)
- **DON'T:** NEVER weld steels or hydrogen-susceptible alloys (Fe, Ni, Ti, Co, Pd) using damp welding rods or allow moisture to contact the molten weld pool.
- **WHEN:** Arc or fusion welding of steels, iron, nickel, titanium, cobalt, or palladium alloys with damp electrodes or moisture exposure while molten.
- **WHY:** Moisture during welding introduces atomic (diffusible) hydrogen into the molten and solidifying metal; once absorbed, hydrogen lowers the stress required for cracks to initiate and propagate under cooling residual stress.
- **PROOF:** Hydrogen-induced cracking (HIC) / hydrogen embrittlement from damp welding consumables. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

## Tier A — Empirical Failure Modes & Postmortems (56)

### `METAL-044` — co2_laser_back_reflection_resonator (`PRIMARY`)
- **DON'T:** NEVER fire a CO2 laser perpendicular to copper or aluminium workpieces without tilting the processing head off-normal.
- **WHEN:** When cutting or engraving copper, copper-coated substrates (such as 2mm copper-coated alumina), or aluminium with a CO2 laser where absorption is only ~1-2%.
- **WHY:** At the CO2 laser wavelength, copper and aluminium absorb only 1-2% of incident energy and reflect the remainder; an untilted processing head funnels specularly reflected radiation straight back into the laser resonator, risking resonator damage and hazardous stray reflections while leaving insufficient absorbed energy to melt through.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' analyzing Universal PLS6.150D CO2 laser cutting of 2mm copper-coated alumina (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-045` — laser_cutting_aluminum_oxygen_assist (`PRIMARY`)
- **DON'T:** DO NOT use oxygen assist gas or steel power benchmarks when laser cutting aluminium.
- **WHEN:** When laser cutting aluminium where molten metal in the kerf contacts the assist gas jet, and when sizing required laser wattage against steel cut parameters.
- **WHY:** Molten aluminium reacts with oxygen to form a ceramic oxide that clogs the cut kerf instead of blowing clear. Switching to an inert process gas like nitrogen avoids ceramic clogging, but forfeits oxygen's exothermic melting assist while reflective and thermal power losses remain higher than in steel, causing underpowered CO2 lasers to fail to penetrate.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' detailing aluminium process-gas and power failure modes on CO2 laser systems (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-046` — cnc_workholding_projectile_hazard (`PRIMARY`)
- **DON'T:** NEVER machine a compact steel workpiece under marginal clamping force or leave bystanders unshielded within 20 feet of an open setup.
- **WHEN:** When milling or machining small, dense metal stock (such as a 1x1x3 inch steel block) in an unenclosed machine tool setup.
- **WHY:** Insufficient clamping force lets cutting loads break the part free and accelerate the rigid steel mass across the shop at baseball-pitch velocity, creating a lethal head-height projectile hazard 20+ feet away unlike a local circular-saw blade.
- **PROOF:** HN practitioner eyewitness report (jjk166): an operator failed to clamp a ~1x1x3 steel block with sufficient force, launching it across the machine shop at baseball-pitch speed and missing jjk166's head by ~6 inches. ([source](https://news.ycombinator.com/item?id=27645605))

### `METAL-047` — hydrogen_embrittlement_hydride_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT rely on ex-situ post-charging diffraction or assume stainless steel is immune to hydride formation when diagnosing hydrogen embrittlement.
- **WHEN:** When characterizing hydrogen-induced degradation in stainless steel subjected to electrochemical hydrogen charging.
- **WHY:** Elevated hydrogen chemical potential during electrochemical charging combined with low defect formation energy of hydrogen interstitials induces phase instability and forms metastable hydrides that decompose outside the charging environment; ex-situ analysis misses these transient phases and misidentifies the embrittlement causation.
- **PROOF:** In-situ real-time diffraction in "Exploring Hydride Formation in Stainless Steel Revisits Theory of Hydrogen Embrittlement" revealed metastable hydrides forming in stainless steel despite its conventional classification as non-hydride-forming. ([source](http://arxiv.org/abs/2209.09516v1))

### `METAL-048` — welding_residual_stress_fatigue (`PRIMARY`)
- **DON'T:** NEVER calculate mode I fatigue crack propagation life of flawed welded joints carrying tensile residual stresses using low cyclic stress ratio (R = 0.1) base-metal curves.
- **WHEN:** When assessing remaining fatigue life of welded structures containing tensile residual stresses under low external R-ratio cyclic loading.
- **WHY:** Tensile welding residual stress introduces a positive residual stress intensity factor Kres that continuously elevates the local crack-tip stress ratio Rlocal and eliminates crack closure, accelerating mode I crack growth under external R = 0.1 loading to match residual-stress-free material solicited at high stress ratio (R = 0.7), making R > 0.5 curves necessary per BS7910.
- **PROOF:** CT-RES specimen contour-method and weight-function testing in "A new experimental method to study the influence of welding residual stresses on fatigue crack propagation" showed R = 0.1 welded specimens matched R = 0.7 as-machined crack growth rates. ([source](http://arxiv.org/abs/1709.06942v1))

### `METAL-049` — stainless_steel_galling_wear (`PRIMARY`)
- **DON'T:** DO NOT mate unoxidised 316L stainless steel in unlubricated sliding contact even at low normal stresses around 4.2 MPa assuming mild wear.
- **WHEN:** When operating unlubricated 316L stainless steel sliding interfaces or valve seats under ambient conditions at normal stresses >= 4.2 MPa.
- **WHY:** Bare unoxidised 316L forms strong adhesive junctions that grow via wedge growth and flow into sheared multilayered prows while inducing strain-induced martensite in a nanocrystalline tribologically affected zone (TAZ); without an oxide film to lower adhesion, ASTM G196 tests at 4.2 MPa suffer 14% galled area and 780 um Rt depth versus 1.2% and 26 um on PWR-water pre-oxidised 316L.
- **PROOF:** ASTM G196 galling comparison in "The Interaction of Galling and Oxidation in 316L Stainless Steel" measured 14% galled area and Rt = 780 um on unoxidised 316L vs. 1.2% and Rt = 26 um after 850 h PWR-water oxidation at 4.2 MPa. ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-050` — austenitic_steel_hydrogen_embrittlement (`PRIMARY`)
- **DON'T:** NEVER place cast-and-annealed 304L stainless steel into hydrogen service without thermomechanical homogenization treatment to eliminate delta-ferrite chemical gradients.
- **WHEN:** When fabricating or selecting 304L (18 wt.% Cr, 8-10 wt.% Ni) austenitic stainless steel components for hydrogen-bearing environments.
- **WHY:** Cast-and-annealed 304L retains delta ferrite surrounded by chemically inhomogeneous gamma matrix (~2 wt.% higher Cr and ~2 wt.% lower Ni near delta), which destabilizes austenite under plastic strain into alpha' martensite and concentrates hydrogen at gamma-alpha' interfaces, causing severe ductility loss compared to homogenized CA-TMT or fully austenitic LPBF 304L.
- **PROOF:** Electrochemical hydrogen pre-charging tensile tests in "Comparative study of hydrogen embrittlement resistance between additively and conventionally manufactured austenitic stainless steels" showed severe ductility loss in CA 304L driven by delta-ferrite-linked alpha' martensite. ([source](http://arxiv.org/abs/2004.00085v1))

### `METAL-051` — additive_manufacturing_316l_anisotropy (`PRIMARY`)
- **DON'T:** DO NOT assume annealing, hot isostatic pressing (HIP), or cold working restores conventional 316L ambient ductility or isotropy in LPBF-printed 316L stainless steel.
- **WHEN:** When qualifying laser powder-bed fusion (LPBF) 316L parts for ambient-temperature structural loading across X and Z build orientations.
- **WHY:** All four LPBF post-processing conditions (as-built, annealed, HIP, and HIP plus 30% cold work) exhibit notably lower uncharged ambient ductility than conventionally manufactured 316L and preserve build-direction anisotropy—higher yield strength along X versus higher ductility along Z—invalidating isotropic conventional handbook values.
- **PROOF:** Uniaxial tensile characterization in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining" across AB, ANN, HIP, and HIP+30% CW conditions. ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-052` — cryogenic_hydrogen_embrittlement_316l (`PRIMARY`)
- **DON'T:** DO NOT use room-temperature hydrogen-charged tensile parity to predict cryogenic (-50 C) embrittlement resistance between conventional and HIP LPBF 316L.
- **WHEN:** When selecting 316L stainless steel processing routes for sub-zero (-50 C) hydrogen-exposed pressure or structural components.
- **WHY:** While hydrogen-charged AM and conventionally manufactured (CM) 316L show similar ductility at ambient temperature, cooling to -50 C triggers far higher strain-induced martensite formation in CM 316L; HIP AM 316L resists martensitic transformation and retains nearly double the ductility of CM 316L, and even 30% cold-worked AM 316L matches CM ductility at 2x yield strength.
- **PROOF:** Low-temperature (-50 C) hydrogen-charged tensile and Feritscope measurements in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining". ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-053` — cnc_chatter_transfer_learning (`PRIMARY`)
- **DON'T:** DO NOT transfer supervised chatter classifiers built on FFT, PSD, ACF, WPT, or EEMD features across turning and milling configurations without expert re-tagging.
- **WHEN:** When deploying automated ML chatter detection across different workpiece-machine-tool combinations or switching between turning and milling.
- **WHY:** Time-frequency chatter features depend strongly on machine-specific cutting configurations and lack universality across machining processes; unlike Topological Data Analysis (TDA) or Discrete Time Warping (DTW), transferring time-frequency pipelines fails without manual pre-processing and expert-labeled retraining data for each new setup.
- **PROOF:** Cross-process turning and milling transfer benchmarks in "Transfer Learning for Autonomous Chatter Detection in Machining" comparing FFT/PSD/ACF/WPT/EEMD against TDA and DTW. ([source](http://arxiv.org/abs/2204.05400v1))

### `METAL-054` — sem_embrittlement_ml_validation (`PRIMARY`)
- **DON'T:** NEVER validate SEM micrograph classifiers for hydrogen embrittlement using random image-level splits when multiple micrographs come from the same specimen region.
- **WHEN:** When training and evaluating machine learning models (CNNs or texture classifiers) to detect hydrogen-charged vs. as-received steels from SEM micrographs.
- **WHY:** Splitting images from the same spatial region across train and test sets leaks shared local morphology and imaging artifacts, inflating accuracy; under leakage-safe Leave-One-Region-Out (LORO) evaluation on small cohorts (14 regions, 31 images), simple LBP+SVM (0.79 balanced accuracy, p = 0.008) outperforms deep CNNs and self-supervised embeddings.
- **PROOF:** Leave-One-Region-Out cross-validation and 500-sample group permutation testing in "Leakage-Safe Machine Learning for Hydrogen Embrittlement Detection in 316L Stainless Steel: A Region-Held-Out Evaluation of Texture and Deep Features in SEM Micrographs". ([source](http://arxiv.org/abs/2609.28567v1))

### `METAL-055` — turning_chatter_stochastic_dynamics (`PRIMARY`)
- **DON'T:** DO NOT rely on fixed signal-threshold rules or standard ML chatter classifiers calibrated on deterministic turning models when cutting coefficients fluctuate stochastically.
- **WHEN:** When monitoring turning operations governed by nonlinear delay differential dynamics with uncertain or stochastic cutting coefficients.
- **WHY:** Machining chatter obeys nonlinear delay differential equations where stochastic variations in the cutting coefficient shift waveform amplitudes and disrupt threshold metrics; typical ML features fail to transfer from deterministic stability diagrams to stochastic cutting unless invariant attractor geometry is extracted via Takens embedding and Topological Data Analysis persistence diagrams.
- **PROOF:** Deterministic-to-stochastic turning chatter classification tests (97% deterministic baseline) in "Chatter Classification in Turning Using Machine Learning and Topological Data Analysis". ([source](http://arxiv.org/abs/1804.02261v1))

### `METAL-056` — aluminum_fatigue_crack_fluctuations (`PRIMARY`)
- **DON'T:** DO NOT model short-timescale fatigue crack growth fluctuations in ductile polycrystalline alloys like 7075-T6 aluminum as memoryless uncorrelated noise.
- **WHEN:** When predicting short-timescale crack-advance increment statistics in 7075-T6 aluminum or polycrystalline alloys for structural damage prognosis.
- **WHY:** Karhunen-Loeve decomposition of 7075-T6 fatigue data shows that microstructural heterogeneity induces strong temporal correlations in crack growth fluctuations over short timescales before decorrelating at larger scales; assuming white-noise independence across all scales misrepresents intermittent crack bursts.
- **PROOF:** Karhunen-Loeve decomposition of 7075-T6 aluminum fatigue test data in "Correlation regimes in fluctuations of fatigue crack growth". ([source](http://arxiv.org/abs/cond-mat/0504530v1))

### `METAL-057` — fractography_striation_crack_rate (`PRIMARY`)
- **DON'T:** NEVER back-calculate macroscopic fatigue crack growth rates in aluminum alloys solely from average post-mortem SEM striation spacing.
- **WHEN:** When performing post-mortem SEM fractography to reconstruct crack propagation velocity in crystalline alloys such as Al 5005.
- **WHY:** Fatigue crack propagation in Al 5005 proceeds via intermittent, avalanche-like jumps whose step sizes follow fat-tailed distributions; while striation spacing distributions can match jump-size statistics, average striation spacing fails to correlate with macroscopic crack growth rate, causing erroneous failure-rate reconstructions.
- **PROOF:** Macroscale crack-tip tracking paired with post-mortem SEM striation measurements in Al 5005 in "Striation lines in intermittent fatigue crack growth in an Al alloy". ([source](http://arxiv.org/abs/2305.07460v1))

### `METAL-058` — cnc_finish_machining_sle (`PRIMARY`)
- **DON'T:** DO NOT select CNC finish-machining spindle speeds and depths of cut using Stability Lobe Diagrams (SLD) alone without evaluating Surface Location Error (SLE).
- **WHEN:** When programming finish-milling or cutting parameters inside chatter-free SLD pockets where tight dimensional tolerance and surface finish are required.
- **WHY:** Eliminating regenerative chatter via SLD stability boundaries does not eliminate forced vibration in the angle-varying delay differential machining system; forced vibrations inside stable SLD zones still generate significant Surface Location Error (SLE) and surface roughness, causing dimensional out-of-tolerance parts.
- **PROOF:** Angle-varying DDE semi-discretization and lifting analysis in "Unified and Efficient Analysis of Machining Chatter and Surface Location Error". ([source](http://arxiv.org/abs/2601.03819v1))

### `METAL-059` — hydrogen_fatigue_trapping_kinetics (`PRIMARY`)
- **DON'T:** DO NOT extrapolate hydrogen-assisted fatigue crack growth rates across cyclic loading frequencies or treat non-fracture carbide traps as embrittlement accelerators.
- **WHEN:** When designing hydrogen-resistant alloys or interpreting fatigue crack growth tests under stress-assisted multi-trap hydrogen diffusion.
- **WHY:** Fatigue crack growth under hydrogen is governed by the dimensionless ratio of loading frequency to effective hydrogen diffusivity rather than total hydrogen content alone; additionally, increasing the density of benign carbide traps not participating in the fracture process sequesters hydrogen away from the cohesive zone and reduces crack growth rates.
- **PROOF:** Multi-trap stress-assisted diffusion and cohesive zone modeling in "Cohesive zone modelling of hydrogen assisted fatigue crack growth: the role of trapping". ([source](http://arxiv.org/abs/2204.07079v1))

### `METAL-060` — gamma_tial_thermal_fatigue_threshold (`PRIMARY`)
- **DON'T:** DO NOT assume higher fatigue crack growth rates at 750 C in gamma-TiAl 4522XD imply a lower Delta K_th threshold or linear interpolation under thermal cycling.
- **WHEN:** When modeling flight-cycle fatigue crack growth of cast and HIP'ed gamma-TiAl 4522XD turbine blades cycling between 400 C and 750 C.
- **WHY:** Although gamma-TiAl 4522XD propagates cracks faster at 750 C than at 400 C once growing, its threshold Delta K_th is paradoxically higher at 750 C; furthermore, thermal excursions between 400 C and 750 C induce crack growth retardation during both heating and cooling, invalidating monotonic isothermal damage summation.
- **PROOF:** Variable-temperature fatigue crack experiments on cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-061` — gamma_tial_microstructural_notch_transition (`PRIMARY`)
- **DON'T:** DO NOT apply macroscopic continuum notch-fatigue initiation laws to gamma-TiAl 4522XD defects <= 0.6 mm or assume constant trans-lamellar cracking across colony boundaries.
- **WHEN:** When evaluating small surface notches (<= 0.6 mm) or rising crack-tip plastic zones in cast and HIP'ed gamma-TiAl 4522XD components.
- **WHY:** At notch lengths <= 0.6 mm, failure shifts from notch-root dominance to intrinsic microstructural initiation sites at stresses near the bulk failure stress, and once the crack-tip plastic zone exceeds the lamellar colony size, fracture transitions from trans-lamellar to mixed trans-, inter-, and intra-lamellar cracking.
- **PROOF:** Notch-size and fractographic plastic-zone transitions observed in cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-062` — hydrogen_embrittlement_grain_boundaries (`PRIMARY`)
- **DON'T:** NEVER evaluate load-bearing polycrystalline alpha-iron components for hydrogen-embrittlement resistance using static grain-boundary cohesion alone without accounting for dislocation-grain-boundary reactions.
- **WHEN:** Polycrystalline alpha-iron components operating under load-bearing conditions in hydrogen-containing environments where lattice dislocations interact with hydrogen-segregated grain boundaries.
- **WHY:** Dislocation impingement and emission on a grain boundary locally transform it into an activated, more disordered atomistic structure and introduce a local stress concentration; when hydrogen atoms are segregated to that boundary, this activation greatly facilitates grain-boundary decohesion and leads to premature fracture.
- **PROOF:** Hydrogen embrittlement controlled by reaction of dislocation with grain boundary in alpha-iron (arXiv 2018-03-01, atomistic modeling of alpha-iron grain boundaries across varying hydrogen concentrations). ([source](http://arxiv.org/abs/1803.00287v2))

### `METAL-063` — stainless_galling_surface_state (`PRIMARY`)
- **DON'T:** DO NOT run freshly machined, unoxidised 316L stainless steel in unlubricated sliding contact even at 4.2 MPa normal stress expecting low adhesive wear.
- **WHEN:** 316L stainless steel mating surfaces under ambient sliding contact (ASTM G196 regime) without a pre-formed passive or PWR oxide layer.
- **WHY:** Without an oxide barrier to reduce surface adhesion, 316L undergoes severe wedge growth and flow, folding multilayered prows ahead of the adhesive junction and tearing deep troughs via successive shear failure—yielding 14% galled area and 780 um Rt roughness at 4.2 MPa instead of 1.2% and 26 um when oxidised.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (ASTM G196 testing of unoxidised vs. 850 h PWR-oxidised 316L at 4.2 MPa: 14% galled area and Rt = 780 um unoxidised vs. 1.2% and Rt = 26 um oxidised). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-064` — stainless_galling_subsurface_damage (`PRIMARY`)
- **DON'T:** DO NOT assume sliding-induced galling damage on 316L stainless steel stays shallow or preserves a ductile austenitic subsurface microstructure.
- **WHEN:** 316L stainless steel components undergoing wedge-flow galling under normal stresses from 4.2 MPa upward in either unoxidised or oxidised states.
- **WHY:** Wedge-flow galling imposes intense subsurface shear directly beneath the contact interface, generating a heavily sheared nanocrystalline tribologically affected zone (TAZ) in which austenite transforms into brittle strain-induced martensite alongside successive trough shear failure.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (characterization of ASTM G196 316L galling scars showing a nanocrystalline tribologically affected zone with strain-induced martensite beneath sheared multilayered prows). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-065` — dissimilar_metal_weld_pwht (`PRIMARY`)
- **DON'T:** DO NOT apply post-weld heat treatment (PWHT) to a 2.25Cr-1Mo / Alloy 82 dissimilar metal weld assuming fusion-boundary chemistry and hardness remain unchanged.
- **WHEN:** Narrow-gap gas tungsten arc welds (NG-GTAW) joining 2.25Cr-1Mo low-alloy steel pipes to stainless steel using nickel-based Alloy 82 filler during thermal PWHT.
- **WHY:** Differences in matrix phase and alloy chemistry between 2.25Cr-1Mo steel and Alloy 82 create a large chemical potential gradient for carbon; because carbon is mobile at PWHT temperatures, it migrates across the fusion boundary and drives steep gradients in composition, hardness, and microstructure at the fusion line.
- **PROOF:** "Microstructural evolution of a low-alloy steel / nickel superalloy dissimilar metal weld during post-weld heat treatment" (NG-GTAW 2.25Cr-1Mo to Alloy 82 fusion-line composition, hardness, and microstructure gradient measurements as-welded vs. post-PWHT). ([source](http://arxiv.org/abs/1911.12223v1))

### `METAL-066` — austenitic_weld_tgciscc (`PRIMARY`)
- **DON'T:** DO NOT rely on grain boundary character engineering (controlling GB type) to prevent or arrest transgranular chloride-induced stress corrosion cracking in arc-welded 304L.
- **WHEN:** Arc-welded 304L austenitic stainless steel exposed to chloride-induced stress corrosion cracking environments under sustained mechanical stress.
- **WHY:** Measurements across >300 grains show grain boundary type plays no significant role in TGCISCC behavior or susceptibility; cracks propagate both hard-to-soft (mechanically) and soft-to-hard, arresting at soft-to-hard boundaries only when mechanical stress, crystallographic orientation, and crack-tip corrosion are all insufficient.
- **PROOF:** "Crystallographic effects on transgranular chloride-induced stress corrosion crack propagation of arc welded austenitic stainless steel" (EBSD and FEA across >300 grains along TGCISCC crack paths in arc-welded 304L). ([source](http://arxiv.org/abs/2204.14238v1))

### `METAL-067` — cold_worked_stainless_sensitization (`PRIMARY`)
- **DON'T:** DO NOT extrapolate unstrained sensitization curves or assume degree of sensitization (DOS) varies monotonically with strain or temperature in AISI 304.
- **WHEN:** AISI 304 austenitic stainless steel subjected to uniaxial tensile pre-strain (forming, stretching, or cold work) before thermal sensitization exposure.
- **WHY:** Uniaxial tensile strain produces Deformation-Induced Martensite (DIM), which competes with conventional sensitization mechanisms and transforms into tempered martensite (alpha + Fe3C) at elevated temperatures—causing non-monotonous reversals between rapid sensitization and desensitization.
- **PROOF:** "Understanding the Effect of Uniaxial Tensile Strain on the Early Stages of Sensitization in AISI 304 Austenitic Stainless Steel" (DL-EPR, XRD, and SEM study revealing non-monotonous DOS variation via DIM transformation to alpha + Fe3C). ([source](http://arxiv.org/abs/1403.1754v1))

### `METAL-068` — dissimilar_alloy_ded_cracking (`PRIMARY`)
- **DON'T:** DO NOT directly fusion-weld or DED-grade SS316L stainless steel into Cu-bearing Monel400 without inserting a Ni-enriched intermediate transition layer.
- **WHEN:** Directed energy deposition (DED) or fusion joining of Fe-alloy SS316L directly to Cu-containing Monel400 alloys.
- **WHY:** Severe Cu microsegregation during solidification leaves an interdendritic Cu-rich liquid film at the end of solidification that cannot support thermal contraction stresses and causes hot cracking; grading Ni concentration (such as 55/45 wt% SS316L/Ni) eliminates this terminal cracking path.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (DED multi-layer SS316L-Ni-Monel400 trials and crack-free SS316L to 55/45 wt% SS316L/Ni to Monel400 FGM fabrication). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-069` — fgm_solidification_cracking_modeling (`PRIMARY`)
- **DON'T:** DO NOT screen Fe-to-Cu functionally graded weld paths for hot cracking using equilibrium phase diagrams alone without Scheil-type microsegregation modeling.
- **WHEN:** Designing multi-alloy functionally graded material (FGM) transition paths between Fe-based steels and Cu-containing alloys for DED or fusion processing.
- **WHY:** Pure equilibrium models ignore non-equilibrium solute partitioning during rapid solidification, missing the interdendritic Cu-rich terminal liquid film responsible for hot cracking; a hybrid Scheil-equilibrium criterion is required to predict crack-free compositional paths.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (formulation and DED validation of a hybrid Scheil-equilibrium hot cracking criterion for the SS316L-Ni-Monel400 system). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-070` — irradiated_stainless_iascc (`PRIMARY`)
- **DON'T:** DO NOT assess intergranular stress corrosion cracking risk in irradiated 304L solely from macroscopic stress without evaluating GB normal orientation and slip transmission.
- **WHEN:** Proton- or neutron-irradiated 304L austenitic stainless steel operating under tensile stress in Pressurized Water Reactor (PWR) environments.
- **WHY:** 3D microstructural reconstruction and crystal-plasticity simulations show IASCC initiates preferentially on grain boundaries whose normals align with the loading axis and that exhibit low Luster-Morris slip transmission parameters—where blocked slip across the boundary concentrates local intergranular stress to trigger cracking.
- **PROOF:** "A micromechanical analysis of intergranular stress corrosion cracking of an irradiated austenitic stainless steel" (3D serial-sectioning EBSD + FFT crystal plasticity on proton-irradiated 304L tested in PWR water). ([source](http://arxiv.org/abs/2012.10198v1))

### `METAL-071` — stainless_adhesive_wear_threshold (`PRIMARY`)
- **DON'T:** DO NOT design unlubricated 304L/316L stainless steel valve or sliding interfaces at 50 MPa compressive stress assuming adhesive galling requires near-yield contact loads.
- **WHEN:** Cobalt-free 304L and 316L stainless steel sliding components (such as PWR valve internals) operating under compressive loads around 50 MPa or higher.
- **WHY:** Exploiting the 2 wt% Mn difference between 304L and 316L reveals that intense interfacial shear stresses and adhesive metal transfer already activate during galling at compressive stresses as low as 50 MPa, initiating adhesive wear far below bulk yield thresholds.
- **PROOF:** "Adhesive Transfer operates during Galling" (2 wt% Mn compositional tracing across 304L vs. 316L galling couples demonstrating large shear stresses and adhesive transfer at 50 MPa compressive stress). ([source](http://arxiv.org/abs/2205.14231v2))

### `METAL-072` — explosion_welding_residual_stress (`PRIMARY`)
- **DON'T:** NEVER deploy explosion-welded Ti/stainless-steel or Nb/stainless-steel transition joints in 2 K cryogenic service as-welded without post-weld thermal tempering.
- **WHEN:** Bimetallic Ti+SS and Nb+SS transition elements fabricated by explosion welding for 2 K cryogenic and ultra-high-vacuum (4.6e-9 atm-cc/sec) operation.
- **WHY:** Even when explosion-welded joints pass helium leak checks at 4.6e-9 atm-cc/sec, neutron diffraction shows they retain ~1000 MPa of locked-in residual stress across the Ti, Nb, and stainless steel; thermal tempering is mandatory to relax these internal stresses so the joint becomes serviceable.
- **PROOF:** "Recent advances in Ti and Nb explosion welding with stainless steel for 2K operating (ILC Program)- To the proceedings of LCWS11" (neutron diffraction measurement of ~1000 MPa residual stress in leak-tight Ti+SS and Nb+SS explosion-welded joints). ([source](http://arxiv.org/abs/1201.3472v1))

### `METAL-073` — hydrogen_assisted_fracture_modeling (`PRIMARY`)
- **DON'T:** DO NOT model plastic deformation or void-driven fracture in hydrogen-exposed austenitic stainless steel using hydrogen-free critical resolved shear stress parameters.
- **WHEN:** Austenitic stainless steel crystals or grains undergoing plastic deformation in hydrogen-charging or hydrogen-induced stress corrosion cracking regimes.
- **WHY:** Hydrogen atoms interact directly with ensembles of moving dislocations via the Hydrogen Enhanced Localised Plasticity (HELP) mechanism, altering critical resolved shear stress and changing the mechanical properties of the material bounding embedded voids, thereby accelerating void growth prior to fracture.
- **PROOF:** "Modelling hydrogen induced stress corrosion cracking in austenitic stainless steel" (ABAQUS crystal-plasticity UMAT incorporating HELP hydrogen-dislocation interactions validated against void-growth experimental data). ([source](http://arxiv.org/abs/1910.07915v1))

### `METAL-074` — low_background_vessel_welding (`PRIMARY`)
- **DON'T:** DO NOT weld low-radiation-background stainless steel pressure vessels using standard commercial welding rods instead of screened low-60Co consumables.
- **WHEN:** Fabricating pressure vessels for deep-underground rare-event (dark matter or neutrinoless double-beta-decay) detectors requiring <= 1 mBq/kg 60Co activity.
- **WHY:** Standard stainless steel stock and commercial welding consumables contain anthropogenic 60Co radioactivity that overwhelms rare-event detector sensitivity; both the vessel plate (custom or nuclear-grade stainless steel) and matching welding rods must be custom-produced and verified at <= 1 mBq/kg 60Co.
- **PROOF:** "Low Background Stainless Steel for the Pressure Vessel in the PandaX-II Dark Matter Experiment" (PandaX-II pressure vessel fabrication using custom CISRI/TISCO low-background stainless steel and welding rods at <= 1 mBq/kg 60Co). ([source](http://arxiv.org/abs/1609.07515v1))

### `METAL-075` — laser_machining_nonthermal_melting (`PRIMARY`)
- **DON'T:** DO NOT model ultrafast laser machining of austenitic stainless steel using only lattice-heating melting criteria or ground-state interatomic potentials.
- **WHEN:** When irradiating austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) on sub-picosecond timescales near ~1.4 eV/atom (Te ~ 10,000 K).
- **WHY:** Extreme electronic excitation directly alters the interatomic potential, triggering nonthermal lattice collapse on sub-picosecond timescales before electron-phonon coupling transfers heat to the atomic lattice.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): hybrid DFTB/transport-MC/Boltzmann modeling identifies nonthermal lattice collapse at Te ~ 10,000 K (~1.4 eV/atom) on sub-picosecond timescales without atomic heating. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-076` — ultrafast_thermal_ablation_threshold (`PRIMARY`)
- **DON'T:** NEVER assume austenitic stainless steel remains solid below the ~1.4 eV/atom nonthermal collapse dose during picosecond-scale laser pulses.
- **WHEN:** When laser pulse durations reach picosecond timescales in austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) at absorbed doses around ~0.45 eV/atom.
- **WHY:** Electron-phonon coupling transfers energy from excited electrons to the lattice over picosecond timescales, inducing conventional thermal melting at ~0.45 eV/atom—less than one-third the dose required for sub-picosecond nonthermal melting.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): thermal melting occurs at ~0.45 eV/atom via electron-phonon coupling on picosecond timescales, versus ~1.4 eV/atom for sub-picosecond nonthermal melting. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-077` — excited_electron_thermophysical_properties (`PRIMARY`)
- **DON'T:** DO NOT use equilibrium or room-temperature constants for electronic heat capacity, thermal conductivity, and electron-phonon coupling in laser-machining simulations of stainless steel.
- **WHEN:** When simulating intense electronic excitation in austenitic stainless steel where electronic temperature Te rises up to ~25,000 K.
- **WHY:** Electronic heat capacity, thermal conductivity, and electron-phonon coupling vary strongly with electronic temperature up to Te ~ 25,000 K; holding them constant corrupts energy partitioning between electrons and lattice and mispredicts melting onset.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): quantitative mapping up to Te ~ 25,000 K demonstrates strong electron-temperature dependence in electronic heat capacity, thermal conductivity, and electron-phonon coupling. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-078` — sliding_contact_martensite_pathway (`PRIMARY`)
- **DON'T:** NEVER assume hydrostatic compression ahead of a sliding asperity directly promotes alpha'-martensite formation in 316H austenitic stainless steel.
- **WHEN:** Under localized sliding frictional contact on 316H stainless steel where compressive hydrostatic stress develops ahead of the moving asperity.
- **WHY:** Hydrostatic compression ahead of the contact suppresses alpha'-martensite nucleation and favors the gamma -> epsilon transformation; alpha' only forms after lateral sliding relieves hydrostatic constraint and introduces shear strain to drive epsilon -> alpha'.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): in-situ synchrotron X-ray nanodiffraction and FEM show hydrostatic compression retains epsilon-martensite while lateral sliding drives sequential gamma -> epsilon -> alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-079` — unconstrained_pileup_direct_alpha_prime (`PRIMARY`)
- **DON'T:** DO NOT extrapolate subsurface epsilon-martensite phase retention to raised pile-up material along a sliding wear track in 316H stainless steel.
- **WHEN:** During sliding wear or scratching of 316H austenitic stainless steel where displaced material piles up unconstrained above the free surface.
- **WHY:** Unlike constrained subsurface zones that retain epsilon-martensite under persistent hydrostatic pressure, unconstrained pile-up above the surface lacks compressive confinement and transforms directly from gamma-austenite to alpha'-martensite.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): spatially resolved nanodiffraction maps confirm epsilon-martensite is retained under hydrostatic constraint whereas unconstrained pile-up transforms directly to alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-080` — tribolayer_matrix_dislocation_hardening (`PRIMARY`)
- **DON'T:** DO NOT treat alpha'-martensite formation inside a 316H stainless steel tribolayer as mechanically decoupled from the surrounding austenite matrix.
- **WHEN:** When sliding contact or machining-induced shear drives alpha'-martensite formation in 316H austenitic stainless steel tribolayers.
- **WHY:** Forming alpha'-martensite requires plastic accommodation in the adjacent gamma-austenite, generating elevated dislocation density around alpha' zones and altering local work-hardening and surface mechanical properties relative to the bulk.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): synchrotron nanodiffractometry reveals elevated dislocation density in gamma-austenite immediately adjacent to alpha'-martensite. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-081` — galling_hardfacing_alloy_selection (`PRIMARY`)
- **DON'T:** NEVER substitute iron-based austenitic alloys for epsilon-martensite-forming cobalt-based hardfacing alloys in severe galling-critical sliding contacts.
- **WHEN:** When selecting hardfacing or wear-resistant surface alloys for high-load sliding contacts susceptible to adhesive galling.
- **WHY:** Iron-based austenitic tribolayers undergo sequential gamma -> epsilon -> alpha' or direct alpha' transformation accompanied by plastic dislocation accommodation in adjacent austenite, forfeiting the superior galling resistance provided by stable epsilon-martensite-forming cobalt alloys.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): competing gamma -> epsilon -> alpha' pathway and matrix plasticity in Fe-based alloys contrast with superior galling resistance of epsilon-forming Co-based hardfacing alloys. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-082` — tribolayer_static_macroscale_characterization (`PRIMARY`)
- **DON'T:** DO NOT rely solely on static post-mortem measurements of macroscale multi-asperity contacts to identify martensitic transformation pathways in austenitic steel tribolayers.
- **WHEN:** When diagnosing frictional tribolayer phase evolution and galling mechanisms in austenitic stainless steels such as 316H.
- **WHY:** Macroscale multi-asperity static inspections average over heterogeneous hydrostatic-compression, lateral-shear, and unconstrained pile-up zones, obscuring transient single-asperity states and the sequential gamma -> epsilon -> alpha' transition.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): transient phase states are shown to be inaccessible to static macroscale multi-asperity measurements, requiring in-situ synchrotron X-ray nanodiffraction. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-083` — low_cr_steel_magnetic_thermodynamics (`PRIMARY`)
- **DON'T:** NEVER omit spin-magnetic contributions when computing mixing energies and chemical potentials for low-Cr Fe-Cr stainless steel alloys.
- **WHEN:** When modeling chemical balance, microstructure tuning, or corrosion protection in low-Cr Fe-Cr steels alloyed with Al, Ti, V, Mn, Co, Ni, or Mo.
- **WHY:** In low-Cr Fe-Cr alloys, the solute atom's magnetic moment combined with induced magnetic-moment changes in surrounding host atoms forms the primary physical framework governing mixing energy and chemical potentials; non-magnetic approximations mispredict alloying stability.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): ab initio EMTO and Ising spin modeling show solute and induced host magnetic moments dominate mixing energy and chemical potentials in low-Cr Fe-Cr alloys with Al, Ti, V, Mn, Co, Ni, and Mo. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-084` — low_cr_steel_isolated_solute_spin (`PRIMARY`)
- **DON'T:** DO NOT evaluate alloying driving forces in low-Cr Fe-Cr stainless steels from isolated solute magnetic moments while ignoring induced host-atom moment perturbations.
- **WHEN:** When tuning solute additions (Al, Ti, V, Mn, Co, Ni, Mo) in low-Cr Fe-Cr matrices for phase stability or corrosion-resistance modeling.
- **WHY:** Chemical potentials and mixing energies depend on the coupled spin framework formed by both the solute moment and the magnetic-moment perturbations it induces in neighboring Fe-Cr host atoms; holding host moments fixed omits a dominant energetic term.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): EMTO + Ising calculations establish that solute moments combined with induced host-atom moment changes determine the chemical balance. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-024` — cnc_cutting_parameters (`ENCYC`)
- **DON'T:** DO NOT run orthogonal or chip-forming cuts with an excessively low spindle speed or excessively high feed rate.
- **WHEN:** Orthogonal or chip-forming machining where chip-rake contact temperature peaks.
- **WHY:** Too-low spindle speed or too-high feed rate drives rake-face erosion where tool temperature is highest, forming crater wear at a height equal to the cutting depth (t0 = cutting depth) until it causes cutting-edge failure.
- **PROOF:** Rake-face crater wear cutting-edge failure (t0 = cutting depth) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-025` — cnc_drilling_operations (`ENCYC`)
- **DON'T:** DO NOT run drill bits at excessive cutting speeds.
- **WHEN:** Drilling operations stressing the outer periphery of the drill bit cutting face.
- **WHY:** Excessive cutting speed wears the outer edge of the drill bit around the cutting face and extends down the drill flutes, requiring a large volume of drill material to be removed before the bit can be corrected.
- **PROOF:** Drill outer-edge wear propagating down drill flutes ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-026` — cnc_grinding_abrasives (`ENCYC`)
- **DON'T:** DO NOT continue grinding with an abrasive wheel that shows a visible shine while in motion.
- **WHEN:** Abrasive grinding operations once exposed abrasive grains on the wheel have become dulled.
- **WHY:** Dulled exposed abrasive produces glazing—noticeable as a shine while the wheel spins—indicating the wheel has lost sharp cutting abrasive action.
- **PROOF:** Grinding wheel glazing from dulled abrasive grains ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-027` — cnc_grinding_operations (`ENCYC`)
- **DON'T:** DO NOT grind parts with a grinding wheel that is out of true (off-center).
- **WHEN:** Surface or cylindrical grinding operations using an eccentric or out-of-true wheel.
- **WHY:** Wheel runout induces relative vibrations (chatter) between the workpiece and abrasive wheel, leaving irregular wave flaws (chatter marks) across the ground surface.
- **PROOF:** Grinding chatter marks from out-of-true grinding wheels ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-028` — cnc_insert_machining (`ENCYC`)
- **DON'T:** DO NOT allow chips to pressure-weld onto cutting inserts along the depth-of-cut line.
- **WHEN:** Machining with indexable cutting inserts along the depth-of-cut boundary on rake and flank faces.
- **WHY:** Chips literally pressure-weld to the insert along the depth-of-cut line, producing severe localized notch wear on both the rake face and flank face.
- **PROOF:** Depth-of-cut notch wear via chip pressure welding ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-029` — cnc_nonferrous_machining (`ENCYC`)
- **DON'T:** DO NOT machine or drill softer, low-melting-point metals—specifically aluminum and copper—at low cutting speeds or without lubricant.
- **WHEN:** Cutting or drilling softer, lower-melting-point metals, notably aluminum and copper.
- **WHY:** Low cutting speed and lack of lubricant allow the soft workpiece metal to anneal itself onto the cutting edge as a built-up edge (noticeable in drilling as alternating dark and shiny rings).
- **PROOF:** Built-up edge (BUE) annealing in aluminum and copper machining (alternating dark and shiny drilling rings) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-030` — cnc_turning_milling_drilling (`ENCYC`)
- **DON'T:** DO NOT turn long workpieces or run turning, milling, or drilling cuts in unstable zones outside the Tobias-Fishwick stability lobes.
- **WHEN:** Turning long workpieces on a lathe, milling, or drilling when machine-tool structure stiffness, damping ratio, and process damping factor fall outside the regenerative stability limit.
- **WHY:** Closed-loop feedback between the metal-cutting process and the machine-tool structure causes regenerative chatter whose vibration amplitude enlarges with time, leaving regular wave marks on the machined surface.
- **PROOF:** Tobias-Fishwick (1958) regenerative chatter and stability lobes instability ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-031` — composite_cnc_machining (`ENCYC`)
- **DON'T:** DO NOT neglect combined flank-face and rake-face edge-rounding wear when machining Carbon Fiber Reinforced Plastics (CFRP) or hybrid composites.
- **WHEN:** Machining Carbon Fiber Reinforced Plastics (CFRP) and hybrid composite materials.
- **WHY:** Material removal simultaneously wears both the flank face and rake face, steadily increasing the cutting-edge radius (edge rounding).
- **PROOF:** Combined flank-and-rake edge rounding in CFRP machining ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-032` — corrosion_design (`ENCYC`)
- **DON'T:** NEVER leave unsealed gaps, contact seams, under-gasket spaces, cracks, or sludge and deposit piles on wetted metallic assemblies.
- **WHEN:** Metallic joints, gaskets, seals, seams, cracks, or deposit-covered surfaces exposed to liquid solutions.
- **WHY:** Occluded interstices trap stagnant solution that is not renewed by bulk flow, establishing localized crevice corrosion inside the confined space.
- **PROOF:** Crevice corrosion inside occluded metallic interstices. ([source](https://en.wikipedia.org/wiki/Crevice_corrosion))

### `METAL-033` — electrochemical_corrosion (`ENCYC`)
- **DON'T:** NEVER allow stray or external electric currents to pass across metallic components exposed to an electrolyte.
- **WHEN:** Electrolyte-wetted metallic structures subjected to an external electric current.
- **WHY:** External electric current drives forced electrochemical oxidation at the anodic metal interface (electrolytic corrosion), accelerating material loss independently of bimetallic contact.
- **PROOF:** Electrolytic corrosion driven by external electrical current. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-034` — metallurgy_material_selection (`ENCYC`)
- **DON'T:** NEVER use aluminum or annealed (softened) steel for high-load unlubricated or boundary-lubricated sliding bearings and bushings where fully hardened steel, brass, or bronze is required.
- **WHEN:** Bearings, bushings, and high-force sliding metal interfaces comparing aluminum or annealed steel against fully hardened steel, brass, or bronze.
- **WHY:** Atomic crystal structure makes aluminum gall very easily and leaves annealed steel less resistant than fully hardened steel or brass/bronze alloys, leading to rapid subsurface tearing and surface seizure.
- **PROOF:** Severe adhesive galling of aluminum and softened steel sliding contacts. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-035` — microfabrication_thin_films (`ENCYC`)
- **DON'T:** NEVER sequentially deposit thin-film stacks with mismatched thermal and crystalline properties under varying process conditions without managing layer-by-layer residual stress.
- **WHEN:** Semiconductor and microsystem fabrication depositing multi-layer thin films with differing thermal/crystalline properties under different process conditions.
- **WHY:** Thermal and crystalline property mismatches across deposition conditions create complex stress profiles that alternate between compressive and tensile stresses from layer to layer, risking premature delamination or fracture.
- **PROOF:** Alternating compressive and tensile residual stress failure in thin-film microsystem stacks. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-036` — steel_hot_rolling (`ENCYC`)
- **DON'T:** DO NOT ship or load steel hot-rolled at >= 700 °C in reactive gases for surface-hardness applications without preventing decarburization or reversing it via carburization.
- **WHEN:** Steel rolling or high-temperature processing at >= 700 °C exposed to oxygen- or hydrogen-containing gases.
- **WHY:** Unintended surface decarburization during rolling dissolves hard carbides via surface gas reaction and outward carbon diffusion, leaving a soft decarburized surface layer unless prevented or reversed by a subsequent carburization step.
- **PROOF:** Unintended rolling-induced surface decarburization and carbide dissolution ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-037` — structural_metallurgy (`ENCYC`)
- **DON'T:** NEVER leave unmitigated unintended residual stresses from inelastic plastic deformation, steep thermal cycles, or phase transformations in load-bearing structures.
- **WHEN:** Manufactured metal components having undergone plastic deformation, steep thermal gradients, or structural phase transformations.
- **WHY:** Inelastic strain, thermal gradients, and phase-transformation volume changes lock internal stresses into the solid after the original cause is removed, causing the component to fail prematurely under service conditions.
- **PROOF:** Premature structural failure caused by persistent locked-in residual stress. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-038` — tribocorrosion (`ENCYC`)
- **DON'T:** NEVER leave loaded sliding-micro-motion metal interfaces exposed to reactive environments (such as oxygen) without controlling fretting wear debris.
- **WHEN:** Loaded contacting metal surfaces undergoing micrometer-to-nanometer oscillatory tangential motion in oxidizing or chemically reactive atmospheres.
- **WHY:** Asperity adhesion and shearing produce fresh wear debris and exposed metal that react chemically (e.g., oxidize), compounding mechanical micropitting with corrosive surface degradation.
- **PROOF:** Fretting corrosion accelerating surface degradation and fatigue loss. ([source](https://en.wikipedia.org/wiki/Fretting))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `METAL-039` — corrosion_inspection (`ENCYC`)
- **DON'T:** DO NOT rely on average uniform corrosion thickness or bulk weight-loss measurements to evaluate perforation risk in pitting-prone metals.
- **WHEN:** Components experiencing localized depassivation where the pitting factor (deepest pit depth / average uniform corrosion thickness) is high.
- **WHY:** Deep localized pits penetrate through the metal mass with very little total weight loss, so average thickness reduction calculated from weight loss severely underestimates perforation risk.
- **PROOF:** High pitting-factor through-wall perforation missed by uniform weight-loss metrics. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-040` — fracture_mechanics_analysis (`ENCYC`)
- **DON'T:** NEVER substitute the non-dimensional stress concentration factor (Kt) for the stress intensity factor when evaluating a cracked component.
- **WHEN:** Structural stress analysis comparing smooth/sharp geometric discontinuities (holes, grooves, notches, fillets) against components containing an existing crack.
- **WHY:** Kt only expresses the peak-to-nominal stress ratio at geometric discontinuities, whereas the stress field in the region around a crack tip is governed by the stress intensity factor.
- **PROOF:** Conflation of stress concentration factor Kt with crack-tip stress intensity factor ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-041` — metallurgical_testing (`ENCYC`)
- **DON'T:** DO NOT qualify hydrogen-susceptible steels for room-temperature structural service using only high-strain-rate tests or data collected above 150 °C.
- **WHEN:** Mechanical qualification of steels and Fe/Ni/Ti/Co/Pd alloys exposed to gaseous dihydrogen or electrochemical hydrogen sources.
- **WHY:** Most metals are relatively immune above 150 °C while hydrogen embrittlement peaks near room temperature in steels and worsens at lower strain rates, causing fast or hot tests to miss delayed brittle cracking.
- **PROOF:** Hydrogen embrittlement screening false-negative under elevated temperature or fast strain rates. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-042` — nondestructive_testing_and_casting (`ENCYC`)
- **DON'T:** DO NOT use surface-accessible void tests to measure total void fraction in castings, foams, or parts containing closed internal pores.
- **WHEN:** Materials with closed-cell or sealed internal voids (e.g., closed-cell foams or cast/manufactured parts) requiring total void fraction measurement.
- **WHY:** Tests measuring only voids accessible from the surface fail to detect isolated internal pores, requiring volumetric techniques such as industrial CT scanning to quantify true internal porosity.
- **PROOF:** Undercounted internal void fraction from accessible-void-only porosity measurement. ([source](https://en.wikipedia.org/wiki/Porosity))

### `METAL-043` — tribology_design_traps (`ENCYC`)
- **DON'T:** DO NOT assume pairing two dissimilar metals eliminates the risk of adhesive galling in high-force sliding contact.
- **WHEN:** Metal-on-metal sliding applications pairing different alloys without sufficient lubrication or galling-resistant bearing alloys.
- **WHY:** Galling depends on friction, adhesion, compressive force, and crystal tearing and occurs regardless of whether the sliding metals are identical or dissimilar.
- **PROOF:** Dissimilar-metal galling failure in unlubricated sliding pairs. ([source](https://en.wikipedia.org/wiki/Galling))
