# Urban Planning, Transit & Civic Infrastructure — Negative-Space Constraints (`32` verified)

> Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaproject traps  
> **Compressed constraints:** `32` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (13)

### `URBAN-001` — common_pool_resources
- **DON'T:** DO NOT leave a rivalrous, capacity-constrained shared infrastructure or resource open to unlimited use without ownership or exclusion rules.
- **WHEN (Context/Regime):** Shared resources or civic infrastructure accessed by many users where none owns the asset or holds the authority to exclude excess demand.
- **WHY IT BREAKS:** Individual users capture immediate usage benefits while externalizing congestion or depletion across all other users, driving aggregate consumption past carrying capacity until the resource is degraded or destroyed.
- **PROOF:** Tragedy of the commons mechanism contrasted with the anticommons in Michael Heller (1998) and Buchanan & Yoon. ([source](https://en.wikipedia.org/wiki/Tragedy_of_the_anticommons))

### `URBAN-002` — highway_flow_dynamics
- **DON'T:** DO NOT allow abrupt lead-vehicle decelerations at tight, under-damped following headways in dense highway traffic streams.
- **WHEN (Context/Regime):** Near-capacity, high-density highway lanes where vehicle spacing is tight enough for individual braking reactions to couple.
- **WHY IT BREAKS:** Under the accordion effect, a single deceleration by a lead vehicle is over-amplified by each successive follower, spawning a stop-and-go shockwave that propagates upstream against vehicle flow while slashing throughput and increasing crash risk, fuel burn, and emissions.
- **PROOF:** Fluid-dynamic traffic wave ("ghost jam" / "traffic snake") and accordion-effect propagation mechanics. ([source](https://en.wikipedia.org/wiki/Traffic_wave))

### `URBAN-003` — multimodal_equilibrium
- **DON'T:** NEVER expand urban road capacity expecting peak equilibrium automobile speeds to exceed the door-to-door speed of equivalent public transport journeys.
- **WHEN (Context/Regime):** Urban road networks where commuters can choose between private cars and public transport (or the next-best modal alternative).
- **WHY IT BREAKS:** Road improvements induce additional vehicle trips (induced demand) until equilibrium car traffic speed drops back to match average door-to-door public transit speed, delivering zero lasting congestion relief.
- **PROOF:** Downs–Thomson paradox (also Pigou–Knight–Downs paradox) formalized by Anthony Downs, John Michael Thomson, Arthur Cecil Pigou, and Frank Knight. ([source](https://en.wikipedia.org/wiki/Downs%E2%80%93Thomson_paradox))

### `URBAN-004` — multimodal_equilibrium
- **DON'T:** NEVER implement road upgrades that make public transport less convenient to use or divert capital away from public transit systems.
- **WHEN (Context/Regime):** Urban transport budgets and corridor redesigns where road expansions compete directly with public transit convenience or funding.
- **WHY IT BREAKS:** Degrading transit convenience or starving transit capital slows down door-to-door public transport journeys; because car equilibrium speed tracks transit speed, slowing transit actively worsens road congestion.
- **PROOF:** Downs–Thomson paradox transit-disinvestment mechanism demonstrating higher equilibrium road congestion after transit-degrading road investments. ([source](https://en.wikipedia.org/wiki/Downs%E2%80%93Thomson_paradox))

### `URBAN-005` — network_equilibrium
- **DON'T:** NEVER add a new road link or shortcut to a congested network assuming extra capacity strictly improves overall traffic flow.
- **WHEN (Context/Regime):** Congested multi-path road networks, electrical power grids, or biological flow networks where agents independently pick routes.
- **WHY IT BREAKS:** Adding a new link shifts individual route choices to a new equilibrium that slows down overall flow across the network rather than accelerating it.
- **PROOF:** Dietrich Braess (1968) mathematical proof of Braess's paradox and observed traffic-flow improvements when existing major roads are closed. ([source](https://en.wikipedia.org/wiki/Braess%27s_paradox))

### `URBAN-006` — network_equilibrium
- **DON'T:** DO NOT assume a malfunctioning or gridlocked routed network can only be rescued by adding edges rather than removing strategic links.
- **WHEN (Context/Regime):** Malfunctioning or severely congested routed networks trapped in an equilibrium degraded by redundant links.
- **WHY IT BREAKS:** Removing specific links eliminates equilibrium-degrading route choices, allowing remaining flow paths to reorganize into faster overall network throughput.
- **PROOF:** Braess's paradox network-pruning theorem and empirical cases of improved traffic flow following major road closures. ([source](https://en.wikipedia.org/wiki/Braess%27s_paradox))

### `URBAN-007` — network_traffic_control
- **DON'T:** DO NOT permit vehicles to enter a signalized street-grid intersection unless downstream block capacity can fully clear them across the box.
- **WHEN (Context/Regime):** Intersecting multi-lane street grids operating under excess demand where queue lengths equal or exceed block spacing.
- **WHY IT BREAKS:** Vehicles stranded inside an intersection physically block perpendicular cross-traffic on the next signal phase; cross-street queues then spill back into upstream intersections, preventing any vehicle from advancing forward or backing up and bringing network flow to a complete standstill.
- **PROOF:** Urban grid-plan intersection deadlock mechanism ("gridlock"). ([source](https://en.wikipedia.org/wiki/Gridlock))

### `URBAN-008` — property_rights_assembly
- **DON'T:** DO NOT fragment ownership and exclusion rights across multiple independent holders over a single infrastructure corridor, parcel assembly, or technology stack without an aggregation override (eminent domain, laches, patent pools, or unified licensing).
- **WHEN (Context/Regime):** Projects or supply chains requiring multi-party consent where every rights holder possesses the unilateral legal power to exclude others (e.g., land parcels, patent thickets, submarine patents).
- **WHY IT BREAKS:** Because each separate owner can veto access, coordination breaks down into holdouts and overlapping exclusion claims, preventing a usable commons or integrated network from emerging and stranding socially valuable infrastructure in chronic under-utilization.
- **PROOF:** Michael Heller (1998) and James M. Buchanan & Yong Yoon formalization of the tragedy of the anticommons; Heller & Eisenberg (1998 Science) on competing patent rights blocking affordable biomedical products. ([source](https://en.wikipedia.org/wiki/Tragedy_of_the_anticommons))

### `URBAN-009` — rail_operations
- **DON'T:** DO NOT project dedicated high-speed track velocities across through-running services that transition onto legacy conventional rail lines.
- **WHEN (Context/Regime):** Hybrid high-speed rail services splicing purpose-built track onto conventional rail networks at intermediate junctions (e.g., Handsacre).
- **WHY IT BREAKS:** Conventional rail infrastructure imposes a 200 km/h (125 mph) speed cap—a 37.5% drop from 320 km/h (200 mph)—eroding journey-time benefits wherever dedicated high-speed track is deferred or truncated.
- **PROOF:** High Speed 2 Class 895 rolling stock operating profile: 320 km/h (200 mph) on dedicated HS2 track vs. 200 km/h (125 mph) maximum on the West Coast Main Line beyond Handsacre. ([source](https://en.wikipedia.org/wiki/High_Speed_2))

### `URBAN-010` — transit_operations
- **DON'T:** NEVER operate scheduled transit vehicles at regular intervals along a shared corridor without active spacing or headway recovery.
- **WHEN (Context/Regime):** Public transport routes (buses or trains) dispatched at regular scheduled intervals along a common route subject to lead-vehicle delays.
- **WHY IT BREAKS:** Once a leading vehicle cannot keep schedule and falls behind, trailing vehicles catch up to it, collapsing uniform intervals into unstable multi-vehicle platoons.
- **PROOF:** Bus bunching (clumping, convoying, piggybacking, or platooning) phenomenon in scheduled bus and rail operations. ([source](https://en.wikipedia.org/wiki/Bus_bunching))

### `URBAN-011` — urban_governance
- **DON'T:** NEVER vest an unelected official with simultaneous multi-agency titles and unappropriated control over monopoly bridge and tunnel toll revenues.
- **WHEN (Context/Regime):** Unelected regional infrastructure authorities (such as the Triborough Bridge Authority) collecting continuous roadway, bridge, and tunnel tolls while holding overlapping executive posts.
- **WHY IT BREAKS:** Self-retaining toll surpluses create an autonomous capital flywheel insulated from elections, allowing one unelected planner to lock in highway-centric development for decades without legislative or voter check.
- **PROOF:** Robert Moses's 40+ year tenure in New York (up to 12 simultaneous titles and Triborough Bridge Authority toll control used to fund Cross Bronx, BQE, LIE, and major crossings). ([source](https://en.wikipedia.org/wiki/Robert_Moses))

### `URBAN-012` — urban_microclimate
- **DON'T:** DO NOT build dense urban districts with dark, high-absorptivity land surfaces and buildings that block airflow corridors.
- **WHEN (Context/Regime):** Dense urban infrastructure (~0.5% of Earth's land housing >50% of population) experiencing weak winds and atmospheric blocking conditions in summer or winter, especially at night.
- **WHY IT BREAKS:** Modified heat-absorptive surfaces store daytime solar radiation (compounded secondarily by waste heat) and suppress nocturnal cooling, creating sharper nighttime heat islands that accelerate ground-level ozone formation and alter downwind monthly rainfall.
- **PROOF:** Urban heat island (UHI) climatology showing nighttime temperature spikes under weak-wind blocking conditions and elevated urban ozone production. ([source](https://en.wikipedia.org/wiki/Urban_heat_island))

### `URBAN-013` — watershed_thermal_runoff
- **DON'T:** DO NOT discharge uncooled urban surface runoff from heat-island impervious cover directly into local streams.
- **WHEN (Context/Regime):** Warm-weather drainage across cities dominated by dark, modified land surfaces without green roofs, shade canopy, or thermal attenuation.
- **WHY IT BREAKS:** Sensible heat retained in modified urban pavements and roofs transfers directly into stormwater flowing into adjacent streams, raising receiving water temperatures, degrading water quality, and thermally stressing stream ecosystems.
- **PROOF:** Urban heat island watershed impact documentation linking heated urban runoff to degraded stream water quality and aquatic ecosystem stress. ([source](https://en.wikipedia.org/wiki/Urban_heat_island))

## Tier A — Repeated Empirical Failure Modes & Postmortems (18)

### `URBAN-014` — airport_siting
- **DON'T:** NEVER build a remote greenfield replacement airport while keeping the closer incumbent airport open and splitting international from domestic traffic.
- **WHEN (Context/Regime):** Hub-and-spoke passenger markets siting a new international airport 39 km (24 mi) from the city center while leaving a closer legacy airport (Dorval/Trudeau) operating.
- **WHY IT BREAKS:** Bifurcating international and domestic/transborder traffic plus long ground access starves the remote airport of passenger volume, halting expansion after Phase 1 and forcing complete abandonment of passenger service within 29 years.
- **PROOF:** Montréal–Mirabel International Airport (YMX): opened Oct 1975 (39 km from Montreal) with 1975–1997 international flight mandate while Dorval stayed open; last passenger flight Oct 2004, terminal demolished 2016, apron turned into a racing course. ([source](https://en.wikipedia.org/wiki/Montr%C3%A9al%E2%80%93Mirabel_International_Airport))

### `URBAN-015` — arterial_road_design
- **DON'T:** DO NOT combine high-speed, high-volume through-traffic road geometry with frequent curb cuts and direct access to strip malls or drive-throughs on the same arterial ("stroad").
- **WHEN (Context/Regime):** Wide urban or suburban arterials simultaneously tasked with moving high-volume regional traffic and serving adjacent automobile-oriented retail driveways.
- **WHY IT BREAKS:** Streets require low speeds for safe shop and residential access while roads require uninterrupted speed for volume; forcing one corridor to serve both creates conflicting turning and braking movements that degrade throughput, elevate crash exposure, and raise construction/maintenance costs per trip served.
- **PROOF:** North American "stroad" arterial critique contrasting dedicated streets (slow destination access) against dedicated roads (high-speed volume movement). ([source](https://en.wikipedia.org/wiki/Stroad))

### `URBAN-016` — civic_architecture
- **DON'T:** NEVER replace low-rise slums with concentrated, segregated modernist high-rise blocks assuming architectural form alone prevents crime and social collapse.
- **WHEN (Context/Regime):** Urban-renewal housing projects erecting uniform 11-story modernist towers that concentrate de facto racial segregation and poverty.
- **WHY IT BREAKS:** Architectural flaws creating hostile and unsafe common spaces—compounded by concentrated poverty and segregation—overwhelm subsequent remediation efforts and lock in rapid abandonment.
- **PROOF:** Pruitt–Igoe (designed by Minoru Yamasaki, 1954): failure of repeated turnaround initiatives, televised 1972 implosion ("doomed from the outset" per Architectural Review), and site vacancy persisting to 2024. ([source](https://en.wikipedia.org/wiki/Pruitt%E2%80%93Igoe))

### `URBAN-017` — food_access_planning
- **DON'T:** DO NOT design food-desert interventions solely around reducing physical distance to a supermarket without solving transit, affordability, and socio-economic barriers.
- **WHEN (Context/Regime):** Low-income census tracts located >1 mile (1.6 km) from a supermarket in urban/suburban areas or >10 miles (16 km) in rural areas where residents lack adequate transportation.
- **WHY IT BREAKS:** Low household purchasing power and inadequate transit deter large supermarket chains from entering or surviving, and even nearby fresh food remains inaccessible if affordability and mobility constraints force reliance on calorie-dense, nutrient-poor processed foods, driving obesity, diabetes, and cardiovascular disease.
- **PROOF:** 2025 USDA food-access findings (12.8% of US population in low-income/low-access tracts; 22 million in food deserts) on multi-factor structural barriers. ([source](https://en.wikipedia.org/wiki/Food_desert))

### `URBAN-018` — food_access_planning
- **DON'T:** DO NOT permit disproportionate fast-food and convenience-store saturation ("food swamps") in low-income neighborhoods lacking fresh-food grocers.
- **WHEN (Context/Regime):** Urban neighborhoods with scarce supermarkets and high density of fast-food outlets and fast-food advertising serving transit-constrained households.
- **WHY IT BREAKS:** High availability and marketing of sugar- and fat-dense fast food combined with the absence of affordable meats, fruits, and vegetables locks residents—especially children—into nutrient-poor diets that elevate chronic obesity, diabetes, and cardiovascular risk.
- **PROOF:** Food swamp and childhood obesity research documented alongside USDA low-income/low-access tract data. ([source](https://en.wikipedia.org/wiki/Food_desert))

### `URBAN-019` — highway_planning
- **DON'T:** NEVER prescribe roadway widening or traffic-decongestant capacity expansion as a cure for metropolitan traffic congestion.
- **WHEN (Context/Regime):** Urban and suburban road networks with suppressed automobile trip demand and expandable land-use footprints.
- **WHY IT BREAKS:** Adding roadway capacity incentivizes greater automobile usage (induced traffic) that rapidly consumes the new supply, leaving congestion persistent while driving urban sprawl and affordable-housing pressure.
- **PROOF:** Induced demand (consumption of road capacity) and inverse reduced-demand dynamics in transportation planning (cited by planner Jeff Speck). ([source](https://en.wikipedia.org/wiki/Induced_demand))

### `URBAN-020` — highway_siting
- **DON'T:** NEVER route urban expressways through dense neighborhoods by demolishing large swaths of low-income housing into replacement public housing projects.
- **WHEN (Context/Regime):** High-capacity urban expressways and arterial projects bisecting dense inner-city low-income residential districts.
- **WHY IT BREAKS:** Bulldozing intact low-income neighborhoods into isolated public housing projects destroys urban social fabric and provokes fierce civic resistance that eventually halts further expressway expansion.
- **PROOF:** Robert Moses's Cross Bronx Expressway and urban-renewal displacements, culminating in 1960s–1970s backlash against the proposed Lower Manhattan Expressway. ([source](https://en.wikipedia.org/wiki/Robert_Moses))

### `URBAN-021` — industrial_zoning_fire_load
- **DON'T:** NEVER concentrate lumber yards, fuel, and chemical stores alongside dense timber buildings in a compact area.
- **WHEN (Context/Regime):** When zoning flammable industrial storage adjacent to high-density wooden structures.
- **WHY IT BREAKS:** Contiguous industrial fuel loads and wooden structures remove firebreaks, escalating localized ignitions into city-scale conflagrations.
- **PROOF:** Great Chicago Fire of 1871, worsened by concentrated lumber facilities, wood houses, fuel, and chemicals in a small area. ([source](https://en.wikipedia.org/wiki/List_of_industrial_disasters))

### `URBAN-022` — land_acquisition
- **DON'T:** NEVER expropriate ultra-massive peripheral land reserves upfront on speculative 50-million-passenger-per-year airport forecasts before Phase 1 demand materializes.
- **WHEN (Context/Regime):** Greenfield airport megaprojects acquiring tens of thousands of hectares (396.6 km2) upfront for multi-phase ultimate capacity.
- **WHY IT BREAKS:** Controversial over-expropriation generates severe public backlash while traffic shortfalls halt expansion beyond Phase 1, forcing the state to unwind the seizure and retrocede 83% of the land.
- **PROOF:** Montréal–Mirabel land expropriation: 39,660 hectares (98,000 acres) seized, followed by 32,780 hectares (81,000 acres) deeded back to original owners in 1989 due to lack of traffic. ([source](https://en.wikipedia.org/wiki/Montr%C3%A9al%E2%80%93Mirabel_International_Airport))

### `URBAN-023` — land_use_zoning
- **DON'T:** DO NOT mandate single-use zoning alongside low-density, discontinuous (leapfrogging) periphery development.
- **WHEN (Context/Regime):** Rapidly expanding municipal fringes financed by property and sales taxes where residential, commercial, and employment zones are legally segregated across fragmented parcels.
- **WHY IT BREAKS:** Spatial segregation of daily uses and discontinuous leapfrog gaps destroy walkability and compact transit catchment, forcing reliance on private automobiles and lengthening commutes while increasing transport costs, pollution, and countryside loss.
- **PROOF:** North American urban sprawl and European Environment Agency peri-urbanisation analyses linking separated uses and leapfrogging to car dependency and infrastructure cost burdens. ([source](https://en.wikipedia.org/wiki/Urban_sprawl))

### `URBAN-024` — megaproject_finance
- **DON'T:** NEVER start civil construction on an isolated interior rail segment without committed full-buildout funding for terminal-to-terminal metropolitan connections.
- **WHEN (Context/Regime):** Multi-hundred-mile public rail megaprojects (494-mile Phase 1 at $89B–$128B) building a 171-mile non-metro Initial Operating Segment ($36.7B).
- **WHY IT BREAKS:** Capital drains into an isolated interior segment whose revenue service slips to 2033–2034 and still requires $54B–$84B in interim extensions (via Gilroy to Bakersfield or Palmdale) just to reach one metro edge by 2038.
- **PROOF:** California High-Speed Rail (CAHSR): 2008 ballot authorization, 2015 Central Valley start, $13.8B spent by Aug 2025 on a $36.7B Merced–Bakersfield IOS while $89B–$128B Phase 1 lacks funding commitment. ([source](https://en.wikipedia.org/wiki/California_High-Speed_Rail))

### `URBAN-025` — megaproject_governance
- **DON'T:** NEVER tie a high-speed rail network's delivery model to uncontracted northern regional branches across multi-decade political cycles.
- **WHEN (Context/Regime):** Multi-branch intercity rail schemes spanning 15–26+ year delivery timelines (2010 proposal to >=2036 service) exposed to fiscal project resets.
- **WHY IT BREAKS:** Schedule slippage and escalating budgets trigger progressive scope amputations that eliminate regional branches (eastern Midland/East Coast/Leeds and western Crewe/Wigan/Manchester), stranding the project as a truncated London–Birmingham trunk.
- **PROOF:** UK High Speed 2 (HS2): 2012 Y-network cut back between Nov 2021 and Oct 2023 (dropping Leeds and Manchester branches), followed by a 4-year Birmingham–Handsacre deferral in Oct 2025 and opening slip from 2026 to >=2036. ([source](https://en.wikipedia.org/wiki/High_Speed_2))

### `URBAN-026` — metropolitan_land_use
- **DON'T:** DO NOT increase regional commuter transport speeds without pairing the expansion with land-use growth containment.
- **WHEN (Context/Regime):** Introducing higher-speed roads or rail corridors into metropolitan areas with developable peripheral land.
- **WHY IT BREAKS:** Each improvement in locomotion expands the spatial radius reachable within the fixed ~30-minute one-way commute budget, incentivizing households to relocate to more distant residential zones and locking in longer daily travel distances.
- **PROOF:** Bertrand Russell observation cited in Lewis Mumford's Technics and Civilization (1934) and Marchetti's constant spatial expansion dynamics. ([source](https://en.wikipedia.org/wiki/Marchetti%27s_constant))

### `URBAN-027` — parking_policy
- **DON'T:** DO NOT impose fixed minimum parking mandates on new residential or commercial developments (e.g., 1 stall/apartment, 1/300 sq ft retail, 1/100 sq ft dining).
- **WHEN (Context/Regime):** Urban and infill housing, retail, restaurant, hospital, or civic construction where parking mandates exceed unsubsidized market demand.
- **WHY IT BREAKS:** Forcing developers to build excess stalls ($28,000 surface/non-garage or $56,000 structured garage per space excluding land) embeds an implicit driver subsidy into project capex, inflating residential rents by nearly 20%, shrinking housing supply and density, and degrading walkability.
- **PROOF:** US municipal parking minimums empirical cost analysis ($28,000 non-garage and $56,000 garage per space ex-land; ~20% rent inflation; housing supply surge post-repeal). ([source](https://en.wikipedia.org/wiki/Parking_mandates))

### `URBAN-028` — public_housing
- **DON'T:** NEVER construct high-density public housing via one-time federal capital grants without structurally solvent local operating and maintenance funding in a shrinking city.
- **WHEN (Context/Regime):** Large-scale urban public housing complexes (33 eleven-story high-rises) built inside municipalities experiencing precipitous population decline and housing-authority fiscal strain.
- **WHY IT BREAKS:** Federal capital builds the towers, but declining population and local fiscal deficits starve ongoing maintenance, triggering rapid physical decay, crime, >66% vacancy within 16 years, and total demolition within 18 years.
- **PROOF:** Pruitt–Igoe (St. Louis, Missouri): 33 eleven-story towers occupied 1954, >2/3 vacant by 1970 due to maintenance failure, local housing authority fiscal problems, and population decline; demolished 1972–1976. ([source](https://en.wikipedia.org/wiki/Pruitt%E2%80%93Igoe))

### `URBAN-029` — rail_integration
- **DON'T:** DO NOT budget a 220 mph (350 km/h) high-speed rail corridor purely on greenfield mileage while underestimating shared conventional metro-track integration costs.
- **WHEN (Context/Regime):** Intercity high-speed rail lines entering dense metropolitan corridors (Bay Area and Greater Los Angeles) on shared conventional passenger tracks.
- **WHY IT BREAKS:** Running high-speed services into urban cores over shared tracks forces major capital upgrades to legacy rail lines and commuter-rail junctions (such as Metrolink) before full corridor completion is viable.
- **PROOF:** California High-Speed Rail Phase 1 capital expenditures on conventional passenger line upgrades in the San Francisco Bay Area and Greater Los Angeles (including Palmdale–Metrolink connection). ([source](https://en.wikipedia.org/wiki/California_High-Speed_Rail))

### `URBAN-030` — transport_economics
- **DON'T:** DO NOT justify or evaluate urban transport speed and capacity investments primarily on projected aggregate travel-time savings.
- **WHEN (Context/Regime):** Cost-benefit appraisal of highways, transit expansions, or speed upgrades in urbanizing or rapidly motorizing cities.
- **WHY IT BREAKS:** People preserve a roughly constant ~1-hour daily travel-time budget (~30 minutes one-way); instead of banking saved minutes, commuters trade faster speeds for longer trip distances (Jevons paradox / Lewis–Mogridge position), causing induced travel that cancels net travel-time savings.
- **PROOF:** Cesare Marchetti & Yacov Zahavi travel-time budget; David Metz analysis of British National Travel Survey; Robert Cervero critique of World Bank transport project evaluations. ([source](https://en.wikipedia.org/wiki/Marchetti%27s_constant))

### `URBAN-031` — urban_forestry
- **DON'T:** DO NOT rely on low-canopy turf/shrubs—or plant urban trees without matching canopy species to local climate and water availability—when mitigating urban heat islands.
- **WHEN (Context/Regime):** Selecting urban greening interventions across cities with differing background climates and municipal water budgets.
- **WHY IT BREAKS:** Non-tree vegetation delivers substantially less shade and evaporative cooling than tree canopies, while tree cooling performance itself fails if local climate stress or insufficient water availability restricts canopy growth and transpiration.
- **PROOF:** 2025 review of 115 urban heat island vegetation studies establishing tree superiority contingent on canopy size, local climate, and water supply. ([source](https://en.wikipedia.org/wiki/Urban_heat_island))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `URBAN-032` — land_use_governance
- **DON'T:** NEVER allow hyper-local residents to hold unconditional siting veto via strict land-use regulations over regionally essential safety, housing, or clean-energy infrastructure.
- **WHEN (Context/Regime):** Local land-use permitting regimes governing projects with proximate perceived friction but broad regional public utility.
- **WHY IT BREAKS:** Proximity asymmetry leads residents to oppose projects they would support if built farther away, exploiting strict local zoning to block even low-externality safety and housing infrastructure until YIMBY counter-coalitions intervene.
- **PROOF:** NIMBY opposition patterns blocking affordable housing, pedestrian safety/bike lanes, day cares, schools, solar/wind farms, sewage systems, and high-speed rail lines. ([source](https://en.wikipedia.org/wiki/NIMBY))
