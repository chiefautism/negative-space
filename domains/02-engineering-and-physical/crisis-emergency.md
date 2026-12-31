# Emergency Response & Crowd Physics (`56` constraints)

> Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `CRISIS-006` — ev_battery_fire_interim_containment (`PRIMARY`)
- **DON'T:** Do not park an EV suspected of high-voltage battery cell electrode misalignment indoors or adjacent to buildings prior to completion of the battery assembly replacement.
- **WHEN:** Whenever storing or parking unrepaired 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles subject to NHTSA Recall 26V431000 before HV battery replacement.
- **WHY:** Because misaligned cell electrodes can trigger a fire even while the vehicle is stationary and parked, indoor or structure-adjacent parking exposes surrounding buildings and occupants to fire propagation.
- **PROOF:** NHTSA Recall 26V431000 (Kia Recall SC375) owner directive advising 2022-2024 Kia EV6 and 2024 Kia EV9 owners to park outside and away from structures until the recall repair is complete. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V431000))

### `CRISIS-007` — extreme_weather_design_margins (`PRIMARY`)
- **DON'T:** Do NOT cap critical facility flood design margins at the 500-year flood mark or estimate site inundation depth using simplified local rainfall-to-depth rules of thumb.
- **WHEN:** Forecasting pre-storm flood impacts or setting elevation safety margins for critical chemical safeguards during extreme rainfall events.
- **WHY:** Naive rainfall-depth heuristics fail to model broader watershed/drainage accumulation, and capping engineering margins at the 500-year level leaves critical equipment submerged when extreme storms exceed that mark by 30+ inches.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: Crosby staff estimated that 40 inches of Hurricane Harvey rain would produce only 1 to 2 feet of water on site (level with generator pads), and the facility's design margin stopped at the 500-year flood level, yet Harvey's water rose 30 inches above the 500-year mark. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CRISIS-001` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER allow crowd density to reach 8–10 people per square meter without immediate inflow stoppage and pressure relief
- **WHEN:** High-density standing crowds (sporting, concert, religious, or festival spaces) transitioning past ~5 people/m² toward 8–10 people/m²
- **WHY:** At 8–10 people/m², individuals lose voluntary control and are swept by crowd waves; progressive collapse drops victims underfoot to be crushed by fallen bodies, and higher pressure causes upright compressive asphyxiation.
- **PROOF:** Crowd collapse and compressive asphyxiation mechanics (5 people/m² manageable threshold vs. 8–10 people/m² critical collapse regime). ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-002` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER evaluate crowd crush risk by total headcount (crowd size) instead of localized spatial density (people/m²)
- **WHEN:** Planning or monitoring mass gatherings where bottlenecks, gates, or front-of-stage zones concentrate attendees
- **WHY:** A safe aggregate headcount masks lethal local packing (>8 people/m²) inside pinch points, delaying intervention until progressive collapse begins.
- **PROOF:** Crowd crush physics: local density, not aggregate event attendance, governs onset of involuntary motion and asphyxiation. ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-003` — disaster_medicine (`ENCYC`)
- **DON'T:** DO NOT free or decompress a crush-trapped casualty from fallen masonry without mandatory on-site physiological preparation.
- **WHEN:** Structural collapse or earthquake rescues where skeletal muscle has been trapped under fallen or moving masonry.
- **WHY:** Releasing crushed skeletal muscle without prior physiological stabilization (and on-site physician attention, or field amputation in drastic cases) precipitates systemic traumatic rhabdomyolysis, major shock, and acute kidney failure.
- **PROOF:** Crush syndrome / Bywaters' syndrome ("smiling death" — traumatic rhabdomyolysis causing major shock and kidney failure after skeletal muscle compression in earthquakes/fallen masonry). ([source](https://en.wikipedia.org/wiki/Crush_syndrome))

### `CRISIS-004` — disaster_medicine (`ENCYC`)
- **DON'T:** DO NOT conflate localized crush injury with systemic crush syndrome during field assessment of trapped casualties.
- **WHEN:** Pre-hospital triage and extrication of patients with compressed arms, legs, or other body parts under debris.
- **WHY:** Treating the trauma as purely local limb swelling or neurological disturbance masks the life-threatening systemic shock and kidney failure of crush syndrome, causing teams to omit mandatory on-site physiological preparation before extrication.
- **PROOF:** Clinical differentiation between localized crush injury (limb swelling and local neurological disturbance) and systemic crush syndrome (Bywaters' syndrome / traumatic rhabdomyolysis with shock and renal failure). ([source](https://en.wikipedia.org/wiki/Crush_syndrome))

### `CRISIS-005` — emergency_evacuation (`ENCYC`)
- **DON'T:** DO NOT transport potentially contaminated evacuees out of a hazardous-materials incident zone prior to decontamination.
- **WHEN:** Emergency evacuations involving hazardous materials or suspected chemical, biological, or radiological contamination.
- **WHY:** Moving un-decontaminated evacuees out of the contaminated perimeter transfers hazardous contaminants onto transport vehicles, crews, and uncontaminated receiving areas.
- **PROOF:** Hazardous-materials emergency evacuation decontamination protocol (decontaminating evacuees prior to transport out of the contaminated area). ([source](https://en.wikipedia.org/wiki/Emergency_evacuation))

### `CRISIS-008` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT rely on human sensory perception or symptom recognition to detect a carbon monoxide leak.
- **WHEN:** Enclosed homes, garages, or workplaces containing incomplete-combustion sources such as heaters, open flames, chimneys, vehicles, or grills.
- **WHY:** Because carbon monoxide is colorless, tasteless, and odorless ("the silent killer"), humans are virtually unable to sense it and most occupants fail to recognize leak signs before dangerous accumulation occurs.
- **PROOF:** Underwriters Laboratories (UL) CO awareness finding and carbon monoxide gas properties (60% of Americans could not identify potential signs of a home CO leak; gas is colorless, tasteless, and odorless). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-009` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT substitute a standalone smoke detector for a carbon monoxide detector (or vice versa) unless using a combined smoke/CO unit.
- **WHEN:** Equipping residential spaces or sleeping areas with fire and combustion-gas life-safety alarms.
- **WHY:** Smoke detectors do not detect carbon monoxide gas and CO detectors do not detect smoke, creating a lethal blind spot when one hazard occurs without the other.
- **PROOF:** Functional non-interchangeability of smoke detectors vs. carbon monoxide detectors (standalone devices do not detect the other hazard). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-010` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT treat low-concentration carbon monoxide exposure as harmless because acute incapacitation does not occur immediately.
- **WHEN:** Prolonged indoor occupancy near persistent low-level incomplete-combustion sources such as space heaters, water heaters, or blocked chimneys.
- **WHY:** CO harm scales with both concentration and exposure duration, so even smaller concentrations become dangerous when exposure persists over extended periods.
- **PROOF:** Carbon monoxide concentration-by-duration toxicity curve (smaller concentrations harm over longer exposure periods; higher concentrations harm over diminishing exposure times). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-011` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT run a vehicle engine or grill inside a garage, or operate space/water heaters with a blocked chimney.
- **WHEN:** Enclosed residential garages or indoor spaces heated by fuel-burning appliances and chimneys.
- **WHY:** Incomplete combustion of carbon-containing fuel in unvented or obstructed spaces rapidly produces undetectable CO gas that accumulates to dangerous or lethal levels.
- **PROOF:** Residential carbon monoxide poisoning source profile (incomplete combustion from cars or grills in garages, blocked chimneys, open flames, space heaters, and water heaters). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-012` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER open or break a window or door into a hot, oxygen-depleted enclosed fire compartment without controlled ventilation
- **WHEN:** Enclosed structure fire that has consumed available oxygen while retaining superheated unburned pyrolysis gases
- **WHY:** Sudden oxygen ingress mixes with superheated fuel gases above ignition temperature, triggering an explosive blast of smoke and flame out of the breached opening.
- **PROOF:** Backdraft (smoke explosion) phenomenon documented in structural firefighting. ([source](https://en.wikipedia.org/wiki/Backdraft))

### `CRISIS-013` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER treat a small enclosed room fire as slow-spreading once a hot smoke layer collects along the ceiling
- **WHEN:** Growth stage of a fire inside a wall-bounded room where buoyant hot smoke spreads across and deepens below the ceiling
- **WHY:** The trapped ceiling smoke layer radiates intense heat downward onto all exposed room surfaces, rapidly driving simultaneous pyrolysis and sudden transition to a fully developed fire within 3–5 minutes.
- **PROOF:** Compartment flashover dynamics: a small domestic furniture fire can reach full-room flashover in 3–5 minutes. ([source](https://en.wikipedia.org/wiki/Flashover))

### `CRISIS-014` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER operate inside an enclosed fire compartment as ceiling gases reach 500–600 °C or floor heat flux nears 20 kW/m²
- **WHEN:** Enclosed compartment with ordinary combustibles heated by radiation, convection, and conduction from a deepening smoke layer
- **WHY:** At 500–600 °C and ~20 kW/m², exposed combustibles simultaneously hit autoignition/flash point and emit flammable gases that ignite across the entire room volume in one instant.
- **PROOF:** Flashover critical thermal thresholds (500–600 °C gas layer, 20 kW/m² incident heat flux at floor level). ([source](https://en.wikipedia.org/wiki/Flashover))

### `CRISIS-015` — fire_medicine (`ENCYC`)
- **DON'T:** DO NOT treat fire victims with cutaneous burns or facial soot as having purely external thermal injuries while overlooking lower-airway toxic fume injury and systemic toxicity.
- **WHEN:** Residential, vehicle, or wildfire casualties presenting with burns, facial smoke debris, cough, breathing difficulty, or low oxygen saturation.
- **WHY:** Combusting substances generate toxic fumes that injure the lower respiratory tract below the larynx and cause systemic toxicity even distinct from upper-airway heat exposure above the larynx, substantially increasing morbidity and mortality in burn victims.
- **PROOF:** Smoke inhalation injury pathophysiology (upper respiratory heat damage above the larynx vs. lower respiratory toxic fume damage below the larynx and systemic toxicity elevating burn victim mortality). ([source](https://en.wikipedia.org/wiki/Smoke_inhalation))

### `CRISIS-016` — fire_medicine (`ENCYC`)
- **DON'T:** DO NOT leave a smoke-exposed casualty near the smoke source or withhold high-flow 100% oxygen during initial stabilization.
- **WHEN:** Immediate pre-hospital rescue of any victim with suspected smoke inhalation from structural, vehicle, or wildfire combustion.
- **WHY:** Ongoing inhalation compounds chemical airway damage and systemic toxicity; delayed high-flow 100% oxygen via face mask (non-rebreather if available) leaves hypoxia and systemic poisoning unmitigated while missed body injuries go untreated.
- **PROOF:** Smoke inhalation initial emergency treatment protocol (immediate extraction from fire/smoke, high-flow 100% oxygen via non-rebreather face mask, and full-body injury inspection). ([source](https://en.wikipedia.org/wiki/Smoke_inhalation))

### `CRISIS-017` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT discharge stage pyrotechnics inside enclosed venues with flammable acoustic foam on surrounding walls or ceilings.
- **WHEN:** Indoor live-music venues, nightclubs, or stages lined with flammable acoustic soundproofing foam.
- **WHY:** Pyrotechnic sparks immediately ignite flammable wall and ceiling acoustic foam, driving rapid fire growth that can engulf an entire enclosed building within minutes.
- **PROOF:** The Station nightclub fire (20 February 2003, West Warwick, Rhode Island: Great White concert pyrotechnics ignited flammable acoustic foam around the stage, engulfing the entire building within six minutes, killing 100 and injuring 230). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `CRISIS-018` — hurricane_evacuation_and_surge (`ENCYC`)
- **DON'T:** NEVER downgrade storm-surge danger merely because a hurricane's Saffir-Simpson wind category drops before landfall
- **WHEN:** Intense Category 4–5 offshore hurricane that weakens in peak wind category shortly before coastal landfall
- **WHY:** Water momentum accumulated during the offshore Category 5 peak persists through landfall weakening, driving catastrophic storm surge far exceeding Category 3 wind expectations.
- **PROOF:** Hurricane Katrina (2005): peaked at Cat 5 (175 mph) in the Gulf and weakened to Cat 3 at landfall, yet produced a "Hurricane Katrina".8-foot (8.5 m) storm surge and inland tornado outbreak. ([source](https://en.wikipedia.org/wiki/Hurricane_Katrina))

### `CRISIS-019` — nuclear_station_blackout (`ENCYC`)
- **DON'T:** NEVER rely on finite-fuel backup generators without sustained resupply or passive cooling and ventilation in reactor buildings during station blackout
- **WHEN:** Extended grid loss following earthquake/tsunami flooding at a nuclear power plant
- **WHY:** Fuel exhaustion stops active decay-heat removal, causing core meltdowns and hydrogen generation; without ventilation, hydrogen pools in upper halls and detonates structurally.
- **PROOF:** 2011 Fukushima Daiichi nuclear disaster: backup generators ran out of fuel, halting cooling systems while unvented hydrogen gas accumulated in the upper refueling hall and exploded, blowing out blast panels. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-020` — trauma_and_hemorrhage_control (`ENCYC`)
- **DON'T:** DO NOT apply a makeshift stick-and-cloth tourniquet as the primary intervention for life-threatening limb bleeding when a commercial tourniquet is available.
- **WHEN:** Life-threatening extremity hemorrhage where commercially manufactured tourniquets are accessible.
- **WHY:** Improvised tourniquets are less effective at reliably arresting blood flow than commercial professional tourniquets and introduce elevated risks of collateral soft-tissue and nerve damage.
- **PROOF:** First-aid hemorrhage guidelines prioritizing commercial tourniquets over improvised tourniquets (reduced effectiveness plus soft tissue damage and nerve damage risks). ([source](https://en.wikipedia.org/wiki/Tourniquet))

### `CRISIS-021` — triage_and_incident_command (`ENCYC`)
- **DON'T:** DO NOT allocate scarce care-provider capacity or limited medical supplies first to the most terminally injured casualties in a standard mass-casualty incident.
- **WHEN:** Mass-casualty incidents where injured individuals outnumber available care providers or medical supplies (outside specialized reverse-triage scenarios).
- **WHY:** Consuming finite clinical personnel and rationed supplies on terminally injured casualties who cannot meaningfully benefit starves severely injured, salvageable patients of life-saving care.
- **PROOF:** Mass-casualty medical triage prioritization rule (most injured and most able to be helped first; most terminally injured last, except reverse triage). ([source](https://en.wikipedia.org/wiki/Triage))

### `CRISIS-022` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER lock emergency exit doors from the inside in an occupied venue to prevent unauthorized entry or fare evasion
- **WHEN:** Public assembly venues (nightclubs, theaters, halls) during operating hours
- **WHY:** Locked exit hardware turns primary egress routes into dead-end traps, causing fatal pile-ups and smoke inhalation within minutes of ignition.
- **PROOF:** Cocoanut Grove nightclub fire (1942): 492 fatalities when locked exit doors trapped patrons fleeing rapid smoke and flame spread. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-023` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER use revolving doors as the sole means of egress for a public assembly building
- **WHEN:** High-occupancy venue under sudden fire evacuation surge
- **WHY:** Simultaneous bi-directional or panicked pushing jams revolving wings, sealing off the only exit path for everyone still inside.
- **PROOF:** Cocoanut Grove fire (1942) post-disaster code reforms banning revolving-door-only egress after 492 deaths. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-024` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER install flammable interior decorations in enclosed public assembly spaces
- **WHEN:** Crowded indoor venues with ignition sources or overhead/wall-mounted decorative finishes
- **WHY:** High-surface-area combustible décor bridges fire across the room before occupants can clear restricted exits.
- **PROOF:** Cocoanut Grove fire (1942): elaborate flammable palm tree décor fueled rapid flame propagation across the club. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-025` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER substitute flammable refrigerants such as methyl chloride into building air-conditioning systems during supply shortages
- **WHEN:** Occupied buildings operating HVAC/cooling systems under supply-chain substitution pressure
- **WHY:** Heat or mechanical failure vents pressurized flammable gas directly into occupied rooms, turning the cooling system into a fire accelerant.
- **PROOF:** Cocoanut Grove fire (1942): wartime Freon shortage led to methyl chloride in the AC unit, which vented and accelerated the fatal fire. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

## Tier A — Empirical Failure Modes & Postmortems (23)

### `CRISIS-045` — wildfire_satellite_data_assimilation (`PRIMARY`)
- **DON'T:** NEVER ingest VIIRS or MODIS polar-orbiting active fire detection squares as direct deterministic fire-perimeter or binary fire/no-fire state inputs into coupled atmosphere-fire models like WRF-SFIRE.
- **WHEN:** When assimilating polar-orbiting satellite active-fire detections (VIIRS/MODIS) into high-resolution coupled fire-atmosphere simulations (WRF-SFIRE).
- **WHY:** Polar-orbiting active-fire products emit coarse detection squares in arbitrary locations, lack a global fire/no-fire map, go blind under cloud cover, and exhibit frequent false negatives at resolutions far coarser than fire-behavior grids; treating them as hard state inputs corrupts coupled heat-flux and wind coupling unless assimilated statistically via fire arrival time and spun up from a prior state.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1) notes VIIRS/MODIS lack global fire/no-fire maps, miss fires under clouds, suffer frequent false negatives, and require Bayesian/Tikhonov fire-arrival-time assimilation with historical atmospheric spin-up. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-046` — preschool_stair_evacuation_drills (`PRIMARY`)
- **DON'T:** DO NOT rely on annual-only fire drills or assume unassisted multi-story stair egress rates in preschool and nursery school evacuation plans.
- **WHEN:** When planning emergency egress, drill cadence, and staffing ratios for early childhood education facilities, especially multi-story buildings with stairs.
- **WHY:** Empirical data across 1,151 nursery schools shows slow movement is the primary drill failure mode, with many preschool children requiring physical adult assistance specifically on stairs; facilities limited to ground floors reported fewer issues, and annual drills yielded significantly more evacuation problems than higher-frequency drills integrated into age-adapted safety education.
- **PROOF:** The status quo of fire evacuation drills in nursery schools (arXiv:2506.16848v1), surveying 1,151 Czech nursery schools (21.5% of all registered nursery schools in Czechia). ([source](http://arxiv.org/abs/2506.16848v1))

### `CRISIS-048` — monocular_fire_3d_reconstruction (`PRIMARY`)
- **DON'T:** DO NOT apply standard single-view opaque image-to-3D or smoke-only reconstruction pipelines to recover 3D wildfire or structural fire states from monocular video.
- **WHEN:** When attempting to reconstruct volumetric fire fields (flame, temperature, smoke density, velocity, and source region) from a single uncalibrated camera video.
- **WHY:** Unlike opaque solids, flames are emissive, translucent, and turbulent, leaving depth completely unobserved along a single view's camera rays; recovering editable 3D solver fields is severely underconstrained without a learned 3D fire-solver prior, differentiable fire rendering, and inverse velocity advection back into the source region.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1), trained on 400 simulated fires (100,000 solver states) to overcome single-view fire reconstruction limits. ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-049` — wildfire_nighttime_evacuation_orders (`PRIMARY`)
- **DON'T:** DO NOT issue or delay mandatory wildfire evacuation orders until late evening or nighttime hours under the assumption of daytime compliance and departure speeds.
- **WHEN:** When issuing wildfire evacuation orders in wildland-urban interface (WUI) communities during late-day or nighttime periods.
- **WHY:** High-resolution mobility analysis of the 2025 Palisades and Eaton Fires demonstrates strong spatiotemporal heterogeneity in evacuation behavior: late or nighttime evacuation orders consistently caused lower compliance rates and longer departure delays compared to earlier daytime triggers for residents close to the fire front.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), analyzing high-resolution mobility flows during the 2025 Palisades and Eaton Fires. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-050` — wildfire_damage_compliance_disparity (`PRIMARY`)
- **DON'T:** NEVER assume severe structural fire exposure guarantees high evacuation compliance or that most wildfire evacuees route to public emergency shelters.
- **WHEN:** When allocating wildfire evacuation outreach, rescue capacity, and shelter logistics across adjacent wildland-urban interface neighborhoods.
- **WHY:** The Damage-Evacuation Disparity Index (DEDI) during the 2025 Palisades and Eaton Fires exposed stark neighborhood contrasts (such as East vs. West Altadena) where high-fire-risk, socially vulnerable communities suffered severe structural damage alongside low evacuation compliance, while most evacuations terminated in other residential areas rather than public facilities (which mainly absorbed longer-distance trips).
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), introducing the Damage-Evacuation Disparity Index (DEDI) and comparing East vs. West Altadena. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-051` — rl_evacuation_cold_start_routing (`PRIMARY`)
- **DON'T:** DO NOT train deep reinforcement learning evacuation planners (DQN, PPO, SARSA, A2C, or ACKTR) from scratch with flat action spaces on large multi-room building fire graphs.
- **WHEN:** When applying RL routing to dynamic indoor fire-spread environments with bottlenecks, uncertainty, and large room-to-room action spaces (e.g., 91 rooms / 8,281 actions).
- **WHY:** Dynamic fire spread, state uncertainty, and spatial bottlenecks prevent unguided RL algorithms (vanilla DQN, PPO, VPG, SARSA, A2C, ACKTR) from reliably discovering optimal egress routes in large graphs unless DQN weights are pretrained by deliberately overfitting a tabular shortest-path Q-matrix and paired with an attention mechanism over the action space.
- **PROOF:** Deep Q-Learning with Q-Matrix Transfer Learning for Novel Fire Evacuation Environment (arXiv:1905.09673v2), benchmarked on a real 91-room building graph with 8,281 possible actions. ([source](http://arxiv.org/abs/1905.09673v2))

### `CRISIS-053` — narrow_exit_flow_intermittency (`PRIMARY`)
- **DON'T:** DO NOT assume steady continuous egress flow rates—or universal faster-is-slower degradation—during high-competitiveness crowd evacuations through a narrow exit near close-packing.
- **WHEN:** When modeling or regulating pedestrian throughput through a narrow bottleneck exit as the fraction of vying/selfish evacuees (c_s) becomes large and density approaches close-packing.
- **WHY:** In controlled narrow-exit experiments (~80 participants), average flow rate increased monotonically with the selfish fraction c_s ("faster-is-faster") and door-front density up to near close-packing, yet large c_s triggered severe flow intermittency characterized by sudden bursts of quasi-simultaneous escapes rather than smooth discharge, a mechanical regime reproduced by repulsive magnetic granular flow.
- **PROOF:** Influence of selfish and polite behaviours on a pedestrian evacuation through a narrow exit: A quantitative characterisation (arXiv:1608.04863v2), based on ~80-participant narrow-exit experiments and 2D magnetic granular surrogates. ([source](http://arxiv.org/abs/1608.04863v2))

### `CRISIS-055` — wildfire_evacuation_spatial_nonstationarity (`PRIMARY`)
- **DON'T:** NEVER use spatially stationary global regression models (such as global OLS) to predict block-group wildfire evacuation rates from social vulnerability indicators.
- **WHEN:** When modeling census-block-group wildfire evacuation compliance rates across heterogeneous regions using demographic and social vulnerability covariates.
- **WHY:** Geographically Weighted Regression and Moran's I tests on GPS-inferred evacuation decisions during the 2019 Kincade Fire demonstrated statistically significant spatial variation in how social vulnerabilities drive evacuation rates across census block groups, meaning global OLS coefficients mask local vulnerability failures.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), comparing OLS, Geographically Weighted Regression (GWR), and Moran's I on Sonoma County GPS data. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-056` — wildfire_rate_vs_delay_predictors (`PRIMARY`)
- **DON'T:** DO NOT reuse the social-vulnerability predictors that govern overall evacuation participation to forecast evacuee departure delays or travel distances.
- **WHEN:** When building predictive evacuation models that estimate both whether residents evacuate and when/how far evacuees travel during a wildfire.
- **WHY:** Empirical comparison of 2019 Kincade Fire models showed that the social vulnerabilities predicting evacuation rates across all residents differ from those governing departure delay and destination distance among actual evacuees—for instance, aggregate unemployment negatively impacted evacuee departure delay and destination distance despite being under-captured in participation-only models.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), showing distinct significant vulnerability factors (including aggregate unemployment) between all-resident evacuation rates and evacuee-only delay/distance models. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-026` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER misclassify or manage a high-density crowd crush as a "human stampede"
- **WHEN:** Investigating or responding to a crowd disaster where density exceeded 8 people/m²
- **WHY:** Stampedes involve voluntary flight from a perceived threat, whereas crushes immobilize people physically; mislabeling causes responders to blame panic instead of fixing inflow/bottleneck geometry.
- **PROOF:** Crowd collapses and crushes vs. human stampedes distinction in crowd-safety science. ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-027` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER open an exterior stadium or venue gate to relieve outside crowding when it feeds directly into enclosed standing-only pens
- **WHEN:** Pre-event entry surge outside a gated perimeter connected to unmonitored, fenced interior pens
- **WHY:** Relieving upstream exterior pressure transfers an uncontrolled surge directly into downstream compartments with no lateral escape, producing fatal compressive asphyxiation.
- **PROOF:** Hillsborough disaster (1989): match commander David Duckenfield ordered Exit Gate C opened, flooding central Leppings Lane standing pens and killing 97 people (766 injured). ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-028` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER confine high-density standing spectator crowds inside fenced terraces without seating capacity controls or front escape relief
- **WHEN:** Standing-only stadium pens bounded by perimeter fencing during high-attendance matches
- **WHY:** Perimeter fences convert normal downward/forward crowd surge into immovable wall compression, crushing front-row spectators when inflow exceeds pen capacity.
- **PROOF:** Hillsborough disaster (1989) and subsequent elimination of fenced standing terraces in favor of all-seater top-tier English stadiums. ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-029` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER relocate a historically open, free-access mass event into a closed-off venue accessed through a single bottleneck ramp
- **WHEN:** Open-access street festival (200,000+ attendees) moved into a fenced site served by constrained ramp ingress/egress
- **WHY:** Constraining mega-event flow through an enclosed ramp mixes opposing entry/exit streams under rising density, causing fatal suffocation inside the ramp chute.
- **PROOF:** Love Parade disaster (Duisburg, 2010): first time held in a closed-off area with 200,000–1.4M attendees; 21 suffocated and 652 injured escaping an access ramp. ([source](https://en.wikipedia.org/wiki/Love_Parade_disaster))

### `CRISIS-030` — crowd_crushes (`ENCYC`)
- **DON'T:** DO NOT withhold municipal policing, crowd-management planning, and pre-deployment for a high-density mass gathering solely because it lacks an official organizer.
- **WHEN:** Unofficial street festivals or dense nightlife gatherings where multiple prior warnings indicate heavy crowd convergence without an official event organizer.
- **WHY:** When authorities defer crowd-control preparation because no official festival exists, unmanaged crowd convergence produces catastrophic density without police intervention, escalating directly into mass-casualty crowd crush.
- **PROOF:** 2022 Seoul Halloween crowd crush in Itaewon (158 immediate deaths, 196 injuries, and 4 post-event suicides totaling 162 deaths; special police task force concluded on 13 January 2023 that inadequate police and government preparation despite multiple prior warnings was the primary cause). ([source](https://en.wikipedia.org/wiki/Seoul_Halloween_crowd_crush))

### `CRISIS-031` — disaster_rescue_logistics (`ENCYC`)
- **DON'T:** NEVER assume post-tsunami search-and-rescue will operate in survivable ambient temperatures without cold-weather and snow logistics
- **WHEN:** Winter coastal disasters where flooding coincides with snowfall and freezing temperatures (0 °C / 32 °F)
- **WHY:** Freezing water and snowfall accelerate victim hypothermia and immobilize unequipped rescue teams during the critical survival window.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: snowfall and 0 °C (32 °F) temperatures in Ishinomaki (the city with the most deaths) severely hindered rescue operations. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-032` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT leave a carbon monoxide detector in service indefinitely past its sensor's defined lifespan.
- **WHEN:** Long-term residential or building life-safety maintenance of carbon monoxide detectors and alarms.
- **WHY:** Sensor elements degrade past their defined operational lifespan, leaving occupants unprotected without alarm warning during an active CO buildup.
- **PROOF:** Carbon monoxide detector finite sensor-lifespan failure mode (CO sensors have a defined, limited lifespan and do not work indefinitely). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-033` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT rely on a passive UL 2075 CO indicator or un-sounded system detector where an audible single-station UL 2034 CO alarm is required to alert occupants directly.
- **WHEN:** Selecting CO detection hardware for occupied rooms versus central monitored building systems.
- **WHY:** Passive indicators and system devices under UL 2075 lack the standalone audible alarm function defined by UL 2034, failing to sound a direct local warning for occupants to ventilate or evacuate unless tied to an external sounder or monitoring dispatch.
- **PROOF:** UL 2034 (single-station CO alarm with sound device) vs. UL 2075 (passive indicators and system CO detectors) standard distinction. ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-034` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT assume fire classification letter designations correspond to the same combustible fuels and extinguishing agents across different territories.
- **WHEN:** Cross-border facility operations, imported fire extinguishers, or safety training spanning territories with different fire-code standards.
- **WHY:** Because letter designations differ across national or territorial standards, matching an extinguisher to a fuel class by letter alone across jurisdictions risks deploying an unsuitable extinguishing agent.
- **PROOF:** Cross-jurisdictional divergence in fire classification standards (letter designations vary between territories using different standards). ([source](https://en.wikipedia.org/wiki/Fire_classification))

### `CRISIS-035` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT apply residential, commercial, or industrial fire-classification letter schemes and agents directly to unplanned, uncontrolled vegetation fires.
- **WHEN:** Unplanned and uncontrolled outdoor vegetation fires rather than residential, commercial, or industrial structure fires.
- **WHY:** Wildland and uncontrolled vegetation fires fall outside standard structural fire-classification systems and involve fundamentally different suppression methods.
- **PROOF:** Fire classification scope boundary (structural residential/commercial/industrial fire classes excluding unplanned uncontrolled vegetation fires). ([source](https://en.wikipedia.org/wiki/Fire_classification))

### `CRISIS-036` — hurricane_evacuation_and_surge (`ENCYC`)
- **DON'T:** NEVER assume a mandatory citywide evacuation clears 100% of residents or that levees will only overtop rather than structurally breach
- **WHEN:** Major coastal hurricane strike against engineered flood-protection systems and large urban populations
- **WHY:** Flawed floodwall designs fail catastrophically via sudden breaches rather than gentle overtopping, trapping the ~20% non-evacuated population in deep floodwaters requiring mass rescue.
- **PROOF:** Hurricane Katrina (2005): ~80% of New Orleans evacuated (~20% remained; ~60,000 Gulf Coast residents needed rescue) while >50 levee design-flaw breaches caused two-thirds of the city's 80% flooding. ([source](https://en.wikipedia.org/wiki/Hurricane_Katrina))

### `CRISIS-037` — tsunami_evacuation (`ENCYC`)
- **DON'T:** NEVER designate coastal tsunami evacuation sites inside low-lying inundation plains without elevation above extreme run-up height
- **WHEN:** Near-field megathrust tsunami (Mw 9.0–9.1) leaving only 8–10 minutes of warning before landfall
- **WHY:** Waves traveling at ~700 km/h overtop low-elevation coastal shelters up to 10 km inland within minutes, destroying supposedly safe assembly points along with evacuees inside them.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: >100 designated evacuation sites were washed away in Sendai where waves penetrated up to 10 km inland at 700 km/h (up to 40.5 m in Miyako). ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-038` — tsunami_evacuation (`ENCYC`)
- **DON'T:** NEVER deploy firefighters to manually close shoreline preventative gates after a near-field tsunami warning has been issued
- **WHEN:** 8–10 minute warning window between a major offshore earthquake and tsunami arrival
- **WHY:** Manual gate operation traps responders at the lowest shoreline elevation during the final minutes before 700 km/h wave impact, leaving zero escape margin.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: 284 firefighters died while attempting to close preventative fire gates ahead of the incoming wave. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-039` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER permit venue occupancy to exceed legal capacity limits during peak events or holidays
- **WHEN:** Holiday or peak-demand indoor gatherings (>2x rated egress capacity)
- **WHY:** Egress width and evacuation time scale poorly under >2x load, guaranteeing occupants are overtaken by smoke and flame before exiting.
- **PROOF:** Cocoanut Grove fire (1942): Thanksgiving weekend attendance exceeded twice legal capacity, contributing to 492 deaths. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

## Tier B — Behavioral, Cognitive & Social Mechanics (8)

### `CRISIS-047` — abm_social_communication_omission (`PRIMARY`)
- **DON'T:** NEVER model pedestrian crowd evacuations using only physical collision-avoidance rules while omitting inter-agent communication channels and social-connection strength.
- **WHEN:** When designing or calibrating agent-based evacuation simulations for human crowds reacting to evolving hazards or emergency alerts.
- **WHY:** In a systematic review of 70 evacuation ABM papers, reducing interactions to basic collision avoidance omits social influence, group ties, and information propagation (spatial trails/radii, social networks, and external alerts—present in only 17/70 models), distorting the core evacuation variables that depend on how evacuees exchange and act on hazard information.
- **PROOF:** Agent-based models of social behaviour and communication in evacuations: A systematic review (arXiv:2310.15761v1), reviewing 70 evacuation ABM studies of which only 17 modeled inter-agent communication. ([source](http://arxiv.org/abs/2310.15761v1))

### `CRISIS-052` — crisis_media_framing_polarization (`PRIMARY`)
- **DON'T:** NEVER treat mainstream news coverage in the first 72 hours after an apolitical mass-casualty crowd crush as neutral situational reporting or unified root-cause attribution.
- **WHEN:** When ingesting early news feeds (<=72 hours post-incident) for crisis situational awareness, root-cause triage, or automated NLP monitoring after an urban crowd disaster.
- **WHY:** Word-vector embedding and clustering of 10,900 articles across 40 major outlets after the Itaewon Halloween Crowd Crush proved that even when a tragedy has no direct link to institutional politics, early reporting immediately splits along partisan frames—conservative outlets fixating on suspect identity and party responses while liberal outlets emphasize government liability and low-income worker impacts.
- **PROOF:** Hold the Suspect! : An Analysis on Media Framing of Itaewon Halloween Crowd Crush (arXiv:2304.11666v1), analyzing 10.9K articles from South Korea's top 40 news providers within 72 hours of the Itaewon crowd crush. ([source](http://arxiv.org/abs/2304.11666v1))

### `CRISIS-054` — vr_fire_evacuation_validity_gap (`PRIMARY`)
- **DON'T:** DO NOT treat audiovisual-only Virtual Environment (VE) fire evacuation trials as behaviorally valid proxies for real-world urgency or pre-evacuation actions.
- **WHEN:** When using Virtual Environments (VEs) to predict human pre-evacuation timelines, urgency perception, or safety-training compliance during building fires.
- **WHY:** In a controlled N=43 office fire VE study, removing thermal and olfactory cues produced significant differences in perceived urgency relative to multisensory simulations, and even multisensory VE participants exhibited behavioral deviations from real-world expectations in pre-evacuation actions, risking misapplication if VE timings are taken at face value.
- **PROOF:** The Heat is On: Exploring User Behaviour in a Multisensory Virtual Environment for Fire Evacuation (arXiv:1902.04573v1), a comparative N=43 office fire evacuation study across audiovisual-only and thermal/olfactory VE conditions. ([source](http://arxiv.org/abs/1902.04573v1))

### `CRISIS-040` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER broadcast an emergency request for help to an undifferentiated crowd without pointing to and assigning one named individual
- **WHEN:** Ambiguous emergency or shared operational task in the presence of multiple bystanders or group members
- **WHY:** Diffusion of responsibility and ambiguity reinforce mutual denial, causing each member of the group to shrink back and assume someone else will act.
- **PROOF:** Bystander effect (Genovese effect): laboratory and field findings show single assigned individuals respond positively whereas groups exhibit weak responsibility. ([source](https://en.wikipedia.org/wiki/Bystander_effect))

### `CRISIS-041` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER rely on passive, group-wide upward reporting in hierarchical teams for safety concerns or anomaly warnings
- **WHEN:** Hierarchical organizations or operations crews where multiple subordinates observe hazards simultaneously
- **WHY:** Diffusion of responsibility suppresses individual escalation to leadership, leaving managers blind to mounting operational threats.
- **PROOF:** Bystander effect in workplace settings: subordinates refrain from informing managers regarding concerns, ideas, and opinions when responsibility is diffused across a group. ([source](https://en.wikipedia.org/wiki/Bystander_effect))

### `CRISIS-042` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER issue disaster threat warnings assuming the public will take immediate protective action on first notice
- **WHEN:** Sudden-onset disasters, evacuation alerts, or escalating threat warnings affecting general populations
- **WHY:** Roughly 80% of recipients minimize or disbelieve the warning and underestimate both timing and severity, delaying evacuation until escape routes fail.
- **PROOF:** Normalcy bias ("negative panic" / ostrich effect / analysis paralysis): ~80% of people reportedly display normalcy bias during a disaster. ([source](https://en.wikipedia.org/wiki/Normalcy_bias))

### `CRISIS-043` — incident_accountability (`ENCYC`)
- **DON'T:** NEVER blame crowd disaster casualties on spectator hooliganism or drunkenness before auditing organizer and police crowd-control decisions
- **WHEN:** Post-disaster communications following a multi-fatality crowd crush involving police or event management
- **WHY:** Blame-shifting narratives distort official inquiries, delay structural safety reforms (such as eliminating fenced pens), and shield negligent command decisions.
- **PROOF:** Hillsborough disaster (1989) & Taylor Report (1990): South Yorkshire Police fed false hooliganism/drunkenness stories to press, obscuring SYP crowd-control failure as main cause. ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-044` — triage_and_incident_command (`ENCYC`)
- **DON'T:** DO NOT rely on unstructured provider opinion instead of measurable trauma scoring systems when rationing care during mass-casualty triage.
- **WHEN:** Mass-casualty rationing decisions where providers must weigh likelihood of death, treatment efficacy, remaining lifespan, ethics, and religion simultaneously.
- **WHY:** General clinical opinion cannot consistently arbitrate those simultaneous, contradictory objectives, turning triage into a highly subjective process rather than reproducible, measurable prioritization.
- **PROOF:** Subjective vs. metric-based triage divergence in mass-casualty medicine (contradictory balancing of death likelihood, treatment efficacy, remaining lifespan, ethics, and religion). ([source](https://en.wikipedia.org/wiki/Triage))
