# Wildfire, Forestry & Hydrology (`67` constraints)

> Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (38)

### `HYDRO-011` — embankment_dam_spillway_capacity (`PRIMARY`)
- **DON'T:** Do NOT allow reservoir water to overtop an unprotected earthen embankment dam (never build or operate an earthen dam without spillways sized to keep reservoir level below the embankment crest).
- **WHEN:** When designing or operating an earthen embankment dam during extreme watershed inflows approaching maximum reservoir elevation.
- **WHY:** Once reservoir water flows over an unprotected earthen embankment crest, rapid surface erosion cuts down through the fill and almost certainly triggers a catastrophic breach and dam failure.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady explains that no dam can hold all possible simultaneous inflows and that water overtopping an unprotected earthen embankment (such as the 770-foot Oroville Dam) will almost certainly cause a breach and failure, requiring both a service spillway and an emergency spillway. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-012` — emergency_spillway_erosion_control (`PRIMARY`)
- **DON'T:** Do NOT discharge an untested, unlined emergency overflow spillway directly onto a natural soil-and-vegetation hillside (especially upslope of critical infrastructure such as electrical transmission towers).
- **WHEN:** When reservoir elevation exceeds an auxiliary emergency weir crest (e.g., 1 foot above maximum operating level) because service spillway discharges are constrained during extreme storms.
- **WHY:** Overflow across an unarmored natural hillside strips away the top layer of soil and vegetation and concentrates into narrow channels rather than uniform sheet flow, rapidly accelerating soil and rock erosion into unstable vertical headcuts that incise back toward the weir and threaten adjacent infrastructure.
- **PROOF:** In Practical Engineering's summary of the Oroville Dam forensic report, when Lake Oroville rose over its untested concrete emergency weir onto the natural hillside on February 11, 2017, flow immediately stripped soil and vegetation, channelized, and carved rapidly advancing erosive headcuts threatening adjacent electrical transmission towers. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-018` — reservoir_flood_control_operations (`PRIMARY`)
- **DON'T:** Do NOT keep a flood-control reservoir filled to full pool capacity throughout the wet season without retaining an empty flood-buffer reserve volume.
- **WHEN:** When operating a multi-purpose storage and hydropower reservoir ahead of and during wet-season storm inflows.
- **WHY:** Without empty reserve capacity to impound sudden upstream storm inflows and meter discharges gradually, incoming floodwaters cannot be buffered, increasing downstream flood damage.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady notes that Lake Oroville must keep a reserve volume empty during the wet season specifically so it can store major upstream floodwaters and release them gradually over time. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-019` — spillway_chute_inspection_and_operation (`PRIMARY`)
- **DON'T:** Do NOT continue blind full-gate flood releases after spotting an unusual flow pattern mid-chute on a concrete spillway, and do NOT immediately resume full discharge after discovering chute damage without incremental gate testing.
- **WHEN:** During active floodwater releases when anomalous surface flow appears partway down a concrete spillway chute while heavy storm inflow remains in the forecast.
- **WHY:** An unusual mid-chute flow pattern can signal missing concrete slabs and severe subsurface scour undermining the chute; unmonitored full-gate releases rapidly accelerate structural destruction, whereas pausing to inspect and testing gate openings incrementally measures erosion progression while managing reservoir rise.
- **PROOF:** In Practical Engineering's summary of the 600-page forensic report on the February 2017 Oroville Dam Crisis, operators spotted an unusual mid-chute flow pattern on February 7, closed the gates to inspect, discovered missing concrete slabs and a gigantic eroded hole beneath the chute, and then reopened gates incrementally to test how fast erosion would progress. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-046` — flood_control_hydraulics (`PRIMARY`)
- **DON'T:** NEVER design flood-control works solely to shield lower-lying lands without modeling upstream hydraulic damming and backwater flooding.
- **WHEN:** When siting levees, channels, or flood barriers in watersheds with higher-elevation properties upstream of protected lowlands.
- **WHY:** Structures built to protect lower-lying lands can act as a hydraulic dam during heavy storm events, creating a backwater rise that floods upper-lying lands and imposes inverse condemnation liability on state and flood-control districts.
- **PROOF:** Akins v. State of California, 61 Cal. App. 4th 1 (1998): flood control works protecting lower-lying lands created a hydraulic dam and backwater effect that flooded upper-lying lands, yielding inverse condemnation liability for 25 plaintiffs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-047` — levee_gap_closure_planning (`PRIMARY`)
- **DON'T:** DO NOT construct or operate a flood-protection levee with an intentional gap unless an enforceable flood-watch closure plan is in place.
- **WHEN:** When maintaining levee systems containing engineered gaps or openings across territory that relies on the levee for storm flood protection.
- **WHY:** During severe storm events, an unclosed levee gap breaches the entire protective perimeter and inundates the sheltered basin, establishing inverse condemnation liability for the system's operational failure.
- **PROOF:** Akins v. State of California, 61 Cal. App. 4th 1 (1998): liability for flooding in Strawberry Manor was predicated in part on defendants' failure to have a flood watch plan to close a gap built into a levee. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-048` — dam_covenants_and_indentures (`PRIMARY`)
- **DON'T:** NEVER treat a historical dam-maintenance indenture as a personal obligation or extinguished by a prior owner's breach when acquiring dammed land.
- **WHEN:** When acquiring or operating legacy dams governed by recorded indentures specifying ongoing maintenance of a dam and fixed impoundment depth (e.g., 14-20 feet).
- **WHY:** Express depth and dam-maintenance clauses in an indenture can operate as perpetual covenants running with the land, binding successor owners over a century later and remaining enforceable by subsequent landowners despite breaches predating their purchase.
- **PROOF:** Berthal O. Williams and Patricia Williams v. The Indiana Rail Road Company (Ind. Ct. App. 2015): a 1901 indenture requiring a dam and pond depth of 14-20 feet was held a perpetual covenant running with the land that did not cease upon a prior breach. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-049` — dam_downstream_sedimentation_takings (`PRIMARY`)
- **DON'T:** NEVER evaluate upstream storage-dam flow reductions without accounting for downstream river-delta sediment blockage and groundwater rise.
- **WHEN:** When constructing or operating major upstream dams (such as Hoover and Glen Canyon) on sediment-bearing rivers above low-gradient deltas.
- **WHY:** Substantially reducing downstream discharge allows a sediment blockage to accumulate below downstream properties, forcing direct river overflow or elevated groundwater conditions that constitute a Fifth Amendment taking of a permanent flowage easement.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988): reduced Colorado River flows from Hoover Dam and Glen Canyon Dam caused a downstream sediment blockage, river overflow, and elevated groundwater, resulting in a Fifth Amendment taking of plaintiff Jesus Mosqueda's property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-050` — transboundary_water_treaty_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT file cross-border dam or river-flow compensation claims in the U.S. Court of Federal Claims framed as international water-treaty violations.
- **WHEN:** When downstream landowners seek monetary compensation in the Court of Federal Claims for U.S. dam operations affecting treaty-governed international rivers.
- **WHY:** Under 28 U.S.C. § 1502, the Court of Federal Claims lacks jurisdiction over any claim based on a treaty (such as the 1944 U.S.-Mexico Water Treaty), forcing dismissal of treaty-grounded counts while only independent Fifth Amendment takings claims retain jurisdiction.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988, citing Anderson v. United States, 7 Cl. Ct. 341): court held it lacked jurisdiction under 28 U.S.C. § 1502 over claims based on the 1944 U.S.-Mexico Water Treaty, retaining jurisdiction only over alleged Fifth Amendment takings. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-051` — drainage_breach_mitigation_duty (`PRIMARY`)
- **DON'T:** NEVER allow surface water impounded by a third party's illegal berm to destroy crops and carve gullies when trivial self-help ditching can drain it.
- **WHEN:** When an ungraded berm or spoil bank across farmland traps rainwater and the landowner or farm manager can cut relief gaps for minimal time and cost.
- **WHY:** Failing to spend negligible labor and cost (such as 2-3 hours and $3) to cut drainage openings through the obstruction constitutes contributory negligence as a matter of law, capping tort and contract recovery at the mitigation cost ($3) instead of actual crop and gully losses ($3,900).
- **PROOF:** Walker v. Salt Flat Water Co. (Tex. Ct. App. 1933): directed verdict of $3 (instead of $3,900 claimed) was affirmed because the farm manager could have prevented all crop and gully damage by cutting holes in the dirt embankment in 2-3 hours at a maximum cost of $3. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-052` — pipeline_backfill_drainage_impoundment (`PRIMARY`)
- **DON'T:** DO NOT leave excavated trench spoil banked or piled atop a backfilled pipeline trench across cultivated or naturally drained land.
- **WHEN:** When backfilling buried saltwater or water pipeline rights-of-way governed by agreements not to interfere with land cultivation or drainage.
- **WHY:** Mounded trench spoil acts as an unplanned levee that impounds rainfall over crops until hydrostatic head breaches the dirt bank in concentrated flows, cutting deep washes and gullies that permanently damage the land.
- **PROOF:** Walker v. Salt Flat Water Co. (Tex. Ct. App. 1933): leaving dirt banked over a buried saltwater pipeline impounded rainwater, destroyed crops, and broke through in several places to carve deep washes and gullies. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-053` — permanent_land_injury_damages_measure (`PRIMARY`)
- **DON'T:** NEVER pursue surface-estate contamination or physical land-damage verdicts solely on repair-cost estimates without proving diminution in market value.
- **WHEN:** When litigating negligence damage to rural or grazing tracts where the court characterizes the resulting surface-estate injury as permanent.
- **WHY:** Once a court classifies land injury as permanent, diminution in market value replaces cost of repair as the sole legal measure of damages; if the jury finds zero diminution in land value, even a 100% negligence verdict awarding $200,000 in repair costs collapses to a take-nothing judgment.
- **PROOF:** Mieth v. Ranchquest, Inc., 177 S.W.3d 296 (Tex. App. 2005): jury found 100% negligence and awarded $200,000 repair costs, $10,000 exemplary damages, and $88,000 fees, but judgment was rendered for defendants and affirmed because the injury was permanent and the jury found no diminution in land value. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-054` — levee_contract_over_inspection (`PRIMARY`)
- **DON'T:** DO NOT subject flood-control levee contractors to excessive over-inspection that disrupts construction sequencing and operating efficiency.
- **WHEN:** When a public agency administers multi-phase earthen levee construction contracts in alluvial floodplains and drainage districts.
- **WHY:** Even when the agency defeats every claim for defective engineering, differing site conditions, bad faith, spoliation, and nondisclosure of superior knowledge, over-inspection establishes independent equitable-adjustment liability for contractor inefficiencies and extra operating costs.
- **PROOF:** Hardwick Bros. v. United States (Ct. Fed. Cl. 1996): on Phase I of the L-246 Palmer Creek levee project, the court denied all design, site-condition, spoliation, and bad-faith claims but held the Army Corps liable on the contractor's over-inspection claim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-055` — channel_tailings_dumping_and_borrow_pits (`PRIMARY`)
- **DON'T:** NEVER pipe fine-sand aggregate tailings across a light-soil flood levee into the main sediment-bearing channel of an ice-prone river.
- **WHEN:** When operating continuous dredging or aggregate plants beside light-soil levees bordered by deep borrow pits upstream of winter/spring bridge ice.
- **WHY:** Bulldozing a 20-25 foot sand dump that blocks 17% to 85% of the primary channel compounds downstream bridge ice restrictions during spring thaw, overstressing light-soil levee sections weakened by 16-foot-deep parallel borrow pits until the levee breaches and floods adjacent farms.
- **PROOF:** Paulson v. Ford (Neb. 1967): discharging fine sand across a 1918 Platte River levee blocked 17-85% of the east channel; combined with thaw ice at the Leshara bridge a mile south, the levee failed at a 16-ft-deep borrow pit and a jury assessed negligence damages against the operator. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-056` — dam_leakage_recreational_diving_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on statutory or common-law dam-repair duties to establish tort liability for recreational diving injuries while lake water stays above its natural low-water mark.
- **WHEN:** When a swimmer or diver strikes a submerged rock in a dam-impounded lake whose water level is lowered by a leaking dam yet remains above the natural low-water mark.
- **WHY:** Even where dam co-owners know the dam is leaking, know the water level is lower than normal, and know the public swims and dives from their shoreline, summary judgment dismissing statutory repair, common-law maintenance, and failure-to-warn counts can be granted and affirmed.
- **PROOF:** Fish v. Homestead Woolen Mills, Inc. (N.H. 1991): plaintiff suffered a permanent spinal injury diving into Swanzey Lake while the leaking dam held water above the natural low-water mark, and summary judgment for the dam co-owners on all counts was affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-001` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** NEVER extract groundwater at pumping rates exceeding an aquifer's equilibrium safe yield (long-term recharge rate).
- **WHEN:** Municipal or agricultural groundwater pumping regimes drawing from aquifers with insufficient natural or artificial recharge.
- **WHY:** Pumping beyond equilibrium yield dewaters pore spaces, inducing permanent soil compression and land subsidence while altering soil chemistry and degrading local microclimates and long-term aquifer storage capacity.
- **PROOF:** Aquifer overdrafting failures causing irreversible soil compression, land subsidence, soil chemistry degradation, and loss of aquifer utility. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-002` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** DO NOT manage long-term groundwater extraction using "safe yield" (long-term recharge rate alone) when surface-water systems depend on the aquifer; cap withdrawals at "sustainable yield" instead.
- **WHEN:** Permitting indefinite groundwater withdrawals in basins where aquifer levels sustain streams, wetlands, or surface water hydrology.
- **WHY:** Safe yield ignores surface-water depletion; pumping up to the long-term recharge rate can preserve gross aquifer balance while still inflicting negative hydrological impacts on connected surface water bodies, violating sustainable yield.
- **PROOF:** Hydrogeological distinction between safe yield and sustainable yield in groundwater depletion management where recharge-only caps still cause negative surface-water impacts. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-003` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** DO NOT design extraction wells or surface-infiltration recharge programs for a confined aquifer as if it were an unconfined aquifer.
- **WHEN:** Siting groundwater wells or artificial recharge basins across stratified subsurface formations.
- **WHY:** Confined aquifers are sealed beneath an impermeable aquitard through which water cannot be extracted or recharged vertically from the surface, whereas unconfined aquifers lack an aquitard and behave like borrowed storage that depletes rapidly unless matched by direct natural or artificial recharge.
- **PROOF:** Structural hydrogeological mechanics of aquitard-capped confined aquifers versus unconfined aquifers requiring matched natural or artificial recharge. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-004` — coastal_hydrology (`ENCYC`)
- **DON'T:** NEVER pump freshwater from coastal wells faster than freshwater hydraulic head can oppose denser seawater below.
- **WHEN:** Coastal freshwater aquifers hydraulically connected to seawater, especially under sea-level rise or hurricane storm surges.
- **WHY:** Saline water has higher mineral content, making it denser with higher water pressure than freshwater; pumping drops the freshwater level and lowers its pressure, allowing denser saltwater to push inland beneath the freshwater lens.
- **PROOF:** Coastal groundwater hydrology where extraction drawdown reduces freshwater pressure relative to higher-density saline water, causing inland saline encroachment into drinking-water aquifers. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-005` — coastal_hydrology (`ENCYC`)
- **DON'T:** DO NOT cut unbuffered navigation, agricultural, or drainage channels directly from marine waters into coastal freshwater zones.
- **WHEN:** Low-lying coastal plains with surface channels linking seawater to freshwater basins or coastal aquifers.
- **WHY:** Open navigation and drainage channels bypass subsurface hydraulic resistance and provide direct low-friction conduits for seawater—amplified by sea-level rise or storm surges—to penetrate inland.
- **PROOF:** Hydrological observations of saltwater intrusion identifying navigation, agricultural, and drainage channels as direct conduits for inland saline movement. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-006` — coastal_hypoxia_hydrology (`ENCYC`)
- **DON'T:** DO NOT permit riverine agricultural and urban nutrient loads to drive dissolved oxygen (DO) in enclosed lakes or coastal basins to <=2 mg O2/L, and NEVER below 0.5 mg O2/L.
- **WHEN:** Inhabited coastal zones and large enclosed water bodies fed by nutrient-rich rivers.
- **WHY:** Excess nutrients fuel dense surface productivity whose sinking organic matter is respired at the bottom, stripping dissolved oxygen so aquatic flora and fauna flee at <=2 mg O2/L (hypoxia) and suffer mass mortality below 0.5 mg O2/L (anoxia).
- **PROOF:** Hypoxic and anoxic dead zones in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie (146 dead zones up to 70,000 km2 documented by UNEP in 2004; 405 dead zones worldwide in a 2008 study). ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-007` — cryosphere_carbon_accounting (`ENCYC`)
- **DON'T:** DO NOT omit thawing permafrost biomass emissions from global and regional carbon budgets once sub-active-layer ground exceeds 0 °C (32 °F).
- **WHEN:** Permafrost zones (soils continuously <0 °C for >=2 years, up to >1,500 m deep) undergoing climate warming beneath the seasonal active layer.
- **WHY:** Permafrost locks away millennia of undecomposed dead biomass; once temperatures rise above 0 °C, microbial decomposition resumes and releases greenhouse gases in an amplifying climate-change feedback loop.
- **PROOF:** Cryosphere carbon-cycle studies across ~18 million km² of Northern Hemisphere permafrost (15% of exposed Northern Hemisphere land, frozen up to 700,000 years) confirming thaw emissions impact global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-008` — cryosphere_carbon_accounting (`ENCYC`)
- **DON'T:** DO NOT assume a fixed CO2-only or methane-only emission profile when modeling thawing permafrost carbon release.
- **WHEN:** Carbon-budget modeling of thawing Arctic tundra, subsea sediment, or high-mountain permafrost such as the Tibetan Plateau.
- **WHY:** Local conditions at the time of thaw determine whether decomposing biomass emits carbon dioxide or methane; ignoring this split misstates radiative forcing and carbon-budget trajectories.
- **PROOF:** Permafrost thaw carbon-cycle research demonstrating that thaw-time conditions govern CO2 vs. methane partitioning and drive major projection uncertainty in global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-009` — dam_safety_ihl (`ENCYC`)
- **DON'T:** NEVER treat impounding dams as ordinary civil targets or omit downstream catastrophic-release protections in conflict and hazard law.
- **WHEN:** Armed conflict, targeting assessments, or civil-protection planning involving reservoirs, spillways, or hydroelectric impoundments.
- **WHY:** Destruction or breach triggers a sudden, rapid, uncontrolled release of impounded water that obliterates downstream civilian populations and environments at catastrophic scale.
- **PROOF:** International humanitarian law designation of dams as "installations containing dangerous forces" and the 1975 Banqiao Reservoir Dam and Henan Province multi-dam failure (estimated 171,000 killed, 11 million homeless). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-010` — dryland_soil_hydrology (`ENCYC`)
- **DON'T:** DO NOT strip vegetative cover in dryland watersheds through agricultural tillage, overgrazing, or fuelwood deforestation.
- **WHEN:** Arid and semi-arid drylands (40-41% of Earth's land area) subject to drought, wind, or intense seasonal flash floods.
- **WHY:** Because erosion and runoff decrease exponentially with vegetation cover, stripping vegetation drives an exponential surge in topsoil loss—wind and flash floods strip unprotected dry topsoil, exposing infertile subsoils that bake in the sun into an impermeable, unproductive hardpan.
- **PROOF:** 1980s Sahel drought and desertification crisis (alongside desertification across the Gobi Desert/Mongolia and South America, threatening >2 billion dryland inhabitants). ([source](https://en.wikipedia.org/wiki/Desertification))

### `HYDRO-013` — eutrophication_water_quality (`ENCYC`)
- **DON'T:** DO NOT discharge nitrogen- or phosphorus-laden agricultural fertilizer runoff or nutrient pollution into slow-flushing freshwater or marine water bodies.
- **WHEN:** Freshwater lakes, reservoirs, or coastal marine systems receiving agricultural fertilizer or nutrient-polluted drainage.
- **WHY:** Nitrogen and phosphorus oversupply triggers rapid microscopic unicellular algae and cyanobacteria proliferation (eutrophication), blocking sunlight from reaching submerged organisms, depleting dissolved oxygen, and—in toxin-secreting HABs—poisoning fish and rendering municipal water supplies and fisheries unsafe.
- **PROOF:** Harmful algal bloom (HAB) eutrophication events causing mass fish die-offs, municipal drinking-water cutoffs, and state fishery closures (as well as end-Permian warming-driven blooms that delayed post-extinction biotic recovery). ([source](https://en.wikipedia.org/wiki/Algal_bloom))

### `HYDRO-014` — geotechnical_hydrology (`ENCYC`)
- **DON'T:** DO NOT pump groundwater or petroleum from sedimentary basins at rates that strip pore-pressure support from compressible strata.
- **WHEN:** Basins underlain by unconsolidated sediments subjected to high-demand groundwater or petroleum extraction.
- **WHY:** Withdrawing subsurface fluids depressurizes the reservoir and triggers gradual sediment compaction with little or no horizontal movement, permanently dropping the ground surface by up to 9 meters and damaging surface infrastructure.
- **PROOF:** Global geotechnical subsidence records documenting vertical ground sinking of up to 9 meters (30 ft) and hundreds of millions of U.S. dollars in damages from groundwater and petroleum withdrawal. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-015` — geotechnical_hydrology (`ENCYC`)
- **DON'T:** NEVER alter groundwater flow regimes or site heavy surface works above carbonate rock without accounting for subsurface dissolution.
- **WHEN:** Substrates containing underlying carbonate rock exposed to sustained groundwater circulation or altered drainage.
- **WHY:** Groundwater dissolves carbonate bedrock from below, removing structural roof support and inducing downward vertical subsidence independent of slope-failure mechanics.
- **PROOF:** Geotechnical and geological subsidence records identifying dissolution of underlying carbonate rock by groundwater as a direct mechanism of vertical surface collapse. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-016` — hydrology_flood_warning (`ENCYC`)
- **DON'T:** NEVER rely on riverine flood-warning assumptions (>6-hour lead time) in washes, dry lakes, depressions, or steep catchments.
- **WHEN:** Heavy rain from severe thunderstorms, hurricanes, or tropical storms, rapid snow/ice melt, or dam breaches in low-lying washes, rivers, dry lakes, and depressions.
- **WHY:** Flash floods develop in fewer than six hours between rainfall and flood onset, outrunning standard slow-rise flood warnings, stripping unadapted floodplain vegetation, and burying floodplains under heavy sediment loads.
- **PROOF:** U.S. meteorological hazard statistics showing flash floods (under 6-hour onset) kill more people in an average year than lightning, tornadoes, or hurricanes. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-017` — municipal_water_chemistry (`ENCYC`)
- **DON'T:** NEVER switch a municipal water distribution system containing aging lead pipes to a new river source without applying corrosion inhibitors.
- **WHEN:** Municipalities with legacy lead plumbing undergoing fiscal-emergency or supply-contract water source transitions.
- **WHY:** Source water lacking corrosion inhibitors corrodes aging distribution pipes and leaches lead directly into tap water—inflicting irreversible IQ and neurological harm on children—and destabilizes system chemistry linked to deadly Legionnaires' disease outbreaks.
- **PROOF:** 2014-2019 Flint water crisis after emergency manager Darnell Earley switched Flint from Detroit (Lake Huron/Detroit River) water to the Flint River without corrosion control, exposing ~100,000 residents and 6,000-12,000 children to lead and coinciding with a Genesee County Legionnaires' outbreak (12 dead, 87 sickened). ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-020` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT operate a combined gravity sewer carrying both sanitary sewage and urban stormwater without CSO storage, retention basins, treatment capacity expansion, or sewer separation.
- **WHEN:** Rainstorms or high-runoff events in combined-sewer catchments where diluted sewage plus surface runoff exceeds treatment-plant capacity or maximum transmission flowrate.
- **WHY:** Excess stormwater suspends roof, street, and storage-yard pollutants (sediment, heavy metals, organic compounds, animal waste, oil, and grease) and trips relief systems that dump raw human and industrial waste directly into rivers, streams, and coastal waters.
- **PROOF:** Combined Sewer Overflow (CSO) discharges causing beach closures, contaminated shellfish beds unsafe for consumption, and temporary contamination of municipal drinking-water sources. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-021` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT allow peak stormwater runoff to overload individual tributary branches of a combined sewer system without retention, flow reduction, or green infrastructure.
- **WHEN:** Exceptionally high surface runoff during large rainstorms entering constrained tributary branches of a gravity combined sewer.
- **WHY:** Hydraulic overload on an individual tributary branch pressurizes and reverses the gravity line until raw sewage erupts from building input fixtures such as toilets, flooding inhabited buildings with toxic sewage-runoff mixtures.
- **PROOF:** Urban combined-sewer tributary backups during large rainstorms forcing toxic sewage-runoff mixtures out of building fixtures and flooding inhabited interiors. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-022` — wetland_hydrology (`ENCYC`)
- **DON'T:** NEVER drain stagnant water or introduce aerobic conditions into peatland wetlands (bogs, mires, fens, or peat swamp forests).
- **WHEN:** Histosol peatlands where flooding or stagnant water blocks atmospheric oxygen and Sphagnum moss maintains acidic, slow-decomposition conditions.
- **WHY:** Stagnant water is the sole barrier keeping oxygen out so annual biomass production exceeds decomposition; draining or aerating peat breaks the equilibrium, accelerates decay of millennial carbon stores (1.5–2.3 m deposits), and flips the sink.
- **PROOF:** Peatland ecosystem studies covering 3.7 million km² (~4 trillion m³ of peat) showing anaerobic, acidic, waterlogged conditions are required to maintain the planet's most efficient carbon sink. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-023` — wetland_hydrology (`ENCYC`)
- **DON'T:** DO NOT parameterize peatland hydrological models with uniform saturated hydraulic conductivity or homogeneous organic-matter values.
- **WHEN:** Groundwater flow, drainage, or wetland-restoration modeling in bogs, fens, pocosins, and peat swamp forests.
- **WHY:** Peat exhibits high spatial heterogeneity in organic-matter content and saturated hydraulic conductivity, so uniform-parameter models mispredict local water-table drawdown and oxygen intrusion zones.
- **PROOF:** Empirical peat-soil hydrology findings establishing high spatial heterogeneity in both organic matter content and saturated hydraulic conductivity across histosols. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-024` — wildfire_atmospheric_dynamics (`ENCYC`)
- **DON'T:** DO NOT treat contracting smoke eddies near intense wildfire heat as harmless dust devils or assume vortex hazards require a thunderstorm aloft.
- **WHEN:** Wildfire fronts combining intense buoyant heat lifting with turbulent fire-generated surface winds.
- **WHY:** Even without a cloud-base mesocyclone, surface-wind vorticity and rising heat contract eddies into tornado-like vortices that ingest burning debris and combustible gases, rapidly transporting flame and embers.
- **PROOF:** Surface fire-whirl vortices documented in intense wildfires where heat-induced lifting and surface wind turbulence contract into debris- and gas-ingesting columns without a mesocyclone aloft. ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-025` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** DO NOT route a wildfire crew downhill toward a river or valley floor when fire on an adjacent slope can cast unseen spot fires ahead of the escape path.
- **WHEN:** Steep canyon or gulch operations where terrain or smoke blocks line-of-sight down-drainage between a retreating crew and a river safety zone.
- **WHY:** Unseen spot fires igniting ahead of the descent sever the valley-bottom escape route, trapping the crew in the worst terrain geometry and forcing an exhausted reversal uphill ahead of the advancing main fire.
- **PROOF:** August 5, 1949 Mann Gulch fire (Helena National Forest, Montana), where 16 USFS firefighters descending toward the river to escape a north-facing slope fire were cut off by an unseen spot fire ahead of them. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-026` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** NEVER attempt to outrun a wildfire uphill across dry grass when up-canyon winds and slope gradient align.
- **WHEN:** Steep slopes covered in cured fine fuels (dry grass) with up-gulch winds pushing fire from below.
- **WHY:** Aligned wind, steep slope, and fast-igniting fine fuels compound fire spread rate far beyond human uphill running speed, inevitably overrunning retreating personnel.
- **PROOF:** 1949 Mann Gulch fire fatality of 12 smokejumpers and 1 ground firefighter overrun while retreating uphill on a dry, grassy south-facing slope under up-gulch winds (Norman Maclean, Young Men and Fire, 1992). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-027` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** DO NOT keep fleeing uphill through unburned grass ahead of an overtaking flame front when an emergency escape fire ("the black") can be lit and entered.
- **WHEN:** Imminent fire overrun on grassy slopes where foot retreat cannot reach a fuel-free rock ridge or barrier before impact.
- **WHY:** Remaining in continuous unburned grass feeds the oncoming flame front directly over the crew, whereas burning out a fuel-depleted pocket and lying face down in the black removes local combustion fuel so the main flame front divides around the pocket.
- **PROOF:** 1949 Mann Gulch fire: Foreman Wagner Dodge survived unharmed by lighting an emergency escape fire and lying face down in the black while the main fire split and passed around him, whereas crews fleeing uphill in unburned fuel were fatally burned (save two who reached a rock-ridge crack). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

## Tier A — Empirical Failure Modes & Postmortems (28)

### `HYDRO-057` — urban_flood_bgi_optimization (`PRIMARY`)
- **DON'T:** NEVER optimize urban Blue-Green Infrastructure placement and sizing against a single extreme rainstorm return period such as T=100 years.
- **WHEN:** When sizing and spatially allocating urban Blue-Green Infrastructure (BGI) using distributed hydrodynamic models and genetic algorithms (NSGA-II) under damage-cost or benefit-cost objectives.
- **WHY:** Spatial layouts and combined capacities tuned solely to a 100-year storm overfit one extreme runoff regime and perform poorly across shorter, more frequent return periods (10- to 50-year storms), severely degrading Median Risk Difference, Maximum Risk Difference, and Area Under Pareto Front compared to multi-return-period composite optimization.
- **PROOF:** "Robust blue-green urban flood risk management optimised with a genetic algorithm for multiple rainstorm return periods" (arXiv:2502.12174v2) showed that 100-year-optimized BGI designs perform poorly at shorter return periods, whereas composite optimization across T={10, 20, 30, 50, 100} years using DDC and EAD improved MedRD by 22% and AUPF by 73% at T=20 and MaxRD by 23% at T=50. ([source](http://arxiv.org/abs/2502.12174v2))

### `HYDRO-058` — ahp_flood_risk_mapping (`PRIMARY`)
- **DON'T:** DO NOT evaluate Analytic Hierarchy Process (AHP) flood risk judgment matrices directly at the individual pixel level.
- **WHEN:** When constructing multi-criteria AHP flood risk estimation models where expert judgment matrices assign relative weights across basin risk indicators.
- **WHY:** Pixel-based AHP models fluctuate intensively when judgment matrix definitions change, making flood risk maps fragile to subjective weight perturbations; aggregating indicators within sub-watersheds delimited via multiple flow direction (MFD) stabilizes model sensitivity and raises both correct ratio and fit ratio.
- **PROOF:** "Evaluating the weight sensitivity in AHP-based flood risk estimation models" (arXiv:2107.13368v1), validated against July 2020 remote-sensing flood areas in the Chaohu basin, Anhui province, China, found intensive sensitivity in pixel-based AHP while MFD sub-watershed AHP increased correct ratio by >35% and fit ratio by >5%. ([source](http://arxiv.org/abs/2107.13368v1))

### `HYDRO-059` — watershed_zonal_flood_modeling (`PRIMARY`)
- **DON'T:** DO NOT aggregate runoff-converging terrain indicators (slope and distance from stream) using pixel-local values instead of sub-watershed maximum zonal statistics.
- **WHEN:** When estimating flood disaster risk across basins where upland surface runoff converges downslope toward stream networks.
- **WHY:** Pixel-level indicators evaluate each cell independently and fail to capture the physical threat propagated by neighboring runoff-contributing source cells within the same drainage unit; constraining stream-distance and slope via Multiple Flow Direction (MFD) sub-watershed maximum zonal statistics captures upstream convergence and sharply increases flood-extent accuracy.
- **PROOF:** "An extended watershed-based zonal statistical AHP model for flood risk estimation: Constraining runoff converging related indicators by sub-watersheds" (arXiv:2107.02043v1) showed MFD sub-watershed maximum zonal statistics improved correct ratio from 67% to 83% (validation 1) and 23% to 60% (validation 2) over pixel-based AHP in the Chaohu basin. ([source](http://arxiv.org/abs/2107.02043v1))

### `HYDRO-060` — flash_flood_ml_susceptibility (`PRIMARY`)
- **DON'T:** NEVER model flash flood susceptibility using pixel-independent tabular ML classifiers (RF, XGBoost, LightGBM) in topographically connected river basins.
- **WHEN:** When mapping flash flood susceptibility at fine resolution (e.g., 30 m environmental layers) across mountainous or valley-routed drainage networks.
- **WHY:** Tabular pixel-based classifiers treat every grid cell independently and discard the hydrological routing fact that upstream flooding propagates hazard downstream along valley networks; encoding directed watershed connectivity in a Graph Neural Network yields a +0.097 AUC gain over pixel-based ensembles.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1), evaluated over 460 sub-watersheds, 1,700 directed edges, and 3,000 Sentinel-1 SAR events (2018-2023), showed GraphSAGE achieved AUC = 0.978 +/- 0.017 vs. 0.881 for the best pixel-based baseline. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-061` — hydrological_model_validation (`PRIMARY`)
- **DON'T:** NEVER use random train-test splits to benchmark spatial flash flood susceptibility models across connected watersheds.
- **WHEN:** When cross-validating ML or GNN flood susceptibility models built from multi-basin remote-sensing flood inventories and spatial environmental covariates.
- **WHY:** Spatial autocorrelation and shared basin hydrology between neighboring training and test samples leak target signal across random splits, inflating reported AUC by 5 to 15 percentage points and masking generalization failures on unseen basins that leave-one-basin-out spatial cross-validation exposes.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) reports that random splits inflate AUC by 5-15% relative to leave-one-basin-out spatial cross-validation. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-062` — flood_uncertainty_quantification (`PRIMARY`)
- **DON'T:** DO NOT assume nominal 90% conformal prediction coverage holds uniformly inside high-risk flood zones when ground-truth labels come from Sentinel-1 SAR inventories.
- **WHEN:** When using conformal prediction intervals from SAR-trained flood susceptibility models to quantify risk for critical infrastructure such as highways, bridges, and hydro installations.
- **WHY:** Marginal conformal guarantees do not prevent conditional under-coverage when Sentinel-1 SAR flood detection errors concentrate in complex terrain or high-hazard corridors; SAR label noise degrades empirical coverage in high-risk zones to 45-59% despite an 82.9% overall test-set coverage.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) found that a 90% conformal predictor achieved 82.9% empirical coverage on the held-out 2023 test set but dropped to 45-59% coverage in high-risk zones due to SAR label noise. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-063` — streamflow_forecasting_transfer (`PRIMARY`)
- **DON'T:** NEVER deploy a data-driven streamflow forecasting model trained solely on historical reanalysis inputs directly onto operational NWP weather forecasts without forecast-domain fine-tuning.
- **WHEN:** When running recurrent global streamflow models (e.g., LSTMs) in operational flood-preparedness pipelines across 1- to 10-day forecast lead times.
- **WHY:** Operational weather forecasts (e.g., ECMWF HRES, GraphCast) exhibit growing bias, dispersion, and error structure across lead times that are absent from historical reanalysis data; without two-stage transfer learning and mixed fine-tuning, this covariate shift causes forecast skill to decay rapidly with lead time.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1), benchmarked across 2,099 test basins (2021-2023), documents progressive lead-time skill degradation when reanalysis-trained models are driven by operational forecasts, mitigated by two-stage transfer learning and mixed fine-tuning. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-064` — streamflow_forecast_window_encoding (`PRIMARY`)
- **DON'T:** DO NOT feed a single scalar forecast lead time uniformly across the entire temporal input window of a recurrent streamflow model.
- **WHEN:** When conditioning sequence models (e.g., LSTMs with long historical lookback windows such as 424 days) on multi-day operational meteorological forecasts.
- **WHY:** Replicating a single forecast lead time across the full input sequence destroys lead-aware temporal alignment and severely degrades long-horizon skill; even with identical trained weights, this input-protocol flaw cuts LT10 median KGE' nearly in half (from 0.34 to 0.18).
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) proved that identical model weights yield LT10 median KGE' of 0.18 vs. 0.34 solely depending on how forecasts are fed into the input window, revealing that much of AIFL's reported lead-time decay was an input-protocol artifact. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-065` — extreme_flood_probabilistic_forecasting (`PRIMARY`)
- **DON'T:** DO NOT rely on deterministic LSTM streamflow baselines or single-seed unweighted ensemble runs to issue warnings for rare (>=10-year return period) floods.
- **WHEN:** When forecasting extreme flood return periods (10-year and larger events) using neural hydrological models trained across large multi-basin datasets.
- **WHY:** Deterministic point forecasts provide no predictive uncertainty and underperform fair-CRPS latent-noise ensembles across all lead times; meanwhile, unweighted probabilistic training leaves rare-flood detection sensitive to initialization seed, requiring explicit tail-weighted objectives to improve >=10-year flood skill.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) across 2,099 test basins and three seeds showed probabilistic KNOU-Flood outperformed deterministic baselines across LT1-LT10 (median KGE' 0.48 vs. 0.34 at LT10), while rare-flood skill depended on random seed unless a tail-weighted variant was applied for >=10-year events. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-066` — flood_insurance_climate_horizons (`PRIMARY`)
- **DON'T:** NEVER price or stress-test 1-to-5-year flood insurance contracts using only sub-annual seasonal forecasts or multidecadal climate projections.
- **WHEN:** When structuring, pricing, or stress-testing financial instruments and flood insurance portfolios with 1-to-5-year fiscal horizons.
- **WHY:** Seasonal forecasts cover only months and cannot represent multi-year clustering, while multidecadal projections smooth out or misalign with interannual-to-decadal climate variability, leaving 1-to-5-year portfolios blind to nonstationary regime-driven flood risk.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) highlights the critical modeling gap between months-long seasonal forecasts and multidecadal projections for 1-to-5-year flood coverage contracts across >100 Mississippi River Basin sites. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-067` — multisite_cascading_flood_risk (`PRIMARY`)
- **DON'T:** DO NOT model site-level flood frequency, intensity, and duration independently when assessing geographic diversification in multi-asset flood portfolios.
- **WHEN:** When simulating portfolio-scale flood losses across multiple gauges, assets, or regions within an interconnected river basin.
- **WHY:** Interannual climate variability drives synchronous spatiotemporal flood clustering across sites; simulating multivariate flood frequency, intensity, and duration independently per site erases cascading cross-site correlations, overstates diversification benefits, and underestimates correlated portfolio tail losses.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) demonstrated across >100 Mississippi River Basin sites that large-scale climate drivers produce spatiotemporally coherent, cascading flood clusters that challenge asset diversification. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-028` — coastal_hypoxia_hydrology (`ENCYC`)
- **DON'T:** DO NOT clear watershed forests upstream of nutrient-loaded rivers draining into enclosed lakes or coastal estuaries.
- **WHEN:** River basins already carrying urban and agricultural nutrient runoff into enclosed seas, bays, or large lakes.
- **WHY:** Deforestation exacerbates river-borne nutrient delivery into coastal and lake basins, accelerating surface organic matter production whose benthic respiration consumes dissolved oxygen down to hypoxic/anoxic thresholds.
- **PROOF:** Expansion of coastal and lacustrine dead zones since the 1970s in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie where deforestation exacerbated riverine runoff. ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-029` — dam_safety_engineering (`ENCYC`)
- **DON'T:** DO NOT dismiss structural dam or spillway failure as negligible-probability without multi-dam cascade contingency plans.
- **WHEN:** River systems with aging impoundments, spillways, weirs, or cascading upstream-downstream reservoirs.
- **WHY:** Although individual failures appear rare locally, over 200 notable failures occurred globally in a single decade (2000–2009), and cascading upstream breaches multiply downstream discharge beyond single-dam design assumptions.
- **PROOF:** Global dam-safety record of more than 200 notable dam failures between 2000 and 2009 worldwide, alongside the 1975 Henan Province failure of Banqiao Reservoir Dam and adjacent dams (171,000 deaths). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-030` — flood_control_levees (`ENCYC`)
- **DON'T:** DO NOT leave earthen riverine or coastal flood-control levees unprotected against floodwater or storm-surge erosion.
- **WHEN:** Low-lying floodplains and coastal cities protected by artificial fill embankments during extreme flood stages or hurricane storm surges.
- **WHY:** Earthen levees erode and breach under high-velocity floodwater or surge loading, releasing impounded water into subsided or low-lying urban basins behind the embankment.
- **PROOF:** Catastrophic 2005 Greater New Orleans earthen levee failures during Hurricane Katrina. ([source](https://en.wikipedia.org/wiki/Levee))

### `HYDRO-031` — forestry_ecology (`ENCYC`)
- **DON'T:** DO NOT enforce blanket total wildfire suppression across fire-adapted forest and grassland ecosystems.
- **WHEN:** Ecosystems containing plant species that evolved with fire and depend on fire effects for growth and reproduction.
- **WHY:** Suppressing natural fire cycles blocks fire-dependent regeneration while allowing unburned fuels to accumulate; combined with land-use and climate shifts, this drives larger, more severe fires that double natural burned-area baselines and add CO2 climate feedback.
- **PROOF:** Global wildfire assessments showing human wildfire suppression, land-use change, and climate change have doubled global land area burned compared to natural levels. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-032` — forestry_governance (`ENCYC`)
- **DON'T:** NEVER outlaw or displace traditional indigenous cultural burning regimes in fire-evolved landscapes.
- **WHEN:** Public-land forestry and hazard-reduction planning in North America, Australia, and regions with millennial indigenous burning traditions.
- **WHY:** Statutory bans on indigenous cultural burns terminated millennia of low-intensity fuel management, forcing governments in the 20th century to reverse prohibition and reintegrate indigenous practices to manage wildfire risk and ecology.
- **PROOF:** 20th-century policy reversals in North America and Australia restoring indigenous cultural burning after colonial bans displaced native fire stewardship. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-033` — forestry_wetland_policy (`ENCYC`)
- **DON'T:** DO NOT extract natural peatland deposits for gardening or commercial horticulture.
- **WHEN:** Horticultural substrate sourcing and wetland land-use permitting in peat-bearing landscapes.
- **WHY:** Peat deposits require thousands of years to accumulate 1.5–2.3 m in thickness and preserve irreplaceable pollen and climate records; commercial extraction destroys a millennial carbon sink far faster than regeneration is possible.
- **PROOF:** Statutory bans on horticultural peat extraction enacted to preserve the 3.7 million km² global peatland carbon sink and millennial pollen/climate archives. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-034` — hydrology_flood_warning (`ENCYC`)
- **DON'T:** DO NOT leave natural ice or debris dams—or upstream man-made impoundments—unmonitored above populated floodplains.
- **WHEN:** Low-lying valleys and floodplains downstream of glacial/ice blockages, debris jams, or man-made dams.
- **WHY:** Sudden collapse of a natural ice/debris blockage or man-made dam releases impounded water within the sub-6-hour flash-flood window, leaving virtually zero evacuation margin for downstream communities.
- **PROOF:** Johnstown Flood of 1889, a catastrophic flash flood caused by the collapse of a man-made dam. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-035` — municipal_water_chemistry (`ENCYC`)
- **DON'T:** DO NOT dismiss resident complaints about tap-water taste, smell, and discoloration following a municipal source switch without immediate chemical and microbiological testing.
- **WHEN:** Post-transition municipal water operations when residents report organoleptic anomalies (taste, odor, appearance).
- **WHY:** Disregarding sensory field reports delays corrosion and contamination detection, multiplying cumulative pediatric lead exposure and escalating a preventable treatment error into a multi-year public-health emergency and criminal liability.
- **PROOF:** 2014-2016 Flint water crisis delay until independent scientific studies confirmed lead contamination, triggering state/federal emergencies (Jan 2016), MDEQ/EPA resignations and firing, return to Detroit/GLWA (30-year contract), and Jan 2021 criminal charges against Gov. Rick Snyder and eight others. ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-036` — tropical_forestry_land_use (`ENCYC`)
- **DON'T:** DO NOT clear humid tropical primary forests for cropland expansion, livestock pasture, or commodity plantations (coffee, palm oil, rubber).
- **WHEN:** Mature humid tropical rainforests targeted for agricultural conversion, logging, urbanization, or mining.
- **WHY:** Destroying primary rainforests eliminates critical biodiversity and carbon sequestration capacity, triggers soil erosion, desertification, local climate disruption, and elevated wildfire risk, and rebounds on agriculture itself by intensifying climate risks to global food systems.
- **PROOF:** Loss of 3.8 million hectares of humid tropical primary forest in 2019 (nearly one-third of global tree cover loss), with agriculture accounting for ~90% of global deforestation by 2025 (up from >80% in 2012). ([source](https://en.wikipedia.org/wiki/Deforestation))

### `HYDRO-037` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT use municipal water drawn from a source contaminated by a combined sewer overflow (CSO) unboiled for drinking, bathing, or washing dishes.
- **WHEN:** Periods immediately following CSO relief discharges of human and industrial waste into rivers or streams that supply municipal drinking-water intakes.
- **WHY:** Relief discharges inject raw fecal pathogens, industrial waste, and street-runoff contaminants into raw water sources, temporarily overpowering normal source safety and exposing residents to waterborne illness even through dermal contact or dishware unless boiled.
- **PROOF:** CSO contamination events in municipal water supplies requiring mandatory boil-water orders before bathing or dishwashing. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-038` — wildfire_atmospheric_dynamics (`ENCYC`)
- **DON'T:** DO NOT dismiss extreme wildfire plumes topped by cumulonimbus flammagenitus clouds as incapable of spawning true surface-to-cloud-base tornadoes.
- **WHEN:** Extreme-intensity wildfires producing pyrocumulonimbus (cumulonimbus flammagenitus) clouds with mesocyclones aloft.
- **WHY:** While routine fire whirls remain decoupled from cloud bases, extreme fires can build cumulonimbus flammagenitus mesocyclones aloft that drive genuine, intensely rotating tornadic vortices spanning from the surface to the cloud base.
- **PROOF:** Tornadic fire whirls generated by fire-induced cumulonimbus flammagenitus mesocyclones during the 2003 Canberra bushfires, 2018 Carr Fire (California), 2020 Loyalton Fire (California/Nevada), and 2025 Deer Creek Fire (Utah). ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-039` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** NEVER curtail wildfire fuel-mitigation budgets or equipment following wet climatic cycles that precede drought and heat.
- **WHEN:** Multi-year wet-to-dry climatic oscillations where heavy precipitation grows dense vegetation before hot, dry curing periods.
- **WHY:** Wet years generate abundant combustible biomass that dries out during subsequent drought and heat waves; cutting mitigation resources leaves continuous cured fuels unreduced, magnifying fire severity and soil/water contamination.
- **PROOF:** Global wildfire severity analyses linking wet fuel-production cycles followed by drought and heat to severe fires exacerbated by curtailment of mitigation budget and equipment funding. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-040` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** DO NOT ignite prescribed or controlled burns without containment lines engineered to hold against local fuel loads and weather shifts.
- **WHEN:** Prescribed fuel-reduction burns in combustible vegetation near unburned stands or wildland–urban interfaces.
- **WHY:** Breaching the containment perimeter immediately converts a managed burn into an unplanned, uncontrolled wildfire capable of destroying WUI settlements, contaminating water and soil, and releasing major atmospheric CO2 pulses.
- **PROOF:** Wildfire management records documenting controlled burns transforming into destructive wildfires whenever fire breaches containment lines. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-041` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** DO NOT schedule hazard-reduction prescribed burns during hot peak-fire months when cooler-month burn windows are viable.
- **WHEN:** Forest fuel reduction, grassland invasive-species control, and seedbed preparation in fire-managed landscapes.
- **WHY:** Burning outside cooler months elevates fire intensity and escape risk, whereas cooler-month prescribed burns consume excess organic fuel and stimulate tree germination safely.
- **PROOF:** Controlled-burn forestry protocols showing cooler-month burns safely remove accumulated decaying fuel, expose mineral soil for seedling vitality, and restore native grassland species while minimizing escape risk. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-042` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** NEVER commit wildland fire crews to an escape route whose surrounding terrain blocks direct visual contact with the active fire front.
- **WHEN:** Active wildfire suppression during unstable weather where sudden wind or weather shifts can rapidly intensify and redirect fire spread.
- **WHY:** Terrain shielding eliminates crew situational awareness of fire-front speed and flanking direction; when weather shifts abruptly, the fire intensifies and severs the escape corridor before crews detect the closure.
- **PROOF:** Yarnell Hill Fire (June 28–30, 2013, Arizona), where terrain surrounding the escape route obscured the fire front and an extreme weather shift overran and killed 19 Granite Mountain Hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-043` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** DO NOT operate ground suppression crews in terrain-obscured sectors without verified, functioning radio links to an elevated lookout.
- **WHEN:** Multi-unit wildland operations relying on a remote lookout to monitor fire behavior invisible from the crew's canyon or escape route.
- **WHY:** Degraded radio communications break the real-time warning loop between the lookout—who retains line-of-sight—and the ground crew below, preventing timely rerouting before flames overtake the escape path.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, Prescott Fire Department), where radio communication problems compounded terrain-limited situational awareness and only separated lookout Brendan McDonough survived out of 20 hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-044` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** NEVER draft untrained "impromptu" civilian firefighters on short notice onto active wildland firelines.
- **WHEN:** Emergency wildland fire staffing shortfalls where authorities consider impressing or recruiting untrained civilians on short notice.
- **WHY:** Untrained ad-hoc crews lack fireline discipline, escape-route awareness, and operational cohesion, turning sudden wildfire blowups into mass-fatality entrapments.
- **PROOF:** 1933 Griffith Park fire in the Los Angeles area, which killed 29 impromptu civilian firefighters drafted on short notice—the deadliest wildland fire disaster for U.S. firefighters. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `HYDRO-045` — wildfire_crew_human_factors (`ENCYC`)
- **DON'T:** DO NOT expect wildfire crews under imminent overrun panic to obey an unfamiliar counter-intuitive survival tactic (such as entering an escape fire) on ad-hoc verbal command without prior agency training.
- **WHEN:** High-panic fire entrapments where a crew leader improvises an unfamiliar survival maneuver that requires moving toward or into newly lit fire.
- **WHY:** Under acute flight panic, untrained personnel misinterpret an improvised escape fire as an added threat or command failure, refuse the order, and default to fatal uphill flight.
- **PROOF:** 1949 Mann Gulch fire: Crew members refused Foreman Wagner Dodge's order to enter his escape fire and kept running to their deaths, prompting the U.S. Forest Service to overhaul firefighter training, safety measures, and fire-behavior science. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))
