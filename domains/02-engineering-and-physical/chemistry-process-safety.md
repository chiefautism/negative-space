# Chemistry & Industrial Process Safety (`99` walls · `6` code-provable [6.1%] · `93` informal-only · `18` Diamond S3)

> US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (75)

### `CHEM-138` — calorimetry_scale_up (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER extrapolate lab-scale stability or raw Accelerating Rate Calorimetry (ARC) self-heating rates directly to plant reactors without phi-factor and A/V Semenov correction.
- **WHEN:** Transferring exothermic synthesis recipes from 1 L laboratory glassware or high-thermal-inertia bomb calorimeters to multi-thousand-liter plant vessels.
- **WHY:** Heat generation scales with reactor volume (R^3) while jacket cooling scales with surface area (R^2), and high calorimeter thermal inertia (phi = 1 + m_b*Cp_b / m_s*Cp_s) artificially dampens dT/dt and stretches apparent Time to Maximum Rate (T_MRad), hiding detonable adiabatic runaways on plant scale.
- **PROOF:** Semenov heat-balance and DIERS/ARC calorimetry physics (TUV SUD / Fauske DIERS guidance): a 1-5 g sample in a ~10 cm3 ARC bomb with phi > 2 absorbs >50% of reaction heat into the bomb walls, masking plant adiabaticity (phi ~ 1.0) and distorting T_MRad, while scaling from 1 L to 10,000 L shrinks jacket A/V proportional to 1/R. ([source](https://www.tuvsud.com/en-gb/country/switzerland/laboratory-testing/thermal-safety))

### `CHEM-141` — relief_valve_two_phase_flow (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER size pressure relief valves on boiling, foaming, or reactive runaway vessels using all-vapor orifice equations instead of two-phase DIERS Omega-method sizing.
- **WHEN:** Sizing emergency pressure relief valves or rupture discs for exothermic runaway reactors, overfilled columns, or flashing liquid-vapor vessels.
- **WHY:** Level swell entrains liquid into the relief nozzle so flashing two-phase froth chokes at far lower mass flux and carries far less latent heat per unit mass than dry vapor, grossly undersizing an all-vapor orifice and allowing catastrophic vessel overpressure.
- **PROOF:** API 520 Annex C / AIChE DIERS two-phase methodology (ChemProCal / Allied Valve technical standards): flashing and frothy two-phase mixtures choke at critical mass fluxes predicted by the Omega (omega) expansion parameter that require substantially larger relief areas than single-phase vapor calculations. ([source](https://chemprocal.com/blog/two-phase-relief-omega-method-api-520/))

### `CHEM-087` — static_electricity_solvent_transfer (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on standard equipment bonding and grounding without inerting, anti-static additives, or reduced flow rates when transferring nonconductive flammable liquids.
- **WHEN:** When pumping low-conductivity flammable solvents (such as VM&P naphtha) into bulk storage tanks.
- **WHY:** Nonconductive liquids accumulate static electricity faster than it can dissipate through grounded tank walls, allowing a static spark discharge from the liquid or internals to ignite the explosive headspace vapor-air mixture.
- **PROOF:** USCSB investigation of the July 17, 2007 Barton Solvents explosion in Valley Center, Kansas (McClure, Holmstrom, Wark), where bonded and grounded transfer equipment still exploded while pumping VM&P naphtha. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-090` — flammable_headspace_volatility (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat less-volatile solvents like VM&P naphtha, hexane, heptane, toluene, xylene, or benzene as lower tank-explosion hazards than gasoline.
- **WHEN:** When storing or transferring intermediate-volatility flammable liquids at normal ambient storage tank temperatures.
- **WHY:** Unlike highly volatile gasoline—which typically makes tank headspaces too rich to burn—less-volatile solvents form vapor-air mixtures right inside the explosive flammable range at normal tank temperatures.
- **PROOF:** USCSB investigator Holmstrom and case study on the Barton Solvents Valley Center explosion contrasting gasoline (headspace normally too rich) against intermediate-volatility solvents. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-106` — heat_exchanger_thermal_swell (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route hot tower bottoms through a feed heat exchanger during an overpressure upset without accounting for feed preheat thermal swell.
- **WHEN:** Relieving high tower pressure or lack of outflow by opening bottom-to-storage rundown valves coupled to a feed/bottoms heat exchanger.
- **WHY:** Hot bottom liquid flowing through the exchanger suddenly spikes incoming upper-tower feed temperature (e.g., by 141 degrees F), causing liquid inside the tower to boil and swell into the overhead vapor line and pop emergency relief valves.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): opening bottom rundown to storage sent hot liquid through the heat exchanger, jumping upper-tower feed temperature by 141 degrees Fahrenheit and boiling the tower over. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-107` — distillation_upset_thermodynamics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume turning off furnace burners will arrest tower overpressure while hot rundown continues preheating incoming tower feed.
- **WHEN:** Responding to a high-pressure alarm on a liquid-packed hydrocarbon tower by cutting furnace firing while manipulating rundown flows.
- **WHY:** Turning off burners does not eliminate heat transfer across a bottoms-to-feed exchanger; once hot bottoms flow starts, the 141-degree-F feed temperature surge boils and swells the trapped inventory faster than furnace cooldown acts.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): operators shut off two furnace burners to lower pressure, yet opening hot bottoms rundown still spiked feed temperature by 141 degrees F and triggered three relief valves 150 feet below. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-120` — sds_thermal_stability_limits (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on the decomposition temperature printed on a Safety Data Sheet (SDS) as a safe thermal operating limit without running reactive hazard screening such as DSC or ARC.
- **WHEN:** When heating, drying, or holding thermally unstable solids or chlorinating agents under vacuum or steam-jacketed conditions.
- **WHY:** An SDS can report a high rapid-decomposition figure (e.g., 240–250°C) while self-accelerating decomposition begins over 150°C lower under prolonged bulk heating, silently initiating an unstoppable exothermic runaway inside an uncooled vessel.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Clearon's SDS listed CDB56 decomposition at 240–250°C, but post-incident testing proved CDB56 begins runaway decomposition at just 81°C, causing a steam-heated dryer to explode and kill 1 worker. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-147` — cryogenic_air_condensation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run uninsulated liquid nitrogen (LN2) lines or open LN2 dewars over oil, grease, or organics without air-condensation containment.
- **WHEN:** Routing non-vacuum-jacketed LN2 transfer piping or operating open cryogenic traps in ambient air near organic substrates.
- **WHY:** Because nitrogen's normal boiling point lies 13°C below oxygen's, exposed LN2 surfaces selectively liquefy atmospheric oxygen and then distill off nitrogen first, silently generating near-pure LOX drips and organic gels that ignite or detonate unexpectedly.
- **PROOF:** NASA / EIGA / University of Regina cryogenic oxygen-enrichment guidance: LN2 (-196°C) is colder than O2's boiling point (-183°C), condensing ambient air at ~50% O2 onto bare pipes; preferential N2 boil-off enriches dripping pools and unvented dewar condensates to 80%-90% liquid oxygen. ([source](https://www.uregina.ca/health-safety/assets/documents/forms-procedures/chemical/guidelines-safe-use-liquid-nitrogen-cryogenic-liquids.pdf))

### `CHEM-148` — cryogenic_oxygen_materials (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT specify aluminum alloys for dynamic oxygen valves, regulators, or high-velocity particle-impingement zones despite aluminum's static LOX tank compatibility.
- **WHEN:** Selecting structural and trim metals for high-pressure gaseous oxygen or liquid oxygen valves, seats, filters, and impingement elbows.
- **WHY:** Aluminum's static passivity vanishes the instant rubbing, galling, or entrained-particle impact breaches the brittle Al2O3 film; bare aluminum exhibits a massive heat of combustion and low promoted-combustion threshold, consuming entire components in oxygen fires.
- **PROOF:** NASA-STD-6001 / NSS 1740.15 oxygen compatibility standards (Everyspec / NASA O2 manual): while static Al tanks resist ignition via a 2342°C Al2O3 film, friction or particle impact strips that oxide skin and triggers violent promoted combustion, mandating Monel, nickel, or bronze in dynamic/filter zones. ([source](https://everyspec.com/NASA/NASA-NSS-PUBS/download.php?spec=NSS_1740x15.033322.pdf))

### `CHEM-152` — process_instrumentation_saturation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a single narrow-range level transmitter without full-column redundancy and out-of-range saturation latching during distillation or splitter startup.
- **WHEN:** Specifying vessel level instrumentation, control-room HMI indicators, and startup alarm logic for hydrocarbon distillation columns
- **WHY:** Once liquid floods past a linear level transmitter's upper tap, the sensor pegs or stops tracking column height—and specific-gravity shifts during heating can make the panel trace appear stationary or falling while liquid floods overhead lines into relief valves.
- **PROOF:** CSB BP Texas City refinery report (March 23, 2005): ISOM raffinate splitter level transmitter LT-5100 maxed out and became flooded above its measurement range, giving operators deceptive panel readings that the level was dropping while the tower catastrophically overfilled. ([source](https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf))

### `CHEM-158` — sulfidation_corrosion_inspection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on sample-based thickness checks instead of 100% component positive-material-identification and ultrasonic inspection on carbon-steel HF alkylation piping.
- **WHEN:** Setting mechanical-integrity inspection programs for carbon-steel piping exposed to high-temperature sulfidation or HF alkylation service
- **WHY:** Trace silicon-content variations across individual fittings cause localized corrosion rates orders of magnitude higher than adjacent spool pieces, allowing a single uninspected elbow to thin to paper thickness and rupture under normal operating pressure.
- **PROOF:** CSB Philadelphia Energy Solutions (PES) HF Alkylation Unit report (June 21, 2019): accelerated sulfidation corrosion thinned an uninspected pipe elbow to a fraction of a card's thickness, rupturing and causing explosions that hurled a 38-ton fragment across the Schuylkill River. ([source](https://www.csb.gov/assets/1/6/pes_final_report_published_october_2022.pdf))

### `CHEM-164` — process_startup_instrumentation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a distillation column level transmitter whose physical range covers less than the full tower or uses unverified fluid specific-gravity sheets.
- **WHEN:** When starting up tall hydrocarbon fractionation columns where liquid inventory can rise above normal operating spans.
- **WHY:** A narrow-span transmitter calibrated to the wrong fluid specific gravity pins or under-reads once liquid exceeds its tap height, displaying a reassuringly low level on the board screen even as boiling liquid floods the overhead vapor lines and blows open relief valves.
- **PROOF:** CSB Final Report on BP Texas City (March 23, 2005, published March 2007, 15 killed, 180 injured): ISOM raffinate splitter level transmitter was miscalibrated to 0.8 specific gravity from outdated sheets and had limited span, showing low level while the tower flooded overhead. ([source](https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf))

### `CHEM-157` — piping_dead_leg_polymerization (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave valved-off or inactive piping dead legs filled with uninhibited butadiene-process liquids instead of mechanically blinding, draining, and purging them.
- **WHEN:** Isolating idle piping circuits or managing stagnant dead legs in 1,3-butadiene and reactive-monomer petrochemical units
- **WHY:** Even with zero external heating or flow, stagnant monomer trapped in a closed dead leg undergoes autonomous solid popcorn-polymer growth that expands relentlessly until internal mechanical stresses burst heavy-wall steel piping.
- **PROOF:** CSB TPC Group Port Neches report (Nov 27, 2019, "The Danger of Popcorn Polymer"): self-propagating popcorn polymer grew unchecked inside an inactive piping dead leg for 114 days until internal solid expansion overpressurized and ruptured the pipe, causing major explosions. ([source](https://www.csb.gov/csb-releases-final-tpc-report-/))

### `CHEM-003` — chemical_process_scale_up (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** Do not scale an exothermic chemical process directly from a laboratory-scale reactor (e.g., 1 liter) to full commercial production (e.g., 2,500 gallons) or expand batch size (e.g., by one-third) without re-evaluating total energy release and cooling capacity at production scale.
- **WHEN:** Transferring an exothermic synthesis from benchtop R&D to full-scale batch manufacturing or increasing batch volume after initial production runs.
- **WHY:** Total exothermic energy release scales with batch volume while vessel heat-transfer capacity does not keep pace, narrowing thermal safety margins until normal cooling capacity is overwhelmed under slightly abnormal conditions.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories": T2 developed its MCMT process in a 1-liter reactor, scaled directly to a 2,500-gallon reactor, and increased batch size by one-third after 41 batches; as scale grew, cooling became progressively harder until a cooling loss caused a fatal explosion. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-139` — reactive_polymerization_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT front-load additional monomer into an initial batch charge when scaling up a semi-batch polymerization recipe, even for modest ~10% batch-size increases.
- **WHEN:** Modifying feed schedules or scaling batch sizes in exothermic addition, polymerization, or semi-batch chemical reactors cooled by overhead condensers.
- **WHY:** Semi-batch safety relies on feed-rate limitation to keep unreacted inventory low; front-loading converts the reactor into an accumulated energy reservoir whose instantaneous heat-release spike exceeds condenser heat-transfer capacity and triggers uncontrollable boiling runaway.
- **PROOF:** US CSB Investigation Report on Synthron, LLC (Morganton, NC, Jan 31, 2006): scaling an acrylic polymer batch by ~12% while front-loading the extra monomer into the initial charge (quasi-batch mode) more than doubled peak heat release in the 1,500-gal reactor, overwhelming a fouled overhead condenser and causing a fatal vapor-cloud explosion. ([source](https://www.csb.gov/file.aspx?DocumentId=5619))

### `CHEM-140` — reactive_batch_conversion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT convert an incrementally fed semi-batch exothermic process to batch heating without an emergency quench/dump system and quantitative steam-shot limits.
- **WHEN:** Executing Management of Change (MOC) from feed-controlled semi-batch operation to all-in batch heating on exothermic chemical kettles.
- **WHY:** Eliminating feed-rate control leaves operators with zero real-time throttle over reaction rate once temperature crosses onset; unmeasured steam additions push the batch into self-heating product decomposition with no quench mechanism to arrest runaway.
- **PROOF:** US CSB Report No. 1998-06-I-NJ (Morton International, Paterson, NJ, Apr 8, 1998): converting Automate Yellow 96 Dye (o-NCB + 2-EHA) from incremental semi-batch addition to batch heating with unquantified 'small shots' of steam and no quench system caused product decomposition inside a 2,000-gal kettle, blowing off the manway and injuring 9. ([source](https://www.csb.gov/assets/1/20/morton_report.pdf?13798))

### `CHEM-142` — relief_valve_backpressure_chatter (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER route a conventional spring-loaded pressure relief valve into a tailpipe or flare header where built-up backpressure exceeds 10% of set pressure or superimposed backpressure varies.
- **WHEN:** Connecting spring-loaded pressure relief devices to long discharge lines or shared closed flare headers instead of balanced-bellows or pilot-operated valves.
- **WHY:** Opening flow generates built-up tailpipe backpressure that slams the disc shut, which immediately drops header pressure and pops the disc open again at high frequency (chatter), slashing effective discharge capacity and mechanically shearing the valve stem or seat.
- **PROOF:** API Standard 520 relief valve stability criteria (iFluids engineering reference): built-up backpressure exceeding 10%-20% of set pressure or variable superimposed flare-header backpressure upsets disc-force equilibrium on conventional PRVs, causing violent chatter, seat damage, reduced flow, and stem fatigue fracture. ([source](https://ifluids.com/standard/api-520-vs-api-521-vs-api-526-relief-system-standards/))

### `CHEM-004` — combustible_dust_explosion_pentagon (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not allow fine combustible dust to accumulate on elevated beams, ledges, ducts, and equipment surfaces inside processing or furnace buildings.
- **WHEN:** Processing, chopping, drying, or conveying solid organic materials, food products, plastics, or metals in enclosed industrial facilities.
- **WHY:** Settled dust layers (which can build up several inches deep over years) supply ready fuel; an initial disturbance disperses the dust into an airborne cloud inside a confined building or equipment enclosure, supplying dispersion and confinement on top of fuel, oxygen, and ignition to produce a catastrophic explosion.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard" (2006 study of 281 fires/explosions causing 119 deaths and 718 injuries; October 29, 2003 Hayes Lemmerz aluminum wheel plant blast killing Shawn Boone; February 2008 Imperial Sugar blast). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-007` — common_cause_safeguard_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT place primary power, emergency backup generators, warehouse chillers, and backup refrigerated trailers within the same flood-elevation footprint as independent layers of protection.
- **WHEN:** Designing or operating hazardous chemical facilities that store temperature-sensitive reactive materials (such as organic peroxides) in flood-prone regions.
- **WHY:** Separate backup systems share a common-cause failure mode when all sit below the same floodwater elevation; one severe storm knocks out primary power, backup power, and refrigeration access simultaneously, removing all active heat extraction.
- **PROOF:** US Chemical Safety Board (CSB) investigation of the August 2017 Arkema Crosby, Texas chemical plant fire during Hurricane Harvey: floodwaters simultaneously disabled grid power, two emergency backup power sources, and all low-temperature warehouse chillers, and left nine refrigerated trailers stranded on flooded ground where one caught fire. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-009` — control_room_hmi_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not configure process-control HMI screens so that vessel inflows and outflows are split across separate displays without showing calculated total liquid inventory.
- **WHEN:** Monitoring continuous-feed towers or vessels during transient startup states where outlet valves can remain closed while feed pumps run.
- **WHY:** Separating inflow and outflow telemetry obscures mass-balance accumulation, preventing operators from diagnosing that rising overhead pressure is caused by liquid compression rather than simple thermal expansion.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the control panel did not display flows into and out of the ISOM tower on the same screen and did not calculate total liquid in the tower, leaving operators unaware of zero outflow as the tower filled completely. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-010` — control_room_hmi_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT configure process control room screens so that vessel inflows, outflows, and calculated total liquid inventory are hidden from a single unified view.
- **WHEN:** Designing or operating control board interfaces for hydrocarbon towers and vessels during transient startup operations.
- **WHY:** Without simultaneous mass-balance visibility (inflow, outflow, and integrated inventory), operators cannot cross-check a faulty or saturated level gauge against actual net accumulation inside the vessel.
- **PROOF:** US CSB BP Texas City (2005) investigation: the control panel did not display flows into and out of the raffinate splitter tower on the same screen and did not calculate total liquid in the tower, preventing operators from noticing zero outflow and 98 feet of liquid buildup until high-pressure alarms sounded at 12:41 p.m. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-014` — dust_collection_duct_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not operate pneumatic chip or powder transfer piping with unsealed leaks or uncleaned internal duct buildup—even when downstream drop boxes and dust collectors are present.
- **WHEN:** Blowing dried aluminum scraps or fine combustible particulates through transfer ducting to drop boxes and dust collectors adjacent to furnaces.
- **WHY:** Drop boxes only trap coarse particles and dust collectors capture downstream fines while fine combustible dust still accumulates inside transfer ducts and leaks onto furnace-area ledges, detonating rapidly once an ignition source such as a melting furnace is started.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard": at Hayes Lemmerz (Oct 29, 2003), dried aluminum chips blew through leaking piping to an outdoor steel drop box and dust collector, leaving internal duct and furnace-area dust that exploded ~10 minutes after startup. ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-015` — emergency_pressure_relief_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT route emergency pressure relief from volatile hydrocarbon process towers to an atmospheric blowdown drum that vents directly to the open air.
- **WHEN:** Designing or operating emergency relief and blowdown systems for volatile liquid hydrocarbon distillation or isomerization units.
- **WHY:** Open atmospheric blowdown drums release unburned flammable hydrocarbon vapors (and overflowing liquid) directly at ground level where they form unconfined vapor clouds capable of reaching nearby occupied structures and ignition sources.
- **PROOF:** US CSB BP Texas City (2005) investigation: when operators opened a manual chain valve to relieve compressed gases at 12:41 p.m., the unit's emergency relief system—a 1950s-era blowdown drum—vented flammable hydrocarbon vapor directly into the atmosphere next to occupied contractor trailers. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-023` — hazard_communication_standards (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on incomplete Material Safety Data Sheets (MSDS) or the absence of a comprehensive federal OSHA dust standard in place of NFPA combustible-dust practices.
- **WHEN:** Evaluating industrial dust hazards in general industry where MSDSs omit fine-particle explosibility and no single federal standard mandates specific NFPA provisions.
- **WHY:** Absence of a unified federal rule and poor MSDS communication leave facilities unaware of which NFPA engineering controls apply, allowing preventable dust explosions to continue (~70 additional explosions reported post-2005 before Imperial Sugar).
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard" (2006 CSB report, Chairman John Bresland, NFPA expert Amy Beasley-Spencer, and CSB recommendations urging OSHA to revise its Hazard Communication Standard and issue a comprehensive dust rule). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-027` — ignition_source_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT allow unisolated internal-combustion vehicles capable of engine backfiring to operate adjacent to hydrocarbon processing units where flammable vapor clouds can accumulate.
- **WHEN:** During refinery process operations or upsets near isomerization (ISOM) units where hydrocarbon vapor releases can collect at ground level.
- **WHY:** An engine backfire provides an immediate open ignition source to an unconfined vapor cloud, initiating a propagating explosion wave that accelerates through process structures and ignites multi-hour secondary fires.
- **PROOF:** In the US CSB 15th Anniversary animation of the BP Texas City refinery disaster, witnesses saw a truck backfire and ignite the vapor cloud near the ISOM unit, triggering explosions that killed 15 trailer workers, injured 180, and shut down the ISOM unit for over two years. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-033` — nitrosamine_impurity_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not manufacture, formulate, or release Prazosin Hydrochloride 2 mg capsules (or secondary/tertiary amine APIs) without controlling nitrosating agents and validating N-nitroso-prazosin Impurity C below the FDA acceptable intake (AI) limit under CGMP.
- **WHEN:** During synthesis, excipient blending, encapsulation, and stability storage of Prazosin Hydrochloride Capsules, USP, 2 mg (100-count and 1000-count bottles) under CGMP deviations.
- **WHY:** Trace nitrites or nitrosating precursors react with the amine-containing prazosin API to form the Nitrosamine Drug Substance Related Impurity (NDSRI) N-nitroso-prazosin Impurity C; exceeding the FDA acceptable intake threshold introduces probable human carcinogenic/mutagenic risk and triggers Class II regulatory recall.
- **PROOF:** FDA Drug Recall D-0202-2027 (Class II): Granules Pharmaceuticals Inc. / Exelan Pharmaceuticals recalled Prazosin Hydrochloride Capsules, USP, 2 mg (100-count NDC 76282-722-01 and 1000-count NDC 76282-722-10) due to CGMP deviations resulting in N-nitroso-prazosin Impurity C above the FDA acceptable intake limit. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0202-2027))

### `CHEM-034` — normalization_of_deviance_vent_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not normalize recurring high-pressure events in a vapor vent header caused by low-point liquid accumulation by prescribing daily manual draining.
- **WHEN:** Operating a process vent header with flawed geometry (low points trapping liquid) that routinely triggers high-pressure readings.
- **WHY:** Treating high vent-header pressure as a routine daily drainage chore masks catastrophic liquid chemical breakthroughs into the vapor header, prompting operators to open drains in response to an active pressurized toxic-liquid flood.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility", documenting how flawed vent-header design caused frequent high-pressure events and led DuPont to instruct operators to drain liquid from the vent system daily. ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-037` — particulate_hazard_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume common bulk solids (such as sugar, flour, sawdust, polyethylene, rubber, or aluminum) are non-explosive when reduced to fine particles.
- **WHEN:** Milling, chopping, drying, or handling solid organic materials, food ingredients, pharmaceuticals, plastics, or metals across non-chemical industries.
- **WHY:** Most solid organic materials and many metals will explode if particle sizes are small enough and dispersed at sufficient concentration within confinement; misunderstanding this material behavior causes plants to neglect explosion-prevention engineering controls.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard", featuring CSB investigator Blair, polyethylene dust dispersion lab tests from a North Carolina factory, and fatal blasts at Imperial Sugar (2008), Ford River Rouge (1999), Jahn Foundry (1999), Rouse Polymerics (2002), and Malden Mills (1995). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-038` — pressure_vessel_inspection_htha (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume periodic tube-side fouling disassembly and cleaning verify the structural integrity of steel heat-exchanger shells in hot hydrogen service.
- **WHEN:** Operating shell-and-tube preheat exchangers where hot reactor fluid containing hydrogen flows through the shell side and cool raw naphtha flows inside the tubes.
- **WHY:** Six-month mechanical cleanings only clear internal tube-side scale deposits while leaving undetected long-term cracking caused by tiny hydrogen atoms diffusing into and weakening the outer steel pressure-vessel shells.
- **PROOF:** US CSB "Animation of Explosion at Tesoro's Anacortes Refinery" (2010): despite taking heat exchangers offline every six months to clean tube-side scale (completed March 28–April 1), the steel shells of middle vessels in both banks had severe unknown HTHA cracking. ([source](https://www.youtube.com/watch?v=8vPaQYM-tWs))

### `CHEM-042` — process_hazard_analysis_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT dismiss flood risk in a Process Hazard Analysis (PHA) based on long-serving employees' personal memory of past flood depths, nor allow insurer flood-risk reports to remain isolated from plant operations teams.
- **WHEN:** Conducting Process Hazard Analyses (PHAs) and turnover handoffs at hazardous facilities located in federal floodplains or covered by insurer loss-prevention audits.
- **WHY:** Institutional memory under-samples tail events, causing PHA teams to omit credible flood scenarios and fail to act on external engineering warnings (like insurer floodplain designations) when management changes.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: despite the site recording three 100-year floods (one near 500-year) over 40 years and insurer FM Global issuing a September 2016 report citing federal floodplain designations, site staff (apart from a past facility manager) knew nothing of the report and the low-temperature warehouse PHA recorded no flooding risk because workers remembered water never exceeding 2 feet. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-046` — process_safety_overfill_lopa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on a single primary level-measurement device (such as a mechanical float-and-tape gauge) as the sole safeguard against overfilling flammable liquid storage tanks.
- **WHEN:** Executing bulk flammable liquid transfers (such as unloading over 10 million gallons of gasoline across multiple storage tanks over 24+ hours).
- **WHY:** When the sole primary gauge or its electronic transmitter fails, there is neither an independent high-level alarm nor an automatic overfill prevention system (safety instrumented system) to alert operators or shut off/divert flow at critically high levels, allowing uncontained tank venting (~200,000 gallons across 107 acres on a windless night) and catastrophic vapor-cloud explosion.
- **PROOF:** US CSB "Filling Blind" investigation of the October 22, 2009 Caribbean Petroleum Corporation (CAPECO) tank farm explosion (17 of 48 tanks destroyed, ~300 nearby homes and businesses damaged), featuring tank expert Phil Myers and CSB investigator Parasram. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-052` — reactive_chemical_process_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not operate an exothermic batch reactor with only a single-point city-water cooling jacket and no immediately available backup cooling system.
- **WHEN:** Running batch reactions with exothermic self-heating (such as mixing liquid chemicals and sodium metal to produce MCMT) where temperature continues rising above 300 °F–360 °F even after heating is shut off.
- **WHY:** Any blockage in the water supply piping or single valve failure disables the sole heat-removal path, allowing exothermic heat generation to outpace cooling and escalate into an uncontrollable runaway reaction faster than emergency pressure relief can safely vent.
- **PROOF:** US Chemical Safety Board (CSB) investigation talk "Runaway: Explosion at T2 Laboratories" (Visscher, Hall, Hendershot): T2 equipped its 2,500-gallon MCMT reactor with only a city-water cooling jacket; when a piping blockage or valve failure disabled cooling after external heat was turned off at 300 °F, there was no backup cooling, causing pressure to reach 400 psi, burst the rupture disc, and detonate within 10 seconds with ~1,400 lbs TNT equivalence, killing four people. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-053` — reactive_chemical_thermal_runaway (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT allow organic peroxides requiring sub-32°F storage to depend on manual tending by an on-site rideout crew or on-site refrigerated trailers trapped in a warm-climate flood zone without flood-proof continuous cooling.
- **WHEN:** Storing or staging reactive organic peroxides with a hard 32°F decomposition ceiling during multi-day severe weather in warm ambient conditions (e.g., late-summer Texas coast).
- **WHY:** Once refrigeration stops, only thermal lag prevents warming past 32°F; human rideout crews cannot remain indefinitely in rising floodwaters, and forced evacuation leaves isolated trailers unable to maintain cooling until exothermic decomposition triggers ignition.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: organic peroxides that decompose and catch fire above 32°F were moved into diesel refrigerated trailers on higher site ground tended by an 11-person rideout crew, but once rising water forced the crew to evacuate, unmonitored cooling failed and one of the nine trailers caught fire. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-054` — reactive_hazard_competency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on general chemistry or chemical engineering undergraduate degrees and general industry experience as a substitute for formal reactive-hazard training when supervising exothermic processes.
- **WHEN:** Designing, owning, or operating reactors handling reactive or exothermic mixtures capable of violent energy release under foreseeable abnormal conditions.
- **WHY:** Without specialized reactive-hazard awareness (e.g., CCPS/DIERS methodologies), operators and technical leaders underestimate both the existence of runaway chemistry and the blast magnitude, delaying evacuation and omitting engineered relief safeguards.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories" (Hendershot & CSB Board): T2's co-owners held undergraduate degrees in chemistry and chemical engineering and industry experience, yet neither was trained to recognize or control reactive hazards, resulting in inadequate safeguards and a co-owner warning staff too late before dying in the blast. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-056` — refinery_mechanical_integrity_htha (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat recurring startup leaks on shell-and-tube heat exchangers in high-temperature hydrogen service as normal operating behavior.
- **WHEN:** Restarting fouled naphtha-hydrotreater heat-exchanger banks after semi-annual offline cleaning while the companion bank remains in service.
- **WHY:** Normalizing startup leaks conditions refinery staff to treat abnormal pressure-boundary distress as routine nuisance rather than investigating long-term structural cracking from High Temperature Hydrogen Attack (HTHA) in the steel shells.
- **PROOF:** US CSB "Animation of Explosion at Tesoro's Anacortes Refinery" (March 28–April 1, 2010 naphtha hydrotreater startup). ([source](https://www.youtube.com/watch?v=8vPaQYM-tWs))

### `CHEM-060` — regulatory_compliance_process_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat the absence of explicit EPA or OSHA mandates for risk assessments and automatic overfill prevention as an acceptable safety baseline for large flammable storage facilities.
- **WHEN:** Storing large inventories of gasoline or other flammables near communities under legacy regulations that do not require formal risk assessments, regular testing/inspection, or safety instrumented overfill systems.
- **WHY:** Relying on inadequate statutory minimums leaves bulk tank farms without independent high-integrity overfill shutoff controls or risk assessments, allowing routine transfer upsets to escalate into multi-day fires and off-site blast damage.
- **PROOF:** US CSB "Filling Blind" testimony by CSB investigators Engler and Egland on CAPECO (2009) and post-Buncefield UK safety instrumented system standards, prompting CSB recommendations to EPA, OSHA, API, and fire code organizations. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-088` — tank_level_float_grounding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use tank-level measuring floats attached via loose, flexible linkage assemblies to a grounded metal tape inside tanks holding flammable vapors.
- **WHEN:** During filling or turbulent liquid transfer inside a storage tank equipped with a tape-and-float level gauge.
- **WHY:** Swirling turbulent liquid causes the float to drift and rock, creating slack in the metal tape that breaks continuity across the loose linkage; the ungrounded float accumulates static charge and sparks across the gap to ignite vapors.
- **PROOF:** USCSB investigation of the Barton Solvents explosion (July 17, 2007), where turbulent filling inside a 15,000-gallon VM&P naphtha tank slackened the metal tape and intermittently broke grounding across the float linkage. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-092` — bleve_firefighting_standoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume firefighters or responders are safe beside a flame-impinged liquefied-gas tank simply by staying away from the ends of the vessel.
- **WHEN:** When fire engulfs a pressurized liquefied-gas storage vessel (such as a propane tank) and responders approach to cool nearby structures.
- **WHY:** Flames heating the unwetted upper tank wall above the liquid level overheat and weaken the steel until the tank ruptures in a BLEVE, rocketing lethal metal fragments in all directions—not just from the tank ends.
- **PROOF:** USCSB emergency preparedness investigation (Horowitz) of the April 9, 1998 Herrig Brothers Poultry Farm 42-foot propane tank BLEVE in Albert City, Iowa, which killed two volunteer firefighters and injured seven. ([source](https://www.youtube.com/watch?v=R2Ez7lkjg1Y))

### `CHEM-094` — lpg_piping_ignition_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an excess flow valve alone as impact protection on propane piping, or site hot vaporizers within vapor-drift distance of storage tank lines.
- **WHEN:** When designing or guarding liquefied petroleum gas (propane) storage piping near vehicle paths and fired vaporizers.
- **WHY:** External mechanical impact can shear piping in a flow regime where the excess flow valve fails to seat and shut off flow, letting heavy gas drift across tens of feet to a hot vaporizer and ignite a tank-engulfing fire.
- **PROOF:** USCSB investigation of the April 9, 1998 Herrig Brothers Poultry Farm incident in Albert City, Iowa, where an ATV sheared tank piping, the excess flow valve failed to stop the leak, and propane ignited at a vaporizer 37 feet away. ([source](https://www.youtube.com/watch?v=R2Ez7lkjg1Y))

### `CHEM-095` — fcc_shutdown_slide_valve_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on closed catalyst slide valves alone to isolate regenerator air from reactor hydrocarbons during an FCC unit shutdown.
- **WHEN:** During shutdown or startup transient states of a Fluid Catalytic Cracker (FCC) when catalyst circulation stops and operating pressure balances are lost.
- **WHY:** Catalyst erodes slide valves over normal runs; once circulation stops during shutdown, catalyst falls through the eroded valve, opening an unsealed gas path that lets regenerator air flow backward into hydrocarbon-filled downstream vessels and detonate.
- **PROOF:** USCSB investigation (Owens) of the April 26, 2018 Husky Superior Refinery FCC explosion in Wisconsin, where catalyst dropped out of an eroded slide valve and let regenerator air backflow into hydrocarbons, injuring 36 workers and causing $550M in damage. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-096` — refinery_transient_hazard_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip transient isolation safeguards during refinery shutdowns near large above-ground flammable or toxic storage tanks such as hot asphalt or hydrofluoric acid (HF).
- **WHEN:** During maintenance shutdowns and startups of high-energy process units located within fragment-throw range of bulk chemical or hot-hydrocarbon storage.
- **WHY:** Transient air-hydrocarbon explosions launch heavy vessel debris hundreds of feet, puncturing adjacent storage tanks, spilling burning material over containment berms across operating units, and threatening catastrophic toxic HF releases.
- **PROOF:** USCSB investigation of the April 26, 2018 Husky Superior Refinery explosion, where vessel debris flew ~200 feet to puncture a hot asphalt tank (overflowing its containment berm) and caused a serious near-miss on an adjacent HF tank. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-097` — sodium_hydrosulfide_acid_segregation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow sodium hydrosulfide (NaHS / Nash) solutions or flakes to be heated or inadvertently mixed with any acid.
- **WHEN:** During transfer, storage, line flushing, or chemical handling of NaHS in pulp and paper mills, leather tanning, mining, or chemical transport.
- **WHY:** Heating NaHS or contacting it with acid instantaneously liberates massive volumes of colorless, flammable, and acutely toxic hydrogen sulfide (H2S) gas; improper mixing or transfer caused roughly one-third of all recorded US NaHS incidents.
- **PROOF:** CSB Video Safety Bulletin on Sodium Hydrosulfide by investigator Randy McClure (45 US incidents 1971–2004, 32 deaths, 176 injuries, including the January 2002 Alabama pulp mill incident killing 2 workers). ([source](https://www.youtube.com/watch?v=Roc6wLH1rfo))

### `CHEM-099` — distillation_startup_level_instrumentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deliberately overfill a distillation or splitter tower above the upper measurement limit of its level transmitter during unit startup.
- **WHEN:** During startup of hydrocarbon distillation towers (such as a raffinate splitter) to avoid running low level and damaging downstream furnaces.
- **WHY:** Once liquid exceeds the level transmitter's maximum span (e.g., 9 feet), control-room operators become completely blind to actual tower inventory; if a redundant high-level alarm fails, continued feed and furnace firing overfill and erupt the column.
- **PROOF:** USCSB investigation (Don Holmstrom) of the March 23, 2005 BP Texas City ISOM Unit explosion (15 killed, 180 injured), where operators routinely filled a 170-ft raffinate splitter past its 9-ft level indicator to ~13 feet. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-100` — turnaround_trailer_blast_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER site portable contractor or worker trailers close to active hazardous process units, especially during maintenance turnarounds and startups.
- **WHEN:** When staging temporary office, break, or contractor trailers for plant turnarounds near operating hydrocarbon units.
- **WHY:** Process units experience their highest explosion risk during shutdown and startup transients; locating unhardened portable trailers within the blast radius converts a process upset into mass casualties among maintenance and contractor personnel.
- **PROOF:** USCSB investigation of the March 23, 2005 BP Texas City Refinery disaster, where BP placed ten portable trailers near the ISOM unit, turning the unit explosion into 15 fatalities and 180 injuries. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-103` — process_tower_level_instrumentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a single uncalibrated tower level indicator without cross-checking inflow, outflow, and total inventory on one control screen.
- **WHEN:** Starting up or filling a tall distillation or isomerization (ISOM) tower where liquid level can exceed normal operating range.
- **WHY:** An improperly calibrated transmitter reports a safe, falling level while actual liquid rises past 15 times normal height, blinding operators until liquid floods the overhead vapor line and causes catastrophic overpressure.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): an improperly calibrated level indicator reported 8.4 feet and falling while liquid inside the tower actually rose above 15 times normal height. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-104` — control_room_hmi_mass_balance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure a process tower control panel without displaying inflows, outflows, and calculated total liquid volume on the same screen.
- **WHEN:** Designing or operating distributed control system (DCS) graphics for hydrocarbon towers during startup or abnormal fills.
- **WHY:** Separating feed and rundown flow indications and omitting a real-time inventory calculation prevents control room operators from recognizing net liquid accumulation when a level indicator drifts or fails.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): the ISOM control panel neither displayed flows into and out of the tower on the same screen nor calculated total liquid inside the tower. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-105` — emergency_relief_blowdown_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER vent flammable hydrocarbon emergency relief streams through an open-stack atmospheric blow-down drum instead of a flare or closed system.
- **WHEN:** Operating legacy refining or chemical units equipped with atmospheric knockout vessels (such as 1950s-era blow-down drums).
- **WHY:** When a major relief discharge overfills an atmospheric blow-down drum, hot liquid and vapor erupt directly from the top of the stack onto the ground, rapidly generating an unconfined, ground-hugging flammable vapor cloud.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): three relief valves sent nearly 52,000 gallons of flammable liquid into a 1950s-era atmospheric blow-down drum, erupting as a geyser and forming a vapor cloud in 90 seconds. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-108` — safety_instrumented_alarm_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate an emergency blow-down drum without a verified, working high-level alarm independent of downstream process sewer alarms.
- **WHEN:** Operating any hydrocarbon unit whose emergency relief valves discharge into a blow-down or knockout drum drained to a process sewer.
- **WHY:** If the blow-down drum high-level alarm fails to activate during a relief discharge, operators only receive indirect sewer alarms and fail to realize flammable liquid is about to erupt out of the stack.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): nearly 52,000 gallons overflowed the blow-down drum into a process sewer, but the drum's high-level alarm failed to sound, leaving operators unaware of the unfolding geyser. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-116` — batch_reactor_agitator_interlocks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER charge a flammable cooling solvent such as VM&P naphtha into a hot resin kettle (~455°F) without positively verifying the agitator is running and equipping agitator trips with audible alarms.
- **WHEN:** When adding volatile flammable solvents at the end of a high-temperature batch resin reaction to cool the reactor contents.
- **WHY:** If the agitator shuts down silently while the operator is away running lab samples, the operator can charge solvent over tens of minutes into unmixed 455°F resin, driving hazardous pressurization and vapor release that overwhelms vessel seals.
- **PROOF:** USCSB ("Low Pressure, Fatal Consequence: Explosion at Yenkin-Majestic"): Kettle 3's agitator stopped unexpectedly with no audible alarm while the operator was testing a sample in the lab; believing it was still running, the operator added flammable VM&P naphtha to 455°F resin over 26 minutes prior to the catastrophic vapor release. ([source](https://www.youtube.com/watch?v=35FkCArjLU0))

### `CHEM-117` — refinery_unit_siting_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an earthen or concrete tank containment berm will hold hot hydrocarbons if high-pressure process vessels nearby can fail and launch shrapnel into tank walls.
- **WHEN:** When evaluating separation distances, blast-debris trajectories, and dike containment around large above-ground storage tanks adjacent to FCC or high-energy process units.
- **WHY:** Explosion shrapnel flying hundreds of feet can puncture the side of an above-ground tank above grade, causing hot liquid such as asphalt to surge over the containment berm into live operating units and ignite hours later.
- **PROOF:** USCSB ("Transient Hazards: Explosion at the Husky Superior Refinery"): flying vessel debris traveled ~200 feet and punctured an asphalt storage tank; hot asphalt poured over the containment berm into operating units and ignited two hours later, nearly compromising a nearby HF tank. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-123` — pressure_vessel_relief_and_cooling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT process thermally decomposable materials in a closed vessel that lacks both rapid emergency cooling capacity and pressure relief sized for decomposition gas generation.
- **WHEN:** When repurposing existing batch dryers or pressure vessels for reactive chemicals that evolve toxic or pressurized gases upon overheating.
- **WHY:** Once decomposition starts, shutting off external steam does not stop internal self-heating; without rapid cooling or properly sized relief devices, gas generation spikes pressure until the vessel ruptures catastrophically, launching debris up to half a mile.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Optima Belle used an existing rotary double cone dryer that was not designed or sized to rapidly cool overheated CDB56 or relieve decomposition pressure, resulting in vessel fragmentation up to 0.5 miles away and a ruptured methanol line. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-129` — heat_exchanger_overpressure_protection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install isolation block valves between a shell-and-tube reboiler and its column-mounted pressure relief valve without adding dedicated vessel relief
- **WHEN:** When adding valves to parallel distillation column reboilers so one unit can be isolated for cleaning while the fractionator keeps running
- **WHY:** Closing the process block valves completely severs the standby reboiler shell from the fractionator's overhead relief valve, leaving the vessel with zero overpressure protection if liquid inside is heated.
- **PROOF:** USCSB case study "Blocked In (part 1 & 2)" on the June 13, 2013 Williams Geismar Olefins Plant explosion: valves installed in 2001 to isolate each propylene fractionator reboiler for cleaning severed the standby reboiler from the relief valve atop the column, leading to a rupture that killed 2 and injured 167. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-136` — heat_exchanger_relief_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit the blocked-in cold-side with active hot-side heating scenario when evaluating heat exchanger overpressure protection requirements
- **WHEN:** When engineers conduct hazard analyses or size pressure-relief systems for shell-and-tube heat exchangers with isolation valves
- **WHY:** Ignoring thermal expansion of trapped cold-side liquid under active hot-side heating leaves exchangers without dedicated relief devices capable of preventing rapid hydraulic shell rupture.
- **PROOF:** USCSB investigator Grim in "Blocked In (part 2)" on Williams Geismar: CSB highlighted that engineers evaluating heat exchanger overpressure protection must explicitly analyze operating the hot side while the cold side is blocked in, which a dedicated relief valve would have mitigated. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-137` — exothermic_runaway_relief (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size a runaway reactor's relief valve or cooling loop solely for normal synthesis gas evolution without testing secondary solvent decomposition thresholds.
- **WHEN:** Scaling or designing emergency relief and jacket cooling for exothermic batch reactors operating with organic solvents or reactive intermediates.
- **WHY:** Once single-point cooling fails, temperature crosses a secondary decomposition onset (e.g., solvent autocatalysis) whose exponential Arrhenius heat and gas generation rates exceed normal-synthesis venting by orders of magnitude, rupturing the vessel.
- **PROOF:** US CSB Report No. 2008-3-I-FL (T2 Laboratories, Dec 19, 2007): loss of cooling water pushed a 2,500-gal MCMT batch reactor past 390°F (199°C), triggering an uncharacterized exothermic diglyme solvent decomposition; PRV sized only for normal H2 evolution ruptured the vessel at ~1,400 lb TNT equivalent, killing 4. ([source](https://www.csb.gov/csb-finds-t2-laboratories-explosion-caused-by-failure-of-cooling-system-resulting-in-runaway-chemical-reaction-report-notes-company-did-not-recognize-hazards-of-chemical-process/))

### `CHEM-143` — rupture_disc_interspace (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install a rupture disc upstream of a pressure relief valve without an unblocked interspace telltale gauge/vent and a strictly non-fragmenting disc design.
- **WHEN:** Using a rupture disc in series beneath a PRV to isolate corrosive, polymerizing, or fouling process fluids.
- **WHY:** A rupture disc actuates on differential pressure across its faces; any pinhole leak into a sealed interspace raises downstream backpressure until the vessel must exceed MAWP to burst the disc, or disc fragments wedge under the PRV seat and block relief.
- **PROOF:** ASME Section VIII Div 1 UG-127 & API 520 Part 1 (Fike / PED-Online compliance standards): pinhole leakage into an unmonitored interspace adds trapped backpressure directly to the differential burst pressure (e.g., 20 psig trapped raises a 100 psig disc to 120 psig), while fragmenting discs are prohibited because debris jams the downstream PRV seat. ([source](https://my.fike.com/_fike_docs/Pressure_Protection/_GLOBAL_Pressure_Protection/Technical_Bulletins/TB8105_Best_Practices_for_RD_PRV.pdf))

### `CHEM-145` — dust_confinement_deflagration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT retrofit closed steel housings around open combustible-dust conveyors without explosion venting, dust extraction, and isolation dampers.
- **WHEN:** Enclosing bulk powder or granular transfer conveyors for sanitation, moisture control, or contamination prevention.
- **WHY:** Confining a dusty transfer point concentrates airborne fines above Minimum Explosible Concentration (MEC) inside a rigid vessel; ignition then builds destructive overpressure instead of harmlessly flashing, launching a high-velocity blast wave that initiates building-wide secondary explosions.
- **PROOF:** US CSB Imperial Sugar Investigation (Port Wentworth, GA, Feb 7, 2008): enclosing a sugar conveyor belt in steel housing under silos without dust extraction or venting trapped suspended dust above its explosible limit; its primary ignition blew apart the enclosure and lofted refinery dust, killing 14 and injuring 36. ([source](https://www.csb.gov/assets/recommendation/status_change_summary_osha_(imperial_sugar_r11)_c-rs_superseded_v2.pdf))

### `CHEM-146` — cryogenic_oxygen_enrichment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER locate uninsulated liquid oxygen (LOX) piping, vents, or transfer manifolds over asphalt pavement or hydrocarbon-stained surfaces.
- **WHEN:** Siting cryogenic LOX storage pads, tanker unloading stations, or uninsulated oxygen vents over outdoor paving.
- **WHY:** LOX impregnates porous asphalt hydrocarbons to create an intimate oxidizer-fuel matrix (equivalent to a liquid-oxygen explosive) that requires no spark and detonates violently upon minor mechanical impact, friction, or foot/tire shock.
- **PROOF:** NASA Safety Standard NSS 1740.15 (Safety Standard for Oxygen and Oxygen Systems, Jan 1996): liquid oxygen saturating petroleum-based asphalt or organic contaminants forms an impact-sensitive explosive mixture that detonates under mechanical shock such as dropped tools or vehicle traffic. ([source](https://everyspec.com/NASA/NASA-NSS-PUBS/NSS_1740x15_33322/))

### `CHEM-151` — self_reactive_distillation_sadt (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER distill thermally unstable solutions (e.g., hydroxylamine) or store SADT-limited peroxides without bounding concentration-driven decomposition and flood-resilient backup cooling.
- **WHEN:** Concentrating self-reactive chemicals by evaporation/distillation or storing low-SADT organic peroxides in flood- or grid-outage-prone plants.
- **WHY:** Distillation continuously raises reactive solute concentration and bottoms temperature across a steep stability cliff where onset drops below boiler temperature, while common-mode loss of refrigeration lets self-heating peroxides cross their Self-Accelerating Decomposition Temperature (SADT).
- **PROOF:** US CSB Concept Sciences Case Study (Feb 19, 1999; 5 dead when vacuum distillation concentrated hydroxylamine + potassium sulfate to explosive decomposition) & Arkema Crosby Final Report (Aug 31, 2017; Hurricane Harvey flood knocked out primary and backup power, driving organic peroxides past SADT). ([source](https://www.csb.gov/csb-releases-case-study-of-concept-sciences-explosion/))

### `CHEM-153` — facility_siting_blast_zones (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT site portable work trailers or non-essential personnel buildings within the vapor-cloud dispersion and blast-overpressure footprint of active process units or vent stacks.
- **WHEN:** Approving temporary turnaround trailers, contractor staging areas, and occupied building siting inside chemical plants or refineries
- **WHY:** Lightweight portable trailers offer virtually zero blast resistance and fail catastrophically at low overpressures while concentrating personnel inside ground-level vapor-cloud zones who have no operational role on the unit.
- **PROOF:** CSB BP Texas City refinery report (March 23, 2005): temporary portable work trailers were densely congregated feet away from the ISOM unit and blowdown drum stack, collapsing under the vapor-cloud blast and causing the bulk of 15 fatalities and 180 injuries. ([source](https://www.csb.gov/bp-america-texas-city-refinery-explosion/))

### `CHEM-154` — pressure_relief_disposal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route pressure-relief discharges from volatile light-hydrocarbon towers into atmospheric blowdown drums and vent stacks instead of a closed flare header.
- **WHEN:** Designing or modernizing emergency pressure-relief disposal systems for flammable liquid and light-hydrocarbon columns
- **WHY:** During a column liquid overfill, flashing two-phase hydrocarbon discharge rapidly overwhelms an undersized blowdown drum and vents out the atmospheric stack as an unconfined vapor/liquid cloud that drifts directly to ground-level ignition sources.
- **PROOF:** CSB BP Texas City refinery report (March 23, 2005): overpressurized ISOM raffinate splitter relief valves dumped tons of flammable hydrocarbons into an undersized blowdown drum and atmospheric stack, overflowing to produce a lethal ground-level vapor cloud explosion. ([source](https://www.csb.gov/assets/1/20/csbfinalreportbp.pdf))

### `CHEM-155` — common_cause_flood_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER colocate primary power, emergency backup generators, and secondary cooling backups at the same flood-vulnerable ground elevation for thermally unstable chemicals.
- **WHEN:** Engineering defense-in-depth refrigeration and emergency power layers for temperature-sensitive reactive chemicals in floodplains
- **WHY:** Stacked independent-looking layers share a single hydrologic common-cause failure mode: rising floodwater disables electrical generators for crew safety and simultaneously floods liquid-nitrogen and trailer backups, leaving self-accelerating peroxides uncooled.
- **PROOF:** CSB Arkema Crosby report (Hurricane Harvey, 2017): floodwaters exceeded equipment design elevations and inundated primary power, the backup generator for Low Temperature Warehouses 1–3 (forced offline when water covered its lower half), liquid nitrogen systems, and refrigerated trailers, causing organic peroxide fires. ([source](https://www.csb.gov/assets/1/20/final_arkema_draft_report_2018-05-23.pdf?16272))

### `CHEM-156` — telemetry_blackout_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT de-energize plant buildings during flood emergencies without preserving battery-backed isolated remote telemetry for critical chemical and wastewater monitoring.
- **WHEN:** Defining hurricane ride-out procedures and emergency electrical isolation plans for continuous chemical storage sites
- **WHY:** Cutting site power eliminates remote temperature and level visibility, forcing on-site personnel to wade repeatedly through energized floodwaters for manual readings just as hazardous thermal decomposition or tank overflows begin.
- **PROOF:** CSB Arkema Crosby report (Hurricane Harvey, 2017): shutting down building power to manage rising water severed remote monitoring for the wastewater treatment facility and plant systems, forcing the ride-out crew to take hourly manual readings amid floodwaters. ([source](https://www.csb.gov/assets/1/20/final_arkema_draft_report_2018-05-23.pdf?16272))

### `CHEM-167` — alarm_flood_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave distributed control systems configured without alarm rationalization and flood suppression during plant upsets.
- **WHEN:** When commissioning or modifying digital control rooms for continuous chemical, refining, or power-generation processes.
- **WHY:** Cascading electrical or process disturbances trigger hundreds of unprioritized chattering alarms per minute, saturating human working memory so operators cannot isolate the single root-cause failure before vessels overfill into flare headers.
- **PROOF:** UK HSE Report on Texaco Milford Haven Refinery explosion (July 24, 1994, Wales): during a severe electrical storm, board operators were buried by 275 alarms in under 11 minutes, leading to a vessel overflow, 20-tonne hydrocarbon release, and explosion (driving EEMUA 191). ([source](https://www.hse.gov.uk/comah/sragtech/casetexaco94.htm))

### `CHEM-044` — process_isolation_line_clearing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not flush blocked reactor piping with hot water without positively isolating valves to water-reactive or hydrate-forming chemical feedlines.
- **WHEN:** Clearing common post-shutdown reaction-piping slurry blockages connected to a methyl mercaptan feedline and storage tank during cold ambient weather.
- **WHY:** An inadvertently open isolation valve lets flush water (~2,000 pounds) backflow into the chemical feedline and storage tank; in cold weather, the water mixes with methyl mercaptan to form a solid hydrate plug that blocks the main feedline.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility" (Lannate insecticide unit, November 12–13 startup attempt). ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-063` — startup_troubleshooting_interlocks (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not leave a chemical feed pump running and a vent-header valve open while externally heating a hydrate-blocked feedline during a paused unit startup.
- **WHEN:** Closing the reactor isolation valve and stepping away after a failed startup while hot water hoses remain under pipe insulation to melt a solid methyl mercaptan hydrate above 52°F.
- **WHY:** The instant the remaining hydrate melts, the running feed pump drives pressurized liquid methyl mercaptan along the path of least resistance—straight through the open vent-header valve into a vapor vent system never designed to hold liquid, rapidly overpressurizing it.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility": on Friday at 1:30 a.m. operators closed the reactor valve and took a break while leaving the pump on, hot water hoses heating the line >52°F, and the second vent-header valve open; at 2:45 a.m. the hydrate cleared and flooded the vent header. ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-064` — thermal_coupling_in_distillation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT pump hot tower bottoms through a feed-preheat heat exchanger while diagnosing unexplained high tower pressure and unverified liquid levels.
- **WHEN:** Troubleshooting high pressure and lack of outflow on a heated distillation/splitter tower when true internal liquid height is unknown.
- **WHY:** Routing hot bottom product through a feed/bottoms heat exchanger rapidly transfers heat into the upper feed stream (+141°F spike), flashing and thermally expanding liquid trapped high in an overfilled tower and causing violent pressure surge and liquid carryover into relief lines.
- **PROOF:** US CSB BP Texas City (2005) investigation: after 12:41 p.m. high-pressure alarms, operators opened the valve to send very hot bottoms from the tower to storage; passing through the heat exchanger suddenly raised the temperature of liquid entering high up the tower by 141°F right before ~1:00 p.m., driving the catastrophic release. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-089` — nonconductive_fluid_pumping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT repeatedly cycle transfer pumps on and off or draw air, water, or sediment into lines when pumping nonconductive flammable solvents.
- **WHEN:** When switching hoses between tank trailer compartments or transferring low-conductivity hydrocarbons into storage tanks.
- **WHY:** Switching compartments draws air bubbles into the line while water, sediment, and repeated pump starting and stopping create multi-phase turbulence that generates static charge far faster than the liquid can relax it.
- **PROOF:** USCSB investigator Holmstrom on the Barton Solvents VM&P naphtha explosion, identifying hose switching across three trailer compartments, air entrainment, pump start-stop cycling, and tank water/sediment as static accelerators. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-098` — h2s_olfactory_fatigue_detection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on your sense of smell (the "rotten egg" odor) to judge whether hydrogen sulfide (H2S) gas is present or at safe levels.
- **WHEN:** Whenever working around NaHS, acid-sulfide reactions, or any process capable of releasing H2S gas.
- **WHY:** Although H2S smells like rotten eggs at low concentrations, rising concentrations rapidly deaden the olfactory nerve (olfactory fatigue), tricking workers into thinking the gas dissipated right before respiratory paralysis and death.
- **PROOF:** CSB Sodium Hydrosulfide Video Safety Bulletin (Randy McClure), warning workers against relying on odor rather than engineering ventilation, H2S gas detectors, and PPE. ([source](https://www.youtube.com/watch?v=Roc6wLH1rfo))

### `CHEM-111` — vapor_cloud_ignition_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER park or idle diesel vehicles within vapor-cloud reach of hydrocarbon blow-down drums, vents, or emergency relief stacks.
- **WHEN:** Operating pickup trucks or diesel mobile equipment near hydrocarbon process units during startups, upsets, or potential releases.
- **WHY:** Flammable vapor drawn into a diesel air intake fuels uncontrollable engine overspeed that operators cannot shut off with the ignition switch, followed by an engine backfire that detonates the surrounding vapor cloud.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): two workers idled a pickup truck about 25 feet from the blow-down drum; flammable vapor entered the diesel intake, caused uncontrollable racing, and a backfire ignited the cloud. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-125` — batch_dryer_upset_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reintroduce steam heating to a batch dryer after an unexplained operational stop without first ruling out thermal decomposition when moisture targets are failing to drop.
- **WHEN:** When restarting a stalled thermal drying cycle after troubleshooting operational abnormalities on a heat-sensitive or oxidizing powder.
- **WHY:** Reapplying jacket steam to material that has already suffered thermal stress pushes decomposing solids deeper into self-accelerating exotherm, turning a stalled batch into an uncontrollable runaway pressure spike.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): after stopping the rotary dryer for an hour to troubleshoot late-afternoon problems, workers restarted rotation and reintroduced steam; within hours the CDB56 showed dark specks, self-heated after steam shutoff, and detonated. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-130` — heat_exchanger_startup_operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open the hot-side heating medium into a standby shell-and-tube heat exchanger while its cold process side remains blocked in from pressure relief
- **WHEN:** When bringing an idle or standby reboiler online during plant operations to restore heat duty after fouling degrades the active unit
- **WHY:** Hot-side flow rapidly heats trapped cold-side liquid, causing hydraulic thermal expansion that completely fills the confined shell and violently ruptures the vessel within minutes.
- **PROOF:** USCSB case study "Blocked In (part 2)" on Williams Geismar: an operations supervisor opened hot water valves to a standby reboiler while its shell remained blocked from the relief valve; trapped liquid propane heated, expanded, and violently ruptured the shell in 3 minutes, killing 2 workers. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-131` — idle_process_vessel_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a standby process vessel isolated behind closed block valves for months is empty of flammable liquid before introducing heat
- **WHEN:** When returning an out-of-service heat exchanger or process vessel to service after prolonged standby isolation from a hydrocarbon unit
- **WHY:** During months offline, leaking block valves or a mistakenly opened valve silently accumulate liquid hydrocarbon inside the closed shell, creating an explosive thermal-expansion bomb once heated.
- **PROOF:** USCSB case study "Blocked In (part 2)" on Williams Geismar: during 16 months out of service behind closed block valves, liquid propane entered the standby reboiler shell through a leaking or mistakenly opened valve, fueling the fatal explosion when hot water was turned on. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-144` — combustible_dust_housekeeping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tolerate fugitive combustible dust layers >= 1/32 inch (0.8 mm) on horizontal ledges, beams, or above suspended ceilings across >= 5% of a room's footprint.
- **WHEN:** Assessing explosion risk in facilities handling sugar, grain, polymer, or pharmaceutical powders with elevated structural steel or drop ceilings.
- **WHY:** A minor primary puff or equipment failure creates a pressure wave that dislodges millimeter-thin settled dust layers into a dense airborne cloud at optimal stoichiometric concentration, driving cascading secondary deflagrations that collapse multi-story brick and steel structures.
- **PROOF:** US CSB West Pharmaceutical Services (Kinston, NC) & Didion Milling (Cambria, WI, 5 killed, 14 injured) investigations citing NFPA 654: a 1/32-inch layer (paperclip thickness) of fine dust over >=5% of floor/overhead area (including hidden ceiling plenums) provides sufficient mass to loft and fuel catastrophic structural secondary deflagrations. ([source](https://www.csb.gov/assets/1/6/csb_cdl_fact_sheet_-_combustible_dust.pdf))

### `CHEM-149` — cryogenic_nitrogen_asphyxiation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lean into purged manways or enter cryogenic vapor fogs without continuous O2 monitoring and SCBA, relying on physical air-hunger cues.
- **WHEN:** Working around nitrogen-purged process vessels, open top manways, or liquid-nitrogen immersion freezers and overflow plumes.
- **WHY:** Because lungs still exhale CO2 normally while inhaling pure nitrogen, no hypercapnic suffocation alarm fires; blood oxygen drops abruptly across the alveolar membrane and triggers sudden collapse in one to two breaths, often claiming would-be rescuers.
- **PROOF:** US CSB Valero Delaware City (Nov 5, 2005; 2 dead leaning into N2-purged 24-in hydrocracker manway) & Foundation Food Group (Jan 28, 2021; 6 dead from bent LN2 freezer bubbler tube): pure N2 causes incapacitation within 1-2 breaths because human respiratory drive senses CO2 buildup, not O2 absence. ([source](https://www.csb.gov/csb-to-conduct-full-investigation-of-nitrogen-incident-at-valero-delaware-city-refinery/))

### `CHEM-150` — reactive_chemical_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER water-wash headers connected to water-reactive toxics (e.g., MIC) using valve closure alone without slip blinds, nor route such vents through carbon steel.
- **WHEN:** Clearing plugged vent headers on storage tanks holding water-reactive chemicals or selecting metallurgy for reactive vent piping.
- **WHY:** Single or leaking isolation valves pass wash water into storage tanks where exothermic hydrolysis heats the inventory; resulting acidic corrosion strips iron from carbon steel, and dissolved iron acts as a potent homogeneous catalyst that accelerates polymerization runaway.
- **PROOF:** IChemE / CCPS Bhopal Disaster analyses (Dec 3, 1984): bypassing slip-blind isolation during vent-header water washing let water backflow via leaking valves/jumper line into 42 tonnes of chilled-off MIC in Tank E-610; acid corrosion of carbon-steel piping leached iron ions that catalyzed runaway MIC trimerization. ([source](https://www.icheme.org/media/12469/sieso-2019.pdf))

## Tier A — Empirical Failure Modes & Postmortems (23)

### `CHEM-078` — nfpa_oxidizer_flammability_misreading (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret an NFPA 704 red flammability rating of 0 on a strong oxidizer as indicating low fire hazard.
- **WHEN:** When assessing fire and ignition risks from NFPA 704 diamonds for hypergolic or powerful oxidizers such as ClF3, F2, or perchloric acid.
- **WHY:** The NFPA red flammability diamond exclusively scores flash point as a fuel forming an ignitable mixture with air; powerful oxidizers cannot burn in air so they score 0 despite violently igniting other materials on contact, requiring inspection of the yellow reactivity and white special-hazard diamonds instead.
- **PROOF:** NFPA 704 Fire Diamond and MSDS evaluation of chlorine trifluoride (ClF3, Flammability 0 / Reactivity 3), fluorine, and perchloric acid. ([source](https://chemistry.stackexchange.com/questions/698/flammability-nfpa-how-is-it-defined))

### `CHEM-160` — shift_handover_isolation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT suspend an incomplete Permit-to-Work at shift end without placing a physical lockout tag on the equipment starter.
- **WHEN:** When maintenance leaves open piping sealed only by temporary blind flanges across a shift-change handover.
- **WHY:** Verbal handovers routinely drop uncompleted sub-tasks under shift-end fatigue; when an active backup unit trips, incoming operators desperate to restore output default to partial control-panel state and energize equipment sealed only with loosely secured temporary blanks.
- **PROOF:** Piper Alpha disaster (July 6, 1988, 167 fatalities): a fitter suspended the PSV recertification permit at shift end leaving a loosely secured blind flange and no physical tag on Pump A's starter; when Pump B tripped, the night shift restarted Pump A, triggering fatal explosions. ([source](https://risk-engineering.org/concept/PiperAlpha))

### `CHEM-162` — safety_instrumented_systems (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy an ultimate high-level safety switch whose test linkage or override keyswitch can fail silently into an inoperable state.
- **WHEN:** When specifying or maintaining Independent High-Level Switches (IHLS) wired to shut down incoming pipeline supply valves.
- **WHY:** Periodic proof-testing mechanisms that physically decouple or override the trip path without generating an unmistakable control-room fault alarm turn safety testing itself into a common cause of dormant failure, leaving the last line of defense dead during a real overfill.
- **PROOF:** Buncefield MIIB investigation & HSE Safety Alert (July 2006 following Dec 11, 2005 Tank 912 explosion): revealed hidden vulnerabilities where override keyswitches or physical test linkages left ultimate high-level alarm/trip switches unverified or inoperable. ([source](https://www.fabig.com/media/tpuaseey/buncefield-incident-miib-final-report-volume-1-dec2008.pdf))

### `CHEM-079` — clf3_water_sand_extinguishing_failure (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to extinguish a chlorine trifluoride (ClF3) fire with water or sand.
- **WHEN:** During fire response to spills or ignitions involving chlorine trifluoride (ClF3).
- **WHY:** ClF3 reacts exothermically with water to generate steam clouds laced with HCl, HF, chlorates, and fluorides; it also sets sand on fire and, because ClF3 vapor/liquid is denser than air, pools underneath sand and continues oxidizing fuels without needing atmospheric oxygen.
- **PROOF:** Dr. Derek Lowe's 'Sand Won't Save You This Time' analysis and ClF3 MSDS reactivity/density behavior. ([source](https://chemistry.stackexchange.com/questions/698/flammability-nfpa-how-is-it-defined))

### `CHEM-081` — skin_acid_burn_neutralization_exotherm (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply a base such as sodium bicarbonate to neutralize a concentrated acid spill on human skin.
- **WHEN:** Immediately following skin or eye exposure to concentrated mineral acids in a lab or industrial setting.
- **WHY:** Direct acid-base neutralization on tissue releases large amounts of exothermic reaction heat, compounding chemical corrosion with severe thermal burns; immediate high-flow flushing with 15-20 °C running water for 10-20 minutes is required to wash away acid and dissipate heat faster than tissue damage occurs.
- **PROOF:** R. Rossi, 'Erste hilfe bei akuten Notfällen - Begleitheft zu Jander - Blasius' (2005, p. 11f) and concentrated sulfuric acid beaker-failure emergency shower case. ([source](https://chemistry.stackexchange.com/questions/35016/acid-accident-treatment))

### `CHEM-071` — hra_skos_ontology_omission (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a standard SKOS export alone to represent negative coverage or unmapped PIFs in an HRA crosswalk
- **WHEN:** When exporting an IDHEAS-G or multi-framework HRA PIF ontology to SKOS without a companion full-contract RDF sidecar
- **WHY:** Standard SKOS mapping expressions retain all 90 positive PIF alignments while silently omitting explicit no-counterpart assertions (6 omitted) and coverage-gap records (7 omitted), causing consumers to misread unrepresented framework gaps as absent data unless recovered via the 600-triple RDF sidecar.
- **PROOF:** ehs-human-factors-ontology README.md translation audit finding: standard SKOS export retains 90 PIF mapping expressions but omits 6 explicit no-counterpart assertions and 7 coverage-gap records, requiring a 600-triple RDF sidecar. ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/README.md))

### `CHEM-072` — hra_cream_organization_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invert CREAM AdequacyOfOrganisation into a single IDHEAS-G HumanContext factor during incident coding crosswalks
- **WHEN:** When translating CREAM Common Performance Conditions (hollnagel1998) back to IDHEAS-G HumanContext PIFs in chemical or industrial HRA
- **WHY:** Three distinct IDHEAS-G factors—ehs:Staffing (broader), ehs:WorkProcesses (broader), and ehs:TeamAndOrganizationFactors (close)—all map onto the single external factor xw:cream-AdequacyOfOrganisation, so an unguarded reverse crosswalk conflates staffing deficits, broken work processes, and team/organization failures.
- **PROOF:** ehs-human-factors-ontology crosswalk/crosswalk.csv Rows 5 (ehs:Staffing, broader), 9 (ehs:TeamAndOrganizationFactors, close), and 23 (ehs:WorkProcesses, broader) all mapping to xw:cream-AdequacyOfOrganisation (source_refs: hollnagel1998). ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/crosswalk/crosswalk.csv))

### `CHEM-073` — hra_noise_communication_partial_match (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat IDHEAS-G NoiseAndCommunicationPathways and CREAM CrewCollaborationQuality as symmetric or equivalent PIFs
- **WHEN:** When crosswalking operational-context acoustic/communication hazards between IDHEAS-G and CREAM (hollnagel1998)
- **WHY:** ehs:NoiseAndCommunicationPathways maps to xw:cream-CrewCollaborationQuality only as a partial match because only the communication-pathway half of the IDHEAS-G factor overlaps, so treating the crosswalk as complete silently drops physical workplace noise hazards from CREAM-based assessments.
- **PROOF:** ehs-human-factors-ontology crosswalk/crosswalk.csv Row 28: ehs:NoiseAndCommunicationPathways mapped to xw:cream-CrewCollaborationQuality with match_strength 'partial' and note 'Only the communication-pathway half of the local factor overlaps.' ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/crosswalk/crosswalk.csv))

### `CHEM-091` — msds_static_hazard_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a supplier Material Safety Data Sheet (MSDS) provides complete static-accumulation warnings, conductivity data, or tank-headspace ignition precautions.
- **WHEN:** When writing operating procedures, grounding specs, or inerting requirements for bulk nonconductive flammable liquids.
- **WHY:** Most chemical MSDSs omit electrical conductivity values, tank-headspace flammability warnings, and precautions beyond basic bonding and grounding, leaving crews unaware of internal spark ignition hazards.
- **PROOF:** USCSB audit of 62 MSDSs for widely used nonconductive liquids (Wark and McClure) following the Barton Solvents explosion, finding only 3 listed conductivity test data and only 1 warned of ignitable tank vapor-air mixtures. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-110` — startup_exclusion_zone_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a hazardous process unit startup without notifying and clearing non-essential maintenance contractors from adjacent site trailers.
- **WHEN:** Starting up a high-hazard refining or chemical unit while unrelated maintenance contractors occupy nearby trailers or return from off-unit breaks.
- **WHY:** Contractors outside the operations loop have no visibility into startup upsets and enter blast-zone trailers right as overfill or relief events escalate, eliminating any chance of preemptive evacuation.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): maintenance contractors not involved in ISOM operations returned from a safety lunch to a trailer next to the blow-down drum, completely unaware of the startup and looming danger. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-119` — reactive_chemistry_hazard_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat the absence of mandatory process-safety regulations for a reactive mixture as proof that standard batch controls are sufficient to prevent runaway or gas-generating reactions.
- **WHEN:** When designing or operating manual batch blending processes involving polymers, caustics, or other chemicals outside standard PSM regulatory thresholds.
- **WHY:** Reactive chemical hazards are harder to anticipate than simple flammability or toxicity; without formal reactivity screening and engineered drum-verification controls, inadvertent mixing produces sudden flammable gas or exotherms that destroy entire production bays.
- **PROOF:** USCSB ("Incompatible Chemicals: Explosion at AB Specialty Silicones"): CSB noted that companies are often not legally required to implement basic reactive-hazard management systems, leaving AB Specialty unprotected against an inadvertent XL-10 and KOH mix that killed 4 workers. ([source](https://www.youtube.com/watch?v=8j8EprZP4IE))

### `CHEM-121` — toll_manufacturing_tech_transfer (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer a hazardous chemical process to a toll manufacturer without auditing archival internal test reports and including all known low-temperature decomposition data in the technology package.
- **WHEN:** When contracting a third-party toller to run batch chemical processing, dehydration, or drying operations on your company's feedstock.
- **WHY:** If the client omits legacy internal studies documenting low-temperature instability and provides only an inaccurate SDS, the toller assumes its jacket temperatures are safely below decomposition onset and unknowingly drives the batch into runaway.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Clearon possessed 1970s–1980s predecessor reports showing CDB56 decomposed far below its 240–250°C SDS value, yet omitted those reports from the technology package sent to Optima Belle. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-127` — chemical_tolling_hazard_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER outsource hazardous chemical processing through tolling brokers without mutual PHA participation and full process-knowledge transfer to the toll manufacturer
- **WHEN:** When a chemical producer augments in-house capacity via a tolling broker or third-party contract manufacturer for reactive chemical processing
- **WHY:** Layering tolling brokers fragments hazard communication so the toll facility runs unfamiliar reactive materials on unvetted equipment without recognizing runaway decomposition hazards, causing fatal explosions.
- **PROOF:** USCSB investigation "Outsourcing Responsibility: Explosion at Optima Belle (part 4)": Clearon contracted through tolling broker Richmond Chemical to Optima Belle without CCPS-guided process knowledge exchange, hazard characterization, or mutual PHA involvement, leading to the fatal CDB56 explosion. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-128` — reactive_chemical_psm_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat exemption from OSHA PSM or EPA RMP regulated chemical lists as proof that a reactive material needs no formal process safety controls
- **WHEN:** When screening a reactive chemical process to determine whether to apply formal hazard analysis and risk mitigation systems
- **WHY:** Many reactive chemicals capable of violent self-accelerating decomposition fall outside OSHA PSM and EPA RMP coverage, leaving facilities unprotected against fatal thermal runaway explosions if they rely solely on regulatory triggers.
- **PROOF:** USCSB investigation "Outsourcing Responsibility: Explosion at Optima Belle (part 4)": CDB56 underwent fatal self-accelerating decomposition and exploded at Optima Belle despite not being regulated under OSHA's Process Safety Management standard or the EPA's Risk Management Program rule. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-159` — permit_to_work_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue unlinked Permits-to-Work for parallel maintenance and safety-device removal on the same equipment train.
- **WHEN:** When scheduling concurrent mechanical overhauls and pressure-relief recertification on isolated process trains.
- **WHY:** Operators checking only the main equipment permit see a routine mechanical isolation and miss that a downstream relief valve has been removed behind a temporary blind flange, causing them to re-pressurize an unsealed line under production urgency.
- **PROOF:** Piper Alpha Inquiry (July 6, 1988, Lord Cullen, Occidental Petroleum): 2 separate unlinked permits were issued for Condensate Pump A overhaul and its PSV removal; night shift restarted Pump A after Pump B tripped, blowing the temporary blind flange and killing 167 men. ([source](https://www.icheme.org/media/1988/lpb261_pg25.pdf))

### `CHEM-163` — protection_layer_independence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER credit primary control gauges and ultimate safety trips as independent layers if shared human or maintenance practices can disable both.
- **WHEN:** When modeling Safety Integrity Levels (IEC 61508/61511) for high-consequence tank overfill or runaway-reaction prevention.
- **WHY:** Risk assessments assume multiplicative fault probabilities across independent layers, but shared maintenance neglect, known recurring instrument sticking, and unverified test resets couple both layers into simultaneous failure during a single unattended transfer.
- **PROOF:** Buncefield Depot (December 11, 2005, HOSL Tank 912): both the ATG servo gauge (mechanically stuck) and the separate IHLS (meant to trip FinaLine and BPA pipeline valves) failed simultaneously, allowing petrol to pour from roof vents into a massive vapor cloud. ([source](https://www.gexcon.com/resources/blog/learnings-from-the-buncefield-oil-storage-depot-explosion-the-second-key-question-2/))

### `CHEM-165` — facility_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER site unhardened temporary contractor trailers inside potential vapor-cloud blast radii of hydrocarbon process vents.
- **WHEN:** When staging turnaround contractors or mobile offices near active refining, petrochemical, or pressure-relief units.
- **WHY:** Because trailers are classified as "temporary" non-process structures, organizations exempt them from blast-resistant building codes and place dense worker populations feet from relief stacks—turning a single hydrocarbon release into mass-casualty structural collapse.
- **PROOF:** BP Texas City explosion (March 23, 2005, 15 dead, 180 injured): all 15 fatalities occurred because temporary occupied contractor trailers were sited 120–150 feet from the ISOM unit's atmospheric blowdown stack, prompting API RP 753 portable-building siting rules. ([source](https://www.ehstoday.com/archive/article/21913812/bp-final-report-confirms-that-personnel-failures-sparked-texas-city-tragedy))

### `CHEM-166` — relief_discharge_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT retain grandfathered atmospheric blowdown vent stacks as pressure-relief endpoints for volatile flammable hydrocarbons.
- **WHEN:** When designing or auditing pressure-relief discharge headers on distillation towers, reactors, or isomerization units.
- **WHY:** Unlike closed flare systems that safely combust relieved vapors at elevation, undersized atmospheric blowdown drums eject hot two-phase liquid geysers directly to ground level during column overfills, guaranteeing an unconfined vapor cloud near ignition sources.
- **PROOF:** CSB Final Report on BP Texas City (March 23, 2005, 15 fatalities): overfilled ISOM raffinate splitter forced relief valves open, dumping massive flammable liquid into an outdated, undersized blowdown drum and atmospheric vent stack, generating the lethal vapor cloud. ([source](https://www.icheme.org/media/4611/lpb192pg3-12.pdf))

### `CHEM-075` — peroxide_oxidizer_water_suppression (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use water-based fire suppression on tert-butyl-hydroperoxide (NFPA 4-4-4 oxidizer) fires; use foam or CO2 extinguishers instead.
- **WHEN:** During fire suppression or spill response involving tert-butyl-hydroperoxide or similarly rated NFPA 4-4-4 marginally water-soluble organic oxidizers.
- **WHY:** Tert-butyl-hydroperoxide is only marginally soluble in water and floats on top of it, so applying water spreads the burning liquid across the surface without extinguishing it, rendering water-based suppression ineffective compared to smothering foam or CO2.
- **PROOF:** Government MSDS analysis of tert-butyl-hydroperoxide (NFPA 4-4-4, strong oxidizer) documenting marginal water solubility and surface floating behavior. ([source](https://chemistry.stackexchange.com/questions/4135/is-there-any-substance-thats-a-4-4-4-on-the-nfpa-diamond))

### `CHEM-076` — chloroform_nitrile_glove_dissolution (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on standard nitrile (NBR) gloves as a protective barrier when handling chloroform.
- **WHEN:** Whenever handling neat or concentrated chloroform (CHCl3) during transfers, extractions, or spill cleanup.
- **WHY:** Chloroform rapidly permeates nitrile rubber (poly(butadiene/acrylonitrile)), intercalates between polymer chains, and thermodynamically solvates the network (up to 18% polymer mass solubility), causing rapid swelling and complete loss of mechanical barrier integrity as chains separate.
- **PROOF:** Polymer solubility data for poly(butadiene/acrylonitrile) showing up to 18% mass solubility and rapid permeation in chloroform. ([source](https://chemistry.stackexchange.com/questions/54/how-does-chloroform-degrade-nitrile-gloves))

### `CHEM-080` — volatile_acid_plastic_permeation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store concentrated volatile acids long-term in plastic bottles or inside cabinets containing metal hardware or electronics.
- **WHEN:** When storing volatile concentrated mineral or organic acids (especially 32% HCl, HNO3, or glacial acetic acid) over weeks or months.
- **WHY:** Even thick plastic bottles allow acid vapor diffusion and undergo mechanical neck/cap deformation that breaks seal impermeability over time, releasing corrosive acid vapors (detectable as white NH4Cl crust with ammonia) that rapidly rot surrounding metal parts and electronics; use glass bottles with PTFE-ringed safety caps.
- **PROOF:** Workshop corrosion failure of an IKEA cabinet's metal hardware storing 32% HCl, 30% H2SO4, 85% H3PO4, 10% HNO3, and 98% CH3COOH in sealed plastic bottles. ([source](https://chemistry.stackexchange.com/questions/83845/how-to-properly-store-acids-at-home))

### `CHEM-082` — dioxygen_difluoride_thermal_runaway (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER warm dioxygen difluoride (O2F2 / FOOF) toward room temperature or let it contact standard inorganic or fireproof materials such as sand, concrete, brick, iron, copper, asbestos, or fiberglass.
- **WHEN:** During synthesis, cryogenic containment (even at -160 °C), or handling of dioxygen difluoride (O2F2).
- **WHY:** O2F2 locks high formation energy (700 °C synthesis) into unstable bonds so it decomposes exothermically even in isolation at -160 °C into OF2 and O2, driving thermal runaway and guaranteed explosion near room temperature, while explosively oxidizing classically non-combustible containment materials (sand, concrete, metals, asbestos, fiberglass) on contact.
- **PROOF:** Dr. Derek Lowe's 'Things I Won't Work With' characterization of dioxygen difluoride (O2F2) synthesis energy (700 °C) and -160 °C decomposition into OF2 and O2. ([source](https://chemistry.stackexchange.com/questions/4624/please-explain-why-dioxygen-difluoride-is-so-dangerous))

### `CHEM-161` — alarm_normalization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow operators to use safety high-level tank alarms as routine operational cues for stock management.
- **WHEN:** When monitoring bulk flammable liquid transfers into atmospheric storage tanks during unattended or multi-pipeline fills.
- **WHY:** Using safety alarms for everyday batch control desensitizes operators to boundary excursions and masks recurring gauge faults; when an Automatic Tank Gauge mechanically freezes below actual liquid height, the silence of normalized alarms removes all warning before overfill.
- **PROOF:** Buncefield Depot explosion (December 11, 2005, HOSL West Tank 912): MIIB and HSE found operators relied on routine gauges and alarms for stock management while Tank 912's ATG servo gauge stuck mechanically, freezing the level readout as unleaded petrol overflowed roof vents. ([source](https://humanfactors101.com/incidents/buncefield-11-december-2005/))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `CHEM-083` — food_grade_reagent_bench_exposure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER handle pure concentrated food-flavoring reagents on an open lab bench without a fume hood on the assumption that food ingredients are inherently safe.
- **WHEN:** When opening, weighing, or formulating pure neat flavoring or aroma chemicals (e.g., diacetyl, allyl hexanoate, cinnamaldehyde) during 8-hour/5-day lab shifts.
- **WHY:** Consumer safety applies only to ppm-to-ppb trace levels in finished food; opening pure reagent bottles on a benchtop—especially in older rooms with inadequate air turnover—exposes workers to high-concentration chronic inhalation of severe irritants and toxicants (such as diacetyl and allyl hexanoate) that require SDS-mandated fume hood containment.
- **PROOF:** Formulation lab exposure report contrasting ppm-ppb food concentrations against 8-hour/5-day unventilated bench exposure to pure benzaldehyde, cinnamaldehyde, limonene, diacetyl, and allyl hexanoate. ([source](https://chemistry.stackexchange.com/questions/139930/is-this-poor-laboratory-safety))
