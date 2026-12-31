# Chemistry, Lab & Industrial Process Safety — Negative-Space Constraints (`43` verified)

> US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics, HF/peroxides & lab fatalities  
> **Compressed constraints:** `43` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (38)

### `CHEM-001` — aquatic_effluent_bioaccumulation
- **DON'T:** NEVER discharge methylmercury-containing industrial wastewater into coastal bays, estuaries, or food-producing waters.
- **WHEN (Context/Regime):** Operating chemical plants discharging organomercury effluent into marine bays or fisheries.
- **WHY IT BREAKS:** Methylmercury bioaccumulates and biomagnifies through shellfish and fish into human and animal consumers, causing irreversible neurological damage (ataxia, peripheral vision loss, speech/hearing impairment, paralysis, coma, death) and congenital microcephaly and cerebral damage in infants.
- **PROOF:** Chisso Corporation released methylmercury in industrial wastewater into Minamata Bay (1932–1968), causing severe neurological Minamata disease in local seafood consumers (2,265 officially recognized victims by 2001, >10,000 compensated, $86M+ paid by 2004). ([source](https://en.wikipedia.org/wiki/Minamata_disease))

### `CHEM-002` — chemical_process_scale_up
- **DON'T:** Do not scale an exothermic chemical process directly from a laboratory-scale reactor (e.g., 1 liter) to full commercial production (e.g., 2,500 gallons) or expand batch size (e.g., by one-third) without re-evaluating total energy release and cooling capacity at production scale.
- **WHEN (Context/Regime):** Transferring an exothermic synthesis from benchtop R&D to full-scale batch manufacturing or increasing batch volume after initial production runs.
- **WHY IT BREAKS:** Total exothermic energy release scales with batch volume while vessel heat-transfer capacity does not keep pace, narrowing thermal safety margins until normal cooling capacity is overwhelmed under slightly abnormal conditions.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories": T2 developed its MCMT process in a 1-liter reactor, scaled directly to a 2,500-gallon reactor, and increased batch size by one-third after 41 batches; as scale grew, cooling became progressively harder until a cooling loss caused a fatal explosion. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-003` — combustible_dusts
- **DON'T:** NEVER allow fine powdered combustible solids to become suspended at high concentration in air or oxidizing gas inside an enclosed space.
- **WHEN (Context/Regime):** Dispersed combustible powder concentrations above ignition thresholds inside mines, silos, grain elevators, or enclosed process rooms containing air or pure oxygen.
- **WHY IT BREAKS:** High surface-area-to-volume suspension allows flame fronts to propagate nearly instantaneously throughout the enclosed oxidizing medium, converting solid fuel into an explosive overpressure wave.
- **PROOF:** Dust explosions in coal mines, grain elevators, and silos (and the operating principle of thermobaric weapons). ([source](https://en.wikipedia.org/wiki/Dust_explosion))

### `CHEM-004` — combustible_dusts
- **DON'T:** NEVER allow settled combustible dust to accumulate on floors, basements, or structural surfaces beneath process silos and equipment.
- **WHEN (Context/Regime):** Facilities handling powdered combustible materials (such as sugar refineries) with multi-level basements, silos, and poor dust housekeeping.
- **WHY IT BREAKS:** Shock waves from an initial localized ignition dislodge settled dust layers into fresh airborne clouds, fueling cascading, plant-wide secondary dust explosions far larger than the primary blast.
- **PROOF:** 2008 Imperial Sugar refinery explosion (Port Wentworth, GA): a primary explosion in a basement beneath storage silos lofted large accumulations of poorly housekept sugar dust, triggering massive secondary explosions across the entire factory (14 killed, 36 injured). ([source](https://en.wikipedia.org/wiki/2008_Georgia_Imperial_Sugar_refinery_explosion))

### `CHEM-005` — confined_space_atmospheres
- **DON'T:** NEVER enter an atmosphere purged with physiologically inert gases without O2 monitoring and supplied air, and DO NOT rely on suffocation/air-hunger sensations as a warning.
- **WHEN (Context/Regime):** Spaces containing nitrogen, argon, helium, or xenon where oxygen concentration is diluted below breathable levels.
- **WHY IT BREAKS:** Respiration continues normally and metabolic CO2 is still exhaled without restriction, preventing hypercapnic acidosis and suffocation alarm while inspired O2 dilution causes unconsciousness in one or two breaths.
- **PROOF:** U.S. Chemical Safety Board findings and >=80 US accidental nitrogen asphyxiation deaths (1992–2002) involving nitrogen, argon, helium, or xenon. ([source](https://en.wikipedia.org/wiki/Inert_gas_asphyxiation))

### `CHEM-006` — control_room_hmi_design
- **DON'T:** Do not configure process-control HMI screens so that vessel inflows and outflows are split across separate displays without showing calculated total liquid inventory.
- **WHEN (Context/Regime):** Monitoring continuous-feed towers or vessels during transient startup states where outlet valves can remain closed while feed pumps run.
- **WHY IT BREAKS:** Separating inflow and outflow telemetry obscures mass-balance accumulation, preventing operators from diagnosing that rising overhead pressure is caused by liquid compression rather than simple thermal expansion.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the control panel did not display flows into and out of the ISOM tower on the same screen and did not calculate total liquid in the tower, leaving operators unaware of zero outflow as the tower filled completely. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `CHEM-007` — corrosive_toxic_reagents
- **DON'T:** DO NOT wait for pain before initiating emergency decontamination and medical care after hydrofluoric acid (HF) skin contact.
- **WHEN (Context/Regime):** Any skin contact, inhalation, or suspected exposure to hydrofluoric acid (typically 48–52% aqueous or anhydrous HF).
- **WHY IT BREAKS:** Because dilute HF behaves as a weak acid (pKa ≈ 3.2), it does not trigger immediate nociceptive acid-burn pain, masking deep tissue penetration and systemic toxicity until lethal injury develops.
- **PROOF:** Hydrofluoric acid (HF) toxicology: despite being a weak acid in dilute solution (pKa ≈ 3.2), skin exposure produces initially painless burns while remaining lethal upon dermal contact, inhalation, or ingestion. ([source](https://en.wikipedia.org/wiki/Hydrofluoric_acid))

### `CHEM-008` — corrosive_toxic_reagents
- **DON'T:** NEVER store, handle, or process hydrofluoric acid in glass, silica, or unresistant metal-oxide vessels.
- **WHEN (Context/Regime):** Selecting containment, glassware, or process linings for aqueous or anhydrous HF solutions.
- **WHY IT BREAKS:** HF chemically attacks and dissolves silica networks and protective metal-oxide surfaces, breaching standard laboratory glassware and corroded containment.
- **PROOF:** Hydrofluoric acid industrial/lab chemistry: HF breaks down silica and most metal oxides (used industrially to etch glass and silicon wafers). ([source](https://en.wikipedia.org/wiki/Hydrofluoric_acid))

### `CHEM-009` — dense_toxic_gas_dispersion
- **DON'T:** NEVER allow personnel to occupy or shelter in trenches, pits, or low-lying unventilated depressions near a phosgene (COCl2) source.
- **WHEN (Context/Regime):** During accidental release or thermal generation of phosgene gas near depressed terrain, pits, or trenches.
- **WHY IT BREAKS:** Because phosgene is denser than ambient air, it settles and concentrates in low-lying spaces rather than dispersing upward, rapidly turning trenches and depressions into lethal gas traps.
- **PROOF:** During World War I, phosgene quickly filled enemy trenches because it is a heavy gas, causing 85,000 deaths. ([source](https://en.wikipedia.org/wiki/Phosgene))

### `CHEM-010` — energetic_materials_storage
- **DON'T:** NEVER store multi-thousand-tonne inventories of ammonium nitrate long-term in general port warehouses without safety isolation from neighboring combustible storage.
- **WHEN (Context/Regime):** Bulk ammonium nitrate storage (thousands of tonnes) held over multi-year periods adjacent to general warehouse operations.
- **WHY IT BREAKS:** External warehouse fires transfer heat into unsegregated bulk ammonium nitrate, initiating mass thermal decomposition and transition to high-order detonation across the entire stockpile.
- **PROOF:** 2020 Beirut explosion: 2,750 tonnes of ammonium nitrate from MV Rhosus stored six years at the Port of Beirut without adequate safety measures detonated when a nearby warehouse fire reached it, releasing ~1.1 kilotons TNT equivalent (218+ deaths, 7,000 injuries, US$15 billion damage). ([source](https://en.wikipedia.org/wiki/2020_Beirut_explosion))

### `CHEM-011` — energetic_reagents
- **DON'T:** DO NOT handle or accumulate organic peroxides (R–O–O–R′) or organic hydroperoxides (R–O–O–H) such as MEKP and benzoyl peroxide as inert polymerization additives.
- **WHEN (Context/Regime):** During storage, mixing, or use as free-radical polymerization initiators for acrylic, unsaturated polyester, or vinyl ester resins.
- **WHY IT BREAKS:** The weak O–O peroxide bond easily cleaves to generate reactive RO• free radicals (with an unpaired electron); the same radical-generation pathway that initiates resin polymerization drives runaway self-decomposition and explosive combustion.
- **PROOF:** Methyl ethyl ketone peroxide (MEKP) and benzoyl peroxide polymerization initiators exhibit explosive combustion driven by facile O–O bond cleavage into RO• free radicals. ([source](https://en.wikipedia.org/wiki/Organic_peroxides))

### `CHEM-012` — exothermic_batch_reactors
- **DON'T:** NEVER operate an exothermic batch chemical reactor on a single-point-of-failure cooling system without independent backup cooling.
- **WHEN (Context/Regime):** Exothermic batch syntheses (e.g., 9,500 L MCMT reactor scale) requiring active heat removal.
- **WHY IT BREAKS:** Cooling failure removes the heat sink while exothermic reaction heat generation accelerates exponentially with temperature, driving the reactor irreversibly into thermal runaway.
- **PROOF:** 2007 T2 Laboratories explosion (Jacksonville, FL): a 2,500 US gal (9,500 L) batch reactor producing MCMT lost its sole cooling system (which lacked backup), triggering an unarrested thermal runaway and a 1,400 lb TNT-equivalent detonation (4 killed, 14 injured). ([source](https://en.wikipedia.org/wiki/T2_Laboratories_explosion_and_fire))

### `CHEM-013` — exothermic_batch_reactors
- **DON'T:** DO NOT rely on a pressure-relief rupture disc alone to stop a thermal runaway when solvent decomposition temperatures can be reached.
- **WHEN (Context/Regime):** Thermal runaways in batch reactors containing thermally decomposable solvents (e.g., diglyme) above rupture-disc setpoints (400 psi / 28 bar).
- **WHY IT BREAKS:** Rupture-disc venting relieves initial pressure without removing enough heat or reactants to arrest runaway self-heating, allowing temperature to reach exothermic solvent decomposition and cause violent detonation.
- **PROOF:** 2007 T2 Laboratories CSB investigation: reactor pressure hit 400 psi (28 bar) and burst the rupture disc, venting high-pressure gas, yet temperatures kept climbing until the diglyme solvent reached decomposition and detonated the reactor. ([source](https://en.wikipedia.org/wiki/T2_Laboratories_explosion_and_fire))

### `CHEM-014` — firefighting_hazmat_response
- **DON'T:** NEVER keep emergency responders in close firefighting proximity to an active fire at a bulk ammonium nitrate storage facility.
- **WHEN (Context/Regime):** Active structure or storage fires involving bulk ammonium nitrate at fertilizer storage and distribution facilities.
- **WHY IT BREAKS:** Fire heating can drive bulk ammonium nitrate from burning/confinement into sudden high-order detonation without warning during active firefighting operations.
- **PROOF:** 2013 West Fertilizer Company explosion (West, Texas): bulk ammonium nitrate detonated while emergency personnel were responding to a facility fire, killing 15 people, injuring over 160, and damaging or destroying over 150 buildings. ([source](https://en.wikipedia.org/wiki/West_Fertilizer_Company_explosion))

### `CHEM-015` — fuel_storage_vapor_clouds
- **DON'T:** NEVER rely solely on primary storage tank integrity at bulk petrol terminals without secondary leak containment and vapor-cloud mitigation.
- **WHEN (Context/Regime):** Bulk volatile hydrocarbon storage facilities (hundreds of thousands of cubic meters of petrol).
- **WHY IT BREAKS:** Uncontained liquid petrol leaks evaporate rapidly into dense, flammable vapor clouds that find an ignition source and detonate across tank bunds, cascading across adjacent storage tanks.
- **PROOF:** 2005 Buncefield fire at Hertfordshire Oil Storage Terminal (270,000 m3 capacity): leaking petrol from Tank 912 evaporated into an unconfined vapor cloud whose fuel-air explosion measured 2.4 on the Richter scale and overwhelmed 20 large storage tanks. ([source](https://en.wikipedia.org/wiki/Buncefield_fire))

### `CHEM-016` — hazardous_waste_containment
- **DON'T:** NEVER dump persistent industrial chemical byproducts (dye, perfume, rubber, and synthetic resin solvents) into an uncontained abandoned excavation trench.
- **WHEN (Context/Regime):** Bulk chemical waste disposal at multi-thousand-tonne scale (e.g., 19,800 metric tonnes) in legacy municipal or civil excavations.
- **WHY IT BREAKS:** Persistent chemical byproducts remain hazardous subsurface for decades, contaminating the site and exposing surrounding residents to chronic toxicity.
- **PROOF:** Hooker Chemical Company dumped 19,800 metric tonnes of dye, perfume, and rubber/resin solvent byproducts into the abandoned 1.6 km, 12 m deep Love Canal trench in the 1940s, causing decades of toxic exposure and a 21-year Superfund cleanup ending in 2004. ([source](https://en.wikipedia.org/wiki/Love_Canal))

### `CHEM-017` — hypergolic_propellants
- **DON'T:** NEVER allow unintended mixing or seal-leak contact between hypergolic propellant pairs during room-temperature storage or handling.
- **WHEN (Context/Regime):** Room-temperature storage, fueling, or multi-restart propulsion systems using dinitrogen tetroxide and hydrazine derivatives.
- **WHY IT BREAKS:** Because hypergolic pairs require zero external ignition energy, any valve leak or cross-contamination triggers immediate spontaneous combustion coupled with toxic, corrosive chemical release.
- **PROOF:** Hypergolic rocket propellants (dinitrogen tetroxide oxidizer + hydrazine-family fuels): ignite spontaneously upon contact without an external ignition system while posing severe toxicity and corrosiveness hazards. ([source](https://en.wikipedia.org/wiki/Hypergolic_propellant))

### `CHEM-018` — lab_ppe_toxicology
- **DON'T:** NEVER handle dimethylmercury (Hg(CH3)2) relying on standard laboratory protective gloves as a dermal barrier.
- **WHEN (Context/Regime):** Any laboratory transfer or manipulation of liquid dimethylmercury (Hg(CH3)2), even at single-drop volumes.
- **WHY IT BREAKS:** Dimethylmercury rapidly permeates inadequate glove polymers on contact, delivering a lethal dose of organic mercury transdermally from just one or two drops.
- **PROOF:** Death of Dartmouth chemistry professor Karen Wetterhahn (1997): one or two drops of dimethylmercury absorbed through the protective gloves in use proved fatal within less than a year. ([source](https://en.wikipedia.org/wiki/Karen_Wetterhahn))

### `CHEM-019` — maritime_collision_ignition
- **DON'T:** NEVER assume a low-speed (~1 knot) vessel collision involving deck-stowed volatile drums cannot trigger ignition.
- **WHEN (Context/Regime):** During low-speed (~1 knot / 1.9 km/h) harbour manoeuvring of vessels carrying flammable liquid barrels on deck.
- **WHY IT BREAKS:** Even minimal-speed steel hull contact fractures deck barrels and strikes metal-on-metal sparks sufficient to ignite escaping hydrocarbon vapours into an unstoppable fire.
- **PROOF:** SS Mont-Blanc collided with unladen SS Imo at roughly 1 knot (1.2 mph / 1.9 km/h) in Halifax Harbour on December 6, 1917; the impact ruptured deck benzol barrels and collision sparks ignited the vapours, leading to the 9:04:35 am detonation. ([source](https://en.wikipedia.org/wiki/Halifax_Explosion))

### `CHEM-020` — maritime_hazmat_stowage
- **DON'T:** NEVER stow volatile flammable liquids such as benzol on deck aboard a vessel carrying bulk high explosives.
- **WHEN (Context/Regime):** Loading or transiting high-explosive cargo vessels through congested ports or harbour approaches.
- **WHY IT BREAKS:** Exposed deck barrels rupture upon hull impact, releasing volatile flammable vapours that feed an uncontrollable topside fire and cook off the high-explosive cargo hold into a multi-kiloton detonation and harbour tsunami.
- **PROOF:** December 6, 1917 Halifax Explosion: collision damaged benzol barrels stored on the deck of SS Mont-Blanc, leaking vapours that ignited into an uncontrollable fire and detonated her high-explosive cargo ~20 minutes later (~2.9 kt TNT, obliterating structures within 800 m, killing >=1,782 and injuring ~9,000). ([source](https://en.wikipedia.org/wiki/Halifax_Explosion))

### `CHEM-021` — nitrosamine_impurity_control
- **DON'T:** Do not manufacture, formulate, or release Prazosin Hydrochloride 2 mg capsules (or secondary/tertiary amine APIs) without controlling nitrosating agents and validating N-nitroso-prazosin Impurity C below the FDA acceptable intake (AI) limit under CGMP.
- **WHEN (Context/Regime):** During synthesis, excipient blending, encapsulation, and stability storage of Prazosin Hydrochloride Capsules, USP, 2 mg (100-count and 1000-count bottles) under CGMP deviations.
- **WHY IT BREAKS:** Trace nitrites or nitrosating precursors react with the amine-containing prazosin API to form the Nitrosamine Drug Substance Related Impurity (NDSRI) N-nitroso-prazosin Impurity C; exceeding the FDA acceptable intake threshold introduces probable human carcinogenic/mutagenic risk and triggers Class II regulatory recall.
- **PROOF:** FDA Drug Recall D-0202-2027 (Class II): Granules Pharmaceuticals Inc. / Exelan Pharmaceuticals recalled Prazosin Hydrochloride Capsules, USP, 2 mg (100-count NDC 76282-722-01 and 1000-count NDC 76282-722-10) due to CGMP deviations resulting in N-nitroso-prazosin Impurity C above the FDA acceptable intake limit. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0202-2027))

### `CHEM-022` — organochlorine_thermal_decomposition
- **DON'T:** NEVER heat or combust organochlorine compounds (such as chloroform) in unventilated workspaces.
- **WHEN (Context/Regime):** During thermal breakdown or combustion of chlorinated hydrocarbons like chloroform.
- **WHY IT BREAKS:** Thermal degradation and combustion convert organochlorines into colorless phosgene (COCl2), an extremely poisonous pulmonary irritant capable of causing fatal lung injury.
- **PROOF:** Phosgene (COCl2) is generated from the breakdown and combustion of organochlorine compounds such as chloroform; as a potent pulmonary irritant it caused 85,000 deaths in World War I. ([source](https://en.wikipedia.org/wiki/Phosgene))

### `CHEM-023` — oxidizing_etch_compatibility
- **DON'T:** NEVER expose bulk organic matter, ordinary fabric, or unprotected skin to piranha solution (H2SO4 + H2O2).
- **WHEN (Context/Regime):** Preparing, handling, or cleaning inorganic substrates (e.g., silicon wafers) with piranha etch.
- **WHY IT BREAKS:** As a strong oxidizing agent that also hydroxylates surfaces (adding –OH groups), piranha solution drives vigorous reactions that rapidly decompose and consume organic matter, destroying ordinary clothing and inflicting severe tissue burns on contact.
- **PROOF:** Piranha solution (sulfuric acid H2SO4 + hydrogen peroxide H2O2) rapidly decomposes and consumes organic materials via vigorous reactions, easily dissolving fabric and skin to cause severe chemical burns. ([source](https://en.wikipedia.org/wiki/Piranha_solution))

### `CHEM-024` — pressurized_vessels
- **DON'T:** NEVER allow a pressurized vessel holding a liquid heated above its atmospheric boiling point to suffer structural rupture or sudden depressurization.
- **WHEN (Context/Regime):** Any pressurized vessel whose liquid contents exceed their normal atmospheric-pressure boiling temperature.
- **WHY IT BREAKS:** Compromising vessel integrity causes instantaneous pressure loss, dropping the liquid's boiling point below its current temperature and triggering explosive flash-boiling into a rapidly expanding vapor pressure wave.
- **PROOF:** Boiling liquid expanding vapor explosion (BLEVE) physics: pressurized containment raises the liquid's boiling point, keeping it liquid until vessel integrity fails. ([source](https://en.wikipedia.org/wiki/Boiling_liquid_expanding_vapor_explosion))

### `CHEM-025` — pressurized_vessels
- **DON'T:** DO NOT assume non-flammable pressurized liquids or absence of an ignition source prevents a BLEVE blast.
- **WHEN (Context/Regime):** Assessing explosion hazards for superheated pressurized vessels containing non-flammable liquids or operating in ignition-free zones.
- **WHY IT BREAKS:** Mechanical energy is released by rapid liquid-to-vapor phase expansion when containment fails, producing a destructive blast even without combustion.
- **PROOF:** BLEVE physical mechanism: explosive boiling is driven purely by pressure-drop phase change; flammable vapors such as hydrocarbons or alcohols merely add a secondary fireball upon ignition. ([source](https://en.wikipedia.org/wiki/Boiling_liquid_expanding_vapor_explosion))

### `CHEM-026` — process_deviation_investigation
- **DON'T:** Do not leave periodic unexpected temperature spikes during routine exothermic batch runs uninvestigated.
- **WHEN (Context/Regime):** Operating repeated exothermic production batches where occasional unscheduled temperature excursions occur and self-correct or are manually arrested without root-cause analysis.
- **WHY IT BREAKS:** Unexplained exotherms indicate uncharacterized reaction kinetics or marginal cooling under off-design conditions; failing to investigate them leaves the plant blind to runaway thresholds until a cooling disruption triggers catastrophic vessel failure.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories": across 175 MCMT production runs, T2 periodically experienced unexpected temperature increases that the company never fully investigated prior to the fatal runaway explosion. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-027` — process_safety_management
- **DON'T:** NEVER approve or install hasty equipment or piping modifications in a hazardous chemical plant without on-site senior mechanical-engineering review and failure-consequence analysis.
- **WHEN (Context/Regime):** Temporary or expedited mechanical modifications on plants handling large hazardous material inventories.
- **WHY IT BREAKS:** Chemical engineering qualifications alone miss structural, stress, and mechanical-joint failure modes, allowing unassessed mechanical weaknesses to rupture containment at operating conditions.
- **PROOF:** 1974 Flixborough disaster: plant management composed almost entirely of chemical engineers approved a hasty equipment modification without an on-site senior mechanical engineer, overlooking mechanical flaws and killing 28 of 72 personnel on site. ([source](https://en.wikipedia.org/wiki/Flixborough_disaster))

### `CHEM-028` — pyrophoric_reagent_handling
- **DON'T:** NEVER transfer pyrophoric reagents such as tert-butyllithium between sealed containers using a plastic syringe.
- **WHEN (Context/Regime):** During bench-scale syringe transfer of air-reactive pyrophoric organolithium liquids between sealed containers.
- **WHY IT BREAKS:** If a plastic syringe comes apart during manipulation, the pyrophoric liquid spills directly into ambient air and ignites instantaneously on contact, enveloping the operator in fire.
- **PROOF:** December 29, 2008 fatal accident in Patrick Harran's UCLA lab, where a plastic syringe transferring tert-butyllithium came apart, spilling the chemical and igniting a fatal fire that killed research assistant Sheharbano 'Sheri' Sangji. ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-029` — pyrophoric_reagent_handling
- **DON'T:** NEVER manipulate pyrophoric chemicals while wearing exposed street clothing without a protective lab coat.
- **WHEN (Context/Regime):** Whenever handling pyrophoric reagents (e.g., tert-butyllithium) at the bench where spill ignition is possible.
- **WHY IT BREAKS:** Without a protective lab coat barrier, ignited reagent contacts everyday clothing directly, setting garments ablaze against the skin and producing lethal thermal burns.
- **PROOF:** Sheri Sangji was not wearing a protective lab coat during the December 29, 2008 tert-butyllithium fire at UCLA; her clothing caught fire, causing severe burns that killed her 18 days later. ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-030` — pyrophoric_reagents
- **DON'T:** NEVER expose pyrophoric materials to ambient air, humid air, or water, and DO NOT blanket all pyrophoric reagents with nitrogen without verifying compatibility.
- **WHEN (Context/Regime):** Handling gases <=54 °C or liquids/solids exposed to air or moisture for up to 5 minutes, or selecting inert glovebox/Schlenk atmospheres.
- **WHY IT BREAKS:** Atmospheric oxygen, water, or humidity triggers immediate spontaneous ignition, and incompatible pyrophorics react even under nitrogen purge, requiring argon inerting.
- **PROOF:** Pyrophoricity hazard profile (organolithiums, triethylborane, actinides): spontaneous ignition occurs in air <=54 °C (gases) or within 5 minutes (liquids/solids), and pyrophorics are often water-reactive; argon is generally safe while nitrogen has exceptions. ([source](https://en.wikipedia.org/wiki/Pyrophoricity))

### `CHEM-031` — pyrophoric_reagents
- **DON'T:** DO NOT rely on Class D metal fire extinguishers to suppress fires involving general pyrophoric chemicals.
- **WHEN (Context/Regime):** Fire-response planning or suppression for non-metal pyrophoric compounds such as organolithiums or triethylborane.
- **WHY IT BREAKS:** Class D agents are engineered for metal fires and fail to safely extinguish general air- and water-reactive pyrophoric compounds.
- **PROOF:** Fire-suppression classification: Class D extinguishers are designated for combustible metal fires, not pyrophoric materials in general. ([source](https://en.wikipedia.org/wiki/Pyrophoricity))

### `CHEM-032` — reactive_chemical_process_safety
- **DON'T:** Do not operate an exothermic batch reactor with only a single-point city-water cooling jacket and no immediately available backup cooling system.
- **WHEN (Context/Regime):** Running batch reactions with exothermic self-heating (such as mixing liquid chemicals and sodium metal to produce MCMT) where temperature continues rising above 300 °F–360 °F even after heating is shut off.
- **WHY IT BREAKS:** Any blockage in the water supply piping or single valve failure disables the sole heat-removal path, allowing exothermic heat generation to outpace cooling and escalate into an uncontrollable runaway reaction faster than emergency pressure relief can safely vent.
- **PROOF:** US Chemical Safety Board (CSB) investigation talk "Runaway: Explosion at T2 Laboratories" (Visscher, Hall, Hendershot): T2 equipped its 2,500-gallon MCMT reactor with only a city-water cooling jacket; when a piping blockage or valve failure disabled cooling after external heat was turned off at 300 °F, there was no backup cooling, causing pressure to reach 400 psi, burst the rupture disc, and detonate within 10 seconds with ~1,400 lbs TNT equivalence, killing four people. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-033` — reactive_hazard_competency
- **DON'T:** Do not rely on general chemistry or chemical engineering undergraduate degrees and general industry experience as a substitute for formal reactive-hazard training when supervising exothermic processes.
- **WHEN (Context/Regime):** Designing, owning, or operating reactors handling reactive or exothermic mixtures capable of violent energy release under foreseeable abnormal conditions.
- **WHY IT BREAKS:** Without specialized reactive-hazard awareness (e.g., CCPS/DIERS methodologies), operators and technical leaders underestimate both the existence of runaway chemistry and the blast magnitude, delaying evacuation and omitting engineered relief safeguards.
- **PROOF:** US CSB investigation talk "Runaway: Explosion at T2 Laboratories" (Hendershot & CSB Board): T2's co-owners held undergraduate degrees in chemistry and chemical engineering and industry experience, yet neither was trained to recognize or control reactive hazards, resulting in inadequate safeguards and a co-owner warning staff too late before dying in the blast. ([source](https://www.youtube.com/watch?v=C561PCq5E1g))

### `CHEM-034` — refinery_ignition_control
- **DON'T:** NEVER permit running internal-combustion vehicles near hydrocarbon process units or atmospheric blowdown stacks.
- **WHEN (Context/Regime):** During unit operations or turnarounds where heavier-than-air hydrocarbon vapors from relief or blowdown events can drift at ground level.
- **WHY IT BREAKS:** A running vehicle engine provides a ground-level ignition source that violently detonates drifting hydrocarbon vapor clouds from process or blowdown releases.
- **PROOF:** BP Texas City refinery explosion (March 23, 2005): the raffinate vapor cloud from the blowdown stack overflow was ignited—probably by a running vehicle engine—killing 15 workers and injuring 180. ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-035` — refinery_relief_and_blowdown
- **DON'T:** NEVER allow a hydrocarbon splitter column vented to an atmospheric blowdown stack to overfill past its relief-valve margin.
- **WHEN (Context/Regime):** Operating a raffinate splitter column whose pressure-relief valves discharge into an atmospheric blowdown stack.
- **WHY IT BREAKS:** Overfilling the column forces automatic relief valves open with excess liquid inventory, flooding the blowdown stack until liquid raffinate overflows from the top and vaporizes into an unconfined explosive hydrocarbon cloud.
- **PROOF:** BP Texas City refinery explosion (2005): overfilling a raffinate splitter column caused relief valves to open automatically, overflowing raffinate liquids from the top of a blowdown stack into an explosive vapor cloud ($200M property loss; world's costliest refinery accident). ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-036` — refinery_siting_and_turnaround
- **DON'T:** NEVER site temporary contractor trailers or occupied support buildings adjacent to active hydrocarbon processing units during plant turnarounds.
- **WHEN (Context/Regime):** During refinery turnaround or maintenance activities near live isomerization or hydrocarbon process units.
- **WHY IT BREAKS:** Temporary buildings lack blast protection and place concentrated numbers of turnaround workers directly inside the fatal blast and fireball zone if a hydrocarbon vapor cloud ignites.
- **PROOF:** March 23, 2005 BP Texas City refinery isomerization unit explosion: all 15 fatalities were contractors working out of temporary buildings located close to the unit to support turnaround activities (plus 180 injuries and $2.1B in settlements). ([source](https://en.wikipedia.org/wiki/Texas_City_refinery_explosion))

### `CHEM-037` — sediment_mercury_biotransformation
- **DON'T:** NEVER discharge inorganic mercury salts (such as mercury sulfate) into aquatic environments on the assumption they remain biologically non-methylated.
- **WHEN (Context/Regime):** Releasing mercury-salt industrial wastewater over aquatic sediments hosting bacterial populations.
- **WHY IT BREAKS:** Sediment bacteria metabolize inorganic mercury sulfate into neurotoxic methylmercury, initiating the same aquatic food-chain bioaccumulation and biomagnification pathway as direct methylmercury release.
- **PROOF:** Minamata disease investigations found that mercury sulfate in Chisso Corporation's wastewater was metabolized to methylmercury by bacteria in Minamata Bay sediment, feeding into shellfish and fish biomagnification. ([source](https://en.wikipedia.org/wiki/Minamata_disease))

### `CHEM-038` — shift_handover_and_fatigue
- **DON'T:** Do not resume a hazardous unit startup across shift changes using vague one-line logbook entries, skipped supervisor briefings, or board operators working extreme consecutive 12-hour shifts (e.g., 30 days straight).
- **WHEN (Context/Regime):** Pausing and resuming transient chemical/refinery startups across night-to-day shift transitions with multiple control rooms and fatigued staff.
- **WHY IT BREAKS:** Fatigue combined with missing inventory records and skipped verbal briefings causes incoming operators to pump fresh feed into an already overfilled vessel with its automatic level-control outlet valve left shut.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the incoming day board operator was starting his 30th consecutive 12-hour shift, found only a one-line logbook note ("ISOM brought in some raff to unit to pack raff with") with no inventory or routing instructions, and the dayshift supervisor arrived over an hour late at 7:15 a.m. without a nightshift briefing, leading to conflicting routing instructions and a closed level-control valve when startup resumed at 9:51 a.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

## Tier A — Repeated Empirical Failure Modes & Postmortems (4)

### `CHEM-039` — academic_lab_safety_governance
- **DON'T:** NEVER leave prior laboratory safety violations uncorrected or dismiss safety accidents in peer academic labs as non-binding.
- **WHEN (Context/Regime):** Operating academic research laboratories handling hazardous reagents under occupational safety enforcement (e.g., Cal/OSHA).
- **WHY IT BREAKS:** Documented uncorrected hazards establish willful violation of safety regulations after a fatal accident, exposing both principal investigators and university governing boards to felony criminal charges, multi-million-dollar legal defense costs, and regulatory penalties.
- **PROOF:** UCLA and PI Patrick Harran were fined $31,875 by Cal/OSHA (2009), charged with four felony counts of willful safety violations by the Los Angeles District Attorney (2012) after prior lab violations went uncorrected, spent nearly $4.5M on legal defense, and settled via deferred prosecution (dismissed 2018). ([source](https://en.wikipedia.org/wiki/Sheri_Sangji_case))

### `CHEM-040` — brownfield_land_use_governance
- **DON'T:** NEVER transfer or rezone a former industrial chemical dump for school construction or residential housing.
- **WHEN (Context/Regime):** Post-closure land transfers (even at nominal $1 price) or urban development atop capped industrial chemical landfills.
- **WHY IT BREAKS:** Residential and school development forces inhabitants to 'overflow' into buried chemical wastes, causing multi-decade clusters of elevated white blood cell counts and leukemia, forced mass displacement, neighborhood demolition, and statutory Superfund cleanup liability.
- **PROOF:** Hooker Chemical sold the Love Canal landfill to the local school district in 1953 for $1; subsequent neighborhood occupation displaced numerous families with high white blood cell counts and leukemia, prompted the 1980 federal Superfund law, and resulted in demolishing the neighborhood. ([source](https://en.wikipedia.org/wiki/Love_Canal))

### `CHEM-041` — hazardous_material_siting
- **DON'T:** NEVER site bulk gunpowder or high-explosive depots inside dense urban city centers.
- **WHEN (Context/Regime):** When siting munition, gunpowder, or explosive storage facilities near populated settlements.
- **WHY IT BREAKS:** Placing bulk explosives inside an urban core turns a single storage detonation into mass casualties and city-center destruction.
- **PROOF:** October 12, 1654 Delft Gunpowder Explosion: a central city gunpowder depot exploded, killing over 100 people and destroying much of the city center. ([source](https://en.wikipedia.org/wiki/List_of_industrial_disasters))

### `CHEM-042` — industrial_pollution_governance
- **DON'T:** NEVER ignore neurological epidemics in sentinel animals or delay halting toxic effluent discharge once community poisoning appears.
- **WHEN (Context/Regime):** When local fauna (e.g., seafood-eating cats exhibiting 'dancing cat fever') show acute neurological symptoms near industrial outfalls.
- **WHY IT BREAKS:** Corporate and regulatory inaction prolongs toxic loading for decades, multiplying human fatalities and congenital injuries, enabling repeat regional outbreaks, and locking in multi-decade compensation and remediation liabilities.
- **PROOF:** Chisso Corporation and the Kumamoto prefectural government did little to stop effluent release while 'dancing cat fever' and human poisonings continued for 36 years (1932–1968), accompanied by a second Niigata outbreak (1965) and victim compensation settlements extending to 2010. ([source](https://en.wikipedia.org/wiki/Minamata_disease))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `CHEM-043` — toxic_gas_detection_human_factors
- **DON'T:** NEVER rely on odor perception or dismiss a faint musty 'freshly cut hay or grass' smell near chlorinated processes as benign.
- **WHEN (Context/Regime):** Human olfactory exposure to low-concentration phosgene (COCl2) leaks or decomposition plumes.
- **WHY IT BREAKS:** At low concentrations phosgene's mild, grassy odor creates false reassurance instead of an immediate irritant warning, allowing continued inhalation of an acutely toxic pulmonary agent.
- **PROOF:** Phosgene (COCl2) is a colorless, extremely poisonous pulmonary irritant whose low-concentration musty odor resembles freshly cut hay or grass. ([source](https://en.wikipedia.org/wiki/Phosgene))
