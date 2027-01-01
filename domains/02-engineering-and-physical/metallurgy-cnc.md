# Metallurgy, Welding & CNC Machining (`116` walls · `16` code-provable [13.8%] · `100` informal-only · `23` Diamond S3)

> Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (54)

### `METAL-013` — sulfidation_corrosion_metallurgy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on spot-checking only selected segments of high-temperature sulfur-bearing carbon steel piping, and do not leave low-silicon carbon steel in such service or defer replacement based on partial wall-thickness readings.
- **WHEN:** Inspecting and managing carbon steel refinery piping exposed to sulfur-containing hydrocarbons at high temperatures (e.g., 640°F).
- **WHY:** Sulfidation corrosion accelerates dramatically in pipe segments with low silicon content; because silicon varies across pipe spools, thickness measurements on sampled segments do not predict remaining wall thickness on adjacent uninspected segments.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: the ruptured 1976 carbon steel pipe was low in silicon and failed from sulfidation corrosion; despite a 2002 Chevron Salt Lake City failure and a 2009 recommendation to inspect every high-risk carbon steel segment, Chevron checked only some locations during a 2011 turnaround and deferred full replacement up to 5 years before an uninspected segment failed. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `METAL-165` — titanium_melting_and_forging (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER produce rotating aerospace Ti-6Al-4V disks via double-VAR melting or argon-chamber brick welding without oxygen-exclusion and cold-hearth refining
- **WHEN:** When specifying melt-practice cleanliness for fracture-critical rotating titanium alloy components subjected to high centrifugal bore stress
- **WHY:** Trace oxygen or nitrogen ingress during Kroll sponge-brick welding stabilizes brittle, high-melting-point alpha cores devoid of transformed beta; double Vacuum Arc Remelting (VAR) lacks the residence time and thermal dissolution margin of Cold Hearth Melt + VAR to dissolve hard-alpha nuggets.
- **PROOF:** United Airlines Flight 232 (July 19, 1989, Sioux City, NTSB/AAR-90/06 & ISASI 2019 Best Paper): GE CF6-6 Stage 1 fan disk S/N MPO 00385 from early-1970s double-VAR TIMET heat K8283 contained a nitrogen-stabilized hard-alpha inclusion traced to impure argon sponge-brick welding; 2 of 6 recalled sister disks (MPO 00382, 00388) also held rejectable hard-alpha defects. ([source](https://www.isasi.org/resources/Documents/WebPage%20Awards/2019%20Best%20Paper%20Comparisons%20and%20Lessons%20Learned%20from%20UA232%20Sioux%20City%20and%20AA383%20Chicago%20Uncontained%20Events.pdf))

### `METAL-166` — nondestructive_testing_ndt (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on billet contact-UTI or sonic-shape immersion-UTI alone to reject solid-filled hard-alpha inclusions in Ti-6Al-4V forgings
- **WHEN:** When ultrasonic inspection acceptance gates assume any critical titanium melt inclusion will reflect as a sharp void echo
- **WHY:** A solid, uncracked nitrogen- or oxygen-stabilized hard-alpha inclusion bonded to the Ti-6Al-4V matrix exhibits nearly identical acoustic impedance to surrounding metal, hiding beneath ultrasonic noise floors until subsequent forging or machining opens voids.
- **PROOF:** NTSB AAR-90/06 (United Airlines Flight 232, 1989): TIMET 16-in billet contact-UTI (1970) and GEAE +12 dB immersion-UTI on rectilinear machine forged (RMF) disk S/N MPO 00385 (1971) both passed a nitrogen-stabilized hard-alpha inclusion (0.044 in axial × 0.018 in radial core) because it lacked a large internal void. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar-90-06.pdf))

### `METAL-168` — nickel_superalloy_forging (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume triple-melt (VIM+ESR+VAR) Inconel 718 forgings are immune to uninspectable melt anomalies or skip cross-program inclusion audits
- **WHEN:** When qualifying nickel-superalloy turbine disks solely with triple-melt VIM+ESR+VAR pedigree and conventional surface/sonic NDT without DDWS-specific PoD characterization
- **WHY:** Uncracked, non-voided Discrete Dirty White Spots evade ultrasonic echoes and surface penetrants during manufacture, then nucleate multiple subsurface fatigue cracks with unknown surface-break timing until sudden rotor separation.
- **PROOF:** American Airlines Flight 383 (Boeing 767-323 N345AN, Chicago O'Hare, Oct 28, 2016, CF6-80C2B6 HPT Stage 2 disk forged 1997 via VIM+ESR+VAR, ISASI 2019 Best Paper): a subsurface, uncracked Discrete Dirty White Spot (DDWS) passed billet UTI, sonic UTI, FPI, and 2 in-service FPI/ECI checks before bursting 4,016 cycles short of its life limit and severing a wing fuel line. ([source](https://www.isasi.org/resources/Documents/WebPage%20Awards/2019%20Best%20Paper%20Comparisons%20and%20Lessons%20Learned%20from%20UA232%20Sioux%20City%20and%20AA383%20Chicago%20Uncontained%20Events.pdf))

### `METAL-169` — stress_corrosion_cracking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER specify Type 304 (1.4301) or Type 316 (1.4401) stainless steel for load-bearing overhead hangers in unwashed indoor chlorinated pool plenums
- **WHEN:** When selecting stainless-steel suspension rods, bolts, or wires above heated chlorinated water in enclosed acoustic ceiling cavities inaccessible to washdown
- **WHY:** Contrary to the pre-1985 50–60 °C CSCC threshold myth, volatile chloramines condense on unwashed overhead hardware and concentrate into low-pH, high-chloride electrolytes that drive silent transgranular/branched CSCC through tensioned Type 304/316 rods with zero warning rust.
- **PROOF:** Uster indoor swimming pool collapse (May 9, 1985, Switzerland, 12 killed, 19 injured, 10 mm Type 304/V2A ceiling rods failed after ~13 years) and Steenwijk pool collapse (2001, Netherlands), leading to German Z-30.3-6 (1999) Category 4 mandating 6%-Mo grades 1.4529, 1.4547, or 1.4565 per IMOA. ([source](https://www.imoa.info/molybdenum-uses/molybdenum-grade-stainless-steels/architecture/pool-building-design-article.php))

### `METAL-170` — stress_corrosion_cracking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on bulk pool-water NaCl limits or substitute standard 2205 duplex steel in unwashed indoor pool roof cavities exposed to building dust
- **WHEN:** When substituting duplex 2205 (1.4462) or using bulk water chloride measurements (<1,500 ppm) to justify fasteners in stagnant warm-air plenums above wave pools or flumes
- **WHY:** Hygroscopic calcium, zinc, and aluminum chloride dust absorbs air humidity to form saturated 27–42% chloride films that hydrolyze to extreme acidity and selectively dissolve the ferrite phase of 2205 duplex steel, requiring 6%-Mo austenitics (1.4529/1.4547) or superduplex (Zeron 100/2507).
- **PROOF:** Rolled Alloys forensic investigation of indoor pool CSCC (citing El Din / UK & European failures): deposits on failed 304L/316L hangers held 27–42% chloride Ca/Zn/Al salts (vs 16% max for NaCl and 1,500 ppm pool water); 7-day 4.3N NaCl + 0.7N HCl (~pH -0.4) tests cracked 304L/316L and selectively attacked 2205 ferrite, whereas 904L (10 µm) and Zeron 100 (5 µm) resisted cracking. ([source](https://www.rolledalloys.com/articles/chloride-stress-corrosion-cracking-cscc-in-indoor-swimming-pools/))

### `METAL-127` — mig_welding_shielding_gas_high (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT crank MIG shielding gas flow far above ~20 CFH expecting cleaner welds or stronger atmospheric coverage.
- **WHEN:** Setting shielding gas regulator flow rate prior to indoor short-circuit MIG welding.
- **WHY:** Gas ripping out of the nozzle too fast creates a Venturi effect that draws surrounding air behind the gas stream directly into the molten weld pool, causing porosity while wasting gas.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) contrasts a 20 CFH baseline against cranked-up flow, explaining the Venturi effect pulling ambient air into the pool alongside wasted gas. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-155` — bladesmithing_oil_quenching (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER quench a hot knife blade into cold quench oil below 150°F without preheating the oil bath first.
- **WHEN:** Preparing an oil quench pan in cold ambient shop conditions before hardening forged carbon-steel blades.
- **WHY:** Cold quench oil has excessive viscosity and forms an insulating vapor/vacuum pocket around hot steel instead of wetting the surface cleanly, stalling heat extraction and preventing the blade from hardening properly.
- **PROOF:** Furnace Brook Iron Works ('How I Heat Treat And Temper My Knife Blades') monitors quench oil with a thermometer and swirls hot rebar until the oil exceeds 150°F, noting cold oil is too thick and fails to quench properly. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-172` — hydrogen_embrittlement (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to reclaim hydrogen-cracked bolts by re-baking or replace snapped plated bolts with a higher property class for extra margin
- **WHEN:** When a preloaded high-strength fastener lot suffers delayed brittle under-head or first-thread fracture days after torquing and maintenance suggests re-baking or upgrading bolt grade
- **WHY:** Baking only outgasses mobile atomic hydrogen before crack nucleation and cannot heal existing intergranular flakes, while swapping to a higher-strength/higher-hardness property class drastically lowers the critical hydrogen threshold unless replaced by non-electrolytic zinc-flake coatings.
- **PROOF:** Dr. Arman Sedghi failure-analysis protocol & ASM International technical consensus (AMS2759/9, ASTM F519/F1624): SEM reveals intergranular facets at thread/fillet origins without necking; hydrogen microcracks ("flakes") cannot fuse shut without >40% forging reduction, and upgrading to harder classes (e.g., 10.9 to 12.9) accelerates HE failure. ([source](https://armansedghi.com/insights/what-causes-hydrogen-embrittlement-in-high-strength-bolts))

### `METAL-163` — fuselage_lap_joint_fatigue (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER countersink flush-rivet heads through the full thickness of thin-gage pressurized fuselage skin sheets
- **WHEN:** When skin thickness at a pressurized lap splice or window cutout approaches or falls below the depth of a standard 100-degree flush-rivet countersink
- **WHY:** Full-depth countersinking creates a razor-sharp knife-edge annulus around every fastener bore, eliminating cylindrical bearing area and multiplying local stress concentration (Kt) so fatigue cracks nucleate around rivet heads as soon as adhesive or frame load sharing degrades.
- **PROOF:** Aloha Airlines Flight 243 Boeing 737-200 N73711 (Apr 28, 1988, NTSB/AAR-89/03, 89,680 cycles, 18 ft upper-crown separation at stringer S-10L, 1 fatality) and de Havilland Comet 1 G-ALYP (1954, square window cutout flush-rivet countersinks) per FAA Lessons Learned and JST. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `METAL-147` — bladesmithing_pre_quench_geometry (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT quench a blade with uneven, faceted, or asymmetrical bevel thickness (such as an unbalanced chisel grind) without expecting lateral warpage.
- **WHEN:** Preparing faceted saber grinds, uneven kitchen knife bevels, or asymmetrical chisel grinds for hardening.
- **WHY:** Thicker steel sections retain heat and cool slower than thinner opposing areas, creating mismatched thermal contraction and martensite formation timing across the blade thickness that pulls the blade into a lateral bend.
- **PROOF:** Sam Towns, Bladesmith shows a hunting knife with faceted, off-center saber grinds and warns that uneven or chisel grinds warp severely because one face holds more mass than the other. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-152` — bladesmithing_quenching (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT plunge an austenitized knife blade sideways or at a lateral angle into the quench tank instead of straight edge-down or spine-down.
- **WHEN:** Submerging hot carbon steel or laminated san-mai blades from the forge into oil, water, or brine.
- **WHY:** Entering sideways cools one flat face of the blade before the other, creating an instantaneous thermal and martensitic expansion mismatch across the blade width that twists it in the tongs and locks in severe lateral warpage.
- **PROOF:** Sam Towns, Bladesmith plunges his san-mai blades sideways at an angle into brine, immediately feeling the blade twist in the tongs and producing massive lateral warps, crack pings, and delamination. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-020` — weld_metallurgy_cracking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not weld sulfur-contaminated base material without ensuring sufficient manganese is present in the weld metal if sulfur cannot be removed beforehand.
- **WHEN:** Welding base material with unavoidable sulfur content where hot shortness / centerline cracking is a risk.
- **WHY:** Without manganese to react with free sulfur and form discrete manganese sulfide inclusions along individual grain boundaries, sulfur concentrates as a continuous liquid film along the weld centerline, preventing inter-grain bonding across the centerline and cracking upon solidification shrinkage.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" manganese-sulfide grain-boundary remediation mechanism. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-134` — open_root_groove_bevel_prep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bevel open-root V-groove test plates to a steep 22.5-degree angle instead of a standard 37.5-degree bevel.
- **WHEN:** Preparing structural groove plates for an open-root vertical weld pass.
- **WHY:** A narrow 22.5-degree bevel restricts electrode access down into the root opening, causing molten filler metal to bridge and bunch up in the center of the groove instead of punching through to the backside, resulting in incomplete joint penetration.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', parts 1 & 2) intentionally preps plates with a 22.5-degree bevel instead of 37.5 degrees and runs a vertical open-root pass that bunches up in the middle and fails to penetrate to the backside. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-135` — open_root_root_face_land (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an oversized 3/32-inch or thicker root face (land) when prepping an open-root groove joint meant for a 1/16-inch land.
- **WHEN:** Grinding the root edge on open-root groove plates paired with a 3/32-inch to 1/8-inch root opening.
- **WHY:** Excessive land thickness squeezes the root opening shut thermally and mechanically, blocking the arc from breaking through the back edges of the plates and leaving incomplete joint penetration along the root.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', parts 1 & 2) demonstrates that a ~3/32-inch land (versus their standard ~1/16-inch land) starves arc punch during a vertical whip-and-pause root pass and leaves incomplete joint penetration. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-159` — dfars_specialty_metals_cmtr (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship specialty-metal defense components without unbroken domestic/qualifying-country heat-lot CMTR melt traceability and verified mechanical toughness tests under DFARS 252.225-7009.
- **WHEN:** When machining or casting DFARS 252.225-7009 specialty steels, titanium, or superalloys for naval, submarine, or aerospace assemblies.
- **WHY:** Missing Certified Material Test Reports (CMTRs) tracing heat-lot melt origin or shortcutting Charpy V-notch impact toughness tests forces the customer to quarantine and inspect entire fielded lots across tens of thousands of engineering hours, triggering FCA settlements, Deferred Prosecution Agreements, and prison sentences for quality/metallurgy officers.
- **PROOF:** Bradken Inc. (2020 DOJ Deferred Prosecution Agreement and $10.89M FCA settlement plus prison sentence for its Tacoma metallurgy director over falsified Charpy V-notch impact tests on U.S. Navy submarine hull steel castings) alongside DFARS 252.225-7009 specialty metals rules. ([source](https://www.justice.gov/usao-wdwa/pr/former-lab-director-sentenced-prison-falsifying-results-steel-testing-parts-navy-subs))

### `METAL-164` — fuselage_lap_joint_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on room-temperature-curing cold-bond epoxy scrim adhesive as a primary hoop-load path in fuselage lap splices
- **WHEN:** When a structural joint specification uses dry-ice-stored scrim adhesive alongside thin-gage rivets in a humid or marine-air operating envelope
- **WHY:** Premature curing, surface-prep variance, and shop condensation create unbonded pockets that wick salty moisture into the 3-inch overlap; expanding aluminum-oxide crevice-corrosion products pillow the sheets apart and dump 100% of cyclic hoop tension onto knife-edge rivets.
- **PROOF:** Boeing 737-200 cold-bond lap joint on line numbers 1–291 (discontinued 1972 at line 292; Aloha Flight 243 N73711 was line 152, crashing Apr 28, 1988 per FAA Lessons Learned / NTSB/AAR-89/03, with lap corrosion reported as early as 1970). ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `METAL-167` — titanium_melting_and_forging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER perform surface macroetch (Blue Etch Anodize) only on rough sonic-shape forgings before final bore machining and shot peening
- **WHEN:** When sequencing chemical macroetch (BEA) and compressive shot-peening operations on fracture-critical titanium rotor bores
- **WHY:** Machining removes the inspected rough skin and exposes buried hard-alpha zones at the finished bore ID, where high-energy shot-peening shatters the embrittled alpha phase into a microcracked surface cavity that eliminates crack-initiation life.
- **PROOF:** NTSB AAR-90/06 (UA232, July 19, 1989): GEAE macroetched disk MPO 00385 in its 1971 RMF shape before final machining and bore shot peening; shot peening fractured out the brittle hard-alpha core to form a 0.055 × 0.015 in cavity with parallel subsurface microcracks, initiating fatigue on flight cycle 1 (15,503 major striations = 15,503 cycles). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar-90-06.pdf))

### `METAL-018` — weld_inspection_ndt (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not mistake solidification cracking for delayed cold hydrogen cracking or assume a weld that looks intact hours later could not have suffered hot shortness at the moment of freezing.
- **WHEN:** Diagnosing and timing inspection for centerline cracks in submerged arc and high-dilution welds.
- **WHY:** Unlike hydrogen-induced cracking—which initiates only after the weldment cools down—solidification cracking (hot shortness) occurs immediately during solidification as contraction stresses pull apart the liquid sulfide film at the last-to-freeze centerline.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" defect-timing contrast between submerged arc centerline cracking and cold hydrogen cracking. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-019` — weld_metallurgy_cracking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not run high-dilution, deep and narrow single-pass welds (such as high-penetration submerged arc passes) on base metals containing sulfur contamination.
- **WHEN:** Welding steel or base metals with residual sulfur contamination using high-dilution processes like submerged arc welding (SAW).
- **WHY:** High dilution mixes excessive base-metal sulfides into one molten pool; as the weld freezes inward, sulfides are rejected to the hottest centerline (last to solidify), forming a continuous sulfide film that blocks columnar grain interlocking so cooling contraction immediately tears the weld down the center (solidification/centerline cracking).
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" welding metallurgy failure breakdown. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-021` — weld_metallurgy_cracking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not deposit oversized single weld passes when solidification cracking is a risk; restrict bead size and use smaller, shallower weld runs.
- **WHEN:** Executing weld passes on crack-susceptible or sulfur-bearing base materials.
- **WHY:** Large, deep weld beads dilute more base-metal impurities into a single last-freezing centerline pool while generating higher thermal contraction stress across the unbonded sulfide film, driving immediate centerline rupture.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" dilution-control guidance on weld bead geometry. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-086` — tig_welding_polarity_setup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strike a TIG arc on mild or carbon steel right after welding aluminum without confirming the power source has been switched from AC back to DC.
- **WHEN:** Transitioning a shared TIG welding station from aluminum work to a carbon or stainless steel repair.
- **WHY:** Welding steel on AC instead of DC produces an unstable, buzzing alternating arc designed for oxide cleaning rather than steel penetration, ruining puddle control and risking a compromised weld.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: having just welded aluminum on the machine, they immediately noticed the unmistakable harsh buzzing sound upon striking up on mild steel because the welder was still set to AC instead of DC. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-087` — tig_plug_weld_chamfer_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to TIG plug-weld a through-hole in thick steel without chamfering deeply from both sides so the bevels nearly meet at the center.
- **WHEN:** Preparing a mis-machined through-hole in cold-rolled or mild steel for TIG plug-weld filling and re-tapping.
- **WHY:** Straight bore walls block torch angle, arc reach, and filler access to the center of the part, shielding the root from fusion and trapping internal voids that surface when the hole is re-drilled and tapped.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: to fill a scrapped threaded hole without grinding off the entire edge, they chamfered deeply from both faces so the bevels almost met in the middle, then welded from the bottom outward on both sides. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-089` — tig_plug_weld_root_sequence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deposit TIG filler onto the upper sidewalls of a chamfered bore before melting and building the puddle solidly up from the very bottom root.
- **WHEN:** Filling a chamfered bore or pocket via TIG welding that will later be re-machined and tapped with threads.
- **WHY:** Bridging across the sidewalls seals off the bottom of the bore with an internal void; while a drill might punch through centerline porosity, a tap cutting into a sidewall void catches, tears threads, or snaps inside the part.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: Jonathan explicitly dropped the puddle at the root and tied into the base material first, warning that starting on the sidewalls leaves a void that ruins re-tapping. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-092` — tig_weld_thermal_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT TIG plug-weld a small machined steel part without clamping a heat sink to the opposite section if heat scale, discoloration, or distortion is unacceptable.
- **WHEN:** Performing heavy TIG fill repairs on small, low-thermal-mass machined parts where dimensional stability or surface finish matters.
- **WHY:** Small steel parts lack thermal mass to dissipate a prolonged plug-weld arc, causing the entire part to soak to scaling temperatures that warp critical geometries and degrade surface finish/material performance.
- **PROOF:** NYC CNC and Jonathan Lewis on WW155: plug-welding the small cold-rolled steel piece dumped massive heat into the whole part and caused mill scale to flake off; Jonathan confirmed a clamped heat sink on the opposite end is required to limit overall heat input. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-094` — cnc_multi_op_datum_referencing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set your Op 2 or rework CNC work offset by probing an unverified opposite stock edge when a centered feature is dimensionally critical.
- **WHEN:** Flipping a part for second/third operations or setting up a weld-repaired blank where hole concentricity to the part profile matters.
- **WHY:** Any variation in overall stock width (e.g., 0.028" undersize on a 1.500" blank) transfers 1:1 as a centerline positional error when referenced from the opposite wall, scrapping critical centered bores and features.
- **PROOF:** NYC CNC on WW155 (Part 3): when remachining the TIG-repaired part, referencing off the opposite edge—which measured ~1.472" instead of nominal 1.500"—shifted the center hole off-center and forced the machinist to remake the part from scratch. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-095` — mig_open_corner_surface_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run an open-corner short-arc MIG weld without first stripping mill scale from every exterior face and inside joint edge using DA pads and Scotch-Brite.
- **WHEN:** Preparing hot-rolled or plate steel coupons/chassis parts for high-visibility open-corner short-arc MIG welding.
- **WHY:** Mill scale left on the faces or inside corners introduces oxides into the molten pool, destabilizing the short-circuit arc, generating soot and inclusions, and destroying both bead appearance and fusion quality.
- **PROOF:** Rodrigo ("Rod") and Brad (HourGlassIngenuity) at Overkill Racing and Chassis: for 1/4-inch open-corner MIG joints, Rod sanded all sides with DA pads and scrubbed every inside edge with a 3-inch Scotch-Brite roll specifically to eliminate mill scale for a clean weld. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-097` — mig_pulse_spray_tuning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER try to dial in a pulse-spray MIG machine using standard short-arc voltage and wire-speed settings instead of wire feed speed and arc length.
- **WHEN:** Switching from conventional short-circuit MIG to a synergic pulse-spray MIG process on precision chassis or fabrication joints.
- **WHY:** Pulse-spray transfer detaches droplets via pulsed peak/background current waveforms rather than short-circuiting, so attempting to set raw constant voltage like short-arc fails to regulate arc length and destabilizes droplet transfer.
- **PROOF:** Alex Brown at Overkill Racing and Chassis (HourGlassIngenuity): asked how he would adjust Rod's 18.5 V / 200 IPM short-arc open-corner settings for pulse-spray, Alex explained pulse-spray is structured around wire speed and arc length because the metal transfer method is completely different. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-101` — cnc_tool_holding_rigidity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave extra tool shank protruding from the holder unless deep-feature clearance strictly requires it; choke the tool up to the flute.
- **WHEN:** Mounting an end mill into a set-screw or ER collet tool holder for CNC milling in aluminum or steel.
- **WHY:** Extending the tool stickout beyond the flute length sharply reduces bending rigidity, multiplying tool deflection, harmonic chatter, poor surface finishes, and premature carbide breakage.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) instructs choking end mills all the way up in the holder so only the flute extends, warning that extra extension sacrifices major rigidity. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-103` — cnc_end_mill_geometry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT choose a dead-sharp square-corner end mill for roughing when a ~0.003 in corner radius is permissible on the part.
- **WHEN:** Selecting 3-flute carbide end mills for roughing or adaptive milling in aluminum or steel.
- **WHY:** An unradiused 90-degree flute tip is the structurally weakest point on the cutter and chips first, dumping extra chip load onto the trailing flutes in a downward spiral of harmonics, chipping, and tool shatter.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) highlights that a 0.003 in corner radius on a Lakeshore 3-flute end mill protects the weakest tip corner from chipping first and overloading trailing flutes. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-104` — cnc_chip_load_floors (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run standard end mills below 0.001 in per tooth (and never below the 0.0005 in absolute floor) outside micro-machining.
- **WHEN:** Calculating RPM and feed rate (IPM) for quarter-inch and standard-diameter end mills in aluminum or steel.
- **WHY:** Dropping below the minimum chip-load threshold prevents the cutting edge from shearing and forces it to rub and burnish the material, generating intense heat that rapidly dulls and snaps the tool.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) sets 0.001 in IPT as the starting floor for standard 1/4-in cutters and warns 0.0005 in (5 tenths) is the absolute minimum before rubbing destroys the tool. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-105` — cnc_rubbing_vs_cutting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take timid, ultra-light skim cuts thinking it spares the cutter; ensure the flute digs in and shears a real chip.
- **WHEN:** Dialing in roughing or semi-finishing passes or turning down feed overrides on a CNC mill.
- **WHY:** Like an excavator bucket that fails to scoop, an under-engaged flute glides over the surface and burnishes instead of cutting, work-hardening the metal and burning out the cutting edge.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) uses the excavator bucket analogy to show how machinists burn out tools by taking light skim cuts that burnish instead of digging in. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-112` — cnc_climb_milling_chip_entry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cut from a thin chip entry into a thick exit; engage thick-to-thin so the cutting edge bites immediately and exits without tearing.
- **WHEN:** Selecting climb versus conventional milling orientation and radial tool engagement on CNC milling operations.
- **WHY:** Thin-to-thick cutting forces the flute to rub and skid at initial contact before digging in, creating friction heat and edge wear, while a thick exit tears or micro-cracks the workpiece edge.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial, citing Sandvik's chip-thinning guide) explains that starting thin causes rubbing before cutting, while exiting thin avoids tearing or micro-cracking the part. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-113` — cnc_radial_chip_thinning_finishing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave tiny radial stock (such as 0.001 in) or run uncompensated repeat 2D contour spring passes without compensating for radial chip thinning.
- **WHEN:** Programming finishing passes, multiple contour passes, or spring passes in CAM with minimal radial stepover.
- **WHY:** At a 0.001 in radial stepover on a 1/4-in cutter with 0.001 in programmed IPT, radial chip thinning shrinks true chip thickness to ~0.00013 in—smaller than the cutter's edge bluntness—causing pure rubbing instead of shearing.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) calculates that a 0.001 in radial stepover at 0.001 in programmed IPT yields only ~0.00013 in (1.3 tenths) actual chip thickness—less than the cutter edge's blunt radius. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-115` — tig_welding_arc_length (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold a TIG arc length greater than the diameter of your tungsten electrode.
- **WHEN:** Running a TIG bead near minimum working amperage, such as 79 amps on 1/8-inch thick plate.
- **WHY:** Extending the arc past 1x electrode diameter widens the arc plume, drops heat concentration so the puddle stops advancing, and melts the hot filler rod tip into blobs in the puddle.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') shows a 79-amp bead on 1/8-inch plate stalling and blobbing filler rod when the arc is lengthened, then recovering immediately when tightened. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-117` — tig_welding_tungsten_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT snap a tungsten electrode by hand without first scoring it almost all the way through.
- **WHEN:** Cutting or shortening a tungsten electrode to length before grinding a point, especially for AC TIG welding.
- **WHY:** Snapping unscored tungsten fractures and splits the electrode lengthwise, causing severe arc instability that acts up significantly worse on AC than on DC.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') snaps an unscored tungsten to expose a lengthwise split and warns it destabilizes AC welding severely. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-118` — tig_welding_tungsten_grinding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave sideways or radial grinding scratches across a sharpened tungsten tip; grind all marks lengthwise.
- **WHEN:** Sharpening a TIG tungsten electrode on a grinding wheel, particularly for low-amperage arc starts.
- **WHY:** Rough or sideways scratches disrupt controlled electron emission at the point, causing poor low-amperage arc starts and stray arc jumps that can melt unintended hardware like a cooling fan.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') warns radial grinding marks ruin low-amperage starts and can cause stray arcs that melt nearby parts like a cooling fan. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-119` — tig_welding_polarity_setup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strike a DC TIG arc on stainless steel without verifying straight polarity on the machine's identical-looking lead ports.
- **WHEN:** Setting up or swapping TIG torch and ground cables on a welding machine with identical-looking plus and minus ports.
- **WHY:** Reversing the torch and ground leads sends excessive heat into the pointed tungsten on arc initiation, instantly balling the tip and burning the electrode back into the torch.
- **PROOF:** Weld.com ('Top 5 Mistakes in TIG Welding and How to Fix Them: Part 1') hooks leads up in reverse polarity on stainless steel and shows the pointed tungsten immediately balling and disappearing into the torch until swapped to straight polarity. ([source](https://www.youtube.com/watch?v=LBXSVCmuBeY))

### `METAL-120` — tig_welding_torch_angle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let your TIG torch angle droop past 45 degrees toward 60 degrees or ride the ceramic cup flat on the part.
- **WHEN:** Welding TIG passes when tilting the torch to peek at the puddle or late in the day as wrist fatigue causes gradual droop.
- **WHY:** Drooping toward the ~60-degree tipping point deflects shielding argon sideways off the weld zone, destabilizing the arc and ruining the round puddle shape.
- **PROOF:** Weld.com ('Top 5 Mistakes in TIG Welding and How to Fix Them: Part 1') sweeps torch angle from upright through 15°, 30°, and 45° to the ~60° tipping point where argon deflects and arc stability collapses. ([source](https://www.youtube.com/watch?v=LBXSVCmuBeY))

### `METAL-123` — mig_welding_voltage_overdrive (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT raise MIG voltage sharply above your wire-feed baseline (e.g., 25.5V vs. 19.5V at 200 IPM) without matching wire speed.
- **WHEN:** Dialing in short-circuit MIG parameters on mild steel when trying to flatten or widen a weld bead.
- **WHY:** Excess voltage without added wire feed pushes transfer out of crisp short-circuit into hot globular transfer, melting the wire tip off in oversized globs and producing an overly wide bead.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 1) raises voltage from a 19.5V / 200 IPM baseline to 25.5V at 200 IPM, demonstrating globular balling off the wire tip and an overly wide bead. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-124` — mig_welding_voltage_underdrive (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drop MIG voltage far below your wire-feed baseline (e.g., 15V vs. 19.5V at 200 IPM) without lowering wire speed.
- **WHEN:** Turning down MIG voltage on mild steel to cut heat input while leaving wire feed speed unchanged.
- **WHY:** Under-volted wire lacks the arc energy to clear a trench or form a true weld pool, causing filler metal to pile coldly on top of the surface without fusing into the parent metal.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 1) drops voltage from 19.5V to 15V at 200 IPM and shows cold bead metal stacking on top of the plate with no trenching or fusion. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-125` — mig_welding_electrical_stickout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pull MIG electrical stick-out far beyond the 3/8-inch to 1/2-inch contact-tip-to-work window during short-circuit welding.
- **WHEN:** Reaching into awkward joints or pulling the MIG nozzle back from the plate to get a clearer view of the arc.
- **WHY:** Even when the arc still sounds stable, pulling the nozzle too far back loses shielding gas coverage over the puddle, producing a crowned bead hiding subsurface porosity, voids, and bug holes.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 2) pulls stick-out well past 1/2 inch and exposes crowned bead bumps hiding subsurface porosity and bug holes even though the machine still runs fairly stably. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-126` — mig_welding_contact_tip_clearance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cram the MIG nozzle down below 3/8-inch electrical stick-out close to the molten weld pool.
- **WHEN:** Welding tight lap, T-fillet, or groove joints where operators push the gun close to stay on the seam.
- **WHY:** Shoving the contact tip too close risks welding the filler wire directly into the copper contact tip, while the nozzle blocks your line of sight so you cannot track the joint straight.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 2) demonstrates overly short stick-out blocking joint sightlines, causing crooked travel and risking welding the wire into the copper contact tip. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-130` — mig_welding_travel_speed_slow (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT crawl slowly with a MIG gun to pile up a wider, taller bead thinking extra weld metal adds joint strength.
- **WHEN:** Welding near plate edges or deliberately slowing travel pace to beef up a MIG bead in one pass.
- **WHY:** Dwelling too slowly cooks the base material red-hot, keeps the weld pool molten for too long, and stacks excessive weld metal that adds heat input without adding joint strength.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) slows travel down near a plate edge, overheating the steel to a red-hot glow with excessive weld buildup that adds no strength. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-131` — mig_welding_gun_angle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lean a MIG gun into an extreme forward push or sideways tilt angle away from perpendicular.
- **WHEN:** Running wire-feed MIG passes with an argon/CO2 shielding gas mixture on mild steel.
- **WHY:** Leaning the nozzle over too far strips away the protective argon/CO2 gas blanket around the molten weld pool, ejecting heavy spatter and BBs while making wire feed feel erratic and out of control.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 4) demonstrates leaning the MIG gun way forward in a big push angle and tilted sideways, throwing spatter/BBs onto the welder and losing shielding gas coverage. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-132` — mig_welding_wire_stickout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT twist or lay a MIG gun handle over mid-pass without dropping your hand closer to maintain stick-out.
- **WHEN:** Adjusting torch posture or rolling your wrist around a MIG joint while keeping the arc lit.
- **WHY:** Twisting and laying the gun handle sideways automatically lengthens electrical wire stick-out away from the plate, pushing the arc outside its stable operating range and causing erratic wire feed unless compensated.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 4) demonstrates twisting the gun handle over and notes that doing so automatically increases electrical wire stick-out unless actively kept close within range. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-139` — vertical_weave_weld_technique (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT travel slowly across the center of an out-of-position vertical weave pass instead of pausing ~2 seconds at the toes.
- **WHEN:** Weaving a cap pass vertically uphill on groove plates where gravity pulls the molten puddle downward.
- **WHY:** Because gravity naturally feeds molten weld metal into the center of an out-of-position bead, lingering in the middle piles up a high crown and drives weld reinforcement past the 1/8-inch limit; only the side toes need a ~2-second hold while crossing the middle fast.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) intentionally goes slow through the center of a vertical cap pass to produce a high-crown excessive reinforcement defect measuring 5/32 to 3/16 inch, contrasting it with holding the sides for ~2 seconds and moving faster across the middle. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-142` — smaw_arc_length_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold a stick welding arc length longer than the core diameter of the electrode (e.g., >1/8 inch for 1/8-inch rod or >5/32 inch for 5/32-inch rod).
- **WHEN:** Manual SMAW (stick) welding where arc gap is controlled by hand feed as the rod consumes.
- **WHY:** Long-arcing beyond the electrode diameter destabilizes arc transfer and blows molten droplets outward, showering the base plate and worktable with fused spatter ('buckshot') that requires heavy grinding cleanup.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 3) warns against excessive arc length causing spatter and specifies maintaining an arc gap matching the electrode diameter—1/8 inch for a 1/8-inch electrode and 5/32 inch for a 5/32-inch electrode. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-145` — bladesmithing_pre_quench_geometry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grind a carbon steel blade edge thinner than 1 mm (0.040–0.044 in) prior to austenitizing and quenching.
- **WHEN:** Rough-grinding knife bevels on high-carbon or san-mai blades prior to heat treatment.
- **WHY:** An edge under 0.5 mm cools far faster than the spine and lacks the cross-sectional mass to resist martensitic expansion, causing the transforming edge to wrinkle, push sideways into severe warps, or crack under quench stress.
- **PROOF:** Sam Towns, Bladesmith ('Heat treating deep dive: what NOT to do, and how to fix it') demonstrates scrap blades ground under 0.5 mm developing edge wrinkling, severe bends, and cracking compared to the ~1 mm pre-quench rule of thumb. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-146` — bladesmithing_surface_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT send a blade into the quench with coarse 50-grit grinding scratches or sharp tool gouges left on the bevels.
- **WHEN:** Finishing pre-quench bevel surfaces on forged or stock-removed carbon steel blades before hardening.
- **WHY:** Deep 50-grit belt lines and sharp gouges act as localized stress risers along the bevel toward the thin edge, concentrating thermal contraction and phase-transformation stress into crack initiation sites during the quench.
- **PROOF:** Sam Towns, Bladesmith scores a test blade with a high-speed steel tap and leaves 50-grit scratches on scrap blades, contrasting that against sanding to 120 grit before heat treat to avoid stress risers. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-148` — bladesmithing_normalization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER quench an as-forged, cold-hammered, or previously heat-treated blade without running normalization cycles first.
- **WHEN:** Heat treating blades directly off the forge/anvil, after cold straightening, or when re-hardening older scrap blades.
- **WHY:** Forging and cold-working leave coarse grain structures and locked-in internal stresses; skipping normalization compounds those residual stresses with quench shock, triggering severe warpage, cracks, and laminate separation.
- **PROOF:** Sam Towns, Bladesmith ('normalization is the cornerstone of good heat treatment') intentionally skips normalizing his test blades, resulting in severe warps, audible crack pings, and spine delamination. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-149` — bladesmithing_pre_quench_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cold-hammer a forged blade or let rough-grinding friction heat creep into a thin edge before heat treatment.
- **WHEN:** Straightening forged blades cold on the anvil or profiling/grinding thin edges prior to austenitizing.
- **WHY:** Cold hammering introduces uneven work-hardened internal stresses while localized grinding heat alters the steel's grain structure along the thin edge, priming the blade to warp or crack as soon as it enters the quenchant.
- **PROOF:** Sam Towns, Bladesmith cold-forges a kitchen knife with a hammer and lets grinding heat run into its thin edge prior to hardening to induce pre-quench stress and grain alteration. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-150` — bladesmithing_austenitizing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overheat carbon blade steel up toward 1000°C above its ~800–820°C target austenitizing temperature before quenching.
- **WHEN:** Soaking high-carbon file steel or laminated san-mai blades in the forge prior to quenching.
- **WHY:** Overshooting austenitizing temperature coarsens the internal grain structure and magnifies thermal gradients during cooling, making the steel brittle and far more prone to severe warping and catastrophic quench cracking.
- **PROOF:** Sam Towns, Bladesmith intentionally overshoots toward ~1000°C before cooling to ~800–820°C in his failure tests, inducing coarse grain, extreme warpage, and cracking in his scrap blades. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-153` — bladesmithing_quenching (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT quench thin-edged high-carbon file steel or questionable san-mai laminates in ice-cold water or fast brine.
- **WHEN:** Hardening file steel blades or mild-steel-clad san-mai blades with <0.5 mm edges or imperfect forge welds.
- **WHY:** Ice-cold water and brine extract heat far faster than oil, eliminating the window to straighten bends and generating violent thermal shock that snaps thin edges, cracks the core, and explosively delaminates weld seams.
- **PROOF:** Sam Towns, Bladesmith plunges a thin-edged mild-steel-clad san-mai blade with questionable forge welds into brine, producing two distinct crack pings, severe warpage, and explosive spine delamination straight through the core. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

## Tier A — Empirical Failure Modes & Postmortems (62)

### `METAL-048` — welding_residual_stress_fatigue (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER calculate mode I fatigue crack propagation life of flawed welded joints carrying tensile residual stresses using low cyclic stress ratio (R = 0.1) base-metal curves.
- **WHEN:** When assessing remaining fatigue life of welded structures containing tensile residual stresses under low external R-ratio cyclic loading.
- **WHY:** Tensile welding residual stress introduces a positive residual stress intensity factor Kres that continuously elevates the local crack-tip stress ratio Rlocal and eliminates crack closure, accelerating mode I crack growth under external R = 0.1 loading to match residual-stress-free material solicited at high stress ratio (R = 0.7), making R > 0.5 curves necessary per BS7910.
- **PROOF:** CT-RES specimen contour-method and weight-function testing in "A new experimental method to study the influence of welding residual stresses on fatigue crack propagation" showed R = 0.1 welded specimens matched R = 0.7 as-machined crack growth rates. ([source](http://arxiv.org/abs/1709.06942v1))

### `METAL-058` — cnc_finish_machining_sle (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT select CNC finish-machining spindle speeds and depths of cut using Stability Lobe Diagrams (SLD) alone without evaluating Surface Location Error (SLE).
- **WHEN:** When programming finish-milling or cutting parameters inside chatter-free SLD pockets where tight dimensional tolerance and surface finish are required.
- **WHY:** Eliminating regenerative chatter via SLD stability boundaries does not eliminate forced vibration in the angle-varying delay differential machining system; forced vibrations inside stable SLD zones still generate significant Surface Location Error (SLE) and surface roughness, causing dimensional out-of-tolerance parts.
- **PROOF:** Angle-varying DDE semi-discretization and lifting analysis in "Unified and Efficient Analysis of Machining Chatter and Surface Location Error". ([source](http://arxiv.org/abs/2601.03819v1))

### `METAL-076` — ultrafast_thermal_ablation_threshold (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume austenitic stainless steel remains solid below the ~1.4 eV/atom nonthermal collapse dose during picosecond-scale laser pulses.
- **WHEN:** When laser pulse durations reach picosecond timescales in austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) at absorbed doses around ~0.45 eV/atom.
- **WHY:** Electron-phonon coupling transfers energy from excited electrons to the lattice over picosecond timescales, inducing conventional thermal melting at ~0.45 eV/atom—less than one-third the dose required for sub-picosecond nonthermal melting.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): thermal melting occurs at ~0.45 eV/atom via electron-phonon coupling on picosecond timescales, versus ~1.4 eV/atom for sub-picosecond nonthermal melting. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-083` — low_cr_steel_magnetic_thermodynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit spin-magnetic contributions when computing mixing energies and chemical potentials for low-Cr Fe-Cr stainless steel alloys.
- **WHEN:** When modeling chemical balance, microstructure tuning, or corrosion protection in low-Cr Fe-Cr steels alloyed with Al, Ti, V, Mn, Co, Ni, or Mo.
- **WHY:** In low-Cr Fe-Cr alloys, the solute atom's magnetic moment combined with induced magnetic-moment changes in surrounding host atoms forms the primary physical framework governing mixing energy and chemical potentials; non-magnetic approximations mispredict alloying stability.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): ab initio EMTO and Ising spin modeling show solute and induced host magnetic moments dominate mixing energy and chemical potentials in low-Cr Fe-Cr alloys with Al, Ti, V, Mn, Co, Ni, and Mo. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-044` — co2_laser_back_reflection_resonator (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER fire a CO2 laser perpendicular to copper or aluminium workpieces without tilting the processing head off-normal.
- **WHEN:** When cutting or engraving copper, copper-coated substrates (such as 2mm copper-coated alumina), or aluminium with a CO2 laser where absorption is only ~1-2%.
- **WHY:** At the CO2 laser wavelength, copper and aluminium absorb only 1-2% of incident energy and reflect the remainder; an untilted processing head funnels specularly reflected radiation straight back into the laser resonator, risking resonator damage and hazardous stray reflections while leaving insufficient absorbed energy to melt through.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' analyzing Universal PLS6.150D CO2 laser cutting of 2mm copper-coated alumina (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-052` — cryogenic_hydrogen_embrittlement_316l (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use room-temperature hydrogen-charged tensile parity to predict cryogenic (-50 C) embrittlement resistance between conventional and HIP LPBF 316L.
- **WHEN:** When selecting 316L stainless steel processing routes for sub-zero (-50 C) hydrogen-exposed pressure or structural components.
- **WHY:** While hydrogen-charged AM and conventionally manufactured (CM) 316L show similar ductility at ambient temperature, cooling to -50 C triggers far higher strain-induced martensite formation in CM 316L; HIP AM 316L resists martensitic transformation and retains nearly double the ductility of CM 316L, and even 30% cold-worked AM 316L matches CM ductility at 2x yield strength.
- **PROOF:** Low-temperature (-50 C) hydrogen-charged tensile and Feritscope measurements in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining". ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-060` — gamma_tial_thermal_fatigue_threshold (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume higher fatigue crack growth rates at 750 C in gamma-TiAl 4522XD imply a lower Delta K_th threshold or linear interpolation under thermal cycling.
- **WHEN:** When modeling flight-cycle fatigue crack growth of cast and HIP'ed gamma-TiAl 4522XD turbine blades cycling between 400 C and 750 C.
- **WHY:** Although gamma-TiAl 4522XD propagates cracks faster at 750 C than at 400 C once growing, its threshold Delta K_th is paradoxically higher at 750 C; furthermore, thermal excursions between 400 C and 750 C induce crack growth retardation during both heating and cooling, invalidating monotonic isothermal damage summation.
- **PROOF:** Variable-temperature fatigue crack experiments on cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-063` — stainless_galling_surface_state (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run freshly machined, unoxidised 316L stainless steel in unlubricated sliding contact even at 4.2 MPa normal stress expecting low adhesive wear.
- **WHEN:** 316L stainless steel mating surfaces under ambient sliding contact (ASTM G196 regime) without a pre-formed passive or PWR oxide layer.
- **WHY:** Without an oxide barrier to reduce surface adhesion, 316L undergoes severe wedge growth and flow, folding multilayered prows ahead of the adhesive junction and tearing deep troughs via successive shear failure—yielding 14% galled area and 780 um Rt roughness at 4.2 MPa instead of 1.2% and 26 um when oxidised.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (ASTM G196 testing of unoxidised vs. 850 h PWR-oxidised 316L at 4.2 MPa: 14% galled area and Rt = 780 um unoxidised vs. 1.2% and Rt = 26 um oxidised). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-066` — austenitic_weld_tgciscc (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on grain boundary character engineering (controlling GB type) to prevent or arrest transgranular chloride-induced stress corrosion cracking in arc-welded 304L.
- **WHEN:** Arc-welded 304L austenitic stainless steel exposed to chloride-induced stress corrosion cracking environments under sustained mechanical stress.
- **WHY:** Measurements across >300 grains show grain boundary type plays no significant role in TGCISCC behavior or susceptibility; cracks propagate both hard-to-soft (mechanically) and soft-to-hard, arresting at soft-to-hard boundaries only when mechanical stress, crystallographic orientation, and crack-tip corrosion are all insufficient.
- **PROOF:** "Crystallographic effects on transgranular chloride-induced stress corrosion crack propagation of arc welded austenitic stainless steel" (EBSD and FEA across >300 grains along TGCISCC crack paths in arc-welded 304L). ([source](http://arxiv.org/abs/2204.14238v1))

### `METAL-068` — dissimilar_alloy_ded_cracking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT directly fusion-weld or DED-grade SS316L stainless steel into Cu-bearing Monel400 without inserting a Ni-enriched intermediate transition layer.
- **WHEN:** Directed energy deposition (DED) or fusion joining of Fe-alloy SS316L directly to Cu-containing Monel400 alloys.
- **WHY:** Severe Cu microsegregation during solidification leaves an interdendritic Cu-rich liquid film at the end of solidification that cannot support thermal contraction stresses and causes hot cracking; grading Ni concentration (such as 55/45 wt% SS316L/Ni) eliminates this terminal cracking path.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (DED multi-layer SS316L-Ni-Monel400 trials and crack-free SS316L to 55/45 wt% SS316L/Ni to Monel400 FGM fabrication). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-072` — explosion_welding_residual_stress (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy explosion-welded Ti/stainless-steel or Nb/stainless-steel transition joints in 2 K cryogenic service as-welded without post-weld thermal tempering.
- **WHEN:** Bimetallic Ti+SS and Nb+SS transition elements fabricated by explosion welding for 2 K cryogenic and ultra-high-vacuum (4.6e-9 atm-cc/sec) operation.
- **WHY:** Even when explosion-welded joints pass helium leak checks at 4.6e-9 atm-cc/sec, neutron diffraction shows they retain ~1000 MPa of locked-in residual stress across the Ti, Nb, and stainless steel; thermal tempering is mandatory to relax these internal stresses so the joint becomes serviceable.
- **PROOF:** "Recent advances in Ti and Nb explosion welding with stainless steel for 2K operating (ILC Program)- To the proceedings of LCWS11" (neutron diffraction measurement of ~1000 MPa residual stress in leak-tight Ti+SS and Nb+SS explosion-welded joints). ([source](http://arxiv.org/abs/1201.3472v1))

### `METAL-074` — low_background_vessel_welding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT weld low-radiation-background stainless steel pressure vessels using standard commercial welding rods instead of screened low-60Co consumables.
- **WHEN:** Fabricating pressure vessels for deep-underground rare-event (dark matter or neutrinoless double-beta-decay) detectors requiring <= 1 mBq/kg 60Co activity.
- **WHY:** Standard stainless steel stock and commercial welding consumables contain anthropogenic 60Co radioactivity that overwhelms rare-event detector sensitivity; both the vessel plate (custom or nuclear-grade stainless steel) and matching welding rods must be custom-produced and verified at <= 1 mBq/kg 60Co.
- **PROOF:** "Low Background Stainless Steel for the Pressure Vessel in the PandaX-II Dark Matter Experiment" (PandaX-II pressure vessel fabrication using custom CISRI/TISCO low-background stainless steel and welding rods at <= 1 mBq/kg 60Co). ([source](http://arxiv.org/abs/1609.07515v1))

### `METAL-078` — sliding_contact_martensite_pathway (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume hydrostatic compression ahead of a sliding asperity directly promotes alpha'-martensite formation in 316H austenitic stainless steel.
- **WHEN:** Under localized sliding frictional contact on 316H stainless steel where compressive hydrostatic stress develops ahead of the moving asperity.
- **WHY:** Hydrostatic compression ahead of the contact suppresses alpha'-martensite nucleation and favors the gamma -> epsilon transformation; alpha' only forms after lateral sliding relieves hydrostatic constraint and introduces shear strain to drive epsilon -> alpha'.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): in-situ synchrotron X-ray nanodiffraction and FEM show hydrostatic compression retains epsilon-martensite while lateral sliding drives sequential gamma -> epsilon -> alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-047` — hydrogen_embrittlement_hydride_diagnostics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ex-situ post-charging diffraction or assume stainless steel is immune to hydride formation when diagnosing hydrogen embrittlement.
- **WHEN:** When characterizing hydrogen-induced degradation in stainless steel subjected to electrochemical hydrogen charging.
- **WHY:** Elevated hydrogen chemical potential during electrochemical charging combined with low defect formation energy of hydrogen interstitials induces phase instability and forms metastable hydrides that decompose outside the charging environment; ex-situ analysis misses these transient phases and misidentifies the embrittlement causation.
- **PROOF:** In-situ real-time diffraction in "Exploring Hydride Formation in Stainless Steel Revisits Theory of Hydrogen Embrittlement" revealed metastable hydrides forming in stainless steel despite its conventional classification as non-hydride-forming. ([source](http://arxiv.org/abs/2209.09516v1))

### `METAL-045` — laser_cutting_aluminum_oxygen_assist (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT use oxygen assist gas or steel power benchmarks when laser cutting aluminium.
- **WHEN:** When laser cutting aluminium where molten metal in the kerf contacts the assist gas jet, and when sizing required laser wattage against steel cut parameters.
- **WHY:** Molten aluminium reacts with oxygen to form a ceramic oxide that clogs the cut kerf instead of blowing clear. Switching to an inert process gas like nitrogen avoids ceramic clogging, but forfeits oxygen's exothermic melting assist while reflective and thermal power losses remain higher than in steel, causing underpowered CO2 lasers to fail to penetrate.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' detailing aluminium process-gas and power failure modes on CO2 laser systems (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-053` — cnc_chatter_transfer_learning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT transfer supervised chatter classifiers built on FFT, PSD, ACF, WPT, or EEMD features across turning and milling configurations without expert re-tagging.
- **WHEN:** When deploying automated ML chatter detection across different workpiece-machine-tool combinations or switching between turning and milling.
- **WHY:** Time-frequency chatter features depend strongly on machine-specific cutting configurations and lack universality across machining processes; unlike Topological Data Analysis (TDA) or Discrete Time Warping (DTW), transferring time-frequency pipelines fails without manual pre-processing and expert-labeled retraining data for each new setup.
- **PROOF:** Cross-process turning and milling transfer benchmarks in "Transfer Learning for Autonomous Chatter Detection in Machining" comparing FFT/PSD/ACF/WPT/EEMD against TDA and DTW. ([source](http://arxiv.org/abs/2204.05400v1))

### `METAL-054` — sem_embrittlement_ml_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER validate SEM micrograph classifiers for hydrogen embrittlement using random image-level splits when multiple micrographs come from the same specimen region.
- **WHEN:** When training and evaluating machine learning models (CNNs or texture classifiers) to detect hydrogen-charged vs. as-received steels from SEM micrographs.
- **WHY:** Splitting images from the same spatial region across train and test sets leaks shared local morphology and imaging artifacts, inflating accuracy; under leakage-safe Leave-One-Region-Out (LORO) evaluation on small cohorts (14 regions, 31 images), simple LBP+SVM (0.79 balanced accuracy, p = 0.008) outperforms deep CNNs and self-supervised embeddings.
- **PROOF:** Leave-One-Region-Out cross-validation and 500-sample group permutation testing in "Leakage-Safe Machine Learning for Hydrogen Embrittlement Detection in 316L Stainless Steel: A Region-Held-Out Evaluation of Texture and Deep Features in SEM Micrographs". ([source](http://arxiv.org/abs/2609.28567v1))

### `METAL-055` — turning_chatter_stochastic_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on fixed signal-threshold rules or standard ML chatter classifiers calibrated on deterministic turning models when cutting coefficients fluctuate stochastically.
- **WHEN:** When monitoring turning operations governed by nonlinear delay differential dynamics with uncertain or stochastic cutting coefficients.
- **WHY:** Machining chatter obeys nonlinear delay differential equations where stochastic variations in the cutting coefficient shift waveform amplitudes and disrupt threshold metrics; typical ML features fail to transfer from deterministic stability diagrams to stochastic cutting unless invariant attractor geometry is extracted via Takens embedding and Topological Data Analysis persistence diagrams.
- **PROOF:** Deterministic-to-stochastic turning chatter classification tests (97% deterministic baseline) in "Chatter Classification in Turning Using Machine Learning and Topological Data Analysis". ([source](http://arxiv.org/abs/1804.02261v1))

### `METAL-069` — fgm_solidification_cracking_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT screen Fe-to-Cu functionally graded weld paths for hot cracking using equilibrium phase diagrams alone without Scheil-type microsegregation modeling.
- **WHEN:** Designing multi-alloy functionally graded material (FGM) transition paths between Fe-based steels and Cu-containing alloys for DED or fusion processing.
- **WHY:** Pure equilibrium models ignore non-equilibrium solute partitioning during rapid solidification, missing the interdendritic Cu-rich terminal liquid film responsible for hot cracking; a hybrid Scheil-equilibrium criterion is required to predict crack-free compositional paths.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (formulation and DED validation of a hybrid Scheil-equilibrium hot cracking criterion for the SS316L-Ni-Monel400 system). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-075` — laser_machining_nonthermal_melting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT model ultrafast laser machining of austenitic stainless steel using only lattice-heating melting criteria or ground-state interatomic potentials.
- **WHEN:** When irradiating austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) on sub-picosecond timescales near ~1.4 eV/atom (Te ~ 10,000 K).
- **WHY:** Extreme electronic excitation directly alters the interatomic potential, triggering nonthermal lattice collapse on sub-picosecond timescales before electron-phonon coupling transfers heat to the atomic lattice.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): hybrid DFTB/transport-MC/Boltzmann modeling identifies nonthermal lattice collapse at Te ~ 10,000 K (~1.4 eV/atom) on sub-picosecond timescales without atomic heating. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-077` — excited_electron_thermophysical_properties (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT use equilibrium or room-temperature constants for electronic heat capacity, thermal conductivity, and electron-phonon coupling in laser-machining simulations of stainless steel.
- **WHEN:** When simulating intense electronic excitation in austenitic stainless steel where electronic temperature Te rises up to ~25,000 K.
- **WHY:** Electronic heat capacity, thermal conductivity, and electron-phonon coupling vary strongly with electronic temperature up to Te ~ 25,000 K; holding them constant corrupts energy partitioning between electrons and lattice and mispredicts melting onset.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): quantitative mapping up to Te ~ 25,000 K demonstrates strong electron-temperature dependence in electronic heat capacity, thermal conductivity, and electron-phonon coupling. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-084` — low_cr_steel_isolated_solute_spin (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT evaluate alloying driving forces in low-Cr Fe-Cr stainless steels from isolated solute magnetic moments while ignoring induced host-atom moment perturbations.
- **WHEN:** When tuning solute additions (Al, Ti, V, Mn, Co, Ni, Mo) in low-Cr Fe-Cr matrices for phase stability or corrosion-resistance modeling.
- **WHY:** Chemical potentials and mixing energies depend on the coupled spin framework formed by both the solute moment and the magnetic-moment perturbations it induces in neighboring Fe-Cr host atoms; holding host moments fixed omits a dominant energetic term.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): EMTO + Ising calculations establish that solute moments combined with induced host-atom moment changes determine the chemical balance. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-049` — stainless_steel_galling_wear (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mate unoxidised 316L stainless steel in unlubricated sliding contact even at low normal stresses around 4.2 MPa assuming mild wear.
- **WHEN:** When operating unlubricated 316L stainless steel sliding interfaces or valve seats under ambient conditions at normal stresses >= 4.2 MPa.
- **WHY:** Bare unoxidised 316L forms strong adhesive junctions that grow via wedge growth and flow into sheared multilayered prows while inducing strain-induced martensite in a nanocrystalline tribologically affected zone (TAZ); without an oxide film to lower adhesion, ASTM G196 tests at 4.2 MPa suffer 14% galled area and 780 um Rt depth versus 1.2% and 26 um on PWR-water pre-oxidised 316L.
- **PROOF:** ASTM G196 galling comparison in "The Interaction of Galling and Oxidation in 316L Stainless Steel" measured 14% galled area and Rt = 780 um on unoxidised 316L vs. 1.2% and Rt = 26 um after 850 h PWR-water oxidation at 4.2 MPa. ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-050` — austenitic_steel_hydrogen_embrittlement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place cast-and-annealed 304L stainless steel into hydrogen service without thermomechanical homogenization treatment to eliminate delta-ferrite chemical gradients.
- **WHEN:** When fabricating or selecting 304L (18 wt.% Cr, 8-10 wt.% Ni) austenitic stainless steel components for hydrogen-bearing environments.
- **WHY:** Cast-and-annealed 304L retains delta ferrite surrounded by chemically inhomogeneous gamma matrix (~2 wt.% higher Cr and ~2 wt.% lower Ni near delta), which destabilizes austenite under plastic strain into alpha' martensite and concentrates hydrogen at gamma-alpha' interfaces, causing severe ductility loss compared to homogenized CA-TMT or fully austenitic LPBF 304L.
- **PROOF:** Electrochemical hydrogen pre-charging tensile tests in "Comparative study of hydrogen embrittlement resistance between additively and conventionally manufactured austenitic stainless steels" showed severe ductility loss in CA 304L driven by delta-ferrite-linked alpha' martensite. ([source](http://arxiv.org/abs/2004.00085v1))

### `METAL-051` — additive_manufacturing_316l_anisotropy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume annealing, hot isostatic pressing (HIP), or cold working restores conventional 316L ambient ductility or isotropy in LPBF-printed 316L stainless steel.
- **WHEN:** When qualifying laser powder-bed fusion (LPBF) 316L parts for ambient-temperature structural loading across X and Z build orientations.
- **WHY:** All four LPBF post-processing conditions (as-built, annealed, HIP, and HIP plus 30% cold work) exhibit notably lower uncharged ambient ductility than conventionally manufactured 316L and preserve build-direction anisotropy—higher yield strength along X versus higher ductility along Z—invalidating isotropic conventional handbook values.
- **PROOF:** Uniaxial tensile characterization in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining" across AB, ANN, HIP, and HIP+30% CW conditions. ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-056` — aluminum_fatigue_crack_fluctuations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model short-timescale fatigue crack growth fluctuations in ductile polycrystalline alloys like 7075-T6 aluminum as memoryless uncorrelated noise.
- **WHEN:** When predicting short-timescale crack-advance increment statistics in 7075-T6 aluminum or polycrystalline alloys for structural damage prognosis.
- **WHY:** Karhunen-Loeve decomposition of 7075-T6 fatigue data shows that microstructural heterogeneity induces strong temporal correlations in crack growth fluctuations over short timescales before decorrelating at larger scales; assuming white-noise independence across all scales misrepresents intermittent crack bursts.
- **PROOF:** Karhunen-Loeve decomposition of 7075-T6 aluminum fatigue test data in "Correlation regimes in fluctuations of fatigue crack growth". ([source](http://arxiv.org/abs/cond-mat/0504530v1))

### `METAL-057` — fractography_striation_crack_rate (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER back-calculate macroscopic fatigue crack growth rates in aluminum alloys solely from average post-mortem SEM striation spacing.
- **WHEN:** When performing post-mortem SEM fractography to reconstruct crack propagation velocity in crystalline alloys such as Al 5005.
- **WHY:** Fatigue crack propagation in Al 5005 proceeds via intermittent, avalanche-like jumps whose step sizes follow fat-tailed distributions; while striation spacing distributions can match jump-size statistics, average striation spacing fails to correlate with macroscopic crack growth rate, causing erroneous failure-rate reconstructions.
- **PROOF:** Macroscale crack-tip tracking paired with post-mortem SEM striation measurements in Al 5005 in "Striation lines in intermittent fatigue crack growth in an Al alloy". ([source](http://arxiv.org/abs/2305.07460v1))

### `METAL-059` — hydrogen_fatigue_trapping_kinetics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate hydrogen-assisted fatigue crack growth rates across cyclic loading frequencies or treat non-fracture carbide traps as embrittlement accelerators.
- **WHEN:** When designing hydrogen-resistant alloys or interpreting fatigue crack growth tests under stress-assisted multi-trap hydrogen diffusion.
- **WHY:** Fatigue crack growth under hydrogen is governed by the dimensionless ratio of loading frequency to effective hydrogen diffusivity rather than total hydrogen content alone; additionally, increasing the density of benign carbide traps not participating in the fracture process sequesters hydrogen away from the cohesive zone and reduces crack growth rates.
- **PROOF:** Multi-trap stress-assisted diffusion and cohesive zone modeling in "Cohesive zone modelling of hydrogen assisted fatigue crack growth: the role of trapping". ([source](http://arxiv.org/abs/2204.07079v1))

### `METAL-061` — gamma_tial_microstructural_notch_transition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply macroscopic continuum notch-fatigue initiation laws to gamma-TiAl 4522XD defects <= 0.6 mm or assume constant trans-lamellar cracking across colony boundaries.
- **WHEN:** When evaluating small surface notches (<= 0.6 mm) or rising crack-tip plastic zones in cast and HIP'ed gamma-TiAl 4522XD components.
- **WHY:** At notch lengths <= 0.6 mm, failure shifts from notch-root dominance to intrinsic microstructural initiation sites at stresses near the bulk failure stress, and once the crack-tip plastic zone exceeds the lamellar colony size, fracture transitions from trans-lamellar to mixed trans-, inter-, and intra-lamellar cracking.
- **PROOF:** Notch-size and fractographic plastic-zone transitions observed in cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-062` — hydrogen_embrittlement_grain_boundaries (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate load-bearing polycrystalline alpha-iron components for hydrogen-embrittlement resistance using static grain-boundary cohesion alone without accounting for dislocation-grain-boundary reactions.
- **WHEN:** Polycrystalline alpha-iron components operating under load-bearing conditions in hydrogen-containing environments where lattice dislocations interact with hydrogen-segregated grain boundaries.
- **WHY:** Dislocation impingement and emission on a grain boundary locally transform it into an activated, more disordered atomistic structure and introduce a local stress concentration; when hydrogen atoms are segregated to that boundary, this activation greatly facilitates grain-boundary decohesion and leads to premature fracture.
- **PROOF:** Hydrogen embrittlement controlled by reaction of dislocation with grain boundary in alpha-iron (arXiv 2018-03-01, atomistic modeling of alpha-iron grain boundaries across varying hydrogen concentrations). ([source](http://arxiv.org/abs/1803.00287v2))

### `METAL-064` — stainless_galling_subsurface_damage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume sliding-induced galling damage on 316L stainless steel stays shallow or preserves a ductile austenitic subsurface microstructure.
- **WHEN:** 316L stainless steel components undergoing wedge-flow galling under normal stresses from 4.2 MPa upward in either unoxidised or oxidised states.
- **WHY:** Wedge-flow galling imposes intense subsurface shear directly beneath the contact interface, generating a heavily sheared nanocrystalline tribologically affected zone (TAZ) in which austenite transforms into brittle strain-induced martensite alongside successive trough shear failure.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (characterization of ASTM G196 316L galling scars showing a nanocrystalline tribologically affected zone with strain-induced martensite beneath sheared multilayered prows). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-065` — dissimilar_metal_weld_pwht (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply post-weld heat treatment (PWHT) to a 2.25Cr-1Mo / Alloy 82 dissimilar metal weld assuming fusion-boundary chemistry and hardness remain unchanged.
- **WHEN:** Narrow-gap gas tungsten arc welds (NG-GTAW) joining 2.25Cr-1Mo low-alloy steel pipes to stainless steel using nickel-based Alloy 82 filler during thermal PWHT.
- **WHY:** Differences in matrix phase and alloy chemistry between 2.25Cr-1Mo steel and Alloy 82 create a large chemical potential gradient for carbon; because carbon is mobile at PWHT temperatures, it migrates across the fusion boundary and drives steep gradients in composition, hardness, and microstructure at the fusion line.
- **PROOF:** "Microstructural evolution of a low-alloy steel / nickel superalloy dissimilar metal weld during post-weld heat treatment" (NG-GTAW 2.25Cr-1Mo to Alloy 82 fusion-line composition, hardness, and microstructure gradient measurements as-welded vs. post-PWHT). ([source](http://arxiv.org/abs/1911.12223v1))

### `METAL-067` — cold_worked_stainless_sensitization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate unstrained sensitization curves or assume degree of sensitization (DOS) varies monotonically with strain or temperature in AISI 304.
- **WHEN:** AISI 304 austenitic stainless steel subjected to uniaxial tensile pre-strain (forming, stretching, or cold work) before thermal sensitization exposure.
- **WHY:** Uniaxial tensile strain produces Deformation-Induced Martensite (DIM), which competes with conventional sensitization mechanisms and transforms into tempered martensite (alpha + Fe3C) at elevated temperatures—causing non-monotonous reversals between rapid sensitization and desensitization.
- **PROOF:** "Understanding the Effect of Uniaxial Tensile Strain on the Early Stages of Sensitization in AISI 304 Austenitic Stainless Steel" (DL-EPR, XRD, and SEM study revealing non-monotonous DOS variation via DIM transformation to alpha + Fe3C). ([source](http://arxiv.org/abs/1403.1754v1))

### `METAL-070` — irradiated_stainless_iascc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assess intergranular stress corrosion cracking risk in irradiated 304L solely from macroscopic stress without evaluating GB normal orientation and slip transmission.
- **WHEN:** Proton- or neutron-irradiated 304L austenitic stainless steel operating under tensile stress in Pressurized Water Reactor (PWR) environments.
- **WHY:** 3D microstructural reconstruction and crystal-plasticity simulations show IASCC initiates preferentially on grain boundaries whose normals align with the loading axis and that exhibit low Luster-Morris slip transmission parameters—where blocked slip across the boundary concentrates local intergranular stress to trigger cracking.
- **PROOF:** "A micromechanical analysis of intergranular stress corrosion cracking of an irradiated austenitic stainless steel" (3D serial-sectioning EBSD + FFT crystal plasticity on proton-irradiated 304L tested in PWR water). ([source](http://arxiv.org/abs/2012.10198v1))

### `METAL-071` — stainless_adhesive_wear_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design unlubricated 304L/316L stainless steel valve or sliding interfaces at 50 MPa compressive stress assuming adhesive galling requires near-yield contact loads.
- **WHEN:** Cobalt-free 304L and 316L stainless steel sliding components (such as PWR valve internals) operating under compressive loads around 50 MPa or higher.
- **WHY:** Exploiting the 2 wt% Mn difference between 304L and 316L reveals that intense interfacial shear stresses and adhesive metal transfer already activate during galling at compressive stresses as low as 50 MPa, initiating adhesive wear far below bulk yield thresholds.
- **PROOF:** "Adhesive Transfer operates during Galling" (2 wt% Mn compositional tracing across 304L vs. 316L galling couples demonstrating large shear stresses and adhesive transfer at 50 MPa compressive stress). ([source](http://arxiv.org/abs/2205.14231v2))

### `METAL-073` — hydrogen_assisted_fracture_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model plastic deformation or void-driven fracture in hydrogen-exposed austenitic stainless steel using hydrogen-free critical resolved shear stress parameters.
- **WHEN:** Austenitic stainless steel crystals or grains undergoing plastic deformation in hydrogen-charging or hydrogen-induced stress corrosion cracking regimes.
- **WHY:** Hydrogen atoms interact directly with ensembles of moving dislocations via the Hydrogen Enhanced Localised Plasticity (HELP) mechanism, altering critical resolved shear stress and changing the mechanical properties of the material bounding embedded voids, thereby accelerating void growth prior to fracture.
- **PROOF:** "Modelling hydrogen induced stress corrosion cracking in austenitic stainless steel" (ABAQUS crystal-plasticity UMAT incorporating HELP hydrogen-dislocation interactions validated against void-growth experimental data). ([source](http://arxiv.org/abs/1910.07915v1))

### `METAL-079` — unconstrained_pileup_direct_alpha_prime (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate subsurface epsilon-martensite phase retention to raised pile-up material along a sliding wear track in 316H stainless steel.
- **WHEN:** During sliding wear or scratching of 316H austenitic stainless steel where displaced material piles up unconstrained above the free surface.
- **WHY:** Unlike constrained subsurface zones that retain epsilon-martensite under persistent hydrostatic pressure, unconstrained pile-up above the surface lacks compressive confinement and transforms directly from gamma-austenite to alpha'-martensite.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): spatially resolved nanodiffraction maps confirm epsilon-martensite is retained under hydrostatic constraint whereas unconstrained pile-up transforms directly to alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-080` — tribolayer_matrix_dislocation_hardening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat alpha'-martensite formation inside a 316H stainless steel tribolayer as mechanically decoupled from the surrounding austenite matrix.
- **WHEN:** When sliding contact or machining-induced shear drives alpha'-martensite formation in 316H austenitic stainless steel tribolayers.
- **WHY:** Forming alpha'-martensite requires plastic accommodation in the adjacent gamma-austenite, generating elevated dislocation density around alpha' zones and altering local work-hardening and surface mechanical properties relative to the bulk.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): synchrotron nanodiffractometry reveals elevated dislocation density in gamma-austenite immediately adjacent to alpha'-martensite. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-081` — galling_hardfacing_alloy_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute iron-based austenitic alloys for epsilon-martensite-forming cobalt-based hardfacing alloys in severe galling-critical sliding contacts.
- **WHEN:** When selecting hardfacing or wear-resistant surface alloys for high-load sliding contacts susceptible to adhesive galling.
- **WHY:** Iron-based austenitic tribolayers undergo sequential gamma -> epsilon -> alpha' or direct alpha' transformation accompanied by plastic dislocation accommodation in adjacent austenite, forfeiting the superior galling resistance provided by stable epsilon-martensite-forming cobalt alloys.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): competing gamma -> epsilon -> alpha' pathway and matrix plasticity in Fe-based alloys contrast with superior galling resistance of epsilon-forming Co-based hardfacing alloys. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-082` — tribolayer_static_macroscale_characterization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on static post-mortem measurements of macroscale multi-asperity contacts to identify martensitic transformation pathways in austenitic steel tribolayers.
- **WHEN:** When diagnosing frictional tribolayer phase evolution and galling mechanisms in austenitic stainless steels such as 316H.
- **WHY:** Macroscale multi-asperity static inspections average over heterogeneous hydrostatic-compression, lateral-shear, and unconstrained pile-up zones, obscuring transient single-asperity states and the sequential gamma -> epsilon -> alpha' transition.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): transient phase states are shown to be inaccessible to static macroscale multi-asperity measurements, requiring in-situ synchrotron X-ray nanodiffraction. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-109` — cnc_spindle_power_budgeting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate a CNC mill's motor nameplate horsepower rating with the horsepower actually available at the cutting tool.
- **WHEN:** Calculating maximum material removal rate (MRR / K-factor) for heavy cuts on belt-, pulley-, or gear-driven CNC mills.
- **WHY:** Mechanical transmission losses across gears, belts, and pulleys rob power before it reaches the spindle nose, so pushing cuts near nameplate horsepower stalls the spindle or slips the drive.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) distinguishes cutter horsepower (MRR / K-factor) from machine motor rating because of drivetrain losses in gears, belts, and pulleys. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-110` — cnc_material_hardness_k_factor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT look up material K-factors and machinability strictly by alloy name or trade brand without matching actual Brinell or Rockwell hardness.
- **WHEN:** Estimating cutting horsepower and speeds/feeds for steels or aluminum alloys such as 6061 or 8620 from reference tables.
- **WHY:** Machinability and required cutting horsepower swing dramatically with temper and hardness even within the same alloy designation, causing severe underestimates of spindle load and broken tools.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) demonstrates checking McMaster-Carr specs for 6061 aluminum Brinell hardness (or Rockwell B/C) rather than trusting alloy labels alone for K-factor math. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-140` — structural_groove_runoff_tabs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT weld a structural groove cap all the way to an unsupported plate edge without runoff tabs when full termination profile is required.
- **WHEN:** Completing vertical cap passes approaching the top edge of a beveled test plate.
- **WHY:** Without runoff tabs extending past the joint termination to physically support the molten puddle, gravity pulls the weld metal backward at the top edge, producing underfill and rollback right before the plate ends.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) points out the missing runoff tab at the top of their vertical test plate and warns that without support there, weld metal rolls back and leaves underfill near the top edge. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-141` — aws_d11_weld_reinforcement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow weld reinforcement to exceed 1/8 inch on either the root side or the cap side of 3/8-inch structural plate.
- **WHEN:** Inspecting or capping 3/8-inch structural groove welds under AWS D1.1 acceptance criteria.
- **WHY:** While thicker plates (1 inch and above) allow different tolerances, 3/8-inch D1.1 structural work caps both root and surface reinforcement at 1/8 inch; reaching 5/32 to 3/16 inch creates excessive reinforcement that fails code inspection.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) measures 5/32 to 3/16 inch reinforcement on their 3/8-inch plate cap and states that for AWS D1.1 structural 3/8-inch plate, both root and cap reinforcement must stay under 1/8 inch. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-160` — nre_setup_amortization_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bury CAM programming, custom soft-jaw/fixture NRE, and setup labor inside a tiered amortized piece price without binding minimum order quantities.
- **WHEN:** When quoting low-volume custom CNC runs or tiered-volume price matrices where buyers forecast larger follow-on production batches.
- **WHY:** If the customer cuts the PO short after an initial 10-piece run or revises the CAD model before production release, the job shop eats 100% of the unrecovered CAM programming, custom fixture fabrication, and machine-setup hours.
- **PROOF:** Job-shop tiered quoting mechanics contrasting explicit line-item NRE/setup billing against per-part price amortization across prototype-to-production tiers (e.g., Qty 10 vs. Qty 100). ([source](https://apexbatch.com/blog/cnc-machining-cost))

### `METAL-171` — hydrogen_embrittlement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER electroplate or acid-pickle fasteners above 39 HRC / 390 HV without starting a 190–230 °C bake within 4 hours and before passivation sealing
- **WHEN:** When specifying electroplated zinc, zinc-nickel, or cadmium finishes on structural bolts, Grade 8/10.9/12.9 fasteners, or case-hardened screws above 32–39 HRC
- **WHY:** Applying a chromate/passivation layer before baking or delaying baking beyond 1–4 hours seals mobile atomic hydrogen inside the steel lattice, where it migrates to triaxial stress zones at the first engaged thread or under-head fillet and triggers sudden brittle snap hours after assembly.
- **PROOF:** ASTM F1941 / ISO 4042 fastener standards and Würth Industry analysis (APISA): fasteners >39 HRC / 390 HV (Class 12.9, case-hardened screws, and high-end Grade 8 / Class 10.9) snap via delayed intergranular fracture 1–48 hours after tightening unless baked 2–24 h (typically 8 h) at 190–230 °C before conversion coating. ([source](https://apisaf.com.mx/en/blog/hydrogen-embrittlement-fasteners/))

### `METAL-088` — tig_weld_tungsten_stickout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use standard short tungsten stickout when TIG plug-welding inside a recessed or chamfered bore where the cup blocks deep root access.
- **WHEN:** TIG welding the root of a deep chamfered hole or tight internal repair pocket using a small torch cup.
- **WHY:** If the tungsten does not protrude far enough to reach the bottom root before the ceramic cup hits the top rim, the arc jumps prematurely to the upper sidewalls and fails to fuse the base of the repair.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: even with a small aluminum cup left on the torch, he had to extend the tungsten stickout long enough to reach down into the bottom of the chamfered hole to establish the root weld. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-090` — tig_weld_repair_machining_allowance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a TIG weld repair flush with or slightly below the finished datum plane when handing the part back to a CNC machinist for decking.
- **WHEN:** Completing a weld build-up on a machined feature that will subsequently be faced, decked, or contoured on a mill.
- **WHY:** Any low spot or under-fill discovered after CNC setup and facing wastes hours of machine time and forces the part back to the welder for another heat cycle, risking further distortion and schedule loss.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: upon spotting a questionable low corner before decking, he added extra filler above flush, noting the worst mistake is making a machinist spend 1–2 hours setting up and decking only to discover a low spot requiring re-welding. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-091` — tig_weld_repair_excess_buildup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pile excessive, bulbous weld buildup far above the repair zone when restoring a machined edge or hole.
- **WHEN:** TIG building up a scrapped hole or chipped edge on a part scheduled for post-weld CNC milling.
- **WHY:** Excessive weld crown forces extra roughing passes and tool wear on the CNC mill, eating up machining margin and increasing heat input into the parent part unnecessarily.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: while ensuring the repair stayed proudly above flush, he emphasized building up just enough material without gross excess so the machinist does not waste time removing unnecessary weld crown. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-093` — cnc_weld_repair_hole_remachining (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plunge a high-speed steel (HSS) twist drill directly into a TIG weld-repaired bore when you can helical-interpolate it with a carbide endmill.
- **WHEN:** Re-machining a hole through ER70S-6 / 70 ksi TIG weld repair metal and its heat-affected zone prior to tapping.
- **WHY:** Localized hard spots, heat-affected zones, or slight inclusions in weld metal subject an HSS drill lip to sudden asymmetric loads and high thrust, easily chipping edges or snapping the drill in the bore.
- **PROOF:** NYC CNC and Jonathan Lewis on WW155: NYC CNC chose to helically interpolate the repaired hole back out with an endmill rather than risk an HSS drill hitting hard spots in the 70,000 PSI weld metal, which Jonathan confirmed is the safest practice. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-096` — mig_open_corner_wire_selection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use overly thick MIG wire on 1/4-inch open-corner short-arc joints when aiming for clean, TIG-like stacked-dime ripples; run 0.030" ER70S-6 wire around 18–18.5 V and 200 IPM.
- **WHEN:** Setting up short-arc MIG on a 1/4-inch open-corner joint where controlled bead profile and minimal excess heat are required.
- **WHY:** Thick wire requires higher heat input to wet out and deposits excessive metal per short-circuit cycle, overheating the open corner edges and producing bulky, over-crowned beads instead of tight ripples.
- **PROOF:** Overkill Racing and Chassis / HourGlassIngenuity: Brad noted that using overly thick wire is one of the biggest misconceptions in open-corner MIG; their crew drops to 0.030" Lincoln L-56 ER70S-6 wire at ~18–18.5 V and 200 IPM to get crisp dimes. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-098` — mig_open_corner_torch_manipulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER weld continuously straight onto the top of the molten puddle in an open-corner MIG pass without using a centered tick-tock step motion.
- **WHEN:** Manipulating the MIG gun along an open-corner joint in short-arc mode to achieve uniform stacked-dime tie-ins.
- **WHY:** Driving continuously over the top of the solidifying pool piles filler vertically into heavy, bulbous lumps instead of tying each successive ripple cleanly into the centered corner root.
- **PROOF:** Rodrigo ("Rod") at Overkill Racing and Chassis (HourGlassIngenuity): demonstrated connecting open-corner welds in a tick-tock pattern—stepping forward, downward, and slightly back up while keeping the wire centered—specifically so large unsightly lumps do not form on top of the weld. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-102` — cnc_tts_set_screw_holders (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the factory stock set screws in Tormach TTS set-screw holders; replace them with 1/4-28 or 3/8-24 upgraded set screws.
- **WHEN:** Setting up Tormach TTS set-screw tool holders for 1/4-inch or larger end mills in regular shop production.
- **WHY:** The stock set screws on Tormach TTS holders are prone to stripping their threads under normal clamping torque, compromising tool retention and risking cutter slippage or pullout mid-cut.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) specifically recommends replacing stock Tormach TTS set screws with McMaster 1/4-28 or 3/8-24 screws because the stock threads strip out. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-106` — cnc_micro_machining (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply standard 1/8-inch-plus minimum inch-per-tooth rules to micro end mills under 1/8 in (especially under 0.050 in).
- **WHEN:** Programming micro-machining toolpaths with cutters smaller than 0.125 in or 0.050 in diameter.
- **WHY:** Micro tools have tiny core cross-sections and tight flute geometries where chip evacuation dominates and standard chip-load formulas overload and snap the cutter, requiring micro-specific tooling specs.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) notes that cutters below 1/8 in (especially <0.050 in) enter micro-machining where standard IPT rules are intentionally violated and Harvey Tool specs govern chip evacuation. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-111` — cnc_adaptive_hem_roughing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to legacy 50% radial stepover roughing on CNC mills when modern ~20% WOC / up to 200% DOC adaptive toolpaths are available.
- **WHEN:** Programming roughing toolpaths in aluminum or steel with multi-flute carbide end mills.
- **WHY:** Heavy 50% radial engagement packs thick chips that struggle to clear the gullet, spikes radial cutting forces and heat, and forfeits the tool-life and core-strength gains of deeper axial, thinner radial cuts.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) calls 50% stepover 'old news' and prescribes ~20% WOC (0.05 in on a 1/4-in tool) with 100–200% DOC so thin chips evacuate cleanly through the gullet. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-121` — tig_welding_defect_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss minor TIG undercut as harmless just because TIG beads lack the gross porosity of bad stick welds.
- **WHEN:** Inspecting finished TIG welds on structural joints or alloys other than mild steel where defects appear minute.
- **WHY:** Because TIG deposits smaller welds, undercut looks minor and gets ignored, yet it still thins the base material and leaves a sharp stress-riser notch where cracks propagate.
- **PROOF:** Making mistakes with Greg ('Beginners guide to tig welding defects (part 1)') contrasts atrocious scrap stick welds with subtle TIG undercut that welders overlook despite base-metal thinning and crack-initiation risk. ([source](https://www.youtube.com/watch?v=yXLmPTtwFzE))

### `METAL-136` — open_root_tack_fitup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tack the second end of an open-root plate assembly without re-measuring and tapping the gap back to spec with spacer wire.
- **WHEN:** Fitting up open-root groove plates using a bent 3/32-inch TIG filler rod as a spacing gauge.
- **WHY:** Tacking one end of the joint first causes thermal distortion that shifts the gap on the opposite end out of tolerance; tacking the second end without tapping it back and re-verifying with the TIG wire locks in an off-spec root opening.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 1) uses a bent 3/32-inch TIG rod spacer, tacks the right side first, then explicitly taps the plates back together and re-verifies the gap with the TIG wire before tacking the other side. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-137` — open_root_restart_tie_in (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restart an open-root weld pass directly over an unfeathered tack weld or uncleaned termination.
- **WHEN:** Tying an open-root pass into an existing tack weld or restarting mid-joint in a groove weld.
- **WHY:** Without feathering the tack down to a thin edge and cleaning out the joint, the incoming arc cannot burn smoothly through the thick tack mass to reach the backside of the plate, creating incomplete penetration at the tie-in.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 1) states that on an open-root restart you should feather the tack back out and clean the joint to burn back into the backside, intentionally skipping it to demonstrate a defect. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-138` — groove_weld_fill_pass_height (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bring a groove weld fill pass flush with or proud of the base plate surface before running the final cap.
- **WHEN:** Running the final fill pass on 3/8-inch structural plate governed by a 1/8-inch maximum cap reinforcement limit.
- **WHY:** Capping on top of a flush or slightly proud fill pass leaves zero height margin for the cover bead, almost guaranteeing the finished weld reinforcement will exceed 1/8 inch (reaching 5/32 to 3/16 inch) unless the fill sits 1/16 inch below the plate surface.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) caps over a fill pass flush/slightly proud of the plate and hits 5/32–3/16 inch reinforcement, explaining they keep fill passes 1/16 inch below the plate surface to stay safely under the 1/8-inch cap limit. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-158` — bladesmithing_machining_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drill handle pin holes, cut file work, or file jimping into an as-forged blade before running 3–4 normalization cycles to cherry red.
- **WHEN:** Preparing newly forged blades fresh off the anvil or power hammer for handle drilling and decorative file work.
- **WHY:** Forging under a hammer or power hammer induces work-hardening, coarse sand-crystal-like grain, and heavy internal stress, making the steel unexpectedly hard to drill or file and leaving poor edge density until normalized.
- **PROOF:** Furnace Brook Iron Works normalizes blades 3–4 times to cherry red with air cooling before drilling pin holes, filing jimping, or doing file work, explaining that as-forged steel off the anvil or power hammer is stressed, coarse-grained, and unexpectedly hard. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-161` — as9102_fai_metrology_costing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat AS9102 First Article Inspection (FAI) as free shop overhead or quote a token flat fee without pricing drawing-balloon count and CMM hours.
- **WHEN:** When quoting low-volume aerospace, defense, or medical CNC runs carrying an AS9102 Rev C First Article Inspection requirement.
- **WHY:** A 100-to-200+ characteristic drawing requires 18 to 45+ skilled hours across ballooning, CMM programming, datum verification, and AS9102 Forms 1-3 cert collation ($1,300-$3,500+ market cost); burying that engineering burden inside a 5-to-10-piece batch price or flat $250 fee wipes out job profit on the first revision.
- **PROOF:** AS9102 FAI quoting benchmarks (simple <50-characteristic parts take 6-12 hours / $400-$1,000; complex 100-200+ characteristic parts take 18-45+ hours / $1,300-$3,500+; Delta FAIs take 3-10 hours / $250-$800). ([source](https://quotebuddy.therness.com/en/blog/ppap-fai-documentation-cost))

### `METAL-162` — five_axis_rate_and_exotic_scrap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply a flat percentage markup over 3-axis shop rates when quoting $100-$200+/hr 5-axis equipment on complex exotic-alloy work.
- **WHEN:** When a job shop quotes mixed 3-axis and 5-axis work or machines high-value Inconel and Titanium billets on high-burden trunnion centers.
- **WHY:** Applying flat 3-axis markup logic to $100-$200+/hr 5-axis spindles overprices simple parts into losing bids while underpricing 5-sided components and exotic Inconel/Titanium runs where a single tool-deflection chatter event scraps a multi-thousand-dollar billet.
- **PROOF:** CNC burden-rate benchmark ($100-$200+/hr 5-axis rate vs. $50-$90/hr 3-axis rate) and exotic-material (Inconel, Titanium) deflection scrap risk where minor chatter ruins multi-thousand-dollar blocks. ([source](https://6-cnc.com/cnc-machining-cost-guide/))
