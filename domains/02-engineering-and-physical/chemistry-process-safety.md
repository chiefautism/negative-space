# Chemistry & Industrial Process Safety (`136` constraints)

> US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (101)

### `CHEM-002` — banned_toxicant_adulteration (`PRIMARY`)
- **DON'T:** Do not incorporate 2,4-dinitrophenol (DNP) into any ingestible capsule, tablet, or nighttime fat-burner formulation under any dosing schedule.
- **WHEN:** Manufacturing or distributing thermogenic nighttime ("PM") weight-loss tablets directed to be swallowed right before sleep.
- **WHY:** 2,4-Dinitrophenol is an industrial toxicant and potent mitochondrial oxidative-phosphorylation uncoupler that converts metabolic energy directly into heat, causing uncontrollable hyperthermia, tachycardia, metabolic acidosis, and fatal multi-organ failure—especially lethal when taken before bedtime as early toxicity symptoms occur during sleep.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Ana Salazar Modela Tu Cuerpo recalled Lipofit Extreme Fat Burner 2.0 (60 tablets/box) after nighttime (PM) tablets—directed to be taken before bedtime—were found to contain undeclared 2,4-dinitrophenol. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

### `CHEM-003` — chemical_process_scale_up (`PRIMARY`)
- **DON'T:** Do not scale an exothermic chemical process directly from a laboratory-scale reactor (e.g., 1 liter) to full commercial production (e.g., 2,500 gallons) or expand batch size (e.g., by one-third) without re-evaluating total energy release and cooling capacity at production scale.
- **WHEN:** Transferring an exothermic synthesis from benchtop R&D to full-scale batch manufacturing or increasing batch volume after initial production runs.
- **WHY:** Total exothermic energy release scales with batch volume while vessel heat-transfer capacity does not keep pace, narrowing thermal safety margins until normal cooling capacity is overwhelmed under slightly abnormal conditions.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories": T2 developed its MCMT process in a 1-liter reactor, scaled directly to a 2,500-gallon reactor, and increased batch size by one-third after 41 batches; as scale grew, cooling became progressively harder until a cooling loss caused a fatal explosion. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-004` — combustible_dust_explosion_pentagon (`PRIMARY`)
- **DON'T:** Do not allow fine combustible dust to accumulate on elevated beams, ledges, ducts, and equipment surfaces inside processing or furnace buildings.
- **WHEN:** Processing, chopping, drying, or conveying solid organic materials, food products, plastics, or metals in enclosed industrial facilities.
- **WHY:** Settled dust layers (which can build up several inches deep over years) supply ready fuel; an initial disturbance disperses the dust into an airborne cloud inside a confined building or equipment enclosure, supplying dispersion and confinement on top of fuel, oxygen, and ignition to produce a catastrophic explosion.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard" (2006 study of 281 fires/explosions causing 119 deaths and 718 injuries; October 29, 2003 Hayes Lemmerz aluminum wheel plant blast killing Shawn Boone; February 2008 Imperial Sugar blast). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-007` — common_cause_safeguard_failure (`PRIMARY`)
- **DON'T:** Do NOT place primary power, emergency backup generators, warehouse chillers, and backup refrigerated trailers within the same flood-elevation footprint as independent layers of protection.
- **WHEN:** Designing or operating hazardous chemical facilities that store temperature-sensitive reactive materials (such as organic peroxides) in flood-prone regions.
- **WHY:** Separate backup systems share a common-cause failure mode when all sit below the same floodwater elevation; one severe storm knocks out primary power, backup power, and refrigeration access simultaneously, removing all active heat extraction.
- **PROOF:** US Chemical Safety Board (CSB) investigation of the August 2017 Arkema Crosby, Texas chemical plant fire during Hurricane Harvey: floodwaters simultaneously disabled grid power, two emergency backup power sources, and all low-temperature warehouse chillers, and left nine refrigerated trailers stranded on flooded ground where one caught fire. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-009` — control_room_hmi_design (`PRIMARY`)
- **DON'T:** Do not configure process-control HMI screens so that vessel inflows and outflows are split across separate displays without showing calculated total liquid inventory.
- **WHEN:** Monitoring continuous-feed towers or vessels during transient startup states where outlet valves can remain closed while feed pumps run.
- **WHY:** Separating inflow and outflow telemetry obscures mass-balance accumulation, preventing operators from diagnosing that rising overhead pressure is caused by liquid compression rather than simple thermal expansion.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the control panel did not display flows into and out of the ISOM tower on the same screen and did not calculate total liquid in the tower, leaving operators unaware of zero outflow as the tower filled completely. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-010` — control_room_hmi_design (`PRIMARY`)
- **DON'T:** Do NOT configure process control room screens so that vessel inflows, outflows, and calculated total liquid inventory are hidden from a single unified view.
- **WHEN:** Designing or operating control board interfaces for hydrocarbon towers and vessels during transient startup operations.
- **WHY:** Without simultaneous mass-balance visibility (inflow, outflow, and integrated inventory), operators cannot cross-check a faulty or saturated level gauge against actual net accumulation inside the vessel.
- **PROOF:** US CSB BP Texas City (2005) investigation: the control panel did not display flows into and out of the raffinate splitter tower on the same screen and did not calculate total liquid in the tower, preventing operators from noticing zero outflow and 98 feet of liquid buildup until high-pressure alarms sounded at 12:41 p.m. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-014` — dust_collection_duct_containment (`PRIMARY`)
- **DON'T:** Do not operate pneumatic chip or powder transfer piping with unsealed leaks or uncleaned internal duct buildup—even when downstream drop boxes and dust collectors are present.
- **WHEN:** Blowing dried aluminum scraps or fine combustible particulates through transfer ducting to drop boxes and dust collectors adjacent to furnaces.
- **WHY:** Drop boxes only trap coarse particles and dust collectors capture downstream fines while fine combustible dust still accumulates inside transfer ducts and leaks onto furnace-area ledges, detonating rapidly once an ignition source such as a melting furnace is started.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard": at Hayes Lemmerz (Oct 29, 2003), dried aluminum chips blew through leaking piping to an outdoor steel drop box and dust collector, leaving internal duct and furnace-area dust that exploded ~10 minutes after startup. ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-015` — emergency_pressure_relief_containment (`PRIMARY`)
- **DON'T:** Do NOT route emergency pressure relief from volatile hydrocarbon process towers to an atmospheric blowdown drum that vents directly to the open air.
- **WHEN:** Designing or operating emergency relief and blowdown systems for volatile liquid hydrocarbon distillation or isomerization units.
- **WHY:** Open atmospheric blowdown drums release unburned flammable hydrocarbon vapors (and overflowing liquid) directly at ground level where they form unconfined vapor clouds capable of reaching nearby occupied structures and ignition sources.
- **PROOF:** US CSB BP Texas City (2005) investigation: when operators opened a manual chain valve to relieve compressed gases at 12:41 p.m., the unit's emergency relief system—a 1950s-era blowdown drum—vented flammable hydrocarbon vapor directly into the atmosphere next to occupied contractor trailers. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-020` — facility_siting_and_occupied_buildings (`PRIMARY`)
- **DON'T:** Do NOT locate occupied portable or wood-frame contractor trailers near hazardous hydrocarbon process units or atmospheric relief systems, and never initiate a unit startup without warning trailer occupants.
- **WHEN:** Siting temporary turnaround/maintenance contractor offices and conducting hazardous unit startups near occupied work trailers.
- **WHY:** Wood-frame trailers offer no blast or vapor-cloud protection and sit directly in the flammable dispersion zone during a relief event; without startup notification, uninvolved workers remain inside or return to meetings directly beside the release point.
- **PROOF:** US CSB 15th Anniversary animation/investigation of the March 23, 2005 BP Texas City Refinery explosion: BP sited 10 trailers near the isomerization (ISOM) unit—including a doublewide wood-frame trailer with 11 offices near an atmospheric blowdown drum—and failed to warn occupants returning from lunch at ~1:00 p.m. that the ISOM unit was starting up. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-023` — hazard_communication_standards (`PRIMARY`)
- **DON'T:** Do not rely on incomplete Material Safety Data Sheets (MSDS) or the absence of a comprehensive federal OSHA dust standard in place of NFPA combustible-dust practices.
- **WHEN:** Evaluating industrial dust hazards in general industry where MSDSs omit fine-particle explosibility and no single federal standard mandates specific NFPA provisions.
- **WHY:** Absence of a unified federal rule and poor MSDS communication leave facilities unaware of which NFPA engineering controls apply, allowing preventable dust explosions to continue (~70 additional explosions reported post-2005 before Imperial Sugar).
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard" (2006 CSB report, Chairman John Bresland, NFPA expert Amy Beasley-Spencer, and CSB recommendations urging OSHA to revise its Hazard Communication Standard and issue a comprehensive dust rule). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-024` — hazardous_startup_exclusion_zones (`PRIMARY`)
- **DON'T:** Do not bring extra cross-unit operators directly around pressurized high-temperature hydrogen heat exchangers during startup to manually mitigate expected leaks.
- **WHEN:** Executing manual valve-lineup startup procedures past midnight on heat exchangers with a known history of leaking during startup.
- **WHY:** Stationing seven operators around a three-level heat-exchanger bank to catch anticipated leaks places maximum personnel inside the immediate blast radius if shells compromised by HTHA cracking fail under startup pressure and temperature.
- **PROOF:** US CSB "Animation of Explosion at Tesoro's Anacortes Refinery" (April 1, 2010): six workers from nearby units joined the outside operator by 10:30 p.m. around the heat exchangers past midnight, where middle-vessel steel shells in both banks were severely weakened by HTHA. ([source](https://www.youtube.com/watch?v=8vPaQYM-tWs))

### `CHEM-027` — ignition_source_control (`PRIMARY`)
- **DON'T:** Do NOT allow unisolated internal-combustion vehicles capable of engine backfiring to operate adjacent to hydrocarbon processing units where flammable vapor clouds can accumulate.
- **WHEN:** During refinery process operations or upsets near isomerization (ISOM) units where hydrocarbon vapor releases can collect at ground level.
- **WHY:** An engine backfire provides an immediate open ignition source to an unconfined vapor cloud, initiating a propagating explosion wave that accelerates through process structures and ignites multi-hour secondary fires.
- **PROOF:** In the US CSB 15th Anniversary animation of the BP Texas City refinery disaster, witnesses saw a truck backfire and ignite the vapor cloud near the ISOM unit, triggering explosions that killed 15 trailer workers, injured 180, and shut down the ISOM unit for over two years. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-029` — level_instrumentation_saturation (`PRIMARY`)
- **DON'T:** Do NOT deviate from written startup procedures to overfill a distillation or splitter tower above its level transmitter's maximum calibrated measurement span, nor rely on a single narrow-range indicator when high-level alarms fail.
- **WHEN:** Starting up tall hydrocarbon distillation/splitter towers equipped with a base-mounted level transmitter whose span (e.g., 9 ft) covers only a fraction of vessel height (e.g., 170 ft).
- **WHY:** Once liquid submerges past the upper limit of the level transmitter's span, the instrument cannot measure higher levels and can display false steady or falling values (8.4 ft instead of 98 ft), blinding operators to uncontrolled accumulation until overhead gas compresses and relieves.
- **PROOF:** US CSB BP Texas City (March 23, 2005) investigation: operators routinely filled the 170-foot raffinate splitter tower past its 9-foot level indicator limit during startup to protect the furnace from low-level fluctuations; after a second high-level alarm failed, the gauge read 8.4 feet and falling while actual liquid reached 98 feet (>15x the 6.5-foot normal level). ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-030` — maintenance_integrity_management (`PRIMARY`)
- **DON'T:** Do not leave broken mechanical tank gauges and disabled electronic level transmitters un-repaired for weeks across multiple storage tanks simultaneously.
- **WHEN:** Operating multi-tank flammable storage terminals exposed to lightning, cable breakages, and mechanical wear when large shipments must be split across smaller tanks.
- **WHY:** Weeks-long repair backlogs cause concurrent instrumentation failures across tanks, normalizing manual workarounds and stripping operators of real-time control-room visibility during complex 24+ hour multi-tank distribution operations.
- **PROOF:** US CSB "Filling Blind" investigation of CAPECO (2009), where CSB found float-and-tape devices were poorly maintained, frequently non-functional on multiple tanks at once, and routinely took weeks to repair after lightning strikes or cable breakages. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-033` — nitrosamine_impurity_control (`PRIMARY`)
- **DON'T:** Do not manufacture, formulate, or release Prazosin Hydrochloride 2 mg capsules (or secondary/tertiary amine APIs) without controlling nitrosating agents and validating N-nitroso-prazosin Impurity C below the FDA acceptable intake (AI) limit under CGMP.
- **WHEN:** During synthesis, excipient blending, encapsulation, and stability storage of Prazosin Hydrochloride Capsules, USP, 2 mg (100-count and 1000-count bottles) under CGMP deviations.
- **WHY:** Trace nitrites or nitrosating precursors react with the amine-containing prazosin API to form the Nitrosamine Drug Substance Related Impurity (NDSRI) N-nitroso-prazosin Impurity C; exceeding the FDA acceptable intake threshold introduces probable human carcinogenic/mutagenic risk and triggers Class II regulatory recall.
- **PROOF:** FDA Drug Recall D-0202-2027 (Class II): Granules Pharmaceuticals Inc. / Exelan Pharmaceuticals recalled Prazosin Hydrochloride Capsules, USP, 2 mg (100-count NDC 76282-722-01 and 1000-count NDC 76282-722-10) due to CGMP deviations resulting in N-nitroso-prazosin Impurity C above the FDA acceptable intake limit. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0202-2027))

### `CHEM-034` — normalization_of_deviance_vent_systems (`PRIMARY`)
- **DON'T:** Do not normalize recurring high-pressure events in a vapor vent header caused by low-point liquid accumulation by prescribing daily manual draining.
- **WHEN:** Operating a process vent header with flawed geometry (low points trapping liquid) that routinely triggers high-pressure readings.
- **WHY:** Treating high vent-header pressure as a routine daily drainage chore masks catastrophic liquid chemical breakthroughs into the vapor header, prompting operators to open drains in response to an active pressurized toxic-liquid flood.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility", documenting how flawed vent-header design caused frequent high-pressure events and led DuPont to instruct operators to drain liquid from the vent system daily. ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-037` — particulate_hazard_classification (`PRIMARY`)
- **DON'T:** Do not assume common bulk solids (such as sugar, flour, sawdust, polyethylene, rubber, or aluminum) are non-explosive when reduced to fine particles.
- **WHEN:** Milling, chopping, drying, or handling solid organic materials, food ingredients, pharmaceuticals, plastics, or metals across non-chemical industries.
- **WHY:** Most solid organic materials and many metals will explode if particle sizes are small enough and dispersed at sufficient concentration within confinement; misunderstanding this material behavior causes plants to neglect explosion-prevention engineering controls.
- **PROOF:** US CSB "Combustible Dust: An Insidious Hazard", featuring CSB investigator Blair, polyethylene dust dispersion lab tests from a North Carolina factory, and fatal blasts at Imperial Sugar (2008), Ford River Rouge (1999), Jahn Foundry (1999), Rouse Polymerics (2002), and Malden Mills (1995). ([source](https://www.youtube.com/watch?v=3d37Ca3E4fA))

### `CHEM-038` — pressure_vessel_inspection_htha (`PRIMARY`)
- **DON'T:** Do not assume periodic tube-side fouling disassembly and cleaning verify the structural integrity of steel heat-exchanger shells in hot hydrogen service.
- **WHEN:** Operating shell-and-tube preheat exchangers where hot reactor fluid containing hydrogen flows through the shell side and cool raw naphtha flows inside the tubes.
- **WHY:** Six-month mechanical cleanings only clear internal tube-side scale deposits while leaving undetected long-term cracking caused by tiny hydrogen atoms diffusing into and weakening the outer steel pressure-vessel shells.
- **PROOF:** US CSB "Animation of Explosion at Tesoro's Anacortes Refinery" (2010): despite taking heat exchangers offline every six months to clean tube-side scale (completed March 28–April 1), the steel shells of middle vessels in both banks had severe unknown HTHA cracking. ([source](https://www.youtube.com/watch?v=8vPaQYM-tWs))

### `CHEM-041` — process_deviation_investigation (`PRIMARY`)
- **DON'T:** Do not leave periodic unexpected temperature spikes during routine exothermic batch runs uninvestigated.
- **WHEN:** Operating repeated exothermic production batches where occasional unscheduled temperature excursions occur and self-correct or are manually arrested without root-cause analysis.
- **WHY:** Unexplained exotherms indicate uncharacterized reaction kinetics or marginal cooling under off-design conditions; failing to investigate them leaves the plant blind to runaway thresholds until a cooling disruption triggers catastrophic vessel failure.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories": across 175 MCMT production runs, T2 periodically experienced unexpected temperature increases that the company never fully investigated prior to the fatal runaway explosion. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-042` — process_hazard_analysis_governance (`PRIMARY`)
- **DON'T:** Do NOT dismiss flood risk in a Process Hazard Analysis (PHA) based on long-serving employees' personal memory of past flood depths, nor allow insurer flood-risk reports to remain isolated from plant operations teams.
- **WHEN:** Conducting Process Hazard Analyses (PHAs) and turnover handoffs at hazardous facilities located in federal floodplains or covered by insurer loss-prevention audits.
- **WHY:** Institutional memory under-samples tail events, causing PHA teams to omit credible flood scenarios and fail to act on external engineering warnings (like insurer floodplain designations) when management changes.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: despite the site recording three 100-year floods (one near 500-year) over 40 years and insurer FM Global issuing a September 2016 report citing federal floodplain designations, site staff (apart from a past facility manager) knew nothing of the report and the low-temperature warehouse PHA recorded no flooding risk because workers remembered water never exceeding 2 feet. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-043` — process_instrumentation_human_factors (`PRIMARY`)
- **DON'T:** Do not substitute hourly manual side-gauge readings and hand-calculated fill-time estimates for repaired electronic tank-level transmitters during active multi-tank transfers.
- **WHEN:** Diverting full tanker flow into a smaller storage tank whose remote level transmitter card is out of service (e.g., fully opening the valve to Tank 409 when Tank 411 reaches maximum capacity).
- **WHY:** Intermittent hourly visual checks and manual time-to-fill math introduce human calculation errors and lag behind abrupt flow-rate changes when valves are switched, causing the tank to overflow well ahead of the supervisor's manual estimate.
- **PROOF:** US CSB "Filling Blind" investigation of CAPECO (Oct 22, 2009): Tank 409's out-of-service electronic transmitter card forced hourly manual checks and a supervisor's 1:00 a.m. fill estimate, yet Tank 409 overflowed shortly before midnight after Tank 411 maxed out at 10:00 p.m. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-044` — process_isolation_line_clearing (`PRIMARY`)
- **DON'T:** Do not flush blocked reactor piping with hot water without positively isolating valves to water-reactive or hydrate-forming chemical feedlines.
- **WHEN:** Clearing common post-shutdown reaction-piping slurry blockages connected to a methyl mercaptan feedline and storage tank during cold ambient weather.
- **WHY:** An inadvertently open isolation valve lets flush water (~2,000 pounds) backflow into the chemical feedline and storage tank; in cold weather, the water mixes with methyl mercaptan to form a solid hydrate plug that blocks the main feedline.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility" (Lannate insecticide unit, November 12–13 startup attempt). ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-046` — process_safety_overfill_lopa (`PRIMARY`)
- **DON'T:** Do not rely on a single primary level-measurement device (such as a mechanical float-and-tape gauge) as the sole safeguard against overfilling flammable liquid storage tanks.
- **WHEN:** Executing bulk flammable liquid transfers (such as unloading over 10 million gallons of gasoline across multiple storage tanks over 24+ hours).
- **WHY:** When the sole primary gauge or its electronic transmitter fails, there is neither an independent high-level alarm nor an automatic overfill prevention system (safety instrumented system) to alert operators or shut off/divert flow at critically high levels, allowing uncontained tank venting (~200,000 gallons across 107 acres on a windless night) and catastrophic vapor-cloud explosion.
- **PROOF:** US CSB "Filling Blind" investigation of the October 22, 2009 Caribbean Petroleum Corporation (CAPECO) tank farm explosion (17 of 48 tanks destroyed, ~300 nearby homes and businesses damaged), featuring tank expert Phil Myers and CSB investigator Parasram. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-047` — process_unit_shutdown_criteria (`PRIMARY`)
- **DON'T:** Do NOT defer shutting down a refinery process unit when a non-isolable leak appears on high-temperature combustible piping with a history of corrosion thinning.
- **WHEN:** Detecting liquid dripping from high-temperature (640°F) light gas oil or similar combustible process piping that cannot be isolated from the distillation tower by a shut-off valve.
- **WHY:** Without an isolation valve, system pressure and hot inventory continuously feed the defect; keeping the unit online delays depressurization while thinning progresses toward sudden rupture.
- **PROOF:** US CSB Chevron Richmond Refinery (August 6, 2012) investigation: although the head operator considered the Number 4 sidecut leak serious and an operator recommended shutting down the crude unit, managers informally decided to keep operating and pinpoint the leak first, escalating a small drip into a major fire that sent over 15,000 nearby residents to hospitals. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `CHEM-052` — reactive_chemical_process_safety (`PRIMARY`)
- **DON'T:** Do not operate an exothermic batch reactor with only a single-point city-water cooling jacket and no immediately available backup cooling system.
- **WHEN:** Running batch reactions with exothermic self-heating (such as mixing liquid chemicals and sodium metal to produce MCMT) where temperature continues rising above 300 °F–360 °F even after heating is shut off.
- **WHY:** Any blockage in the water supply piping or single valve failure disables the sole heat-removal path, allowing exothermic heat generation to outpace cooling and escalate into an uncontrollable runaway reaction faster than emergency pressure relief can safely vent.
- **PROOF:** US Chemical Safety Board (CSB) investigation talk "Runaway: Explosion at T2 Laboratories" (Visscher, Hall, Hendershot): T2 equipped its 2,500-gallon MCMT reactor with only a city-water cooling jacket; when a piping blockage or valve failure disabled cooling after external heat was turned off at 300 °F, there was no backup cooling, causing pressure to reach 400 psi, burst the rupture disc, and detonate within 10 seconds with ~1,400 lbs TNT equivalence, killing four people. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-053` — reactive_chemical_thermal_runaway (`PRIMARY`)
- **DON'T:** Do NOT allow organic peroxides requiring sub-32°F storage to depend on manual tending by an on-site rideout crew or on-site refrigerated trailers trapped in a warm-climate flood zone without flood-proof continuous cooling.
- **WHEN:** Storing or staging reactive organic peroxides with a hard 32°F decomposition ceiling during multi-day severe weather in warm ambient conditions (e.g., late-summer Texas coast).
- **WHY:** Once refrigeration stops, only thermal lag prevents warming past 32°F; human rideout crews cannot remain indefinitely in rising floodwaters, and forced evacuation leaves isolated trailers unable to maintain cooling until exothermic decomposition triggers ignition.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: organic peroxides that decompose and catch fire above 32°F were moved into diesel refrigerated trailers on higher site ground tended by an 11-person rideout crew, but once rising water forced the crew to evacuate, unmonitored cooling failed and one of the nine trailers caught fire. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CHEM-054` — reactive_hazard_competency (`PRIMARY`)
- **DON'T:** Do not rely on general chemistry or chemical engineering undergraduate degrees and general industry experience as a substitute for formal reactive-hazard training when supervising exothermic processes.
- **WHEN:** Designing, owning, or operating reactors handling reactive or exothermic mixtures capable of violent energy release under foreseeable abnormal conditions.
- **WHY:** Without specialized reactive-hazard awareness (e.g., CCPS/DIERS methodologies), operators and technical leaders underestimate both the existence of runaway chemistry and the blast magnitude, delaying evacuation and omitting engineered relief safeguards.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories" (Hendershot & CSB Board): T2's co-owners held undergraduate degrees in chemistry and chemical engineering and industry experience, yet neither was trained to recognize or control reactive hazards, resulting in inadequate safeguards and a co-owner warning staff too late before dying in the blast. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-056` — refinery_mechanical_integrity_htha (`PRIMARY`)
- **DON'T:** Do not treat recurring startup leaks on shell-and-tube heat exchangers in high-temperature hydrogen service as normal operating behavior.
- **WHEN:** Restarting fouled naphtha-hydrotreater heat-exchanger banks after semi-annual offline cleaning while the companion bank remains in service.
- **WHY:** Normalizing startup leaks conditions refinery staff to treat abnormal pressure-boundary distress as routine nuisance rather than investigating long-term structural cracking from High Temperature Hydrogen Attack (HTHA) in the steel shells.
- **PROOF:** US CSB "Animation of Explosion at Tesoro's Anacortes Refinery" (March 28–April 1, 2010 naphtha hydrotreater startup). ([source](https://www.youtube.com/watch?v=8vPaQYM-tWs))

### `CHEM-057` — refinery_process_safety_siting (`PRIMARY`)
- **DON'T:** Do NOT locate lightweight wood-and-metal-frame worker trailers in or near the blast path of hydrocarbon processing units (such as an isomerization/ISOM unit).
- **WHEN:** When siting temporary offices, contractor trailers, or occupied buildings around active refinery hydrocarbon processing units and chemical storage tank farms.
- **WHY:** If a flammable vapor cloud forms and ignites, the blast pressure wave accelerates through congested process structures and blows apart non-blast-resistant wood-and-metal-frame trailers, exposing occupants directly to fatal structural collapse and blast trauma.
- **PROOF:** In the US CSB 15th Anniversary animation and investigation of the BP Texas City refinery explosion, blast pressure waves from the ISOM unit vapor-cloud explosion blew apart wood-and-metal-frame trailers in the blast path, killing 12 of 20 occupants in a doublewide trailer and 3 workers in a nearby trailer, injuring 180 workers, and damaging 50 chemical storage tanks. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-060` — regulatory_compliance_process_risk (`PRIMARY`)
- **DON'T:** Do not treat the absence of explicit EPA or OSHA mandates for risk assessments and automatic overfill prevention as an acceptable safety baseline for large flammable storage facilities.
- **WHEN:** Storing large inventories of gasoline or other flammables near communities under legacy regulations that do not require formal risk assessments, regular testing/inspection, or safety instrumented overfill systems.
- **WHY:** Relying on inadequate statutory minimums leaves bulk tank farms without independent high-integrity overfill shutoff controls or risk assessments, allowing routine transfer upsets to escalate into multi-day fires and off-site blast damage.
- **PROOF:** US CSB "Filling Blind" testimony by CSB investigators Engler and Egland on CAPECO (2009) and post-Buncefield UK safety instrumented system standards, prompting CSB recommendations to EPA, OSHA, API, and fire code organizations. ([source](https://www.youtube.com/watch?v=41QMaJqxqIo))

### `CHEM-062` — shift_handover_and_fatigue (`PRIMARY`)
- **DON'T:** Do not resume a hazardous unit startup across shift changes using vague one-line logbook entries, skipped supervisor briefings, or board operators working extreme consecutive 12-hour shifts (e.g., 30 days straight).
- **WHEN:** Pausing and resuming transient chemical/refinery startups across night-to-day shift transitions with multiple control rooms and fatigued staff.
- **WHY:** Fatigue combined with missing inventory records and skipped verbal briefings causes incoming operators to pump fresh feed into an already overfilled vessel with its automatic level-control outlet valve left shut.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the incoming day board operator was starting his 30th consecutive 12-hour shift, found only a one-line logbook note ("ISOM brought in some raff to unit to pack raff with") with no inventory or routing instructions, and the dayshift supervisor arrived over an hour late at 7:15 a.m. without a nightshift briefing, leading to conflicting routing instructions and a closed level-control valve when startup resumed at 9:51 a.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-063` — startup_troubleshooting_interlocks (`PRIMARY`)
- **DON'T:** Do not leave a chemical feed pump running and a vent-header valve open while externally heating a hydrate-blocked feedline during a paused unit startup.
- **WHEN:** Closing the reactor isolation valve and stepping away after a failed startup while hot water hoses remain under pipe insulation to melt a solid methyl mercaptan hydrate above 52°F.
- **WHY:** The instant the remaining hydrate melts, the running feed pump drives pressurized liquid methyl mercaptan along the path of least resistance—straight through the open vent-header valve into a vapor vent system never designed to hold liquid, rapidly overpressurizing it.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility": on Friday at 1:30 a.m. operators closed the reactor valve and took a break while leaving the pump on, hot water hoses heating the line >52°F, and the second vent-header valve open; at 2:45 a.m. the hydrate cleared and flooded the vent header. ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-064` — thermal_coupling_in_distillation (`PRIMARY`)
- **DON'T:** Do NOT pump hot tower bottoms through a feed-preheat heat exchanger while diagnosing unexplained high tower pressure and unverified liquid levels.
- **WHEN:** Troubleshooting high pressure and lack of outflow on a heated distillation/splitter tower when true internal liquid height is unknown.
- **WHY:** Routing hot bottom product through a feed/bottoms heat exchanger rapidly transfers heat into the upper feed stream (+141°F spike), flashing and thermally expanding liquid trapped high in an overfilled tower and causing violent pressure surge and liquid carryover into relief lines.
- **PROOF:** US CSB BP Texas City (2005) investigation: after 12:41 p.m. high-pressure alarms, operators opened the valve to send very hot bottoms from the tower to storage; passing through the heat exchanger suddenly raised the temperature of liquid entering high up the tower by 141°F right before ~1:00 p.m., driving the catastrophic release. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `CHEM-065` — toxic_release_containment_design (`PRIMARY`)
- **DON'T:** Do not route or open liquid drain valves for toxic chemical vent headers inside an enclosed, occupied manufacturing building.
- **WHEN:** Connecting a toxic-chemical storage tank's vent header to process equipment inside a multi-story manufacturing building and draining accumulated liquid from that header.
- **WHY:** Opening indoor drain valves dumps unanticipated pressurized liquid methyl mercaptan directly onto an enclosed building floor, where it immediately vaporizes into lethal toxic gas faster than workers can escape.
- **PROOF:** US CSB "Animation of Chemical Release at DuPont's La Porte Facility": two operators opened two vent-system drain valves on the third floor of the Lannate building to relieve pressure, releasing liquid methyl mercaptan that vaporized and killed both workers. ([source](https://www.youtube.com/watch?v=pbFzuS8Bdhw))

### `CHEM-077` — ammonium_nitrate_thermal_detonation (`PRIMARY`)
- **DON'T:** NEVER store bulk ammonium nitrate near heat sources or fire hazards assuming it cannot detonate without an added fuel such as ANFO.
- **WHEN:** When storing or handling bulk ammonium nitrate (NH4NO3) above ambient temperatures or in facilities exposed to external fires (>170 °F / 230 °C).
- **WHY:** Pure NH4NO3 decomposes exothermically into N2O, H2O, and toxic red-brown NOx fumes at 230-260 °C; fire-driven self-heating past 280 °C triggers rapid self-accelerating thermal decomposition and full detonation (2NH4NO3 -> 2N2 + O2 + 4H2O) without any external fuel mixture.
- **PROOF:** August 4, 2020 Beirut port detonation of 2,750 tons of stored ammonium nitrate and thermal decomposition studies citing 230-260 °C and >280 °C transition thresholds. ([source](https://chemistry.stackexchange.com/questions/138440/how-does-ammonium-nitrate-explode-on-its-own))

### `CHEM-087` — static_electricity_solvent_transfer (`PRIMARY`)
- **DON'T:** DO NOT rely solely on standard equipment bonding and grounding without inerting, anti-static additives, or reduced flow rates when transferring nonconductive flammable liquids.
- **WHEN:** When pumping low-conductivity flammable solvents (such as VM&P naphtha) into bulk storage tanks.
- **WHY:** Nonconductive liquids accumulate static electricity faster than it can dissipate through grounded tank walls, allowing a static spark discharge from the liquid or internals to ignite the explosive headspace vapor-air mixture.
- **PROOF:** USCSB investigation of the July 17, 2007 Barton Solvents explosion in Valley Center, Kansas (McClure, Holmstrom, Wark), where bonded and grounded transfer equipment still exploded while pumping VM&P naphtha. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-088` — tank_level_float_grounding (`PRIMARY`)
- **DON'T:** NEVER use tank-level measuring floats attached via loose, flexible linkage assemblies to a grounded metal tape inside tanks holding flammable vapors.
- **WHEN:** During filling or turbulent liquid transfer inside a storage tank equipped with a tape-and-float level gauge.
- **WHY:** Swirling turbulent liquid causes the float to drift and rock, creating slack in the metal tape that breaks continuity across the loose linkage; the ungrounded float accumulates static charge and sparks across the gap to ignite vapors.
- **PROOF:** USCSB investigation of the Barton Solvents explosion (July 17, 2007), where turbulent filling inside a 15,000-gallon VM&P naphtha tank slackened the metal tape and intermittently broke grounding across the float linkage. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-089` — nonconductive_fluid_pumping (`PRIMARY`)
- **DON'T:** DO NOT repeatedly cycle transfer pumps on and off or draw air, water, or sediment into lines when pumping nonconductive flammable solvents.
- **WHEN:** When switching hoses between tank trailer compartments or transferring low-conductivity hydrocarbons into storage tanks.
- **WHY:** Switching compartments draws air bubbles into the line while water, sediment, and repeated pump starting and stopping create multi-phase turbulence that generates static charge far faster than the liquid can relax it.
- **PROOF:** USCSB investigator Holmstrom on the Barton Solvents VM&P naphtha explosion, identifying hose switching across three trailer compartments, air entrainment, pump start-stop cycling, and tank water/sediment as static accelerators. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-090` — flammable_headspace_volatility (`PRIMARY`)
- **DON'T:** DO NOT treat less-volatile solvents like VM&P naphtha, hexane, heptane, toluene, xylene, or benzene as lower tank-explosion hazards than gasoline.
- **WHEN:** When storing or transferring intermediate-volatility flammable liquids at normal ambient storage tank temperatures.
- **WHY:** Unlike highly volatile gasoline—which typically makes tank headspaces too rich to burn—less-volatile solvents form vapor-air mixtures right inside the explosive flammable range at normal tank temperatures.
- **PROOF:** USCSB investigator Holmstrom and case study on the Barton Solvents Valley Center explosion contrasting gasoline (headspace normally too rich) against intermediate-volatility solvents. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-092` — bleve_firefighting_standoff (`PRIMARY`)
- **DON'T:** NEVER assume firefighters or responders are safe beside a flame-impinged liquefied-gas tank simply by staying away from the ends of the vessel.
- **WHEN:** When fire engulfs a pressurized liquefied-gas storage vessel (such as a propane tank) and responders approach to cool nearby structures.
- **WHY:** Flames heating the unwetted upper tank wall above the liquid level overheat and weaken the steel until the tank ruptures in a BLEVE, rocketing lethal metal fragments in all directions—not just from the tank ends.
- **PROOF:** USCSB emergency preparedness investigation (Horowitz) of the April 9, 1998 Herrig Brothers Poultry Farm 42-foot propane tank BLEVE in Albert City, Iowa, which killed two volunteer firefighters and injured seven. ([source](https://www.youtube.com/watch?v=R2Ez7lkjg1Y))

### `CHEM-093` — uncontained_vapor_cloud_evacuation (`PRIMARY`)
- **DON'T:** DO NOT allow employees, technicians, or occupants to remain inside adjacent buildings or stand beside a leaking propane tank while an uncontrolled vapor cloud forms.
- **WHEN:** When a pressurized propane transfer fails and releases an uncontained liquid or vapor geyser near occupied buildings.
- **WHY:** Invisible flammable propane vapor spreads outdoors and infiltrates adjacent structures through roof vents or openings until the entire interior becomes a confined explosive fuel-air mixture that kills both lingering staff and arriving responders.
- **PROOF:** USCSB investigation of the January 30, 2007 Ghent, West Virginia convenience store propane explosion, where a 30-minute leak entered roof vents and killed two technicians and two emergency responders. ([source](https://www.youtube.com/watch?v=R2Ez7lkjg1Y))

### `CHEM-094` — lpg_piping_ignition_siting (`PRIMARY`)
- **DON'T:** DO NOT rely on an excess flow valve alone as impact protection on propane piping, or site hot vaporizers within vapor-drift distance of storage tank lines.
- **WHEN:** When designing or guarding liquefied petroleum gas (propane) storage piping near vehicle paths and fired vaporizers.
- **WHY:** External mechanical impact can shear piping in a flow regime where the excess flow valve fails to seat and shut off flow, letting heavy gas drift across tens of feet to a hot vaporizer and ignite a tank-engulfing fire.
- **PROOF:** USCSB investigation of the April 9, 1998 Herrig Brothers Poultry Farm incident in Albert City, Iowa, where an ATV sheared tank piping, the excess flow valve failed to stop the leak, and propane ignited at a vaporizer 37 feet away. ([source](https://www.youtube.com/watch?v=R2Ez7lkjg1Y))

### `CHEM-095` — fcc_shutdown_slide_valve_isolation (`PRIMARY`)
- **DON'T:** NEVER rely on closed catalyst slide valves alone to isolate regenerator air from reactor hydrocarbons during an FCC unit shutdown.
- **WHEN:** During shutdown or startup transient states of a Fluid Catalytic Cracker (FCC) when catalyst circulation stops and operating pressure balances are lost.
- **WHY:** Catalyst erodes slide valves over normal runs; once circulation stops during shutdown, catalyst falls through the eroded valve, opening an unsealed gas path that lets regenerator air flow backward into hydrocarbon-filled downstream vessels and detonate.
- **PROOF:** USCSB investigation (Owens) of the April 26, 2018 Husky Superior Refinery FCC explosion in Wisconsin, where catalyst dropped out of an eroded slide valve and let regenerator air backflow into hydrocarbons, injuring 36 workers and causing $550M in damage. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-096` — refinery_transient_hazard_siting (`PRIMARY`)
- **DON'T:** DO NOT skip transient isolation safeguards during refinery shutdowns near large above-ground flammable or toxic storage tanks such as hot asphalt or hydrofluoric acid (HF).
- **WHEN:** During maintenance shutdowns and startups of high-energy process units located within fragment-throw range of bulk chemical or hot-hydrocarbon storage.
- **WHY:** Transient air-hydrocarbon explosions launch heavy vessel debris hundreds of feet, puncturing adjacent storage tanks, spilling burning material over containment berms across operating units, and threatening catastrophic toxic HF releases.
- **PROOF:** USCSB investigation of the April 26, 2018 Husky Superior Refinery explosion, where vessel debris flew ~200 feet to puncture a hot asphalt tank (overflowing its containment berm) and caused a serious near-miss on an adjacent HF tank. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-097` — sodium_hydrosulfide_acid_segregation (`PRIMARY`)
- **DON'T:** NEVER allow sodium hydrosulfide (NaHS / Nash) solutions or flakes to be heated or inadvertently mixed with any acid.
- **WHEN:** During transfer, storage, line flushing, or chemical handling of NaHS in pulp and paper mills, leather tanning, mining, or chemical transport.
- **WHY:** Heating NaHS or contacting it with acid instantaneously liberates massive volumes of colorless, flammable, and acutely toxic hydrogen sulfide (H2S) gas; improper mixing or transfer caused roughly one-third of all recorded US NaHS incidents.
- **PROOF:** CSB Video Safety Bulletin on Sodium Hydrosulfide by investigator Randy McClure (45 US incidents 1971–2004, 32 deaths, 176 injuries, including the January 2002 Alabama pulp mill incident killing 2 workers). ([source](https://www.youtube.com/watch?v=Roc6wLH1rfo))

### `CHEM-098` — h2s_olfactory_fatigue_detection (`PRIMARY`)
- **DON'T:** NEVER rely on your sense of smell (the "rotten egg" odor) to judge whether hydrogen sulfide (H2S) gas is present or at safe levels.
- **WHEN:** Whenever working around NaHS, acid-sulfide reactions, or any process capable of releasing H2S gas.
- **WHY:** Although H2S smells like rotten eggs at low concentrations, rising concentrations rapidly deaden the olfactory nerve (olfactory fatigue), tricking workers into thinking the gas dissipated right before respiratory paralysis and death.
- **PROOF:** CSB Sodium Hydrosulfide Video Safety Bulletin (Randy McClure), warning workers against relying on odor rather than engineering ventilation, H2S gas detectors, and PPE. ([source](https://www.youtube.com/watch?v=Roc6wLH1rfo))

### `CHEM-099` — distillation_startup_level_instrumentation (`PRIMARY`)
- **DON'T:** NEVER deliberately overfill a distillation or splitter tower above the upper measurement limit of its level transmitter during unit startup.
- **WHEN:** During startup of hydrocarbon distillation towers (such as a raffinate splitter) to avoid running low level and damaging downstream furnaces.
- **WHY:** Once liquid exceeds the level transmitter's maximum span (e.g., 9 feet), control-room operators become completely blind to actual tower inventory; if a redundant high-level alarm fails, continued feed and furnace firing overfill and erupt the column.
- **PROOF:** USCSB investigation (Don Holmstrom) of the March 23, 2005 BP Texas City ISOM Unit explosion (15 killed, 180 injured), where operators routinely filled a 170-ft raffinate splitter past its 9-ft level indicator to ~13 feet. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-100` — turnaround_trailer_blast_siting (`PRIMARY`)
- **DON'T:** NEVER site portable contractor or worker trailers close to active hazardous process units, especially during maintenance turnarounds and startups.
- **WHEN:** When staging temporary office, break, or contractor trailers for plant turnarounds near operating hydrocarbon units.
- **WHY:** Process units experience their highest explosion risk during shutdown and startup transients; locating unhardened portable trailers within the blast radius converts a process upset into mass casualties among maintenance and contractor personnel.
- **PROOF:** USCSB investigation of the March 23, 2005 BP Texas City Refinery disaster, where BP placed ten portable trailers near the ISOM unit, turning the unit explosion into 15 fatalities and 180 injuries. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-103` — process_tower_level_instrumentation (`PRIMARY`)
- **DON'T:** NEVER rely on a single uncalibrated tower level indicator without cross-checking inflow, outflow, and total inventory on one control screen.
- **WHEN:** Starting up or filling a tall distillation or isomerization (ISOM) tower where liquid level can exceed normal operating range.
- **WHY:** An improperly calibrated transmitter reports a safe, falling level while actual liquid rises past 15 times normal height, blinding operators until liquid floods the overhead vapor line and causes catastrophic overpressure.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): an improperly calibrated level indicator reported 8.4 feet and falling while liquid inside the tower actually rose above 15 times normal height. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-104` — control_room_hmi_mass_balance (`PRIMARY`)
- **DON'T:** DO NOT configure a process tower control panel without displaying inflows, outflows, and calculated total liquid volume on the same screen.
- **WHEN:** Designing or operating distributed control system (DCS) graphics for hydrocarbon towers during startup or abnormal fills.
- **WHY:** Separating feed and rundown flow indications and omitting a real-time inventory calculation prevents control room operators from recognizing net liquid accumulation when a level indicator drifts or fails.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): the ISOM control panel neither displayed flows into and out of the tower on the same screen nor calculated total liquid inside the tower. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-105` — emergency_relief_blowdown_design (`PRIMARY`)
- **DON'T:** NEVER vent flammable hydrocarbon emergency relief streams through an open-stack atmospheric blow-down drum instead of a flare or closed system.
- **WHEN:** Operating legacy refining or chemical units equipped with atmospheric knockout vessels (such as 1950s-era blow-down drums).
- **WHY:** When a major relief discharge overfills an atmospheric blow-down drum, hot liquid and vapor erupt directly from the top of the stack onto the ground, rapidly generating an unconfined, ground-hugging flammable vapor cloud.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): three relief valves sent nearly 52,000 gallons of flammable liquid into a 1950s-era atmospheric blow-down drum, erupting as a geyser and forming a vapor cloud in 90 seconds. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-106` — heat_exchanger_thermal_swell (`PRIMARY`)
- **DON'T:** DO NOT route hot tower bottoms through a feed heat exchanger during an overpressure upset without accounting for feed preheat thermal swell.
- **WHEN:** Relieving high tower pressure or lack of outflow by opening bottom-to-storage rundown valves coupled to a feed/bottoms heat exchanger.
- **WHY:** Hot bottom liquid flowing through the exchanger suddenly spikes incoming upper-tower feed temperature (e.g., by 141 degrees F), causing liquid inside the tower to boil and swell into the overhead vapor line and pop emergency relief valves.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): opening bottom rundown to storage sent hot liquid through the heat exchanger, jumping upper-tower feed temperature by 141 degrees Fahrenheit and boiling the tower over. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-107` — distillation_upset_thermodynamics (`PRIMARY`)
- **DON'T:** NEVER assume turning off furnace burners will arrest tower overpressure while hot rundown continues preheating incoming tower feed.
- **WHEN:** Responding to a high-pressure alarm on a liquid-packed hydrocarbon tower by cutting furnace firing while manipulating rundown flows.
- **WHY:** Turning off burners does not eliminate heat transfer across a bottoms-to-feed exchanger; once hot bottoms flow starts, the 141-degree-F feed temperature surge boils and swells the trapped inventory faster than furnace cooldown acts.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): operators shut off two furnace burners to lower pressure, yet opening hot bottoms rundown still spiked feed temperature by 141 degrees F and triggered three relief valves 150 feet below. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-108` — safety_instrumented_alarm_integrity (`PRIMARY`)
- **DON'T:** DO NOT operate an emergency blow-down drum without a verified, working high-level alarm independent of downstream process sewer alarms.
- **WHEN:** Operating any hydrocarbon unit whose emergency relief valves discharge into a blow-down or knockout drum drained to a process sewer.
- **WHY:** If the blow-down drum high-level alarm fails to activate during a relief discharge, operators only receive indirect sewer alarms and fail to realize flammable liquid is about to erupt out of the stack.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): nearly 52,000 gallons overflowed the blow-down drum into a process sewer, but the drum's high-level alarm failed to sound, leaving operators unaware of the unfolding geyser. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-109` — plant_facility_trailer_siting (`PRIMARY`)
- **DON'T:** NEVER site occupied wood-and-metal-frame contractor trailers adjacent to active hydrocarbon process units or atmospheric blow-down drums.
- **WHEN:** Placing temporary maintenance offices, break rooms, or meeting trailers inside an active refinery or chemical manufacturing site.
- **WHY:** An unconfined vapor cloud from a relief stack can engulf nearby trailers within 90 seconds, and light wood-and-metal-frame structures shatter under blast overpressure, killing or severely injuring non-operational occupants.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): workers gathered in a double-wide wood-and-metal-frame trailer right near the blow-down drum, which was engulfed in 90 seconds and blown apart by the blasts. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-111` — vapor_cloud_ignition_control (`PRIMARY`)
- **DON'T:** NEVER park or idle diesel vehicles within vapor-cloud reach of hydrocarbon blow-down drums, vents, or emergency relief stacks.
- **WHEN:** Operating pickup trucks or diesel mobile equipment near hydrocarbon process units during startups, upsets, or potential releases.
- **WHY:** Flammable vapor drawn into a diesel air intake fuels uncontrollable engine overspeed that operators cannot shut off with the ignition switch, followed by an engine backfire that detonates the surrounding vapor cloud.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): two workers idled a pickup truck about 25 feet from the blow-down drum; flammable vapor entered the diesel intake, caused uncontrollable racing, and a backfire ignited the cloud. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-115` — reactor_mechanical_integrity (`PRIMARY`)
- **DON'T:** NEVER put an operating batch reactor back into service after installing a new manway or seal without verifying its pressure design rating and completing a formal pressure test.
- **WHEN:** When commissioning a newly installed or modified manway assembly on a closed chemical reactor handling heated flammable solvents.
- **WHY:** An under-rated manway seal that has not been pressure-tested fails below expected containment pressure, venting pressurized solvent vapors and hot resin liquid into enclosed rooms where the flammable vapor cloud finds an ignition source within minutes.
- **PROOF:** USCSB ("Low Pressure, Fatal Consequence: Explosion at Yenkin-Majestic"): a newly installed manway seal on Kettle 3 failed under internal pressure without prior pressure testing, releasing solvent vapors and hot resin that ignited within 2 minutes, killing 1 worker, injuring 8, and causing over $90M in damage. ([source](https://www.youtube.com/watch?v=35FkCArjLU0))

### `CHEM-116` — batch_reactor_agitator_interlocks (`PRIMARY`)
- **DON'T:** NEVER charge a flammable cooling solvent such as VM&P naphtha into a hot resin kettle (~455°F) without positively verifying the agitator is running and equipping agitator trips with audible alarms.
- **WHEN:** When adding volatile flammable solvents at the end of a high-temperature batch resin reaction to cool the reactor contents.
- **WHY:** If the agitator shuts down silently while the operator is away running lab samples, the operator can charge solvent over tens of minutes into unmixed 455°F resin, driving hazardous pressurization and vapor release that overwhelms vessel seals.
- **PROOF:** USCSB ("Low Pressure, Fatal Consequence: Explosion at Yenkin-Majestic"): Kettle 3's agitator stopped unexpectedly with no audible alarm while the operator was testing a sample in the lab; believing it was still running, the operator added flammable VM&P naphtha to 455°F resin over 26 minutes prior to the catastrophic vapor release. ([source](https://www.youtube.com/watch?v=35FkCArjLU0))

### `CHEM-117` — refinery_unit_siting_containment (`PRIMARY`)
- **DON'T:** DO NOT assume an earthen or concrete tank containment berm will hold hot hydrocarbons if high-pressure process vessels nearby can fail and launch shrapnel into tank walls.
- **WHEN:** When evaluating separation distances, blast-debris trajectories, and dike containment around large above-ground storage tanks adjacent to FCC or high-energy process units.
- **WHY:** Explosion shrapnel flying hundreds of feet can puncture the side of an above-ground tank above grade, causing hot liquid such as asphalt to surge over the containment berm into live operating units and ignite hours later.
- **PROOF:** USCSB ("Transient Hazards: Explosion at the Husky Superior Refinery"): flying vessel debris traveled ~200 feet and punctured an asphalt storage tank; hot asphalt poured over the containment berm into operating units and ignited two hours later, nearly compromising a nearby HF tank. ([source](https://www.youtube.com/watch?v=sFhkzK7jkKg))

### `CHEM-120` — sds_thermal_stability_limits (`PRIMARY`)
- **DON'T:** NEVER rely on the decomposition temperature printed on a Safety Data Sheet (SDS) as a safe thermal operating limit without running reactive hazard screening such as DSC or ARC.
- **WHEN:** When heating, drying, or holding thermally unstable solids or chlorinating agents under vacuum or steam-jacketed conditions.
- **WHY:** An SDS can report a high rapid-decomposition figure (e.g., 240–250°C) while self-accelerating decomposition begins over 150°C lower under prolonged bulk heating, silently initiating an unstoppable exothermic runaway inside an uncooled vessel.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Clearon's SDS listed CDB56 decomposition at 240–250°C, but post-incident testing proved CDB56 begins runaway decomposition at just 81°C, causing a steam-heated dryer to explode and kill 1 worker. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-122` — process_scaleup_and_equipment_selection (`PRIMARY`)
- **DON'T:** NEVER test an unproven chemical dehydration or reaction procedure directly at full production scale inside existing equipment that has never been qualified for that chemistry.
- **WHEN:** When adapting a legacy batch process to a different vessel geometry, such as a rotary double cone dryer, that neither client nor toller has used before for that compound.
- **WHY:** Full-scale bulk solids have far worse surface-to-volume heat dissipation than lab samples, and skipping laboratory or pilot-scale trials prevents you from observing slow exothermic onset before large batches trap heat and overpressurize the vessel.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Clearon had never used a rotary double cone dryer to dehydrate CDB56; both companies ran an unvetted dehydration method directly at full production scale without prior lab testing, ending in a catastrophic dryer detonation. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-123` — pressure_vessel_relief_and_cooling (`PRIMARY`)
- **DON'T:** DO NOT process thermally decomposable materials in a closed vessel that lacks both rapid emergency cooling capacity and pressure relief sized for decomposition gas generation.
- **WHEN:** When repurposing existing batch dryers or pressure vessels for reactive chemicals that evolve toxic or pressurized gases upon overheating.
- **WHY:** Once decomposition starts, shutting off external steam does not stop internal self-heating; without rapid cooling or properly sized relief devices, gas generation spikes pressure until the vessel ruptures catastrophically, launching debris up to half a mile.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Optima Belle used an existing rotary double cone dryer that was not designed or sized to rapidly cool overheated CDB56 or relieve decomposition pressure, resulting in vessel fragmentation up to 0.5 miles away and a ruptured methanol line. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-124` — runaway_reaction_troubleshooting (`PRIMARY`)
- **DON'T:** NEVER stop troubleshooting and leave a batch vessel unattended overnight when internal temperature keeps climbing after steam is shut off or when contents turn yellow, form dark specks, and smell of decomposition gas.
- **WHEN:** When troubleshooting stalled drying or off-spec batches showing unexpected color changes, lumping, gas odors, and persistent temperature rise without external heating.
- **WHY:** Self-heating after external steam isolation is a textbook signature of an active exothermic runaway reaction—not harmless equipment corrosion—and pausing the batch accelerates thermal buildup until pressure spikes and ruptures the vessel within minutes.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): workers saw dark specks, yellowish lumpy powder, chlorine odor, and rising internal temperature with steam off; assuming corrosion, they paused operations at 9:30 p.m. for the night, and the dryer exploded ~10 minutes later at 9:40 p.m. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-125` — batch_dryer_upset_recovery (`PRIMARY`)
- **DON'T:** DO NOT reintroduce steam heating to a batch dryer after an unexplained operational stop without first ruling out thermal decomposition when moisture targets are failing to drop.
- **WHEN:** When restarting a stalled thermal drying cycle after troubleshooting operational abnormalities on a heat-sensitive or oxidizing powder.
- **WHY:** Reapplying jacket steam to material that has already suffered thermal stress pushes decomposing solids deeper into self-accelerating exotherm, turning a stalled batch into an uncontrollable runaway pressure spike.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): after stopping the rotary dryer for an hour to troubleshoot late-afternoon problems, workers restarted rotation and reintroduced steam; within hours the CDB56 showed dark specks, self-heated after steam shutoff, and detonated. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-126` — reactive_chemical_process_scaleup (`PRIMARY`)
- **DON'T:** DO NOT repurpose existing drying equipment like a rotary dryer for a reactive chemical without lab-scale and pilot-scale thermal stability studies
- **WHEN:** When adapting an existing chemical plant's available dryer or vessel to dehydrate a new reactive compound
- **WHY:** Substituting dryer technology without empirical thermal characterization hides self-accelerating decomposition thresholds, causing runaway heating, catastrophic explosion, fire, and toxic release.
- **PROOF:** USCSB investigation "Outsourcing Responsibility: Explosion at Optima Belle (part 4)": Clearon and Optima Belle dehydrated CDB56 using Optima Belle's existing rotary dryer without conducting pilot/lab studies or evaluating the technology change from the typical dryer type, resulting in self-accelerating decomposition and a fatal explosion. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-129` — heat_exchanger_overpressure_protection (`PRIMARY`)
- **DON'T:** NEVER install isolation block valves between a shell-and-tube reboiler and its column-mounted pressure relief valve without adding dedicated vessel relief
- **WHEN:** When adding valves to parallel distillation column reboilers so one unit can be isolated for cleaning while the fractionator keeps running
- **WHY:** Closing the process block valves completely severs the standby reboiler shell from the fractionator's overhead relief valve, leaving the vessel with zero overpressure protection if liquid inside is heated.
- **PROOF:** USCSB case study "Blocked In (part 1 & 2)" on the June 13, 2013 Williams Geismar Olefins Plant explosion: valves installed in 2001 to isolate each propylene fractionator reboiler for cleaning severed the standby reboiler from the relief valve atop the column, leading to a rupture that killed 2 and injured 167. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-130` — heat_exchanger_startup_operations (`PRIMARY`)
- **DON'T:** NEVER open the hot-side heating medium into a standby shell-and-tube heat exchanger while its cold process side remains blocked in from pressure relief
- **WHEN:** When bringing an idle or standby reboiler online during plant operations to restore heat duty after fouling degrades the active unit
- **WHY:** Hot-side flow rapidly heats trapped cold-side liquid, causing hydraulic thermal expansion that completely fills the confined shell and violently ruptures the vessel within minutes.
- **PROOF:** USCSB case study "Blocked In (part 2)" on Williams Geismar: an operations supervisor opened hot water valves to a standby reboiler while its shell remained blocked from the relief valve; trapped liquid propane heated, expanded, and violently ruptured the shell in 3 minutes, killing 2 workers. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-131` — idle_process_vessel_isolation (`PRIMARY`)
- **DON'T:** DO NOT assume a standby process vessel isolated behind closed block valves for months is empty of flammable liquid before introducing heat
- **WHEN:** When returning an out-of-service heat exchanger or process vessel to service after prolonged standby isolation from a hydrocarbon unit
- **WHY:** During months offline, leaking block valves or a mistakenly opened valve silently accumulate liquid hydrocarbon inside the closed shell, creating an explosive thermal-expansion bomb once heated.
- **PROOF:** USCSB case study "Blocked In (part 2)" on Williams Geismar: during 16 months out of service behind closed block valves, liquid propane entered the standby reboiler shell through a leaking or mistakenly opened valve, fueling the fatal explosion when hot water was turned on. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-134` — process_hazard_analysis_safeguards (`PRIMARY`)
- **DON'T:** NEVER mark a PHA lock-open valve safeguard complete until every parallel operating and standby vessel has a verified locked-open relief path
- **WHEN:** When closing out Process Hazard Analysis (PHA) action items requiring locked-open manual valves on dual or standby reboilers
- **WHY:** Locking open only the currently operating unit while leaving the standby unit's valve unlocked and shut creates a false paper sign-off that leaves the standby vessel unvented during switchover.
- **PROOF:** USCSB case study "Blocked In (part 3)" on Williams Geismar: a 2006 PHA recommended locking open at least one manual valve on each propylene fractionator reboiler and was marked complete, yet only the operating reboiler valve was locked open while the standby reboiler remained blocked. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-136` — heat_exchanger_relief_sizing (`PRIMARY`)
- **DON'T:** NEVER omit the blocked-in cold-side with active hot-side heating scenario when evaluating heat exchanger overpressure protection requirements
- **WHEN:** When engineers conduct hazard analyses or size pressure-relief systems for shell-and-tube heat exchangers with isolation valves
- **WHY:** Ignoring thermal expansion of trapped cold-side liquid under active hot-side heating leaves exchangers without dedicated relief devices capable of preventing rapid hydraulic shell rupture.
- **PROOF:** USCSB investigator Grim in "Blocked In (part 2)" on Williams Geismar: CSB highlighted that engineers evaluating heat exchanger overpressure protection must explicitly analyze operating the hot side while the cold side is blocked in, which a dedicated relief valve would have mitigated. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-001` — aquatic_effluent_bioaccumulation (`ENCYC`)
- **DON'T:** NEVER discharge methylmercury-containing industrial wastewater into coastal bays, estuaries, or food-producing waters.
- **WHEN:** Operating chemical plants discharging organomercury effluent into marine bays or fisheries.
- **WHY:** Methylmercury bioaccumulates and biomagnifies through shellfish and fish into human and animal consumers, causing irreversible neurological damage (ataxia, peripheral vision loss, speech/hearing impairment, paralysis, coma, death) and congenital microcephaly and cerebral damage in infants.
- **PROOF:** Chisso Corporation released methylmercury in industrial wastewater into Minamata Bay (1932–1968), causing severe neurological Minamata disease in local seafood consumers (2,265 officially recognized victims by 2001, >10,000 compensated, $86M+ paid by 2004). ([source](https://en.wikipedia.org/wiki/Minamata_disease))

### `CHEM-005` — combustible_dusts (`ENCYC`)
- **DON'T:** NEVER allow fine powdered combustible solids to become suspended at high concentration in air or oxidizing gas inside an enclosed space.
- **WHEN:** Dispersed combustible powder concentrations above ignition thresholds inside mines, silos, grain elevators, or enclosed process rooms containing air or pure oxygen.
- **WHY:** High surface-area-to-volume suspension allows flame fronts to propagate nearly instantaneously throughout the enclosed oxidizing medium, converting solid fuel into an explosive overpressure wave.
- **PROOF:** Dust explosions in coal mines, grain elevators, and silos (and the operating principle of thermobaric weapons). ([source](https://en.wikipedia.org/wiki/Dust_explosion))

### `CHEM-006` — combustible_dusts (`ENCYC`)
- **DON'T:** NEVER allow settled combustible dust to accumulate on floors, basements, or structural surfaces beneath process silos and equipment.
- **WHEN:** Facilities handling powdered combustible materials (such as sugar refineries) with multi-level basements, silos, and poor dust housekeeping.
- **WHY:** Shock waves from an initial localized ignition dislodge settled dust layers into fresh airborne clouds, fueling cascading, plant-wide secondary dust explosions far larger than the primary blast.
- **PROOF:** 2008 Imperial Sugar refinery explosion (Port Wentworth, GA): a primary explosion in a basement beneath storage silos lofted large accumulations of poorly housekept sugar dust, triggering massive secondary explosions across the entire factory (14 killed, 36 injured). ([source](https://en.wikipedia.org/wiki/2008_Georgia_Imperial_Sugar_refinery_explosion))

### `CHEM-008` — confined_space_atmospheres (`ENCYC`)
- **DON'T:** NEVER enter an atmosphere purged with physiologically inert gases without O2 monitoring and supplied air, and DO NOT rely on suffocation/air-hunger sensations as a warning.
- **WHEN:** Spaces containing nitrogen, argon, helium, or xenon where oxygen concentration is diluted below breathable levels.
- **WHY:** Respiration continues normally and metabolic CO2 is still exhaled without restriction, preventing hypercapnic acidosis and suffocation alarm while inspired O2 dilution causes unconsciousness in one or two breaths.
- **PROOF:** U.S. Chemical Safety Board findings and >=80 US accidental nitrogen asphyxiation deaths (1992–2002) involving nitrogen, argon, helium, or xenon. ([source](https://en.wikipedia.org/wiki/Inert_gas_asphyxiation))

### `CHEM-011` — corrosive_toxic_reagents (`ENCYC`)
- **DON'T:** DO NOT wait for pain before initiating emergency decontamination and medical care after hydrofluoric acid (HF) skin contact.
- **WHEN:** Any skin contact, inhalation, or suspected exposure to hydrofluoric acid (typically 48–52% aqueous or anhydrous HF).
- **WHY:** Because dilute HF behaves as a weak acid (pKa ≈ 3.2), it does not trigger immediate nociceptive acid-burn pain, masking deep tissue penetration and systemic toxicity until lethal injury develops.
- **PROOF:** Hydrofluoric acid (HF) toxicology: despite being a weak acid in dilute solution (pKa ≈ 3.2), skin exposure produces initially painless burns while remaining lethal upon dermal contact, inhalation, or ingestion. ([source](https://en.wikipedia.org/wiki/Hydrofluoric_acid))

### `CHEM-012` — corrosive_toxic_reagents (`ENCYC`)
- **DON'T:** NEVER store, handle, or process hydrofluoric acid in glass, silica, or unresistant metal-oxide vessels.
- **WHEN:** Selecting containment, glassware, or process linings for aqueous or anhydrous HF solutions.
- **WHY:** HF chemically attacks and dissolves silica networks and protective metal-oxide surfaces, breaching standard laboratory glassware and corroded containment.
- **PROOF:** Hydrofluoric acid industrial/lab chemistry: HF breaks down silica and most metal oxides (used industrially to etch glass and silicon wafers). ([source](https://en.wikipedia.org/wiki/Hydrofluoric_acid))

### `CHEM-013` — dense_toxic_gas_dispersion (`ENCYC`)
- **DON'T:** NEVER allow personnel to occupy or shelter in trenches, pits, or low-lying unventilated depressions near a phosgene (COCl2) source.
- **WHEN:** During accidental release or thermal generation of phosgene gas near depressed terrain, pits, or trenches.
- **WHY:** Because phosgene is denser than ambient air, it settles and concentrates in low-lying spaces rather than dispersing upward, rapidly turning trenches and depressions into lethal gas traps.
- **PROOF:** During World War I, phosgene quickly filled enemy trenches because it is a heavy gas, causing 85,000 deaths. ([source](https://en.wikipedia.org/wiki/Phosgene))

### `CHEM-016` — energetic_materials_storage (`ENCYC`)
- **DON'T:** NEVER store multi-thousand-tonne inventories of ammonium nitrate long-term in general port warehouses without safety isolation from neighboring combustible storage.
- **WHEN:** Bulk ammonium nitrate storage (thousands of tonnes) held over multi-year periods adjacent to general warehouse operations.
- **WHY:** External warehouse fires transfer heat into unsegregated bulk ammonium nitrate, initiating mass thermal decomposition and transition to high-order detonation across the entire stockpile.
- **PROOF:** 2020 Beirut explosion: 2,750 tonnes of ammonium nitrate from MV Rhosus stored six years at the Port of Beirut without adequate safety measures detonated when a nearby warehouse fire reached it, releasing ~1.1 kilotons TNT equivalent (218+ deaths, 7,000 injuries, US$15 billion damage). ([source](https://en.wikipedia.org/wiki/2020_Beirut_explosion))

### `CHEM-017` — energetic_reagents (`ENCYC`)
- **DON'T:** DO NOT handle or accumulate organic peroxides (R–O–O–R′) or organic hydroperoxides (R–O–O–H) such as MEKP and benzoyl peroxide as inert polymerization additives.
- **WHEN:** During storage, mixing, or use as free-radical polymerization initiators for acrylic, unsaturated polyester, or vinyl ester resins.
- **WHY:** The weak O–O peroxide bond easily cleaves to generate reactive RO• free radicals (with an unpaired electron); the same radical-generation pathway that initiates resin polymerization drives runaway self-decomposition and explosive combustion.
- **PROOF:** Methyl ethyl ketone peroxide (MEKP) and benzoyl peroxide polymerization initiators exhibit explosive combustion driven by facile O–O bond cleavage into RO• free radicals. ([source](https://en.wikipedia.org/wiki/Organic_peroxides))

### `CHEM-018` — exothermic_batch_reactors (`ENCYC`)
- **DON'T:** NEVER operate an exothermic batch chemical reactor on a single-point-of-failure cooling system without independent backup cooling.
- **WHEN:** Exothermic batch syntheses (e.g., 9,500 L MCMT reactor scale) requiring active heat removal.
- **WHY:** Cooling failure removes the heat sink while exothermic reaction heat generation accelerates exponentially with temperature, driving the reactor irreversibly into thermal runaway.
- **PROOF:** 2007 T2 Laboratories explosion (Jacksonville, FL): a 2,500 US gal (9,500 L) batch reactor producing MCMT lost its sole cooling system (which lacked backup), triggering an unarrested thermal runaway and a 1,400 lb TNT-equivalent detonation (4 killed, 14 injured). ([source](https://en.wikipedia.org/wiki/T2_Laboratories_explosion_and_fire))

### `CHEM-019` — exothermic_batch_reactors (`ENCYC`)
- **DON'T:** DO NOT rely on a pressure-relief rupture disc alone to stop a thermal runaway when solvent decomposition temperatures can be reached.
- **WHEN:** Thermal runaways in batch reactors containing thermally decomposable solvents (e.g., diglyme) above rupture-disc setpoints (400 psi / 28 bar).
- **WHY:** Rupture-disc venting relieves initial pressure without removing enough heat or reactants to arrest runaway self-heating, allowing temperature to reach exothermic solvent decomposition and cause violent detonation.
- **PROOF:** 2007 T2 Laboratories CSB investigation: reactor pressure hit 400 psi (28 bar) and burst the rupture disc, venting high-pressure gas, yet temperatures kept climbing until the diglyme solvent reached decomposition and detonated the reactor. ([source](https://en.wikipedia.org/wiki/T2_Laboratories_explosion_and_fire))

### `CHEM-021` — firefighting_hazmat_response (`ENCYC`)
- **DON'T:** NEVER keep emergency responders in close firefighting proximity to an active fire at a bulk ammonium nitrate storage facility.
- **WHEN:** Active structure or storage fires involving bulk ammonium nitrate at fertilizer storage and distribution facilities.
- **WHY:** Fire heating can drive bulk ammonium nitrate from burning/confinement into sudden high-order detonation without warning during active firefighting operations.
- **PROOF:** 2013 West Fertilizer Company explosion (West, Texas): bulk ammonium nitrate detonated while emergency personnel were responding to a facility fire, killing 15 people, injuring over 160, and damaging or destroying over 150 buildings. ([source](https://en.wikipedia.org/wiki/West_Fertilizer_Company_explosion))

### `CHEM-022` — fuel_storage_vapor_clouds (`ENCYC`)
- **DON'T:** NEVER rely solely on primary storage tank integrity at bulk petrol terminals without secondary leak containment and vapor-cloud mitigation.
- **WHEN:** Bulk volatile hydrocarbon storage facilities (hundreds of thousands of cubic meters of petrol).
- **WHY:** Uncontained liquid petrol leaks evaporate rapidly into dense, flammable vapor clouds that find an ignition source and detonate across tank bunds, cascading across adjacent storage tanks.
- **PROOF:** 2005 Buncefield fire at Hertfordshire Oil Storage Terminal (270,000 m3 capacity): leaking petrol from Tank 912 evaporated into an unconfined vapor cloud whose fuel-air explosion measured 2.4 on the Richter scale and overwhelmed 20 large storage tanks. ([source](https://en.wikipedia.org/wiki/Buncefield_fire))

### `CHEM-025` — hazardous_waste_containment (`ENCYC`)
- **DON'T:** NEVER dump persistent industrial chemical byproducts (dye, perfume, rubber, and synthetic resin solvents) into an uncontained abandoned excavation trench.
- **WHEN:** Bulk chemical waste disposal at multi-thousand-tonne scale (e.g., 19,800 metric tonnes) in legacy municipal or civil excavations.
- **WHY:** Persistent chemical byproducts remain hazardous subsurface for decades, contaminating the site and exposing surrounding residents to chronic toxicity.
- **PROOF:** Hooker Chemical Company dumped 19,800 metric tonnes of dye, perfume, and rubber/resin solvent byproducts into the abandoned 1.6 km, 12 m deep Love Canal trench in the 1940s, causing decades of toxic exposure and a 21-year Superfund cleanup ending in 2004. ([source](https://en.wikipedia.org/wiki/Love_Canal))

### `CHEM-026` — hypergolic_propellants (`ENCYC`)
- **DON'T:** NEVER allow unintended mixing or seal-leak contact between hypergolic propellant pairs during room-temperature storage or handling.
- **WHEN:** Room-temperature storage, fueling, or multi-restart propulsion systems using dinitrogen tetroxide and hydrazine derivatives.
- **WHY:** Because hypergolic pairs require zero external ignition energy, any valve leak or cross-contamination triggers immediate spontaneous combustion coupled with toxic, corrosive chemical release.
- **PROOF:** Hypergolic rocket propellants (dinitrogen tetroxide oxidizer + hydrazine-family fuels): ignite spontaneously upon contact without an external ignition system while posing severe toxicity and corrosiveness hazards. ([source](https://en.wikipedia.org/wiki/Hypergolic_propellant))

### `CHEM-028` — lab_ppe_toxicology (`ENCYC`)
- **DON'T:** NEVER handle dimethylmercury (Hg(CH3)2) relying on standard laboratory protective gloves as a dermal barrier.
- **WHEN:** Any laboratory transfer or manipulation of liquid dimethylmercury (Hg(CH3)2), even at single-drop volumes.
- **WHY:** Dimethylmercury rapidly permeates inadequate glove polymers on contact, delivering a lethal dose of organic mercury transdermally from just one or two drops.
- **PROOF:** Death of Dartmouth chemistry professor Karen Wetterhahn (1997): one or two drops of dimethylmercury absorbed through the protective gloves in use proved fatal within less than a year. ([source](https://en.wikipedia.org/wiki/Karen_Wetterhahn))

### `CHEM-031` — maritime_collision_ignition (`ENCYC`)
- **DON'T:** NEVER assume a low-speed (~1 knot) vessel collision involving deck-stowed volatile drums cannot trigger ignition.
- **WHEN:** During low-speed (~1 knot / 1.9 km/h) harbour manoeuvring of vessels carrying flammable liquid barrels on deck.
- **WHY:** Even minimal-speed steel hull contact fractures deck barrels and strikes metal-on-metal sparks sufficient to ignite escaping hydrocarbon vapours into an unstoppable fire.
- **PROOF:** SS Mont-Blanc collided with unladen SS Imo at roughly 1 knot (1.2 mph / 1.9 km/h) in Halifax Harbour on December 6, 1917; the impact ruptured deck benzol barrels and collision sparks ignited the vapours, leading to the 9:04:35 am detonation. ([source](https://en.wikipedia.org/wiki/Halifax_Explosion))

### `CHEM-032` — maritime_hazmat_stowage (`ENCYC`)
- **DON'T:** NEVER stow volatile flammable liquids such as benzol on deck aboard a vessel carrying bulk high explosives.
- **WHEN:** Loading or transiting high-explosive cargo vessels through congested ports or harbour approaches.
- **WHY:** Exposed deck barrels rupture upon hull impact, releasing volatile flammable vapours that feed an uncontrollable topside fire and cook off the high-explosive cargo hold into a multi-kiloton detonation and harbour tsunami.
- **PROOF:** December 6, 1917 Halifax Explosion: collision damaged benzol barrels stored on the deck of SS Mont-Blanc, leaking vapours that ignited into an uncontrollable fire and detonated her high-explosive cargo ~20 minutes later (~2.9 kt TNT, obliterating structures within 800 m, killing >=1,782 and injuring ~9,000). ([source](https://en.wikipedia.org/wiki/Halifax_Explosion))

### `CHEM-035` — organochlorine_thermal_decomposition (`ENCYC`)
- **DON'T:** NEVER heat or combust organochlorine compounds (such as chloroform) in unventilated workspaces.
- **WHEN:** During thermal breakdown or combustion of chlorinated hydrocarbons like chloroform.
- **WHY:** Thermal degradation and combustion convert organochlorines into colorless phosgene (COCl2), an extremely poisonous pulmonary irritant capable of causing fatal lung injury.
- **PROOF:** Phosgene (COCl2) is generated from the breakdown and combustion of organochlorine compounds such as chloroform; as a potent pulmonary irritant it caused 85,000 deaths in World War I. ([source](https://en.wikipedia.org/wiki/Phosgene))

### `CHEM-036` — oxidizing_etch_compatibility (`ENCYC`)
- **DON'T:** NEVER expose bulk organic matter, ordinary fabric, or unprotected skin to piranha solution (H2SO4 + H2O2).
- **WHEN:** Preparing, handling, or cleaning inorganic substrates (e.g., silicon wafers) with piranha etch.
- **WHY:** As a strong oxidizing agent that also hydroxylates surfaces (adding –OH groups), piranha solution drives vigorous reactions that rapidly decompose and consume organic matter, destroying ordinary clothing and inflicting severe tissue burns on contact.
- **PROOF:** Piranha solution (sulfuric acid H2SO4 + hydrogen peroxide H2O2) rapidly decomposes and consumes organic materials via vigorous reactions, easily dissolving fabric and skin to cause severe chemical burns. ([source](https://en.wikipedia.org/wiki/Piranha_solution))

### `CHEM-039` — pressurized_vessels (`ENCYC`)
- **DON'T:** NEVER allow a pressurized vessel holding a liquid heated above its atmospheric boiling point to suffer structural rupture or sudden depressurization.
- **WHEN:** Any pressurized vessel whose liquid contents exceed their normal atmospheric-pressure boiling temperature.
- **WHY:** Compromising vessel integrity causes instantaneous pressure loss, dropping the liquid's boiling point below its current temperature and triggering explosive flash-boiling into a rapidly expanding vapor pressure wave.
- **PROOF:** Boiling liquid expanding vapor explosion (BLEVE) physics: pressurized containment raises the liquid's boiling point, keeping it liquid until vessel integrity fails. ([source](https://en.wikipedia.org/wiki/Boiling_liquid_expanding_vapor_explosion))

### `CHEM-040` — pressurized_vessels (`ENCYC`)
- **DON'T:** DO NOT assume non-flammable pressurized liquids or absence of an ignition source prevents a BLEVE blast.
- **WHEN:** Assessing explosion hazards for superheated pressurized vessels containing non-flammable liquids or operating in ignition-free zones.
- **WHY:** Mechanical energy is released by rapid liquid-to-vapor phase expansion when containment fails, producing a destructive blast even without combustion.
- **PROOF:** BLEVE physical mechanism: explosive boiling is driven purely by pressure-drop phase change; flammable vapors such as hydrocarbons or alcohols merely add a secondary fireball upon ignition. ([source](https://en.wikipedia.org/wiki/Boiling_liquid_expanding_vapor_explosion))

### `CHEM-045` — process_safety_management (`ENCYC`)
- **DON'T:** NEVER approve or install hasty equipment or piping modifications in a hazardous chemical plant without on-site senior mechanical-engineering review and failure-consequence analysis.
- **WHEN:** Temporary or expedited mechanical modifications on plants handling large hazardous material inventories.
- **WHY:** Chemical engineering qualifications alone miss structural, stress, and mechanical-joint failure modes, allowing unassessed mechanical weaknesses to rupture containment at operating conditions.
- **PROOF:** 1974 Flixborough disaster: plant management composed almost entirely of chemical engineers approved a hasty equipment modification without an on-site senior mechanical engineer, overlooking mechanical flaws and killing 28 of 72 personnel on site. ([source](https://en.wikipedia.org/wiki/Flixborough_disaster))

### `CHEM-048` — pyrophoric_reagent_handling (`ENCYC`)
- **DON'T:** NEVER transfer pyrophoric reagents such as tert-butyllithium between sealed containers using a plastic syringe.
- **WHEN:** During bench-scale syringe transfer of air-reactive pyrophoric organolithium liquids between sealed containers.
- **WHY:** If a plastic syringe comes apart during manipulation, the pyrophoric liquid spills directly into ambient air and ignites instantaneously on contact, enveloping the operator in fire.
- **PROOF:** December 29, 2008 fatal accident in Patrick Harran's UCLA lab, where a plastic syringe transferring tert-butyllithium came apart, spilling the chemical and igniting a fatal fire that killed research assistant Sheharbano 'Sheri' Sangji. ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-049` — pyrophoric_reagent_handling (`ENCYC`)
- **DON'T:** NEVER manipulate pyrophoric chemicals while wearing exposed street clothing without a protective lab coat.
- **WHEN:** Whenever handling pyrophoric reagents (e.g., tert-butyllithium) at the bench where spill ignition is possible.
- **WHY:** Without a protective lab coat barrier, ignited reagent contacts everyday clothing directly, setting garments ablaze against the skin and producing lethal thermal burns.
- **PROOF:** Sheri Sangji was not wearing a protective lab coat during the December 29, 2008 tert-butyllithium fire at UCLA; her clothing caught fire, causing severe burns that killed her 18 days later. ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-050` — pyrophoric_reagents (`ENCYC`)
- **DON'T:** NEVER expose pyrophoric materials to ambient air, humid air, or water, and DO NOT blanket all pyrophoric reagents with nitrogen without verifying compatibility.
- **WHEN:** Handling gases <=54 °C or liquids/solids exposed to air or moisture for up to 5 minutes, or selecting inert glovebox/Schlenk atmospheres.
- **WHY:** Atmospheric oxygen, water, or humidity triggers immediate spontaneous ignition, and incompatible pyrophorics react even under nitrogen purge, requiring argon inerting.
- **PROOF:** Pyrophoricity hazard profile (organolithiums, triethylborane, actinides): spontaneous ignition occurs in air <=54 °C (gases) or within 5 minutes (liquids/solids), and pyrophorics are often water-reactive; argon is generally safe while nitrogen has exceptions. ([source](https://en.wikipedia.org/wiki/Pyrophoricity))

### `CHEM-051` — pyrophoric_reagents (`ENCYC`)
- **DON'T:** DO NOT rely on Class D metal fire extinguishers to suppress fires involving general pyrophoric chemicals.
- **WHEN:** Fire-response planning or suppression for non-metal pyrophoric compounds such as organolithiums or triethylborane.
- **WHY:** Class D agents are engineered for metal fires and fail to safely extinguish general air- and water-reactive pyrophoric compounds.
- **PROOF:** Fire-suppression classification: Class D extinguishers are designated for combustible metal fires, not pyrophoric materials in general. ([source](https://en.wikipedia.org/wiki/Pyrophoricity))

### `CHEM-055` — refinery_ignition_control (`ENCYC`)
- **DON'T:** NEVER permit running internal-combustion vehicles near hydrocarbon process units or atmospheric blowdown stacks.
- **WHEN:** During unit operations or turnarounds where heavier-than-air hydrocarbon vapors from relief or blowdown events can drift at ground level.
- **WHY:** A running vehicle engine provides a ground-level ignition source that violently detonates drifting hydrocarbon vapor clouds from process or blowdown releases.
- **PROOF:** BP Texas City refinery explosion (March 23, 2005): the raffinate vapor cloud from the blowdown stack overflow was ignited—probably by a running vehicle engine—killing 15 workers and injuring 180. ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-058` — refinery_relief_and_blowdown (`ENCYC`)
- **DON'T:** NEVER allow a hydrocarbon splitter column vented to an atmospheric blowdown stack to overfill past its relief-valve margin.
- **WHEN:** Operating a raffinate splitter column whose pressure-relief valves discharge into an atmospheric blowdown stack.
- **WHY:** Overfilling the column forces automatic relief valves open with excess liquid inventory, flooding the blowdown stack until liquid raffinate overflows from the top and vaporizes into an unconfined explosive hydrocarbon cloud.
- **PROOF:** BP Texas City refinery explosion (2005): overfilling a raffinate splitter column caused relief valves to open automatically, overflowing raffinate liquids from the top of a blowdown stack into an explosive vapor cloud ($200M property loss; world's costliest refinery accident). ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-059` — refinery_siting_and_turnaround (`ENCYC`)
- **DON'T:** NEVER site temporary contractor trailers or occupied support buildings adjacent to active hydrocarbon processing units during plant turnarounds.
- **WHEN:** During refinery turnaround or maintenance activities near live isomerization or hydrocarbon process units.
- **WHY:** Temporary buildings lack blast protection and place concentrated numbers of turnaround workers directly inside the fatal blast and fireball zone if a hydrocarbon vapor cloud ignites.
- **PROOF:** March 23, 2005 BP Texas City refinery isomerization unit explosion: all 15 fatalities were contractors working out of temporary buildings located close to the unit to support turnaround activities (plus 180 injuries and $2.1B in settlements). ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-061` — sediment_mercury_biotransformation (`ENCYC`)
- **DON'T:** NEVER discharge inorganic mercury salts (such as mercury sulfate) into aquatic environments on the assumption they remain biologically non-methylated.
- **WHEN:** Releasing mercury-salt industrial wastewater over aquatic sediments hosting bacterial populations.
- **WHY:** Sediment bacteria metabolize inorganic mercury sulfate into neurotoxic methylmercury, initiating the same aquatic food-chain bioaccumulation and biomagnification pathway as direct methylmercury release.
- **PROOF:** Minamata disease investigations found that mercury sulfate in Chisso Corporation's wastewater was metabolized to methylmercury by bacteria in Minamata Bay sediment, feeding into shellfish and fish biomagnification. ([source](https://en.wikipedia.org/wiki/Minamata_disease))

## Tier A — Empirical Failure Modes & Postmortems (32)

### `CHEM-071` — hra_skos_ontology_omission (`PRIMARY`)
- **DON'T:** NEVER rely on a standard SKOS export alone to represent negative coverage or unmapped PIFs in an HRA crosswalk
- **WHEN:** When exporting an IDHEAS-G or multi-framework HRA PIF ontology to SKOS without a companion full-contract RDF sidecar
- **WHY:** Standard SKOS mapping expressions retain all 90 positive PIF alignments while silently omitting explicit no-counterpart assertions (6 omitted) and coverage-gap records (7 omitted), causing consumers to misread unrepresented framework gaps as absent data unless recovered via the 600-triple RDF sidecar.
- **PROOF:** ehs-human-factors-ontology README.md translation audit finding: standard SKOS export retains 90 PIF mapping expressions but omits 6 explicit no-counterpart assertions and 7 coverage-gap records, requiring a 600-triple RDF sidecar. ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/README.md))

### `CHEM-072` — hra_cream_organization_collapse (`PRIMARY`)
- **DON'T:** NEVER invert CREAM AdequacyOfOrganisation into a single IDHEAS-G HumanContext factor during incident coding crosswalks
- **WHEN:** When translating CREAM Common Performance Conditions (hollnagel1998) back to IDHEAS-G HumanContext PIFs in chemical or industrial HRA
- **WHY:** Three distinct IDHEAS-G factors—ehs:Staffing (broader), ehs:WorkProcesses (broader), and ehs:TeamAndOrganizationFactors (close)—all map onto the single external factor xw:cream-AdequacyOfOrganisation, so an unguarded reverse crosswalk conflates staffing deficits, broken work processes, and team/organization failures.
- **PROOF:** ehs-human-factors-ontology crosswalk/crosswalk.csv Rows 5 (ehs:Staffing, broader), 9 (ehs:TeamAndOrganizationFactors, close), and 23 (ehs:WorkProcesses, broader) all mapping to xw:cream-AdequacyOfOrganisation (source_refs: hollnagel1998). ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/crosswalk/crosswalk.csv))

### `CHEM-073` — hra_noise_communication_partial_match (`PRIMARY`)
- **DON'T:** NEVER treat IDHEAS-G NoiseAndCommunicationPathways and CREAM CrewCollaborationQuality as symmetric or equivalent PIFs
- **WHEN:** When crosswalking operational-context acoustic/communication hazards between IDHEAS-G and CREAM (hollnagel1998)
- **WHY:** ehs:NoiseAndCommunicationPathways maps to xw:cream-CrewCollaborationQuality only as a partial match because only the communication-pathway half of the IDHEAS-G factor overlaps, so treating the crosswalk as complete silently drops physical workplace noise hazards from CREAM-based assessments.
- **PROOF:** ehs-human-factors-ontology crosswalk/crosswalk.csv Row 28: ehs:NoiseAndCommunicationPathways mapped to xw:cream-CrewCollaborationQuality with match_strength 'partial' and note 'Only the communication-pathway half of the local factor overlaps.' ([source](https://github.com/priyatham9/ehs-human-factors-ontology/blob/main/crosswalk/crosswalk.csv))

### `CHEM-074` — sulfuric_acid_dilution_stratification (`PRIMARY`)
- **DON'T:** NEVER pour water into concentrated sulfuric acid (~1.8 g/mL) during dilution; always add the acid slowly to bulk water instead.
- **WHEN:** When diluting dense commercial concentrated sulfuric acid (~1.8 g/mL) with water in an open or glass vessel.
- **WHY:** Because concentrated H2SO4 is ~1.8 g/mL, water added on top fails to mix and forms a floating dilute-acid boundary layer; intense heat released by H+ hydration (not endothermic dissociation) superheats and boils this thin aqueous layer, violently spraying hot acid outward, whereas acid poured into water sinks and dissipates heat into the bulk.
- **PROOF:** Thermochemical dilution analysis of commercial ~1.8 g/mL H2SO4 stratification and H+ ion hydration enthalpy causing localized surface boiling and acid spray. ([source](https://chemistry.stackexchange.com/questions/893/why-add-water-first-then-acid))

### `CHEM-075` — peroxide_oxidizer_water_suppression (`PRIMARY`)
- **DON'T:** NEVER use water-based fire suppression on tert-butyl-hydroperoxide (NFPA 4-4-4 oxidizer) fires; use foam or CO2 extinguishers instead.
- **WHEN:** During fire suppression or spill response involving tert-butyl-hydroperoxide or similarly rated NFPA 4-4-4 marginally water-soluble organic oxidizers.
- **WHY:** Tert-butyl-hydroperoxide is only marginally soluble in water and floats on top of it, so applying water spreads the burning liquid across the surface without extinguishing it, rendering water-based suppression ineffective compared to smothering foam or CO2.
- **PROOF:** Government MSDS analysis of tert-butyl-hydroperoxide (NFPA 4-4-4, strong oxidizer) documenting marginal water solubility and surface floating behavior. ([source](https://chemistry.stackexchange.com/questions/4135/is-there-any-substance-thats-a-4-4-4-on-the-nfpa-diamond))

### `CHEM-076` — chloroform_nitrile_glove_dissolution (`PRIMARY`)
- **DON'T:** NEVER rely on standard nitrile (NBR) gloves as a protective barrier when handling chloroform.
- **WHEN:** Whenever handling neat or concentrated chloroform (CHCl3) during transfers, extractions, or spill cleanup.
- **WHY:** Chloroform rapidly permeates nitrile rubber (poly(butadiene/acrylonitrile)), intercalates between polymer chains, and thermodynamically solvates the network (up to 18% polymer mass solubility), causing rapid swelling and complete loss of mechanical barrier integrity as chains separate.
- **PROOF:** Polymer solubility data for poly(butadiene/acrylonitrile) showing up to 18% mass solubility and rapid permeation in chloroform. ([source](https://chemistry.stackexchange.com/questions/54/how-does-chloroform-degrade-nitrile-gloves))

### `CHEM-078` — nfpa_oxidizer_flammability_misreading (`PRIMARY`)
- **DON'T:** NEVER interpret an NFPA 704 red flammability rating of 0 on a strong oxidizer as indicating low fire hazard.
- **WHEN:** When assessing fire and ignition risks from NFPA 704 diamonds for hypergolic or powerful oxidizers such as ClF3, F2, or perchloric acid.
- **WHY:** The NFPA red flammability diamond exclusively scores flash point as a fuel forming an ignitable mixture with air; powerful oxidizers cannot burn in air so they score 0 despite violently igniting other materials on contact, requiring inspection of the yellow reactivity and white special-hazard diamonds instead.
- **PROOF:** NFPA 704 Fire Diamond and MSDS evaluation of chlorine trifluoride (ClF3, Flammability 0 / Reactivity 3), fluorine, and perchloric acid. ([source](https://chemistry.stackexchange.com/questions/698/flammability-nfpa-how-is-it-defined))

### `CHEM-079` — clf3_water_sand_extinguishing_failure (`PRIMARY`)
- **DON'T:** NEVER attempt to extinguish a chlorine trifluoride (ClF3) fire with water or sand.
- **WHEN:** During fire response to spills or ignitions involving chlorine trifluoride (ClF3).
- **WHY:** ClF3 reacts exothermically with water to generate steam clouds laced with HCl, HF, chlorates, and fluorides; it also sets sand on fire and, because ClF3 vapor/liquid is denser than air, pools underneath sand and continues oxidizing fuels without needing atmospheric oxygen.
- **PROOF:** Dr. Derek Lowe's 'Sand Won't Save You This Time' analysis and ClF3 MSDS reactivity/density behavior. ([source](https://chemistry.stackexchange.com/questions/698/flammability-nfpa-how-is-it-defined))

### `CHEM-080` — volatile_acid_plastic_permeation (`PRIMARY`)
- **DON'T:** NEVER store concentrated volatile acids long-term in plastic bottles or inside cabinets containing metal hardware or electronics.
- **WHEN:** When storing volatile concentrated mineral or organic acids (especially 32% HCl, HNO3, or glacial acetic acid) over weeks or months.
- **WHY:** Even thick plastic bottles allow acid vapor diffusion and undergo mechanical neck/cap deformation that breaks seal impermeability over time, releasing corrosive acid vapors (detectable as white NH4Cl crust with ammonia) that rapidly rot surrounding metal parts and electronics; use glass bottles with PTFE-ringed safety caps.
- **PROOF:** Workshop corrosion failure of an IKEA cabinet's metal hardware storing 32% HCl, 30% H2SO4, 85% H3PO4, 10% HNO3, and 98% CH3COOH in sealed plastic bottles. ([source](https://chemistry.stackexchange.com/questions/83845/how-to-properly-store-acids-at-home))

### `CHEM-081` — skin_acid_burn_neutralization_exotherm (`PRIMARY`)
- **DON'T:** NEVER apply a base such as sodium bicarbonate to neutralize a concentrated acid spill on human skin.
- **WHEN:** Immediately following skin or eye exposure to concentrated mineral acids in a lab or industrial setting.
- **WHY:** Direct acid-base neutralization on tissue releases large amounts of exothermic reaction heat, compounding chemical corrosion with severe thermal burns; immediate high-flow flushing with 15-20 °C running water for 10-20 minutes is required to wash away acid and dissipate heat faster than tissue damage occurs.
- **PROOF:** R. Rossi, 'Erste hilfe bei akuten Notfällen - Begleitheft zu Jander - Blasius' (2005, p. 11f) and concentrated sulfuric acid beaker-failure emergency shower case. ([source](https://chemistry.stackexchange.com/questions/35016/acid-accident-treatment))

### `CHEM-082` — dioxygen_difluoride_thermal_runaway (`PRIMARY`)
- **DON'T:** NEVER warm dioxygen difluoride (O2F2 / FOOF) toward room temperature or let it contact standard inorganic or fireproof materials such as sand, concrete, brick, iron, copper, asbestos, or fiberglass.
- **WHEN:** During synthesis, cryogenic containment (even at -160 °C), or handling of dioxygen difluoride (O2F2).
- **WHY:** O2F2 locks high formation energy (700 °C synthesis) into unstable bonds so it decomposes exothermically even in isolation at -160 °C into OF2 and O2, driving thermal runaway and guaranteed explosion near room temperature, while explosively oxidizing classically non-combustible containment materials (sand, concrete, metals, asbestos, fiberglass) on contact.
- **PROOF:** Dr. Derek Lowe's 'Things I Won't Work With' characterization of dioxygen difluoride (O2F2) synthesis energy (700 °C) and -160 °C decomposition into OF2 and O2. ([source](https://chemistry.stackexchange.com/questions/4624/please-explain-why-dioxygen-difluoride-is-so-dangerous))

### `CHEM-084` — lab_coat_laundry_cross_contamination (`PRIMARY`)
- **DON'T:** NEVER wash a chemical-contaminated lab coat in a standard or home washing machine, especially alongside personal everyday clothing.
- **WHEN:** When a lab coat has accumulated chemical stains, organic polymers, or insoluble inorganic compounds (such as Cr2O3) during lab work.
- **WHY:** Insoluble inorganic residues (e.g., chromium compounds) and absorbed organic polymers resist normal detergent washing, persist inside the washing machine, and cross-contaminate everyday personal garments (shirts, underwear) in subsequent cycles, turning disposable PPE into a chronic dermal exposure vector instead of disposing of it as chemical waste.
- **PROOF:** Academic lab safety rule prohibiting machine-washing lab coats contaminated with organic polymers and insoluble inorganic pigments such as Cr2O3. ([source](https://chemistry.stackexchange.com/questions/10419/how-can-i-clean-my-lab-coat))

### `CHEM-085` — elemental_sodium_storage_and_quenching (`PRIMARY`)
- **DON'T:** NEVER allow elemental sodium storage mineral oil to leak dry, expose sodium to water before complete alcohol dissolution, or quench large batches rapidly or unsupervised.
- **WHEN:** When storing aging elemental sodium containers or neutralizing residual sodium metal without dedicated experienced supervision and Class D fire gear.
- **WHY:** Depleted mineral oil exposes reactive sodium to ambient moisture and air; direct water contact or overly fast alcohol quenching triggers violent exothermic hydrogen evolution and ignition (requiring dry sand or a Class D extinguisher, never water), so sodium must stay submerged in mineral oil and be quenched only as small pieces in inert solvent (n-hexane) via slow addition of isopropyl alcohol (slower than ethanol) before any water check.
- **PROOF:** School chemical-closet incident with oil-depleted sodium containers and standard n-hexane/isopropanol small-batch quenching protocol requiring dry sand and Class D extinguishers. ([source](https://chemistry.stackexchange.com/questions/1000/how-to-properly-dispose-of-sodium-or-store-it-properly))

### `CHEM-086` — alkali_metal_quenching_disposal (`PRIMARY`)
- **DON'T:** DO NOT dispose of metallic potassium or sodium by throwing a sealed vial into municipal garbage or reacting the metal directly in water; quench small residues completely in propan-2-ol first.
- **WHEN:** When disposing of unused gram-scale metallic potassium (e.g., ~2 g of 99.5% K) or sodium remaining at the end of a laboratory experiment.
- **WHY:** Direct water contact causes combustion and generates caustic, hazardous potassium hydroxide (KOH), while discarding a sealed glass vial in regular trash risks breakage at a garbage facility followed by uncontrolled reaction with rainwater. Quenching in ~100 cm3 of propan-2-ol dissolves the alkali metal via controlled fizzing (H2 gas evolution) into an alkaline solution suitable for sink flushing with plenty of water only after bubbling ceases.
- **PROOF:** Chemistry StackExchange Q&A "How to dispose of pure potassium" (+15 top answer citing RSC suggested lab protocol using ~100 cm3 propan-2-ol for unused potassium/sodium) ([source](https://chemistry.stackexchange.com/questions/34149/how-to-dispose-of-pure-potassium))

### `CHEM-091` — msds_static_hazard_verification (`PRIMARY`)
- **DON'T:** NEVER assume a supplier Material Safety Data Sheet (MSDS) provides complete static-accumulation warnings, conductivity data, or tank-headspace ignition precautions.
- **WHEN:** When writing operating procedures, grounding specs, or inerting requirements for bulk nonconductive flammable liquids.
- **WHY:** Most chemical MSDSs omit electrical conductivity values, tank-headspace flammability warnings, and precautions beyond basic bonding and grounding, leaving crews unaware of internal spark ignition hazards.
- **PROOF:** USCSB audit of 62 MSDSs for widely used nonconductive liquids (Wark and McClure) following the Barton Solvents explosion, finding only 3 listed conductivity test data and only 1 warned of ignitable tank vapor-air mixtures. ([source](https://www.youtube.com/watch?v=tVZzdtnZaJk))

### `CHEM-101` — process_startup_shift_handover_fatigue (`PRIMARY`)
- **DON'T:** DO NOT resume a complex process unit startup with vague one-line logbooks, missed shift briefings, operators on 30 straight 12-hour shifts, or no qualified supervisor on site.
- **WHEN:** During multi-shift startup of a hazardous hydrocarbon unit when liquid inventory and valve routing carry across shifts.
- **WHY:** Cryptic logbooks and skipped handovers leave conflicting routing instructions that keep outlet level-control valves shut for hours while feed pumps and furnace burners run, and an exhausted, unsupervised operator cannot catch the mounting overfill in time.
- **PROOF:** USCSB investigation of the BP Texas City Refinery explosion (March 23, 2005), documenting a 1-line log entry, a late dayshift supervisor leaving early without replacement, an operator on his 30th consecutive 12-hour shift, and a closed level-control valve during burner firing. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-110` — startup_exclusion_zone_management (`PRIMARY`)
- **DON'T:** DO NOT execute a hazardous process unit startup without notifying and clearing non-essential maintenance contractors from adjacent site trailers.
- **WHEN:** Starting up a high-hazard refining or chemical unit while unrelated maintenance contractors occupy nearby trailers or return from off-unit breaks.
- **WHY:** Contractors outside the operations loop have no visibility into startup upsets and enter blast-zone trailers right as overfill or relief events escalate, eliminating any chance of preemptive evacuation.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery ISOM Unit explosion): maintenance contractors not involved in ISOM operations returned from a safety lunch to a trailer next to the blow-down drum, completely unaware of the startup and looming danger. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-112` — process_safety_budget_governance (`PRIMARY`)
- **DON'T:** NEVER mandate across-the-board fixed-cost cuts (such as a 25 percent reduction) across refineries without assessing process-safety impacts.
- **WHEN:** Executing post-merger cost reductions or corporate operating-expense targets across major-hazard refining or chemical plants.
- **WHY:** Unassessed across-the-board cuts strip staffing, operator training, and mechanical integrity simultaneously, leaving critical safety barriers degraded and high-energy units vulnerable to catastrophic accidents.
- **PROOF:** USCSB / Holmstrom (Anatomy of a Disaster, BP Texas City Refinery): after acquiring Amoco, BP ordered a 25 percent fixed-cost cut across all refineries without assessing process safety, degrading staffing, training, and mechanical integrity. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-113` — mechanical_integrity_maintenance_funding (`PRIMARY`)
- **DON'T:** DO NOT cap refinery maintenance spending with a fixed "checkbook mentality" or cut reliability improvements when hydrocarbon releases recur.
- **WHEN:** Managing aging process infrastructure that already exhibits declining asset condition or recurring loss-of-containment incidents.
- **WHY:** Limiting repairs strictly to cash on hand forces teams to cancel reliability improvements, accelerating physical asset decay and driving repeated hydrocarbon leaks (80+ in two years) until a major release ignites.
- **PROOF:** USCSB (Anatomy of a Disaster, BP Texas City Refinery): 2002-2003 internal BP studies and audits linked >80 hydrocarbon releases in two years and "poor" infrastructure to a decade of reduced maintenance spend and a "checkbook mentality." ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-114` — process_safety_audit_remediation (`PRIMARY`)
- **DON'T:** NEVER tolerate widespread HSE rule non-compliance or leave board-level audit warnings of infrastructure decline unaddressed across sites.
- **WHEN:** Internal corporate audits or executive studies report systemic safety-management failures, weak leadership competence, and recurring major incidents.
- **WHY:** Normalizing non-compliance with basic HSE rules and failing to act on urgent executive warnings leaves known mechanical and procedural failure pathways open, leading directly to repeat fires and fatal explosions.
- **PROOF:** USCSB / Holmstrom (Anatomy of a Disaster, BP Texas City Refinery): March 2004 London audits across 35 business units flagged widespread HSE non-compliance and weak safety leadership, yet 3 major accidents occurred in 2004 before the 2005 explosion. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-118` — drum_chemical_compatibility_staging (`PRIMARY`)
- **DON'T:** NEVER leave leftover drums of strong pH-adjustment caustics (such as 10% potassium hydroxide) staged in the same production bay alongside visually identical drums of reactive polymers.
- **WHEN:** When manually charging batch tanks across shift changes using drummed raw materials and ad-hoc QC pH correction reagents.
- **WHY:** When multiple nearly identical drums of incompatible reagents sit together in the batch area, a subsequent-shift operator following a batch ticket can misidentify a drum and pump an incompatible chemical into the reactor, triggering rapid flammable hydrogen gas evolution.
- **PROOF:** USCSB ("Incompatible Chemicals: Explosion at AB Specialty Silicones"): 2–3 leftover drums of 10% potassium hydroxide sat alongside 8 nearly identical drums of Andisil XL-10 polymer across shift change; a second-shift operator misidentified a drum, generating hydrogen gas that exploded, killing 4 workers. ([source](https://www.youtube.com/watch?v=8j8EprZP4IE))

### `CHEM-119` — reactive_chemistry_hazard_management (`PRIMARY`)
- **DON'T:** NEVER treat the absence of mandatory process-safety regulations for a reactive mixture as proof that standard batch controls are sufficient to prevent runaway or gas-generating reactions.
- **WHEN:** When designing or operating manual batch blending processes involving polymers, caustics, or other chemicals outside standard PSM regulatory thresholds.
- **WHY:** Reactive chemical hazards are harder to anticipate than simple flammability or toxicity; without formal reactivity screening and engineered drum-verification controls, inadvertent mixing produces sudden flammable gas or exotherms that destroy entire production bays.
- **PROOF:** USCSB ("Incompatible Chemicals: Explosion at AB Specialty Silicones"): CSB noted that companies are often not legally required to implement basic reactive-hazard management systems, leaving AB Specialty unprotected against an inadvertent XL-10 and KOH mix that killed 4 workers. ([source](https://www.youtube.com/watch?v=8j8EprZP4IE))

### `CHEM-121` — toll_manufacturing_tech_transfer (`PRIMARY`)
- **DON'T:** NEVER transfer a hazardous chemical process to a toll manufacturer without auditing archival internal test reports and including all known low-temperature decomposition data in the technology package.
- **WHEN:** When contracting a third-party toller to run batch chemical processing, dehydration, or drying operations on your company's feedstock.
- **WHY:** If the client omits legacy internal studies documenting low-temperature instability and provides only an inaccurate SDS, the toller assumes its jacket temperatures are safely below decomposition onset and unknowingly drives the batch into runaway.
- **PROOF:** USCSB ("Outsourcing Responsibility: Explosion at Optima Belle"): Clearon possessed 1970s–1980s predecessor reports showing CDB56 decomposed far below its 240–250°C SDS value, yet omitted those reports from the technology package sent to Optima Belle. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-127` — chemical_tolling_hazard_management (`PRIMARY`)
- **DON'T:** NEVER outsource hazardous chemical processing through tolling brokers without mutual PHA participation and full process-knowledge transfer to the toll manufacturer
- **WHEN:** When a chemical producer augments in-house capacity via a tolling broker or third-party contract manufacturer for reactive chemical processing
- **WHY:** Layering tolling brokers fragments hazard communication so the toll facility runs unfamiliar reactive materials on unvetted equipment without recognizing runaway decomposition hazards, causing fatal explosions.
- **PROOF:** USCSB investigation "Outsourcing Responsibility: Explosion at Optima Belle (part 4)": Clearon contracted through tolling broker Richmond Chemical to Optima Belle without CCPS-guided process knowledge exchange, hazard characterization, or mutual PHA involvement, leading to the fatal CDB56 explosion. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-128` — reactive_chemical_psm_compliance (`PRIMARY`)
- **DON'T:** NEVER treat exemption from OSHA PSM or EPA RMP regulated chemical lists as proof that a reactive material needs no formal process safety controls
- **WHEN:** When screening a reactive chemical process to determine whether to apply formal hazard analysis and risk mitigation systems
- **WHY:** Many reactive chemicals capable of violent self-accelerating decomposition fall outside OSHA PSM and EPA RMP coverage, leaving facilities unprotected against fatal thermal runaway explosions if they rely solely on regulatory triggers.
- **PROOF:** USCSB investigation "Outsourcing Responsibility: Explosion at Optima Belle (part 4)": CDB56 underwent fatal self-accelerating decomposition and exploded at Optima Belle despite not being regulated under OSHA's Process Safety Management standard or the EPA's Risk Management Program rule. ([source](https://www.youtube.com/watch?v=_ZkOLxHTo1c))

### `CHEM-132` — process_safety_management_of_change (`PRIMARY`)
- **DON'T:** NEVER defer a Management of Change review until after equipment modifications are already installed and operating in the process
- **WHEN:** When adding new isolation valves, bypasses, or piping modifications to an operating chemical or petrochemical unit
- **WHY:** Post-startup MOC degenerates into retroactive regulatory paperwork rather than pre-startup hazard identification, allowing newly introduced blocked-in overpressure hazards to sit armed for years until a fatal rupture.
- **PROOF:** USCSB case study "Blocked In (part 2 & 3)" on Williams Geismar: Williams performed the MOC for the 2001 reboiler isolation valves after the process was already operating with them, turning it into a compliance formality that missed the blocked-in relief hazard until it exploded 12 years later. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-133` — pre_startup_safety_review (`PRIMARY`)
- **DON'T:** DO NOT approve equipment startup when any pressure-relief or safeguard verification question on the Pre-Startup Safety Review form is left blank
- **WHEN:** When conducting and signing off a Pre-Startup Safety Review (PSSR) after piping or valve modifications prior to commissioning
- **WHY:** Leaving safety review questions unanswered bypasses the final commissioning check, allowing modified vessels to enter service with unverified or blocked pressure-relief paths.
- **PROOF:** USCSB case study "Blocked In (part 2)" on Williams Geismar: after the 2001 reboiler valve installation, reviewers left the PSSR form question "Are pressure release systems in place and operational?" blank, allowing the unprotected reboiler configuration to enter service. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-135` — fouling_equipment_operating_procedures (`PRIMARY`)
- **DON'T:** DO NOT run fouling-prone heat exchangers and field switchovers without a written switchover procedure and routine preventive tube-cleaning schedule
- **WHEN:** When operating shell-and-tube reboilers on tar- or contaminant-bearing water streams that gradually lose flow due to tube fouling
- **WHY:** Lacking preventive cleaning and written switchover procedures forces operators to improvise under declining flow conditions, skipping critical draining, venting, and relief-valve verification steps.
- **PROOF:** USCSB case study "Blocked In (part 1 & 3)" on Williams Geismar: oily tar in quench water gradually fouled the operating reboiler tubes, and lacking a routine cleaning schedule or written procedure to assess fouling and switch reboilers, personnel improvised the switchover that caused the explosion. ([source](https://www.youtube.com/watch?v=Z1KaykPaF8M))

### `CHEM-066` — academic_lab_safety_governance (`ENCYC`)
- **DON'T:** NEVER leave prior laboratory safety violations uncorrected or dismiss safety accidents in peer academic labs as non-binding.
- **WHEN:** Operating academic research laboratories handling hazardous reagents under occupational safety enforcement (e.g., Cal/OSHA).
- **WHY:** Documented uncorrected hazards establish willful violation of safety regulations after a fatal accident, exposing both principal investigators and university governing boards to felony criminal charges, multi-million-dollar legal defense costs, and regulatory penalties.
- **PROOF:** UCLA and PI Patrick Harran were fined $31,875 by Cal/OSHA (2009), charged with four felony counts of willful safety violations by the Los Angeles District Attorney (2012) after prior lab violations went uncorrected, spent nearly $4.5M on legal defense, and settled via deferred prosecution (dismissed 2018). ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-067` — brownfield_land_use_governance (`ENCYC`)
- **DON'T:** NEVER transfer or rezone a former industrial chemical dump for school construction or residential housing.
- **WHEN:** Post-closure land transfers (even at nominal $1 price) or urban development atop capped industrial chemical landfills.
- **WHY:** Residential and school development forces inhabitants to 'overflow' into buried chemical wastes, causing multi-decade clusters of elevated white blood cell counts and leukemia, forced mass displacement, neighborhood demolition, and statutory Superfund cleanup liability.
- **PROOF:** Hooker Chemical sold the Love Canal landfill to the local school district in 1953 for $1; subsequent neighborhood occupation displaced numerous families with high white blood cell counts and leukemia, prompted the 1980 federal Superfund law, and resulted in demolishing the neighborhood. ([source](https://en.wikipedia.org/wiki/Love_Canal))

### `CHEM-068` — hazardous_material_siting (`ENCYC`)
- **DON'T:** NEVER site bulk gunpowder or high-explosive depots inside dense urban city centers.
- **WHEN:** When siting munition, gunpowder, or explosive storage facilities near populated settlements.
- **WHY:** Placing bulk explosives inside an urban core turns a single storage detonation into mass casualties and city-center destruction.
- **PROOF:** October 12, 1654 Delft Gunpowder Explosion: a central city gunpowder depot exploded, killing over 100 people and destroying much of the city center. ([source](https://en.wikipedia.org/wiki/List_of_industrial_disasters))

### `CHEM-069` — industrial_pollution_governance (`ENCYC`)
- **DON'T:** NEVER ignore neurological epidemics in sentinel animals or delay halting toxic effluent discharge once community poisoning appears.
- **WHEN:** When local fauna (e.g., seafood-eating cats exhibiting 'dancing cat fever') show acute neurological symptoms near industrial outfalls.
- **WHY:** Corporate and regulatory inaction prolongs toxic loading for decades, multiplying human fatalities and congenital injuries, enabling repeat regional outbreaks, and locking in multi-decade compensation and remediation liabilities.
- **PROOF:** Chisso Corporation and the Kumamoto prefectural government did little to stop effluent release while 'dancing cat fever' and human poisonings continued for 36 years (1932–1968), accompanied by a second Niigata outbreak (1965) and victim compensation settlements extending to 2010. ([source](https://en.wikipedia.org/wiki/Minamata_disease))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `CHEM-083` — food_grade_reagent_bench_exposure (`PRIMARY`)
- **DON'T:** NEVER handle pure concentrated food-flavoring reagents on an open lab bench without a fume hood on the assumption that food ingredients are inherently safe.
- **WHEN:** When opening, weighing, or formulating pure neat flavoring or aroma chemicals (e.g., diacetyl, allyl hexanoate, cinnamaldehyde) during 8-hour/5-day lab shifts.
- **WHY:** Consumer safety applies only to ppm-to-ppb trace levels in finished food; opening pure reagent bottles on a benchtop—especially in older rooms with inadequate air turnover—exposes workers to high-concentration chronic inhalation of severe irritants and toxicants (such as diacetyl and allyl hexanoate) that require SDS-mandated fume hood containment.
- **PROOF:** Formulation lab exposure report contrasting ppm-ppb food concentrations against 8-hour/5-day unventilated bench exposure to pure benzaldehyde, cinnamaldehyde, limonene, diacetyl, and allyl hexanoate. ([source](https://chemistry.stackexchange.com/questions/139930/is-this-poor-laboratory-safety))

### `CHEM-102` — process_safety_normalization_of_deviance (`PRIMARY`)
- **DON'T:** DO NOT normalize recurring startup deviations, failed alarms, or near-misses as acceptable routine under the belief that a catastrophic disaster "couldn't happen here."
- **WHEN:** When auditing or managing high-hazard chemical facilities where operators routinely deviate from written startup procedures or tolerate degraded alarms.
- **WHY:** Management complacency and normalization of deviance let multiple degraded barriers (broken alarms, out-of-range gauges, poor handovers, fatigue, close-in trailers) stack silently until a routine startup triggers a multi-fatality blast.
- **PROOF:** USCSB BP Texas City report speakers (Wright, Hopkins, Erwin) citing years of management-overlooked warning signs and warning that sites assuming "it couldn't happen to me" are the exact ones set up for catastrophic failure. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-070` — toxic_gas_detection_human_factors (`ENCYC`)
- **DON'T:** NEVER rely on odor perception or dismiss a faint musty 'freshly cut hay or grass' smell near chlorinated processes as benign.
- **WHEN:** Human olfactory exposure to low-concentration phosgene (COCl2) leaks or decomposition plumes.
- **WHY:** At low concentrations phosgene's mild, grassy odor creates false reassurance instead of an immediate irritant warning, allowing continued inhalation of an acutely toxic pulmonary agent.
- **PROOF:** Phosgene (COCl2) is a colorless, extremely poisonous pulmonary irritant whose low-concentration musty odor resembles freshly cut hay or grass. ([source](https://en.wikipedia.org/wiki/Phosgene))
