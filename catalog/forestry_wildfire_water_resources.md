# Wildfire, Forestry, Hydrology & Water Systems — Negative-Space Constraints (`45` verified)

> Fire-suppression fuel loads, levee effect, Flint lead chemistry, subsidence & crown fires  
> **Compressed constraints:** `45` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (27)

### `HYDRO-001` — aquifer_hydrogeology
- **DON'T:** NEVER extract groundwater at pumping rates exceeding an aquifer's equilibrium safe yield (long-term recharge rate).
- **WHEN (Context/Regime):** Municipal or agricultural groundwater pumping regimes drawing from aquifers with insufficient natural or artificial recharge.
- **WHY IT BREAKS:** Pumping beyond equilibrium yield dewaters pore spaces, inducing permanent soil compression and land subsidence while altering soil chemistry and degrading local microclimates and long-term aquifer storage capacity.
- **PROOF:** Aquifer overdrafting failures causing irreversible soil compression, land subsidence, soil chemistry degradation, and loss of aquifer utility. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-002` — aquifer_hydrogeology
- **DON'T:** DO NOT manage long-term groundwater extraction using "safe yield" (long-term recharge rate alone) when surface-water systems depend on the aquifer; cap withdrawals at "sustainable yield" instead.
- **WHEN (Context/Regime):** Permitting indefinite groundwater withdrawals in basins where aquifer levels sustain streams, wetlands, or surface water hydrology.
- **WHY IT BREAKS:** Safe yield ignores surface-water depletion; pumping up to the long-term recharge rate can preserve gross aquifer balance while still inflicting negative hydrological impacts on connected surface water bodies, violating sustainable yield.
- **PROOF:** Hydrogeological distinction between safe yield and sustainable yield in groundwater depletion management where recharge-only caps still cause negative surface-water impacts. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-003` — aquifer_hydrogeology
- **DON'T:** DO NOT design extraction wells or surface-infiltration recharge programs for a confined aquifer as if it were an unconfined aquifer.
- **WHEN (Context/Regime):** Siting groundwater wells or artificial recharge basins across stratified subsurface formations.
- **WHY IT BREAKS:** Confined aquifers are sealed beneath an impermeable aquitard through which water cannot be extracted or recharged vertically from the surface, whereas unconfined aquifers lack an aquitard and behave like borrowed storage that depletes rapidly unless matched by direct natural or artificial recharge.
- **PROOF:** Structural hydrogeological mechanics of aquitard-capped confined aquifers versus unconfined aquifers requiring matched natural or artificial recharge. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-004` — coastal_hydrology
- **DON'T:** NEVER pump freshwater from coastal wells faster than freshwater hydraulic head can oppose denser seawater below.
- **WHEN (Context/Regime):** Coastal freshwater aquifers hydraulically connected to seawater, especially under sea-level rise or hurricane storm surges.
- **WHY IT BREAKS:** Saline water has higher mineral content, making it denser with higher water pressure than freshwater; pumping drops the freshwater level and lowers its pressure, allowing denser saltwater to push inland beneath the freshwater lens.
- **PROOF:** Coastal groundwater hydrology where extraction drawdown reduces freshwater pressure relative to higher-density saline water, causing inland saline encroachment into drinking-water aquifers. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-005` — coastal_hydrology
- **DON'T:** DO NOT cut unbuffered navigation, agricultural, or drainage channels directly from marine waters into coastal freshwater zones.
- **WHEN (Context/Regime):** Low-lying coastal plains with surface channels linking seawater to freshwater basins or coastal aquifers.
- **WHY IT BREAKS:** Open navigation and drainage channels bypass subsurface hydraulic resistance and provide direct low-friction conduits for seawater—amplified by sea-level rise or storm surges—to penetrate inland.
- **PROOF:** Hydrological observations of saltwater intrusion identifying navigation, agricultural, and drainage channels as direct conduits for inland saline movement. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-006` — coastal_hypoxia_hydrology
- **DON'T:** DO NOT permit riverine agricultural and urban nutrient loads to drive dissolved oxygen (DO) in enclosed lakes or coastal basins to <=2 mg O2/L, and NEVER below 0.5 mg O2/L.
- **WHEN (Context/Regime):** Inhabited coastal zones and large enclosed water bodies fed by nutrient-rich rivers.
- **WHY IT BREAKS:** Excess nutrients fuel dense surface productivity whose sinking organic matter is respired at the bottom, stripping dissolved oxygen so aquatic flora and fauna flee at <=2 mg O2/L (hypoxia) and suffer mass mortality below 0.5 mg O2/L (anoxia).
- **PROOF:** Hypoxic and anoxic dead zones in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie (146 dead zones up to 70,000 km2 documented by UNEP in 2004; 405 dead zones worldwide in a 2008 study). ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-007` — cryosphere_carbon_accounting
- **DON'T:** DO NOT omit thawing permafrost biomass emissions from global and regional carbon budgets once sub-active-layer ground exceeds 0 °C (32 °F).
- **WHEN (Context/Regime):** Permafrost zones (soils continuously <0 °C for >=2 years, up to >1,500 m deep) undergoing climate warming beneath the seasonal active layer.
- **WHY IT BREAKS:** Permafrost locks away millennia of undecomposed dead biomass; once temperatures rise above 0 °C, microbial decomposition resumes and releases greenhouse gases in an amplifying climate-change feedback loop.
- **PROOF:** Cryosphere carbon-cycle studies across ~18 million km² of Northern Hemisphere permafrost (15% of exposed Northern Hemisphere land, frozen up to 700,000 years) confirming thaw emissions impact global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-008` — cryosphere_carbon_accounting
- **DON'T:** DO NOT assume a fixed CO2-only or methane-only emission profile when modeling thawing permafrost carbon release.
- **WHEN (Context/Regime):** Carbon-budget modeling of thawing Arctic tundra, subsea sediment, or high-mountain permafrost such as the Tibetan Plateau.
- **WHY IT BREAKS:** Local conditions at the time of thaw determine whether decomposing biomass emits carbon dioxide or methane; ignoring this split misstates radiative forcing and carbon-budget trajectories.
- **PROOF:** Permafrost thaw carbon-cycle research demonstrating that thaw-time conditions govern CO2 vs. methane partitioning and drive major projection uncertainty in global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-009` — dam_safety_ihl
- **DON'T:** NEVER treat impounding dams as ordinary civil targets or omit downstream catastrophic-release protections in conflict and hazard law.
- **WHEN (Context/Regime):** Armed conflict, targeting assessments, or civil-protection planning involving reservoirs, spillways, or hydroelectric impoundments.
- **WHY IT BREAKS:** Destruction or breach triggers a sudden, rapid, uncontrolled release of impounded water that obliterates downstream civilian populations and environments at catastrophic scale.
- **PROOF:** International humanitarian law designation of dams as "installations containing dangerous forces" and the 1975 Banqiao Reservoir Dam and Henan Province multi-dam failure (estimated 171,000 killed, 11 million homeless). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-010` — dryland_soil_hydrology
- **DON'T:** DO NOT strip vegetative cover in dryland watersheds through agricultural tillage, overgrazing, or fuelwood deforestation.
- **WHEN (Context/Regime):** Arid and semi-arid drylands (40-41% of Earth's land area) subject to drought, wind, or intense seasonal flash floods.
- **WHY IT BREAKS:** Because erosion and runoff decrease exponentially with vegetation cover, stripping vegetation drives an exponential surge in topsoil loss—wind and flash floods strip unprotected dry topsoil, exposing infertile subsoils that bake in the sun into an impermeable, unproductive hardpan.
- **PROOF:** 1980s Sahel drought and desertification crisis (alongside desertification across the Gobi Desert/Mongolia and South America, threatening >2 billion dryland inhabitants). ([source](https://en.wikipedia.org/wiki/Desertification))

### `HYDRO-011` — embankment_dam_spillway_capacity
- **DON'T:** Do NOT allow reservoir water to overtop an unprotected earthen embankment dam (never build or operate an earthen dam without spillways sized to keep reservoir level below the embankment crest).
- **WHEN (Context/Regime):** When designing or operating an earthen embankment dam during extreme watershed inflows approaching maximum reservoir elevation.
- **WHY IT BREAKS:** Once reservoir water flows over an unprotected earthen embankment crest, rapid surface erosion cuts down through the fill and almost certainly triggers a catastrophic breach and dam failure.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady explains that no dam can hold all possible simultaneous inflows and that water overtopping an unprotected earthen embankment (such as the 770-foot Oroville Dam) will almost certainly cause a breach and failure, requiring both a service spillway and an emergency spillway. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-012` — emergency_spillway_erosion_control
- **DON'T:** Do NOT discharge an untested, unlined emergency overflow spillway directly onto a natural soil-and-vegetation hillside (especially upslope of critical infrastructure such as electrical transmission towers).
- **WHEN (Context/Regime):** When reservoir elevation exceeds an auxiliary emergency weir crest (e.g., 1 foot above maximum operating level) because service spillway discharges are constrained during extreme storms.
- **WHY IT BREAKS:** Overflow across an unarmored natural hillside strips away the top layer of soil and vegetation and concentrates into narrow channels rather than uniform sheet flow, rapidly accelerating soil and rock erosion into unstable vertical headcuts that incise back toward the weir and threaten adjacent infrastructure.
- **PROOF:** In Practical Engineering's summary of the Oroville Dam forensic report, when Lake Oroville rose over its untested concrete emergency weir onto the natural hillside on February 11, 2017, flow immediately stripped soil and vegetation, channelized, and carved rapidly advancing erosive headcuts threatening adjacent electrical transmission towers. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-013` — eutrophication_water_quality
- **DON'T:** DO NOT discharge nitrogen- or phosphorus-laden agricultural fertilizer runoff or nutrient pollution into slow-flushing freshwater or marine water bodies.
- **WHEN (Context/Regime):** Freshwater lakes, reservoirs, or coastal marine systems receiving agricultural fertilizer or nutrient-polluted drainage.
- **WHY IT BREAKS:** Nitrogen and phosphorus oversupply triggers rapid microscopic unicellular algae and cyanobacteria proliferation (eutrophication), blocking sunlight from reaching submerged organisms, depleting dissolved oxygen, and—in toxin-secreting HABs—poisoning fish and rendering municipal water supplies and fisheries unsafe.
- **PROOF:** Harmful algal bloom (HAB) eutrophication events causing mass fish die-offs, municipal drinking-water cutoffs, and state fishery closures (as well as end-Permian warming-driven blooms that delayed post-extinction biotic recovery). ([source](https://en.wikipedia.org/wiki/Algal_bloom))

### `HYDRO-014` — geotechnical_hydrology
- **DON'T:** DO NOT pump groundwater or petroleum from sedimentary basins at rates that strip pore-pressure support from compressible strata.
- **WHEN (Context/Regime):** Basins underlain by unconsolidated sediments subjected to high-demand groundwater or petroleum extraction.
- **WHY IT BREAKS:** Withdrawing subsurface fluids depressurizes the reservoir and triggers gradual sediment compaction with little or no horizontal movement, permanently dropping the ground surface by up to 9 meters and damaging surface infrastructure.
- **PROOF:** Global geotechnical subsidence records documenting vertical ground sinking of up to 9 meters (30 ft) and hundreds of millions of U.S. dollars in damages from groundwater and petroleum withdrawal. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-015` — geotechnical_hydrology
- **DON'T:** NEVER alter groundwater flow regimes or site heavy surface works above carbonate rock without accounting for subsurface dissolution.
- **WHEN (Context/Regime):** Substrates containing underlying carbonate rock exposed to sustained groundwater circulation or altered drainage.
- **WHY IT BREAKS:** Groundwater dissolves carbonate bedrock from below, removing structural roof support and inducing downward vertical subsidence independent of slope-failure mechanics.
- **PROOF:** Geotechnical and geological subsidence records identifying dissolution of underlying carbonate rock by groundwater as a direct mechanism of vertical surface collapse. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-016` — hydrology_flood_warning
- **DON'T:** NEVER rely on riverine flood-warning assumptions (>6-hour lead time) in washes, dry lakes, depressions, or steep catchments.
- **WHEN (Context/Regime):** Heavy rain from severe thunderstorms, hurricanes, or tropical storms, rapid snow/ice melt, or dam breaches in low-lying washes, rivers, dry lakes, and depressions.
- **WHY IT BREAKS:** Flash floods develop in fewer than six hours between rainfall and flood onset, outrunning standard slow-rise flood warnings, stripping unadapted floodplain vegetation, and burying floodplains under heavy sediment loads.
- **PROOF:** U.S. meteorological hazard statistics showing flash floods (under 6-hour onset) kill more people in an average year than lightning, tornadoes, or hurricanes. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-017` — municipal_water_chemistry
- **DON'T:** NEVER switch a municipal water distribution system containing aging lead pipes to a new river source without applying corrosion inhibitors.
- **WHEN (Context/Regime):** Municipalities with legacy lead plumbing undergoing fiscal-emergency or supply-contract water source transitions.
- **WHY IT BREAKS:** Source water lacking corrosion inhibitors corrodes aging distribution pipes and leaches lead directly into tap water—inflicting irreversible IQ and neurological harm on children—and destabilizes system chemistry linked to deadly Legionnaires' disease outbreaks.
- **PROOF:** 2014-2019 Flint water crisis after emergency manager Darnell Earley switched Flint from Detroit (Lake Huron/Detroit River) water to the Flint River without corrosion control, exposing ~100,000 residents and 6,000-12,000 children to lead and coinciding with a Genesee County Legionnaires' outbreak (12 dead, 87 sickened). ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-018` — reservoir_flood_control_operations
- **DON'T:** Do NOT keep a flood-control reservoir filled to full pool capacity throughout the wet season without retaining an empty flood-buffer reserve volume.
- **WHEN (Context/Regime):** When operating a multi-purpose storage and hydropower reservoir ahead of and during wet-season storm inflows.
- **WHY IT BREAKS:** Without empty reserve capacity to impound sudden upstream storm inflows and meter discharges gradually, incoming floodwaters cannot be buffered, increasing downstream flood damage.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady notes that Lake Oroville must keep a reserve volume empty during the wet season specifically so it can store major upstream floodwaters and release them gradually over time. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-019` — spillway_chute_inspection_and_operation
- **DON'T:** Do NOT continue blind full-gate flood releases after spotting an unusual flow pattern mid-chute on a concrete spillway, and do NOT immediately resume full discharge after discovering chute damage without incremental gate testing.
- **WHEN (Context/Regime):** During active floodwater releases when anomalous surface flow appears partway down a concrete spillway chute while heavy storm inflow remains in the forecast.
- **WHY IT BREAKS:** An unusual mid-chute flow pattern can signal missing concrete slabs and severe subsurface scour undermining the chute; unmonitored full-gate releases rapidly accelerate structural destruction, whereas pausing to inspect and testing gate openings incrementally measures erosion progression while managing reservoir rise.
- **PROOF:** In Practical Engineering's summary of the 600-page forensic report on the February 2017 Oroville Dam Crisis, operators spotted an unusual mid-chute flow pattern on February 7, closed the gates to inspect, discovered missing concrete slabs and a gigantic eroded hole beneath the chute, and then reopened gates incrementally to test how fast erosion would progress. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-020` — urban_stormwater_sewerage
- **DON'T:** DO NOT operate a combined gravity sewer carrying both sanitary sewage and urban stormwater without CSO storage, retention basins, treatment capacity expansion, or sewer separation.
- **WHEN (Context/Regime):** Rainstorms or high-runoff events in combined-sewer catchments where diluted sewage plus surface runoff exceeds treatment-plant capacity or maximum transmission flowrate.
- **WHY IT BREAKS:** Excess stormwater suspends roof, street, and storage-yard pollutants (sediment, heavy metals, organic compounds, animal waste, oil, and grease) and trips relief systems that dump raw human and industrial waste directly into rivers, streams, and coastal waters.
- **PROOF:** Combined Sewer Overflow (CSO) discharges causing beach closures, contaminated shellfish beds unsafe for consumption, and temporary contamination of municipal drinking-water sources. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-021` — urban_stormwater_sewerage
- **DON'T:** DO NOT allow peak stormwater runoff to overload individual tributary branches of a combined sewer system without retention, flow reduction, or green infrastructure.
- **WHEN (Context/Regime):** Exceptionally high surface runoff during large rainstorms entering constrained tributary branches of a gravity combined sewer.
- **WHY IT BREAKS:** Hydraulic overload on an individual tributary branch pressurizes and reverses the gravity line until raw sewage erupts from building input fixtures such as toilets, flooding inhabited buildings with toxic sewage-runoff mixtures.
- **PROOF:** Urban combined-sewer tributary backups during large rainstorms forcing toxic sewage-runoff mixtures out of building fixtures and flooding inhabited interiors. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-022` — wetland_hydrology
- **DON'T:** NEVER drain stagnant water or introduce aerobic conditions into peatland wetlands (bogs, mires, fens, or peat swamp forests).
- **WHEN (Context/Regime):** Histosol peatlands where flooding or stagnant water blocks atmospheric oxygen and Sphagnum moss maintains acidic, slow-decomposition conditions.
- **WHY IT BREAKS:** Stagnant water is the sole barrier keeping oxygen out so annual biomass production exceeds decomposition; draining or aerating peat breaks the equilibrium, accelerates decay of millennial carbon stores (1.5–2.3 m deposits), and flips the sink.
- **PROOF:** Peatland ecosystem studies covering 3.7 million km² (~4 trillion m³ of peat) showing anaerobic, acidic, waterlogged conditions are required to maintain the planet's most efficient carbon sink. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-023` — wetland_hydrology
- **DON'T:** DO NOT parameterize peatland hydrological models with uniform saturated hydraulic conductivity or homogeneous organic-matter values.
- **WHEN (Context/Regime):** Groundwater flow, drainage, or wetland-restoration modeling in bogs, fens, pocosins, and peat swamp forests.
- **WHY IT BREAKS:** Peat exhibits high spatial heterogeneity in organic-matter content and saturated hydraulic conductivity, so uniform-parameter models mispredict local water-table drawdown and oxygen intrusion zones.
- **PROOF:** Empirical peat-soil hydrology findings establishing high spatial heterogeneity in both organic matter content and saturated hydraulic conductivity across histosols. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-024` — wildfire_atmospheric_dynamics
- **DON'T:** DO NOT treat contracting smoke eddies near intense wildfire heat as harmless dust devils or assume vortex hazards require a thunderstorm aloft.
- **WHEN (Context/Regime):** Wildfire fronts combining intense buoyant heat lifting with turbulent fire-generated surface winds.
- **WHY IT BREAKS:** Even without a cloud-base mesocyclone, surface-wind vorticity and rising heat contract eddies into tornado-like vortices that ingest burning debris and combustible gases, rapidly transporting flame and embers.
- **PROOF:** Surface fire-whirl vortices documented in intense wildfires where heat-induced lifting and surface wind turbulence contract into debris- and gas-ingesting columns without a mesocyclone aloft. ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-025` — wildfire_suppression_tactics
- **DON'T:** DO NOT route a wildfire crew downhill toward a river or valley floor when fire on an adjacent slope can cast unseen spot fires ahead of the escape path.
- **WHEN (Context/Regime):** Steep canyon or gulch operations where terrain or smoke blocks line-of-sight down-drainage between a retreating crew and a river safety zone.
- **WHY IT BREAKS:** Unseen spot fires igniting ahead of the descent sever the valley-bottom escape route, trapping the crew in the worst terrain geometry and forcing an exhausted reversal uphill ahead of the advancing main fire.
- **PROOF:** August 5, 1949 Mann Gulch fire (Helena National Forest, Montana), where 16 USFS firefighters descending toward the river to escape a north-facing slope fire were cut off by an unseen spot fire ahead of them. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-026` — wildfire_suppression_tactics
- **DON'T:** NEVER attempt to outrun a wildfire uphill across dry grass when up-canyon winds and slope gradient align.
- **WHEN (Context/Regime):** Steep slopes covered in cured fine fuels (dry grass) with up-gulch winds pushing fire from below.
- **WHY IT BREAKS:** Aligned wind, steep slope, and fast-igniting fine fuels compound fire spread rate far beyond human uphill running speed, inevitably overrunning retreating personnel.
- **PROOF:** 1949 Mann Gulch fire fatality of 12 smokejumpers and 1 ground firefighter overrun while retreating uphill on a dry, grassy south-facing slope under up-gulch winds (Norman Maclean, Young Men and Fire, 1992). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-027` — wildfire_suppression_tactics
- **DON'T:** DO NOT keep fleeing uphill through unburned grass ahead of an overtaking flame front when an emergency escape fire ("the black") can be lit and entered.
- **WHEN (Context/Regime):** Imminent fire overrun on grassy slopes where foot retreat cannot reach a fuel-free rock ridge or barrier before impact.
- **WHY IT BREAKS:** Remaining in continuous unburned grass feeds the oncoming flame front directly over the crew, whereas burning out a fuel-depleted pocket and lying face down in the black removes local combustion fuel so the main flame front divides around the pocket.
- **PROOF:** 1949 Mann Gulch fire: Foreman Wagner Dodge survived unharmed by lighting an emergency escape fire and lying face down in the black while the main fire split and passed around him, whereas crews fleeing uphill in unburned fuel were fatally burned (save two who reached a rock-ridge crack). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

## Tier A — Repeated Empirical Failure Modes & Postmortems (17)

### `HYDRO-028` — coastal_hypoxia_hydrology
- **DON'T:** DO NOT clear watershed forests upstream of nutrient-loaded rivers draining into enclosed lakes or coastal estuaries.
- **WHEN (Context/Regime):** River basins already carrying urban and agricultural nutrient runoff into enclosed seas, bays, or large lakes.
- **WHY IT BREAKS:** Deforestation exacerbates river-borne nutrient delivery into coastal and lake basins, accelerating surface organic matter production whose benthic respiration consumes dissolved oxygen down to hypoxic/anoxic thresholds.
- **PROOF:** Expansion of coastal and lacustrine dead zones since the 1970s in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie where deforestation exacerbated riverine runoff. ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-029` — dam_safety_engineering
- **DON'T:** DO NOT dismiss structural dam or spillway failure as negligible-probability without multi-dam cascade contingency plans.
- **WHEN (Context/Regime):** River systems with aging impoundments, spillways, weirs, or cascading upstream-downstream reservoirs.
- **WHY IT BREAKS:** Although individual failures appear rare locally, over 200 notable failures occurred globally in a single decade (2000–2009), and cascading upstream breaches multiply downstream discharge beyond single-dam design assumptions.
- **PROOF:** Global dam-safety record of more than 200 notable dam failures between 2000 and 2009 worldwide, alongside the 1975 Henan Province failure of Banqiao Reservoir Dam and adjacent dams (171,000 deaths). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-030` — flood_control_levees
- **DON'T:** DO NOT leave earthen riverine or coastal flood-control levees unprotected against floodwater or storm-surge erosion.
- **WHEN (Context/Regime):** Low-lying floodplains and coastal cities protected by artificial fill embankments during extreme flood stages or hurricane storm surges.
- **WHY IT BREAKS:** Earthen levees erode and breach under high-velocity floodwater or surge loading, releasing impounded water into subsided or low-lying urban basins behind the embankment.
- **PROOF:** Catastrophic 2005 Greater New Orleans earthen levee failures during Hurricane Katrina. ([source](https://en.wikipedia.org/wiki/Levee))

### `HYDRO-031` — forestry_ecology
- **DON'T:** DO NOT enforce blanket total wildfire suppression across fire-adapted forest and grassland ecosystems.
- **WHEN (Context/Regime):** Ecosystems containing plant species that evolved with fire and depend on fire effects for growth and reproduction.
- **WHY IT BREAKS:** Suppressing natural fire cycles blocks fire-dependent regeneration while allowing unburned fuels to accumulate; combined with land-use and climate shifts, this drives larger, more severe fires that double natural burned-area baselines and add CO2 climate feedback.
- **PROOF:** Global wildfire assessments showing human wildfire suppression, land-use change, and climate change have doubled global land area burned compared to natural levels. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-032` — forestry_governance
- **DON'T:** NEVER outlaw or displace traditional indigenous cultural burning regimes in fire-evolved landscapes.
- **WHEN (Context/Regime):** Public-land forestry and hazard-reduction planning in North America, Australia, and regions with millennial indigenous burning traditions.
- **WHY IT BREAKS:** Statutory bans on indigenous cultural burns terminated millennia of low-intensity fuel management, forcing governments in the 20th century to reverse prohibition and reintegrate indigenous practices to manage wildfire risk and ecology.
- **PROOF:** 20th-century policy reversals in North America and Australia restoring indigenous cultural burning after colonial bans displaced native fire stewardship. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-033` — forestry_wetland_policy
- **DON'T:** DO NOT extract natural peatland deposits for gardening or commercial horticulture.
- **WHEN (Context/Regime):** Horticultural substrate sourcing and wetland land-use permitting in peat-bearing landscapes.
- **WHY IT BREAKS:** Peat deposits require thousands of years to accumulate 1.5–2.3 m in thickness and preserve irreplaceable pollen and climate records; commercial extraction destroys a millennial carbon sink far faster than regeneration is possible.
- **PROOF:** Statutory bans on horticultural peat extraction enacted to preserve the 3.7 million km² global peatland carbon sink and millennial pollen/climate archives. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-034` — hydrology_flood_warning
- **DON'T:** DO NOT leave natural ice or debris dams—or upstream man-made impoundments—unmonitored above populated floodplains.
- **WHEN (Context/Regime):** Low-lying valleys and floodplains downstream of glacial/ice blockages, debris jams, or man-made dams.
- **WHY IT BREAKS:** Sudden collapse of a natural ice/debris blockage or man-made dam releases impounded water within the sub-6-hour flash-flood window, leaving virtually zero evacuation margin for downstream communities.
- **PROOF:** Johnstown Flood of 1889, a catastrophic flash flood caused by the collapse of a man-made dam. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-035` — municipal_water_chemistry
- **DON'T:** DO NOT dismiss resident complaints about tap-water taste, smell, and discoloration following a municipal source switch without immediate chemical and microbiological testing.
- **WHEN (Context/Regime):** Post-transition municipal water operations when residents report organoleptic anomalies (taste, odor, appearance).
- **WHY IT BREAKS:** Disregarding sensory field reports delays corrosion and contamination detection, multiplying cumulative pediatric lead exposure and escalating a preventable treatment error into a multi-year public-health emergency and criminal liability.
- **PROOF:** 2014-2016 Flint water crisis delay until independent scientific studies confirmed lead contamination, triggering state/federal emergencies (Jan 2016), MDEQ/EPA resignations and firing, return to Detroit/GLWA (30-year contract), and Jan 2021 criminal charges against Gov. Rick Snyder and eight others. ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-036` — tropical_forestry_land_use
- **DON'T:** DO NOT clear humid tropical primary forests for cropland expansion, livestock pasture, or commodity plantations (coffee, palm oil, rubber).
- **WHEN (Context/Regime):** Mature humid tropical rainforests targeted for agricultural conversion, logging, urbanization, or mining.
- **WHY IT BREAKS:** Destroying primary rainforests eliminates critical biodiversity and carbon sequestration capacity, triggers soil erosion, desertification, local climate disruption, and elevated wildfire risk, and rebounds on agriculture itself by intensifying climate risks to global food systems.
- **PROOF:** Loss of 3.8 million hectares of humid tropical primary forest in 2019 (nearly one-third of global tree cover loss), with agriculture accounting for ~90% of global deforestation by 2025 (up from >80% in 2012). ([source](https://en.wikipedia.org/wiki/Deforestation))

### `HYDRO-037` — urban_stormwater_sewerage
- **DON'T:** DO NOT use municipal water drawn from a source contaminated by a combined sewer overflow (CSO) unboiled for drinking, bathing, or washing dishes.
- **WHEN (Context/Regime):** Periods immediately following CSO relief discharges of human and industrial waste into rivers or streams that supply municipal drinking-water intakes.
- **WHY IT BREAKS:** Relief discharges inject raw fecal pathogens, industrial waste, and street-runoff contaminants into raw water sources, temporarily overpowering normal source safety and exposing residents to waterborne illness even through dermal contact or dishware unless boiled.
- **PROOF:** CSO contamination events in municipal water supplies requiring mandatory boil-water orders before bathing or dishwashing. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-038` — wildfire_atmospheric_dynamics
- **DON'T:** DO NOT dismiss extreme wildfire plumes topped by cumulonimbus flammagenitus clouds as incapable of spawning true surface-to-cloud-base tornadoes.
- **WHEN (Context/Regime):** Extreme-intensity wildfires producing pyrocumulonimbus (cumulonimbus flammagenitus) clouds with mesocyclones aloft.
- **WHY IT BREAKS:** While routine fire whirls remain decoupled from cloud bases, extreme fires can build cumulonimbus flammagenitus mesocyclones aloft that drive genuine, intensely rotating tornadic vortices spanning from the surface to the cloud base.
- **PROOF:** Tornadic fire whirls generated by fire-induced cumulonimbus flammagenitus mesocyclones during the 2003 Canberra bushfires, 2018 Carr Fire (California), 2020 Loyalton Fire (California/Nevada), and 2025 Deer Creek Fire (Utah). ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-039` — wildfire_fuel_management
- **DON'T:** NEVER curtail wildfire fuel-mitigation budgets or equipment following wet climatic cycles that precede drought and heat.
- **WHEN (Context/Regime):** Multi-year wet-to-dry climatic oscillations where heavy precipitation grows dense vegetation before hot, dry curing periods.
- **WHY IT BREAKS:** Wet years generate abundant combustible biomass that dries out during subsequent drought and heat waves; cutting mitigation resources leaves continuous cured fuels unreduced, magnifying fire severity and soil/water contamination.
- **PROOF:** Global wildfire severity analyses linking wet fuel-production cycles followed by drought and heat to severe fires exacerbated by curtailment of mitigation budget and equipment funding. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-040` — wildfire_fuel_management
- **DON'T:** DO NOT ignite prescribed or controlled burns without containment lines engineered to hold against local fuel loads and weather shifts.
- **WHEN (Context/Regime):** Prescribed fuel-reduction burns in combustible vegetation near unburned stands or wildland–urban interfaces.
- **WHY IT BREAKS:** Breaching the containment perimeter immediately converts a managed burn into an unplanned, uncontrolled wildfire capable of destroying WUI settlements, contaminating water and soil, and releasing major atmospheric CO2 pulses.
- **PROOF:** Wildfire management records documenting controlled burns transforming into destructive wildfires whenever fire breaches containment lines. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-041` — wildfire_fuel_management
- **DON'T:** DO NOT schedule hazard-reduction prescribed burns during hot peak-fire months when cooler-month burn windows are viable.
- **WHEN (Context/Regime):** Forest fuel reduction, grassland invasive-species control, and seedbed preparation in fire-managed landscapes.
- **WHY IT BREAKS:** Burning outside cooler months elevates fire intensity and escape risk, whereas cooler-month prescribed burns consume excess organic fuel and stimulate tree germination safely.
- **PROOF:** Controlled-burn forestry protocols showing cooler-month burns safely remove accumulated decaying fuel, expose mineral soil for seedling vitality, and restore native grassland species while minimizing escape risk. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-042` — wildland_firefighting_ops
- **DON'T:** NEVER commit wildland fire crews to an escape route whose surrounding terrain blocks direct visual contact with the active fire front.
- **WHEN (Context/Regime):** Active wildfire suppression during unstable weather where sudden wind or weather shifts can rapidly intensify and redirect fire spread.
- **WHY IT BREAKS:** Terrain shielding eliminates crew situational awareness of fire-front speed and flanking direction; when weather shifts abruptly, the fire intensifies and severs the escape corridor before crews detect the closure.
- **PROOF:** Yarnell Hill Fire (June 28–30, 2013, Arizona), where terrain surrounding the escape route obscured the fire front and an extreme weather shift overran and killed 19 Granite Mountain Hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-043` — wildland_firefighting_ops
- **DON'T:** DO NOT operate ground suppression crews in terrain-obscured sectors without verified, functioning radio links to an elevated lookout.
- **WHEN (Context/Regime):** Multi-unit wildland operations relying on a remote lookout to monitor fire behavior invisible from the crew's canyon or escape route.
- **WHY IT BREAKS:** Degraded radio communications break the real-time warning loop between the lookout—who retains line-of-sight—and the ground crew below, preventing timely rerouting before flames overtake the escape path.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, Prescott Fire Department), where radio communication problems compounded terrain-limited situational awareness and only separated lookout Brendan McDonough survived out of 20 hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-044` — wildland_firefighting_ops
- **DON'T:** NEVER draft untrained "impromptu" civilian firefighters on short notice onto active wildland firelines.
- **WHEN (Context/Regime):** Emergency wildland fire staffing shortfalls where authorities consider impressing or recruiting untrained civilians on short notice.
- **WHY IT BREAKS:** Untrained ad-hoc crews lack fireline discipline, escape-route awareness, and operational cohesion, turning sudden wildfire blowups into mass-fatality entrapments.
- **PROOF:** 1933 Griffith Park fire in the Los Angeles area, which killed 29 impromptu civilian firefighters drafted on short notice—the deadliest wildland fire disaster for U.S. firefighters. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `HYDRO-045` — wildfire_crew_human_factors
- **DON'T:** DO NOT expect wildfire crews under imminent overrun panic to obey an unfamiliar counter-intuitive survival tactic (such as entering an escape fire) on ad-hoc verbal command without prior agency training.
- **WHEN (Context/Regime):** High-panic fire entrapments where a crew leader improvises an unfamiliar survival maneuver that requires moving toward or into newly lit fire.
- **WHY IT BREAKS:** Under acute flight panic, untrained personnel misinterpret an improvised escape fire as an added threat or command failure, refuse the order, and default to fatal uphill flight.
- **PROOF:** 1949 Mann Gulch fire: Crew members refused Foreman Wagner Dodge's order to enter his escape fire and kept running to their deaths, prompting the U.S. Forest Service to overhaul firefighter training, safety measures, and fire-behavior science. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))
