# Chemistry & Industrial Process Safety (`146` walls · `6` code-provable [4.1%] · `140` informal-only · `38` Diamond S3)

> US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (113)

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

### `CHEM-173` — combustible_dust_collector_explosibility (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER declare a baghouse or cartridge dust collector non-explosible by dividing inlet airflow into inlet solids flowrate and excluding particles >425 microns.
- **WHEN:** When conducting Dust Hazard Analyses (DHA) or explosibility calculations for pneumatic conveying and pulse-jet dust collectors.
- **WHY:** Filter media strip and accumulate the finest dust fraction—which carries lower MIE and higher KSt—into filter cakes; periodic compressed-air pulse-jet cleaning dislodges transient clouds inside the collector well above MEC even when duct concentration is well below MEC.
- **PROOF:** Didion Milling (2017, Cambria, WI): Didion's 2013 calculations excluded particles >425 microns and computed a maximum supply-duct concentration of 12% of MEC for the Dry Grit Filter; during the May 31 blast, the Dry Grit Filter overpressured and vented a fireball seconds after the 1B explosion, killing 5 and injuring 14. ([source](https://www.csb.gov/didion-milling-company-explosion-and-fire-/))

### `CHEM-177` — toxic_building_ventilation_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design enclosed manufacturing building dilution ventilation solely to stay below 25% LEL when toxic gases like methyl mercaptan or chlorine are piped indoors.
- **WHEN:** When evaluating HVAC, local exhaust, and open-trench floor drains for enclosed chemical process buildings handling acute toxics.
- **WHY:** Flammable lower explosive limits (39,000 ppm for methyl mercaptan) sit orders of magnitude above acute toxic lethality and OSHA PEL (10 ppm), so LEL-sized dilution airflows—especially with inoperable fans—cannot prevent fatal inhalation atmospheres during liquid drain events.
- **PROOF:** DuPont La Porte (2014, La Porte, TX): Lannate building ventilation was designed only to hold flammables below 25% of LEL (methyl mercaptan LEL is 3.9% = 39,000 ppm), auditors flagged the flaw 5 years earlier without closure, and both rooftop fans were broken despite an urgent work order a month prior—resulting in 4 fatal asphyxiations/poisonings. ([source](https://www.csb.gov/dupont-la-porte-facility-toxic-chemical-release-/))

### `CHEM-179` — butadiene_popcorn_polymer_dead_legs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict dead-leg flushing and inspection procedures to spare pumps without flagging active piping isolated by an out-of-service primary pump.
- **WHEN:** When isolating pumps or taking piping sections offline for repair in high-purity (>80–95%) 1,3-butadiene or conjugated-diene service.
- **WHY:** An offline primary pump dead-ends its entire suction header up to the column; trapped high-purity butadiene depletes volatile inhibitor and grows cross-linked popcorn polymer exponentially—rupturing chain bonds into more active seeds—generating unlimited mechanical pressure that bursts steel pipe.
- **PROOF:** TPC Group Port Neches (2019, Port Neches, TX): after the Final Fractionator A/B Primary Pump failed to restart on Aug 4, 2019, its 16-inch x 35-foot suction line sat un-flushed for 114 days because TPC's dead-leg procedure only tracked spare pumps; popcorn polymer ruptured the line at 12:54 am on Nov 27, dumping ~6,000 gal of butadiene in <60 seconds and causing $450M onsite + $153M offsite damage. ([source](https://www.csb.gov/tpc-port-neches-explosions-and-fire/))

### `CHEM-182` — confined_space_inerting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mark nitrogen purge as "N/A" or omit perimeter O2 monitors and barricades when working outside an unsealed manway or open pipe end of an inert-purged vessel.
- **WHEN:** When workers lean over, clean flanges, or install piping within the breathing zone of an open manway or pipe mouth on nitrogen-purged equipment.
- **WHY:** Low-flow nitrogen venting out of an unsealed opening pools into an oxygen-deficient IDLH plume outside the entry plane, causing coma in 40 seconds below 6% O2 without tripping confined-space entry permits.
- **PROOF:** CSB Report No. 2006-02-I-DE (Valero Delaware City Refinery, Nov 5, 2005): two Matrix Service Industrial Contractors workers died at Hydrocracker Reactor R1 after leaning over an unsealed 24-inch manway during a 1-to-2-turn N2 purge where the permit marked purge "N/A" and O2 measured near 0%. ([source](https://www.csb.gov/assets/1/20/valero_case_study.pdf?13836))

### `CHEM-194` — hydraulic_injection_trauma (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER discharge a >=100 psi pinhole injection wound on NSAIDs or apply digital blocks or Esmarch exsanguination; perform wide surgical decompression within 6 hours.
- **WHEN:** When hydraulic oil, grease, paint, or solvent at >=100 psi (7 bar) leaves a tiny, nearly painless punctiform mark—especially on the non-dominant index finger pulp.
- **WHY:** High-velocity fluid dissects invisibly along tendon sheaths and fascial planes causing delayed acute compartment syndrome and cytolytic necrosis; digital blocks worsen vasospasm/edema while Esmarch bandages squeeze toxic injectate proximally.
- **PROOF:** Pertea et al., J Clin Med 14(1):72 (Dec 27, 2024; 16 patients 2014-2023 at Sf. Spiridon Emergency Hospital): 9 of 16 diagnosed >6 hours (3 sent home on NSAIDs by clinicians); Case 3 (paint + thinner, 22h delay) developed compartment syndrome and arm lymphangitis requiring P2F2 amputation; literature amputation rate is 30-48% (up to 80% for oil-based paint/solvent). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11721198/))

### `CHEM-195` — combustible_dust_confinement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enclose a previously open bulk-solids belt conveyor with steel panels without adding dust extraction and explosion venting
- **WHEN:** When retrofitting dust covers or steel shrouds onto open conveyors handling friable organic solids like granulated sugar or grain
- **WHY:** While shrouding seems to contain fugitive dust on the plant floor, confining sifted fines inside an unventilated steel housing pushes internal concentrations past the Minimum Explosive Concentration (MEC) so a single overheated bearing produces a confined primary detonation rather than an open smolder.
- **PROOF:** Imperial Sugar Port Wentworth refinery explosion (February 7, 2008, CSB Report No. 2008-05-I-GA): enclosing the steel belt conveyor beneath the sugar silos trapped leaking fine sugar dust above MEC, where an overheated bearing ignited a primary blast that cascaded into secondary explosions killing 14 workers and severely injuring 36. ([source](https://www.csb.gov/final-csb-report-on-imperial-sugar-disaster-concludes-inadequate-equipment-design-maintenance-and-housekeeping-led-to-massive-sugar-dust-explosions/))

### `CHEM-205` — process_scaleup_chemistry_deviation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reverse acidification and solvent distillation order or cut the glycol-to-caustic molar ratio in alkaline chloroaromatic hydrolyses
- **WHEN:** Modifying a patented batch recipe to boost throughput by raising NaOH concentration (17.5% to 31.6%) and distilling ethylene glycol/xylene before HCl neutralization.
- **WHY:** Distilling solvent in a basic medium shrinks the liquid heat sink ("thermal wheel") while prolonging high-temperature contact between NaOH and ethylene glycol, dropping exothermic decomposition onset to 180–200 °C (reaching 410–500 °C) and driving TCDD condensation.
- **PROOF:** French Ministry of Environment BARPI Report N°5620 (2008) on ICMESA Seveso (July 10, 1976): reversing the Givaudan patent steps, raising NaOH, and changing TCB/NaOH/ethylene glycol molar ratio from 1:2:11.5 to 1:3:5.5 triggered Milnes caustic-glycol decomposition (180–200 °C onset), releasing 0.2–40 kg TCDD and costing >240 M$ in indemnities. ([source](https://www.aria.developpement-durable.gouv.fr/wp-content/files_mf/FD_5620_meda_Seveso_1976_ang.pdf))

### `CHEM-157` — piping_dead_leg_polymerization (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave valved-off or inactive piping dead legs filled with uninhibited butadiene-process liquids instead of mechanically blinding, draining, and purging them.
- **WHEN:** Isolating idle piping circuits or managing stagnant dead legs in 1,3-butadiene and reactive-monomer petrochemical units
- **WHY:** Even with zero external heating or flow, stagnant monomer trapped in a closed dead leg undergoes autonomous solid popcorn-polymer growth that expands relentlessly until internal mechanical stresses burst heavy-wall steel piping.
- **PROOF:** CSB TPC Group Port Neches report (Nov 27, 2019, "The Danger of Popcorn Polymer"): self-propagating popcorn polymer grew unchecked inside an inactive piping dead leg for 114 days until internal solid expansion overpressurized and ruptured the pipe, causing major explosions. ([source](https://www.csb.gov/csb-releases-final-tpc-report-/))

### `CHEM-170` — exothermic_waste_treater_control (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infer reactor non-conversion from empty downstream crystallizer centrifuges without verifying flasher-bottoms composition prior to feeding waste treaters.
- **WHEN:** When restarting solvent-recovery and crystallization loops after maintenance outages or instrument drip-system faults.
- **WHY:** Excess solvent shifts crystallization solubility so active product passes straight through centrifuges into waste bottoms; feeding this uncrystallized concentrate into a relief system sized for <2 wt% reactive content causes catastrophic overpressure.
- **PROOF:** Bayer CropScience (2008, Institute, WV): a missing instrument-drip valve and broken condenser cooling valve skewed the MIBK-hexane ratio, keeping methomyl dissolved past centrifuges; operators missed 4 flasher-feed lab samples and fed >=40 wt% methomyl + 7 wt% MSAO into a 50-psig treater sized for <2 wt% (280 lb). ([source](https://www.csb.gov/assets/1/20/final_report1.pdf?16377))

### `CHEM-172` — oxidizer_fire_deflagration_to_detonation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume opaque black smoke over an ammonium nitrate fire indicates benign burning once structural breaches admit fresh oxygen into the building.
- **WHEN:** When fighting or assessing oxidizer warehouse fires involving asphalt roofing, PVC drop pipes, and wooden storage bins.
- **WHY:** Early ventilation-limited smoke coats FGAN prills with carbon soot while temporarily shielding the pile from flame radiation; when doors or roofs burn through, air rushes in, clears the smoke, spikes radiant heat onto soot-blackened AN, and triggers rapid foaming and gas-phase DDT.
- **PROOF:** West Fertilizer Company (2013, West, TX): 5–6 minutes before the 7:51 pm detonation, dark soot-rich smoke shifted to lighter smoke and intense flame as airflow rose; CSB Scenario 1 showed soot and molten asphalt on the FGAN absorbed radiant heat, forming a sensitized foam/oxidizer-smoke cloud that transitioned to detonation. ([source](https://www.csb.gov/chemical-safety-board-releases-new-safety-video-dangerously-close-explosion-in-west-texas-detailing-report-findings-and-recommendations-on-2013-fatal-west-fertilizer-company-explosion-and-fire/))

### `CHEM-176` — clathrate_hydrate_winterization (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear suspected winter pipe blockages in wet methyl mercaptan service with hot water while feed headers remain aligned to indoor waste-gas vent headers.
- **WHEN:** When ambient temperatures drop below 55°F (hydrate formation <=52°F) in un-heat-traced toxic sulfur-chemical piping.
- **WHY:** Water and methyl mercaptan form solid clathrate hydrates at <=52°F that mimic mechanical plugs; warming the line above 52°F suddenly dissociates the solid hydrate back into liquid methyl mercaptan, flooding open cross-connected vent headers that lack liquid-handling or toxic containment.
- **PROOF:** DuPont La Porte (2014, La Porte, TX): ambient temperatures were <55°F (avg ~40°F), forming methyl mercaptan clathrate hydrate plugs; hot water hosing dissociated the hydrate past 52°F while feed piping stayed aligned to the indoor waste-gas vent header, and draining the pressurized header released ~24,000 lb inside the Lannate building, killing 4. ([source](https://www.csb.gov/dupont-la-porte-facility-toxic-chemical-release-/))

### `CHEM-181` — diene_equipment_passivation_and_contamination (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER inject untreated fire-protection water to clear butadiene plugging or defer carbon-steel equipment passivation after air exposure.
- **WHEN:** When clearing fouled reflux lines or restarting high-purity conjugated-diene columns following steam/power outages or turnarounds.
- **WHY:** Untreated water carries dissolved oxygen and unpassivated rust (iron oxide) catalyzes the initiation of thermally unstable butadiene peroxide radicals, turning localized line-clearing attempts into plant-wide popcorn polymer seed proliferation.
- **PROOF:** TPC Group Port Neches (2019, Port Neches, TX): Final Fractionator A/B had not been passivated in >25 years (heavy rust documented in 2017 turnaround photos), and after September 2019 outages operators used untreated fire-protection water to clear Final Fractionator A reflux plugging—accelerating unit-wide polymer fouling before the Nov 27 rupture. ([source](https://www.csb.gov/tpc-port-neches-explosions-and-fire/))

### `CHEM-183` — confined_space_rescue (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt a "hold-your-breath" dip or unprotected rescue entry into an inert-gas space even for five seconds to grab a tool or pull out a fallen coworker.
- **WHEN:** When a dropped object or collapsed coworker lies inside an oxygen-depleted tank, reactor, or manhole and responders lack SCBA or supplied-air respirators.
- **WHY:** Human respiratory drive triggers on blood CO2 rise rather than O2 drop; inhaling 1 to 2 breaths of odorless pure nitrogen strips alveolar O2 without triggering suffocation panic or cough, causing coma within 40 seconds and 100% death in 8 minutes at 6-8% O2.
- **PROOF:** CSB Report No. 2006-02-I-DE (Nov 2, 2006) & NIOSH Pub. 86-110: >60% of confined-space fatalities are would-be rescuers; in the 2005 Valero incident, a Matrix foreman with >25 years refinery experience climbed a ladder into Reactor R1 without SCBA and collapsed within seconds. ([source](https://www.csb.gov/assets/1/20/valero_case_study.pdf?13836))

### `CHEM-185` — confined_space_inerting (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drape plastic sheeting, tarps, or dark enclosures over open pipe ends or flanges downstream of any active inert-gas purge line.
- **WHEN:** When technicians erect temporary tarps or black-light/TIG enclosures over open process piping during turnaround maintenance.
- **WHY:** An open-air pipe mouth instantly becomes an unventilated confined space under a tarp, trapping upstream nitrogen purge gas and displacing ambient oxygen to lethal levels outside any formal vessel boundary.
- **PROOF:** USCSB Report No. 1998-05-I-LA (cited in CSB 2006-02-I-DE, Sec. 4.0): at a chemical plant near New Orleans in 1998, two workers draped black plastic over a 48-inch pipe end for black-light inspection while nitrogen purged upstream, killing one worker and seriously injuring the second. ([source](https://www.csb.gov/assets/1/20/valero_case_study.pdf?13836))

### `CHEM-188` — grain_bin_engulfment (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT step onto a grain surface or enter from below—even with the unloading auger locked out—when wet or spoiled grain may have bridged or caked.
- **WHEN:** When stored grain was harvested wet, stored long-term, or ceases flowing despite previous partial bottom unloading.
- **WHY:** Moisture forms a rigid surface crust concealing an empty cavity beneath; body weight fractures the bridge, plunging workers into loose grain while caked walls avalanche and spoiling grain emits CO2 that displaces O2 above the surface.
- **PROOF:** NIOSH Update Pub. No. 93-116 (April 28, 1993): documents 9 grain suffocations in 1992-1993, including Jan 25, 1993 in Scotch Grove, IA where two men (aged 22 and 23) fell through a hollow corn bridge and died in a 30,000-bushel bin while the auger was turned OFF. ([source](https://archive.cdc.gov/www_cdc_gov/niosh/updates/93-116.html))

### `CHEM-190` — hazardous_energy_loto (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume lowering a hydraulic cylinder to rest and locking out the pump puts lines at zero energy, and NEVER crack connectors to bleed hydraulic pressure.
- **WHEN:** When disconnecting hoses or replacing seals on vertical hydraulic cylinders or circuits containing counterbalance, pilot-check, or subplate valves.
- **WHY:** A counterbalance valve locks line pressure at its cracking setting; pliable hydraulic hose expansion plus slight oil compressibility turns the hose itself into a pressurized accumulator that blasts a high-velocity oil jet upon loosening.
- **PROOF:** Fluid Power Safety Institute Safety Alert #10 (SA-010): a sawmill technician lowered a vertical cylinder, locked out the power unit, and loosened the cylinder hose—receiving a 1,200 PSI (83 bar) facial pinhole injection from a counterbalance valve 75 ft away; <1% of hydraulic systems meet OSHA LOTO verification. ([source](https://www.fluidpowersafety.com/fpsi_alert-10.html))

### `CHEM-192` — hazardous_energy_loto (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER unthread or disassemble a hydraulic accumulator end cap without first bleeding and gauging the pre-charge nitrogen gas chamber to zero.
- **WHEN:** When rebuilding, resealing, or removing hydraulic accumulators—even after the hydraulic oil pump is locked out and oil pressure is drained.
- **WHY:** Hydraulic accumulators store two separate pressurized media; draining hydraulic fluid leaves high-pressure nitrogen gas trapped behind the bladder or piston, which launches the unthreaded steel end cap like an artillery shell.
- **PROOF:** OR-FACE Toolbox Talk (Millwright Fatality Involving a Hydraulic Accumulator): a 61-year-old senior millwright with 32 years experience died of severe blood loss and 2 coworkers were injured when skipped disassembly left pressurized nitrogen inside an accumulator, launching the end cap into his abdomen and pelvis. ([source](https://www.ohsu.edu/sites/default/files/2018-12/ORFACE-TBT-Other-MillwrightHydraulic-eng.pdf))

### `CHEM-204` — batch_reactor_thermal_runaway (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stop agitation and leave an unquenched exothermic reaction mass standing in a partially filled vessel heated by superheated steam
- **WHEN:** Halting a batch distillation early (e.g., 15% solvent removed) at a seemingly safe bulk reading (158–185 °C vs 220 °C onset) with one-third fill (1.25 m in a 10,000 L vessel).
- **WHY:** Without stirring, thermal radiation from dry upper vessel walls (~300 °C from superheated steam) superheats a thin stagnant liquid surface layer by >=31 °C above bulk temperature to the 220–230 °C onset, triggering runaway self-heating (450–500 °C) hours after shutdown.
- **PROOF:** IChemE Loss Prevention Bulletin 251 (2016) & Theofanous (1981) analysis of the July 10, 1976 ICMESA Seveso 10,000 L reactor accident: stopped at 158–185 °C with 1.25 m fill (~1/3 full) and no quench; ~300 °C upper walls initiated 220 °C exotherm 6.5 h later, rupturing the bursting disc and contaminating ~1,800 ha. ([source](https://www.icheme.org/media/2078/lpb251_pg14.pdf))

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

### `CHEM-168` — reactive_calorimetry_and_scale_up (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate full-scale batch reactor cooling capacity or thermal stability from 1-liter laboratory glass trials without adiabatic calorimetry.
- **WHEN:** When scaling exothermic organometallic or metalation synthesis from benchtop glassware to commercial batch reactors.
- **WHY:** Small glass vessels have a high surface-area-to-volume ratio that dissipates heat to ambient air—often requiring heating—completely masking adiabatic self-heating; stopping lab tests below 390°F also misses secondary solvent decomposition thresholds.
- **PROOF:** T2 Laboratories (2007, Jacksonville, FL): bench testing of MCMT in a 1-liter glass reactor stopped at 380°F (193°C) and needed occasional heating, hiding the runaway cooling demand of the 2,450-gallon reactor that exploded with 1,400 lb TNT equivalence, killing 4. ([source](https://www.csb.gov/t2-laboratories-inc-reactive-chemical-explosion/))

### `CHEM-169` — emergency_pressure_relief_runaway (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT set batch reactor rupture disks solely for normal process gas evolution above the onset pressure of secondary solvent decomposition.
- **WHEN:** When sizing emergency relief devices (DIERS/two-phase) for multi-step exothermic reactions with reactive ethers or solvents.
- **WHY:** Once temperature crosses the secondary decomposition threshold, pressure and temperature rise rates accelerate by orders of magnitude (32,000 psig/min), rendering any practical relief diameter incapable of venting; relieving early at lower pressure boils off solvent and arrests temperature.
- **PROOF:** T2 Laboratories (2007, Jacksonville, FL): CSB calorimetry showed Na+MCPD exothermed at 350°F, triggering a secondary Na+diglyme decomposition above 390°F at 32,000 psig/min and 2,340°F/min; the 4-inch rupture disk at 400 psig could not relieve it, whereas a 75 psig disk would have vented during the first exotherm. ([source](https://www.csb.gov/t2-laboratories-inc-reactive-chemical-explosion/))

### `CHEM-171` — blast_shield_dynamic_structural_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount blast-protective shields adjacent to high-toxicity storage vessels using support frames checked only for static deadweight and wind loads.
- **WHEN:** When placing ballistic blast mats or protective barriers around toxic intermediates like MIC near explosive process vessels.
- **WHY:** Even when a ballistic mat stops shrapnel and radiant heat, a frame lacking dynamic impact resistance deflects several inches under multi-ton projectile impact, shearing relief headers or nozzles inside the shield.
- **PROOF:** Bayer CropScience (2008, Institute, WV): the 5,700-lb residue treater catapulted into the methomyl unit near the MIC day tank; CSB GTStrudl analysis showed the blast mat stopped small debris, but its frame—designed only for deadweight and wind—would deflect ~4 inches under vessel impact and strike the MIC vent pipe. ([source](https://www.csb.gov/assets/1/20/final_report1.pdf?16377))

### `CHEM-174` — pneumatic_ductwork_deflagration_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manifold hammer mills, gap mills, or multiple process lines and buildings into a shared dust collector without NFPA 69 explosion isolation devices.
- **WHEN:** When expanding or modifying pneumatic dust-collection ductwork across interconnected milling or bulk-solids buildings.
- **WHY:** An unisolated common collector acts as a pressure-piling and flame-propagation hub: a primary deflagration in one mill races through shared ductwork into the collector, amplifies, and propagates backward and forward simultaneously across every connected building.
- **PROOF:** Didion Milling (2017, Cambria, WI): the Dry Grit Filter manifolded at least 46 pieces of equipment across 4 processes and 3 buildings with zero isolation controls; a primary blast in 1B propagated into the Dry Grit Filter and back through ductwork into D Mill's Grit Dryer and A Mill, collapsing mill structures. ([source](https://www.csb.gov/didion-milling-company-explosion-and-fire-/))

### `CHEM-178` — toxic_gas_detection_and_alarm_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER calibrate indoor toxic gas detector alarms to ERPG-2 public-evacuation thresholds or tolerate recurring nuisance alarms during indoor manual draining.
- **WHEN:** When configuring gas monitoring and troubleshooting SOPs for toxic gases whose odor threshold is orders of magnitude below lethal levels.
- **WHY:** Setting alarms at ERPG-2 (2.5x OSHA PEL) permits dangerous exposure before annunciation, while repeated manual drain releases desensitize operators to dozens of control-room alarms right before a catastrophic liquid discharge.
- **PROOF:** DuPont La Porte (2014, La Porte, TX): DuPont used H2S detectors set to alarm at the equivalent of 25 ppm methyl mercaptan (ERPG-2, vs 10 ppm OSHA PEL and 2 ppb odor threshold); 32 control-panel gas alarms sounded over 17 hours of troubleshooting before workers opened two third-floor vent-header drain valves without SCBAs. ([source](https://www.csb.gov/dupont-la-porte-facility-toxic-chemical-release-/))

### `CHEM-180` — oxygen_scavenger_dosing_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reduce or control oxygen-scavenger inhibitor (DEHA) injection rates based solely on finished-product residual specs rather than real-time overhead oxygen levels.
- **WHEN:** When bypassing water-wash removal towers or installing atomizing quills to reduce inhibitor consumption in butadiene fractionation units.
- **WHY:** DEHA acts stoichiometrically to scavenge oxygen radicals; cutting feed rate to hit a low downstream residual spec (<10 ppm) starves the overhead condensers whenever air or water ingress spikes O2, triggering peroxide radical formation and runaway popcorn polymer fouling.
- **PROOF:** TPC Group Port Neches (2019, Port Neches, TX): in April 2019 TPC bypassed its water wash tower and cut DEHA from 83 to 23 GPD (dropping residual from ~32 ppm to 5–7 ppm) while ignoring overhead O2 spikes >5 ppm and >90 ppm across three multi-week periods; temporary filter skids soon plugged with popcorn polymer in 30 seconds. ([source](https://www.csb.gov/tpc-port-neches-explosions-and-fire/))

### `CHEM-186` — confined_space_rescue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow unprotected coworkers, supervisors, or first-arriving police to enter a sewer wet well, manure pit, or plating vat after a colleague collapses inside.
- **WHEN:** When an entrant collapses suddenly inside a wastewater pumping station, manure waste pit, manhole, or chemical vat where toxic gas or O2 deficiency is unmonitored.
- **WHY:** Sequential rescue attempts without SCBA and retrieval lifelines convert single-victim incidents into multi-fatality cascades as high-concentration H2S paralyzes olfaction or anoxic gas drops each entering rescuer in seconds.
- **PROOF:** NIOSH Alert Pub. No. 86-110 (Jan 1986) & NIOSH FACE Index: >60% of confined-space fatalities occur among would-be rescuers; NIOSH documented 16 deaths across 8 incidents (10 rescuers killed over 18 months, and in 2 cases the initial entrant survived while the rescuer died). ([source](https://archive.cdc.gov/www_cdc_gov/niosh/docs/86-110/default.html))

### `CHEM-193` — hazardous_energy_loto (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify machine operators who clear routine jams or misfeeds as "affected" employees barred from locking out intermittent-index machinery.
- **WHEN:** When production lines cycle with multi-second dwell pauses (e.g., indexing conveyors, cooling festoons) or widen bar gaps around elliptical turns.
- **WHY:** During a 5-second dwell pause, an unguarded indexing bar appears stationary and widens at elliptical corners, tempting operators barred from LOTO locks to reach inside before the next cycle clamps shut.
- **PROOF:** OR-FACE Report OR 2018-29-1 (Aug 23, 2018): a 23-year-old rubber cutter died after raising his head between 1.5-inch rods on an unguarded cooling festoon (90 rods indexing 4 inches every 5 seconds); company LOTO restricted "authorized" lockouts to management/maintenance while barring operators. ([source](https://www.ohsu.edu/sites/default/files/2019-06/OR-FACE%20Fatality%20investigation%20report-Rubber%20Mill%20final.pdf))

### `CHEM-196` — explosion_isolation_and_venting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tie enclosed combustible-dust conveyor housings directly into multi-story packing or silo buildings without explosion isolation
- **WHEN:** When routing enclosed chutes, screw conveyors, or belt tunnels directly across walls into occupied multi-story process buildings
- **WHY:** Without chemical suppression, fast-acting isolation valves, or outdoor blast relief panels, the conveyor tunnel acts as a flame-accelerating gun barrel that channels primary deflagration pressure straight into multi-story work floors to loft settled building dust.
- **PROOF:** Imperial Sugar Port Wentworth disaster (February 7, 2008, CSB Report No. 2008-05-I-GA): the enclosed steel conveyor beneath the silos was tied directly into adjacent multi-story packaging and silo buildings, transmitting the primary blast wave outward to destroy the packing buildings (14 dead, 36 injured). ([source](https://www.csb.gov/assets/1/20/imperial_sugar_report_final_updated.pdf?13902))

### `CHEM-198` — secondary_dust_explosion_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route flammable gas piping inside enclosed floor trenches beneath work bays carrying settled combustible metal dust
- **WHEN:** When hydrogen or fuel-gas supply lines run through covered floor trenches in areas where metallic dust settles on elevated beams and floors
- **WHY:** Trench covers trap leaking hydrogen while masking pipe corrosion; a mere mechanical spark from prying open the metal cover triggers a confined gas blast whose pressure wave lofts overhead iron dust into a far deadlier secondary flash fire.
- **PROOF:** Hoeganaes Corporation Gallatin, Tennessee incident 3 (May 27, 2011, CSB investigation): a corroded hydrogen pipe leaked inside a floor trench; sparks generated while lifting a heavy metal trench cover ignited the hydrogen, creating an overpressure wave that lofted accumulated iron dust into secondary flash fires killing 3 workers. ([source](https://www.csb.gov/csb-deploys-to-a-third-accident-at-hoeganaes-corporation-metal-powder-plant-in-gallatin-tennessee/))

### `CHEM-199` — reactive_metal_powder_blending (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dry-blend reactive titanium or zirconium scrap powders in mechanical mixers without strict blade-clearance controls and Process Hazard Analysis
- **WHEN:** When switching reactive refractory metal powders (titanium, zirconium) from wet milling to dry mechanical blending without inerting or tight rotor-to-wall clearance checks
- **WHY:** Removing the liquid heat-sink exposes low-ignition-energy titanium and zirconium fines directly to mechanical friction sparks if deformed or misaligned agitator blades contact the steel vessel wall, driving an instantaneous confined deflagration.
- **PROOF:** AL Solutions, Inc. explosion (December 9, 2010, New Cumberland, West Virginia, CSB investigation): while normally milling scrap titanium and zirconium under water, a catastrophic deflagration inside a dry blend tank killed 3 workers and injured 1 contractor when internal mixing blades scraped the vessel wall. ([source](https://www.csb.gov/assets/1/20/final_case_study_7.161.pdf?15288))

### `CHEM-200` — industrial_siting_and_pipeline_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT site bulk solid-oxidizer storage yards over or directly adjacent to underground high-pressure natural gas transmission mains
- **WHEN:** When evaluating land or setback clearances for bulk energetic oxidizer manufacturing/storage crossed by buried utility easements
- **WHY:** Ground shock and cratering from a solid-oxidizer detonation sever buried steel transmission mains beneath the blast footprint, releasing high-pressure flammable gas that ignites into sustained jet fires and blocks firefighter access.
- **PROOF:** PEPCON disaster (May 4, 1988, Henderson, Nevada, USFA Technical Report USFA-TR-021): shockwaves and ground tremors from multi-ton ammonium perchlorate detonations ruptured an underlying 16-inch high-pressure natural gas pipeline, feeding massive secondary gas fires that complicated emergency response. ([source](https://www.clarkcountynv.gov/government/departments/fire/the-pepcon-explosion))

### `CHEM-202` — vessel_support_fireproofing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave structural support legs of pressurized LPG spheres bare without refractory concrete or intumescent fireproofing
- **WHEN:** When designing or auditing steel support columns/legs on pressurized spherical or cylindrical LPG storage vessels
- **WHY:** Bare structural steel loses over half its yield strength near 500–600 C; under radiant fire flux or fragment impact from a nearby BLEVE, unfireproofed legs buckle under full vessel weight, toppling intact spheres and rupturing nozzles into secondary fireballs.
- **PROOF:** Feyzin refinery BLEVE domino cascade (January 4, 1966, France, IChemE & BARPI): the primary 1,200 m3 sphere lacked fireproofed support legs and fixed water sprays; shrapnel and heat from its BLEVE struck uninsulated support legs of adjacent spheres, causing the legs to buckle and neighboring tanks to topple and rupture. ([source](https://www.aria.developpement-durable.gouv.fr/wp-content/files_mf/FD_1_feyzin_GC_ang.pdf))

### `CHEM-203` — combustible_dust_pha_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt fine food, polymer, or metallic powder processes from combustible-dust PHAs solely due to absence of a specific OSHA dust rule
- **WHEN:** When a plant mills, conveys, blends, or casts combustible powders (sugar, iron, aluminum, titanium, zirconium) outside traditional grain-elevator regulations
- **WHY:** Regulatory gaps outside grain handling allow operators to treat fine metallic and organic dusts as inert nuisance solids, omitting MEC testing, explosion venting, and NFPA-compliant housekeeping until an everyday mechanical spark triggers catastrophic building collapse.
- **PROOF:** CSB Combustible Dust Hazard Study (spanning West Pharmaceutical, CTA Acoustics, Imperial Sugar 2008, Hayes Lemmerz 2003, AL Solutions 2010, and Hoeganaes 2011): facilities lacked Process Hazard Analyses and NFPA dust controls in the absence of a comprehensive OSHA general-industry combustible dust standard, resulting in repeated fatal primary-plus-secondary explosions. ([source](https://www.csb.gov/recommendations/mostwanted/combustibledust/))

### `CHEM-206` — reactor_relief_and_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT size a batch reactor bursting disc for pneumatic transfer pressure or vent an exothermic vessel straight to atmosphere without a catchpot
- **WHEN:** Setting a reactor rupture disc to 3.5–3.8 bar solely to clear compressed-air material transfer pressure while omitting a secondary catchpot or scrubber on the roof vent.
- **WHY:** High relief setpoints delay venting until bulk temperatures climb deep into secondary decomposition/dioxin-forming regimes, and an uncontained roof vent turns vessel overpressure relief into an unmitigated community-wide toxic aerosol release.
- **PROOF:** UK HSE COMAH Case Study on ICMESA Seveso (July 10, 1976): the bursting disc was set at 3.5 bar for compressed-air transfer without the manufacturer-recommended secondary receiver/catchpot, venting a TCDD aerosol cloud for ~20 minutes over Seveso (17,000 inhabitants) and leading to 26 pregnancy terminations. ([source](https://www.hse.gov.uk/comah/sragtech/caseseveso76.htm))

### `CHEM-210` — exothermic_secondary_decomposition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a batch metalation reactor near a secondary decomposition threshold without redundant emergency cooling or rapid quench systems
- **WHEN:** Running a 2,500-gallon exothermic batch process on a single run-to-failure cooling loop slightly below a secondary reaction onset (>390 °F), especially after prior near-misses.
- **WHY:** A single-point water supply blockage or valve failure eliminates heat removal, allowing the primary reaction exotherm to push bulk temperature across the narrow margin into the secondary runaway that bursts the reactor in ~10 minutes.
- **PROOF:** U.S. CSB Investigation of T2 Laboratories Inc. (Jacksonville, FL; Dec 19, 2007 MCMT 175th batch in 2,500-gal reactor; 4 killed, 32 injured, debris thrown 1 mile): a cooling pipe blockage or valve failure drove temperatures past the 390 °F secondary exotherm, detonating ~10 minutes after cooling loss was reported. ([source](https://www.csb.gov/csb-finds-t2-laboratories-explosion-caused-by-failure-of-cooling-system-resulting-in-runaway-chemical-reaction-report-notes-company-did-not-recognize-hazards-of-chemical-process/))

### `CHEM-211` — distillation_thermal_instability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on single deteriorated block valves to isolate steam heat from a shutdown distillation tower holding nitroaromatic residue
- **WHEN:** Leaving ~1,200 gallons of thermally unstable mononitrotoluene (MNT) stagnant inside an idle shutdown tower with no active temperature alarms or physical line blanking.
- **WHY:** Steam leaking undetected across deteriorated shutoff valves cooks stagnant nitroaromatic inventory over weeks past its critical decomposition temperature (>450 °F) with no warning alarms or automatic shutoff, triggering confined TNT-analog detonation.
- **PROOF:** U.S. CSB Final Report on First Chemical Corp. (Pascagoula, MS; Oct 13, 2002; 3 injured, top blown off 145-ft Column C-501): leaking steam shutoff valves heated 1,200 gal of stagnant mononitrotoluene >450 °F over weeks without alarms or auto-shutoff, firing shrapnel into an MNT tank and feet from anhydrous NH3. ([source](https://www.csb.gov/investigators-present-final-report-on-first-chemical-corp-explosion-cite-inadequate-safety-systems-lack-of-warning-devices/))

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

### `CHEM-175` — smoldering_nest_detection_and_shutdown (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue running pneumatic milling lines while searching only externally for thin smoke after blower current and mill temperatures spike.
- **WHEN:** When operators smell or see fugitive smoke in enclosed bulk-solids milling buildings lacking internal pre-deflagration or CO/spark detection.
- **WHY:** Negative-pressure pneumatic conveying retains smoke from an internal smoldering nest inside ductwork until a hot slug clears or enters a cyclone; raising solids throughput without raising transport air drops velocity, settles dust, and turns smoldering nests into primary deflagrations.
- **PROOF:** Didion Milling (2017, Cambria, WI): 5 employees searched externally for smoke in 1B for 15–25 minutes while South BM temperature and blower/lift-fan amps spiked at 10:52 pm (consistent with a hot slug clearing); at 11:00 pm a primary explosion blew off the South BM intake filter and triggered catastrophic secondary dust blasts killing 5. ([source](https://www.csb.gov/didion-milling-company-explosion-and-fire-/))

### `CHEM-187` — grain_bin_engulfment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter a grain bin with unloading augers or conveyors energized—even when tied to a safety rope—to unjam wet grain or break clumps.
- **WHEN:** When grain flow slows or clogs during bottom unloading in silos, farm bins, wagons, or bottom-dump railcars.
- **WHY:** Flowing grain pulls an adult knee-deep in 4 seconds (past self-escape) and buries them in 20 seconds; lateral grain friction requires body weight + 600 lbs to extract at waist depth and >2,000 lbs when submerged, defeating waist ropes.
- **PROOF:** Great Plains Center for Agricultural Health (Univ. of Iowa) & NIOSH Update 93-116 (April 28, 1993): ~80% of engulfments occur with unloading running; on Feb 19, 1993 in Redfield, SD, a 30-year-old worker inside a 20,000-bushel wet corn bin wearing a safety rope was sucked down and suffocated. ([source](https://gpcah.public-health.uiowa.edu/grain-engulfment-and-entrapment/))

### `CHEM-191` — hazardous_energy_loto (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an onboard hydraulic pressure gauge reading zero or the sound of an accumulator bleeding to verify zero-energy state before unbolting.
- **WHEN:** When verifying depressurization on multi-valve hydraulic circuits or bladder/piston accumulators fitted with manual or timer-driven dump valves.
- **WHY:** Onboard gauges fail aged/damaged or sit on sensing lines isolated outside valved-off circuit pockets, while audible hiss ceases well before residual fluid or gas pressure drops below lethal injection or projectile thresholds.
- **PROOF:** Fluid Power Safety Institute Safety Alert #10 (SA-010): documents that onboard gauges miss trapped circuit pockets (e.g., 1,200 PSI trapped behind a remote counterbalance valve) and relying on sound or unverified timer dump valves fails to confirm zero energy across <1% OSHA-compliant systems. ([source](https://www.fluidpowersafety.com/fpsi_alert-10.html))

### `CHEM-209` — polymerization_scaleup_runaway (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER consolidate two polymerization batches by front-loading extra monomer upfront on an uninspected overhead reflux condenser
- **WHEN:** Scaling up an acrylic polymer order inside a 1,500-gallon solvent-reflux reactor by charging all extra monomer in stage one instead of splitting batches or metering.
- **WHY:** Front-loaded monomer raises peak polymerization heat output by at least 2.3x, overwhelming overhead condensers silently derated (>=25%) by decades of cooling-side scale/rust and venting flammable vapor past under-clamped hatches well below 75 psig MAWP.
- **PROOF:** U.S. CSB Final Report on Synthron LLC (Morganton, NC; Jan 31, 2006; 1 killed, 14 injured, company bankrupted): adding extra acrylic monomer upfront in a 1,500-gal reactor raised heat output >=2.3x into a condenser fouled >=25% over 30 years without cleaning, blowing vapor past a hatch using only 4 of 18 clamps at 23 psig. ([source](https://www.csb.gov/final-csb-report-on-synthron-explosion-finds-inadequate-safety-controls-for-chemical-reaction-hazards/))

## Tier A — Empirical Failure Modes & Postmortems (32)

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

### `CHEM-201` — lpg_water_draining_and_hydrate_seizure (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open the lower series isolation valve before the upper valve when draining water condensate from pressurized LPG spheres
- **WHEN:** When manually draining aqueous bottom layers through a two-valve vertical leg on pressurized propane or light-hydrocarbon storage vessels
- **WHY:** Throttling across the downstream valve while the upstream valve is pinched causes rapid expansion and Joule-Thomson cooling below 0 C, freezing water into propane hydrates that temporarily plug the line before blowing out and seizing the partially open valve stem.
- **PROOF:** Feyzin refinery disaster (January 4, 1966, near Lyon, France, BARPI/ARIA & IChemE): opening the lower drain valve halfway first and then manipulating the upper valve on a 1,200 m3 propane sphere caused Joule-Thomson cooling and ice/hydrate blockage; when the plug cleared, the upper handle broke and the lower valve froze half-open, unleashing an unstoppable propane leak. ([source](https://www.icheme.org/media/15094/feyzin-incident-summary-04-jan-66.pdf))

### `CHEM-207` — reagent_accumulation_runaway (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER engage the agitator on a heated, unstirred two-reactant batch after an expected exothermic reaction fails to initiate during charging
- **WHEN:** Charging two reactive feeds with stirring off, observing flat temperature/no initiation for ~2 hours, and applying external heat to the reactant being added.
- **WHY:** Unmixed reactants stratify and accumulate full chemical potential while external heating raises enthalpy; switching on the stirrer instantaneously mixes the entire accumulated inventory at elevated temperature, releasing heat faster than relief or cooling capacity.
- **PROOF:** IChemE Loss Prevention Bulletin 251 (2016) documenting the February 22, 1993 Hoechst Frankfurt-Griesheim accident: starting the stirrer 2 hours after unstirred, heated charging triggered a spontaneous exothermic runaway that vented ~10 tonnes of ortho-nitroanisol across a 1.2 km x 300 m area affecting 1,000 residents (40 treated). ([source](https://www.icheme.org/media/2078/lpb251_pg14.pdf))

### `CHEM-208` — multiphase_reactor_stratification (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deactivate an emergency agitation interlock or trust a lower-phase temperature drop in a stratified organic peroxide oxidation reactor
- **WHEN:** Seeing stagnant or falling lower-zone temperature ~70 minutes into a steam-loss shutdown and releasing nitrogen/agitation interlocks to revert to normal cooling water.
- **WHY:** Stopping agitation allows the upper organic peroxide phase to stratify above submerged cooling coils and lower-phase sensors; uncooled peroxide decomposition accelerates unseen in the upper layer until gas generation bursts the reactor minutes after relief lift.
- **PROOF:** IChemE Loss Prevention Bulletin 251 (2016) on the April 22, 2012 Mitsui Chemical Iwakuni-Ohtake resorcinol plant explosion (1 killed, 21 injured, 2 seriously): releasing the interlock and stopping agitation after 70 min left the upper peroxide phase uncooled; 90 min later decomposition accelerated and burst the reactor 5 min after relief valve lift. ([source](https://www.icheme.org/media/2078/lpb251_pg14.pdf))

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

### `CHEM-184` — confined_space_rescue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit work over or inside a narrow-manway vertical vessel without pre-attached body harnesses and a rigged tripod hoist outside the opening.
- **WHEN:** When access openings are 24 inches or smaller on vertical reactors, manholes, or tanks where anoxic brain injury occurs within minutes.
- **WHY:** Even with sub-2-minute emergency arrival, SCBA-equipped responders cannot rapidly extract limp unconscious bodies through a 24-inch aperture without a harness; improvised cable rigging delays extraction past the lethal anoxia window.
- **PROOF:** CSB Report No. 2006-02-I-DE (Valero Delaware City Refinery, Nov 5, 2005): Valero emergency responders arrived in <2 minutes with an O2 meter and SCBA, yet hoisting two unharnessed victims through the 24-inch R1 manway left both deprived of O2 for nearly 10 minutes and both died. ([source](https://www.csb.gov/assets/1/20/valero_case_study.pdf?13836))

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

### `CHEM-189` — grain_bin_engulfment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use metal rods or conductive poles through a grain bin roof hatch to break bridged surface crusts from outside the bin.
- **WHEN:** When breaking bridged grain crusts externally from the roof hatch or ladder of tall agricultural storage bins.
- **WHY:** Long conductive metal rods maneuvered at bin-roof elevation easily bridge clearances to adjacent overhead power lines, electrocuting the worker while attempting to clear crusts from outside.
- **PROOF:** NIOSH Update Pub. No. 93-116 (April 28, 1993): following 9 grain-bin deaths in 1992-1993 (including Dec 1, 1992 West Allis, WI 63-year-old probing bridge with a metal rod into 30,000 lbs corn), NIOSH mandates non-conductive wood/plastic poles or weighted lines from outside. ([source](https://archive.cdc.gov/www_cdc_gov/niosh/updates/93-116.html))

### `CHEM-197` — metal_dust_ignition_and_lofting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restart a stopped bucket elevator in a metal-powder facility before clearing settled combustible dust from surrounding surfaces
- **WHEN:** When a bucket elevator or enclosed powder lift stalls or stops in an atomized iron, steel, or metal-powder plant with visible dust layers on housings and ledges
- **WHY:** Mechanical startup vibration and bucket motion inside an uncleaned elevator leg instantaneously disperse settled metallic fines into an explosive suspension where drive friction or hot metal contact triggers an immediate flash fire around operators.
- **PROOF:** Hoeganaes Corporation Gallatin, Tennessee incident 1 (January 31, 2011, CSB investigation): restarting a bucket elevator in the atomized iron and steel powder plant kicked up a dense airborne iron-dust cloud that ignited into a flash fire, killing 2 workers (part of 3 incidents in 2011 that killed 5 and injured 3). ([source](https://ieptc.com/en/incident/metal-dust-flash-fires-and-hydrogen-explosion))

### `CHEM-212` — closed_vessel_synthesis (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run urea-condensation or gas-liberating melt syntheses inside a sealed closed vessel without DSC gas-and-headspace profiling
- **WHEN:** Heating gas-evolving condensation mixtures (e.g., trimellitic anhydride, urea, and zinc acetate) inside high-fill sealed autoclaves or closed lab reactors.
- **WHY:** Thermal decomposition of urea and condensation byproducts liberates large gas volumes into reduced headspace; combined with rising temperature and vessel-wall defects, internal pressure exceeds burst strength explosively.
- **PROOF:** ACS Chemical Health & Safety 2020, 27(5), 272 (doi:10.1021/acs.chas.9b00028): post-accident DSC investigation of a closed-system laboratory explosion synthesizing Zn(II)-2,9,16,23-tetracarboxyphthalocyanine from trimellitic anhydride, urea, and zinc acetate. ([source](https://pubs.acs.org/achsc5/article/27/5/272/883832/Lesson-Learned-from-an-Explosion-during-Chemical))

### `CHEM-213` — oxidizing_acid_waste (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cap a glass bottle containing nitric acid mixed with acetone, alcohols, or organic rinses even when it looks quiescent on mixing
- **WHEN:** Pouring nitric acid glassware rinses or spent nitration mixtures into a waste bottle holding residual acetone, ethanol, or acetic acid and tightening the cap.
- **WHY:** Nitric acid oxidizes organics at ambient temperature even when dilute after an induction delay of minutes, 1–7 hours, or days, suddenly liberating CO2, heat, and nitrogen oxides that violently shatter sealed glass bottles.
- **PROOF:** University of Toledo EHRS Nitric Acid Disposal Alert: Sept 2024 glass bottle explosion with HCl, nitric acid, and acetone felt upstairs; Jan 2019 delayed explosion/fire activating sprinklers across multiple floors; KTH/Bretherick (1990) notes 1–7 h induction delays. ([source](https://www.utoledo.edu/depts/safety/nitricaciddisposal.html))

### `CHEM-214` — oxidizing_acid_waste (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store spent aqua regia or nitric-hydrochloric-sulfuric cleaning mixtures in a tightly sealed glass bottle even without organic contamination
- **WHEN:** Transferring spent 3:1 HCl:HNO3 or mixed HNO3/H2SO4/HCl glassware-cleaning acid into a non-vented screw-cap waste bottle instead of using a vented cap or quenching.
- **WHY:** Aqua regia continuously decomposes over time into gaseous nitrosyl chloride, chlorine, nitrogen dioxide, and (with sulfuric acid) sulfur dioxide, building lethal internal gas pressure until explosive glass rupture.
- **PROOF:** UC Center for Laboratory Safety (UCLA) Postmortem "Chemical Waste Bottle Exploded in Lab": a sealed glass waste bottle containing 50% nitric acid, 25% sulfuric acid, and 25% HCl exploded violently enough to be heard across two floors and blow the cap several feet away. ([source](https://cls.ucla.edu/chemical-waste-bottle-exploded-lab))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `CHEM-083` — food_grade_reagent_bench_exposure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER handle pure concentrated food-flavoring reagents on an open lab bench without a fume hood on the assumption that food ingredients are inherently safe.
- **WHEN:** When opening, weighing, or formulating pure neat flavoring or aroma chemicals (e.g., diacetyl, allyl hexanoate, cinnamaldehyde) during 8-hour/5-day lab shifts.
- **WHY:** Consumer safety applies only to ppm-to-ppb trace levels in finished food; opening pure reagent bottles on a benchtop—especially in older rooms with inadequate air turnover—exposes workers to high-concentration chronic inhalation of severe irritants and toxicants (such as diacetyl and allyl hexanoate) that require SDS-mandated fume hood containment.
- **PROOF:** Formulation lab exposure report contrasting ppm-ppb food concentrations against 8-hour/5-day unventilated bench exposure to pure benzaldehyde, cinnamaldehyde, limonene, diacetyl, and allyl hexanoate. ([source](https://chemistry.stackexchange.com/questions/139930/is-this-poor-laboratory-safety))
