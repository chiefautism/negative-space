# Metallurgy, Welding, CNC Machining & Casting — Negative-Space Constraints (`43` verified)

> Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter  
> **Compressed constraints:** `43` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `METAL-001` — automotive_seat_recliner_welding
- **DON'T:** Do not release front seat assemblies with unverified or marginal welds attaching the seat recliner mechanism to the front seat back frame.
- **WHEN (Context/Regime):** During structural welding of the seat recliner mechanism to front seat back frames on passenger vehicles (such as the 2024 Tesla Model Y).
- **WHY IT BREAKS:** A defective recliner-to-seat-back weld can fail under load so the seat back frame cannot properly restrain the occupant during a crash, increasing injury risk.
- **PROOF:** NHTSA Recall 24V886000 (Tesla recall SB-24-13-004) recalled 2024 Tesla Model Y vehicles because the weld attaching the seat recliner mechanism to the front seat backs could fail, requiring full seat assembly replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V886000))

### `METAL-002` — driveline_heat_treatment_qc
- **DON'T:** Do not install or release electric-vehicle drive shafts without verifying proper heat-treatment compliance across each shaft lot.
- **WHEN (Context/Regime):** During metallurgical heat treatment and driveline component qualification for 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles.
- **WHY IT BREAKS:** An improperly heat-treated drive shaft fails to achieve the required material strength and fractures under drivetrain load, causing immediate loss of drive power.
- **PROOF:** NHTSA Recall 24V057000 (Kia Recall SC295) on 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles requiring drive shaft replacement due to improper heat treatment. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V057000))

### `METAL-003` — electrochemical_corrosion
- **DON'T:** NEVER place two dissimilar metals in electrical contact while both are exposed to a shared electrolyte.
- **WHEN (Context/Regime):** Two different metals sharing an electrical conduction path and immersed in or bridged by an electrolyte.
- **WHY IT BREAKS:** Electrical contact plus an electrolyte creates an electrochemical galvanic cell that selectively oxidizes and corrodes one of the coupled metals.
- **PROOF:** Galvanic (bimetallic) corrosion of the anodic metal. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-004` — fatigue_fracture_mechanics
- **DON'T:** NEVER rely on ductile plastic yielding to tolerate notches, holes, grooves, nicks, or scratches in components exposed to repeated low-level loading.
- **WHEN (Context/Regime):** Ductile structural metals subjected to repeated low-level cyclic (fatigue) loading.
- **WHY IT BREAKS:** Although ductile metals survive large static loads via local plastic yielding and stress redistribution, fatigue cracks always start at stress raisers and slowly grow under cyclic loading until the component fails.
- **PROOF:** Fatigue crack initiation and growth at stress raisers in ductile metals ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-005` — gearing_and_couplings
- **DON'T:** NEVER specify or machine zero-backlash reversing gear trains or mechanical couplings without clearance allowance for thermal expansion, load deflection, manufacturing tolerances, and lubrication.
- **WHEN (Context/Regime):** Reversing gear trains and mated mechanical couplings operating under thermal expansion, mechanical load deflection, lubricant films, and manufacturing tolerances.
- **WHY IT BREAKS:** Thermal expansion, deflection under load, manufacturing errors, and lubricant film thickness consume the mating clearance; without intentional backlash, mated teeth bind and jam the mechanism.
- **PROOF:** Mechanical jamming in reversing gear trains and couplings caused by zero-clearance interference. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-006` — localized_corrosion
- **DON'T:** NEVER permit localized depassivation of a small surface area on a passive metal component surrounded by a large intact surface in an electrolyte.
- **WHEN (Context/Regime):** Passive metals exposed to an electrolyte where a small defect area depassivates adjacent to a vast passive area.
- **WHY IT BREAKS:** The tiny depassivated spot becomes anodic (oxidation) while the potentially vast intact surface acts as the cathode (reduction), concentrating galvanic attack into deep holes with limited ion diffusion.
- **PROOF:** Pitting corrosion driven by small-anode / large-cathode localized galvanic coupling. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-007` — mechanical_joints_and_fatigue
- **DON'T:** NEVER allow loaded contact joints—such as shrink fits, bearing seats, bolted parts, splines, or dovetail connections—to experience tangential oscillatory micro-motion, even at amplitudes as small as 3 nm.
- **WHEN (Context/Regime):** Loaded contacting surfaces in shrink fits, bearing seats, bolted assemblies, splines, and dovetails undergoing tangential oscillation (3 nm to millimeter amplitudes).
- **WHY IT BREAKS:** Small tangential movements shear off adhered contact asperities, generating wear debris, increased surface roughness, and micropits that act as stress concentrators and reduce component fatigue strength.
- **PROOF:** Fretting wear, surface micropitting, and reduced fatigue strength in loaded mechanical joints. ([source](https://en.wikipedia.org/wiki/Fretting))

### `METAL-008` — mechanical_valvetrains
- **DON'T:** NEVER eliminate mechanical lash completely in a valve train equipped with mechanical tappets.
- **WHEN (Context/Regime):** Valve trains operating with mechanical tappets across operating thermal and load cycles.
- **WHY IT BREAKS:** A defined range of lash is physically required for mechanical-tappet valves to close and operate properly; eliminating lash removes thermal/mechanical slack and prevents proper valve operation.
- **PROOF:** Valve train malfunction from zero tappet lash. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-009` — metallurgy_heat_treatment
- **DON'T:** DO NOT specify thermal heat treatment to strengthen pure copper, pure aluminum, or non-heat-treatable alloys such as low-carbon steel.
- **WHEN (Context/Regime):** Strengthening processes for pure copper, pure aluminum, or low-carbon steel alloys not amenable to heat treatment.
- **WHY IT BREAKS:** Pure copper and pure aluminum can be strengthened only via work hardening (dislocation generation and movement during plastic deformation), and alloys like low-carbon steel cannot be strengthened by thermal heat treatment.
- **PROOF:** Non-amenability of pure copper, pure aluminum, and low-carbon steel to strengthening heat treatment ([source](https://en.wikipedia.org/wiki/Work_hardening))

### `METAL-010` — pressure_vessels_and_pipelines
- **DON'T:** NEVER assume removing external applied loads protects hydrogen-charged high-strength steels in pressure vessels or pipelines when residual tensile stress remains, nor equate high-strength steel resistance with mid-strength steel.
- **WHEN (Context/Regime):** High-strength steels in gaseous dihydrogen pressure vessels/pipelines or aqueous corrosion near room temperature carrying manufacturing residual stress.
- **WHY IT BREAKS:** Hydrogen embrittlement requires only diffusible hydrogen plus mechanical stress—applied or residual—and higher-strength steels are intrinsically more susceptible to crack initiation and propagation than mid-strength steels.
- **PROOF:** Hydrogen-assisted cracking (HIC) under residual stress in high-strength steels. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-011` — steel_heat_treatment
- **DON'T:** DO NOT heat steel to 700 °C or above in atmospheres containing oxygen or hydrogen when surface hardness must be retained.
- **WHEN (Context/Regime):** Heating steel to 700 °C or above in contact with gases containing oxygen or hydrogen.
- **WHY IT BREAKS:** Carbon reacts at the steel surface with O2- or H2-bearing gases, driving outward interstitial carbon diffusion and dissolving internal carbides; removing hard carbide phases softens the gas-exposed surface.
- **PROOF:** High-temperature surface decarburization softening of steel (>= 700 °C) ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-012` — structural_mechanics_stress_concentration
- **DON'T:** DO NOT leave holes, grooves, notches, sharp fillets, nicks, or scratches unmitigated in brittle structural components subjected to tensile loading.
- **WHEN (Context/Regime):** Brittle materials under tensile load where geometric irregularities or surface damage interrupt stress flow (e.g., circular hole in an infinite plate under uniaxial stress has Kt = 3).
- **WHY IT BREAKS:** Discontinuities concentrate local stress well above nominal far-field stress; because brittle materials cannot plastically yield to redistribute peak stress, they fracture directly at the stress concentration.
- **PROOF:** Brittle fracture at tensile stress raisers (e.g., uniaxial circular hole Kt = 3) ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-013` — sulfidation_corrosion_metallurgy
- **DON'T:** Do NOT rely on spot-checking only selected segments of high-temperature sulfur-bearing carbon steel piping, and do not leave low-silicon carbon steel in such service or defer replacement based on partial wall-thickness readings.
- **WHEN (Context/Regime):** Inspecting and managing carbon steel refinery piping exposed to sulfur-containing hydrocarbons at high temperatures (e.g., 640°F).
- **WHY IT BREAKS:** Sulfidation corrosion accelerates dramatically in pipe segments with low silicon content; because silicon varies across pipe spools, thickness measurements on sampled segments do not predict remaining wall thickness on adjacent uninspected segments.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: the ruptured 1976 carbon steel pipe was low in silicon and failed from sulfidation corrosion; despite a 2002 Chevron Salt Lake City failure and a 2009 recommendation to inspect every high-risk carbon steel segment, Chevron checked only some locations during a 2011 turnaround and deferred full replacement up to 5 years before an uninspected segment failed. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `METAL-014` — surface_finishing_and_pickling
- **DON'T:** NEVER perform poorly controlled electroplating, acid pickling/etching/cleaning, or excessive cathodic protection on stressed high-strength steels without preventing atomic hydrogen uptake.
- **WHEN (Context/Regime):** Electroplating, acid pickling/etching/cleaning, or aqueous cathodic protection of high-strength steels near room temperature.
- **WHY IT BREAKS:** Electrochemical reactions generate atomic hydrogen directly at the metal surface, which dissolves rapidly into the lattice at room temperature and combines with residual or applied stress to trigger brittle cracking.
- **PROOF:** Hydrogen embrittlement failure caused by electrochemical atomic hydrogen charging. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-015` — thermal_dimensional_engineering
- **DON'T:** DO NOT treat the coefficient of linear thermal expansion as constant across large temperature changes.
- **WHEN (Context/Regime):** Dimensional, strain, or clearance calculations spanning large temperature changes (outside phase transitions).
- **WHY IT BREAKS:** While nearly constant over small temperature changes, higher thermal energy over larger temperature rises weakens intermolecular forces and allows greater atomic displacement, causing the thermal expansion coefficient to increase with temperature.
- **PROOF:** Non-linear temperature-dependent increase in linear thermal expansion coefficient ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-016` — thermal_phase_metallurgy
- **DON'T:** DO NOT assume monotonic length, area, and volume expansion with rising temperature across material phase transitions.
- **WHEN (Context/Regime):** Heating or cooling metals or materials through phase transitions.
- **WHY IT BREAKS:** Monotonic thermal expansion driven by increased average molecular kinetic energy and weaker intermolecular forces applies outside phase transitions, where phase changes disrupt monotonic size and density scaling.
- **PROOF:** Non-monotonic dimensional and density behavior across phase transitions ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-017` — tribology_and_machining
- **DON'T:** NEVER run metal-on-metal sliding surfaces under high compressive contact force with inadequate lubrication.
- **WHEN (Context/Regime):** Sliding metal contacts subjected to high compressive normal force without adequate lubrication.
- **WHY IT BREAKS:** Friction and solid-state adhesion cause subsurface crystal structure to slip and tear, gouging or chipping the substrate while transferring balled-up or friction-welded lumps onto the mating surface.
- **PROOF:** Adhesive galling, subsurface crystal tearing, and friction welding of sliding metal surfaces. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-018` — weld_inspection_ndt
- **DON'T:** Do not mistake solidification cracking for delayed cold hydrogen cracking or assume a weld that looks intact hours later could not have suffered hot shortness at the moment of freezing.
- **WHEN (Context/Regime):** Diagnosing and timing inspection for centerline cracks in submerged arc and high-dilution welds.
- **WHY IT BREAKS:** Unlike hydrogen-induced cracking—which initiates only after the weldment cools down—solidification cracking (hot shortness) occurs immediately during solidification as contraction stresses pull apart the liquid sulfide film at the last-to-freeze centerline.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" defect-timing contrast between submerged arc centerline cracking and cold hydrogen cracking. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-019` — weld_metallurgy_cracking
- **DON'T:** Do not run high-dilution, deep and narrow single-pass welds (such as high-penetration submerged arc passes) on base metals containing sulfur contamination.
- **WHEN (Context/Regime):** Welding steel or base metals with residual sulfur contamination using high-dilution processes like submerged arc welding (SAW).
- **WHY IT BREAKS:** High dilution mixes excessive base-metal sulfides into one molten pool; as the weld freezes inward, sulfides are rejected to the hottest centerline (last to solidify), forming a continuous sulfide film that blocks columnar grain interlocking so cooling contraction immediately tears the weld down the center (solidification/centerline cracking).
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" welding metallurgy failure breakdown. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-020` — weld_metallurgy_cracking
- **DON'T:** Do not weld sulfur-contaminated base material without ensuring sufficient manganese is present in the weld metal if sulfur cannot be removed beforehand.
- **WHEN (Context/Regime):** Welding base material with unavoidable sulfur content where hot shortness / centerline cracking is a risk.
- **WHY IT BREAKS:** Without manganese to react with free sulfur and form discrete manganese sulfide inclusions along individual grain boundaries, sulfur concentrates as a continuous liquid film along the weld centerline, preventing inter-grain bonding across the centerline and cracking upon solidification shrinkage.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" manganese-sulfide grain-boundary remediation mechanism. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-021` — weld_metallurgy_cracking
- **DON'T:** Do not deposit oversized single weld passes when solidification cracking is a risk; restrict bead size and use smaller, shallower weld runs.
- **WHEN (Context/Regime):** Executing weld passes on crack-susceptible or sulfur-bearing base materials.
- **WHY IT BREAKS:** Large, deep weld beads dilute more base-metal impurities into a single last-freezing centerline pool while generating higher thermal contraction stress across the unbonded sulfide film, driving immediate centerline rupture.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" dilution-control guidance on weld bead geometry. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-022` — welding_and_thermal_cycles
- **DON'T:** NEVER ignore differential cooling contraction across localized weld heat zones or rigid part fixturing during welding.
- **WHEN (Context/Regime):** Weldments subjected to localized welding heat where expansion is absorbed by molten metal or part placement constraints, followed by uneven cooling.
- **WHY IT BREAKS:** Because areas of the weldment cool and contract by different amounts after expansion was accommodated while molten or constrained, permanent unintended residual stresses remain after cooling and can cause premature structural failure.
- **PROOF:** Premature structural failure from locked-in weldment residual stresses. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-023` — welding_metallurgy
- **DON'T:** NEVER weld steels or hydrogen-susceptible alloys (Fe, Ni, Ti, Co, Pd) using damp welding rods or allow moisture to contact the molten weld pool.
- **WHEN (Context/Regime):** Arc or fusion welding of steels, iron, nickel, titanium, cobalt, or palladium alloys with damp electrodes or moisture exposure while molten.
- **WHY IT BREAKS:** Moisture during welding introduces atomic (diffusible) hydrogen into the molten and solidifying metal; once absorbed, hydrogen lowers the stress required for cracks to initiate and propagate under cooling residual stress.
- **PROOF:** Hydrogen-induced cracking (HIC) / hydrogen embrittlement from damp welding consumables. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

## Tier A — Repeated Empirical Failure Modes & Postmortems (15)

### `METAL-024` — cnc_cutting_parameters
- **DON'T:** DO NOT run orthogonal or chip-forming cuts with an excessively low spindle speed or excessively high feed rate.
- **WHEN (Context/Regime):** Orthogonal or chip-forming machining where chip-rake contact temperature peaks.
- **WHY IT BREAKS:** Too-low spindle speed or too-high feed rate drives rake-face erosion where tool temperature is highest, forming crater wear at a height equal to the cutting depth (t0 = cutting depth) until it causes cutting-edge failure.
- **PROOF:** Rake-face crater wear cutting-edge failure (t0 = cutting depth) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-025` — cnc_drilling_operations
- **DON'T:** DO NOT run drill bits at excessive cutting speeds.
- **WHEN (Context/Regime):** Drilling operations stressing the outer periphery of the drill bit cutting face.
- **WHY IT BREAKS:** Excessive cutting speed wears the outer edge of the drill bit around the cutting face and extends down the drill flutes, requiring a large volume of drill material to be removed before the bit can be corrected.
- **PROOF:** Drill outer-edge wear propagating down drill flutes ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-026` — cnc_grinding_abrasives
- **DON'T:** DO NOT continue grinding with an abrasive wheel that shows a visible shine while in motion.
- **WHEN (Context/Regime):** Abrasive grinding operations once exposed abrasive grains on the wheel have become dulled.
- **WHY IT BREAKS:** Dulled exposed abrasive produces glazing—noticeable as a shine while the wheel spins—indicating the wheel has lost sharp cutting abrasive action.
- **PROOF:** Grinding wheel glazing from dulled abrasive grains ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-027` — cnc_grinding_operations
- **DON'T:** DO NOT grind parts with a grinding wheel that is out of true (off-center).
- **WHEN (Context/Regime):** Surface or cylindrical grinding operations using an eccentric or out-of-true wheel.
- **WHY IT BREAKS:** Wheel runout induces relative vibrations (chatter) between the workpiece and abrasive wheel, leaving irregular wave flaws (chatter marks) across the ground surface.
- **PROOF:** Grinding chatter marks from out-of-true grinding wheels ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-028` — cnc_insert_machining
- **DON'T:** DO NOT allow chips to pressure-weld onto cutting inserts along the depth-of-cut line.
- **WHEN (Context/Regime):** Machining with indexable cutting inserts along the depth-of-cut boundary on rake and flank faces.
- **WHY IT BREAKS:** Chips literally pressure-weld to the insert along the depth-of-cut line, producing severe localized notch wear on both the rake face and flank face.
- **PROOF:** Depth-of-cut notch wear via chip pressure welding ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-029` — cnc_nonferrous_machining
- **DON'T:** DO NOT machine or drill softer, low-melting-point metals—specifically aluminum and copper—at low cutting speeds or without lubricant.
- **WHEN (Context/Regime):** Cutting or drilling softer, lower-melting-point metals, notably aluminum and copper.
- **WHY IT BREAKS:** Low cutting speed and lack of lubricant allow the soft workpiece metal to anneal itself onto the cutting edge as a built-up edge (noticeable in drilling as alternating dark and shiny rings).
- **PROOF:** Built-up edge (BUE) annealing in aluminum and copper machining (alternating dark and shiny drilling rings) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-030` — cnc_turning_milling_drilling
- **DON'T:** DO NOT turn long workpieces or run turning, milling, or drilling cuts in unstable zones outside the Tobias-Fishwick stability lobes.
- **WHEN (Context/Regime):** Turning long workpieces on a lathe, milling, or drilling when machine-tool structure stiffness, damping ratio, and process damping factor fall outside the regenerative stability limit.
- **WHY IT BREAKS:** Closed-loop feedback between the metal-cutting process and the machine-tool structure causes regenerative chatter whose vibration amplitude enlarges with time, leaving regular wave marks on the machined surface.
- **PROOF:** Tobias-Fishwick (1958) regenerative chatter and stability lobes instability ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-031` — composite_cnc_machining
- **DON'T:** DO NOT neglect combined flank-face and rake-face edge-rounding wear when machining Carbon Fiber Reinforced Plastics (CFRP) or hybrid composites.
- **WHEN (Context/Regime):** Machining Carbon Fiber Reinforced Plastics (CFRP) and hybrid composite materials.
- **WHY IT BREAKS:** Material removal simultaneously wears both the flank face and rake face, steadily increasing the cutting-edge radius (edge rounding).
- **PROOF:** Combined flank-and-rake edge rounding in CFRP machining ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-032` — corrosion_design
- **DON'T:** NEVER leave unsealed gaps, contact seams, under-gasket spaces, cracks, or sludge and deposit piles on wetted metallic assemblies.
- **WHEN (Context/Regime):** Metallic joints, gaskets, seals, seams, cracks, or deposit-covered surfaces exposed to liquid solutions.
- **WHY IT BREAKS:** Occluded interstices trap stagnant solution that is not renewed by bulk flow, establishing localized crevice corrosion inside the confined space.
- **PROOF:** Crevice corrosion inside occluded metallic interstices. ([source](https://en.wikipedia.org/wiki/Crevice_corrosion))

### `METAL-033` — electrochemical_corrosion
- **DON'T:** NEVER allow stray or external electric currents to pass across metallic components exposed to an electrolyte.
- **WHEN (Context/Regime):** Electrolyte-wetted metallic structures subjected to an external electric current.
- **WHY IT BREAKS:** External electric current drives forced electrochemical oxidation at the anodic metal interface (electrolytic corrosion), accelerating material loss independently of bimetallic contact.
- **PROOF:** Electrolytic corrosion driven by external electrical current. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-034` — metallurgy_material_selection
- **DON'T:** NEVER use aluminum or annealed (softened) steel for high-load unlubricated or boundary-lubricated sliding bearings and bushings where fully hardened steel, brass, or bronze is required.
- **WHEN (Context/Regime):** Bearings, bushings, and high-force sliding metal interfaces comparing aluminum or annealed steel against fully hardened steel, brass, or bronze.
- **WHY IT BREAKS:** Atomic crystal structure makes aluminum gall very easily and leaves annealed steel less resistant than fully hardened steel or brass/bronze alloys, leading to rapid subsurface tearing and surface seizure.
- **PROOF:** Severe adhesive galling of aluminum and softened steel sliding contacts. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-035` — microfabrication_thin_films
- **DON'T:** NEVER sequentially deposit thin-film stacks with mismatched thermal and crystalline properties under varying process conditions without managing layer-by-layer residual stress.
- **WHEN (Context/Regime):** Semiconductor and microsystem fabrication depositing multi-layer thin films with differing thermal/crystalline properties under different process conditions.
- **WHY IT BREAKS:** Thermal and crystalline property mismatches across deposition conditions create complex stress profiles that alternate between compressive and tensile stresses from layer to layer, risking premature delamination or fracture.
- **PROOF:** Alternating compressive and tensile residual stress failure in thin-film microsystem stacks. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-036` — steel_hot_rolling
- **DON'T:** DO NOT ship or load steel hot-rolled at >= 700 °C in reactive gases for surface-hardness applications without preventing decarburization or reversing it via carburization.
- **WHEN (Context/Regime):** Steel rolling or high-temperature processing at >= 700 °C exposed to oxygen- or hydrogen-containing gases.
- **WHY IT BREAKS:** Unintended surface decarburization during rolling dissolves hard carbides via surface gas reaction and outward carbon diffusion, leaving a soft decarburized surface layer unless prevented or reversed by a subsequent carburization step.
- **PROOF:** Unintended rolling-induced surface decarburization and carbide dissolution ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-037` — structural_metallurgy
- **DON'T:** NEVER leave unmitigated unintended residual stresses from inelastic plastic deformation, steep thermal cycles, or phase transformations in load-bearing structures.
- **WHEN (Context/Regime):** Manufactured metal components having undergone plastic deformation, steep thermal gradients, or structural phase transformations.
- **WHY IT BREAKS:** Inelastic strain, thermal gradients, and phase-transformation volume changes lock internal stresses into the solid after the original cause is removed, causing the component to fail prematurely under service conditions.
- **PROOF:** Premature structural failure caused by persistent locked-in residual stress. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-038` — tribocorrosion
- **DON'T:** NEVER leave loaded sliding-micro-motion metal interfaces exposed to reactive environments (such as oxygen) without controlling fretting wear debris.
- **WHEN (Context/Regime):** Loaded contacting metal surfaces undergoing micrometer-to-nanometer oscillatory tangential motion in oxidizing or chemically reactive atmospheres.
- **WHY IT BREAKS:** Asperity adhesion and shearing produce fresh wear debris and exposed metal that react chemically (e.g., oxidize), compounding mechanical micropitting with corrosive surface degradation.
- **PROOF:** Fretting corrosion accelerating surface degradation and fatigue loss. ([source](https://en.wikipedia.org/wiki/Fretting))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (5)

### `METAL-039` — corrosion_inspection
- **DON'T:** DO NOT rely on average uniform corrosion thickness or bulk weight-loss measurements to evaluate perforation risk in pitting-prone metals.
- **WHEN (Context/Regime):** Components experiencing localized depassivation where the pitting factor (deepest pit depth / average uniform corrosion thickness) is high.
- **WHY IT BREAKS:** Deep localized pits penetrate through the metal mass with very little total weight loss, so average thickness reduction calculated from weight loss severely underestimates perforation risk.
- **PROOF:** High pitting-factor through-wall perforation missed by uniform weight-loss metrics. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-040` — fracture_mechanics_analysis
- **DON'T:** NEVER substitute the non-dimensional stress concentration factor (Kt) for the stress intensity factor when evaluating a cracked component.
- **WHEN (Context/Regime):** Structural stress analysis comparing smooth/sharp geometric discontinuities (holes, grooves, notches, fillets) against components containing an existing crack.
- **WHY IT BREAKS:** Kt only expresses the peak-to-nominal stress ratio at geometric discontinuities, whereas the stress field in the region around a crack tip is governed by the stress intensity factor.
- **PROOF:** Conflation of stress concentration factor Kt with crack-tip stress intensity factor ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-041` — metallurgical_testing
- **DON'T:** DO NOT qualify hydrogen-susceptible steels for room-temperature structural service using only high-strain-rate tests or data collected above 150 °C.
- **WHEN (Context/Regime):** Mechanical qualification of steels and Fe/Ni/Ti/Co/Pd alloys exposed to gaseous dihydrogen or electrochemical hydrogen sources.
- **WHY IT BREAKS:** Most metals are relatively immune above 150 °C while hydrogen embrittlement peaks near room temperature in steels and worsens at lower strain rates, causing fast or hot tests to miss delayed brittle cracking.
- **PROOF:** Hydrogen embrittlement screening false-negative under elevated temperature or fast strain rates. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-042` — nondestructive_testing_and_casting
- **DON'T:** DO NOT use surface-accessible void tests to measure total void fraction in castings, foams, or parts containing closed internal pores.
- **WHEN (Context/Regime):** Materials with closed-cell or sealed internal voids (e.g., closed-cell foams or cast/manufactured parts) requiring total void fraction measurement.
- **WHY IT BREAKS:** Tests measuring only voids accessible from the surface fail to detect isolated internal pores, requiring volumetric techniques such as industrial CT scanning to quantify true internal porosity.
- **PROOF:** Undercounted internal void fraction from accessible-void-only porosity measurement. ([source](https://en.wikipedia.org/wiki/Porosity))

### `METAL-043` — tribology_design_traps
- **DON'T:** DO NOT assume pairing two dissimilar metals eliminates the risk of adhesive galling in high-force sliding contact.
- **WHEN (Context/Regime):** Metal-on-metal sliding applications pairing different alloys without sufficient lubrication or galling-resistant bearing alloys.
- **WHY IT BREAKS:** Galling depends on friction, adhesion, compressive force, and crystal tearing and occurs regardless of whether the sliding metals are identical or dissimilar.
- **PROOF:** Dissimilar-metal galling failure in unlubricated sliding pairs. ([source](https://en.wikipedia.org/wiki/Galling))
