# Oil & Gas Drilling, Offshore & Pipelines — Negative-Space Constraints (`30` verified)

> Well blowouts, H2S olfactory fatigue, corrosion under insulation, water hammer & hydrate plugs  
> **Compressed constraints:** `30` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (19)

### `OIL-001` — blowout_preventer_mechanics
- **DON'T:** Do NOT assume a closed-in drill pipe stays straight and centered inside a subsea Blowout Preventer (BOP) when high internal-to-external differential pressure develops, nor assume standard blind shear rams can sever pipe under those conditions.
- **WHEN (Context/Regime):** Shutting in an offshore oil/gas well during a kick when annular preventers/pipe rams seal the annulus while reservoir flow pressurizes a top-closed drill pipe.
- **WHY IT BREAKS:** Even heavy drill pipe contains minute, invisible bends whose outward side has slightly greater length and surface area; high internal-vs-external differential pressure exerts a larger force on the longer side ("effective compression"), buckling the pipe off-center beyond the cutting reach of blind shear ram blades.
- **PROOF:** US CSB investigation of the April 20, 2010 Deepwater Horizon (Macondo Prospect) blowout: sealing the annular space while reservoir pressure built inside the top-closed drill pipe created differential pressure that buckled the pipe off-center via effective compression, pushing it outside the blind shear ram blades' reach and causing an 87-day, 5-million-barrel spill. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `OIL-002` — flare_and_overpressure_relief
- **DON'T:** DO NOT vent flammable gas from equipment safety valves during unplanned overpressuring—or purge gas during startups and shutdowns—directly to atmosphere without routing to a flare stack, flare boom, ground flare, or flare pit.
- **WHEN (Context/Regime):** Petroleum refineries, chemical plants, natural gas processing plants, and onshore/offshore oil and gas extraction rigs experiencing unplanned equipment overpressuring or transient plant/partial-plant startups and shutdowns.
- **WHY IT BREAKS:** Safety-valve blowdowns and startup/shutdown purges release concentrated flammable gas volumes that form unconfined ignitable clouds unless immediately oxidized in an elevated or ground flare combustion device.
- **PROOF:** Gas flare emergency safety-valve relief and startup/shutdown combustion architecture in petroleum refineries, chemical plants, gas processing plants, and offshore rigs. ([source](https://en.wikipedia.org/wiki/Gas_flare))

### `OIL-003` — h2s_toxicology_and_confined_spaces
- **DON'T:** NEVER enter oxygen-free organic environments (swamps, sewers, natural gas deposits, or well-drawn water systems) without H2S monitoring and respiratory protection, or introduce ignition sources.
- **WHEN (Context/Regime):** Anaerobic environments containing organic matter/sulfates, natural gas deposits, or well-drawn water where sulfate-reducing microorganisms are active.
- **WHY IT BREAKS:** Anaerobic digestion by sulfate-reducing microorganisms generates colorless, flammable H2S gas; inhaled in high amounts (or via salt ingestion), H2S inhibits cellular respiration similarly to hydrogen cyanide, causing rapid organ damage, breathing difficulties, convulsions, and death.
- **PROOF:** Hydrogen sulfide (H2S) cyanide-like inhibition of cellular respiration and flammability. ([source](https://en.wikipedia.org/wiki/Hydrogen_sulfide))

### `OIL-004` — industrial_gas_explosions
- **DON'T:** DO NOT operate unbarriered electrical circuits or non-intrinsically safe equipment in industrial zones where hydrogen, light hydrocarbons, or evaporated gasoline/ethanol can leak into air.
- **WHEN (Context/Regime):** Industrial environments handling hydrogen, methane, propane, butane, or volatile liquid fuels (evaporated gasoline or ethanol) capable of mixing with air.
- **WHY IT BREAKS:** Without intrinsic safety barriers limiting electrical/thermal energy, stray ignition energy triggers rapid combustion of the premixed fuel-air cloud, producing an industrial gas explosion.
- **PROOF:** Industrial gas explosion mechanism involving hydrogen, natural gas/methane, propane, butane, and evaporated gasoline or ethanol. ([source](https://en.wikipedia.org/wiki/Gas_explosion))

### `OIL-005` — live_leak_intervention_hazards
- **DON'T:** Do NOT strip insulation from, poke with pike poles or hooks, erect scaffolding underneath, or attempt a temporary clamp on a leaking, corroded high-temperature hydrocarbon pipe while the process unit remains online without an isolation valve.
- **WHEN (Context/Regime):** Responding to a hydrocarbon leak on an insulated, high-temperature (e.g., 640°F) refinery line that has no upstream shut-off valve and suspected wall thinning.
- **WHY IT BREAKS:** A corroded pipe wall near failure has minimal mechanical margin; poking or pulling insulation moves the pipe and can puncture the weakened wall directly above workers and scaffolding, causing an immediate uncontrolled release and ignition of hot combustible vapor.
- **PROOF:** US CSB investigation of the August 6, 2012 Chevron Richmond Refinery crude unit fire: operators found a leak on an 8-inch insulated 640°F light gas oil line (Number 4 sidecut) with no shut-off valve to the distillation tower; while keeping the unit running to install a clamp, firefighters used a pike pole and hooks to pull insulation while workers erected scaffolding below, puncturing the thinned pipe and triggering a massive vapor cloud fire. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `OIL-006` — mechanical_integrity_inspection_tracking
- **DON'T:** Do NOT leave a pipe segment uninspected in subsequent turnaround cycles or fail to execute a documented replacement recommendation after enhanced inspection reveals accelerated corrosion thinning.
- **WHEN (Context/Regime):** Tracking piping segments previously flagged with accelerated wall thinning during enhanced corrosion inspections.
- **WHY IT BREAKS:** Dropping a known degraded segment from follow-up inspections and failing to close out replacement recommendations allows progressive wall loss to continue unmonitored until rupture.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: after Chevron's 2002 Salt Lake City failure, an enhanced inspection at Richmond identified accelerated thinning in the exact Number 4 sidecut segment that would fail in 2012 and recommended replacement, yet replacement never occurred and that segment was never inspected again. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `OIL-007` — pipeline_hydraulic_transients
- **DON'T:** DO NOT close pipeline discharge-end valves rapidly under significant fluid flow without surge-damping protection (accumulators, expansion tanks, surge tanks, or blowoff valves).
- **WHEN (Context/Regime):** Flowing liquid (or gas) pipelines operating at significant velocity where an end-of-line valve shuts suddenly or forces an abrupt change in fluid direction.
- **WHY IT BREAKS:** Rapidly arresting fluid momentum converts kinetic energy into a high-amplitude pressure wave (estimated via the Zhukovsky/Joukowsky equation) that propagates along the pipe, exceeding structural wall ratings and causing severe vibration, rupture, or collapse.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) causing severe vibration, pipe rupture, and pipe collapse. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-008` — pipeline_leak_ignition
- **DON'T:** DO NOT operate spark-producing overhead-line electric trains or unisolated ignition sources across corridors traversing damaged natural gas liquid (NGL) pipelines during stagnant or vapor-trapping weather conditions.
- **WHEN (Context/Regime):** Corridors where an undetected leak from a damaged NGL pipeline coincides with unique meteorological conditions that prevent dispersion and allow flammable gas pockets to form along railway lines.
- **WHY IT BREAKS:** Escaped NGL vapors accumulate as an unignited explosive pocket along the ground/rail bed instead of dispersing; electrical arcs from overhead railway catenary lines ignite the trapped gas cloud simultaneously, causing a catastrophic blast wave and thermal flash.
- **PROOF:** 1989 Ufa train disaster (Ulu-Telyak, Kuybyshev Railway): sparks from overhead lines on two passing passenger trains ignited a pooled NGL leak pocket, killing 575 people (one-third instantly, the remainder from severe burns and brain damage) and injuring 800. ([source](https://en.wikipedia.org/wiki/Ufa_train_disaster))

### `OIL-009` — pipelines_and_process_equipment
- **DON'T:** NEVER allow moisture ingress or water-absorbing insulation to remain unsealed on carbon or low-alloy steel process equipment operating between 10 and 350 °F (-12 and 177 °C).
- **WHEN (Context/Regime):** Insulated carbon or low-alloy steel refinery/process equipment at 10-350 °F (-12 to 177 °C) where water can be absorbed or collected alongside oxygen.
- **WHY IT BREAKS:** Water absorbed by or trapped in the insulation contacts the steel surface together with oxygen, driving severe localized external corrosion beneath the insulation.
- **PROOF:** Corrosion under insulation (CUI) in carbon and low-alloy steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-010` — pipelines_and_process_equipment
- **DON'T:** DO NOT assume austenitic stainless steels or duplex stainless steels are immune to corrosion under insulation when operated between 140 and 400 °F (60 and 204 °C).
- **WHEN (Context/Regime):** Insulated austenitic stainless steel or duplex stainless steel equipment operating at 140-400 °F (60-204 °C) with moisture and oxygen access.
- **WHY IT BREAKS:** Water collected in the insulation exposes the underlying alloy surface to aqueous oxygen-driven corrosion, producing severe localized external attack (CUI).
- **PROOF:** Corrosion under insulation (CUI) in austenitic and duplex stainless steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-011` — sour_gas_and_h2s_cracking
- **DON'T:** DO NOT expose stressed piping or equipment carrying H2S sour gas to water without sulfide-stress-cracking (SSC) mitigation.
- **WHEN (Context/Regime):** Piping, wellheads, and gas-handling equipment transporting H2S-containing natural gas (from ppm levels up to tens of percent or 90% H2S) in the presence of liquid water or moisture.
- **WHY IT BREAKS:** Hydrogen sulfide reacts in the presence of water to induce sulfide stress cracking (SSC) in stressed metallic piping and equipment alongside extreme H2S toxicity, causing structural failure.
- **PROOF:** Sulfide stress cracking (SSC) of sour-gas piping and process equipment in the presence of water. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-012` — sour_service_metallurgy
- **DON'T:** NEVER expose susceptible steels or unrated alloys to wet H2S-bearing natural gas or crude oil streams.
- **WHEN (Context/Regime):** Susceptible alloys, especially steels, contacting wet H2S in natural gas or crude oil processing/production environments.
- **WHY IT BREAKS:** Steel reacts with H2S to form metal sulfides (MeS) and atomic hydrogen (H•); because sulfur acts as a hydrogen recombination poison, H• cannot readily recombine into H2 on the metal surface and instead diffuses into the metal matrix, causing hydrogen embrittlement (SSC).
- **PROOF:** Sulfide stress cracking (SSC) via sulfur-poisoned hydrogen recombination in wet H2S service. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-013` — sour_service_metallurgy
- **DON'T:** DO NOT assume ambient or sub-ambient operating temperatures protect wet H2S steel equipment from sulfide stress cracking.
- **WHEN (Context/Regime):** Susceptible steels in wet H2S environments operating at or slightly below ambient temperature.
- **WHY IT BREAKS:** Because sulfide stress cracking is a form of hydrogen embrittlement rather than an elevated-temperature mechanism, alloys are most susceptible to cracking at or slightly below ambient temperature.
- **PROOF:** Maximum susceptibility of Sulfide stress cracking (SSC) at or slightly below ambient temperature. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-014` — sour_service_metallurgy
- **DON'T:** NEVER operate susceptible carbon steel alloys at high temperature and high hydrogen partial pressure, or evaluate that regime using wet-H2S atomic-hydrogen corrosion criteria.
- **WHEN (Context/Regime):** Carbon steel alloys exposed to high temperature and high hydrogen partial pressure.
- **WHY IT BREAKS:** Unlike SSC, High Temperature Hydrogen Attack (HTHA) does not require corrosion-derived atomic hydrogen; hydrogen diffuses into carbon steel and reacts with alloy carbon to form methane, creating internal pressure buildup in metal lattice voids that causes embrittlement and cracking.
- **PROOF:** High Temperature Hydrogen Attack (HTHA) decarburization and methane void-pressure embrittlement in carbon steel. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-015` — stress_corrosion_cracking
- **DON'T:** DO NOT place cold-worked, assembly-stressed, or crevice-loaded ductile metal alloys into elevated-temperature SCC-susceptible chemical service without annealing or surface stress-relief treatment.
- **WHEN (Context/Regime):** Ductile metal alloys retaining residual tensile stresses from fabrication (e.g., cold working), assembly constraints, or crevice loads when operated at elevated temperature in specific corrosive environments.
- **WHY IT BREAKS:** Unrelieved tensile stresses concentrate at crevices or fabrication defects and drive rapid crack propagation once exposed to an SCC-active medium, triggering sudden brittle-like rupture of normally ductile equipment unless relieved by annealing or surface treatments.
- **PROOF:** Residual-stress and crevice-load Stress Corrosion Cracking (SCC) causing premature failure of chemical process equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-016` — stress_corrosion_cracking
- **DON'T:** DO NOT dismiss trace concentrations of active chemical species as benign to stressed alloys, and DO NOT extrapolate pure-metal corrosion immunity to alloyed equipment.
- **WHEN (Context/Regime):** Alloyed chemical process equipment operating under tensile stress at elevated temperature in the presence of small concentrations of environment-specific active chemicals.
- **WHY IT BREAKS:** SCC is highly chemically specific and disproportionately attacks alloys rather than pure metals; even very small concentrations of specific active chemicals initiate rapid, unexpected catastrophic cracking under tensile load.
- **PROOF:** Chemical-specificity and trace-concentration Stress Corrosion Cracking (SCC) vulnerability of alloys relative to pure metals. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-017` — tank_pool_fire_hazards
- **DON'T:** DO NOT allow firefighters or bystanders to remain within range of an open-top storage tank fire burning multi-boiling-point hydrocarbons (crude oil, kerosene, diesel) above a water bottom.
- **WHEN (Context/Regime):** Open-top tank pool fires involving liquid fuel mixtures of diverse-boiling-point chemical species (crude oil, kerosene, some diesel oils) resting over an underlying layer of water.
- **WHY IT BREAKS:** Heat conducted downward through the multi-component fuel eventually superheats and flashes the underlying water layer to steam, triggering an unpredictable, sudden boilover that violently expels burning fuel outward and escalates fire intensity.
- **PROOF:** Industrial boilover phenomenon causing sudden violent expulsion of burning fuel and firefighter/bystander fatalities. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-018` — tank_pool_fire_hazards
- **DON'T:** DO NOT pour or apply water directly onto an active liquid-fuel pool fire.
- **WHEN (Context/Regime):** Any active liquid hydrocarbon pool fire, from industrial open-top fuel fires to small burning oil pans.
- **WHY IT BREAKS:** Water poured onto the burning liquid surface rapidly vaporizes beneath/within the hot fuel layer, causing a slopover that violently ejects blazing fluid and sharply expands the flame plume.
- **PROOF:** Slopover phenomenon (rapid flame growth and sudden expulsion of blazing liquid fuel, analogous to dousing a chip pan fire). ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-019` — tank_pool_fire_hazards
- **DON'T:** DO NOT allow a water layer to remain beneath non-burning viscous fuel whose temperature exceeds the boiling point of water.
- **WHEN (Context/Regime):** Unignited storage tanks or vessels holding viscous fuel above 100 °C (the boiling point of water) sitting on top of a water bottom.
- **WHY IT BREAKS:** Thermal energy from the superheated viscous fuel boils the trapped underlying water layer beneath the high-viscosity liquid cap, producing violent steam-driven frothing and overflow (frothover) even without fire.
- **PROOF:** Frothover phenomenon in heated viscous-fuel vessels and tanks. ([source](https://en.wikipedia.org/wiki/Boilover))

## Tier A — Repeated Empirical Failure Modes & Postmortems (6)

### `OIL-020` — pipeline_cathodic_protection
- **DON'T:** DO NOT rely solely on passive galvanic sacrificial-anode cathodic protection for long steel pipelines; power the protection system with an external DC electrical source.
- **WHEN (Context/Regime):** Long steel fuel or water pipelines where passive sacrificial-anode galvanic voltage is insufficient to polarize the full pipe length.
- **WHY IT BREAKS:** Passive galvanic anodes lack sufficient driving potential and current capacity over long pipeline runs, leaving distant steel segments unprotected against electrochemical corrosion and susceptible forms of stress corrosion cracking.
- **PROOF:** Impressed-current external DC cathodic protection requirement for long steel pipelines where passive galvanic anodes fail to deliver adequate current. ([source](https://en.wikipedia.org/wiki/Cathodic_protection))

### `OIL-021` — pipeline_hydraulic_transients
- **DON'T:** DO NOT assume hydraulic shock is confined to liquids or rely solely on rough Zhukovsky (Joukowsky) estimates instead of the method of characteristics when designing surge protection for critical pipelines.
- **WHEN (Context/Regime):** Gas or liquid pipeline networks subject to sudden valve closures or abrupt flow-direction reversals where accurate transient peak-pressure sizing is required.
- **WHY IT BREAKS:** Gases can also suffer momentum-change pressure waves, and simplified Zhukovsky approximations miss reflected wave interactions captured by the method of characteristics, risking undersized accumulators, surge tanks, or blowoff valves.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) affecting compressible gases as well as liquids, where rough Zhukovsky calculations under-resolve transient dynamics compared to the method of characteristics. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-022` — pipelines_and_process_equipment
- **DON'T:** DO NOT rely on high steady-state operating temperatures to keep insulated refinery or process equipment dry across shutdowns or thermal cycles.
- **WHEN (Context/Regime):** High-temperature insulated refinery and process plant equipment undergoing thermal cycling.
- **WHY IT BREAKS:** During cool-down phases of thermal cycling, moisture condenses back onto the core metal beneath the insulation and corrodes the steel until it is flashed off when the plant returns to operation.
- **PROOF:** Thermal-cycling moisture condensation mechanism in Corrosion under insulation (CUI). ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-023` — sour_service_metallurgy
- **DON'T:** DO NOT deploy H2S-contacting equipment without qualifying materials to the sector-specific sour-service standard (NACE MR0175/ISO 15156 for production; NACE MR0103/ISO17945 for refining).
- **WHEN (Context/Regime):** Equipment exposed to H2S-containing streams in oil and gas production versus oil and gas refining environments.
- **WHY IT BREAKS:** Unqualified alloys in H2S service suffer sulfide corrosion and atomic hydrogen diffusion leading to sulfide stress cracking unless rated under the governing production or refining sour-service standard.
- **PROOF:** NACE MR0175/ISO 15156 and NACE MR0103/ISO17945 sour-service rating requirements for Sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-024` — tank_pool_fire_hazards
- **DON'T:** DO NOT assume a water-immiscible liquid fuel is immune to boilover solely because it lacks a wide multi-species boiling-point mixture.
- **WHEN (Context/Regime):** Pool fires of single-component or narrow-boiling-range water-immiscible liquid fuels sitting over water.
- **WHY IT BREAKS:** While full deep-tank boilover requires diverse boiling points, any water-immiscible liquid fuel over water can still undergo a thin-layer boilover when heat reaches the fuel-water interface.
- **PROOF:** Thin-layer boilover phenomenon arising from any water-immiscible liquid fuel over a water layer. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-025` — welding_and_fabrication_metallurgy
- **DON'T:** DO NOT use oxy-acetylene or other oxy-fuel torches to weld very reactive metals such as titanium; use gas tungsten arc welding (GTAW) instead.
- **WHEN (Context/Regime):** Welding very reactive metals like titanium (as opposed to carbon steel, alloy steels, cast iron, aluminum, or magnesium).
- **WHY IT BREAKS:** Oxy-fuel flames (~3,773 K for acetylene/oxygen) create an unshielded combustion-gas weld pool rather than the inert arc-welded environment required by reactive metals such as titanium, failing to produce sound welds.
- **PROOF:** Supersedence of oxy-acetylene welding by gas tungsten arc welding (GTAW) for very reactive metals such as titanium. ([source](https://en.wikipedia.org/wiki/Oxy%E2%80%93fuel_welding_and_cutting))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (5)

### `OIL-026` — pipeline_emergency_response
- **DON'T:** DO NOT dismiss a sustained loud roar, seismic ground shaking, and >1,000-ft fireball near a large-diameter natural gas transmission line as an earthquake or aircraft crash without immediately checking pipeline rupture indicators.
- **WHEN (Context/Regime):** Emergency response to a sudden loud roar, magnitude ~1.1 ground shock wave, and >1,000-ft fireball in an area traversed by a 30-inch (76 cm) steel natural gas pipeline.
- **WHY IT BREAKS:** High-pressure natural gas pipeline explosions generate seismic shock waves and acoustic signatures indistinguishable to residents and first responders from an earthquake or plane crash, delaying identification as a gas pipeline rupture for nearly an hour.
- **PROOF:** San Bruno pipeline explosion (1-hour misidentification of 30-inch PG&E steel natural gas pipeline rupture). ([source](https://en.wikipedia.org/wiki/San_Bruno_pipeline_explosion))

### `OIL-027` — sour_gas_and_h2s_cracking
- **DON'T:** DO NOT treat "acid gas" and "sour gas" as interchangeable terms or apply CO2-only acid-gas tolerances to H2S-bearing gas streams.
- **WHEN (Context/Regime):** Natural gas streams containing acidic components where CO2-rich gas must be distinguished from H2S-bearing gas (from >4 ppm up to 90% H2S).
- **WHY IT BREAKS:** Although both CO2 and H2S produce acid gas, only H2S defines sour gas; treating an H2S stream under CO2-only acid-gas assumptions overlooks lethal H2S toxicity and sulfide stress cracking in wet steel piping.
- **PROOF:** Sour gas vs. acid gas classification failure: CO2 alone forms an acid gas, whereas sour gas specifically contains hydrogen sulfide (H2S) causing acute toxicity and sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-028` — sour_gas_and_h2s_cracking
- **DON'T:** DO NOT assume natural gas below 100 ppm H2S is "sweet" or exempt from sour-gas controls across all upstream operations and regulatory regimes.
- **WHEN (Context/Regime):** Transitioning between pipeline specs (>100 ppm H2S), upstream Texas Commission on Environmental Quality operations (>24 ppm H2S), and general STP sour-gas criteria (~4 ppm / 5.7 mg/m3 H2S).
- **WHY IT BREAKS:** Regulatory and engineering definitions of sour gas span a 25x range (4 ppm vs 24 ppm vs 100 ppm), so gas meeting a 100 ppm pipeline threshold can still breach 24 ppm upstream emission/permitting rules and >4 ppm sour-gas limits.
- **PROOF:** Divergent sour-gas H2S thresholds: ~4 ppm (5.7 mg/m3) at STP, >24 ppm for TCEQ upstream permitting/controls, and >100 ppm for Texas Railroad Commission sour-gas pipelines (with some Canadian wells reaching 90% H2S). ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-029` — sour_service_metallurgy
- **DON'T:** DO NOT conflate sulfide stress cracking (SSC) with stress corrosion cracking (SCC) during failure analysis or corrosion-control design.
- **WHEN (Context/Regime):** Material selection, root-cause failure analysis, or mitigation engineering for alloys exposed to H2S environments.
- **WHY IT BREAKS:** SSC is a cathodic cracking mechanism driven by atomic hydrogen embrittlement inside the metal matrix, whereas stress corrosion cracking is an anodic cracking mechanism; confusing the two misidentifies the cracking driver.
- **PROOF:** Cathodic hydrogen embrittlement mechanism of Sulfide stress cracking (SSC) vs. anodic Stress corrosion cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-030` — stress_corrosion_cracking
- **DON'T:** DO NOT clear tensile-stressed metal alloys in chemical process service based on a bright, shiny, uncorroded external surface appearance.
- **WHEN (Context/Regime):** Normally ductile metal alloys subjected to tensile stress in chemically specific, only mildly corrosive environments (especially at elevated temperature).
- **WHY IT BREAKS:** SCC-active environments produce minimal general surface corrosion, leaving parts bright and shiny while microscopic cracks grow rapidly through the stressed alloy until sudden catastrophic failure occurs without visible rust warning.
- **PROOF:** Stress corrosion cracking (SCC) undetected-failure trap in bright, shiny alloy equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))
