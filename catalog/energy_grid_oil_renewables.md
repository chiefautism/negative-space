# Power Grids, Blackouts, Dams & Energy Infra — Negative-Space Constraints (`55` verified)

> Duck curve, black-start, frequency collapse, Banqiao/Vajont/Oroville dams & pipeline corrosion  
> **Compressed constraints:** `55` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (43)

### `GRID-001` — backup_power_flood_resilience
- **DON'T:** Do NOT mount emergency backup power generators on low concrete foundations (such as 2 feet above grade) at sites with a history of repeated flooding.
- **WHEN (Context/Regime):** Installing diesel or emergency backup generators required to keep critical safety or refrigeration systems running during grid loss in flood-prone industrial sites.
- **WHY IT BREAKS:** A generator standing in floodwater cannot operate, so grounding the machine base only 2 feet above grade caps backup-power survivability at 2 feet of inundation and guarantees simultaneous loss of main and emergency power in larger floods.
- **PROOF:** US CSB Arkema Crosby, Texas (2017) investigation: emergency backup generators meant to sustain sub-freezing peroxide warehouses rested on concrete foundations whose tops were only ~2 feet above ground, so Hurricane Harvey floodwaters submerged and disabled them. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `GRID-002` — cascading_failure_interaction_graphs
- **DON'T:** Do not restrict cascading-failure interaction analysis solely to physically adjacent components or static physical topology models.
- **WHEN (Context/Regime):** When modeling component dependencies and failure propagation pathways for reliability and cascading-failure analysis in power grids.
- **WHY IT BREAKS:** Power flow dynamics and cyber-functional couplings create non-local, at-a-distance failure interactions between topologically distant components that are invisible in static physical adjacency models.
- **PROOF:** arXiv:1911.00475v2 ('Interaction Graphs for Cascading Failure Analysis in Power Grids: A Survey') establishes that component interactions occur both locally and at a distance due to electricity physics plus functional and cyber dependencies, requiring data-driven or physics-based interaction graphs to expose information absent from static physical topologies. ([source](http://arxiv.org/abs/1911.00475v2))

### `GRID-003` — cascading_failure_vulnerability_analysis
- **DON'T:** Do not evaluate transmission-line criticality for Power Grid Cascading Failures (PGCF) using deterministic or stochastic approximation methods that treat lines independently without modeling inter-line failure correlations.
- **WHEN (Context/Regime):** When identifying the most critical or vulnerable transmission lines whose failure can trigger large cascading failures under power grid attack scenarios.
- **WHY IT BREAKS:** Methods that omit explicit inter-line correlation structures fail to surface coupled failure pathways across transmission lines, causing critical cascade-initiating lines to be misranked or missed.
- **PROOF:** arXiv:2405.11311v1 ('A Dual Power Grid Cascading Failure Model for the Vulnerability Analysis') notes that existing deterministic and stochastic approximation algorithms struggle to reveal correlations between transmission lines, requiring an Attention Matrix and Attention Ranking algorithm in the Dual PGCF model to identify the most critical lines. ([source](http://arxiv.org/abs/2405.11311v1))

### `GRID-004` — distributed_resilience_telemetry
- **DON'T:** Do not depend exclusively on centralized aggregation of local component telemetry for near real-time cascading-failure resilience monitoring and automated grid control.
- **WHEN (Context/Regime):** When implementing runtime cascading-failure robustness monitoring and automated control in large, interdependent operational power grids.
- **WHY IT BREAKS:** Complex grid interdependencies prevent centralized data collection from aggregating local component states into meaningful resilience metrics fast enough for real-time control, requiring self-stabilizing in-network distributed computation.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') identifies centralized aggregation of local component data as too slow and complex for runtime resilience assessment, proposing a self-stabilizing distributed computation pushed into network nodes to enable automated distributed control. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-005` — flare_siting_and_blowdown_systems
- **DON'T:** Do not route flammable hydrocarbon emergency relief valves into an open atmospheric blow-down drum or site occupied worker trailers adjacent to an atmospheric vent stack.
- **WHEN (Context/Regime):** Operating hydrocarbon units capable of liquid relief carryover near temporary occupied structures or non-process personnel.
- **WHY IT BREAKS:** Atmospheric blow-down drums cannot contain full-tower liquid carryover or safely combust vapors; overflowed hot hydrocarbons flash into a dense vapor cloud that blankets adjacent occupied trailers within seconds before finding an ignition source.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): three relief valves sent nearly 52,000 gallons of flammable liquid into a 1950s atmospheric blow-down drum whose high-level alarm failed, erupting as a geyser that formed a ground-level vapor cloud in 90 seconds and engulfed nearby double-wide trailers filled with returning contract workers. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-006` — generation_distribution_resilience
- **DON'T:** Do not concentrate power generation into centralized topologies when designing national-scale transmission grids for cascading-failure resilience.
- **WHEN (Context/Regime):** When planning generation and load distribution across large synchronous transmission networks.
- **WHY IT BREAKS:** Dynamical and complex-network modeling shows centralized generation concentrates power flows and vulnerability, yielding higher network damage under overload-induced cascades than decentralized generation.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid'), motivated by the 2015 Turkish blackout affecting ~75 million people from one overloaded line, demonstrates that centralized generation suffers greater cascading-failure damage than decentralized generation. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-007` — grid_communications_resilience
- **DON'T:** DO NOT depend on short-wave (HF) radio as an unbacked emergency communication link for daylight-side grid or remote energy operations during active solar cycles.
- **WHEN (Context/Regime):** Solar flare electromagnetic bursts irradiating the daylight side of Earth's upper atmosphere with extreme ultraviolet (EUV) and X-ray radiation.
- **WHY IT BREAKS:** Although surface equipment is shielded from the flare EUV/X-rays, absorption in the sunlit ionosphere abruptly increases ionospheric ionization, corrupting or blacking out short-wave skywave radio links when needed most.
- **PROOF:** Daylight-side short-wave radio interference during 11-year solar cycle flare events via EUV/X-ray ionospheric absorption. ([source](https://en.wikipedia.org/wiki/Solar_flare))

### `GRID-008` — grid_interconnection_policy
- **DON'T:** DO NOT electrically isolate a large regional power grid from major synchronous national interconnections with minimal cross-border tie capacity to avoid federal oversight.
- **WHEN (Context/Regime):** Regional grid emergencies where domestic generation trips offline while neighboring national interconnections hold surplus supply.
- **WHY IT BREAKS:** Limited inter-tie transmission capacity physically bottlenecks emergency power imports from neighboring grids, forcing involuntary rolling blackouts or total frequency collapse.
- **PROOF:** 2021 Texas power crisis: ERCOT's separation from the two major U.S. national grids left too few external ties to import power during Winter Storm Uri, bringing the grid 4 minutes 37 seconds away from complete failure before partial shutdowns were enforced. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-009` — grid_loading_phase_transitions
- **DON'T:** Do not assume cascading-failure blackout size degrades smoothly or linearly as power grid loading increases.
- **WHEN (Context/Regime):** When increasing power system loading levels or designing grid topologies for robustness across high-load operating regimes.
- **WHY IT BREAKS:** Blackout damage undergoes sharp phase transitions at critical loading thresholds determined by the topology's spectral graph properties, meaning small incremental load increases near the threshold trigger sudden large-scale blackouts.
- **PROOF:** arXiv:1407.4953v1 ('A Topological Investigation of Phase Transitions of Cascading Failures in Power Grids') establishes on IEEE power systems that blackout size exhibits abrupt phase transitions as loading level increases, governed by spectral radius, effective graph resistance, and algebraic connectivity. ([source](http://arxiv.org/abs/1407.4953v1))

### `GRID-010` — grid_restoration_black_start
- **DON'T:** DO NOT rely on the external transmission network to restart a tripped power station after a grid blackout.
- **WHEN (Context/Regime):** Total or partial grid shutdowns where external transmission lines are de-energized.
- **WHY IT BREAKS:** Without external grid voltage to power plant auxiliaries and excitation, main generators cannot bootstrap themselves, creating a system-wide restoration deadlock unless local standby power or an energized tie-line exists.
- **PROOF:** Black-start restoration architecture: generating stations recovering from total or partial shutdown require either an on-site black-start standby generator or a dedicated tie-line to another energized generating plant/emergency generator before reconnecting main units. ([source](https://en.wikipedia.org/wiki/Black_start))

### `GRID-011` — grid_restoration_black_start
- **DON'T:** DO NOT designate arbitrary or distant generating plants as black-start resources without dedicated black-start hardware, standby contracts, and proximity to load centers.
- **WHEN (Context/Regime):** System restoration planning after wide-area blackouts.
- **WHY IT BREAKS:** Non-equipped plants lack the complex self-starting hardware to energize dead buses, and plants sited far from users cannot safely re-energize long unloaded transmission paths to restore local loads.
- **PROOF:** Black-start grid planning rules: not all plants are technically suitable for black start, capability requires costly specialized technology and contractual agreements, and black-start plants must be located close to electricity users. ([source](https://en.wikipedia.org/wiki/Black_start))

### `GRID-012` — grid_scada_control
- **DON'T:** DO NOT run regional grid control rooms on alarm software capable of silently failing without independent fallback telemetry to alert operators to overloaded line voltage drops.
- **WHEN (Context/Regime):** High-load interconnected transmission grids experiencing line overloads and voltage depression requiring rapid operator load redistribution.
- **WHY IT BREAKS:** Silent alarm-system failure blinds dispatchers to incipient voltage drops and line trips, turning a localized, manageable contingency into a regional cascading blackout within minutes.
- **PROOF:** Northeast blackout of 2003: a software bug in FirstEnergy's control-room alarm system left operators unaware of the need to redistribute load after overloaded lines dropped in voltage, cascading a local outage into a collapse affecting 55 million people across 8 U.S. states and Ontario. ([source](https://en.wikipedia.org/wiki/Northeast_blackout_of_2003))

### `GRID-013` — grid_topology_robustness
- **DON'T:** Do not evaluate or optimize electric power grid topology robustness against cascading failures using purely topological graph metrics that ignore power flow physics.
- **WHEN (Context/Regime):** When assessing transmission grid vulnerability to deliberate attacks or optimizing grid topology for cascading-failure robustness (e.g., IEEE 118-bus scale).
- **WHY IT BREAKS:** Purely topological metrics fail to capture how electric power flow reallocates across lines according to Kirchhoff's Laws after component loss, mispredicting actual overload propagation and cascading robustness.
- **PROOF:** arXiv:1401.4473v1 ('The Impact of the Topology on Cascading Failures in Electric Power Grids') shows purely topological approaches fail to capture electric power flow, whereas effective graph resistance—incorporating power flow allocation per Kirchhoff's Laws—accurately anticipates robustness against deliberate attacks and optimizes IEEE 118-bus grid topology. ([source](http://arxiv.org/abs/1401.4473v1))

### `GRID-014` — grid_transmission_resilience
- **DON'T:** DO NOT leave isolated grid sub-regions dependent on a single subsea or overland transmission link without dedicated local contingency generation.
- **WHEN (Context/Regime):** Peripheral or islanded electricity zones fed by single-corridor transmission cables exposed to severe weather.
- **WHY IT BREAKS:** When storms sever the feeder corridor or trigger a mainland cascading grid trip, unbacked peripheral networks have no local synchronous source to island onto and suffer total blackout.
- **PROOF:** 2016 South Australian blackout: storm damage triggered a cascading transmission collapse cutting power to 850,000 SA customers, while Kangaroo Island retained supply via its local power station built specifically for Backstairs Passage subsea cable failure contingency. ([source](https://en.wikipedia.org/wiki/2016_South_Australian_blackout))

### `GRID-015` — grid_winterization_generation
- **DON'T:** DO NOT skip cold-weather winterization on natural gas infrastructure and wind turbines in warm-climate power grids.
- **WHEN (Context/Regime):** Multi-day sub-freezing winter storms striking grids heavily reliant on uninsulated natural gas supply and thermal/wind generation.
- **WHY IT BREAKS:** Unwinterized gas supply chains and thermal/wind plants freeze offline simultaneously just as electric heating demand peaks, collapsing available generation capacity.
- **PROOF:** 2021 Texas power crisis (Winter Storm Uri): failure to winterize natural gas systems (which suffered >5x the output drop of wind turbines) and wind turbines left >4.5 million homes/businesses powerless, killed 246–702 people, and caused >=$26.5 billion in damages. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-016` — high_voltage_electrical_safety
- **DON'T:** NEVER rely on Category-4 arc-flash PPE alone as protection against high-energy electrical arc faults without engineering or procedural blast controls.
- **WHEN (Context/Regime):** Energized electrical systems where a phase-to-ground or phase-to-phase air fault can vaporize conductors into rapidly expanding plasma.
- **WHY IT BREAKS:** An arc fault generates both radiative heat/light (arc flash) and a supersonic shockwave from rapidly expanding plasma (arc blast); Category-4 PPE shields against fatal flash burns but cannot stop violent concussion, molten metal, or flying debris from a large blast.
- **PROOF:** Category-4 arc-flash PPE failure limits against supersonic plasma arc-blast concussion, molten metal, and flying projectiles in high-voltage arc faults. ([source](https://en.wikipedia.org/wiki/Arc_flash))

### `GRID-017` — hydro_dam_engineering
- **DON'T:** DO NOT design or construct earthen/embankment dams by maximizing water-retention storage while neglecting spillway flood-discharge capacity and structural build quality.
- **WHEN (Context/Regime):** Major embankment dams built under rapid-mobilization quotas in typhoon-exposed river basins.
- **WHY IT BREAKS:** Undersized flood-discharge pathways and degraded structural integrity prevent controlled drawdown during extreme inflow, causing overtopping and cascading dam breaches downstream.
- **PROOF:** 1975 Banqiao Dam failure (Henan, China): Banqiao and 61 other dams collapsed after Typhoon Nina, flooding 12,000 km2, collapsing 5–6.8 million houses, and killing 26,000–240,000 people after Great Leap Forward construction prioritized water retention over flood prevention and compromised dam quality. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-018` — hydro_dam_engineering
- **DON'T:** DO NOT size dam flood-control capacity solely to nominal 1-in-1,000-year daily rainfall averages (e.g., 300 mm/day) without margin for an entire year's rainfall arriving in 24 hours.
- **WHEN (Context/Regime):** Hydrological design of reservoirs located in stalled-typhoon or extreme convective rainfall corridors.
- **WHY IT BREAKS:** Extreme cyclonic stagnation can deliver >3.5x the 1,000-year daily design storm in one day, exhausting reservoir freeboard and overwhelming spillways before emergency releases can compensate.
- **PROOF:** 1975 Banqiao Dam failure: Banqiao Dam was engineered for a 1-in-1,000-year rainfall event of 300 mm/day, but Typhoon Nina dropped 1,060 mm in a single day near the storm center, exceeding normal annual rainfall. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-019` — hydro_dam_engineering
- **DON'T:** DO NOT use an unarmored, untested barren hillside as an emergency dam spillway below a concrete weir.
- **WHEN (Context/Regime):** Sustained reservoir overtopping events requiring emergency diversion away from a damaged primary concrete spillway.
- **WHY IT BREAKS:** High-velocity spillway discharge scours bare soil far faster than anticipated, propagating headward erosion upslope until it undermines the concrete weir foundation and risks an uncontrolled reservoir wall release.
- **PROOF:** 2017 Oroville Dam crisis: diverting flow onto the never-used barren-hillside emergency spillway (Feb 11) caused rapid headward erosion that threatened to undermine the concrete weir and release a 30-foot (10 m) flood wall into the Feather River, forcing evacuation of >180,000 people. ([source](https://en.wikipedia.org/wiki/Oroville_Dam_crisis))

### `GRID-020` — hydro_dam_engineering
- **DON'T:** DO NOT assume soils emerging from multi-year drought can absorb extreme storm runoff at baseline rates when managing reservoir inflows and damaged spillways.
- **WHEN (Context/Regime):** Severe wet storms hitting reservoirs immediately following multi-year droughts (e.g., 5-year drought).
- **WHY IT BREAKS:** Drought-degraded soils fail to absorb excess precipitation, accelerating reservoir rise and trapping operators between eroding an unarmored emergency spillway or exacerbating structural scour on a damaged main spillway.
- **PROOF:** 2017 Oroville Dam crisis: after a 5-year California drought, the ground could not absorb severe storm precipitation, rapidly filling Lake Oroville, fracturing the main spillway (Feb 7), forcing emergency spillway use, and worsening main spillway/hillside damage when main outflow was raised again (Feb 13). ([source](https://en.wikipedia.org/wiki/Oroville_Dam_crisis))

### `GRID-021` — hydroelectric_dam_geotechnics
- **DON'T:** NEVER impound a high-head hydroelectric reservoir against valley slopes with documented geological instability, even when the concrete dam structure itself is statically sound.
- **WHEN (Context/Regime):** Initial filling of deep reservoirs (e.g., 262 m dam height) flanked by slopes showing adverse geological appraisals and instability signals.
- **WHY IT BREAKS:** Reservoir filling destabilizes the valley slope (Monte Toc), triggering a 50,000,000 m3 landslide into the lake that generates a 250 m megatsunami overtopping the intact dam crest and devastating downstream towns.
- **PROOF:** Vajont Dam disaster (ENEL/SADE, Monte Toc landslide into Piave Valley, 9 October 1963; 1,900–2,500 deaths while the 262 m dam remained almost intact). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-022` — interdependency_damage_modeling
- **DON'T:** Do not use the original Implicative Interdependency Model (IIM) to estimate K-contingency network damage in coupled Smart Grid Systems when the Modified Implicative Interdependency Model (MIIM) is applicable.
- **WHEN (Context/Regime):** When quantifying expected network damage for K-contingency ranking in coupled power-communication Smart Grid Systems.
- **WHY IT BREAKS:** Co-simulation against MATPOWER and JNS shows IIM produces less realistic damage estimates than MIIM, skewing which entities are ranked critical for hardening.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') validates IEEE 14-Bus K-contingency damage against MATPOWER + JNS co-simulation and shows MIIM-based ILP and heuristic solutions predict more realistic network damage than IIM. ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-023` — maritime_oil_logistics
- **DON'T:** DO NOT route oil supertankers through isolated, roadless coastal waters accessible only by air or boat using response plans that depend on rapid overland logistics.
- **WHEN (Context/Regime):** Crude tanker transit through remote fjords or sounds lacking road and heavy-port response infrastructure.
- **WHY IT BREAKS:** Air- and sea-only access bottlenecks containment equipment deployment immediately after a hull breach, allowing crude to oil hundreds of miles of habitat before plans can be implemented.
- **PROOF:** 1989 Exxon Valdez oil spill: grounding on Bligh Reef released >10 million US gallons (240,000 bbl) of Prudhoe Bay crude, and Prince William Sound's helicopter/plane/boat-only access crippled response plans as oil contaminated 1,300 miles of coastline. ([source](https://en.wikipedia.org/wiki/Exxon_Valdez_oil_spill))

### `GRID-024` — multi_stage_cascade_mitigation
- **DON'T:** Do not rely exclusively on single-stage mitigation strategies when protecting power grids susceptible to multi-stage cascading failures.
- **WHEN (Context/Regime):** When designing automated control policies to arrest cascading failures in grids where an initial disturbance triggers sequential multi-stage outage propagation.
- **WHY IT BREAKS:** Single-stage mitigation optimizes only a one-step immediate response and ignores sequential multi-stage state transitions, allowing secondary and tertiary cascading waves to escalate into grid collapse.
- **PROOF:** arXiv:2505.09012v1 ('Deep Reinforcement Learning for Power Grid Multi-Stage Cascading Failure Mitigation') notes that existing single-stage mitigation strategies overlook multi-stage complexity, motivating deterministic policy gradient RL validated on IEEE 14-bus and IEEE 118-bus multi-stage simulations. ([source](http://arxiv.org/abs/2505.09012v1))

### `GRID-025` — nuclear_grid_safety
- **DON'T:** DO NOT leave nuclear plant backup power sources vulnerable to the same earthquake-and-tsunami hazard that knocks out the external electrical grid.
- **WHEN (Context/Regime):** Coastal nuclear power plants sited in coupled seismic and tsunami inundation zones requiring continuous post-shutdown decay-heat removal.
- **WHY IT BREAKS:** A common-mode external hazard severs off-site transmission and floods/destroys on-site backup generators simultaneously; losing active core cooling after reactor shutdown leads to containment breach and radionuclide release.
- **PROOF:** 2011 Fukushima Daiichi nuclear accident: the Tōhoku earthquake and tsunami caused external grid failure and damaged nearly all backup energy sources, preventing post-shutdown reactor cooling, compromising containment, and releasing radioactive contaminants. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-026` — nuclear_instrumentation_and_control
- **DON'T:** NEVER infer primary-system pilot-operated relief valve (PORV) closure from control commands without direct physical valve-position and coolant-inventory level indication.
- **WHEN (Context/Regime):** Pressurized reactor primary coolant loop experiencing pressure relief after a non-nuclear secondary system failure.
- **WHY IT BREAKS:** When a PORV sticks open and instrumentation fails to display either valve position or coolant-inventory level, large amounts of water escape the pressurized isolated coolant loop unnoticed, turning a secondary trip into an unrecognized loss-of-coolant accident (LOCA) and partial core meltdown.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) partial nuclear meltdown, March 28, 1979 (INES Level 5). ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-027` — nuclear_reactor_testing_and_control
- **DON'T:** NEVER execute a blackout-cooling test or trigger reactor shutdown from an unstable low-power state in a reactor with positive-surge design flaws.
- **WHEN (Context/Regime):** Performing a station-blackout cooling simulation after an accidental drop in reactor power leaves the core in an unstable operating condition.
- **WHY IT BREAKS:** Shutting down the reactor from an unstable regime activates underlying design flaws that drive a massive uncontrollable power surge, rupturing reactor components, losing coolant, and causing steam explosions, core meltdown, and a radioactive core fire.
- **PROOF:** Chernobyl Nuclear Power Plant Unit 4 explosion and meltdown, 26 April 1986 (INES Level 7; US$700 billion estimated cost). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `GRID-028` — operational_grid_monitoring
- **DON'T:** Do not rely solely on monitoring individual component loading levels to detect and prevent impending cascading failures in operational power grids.
- **WHEN (Context/Regime):** When monitoring runtime resilience or triggering automated protective controls in operational power transmission grids.
- **WHY IT BREAKS:** Per-component loading levels omit topological and operational interdependencies across the grid, failing to reveal system-wide vulnerability to cascading failures until propagation is underway.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') states that monitoring individual component states fails to capture cascading-failure resilience, requiring a robustness metric combining both grid topology and operative state. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-029` — power_grid_cascading_failures
- **DON'T:** Do NOT model or predict cascading power-grid failures solely from the physical topological adjacency graph of transmission lines.
- **WHEN (Context/Regime):** Predicting how an emerging anomaly propagates into cascading failures across electric power transmission networks.
- **WHY IT BREAKS:** Topological graphs capture only local physical interdependencies, whereas real cascading failures propagate through both local and non-local causal interdependencies across transmission lines, causing topology-only models to miss non-local failure paths.
- **PROOF:** arXiv paper 'Cascading Failure Prediction via Causal Inference' (arXiv:2410.19179v1) shows on IEEE 14-bus, 39-bus, and 118-bus systems that the directed causal latent graph of transmission-line failure propagation has a structure distinct from physical network topology. ([source](http://arxiv.org/abs/2410.19179v1))

### `GRID-030` — power_grid_dispatch_margins
- **DON'T:** DO NOT operate transmission corridors within ~10 MW of an uncharacterized damping limit or assume operators will receive advance warning before oscillations turn unstable.
- **WHEN (Context/Regime):** High-transfer AC grids operating with decaying oscillations near their stability damping boundary.
- **WHY IT BREAKS:** A power-flow increment as small as 10 MW can flip the grid from stable decaying oscillations into growing-amplitude instability, while operators frequently receive zero warning because pinpointing instability sources in live grids remains difficult.
- **PROOF:** 1996 Western North America blackouts and Northeast blackout of 2003 (10 MW flow-margin bifurcation threshold in grid oscillation damping). ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-031` — power_grid_protection_dynamics
- **DON'T:** DO NOT rely on slow manual operator response as the primary mitigation for geomagnetic storms on long-distance transmission grids.
- **WHEN (Context/Regime):** Severe-to-extreme geomagnetic storms during active solar cycles (e.g., Solar Cycle 22) exhibiting exceptionally rapid onset upon Earth impact.
- **WHY IT BREAKS:** Exceptionally rapid storm onset drives GIC-induced transmission collapse faster than manual dispatchers can diagnose and reconfigure the grid, resulting in multi-hour system-wide blackouts.
- **PROOF:** March 13, 1989 geomagnetic storm causing a 9-hour outage of Hydro-Québec's electricity transmission system. ([source](https://en.wikipedia.org/wiki/March_1989_geomagnetic_storm))

### `GRID-032` — power_grid_protection_relays
- **DON'T:** DO NOT allow sequential automatic protection relay openings during lightly damped low-frequency grid oscillations without accounting for damping loss.
- **WHEN (Context/Regime):** Cascading line/equipment faults occurring while an interconnected grid is already oscillating below 1 Hz (e.g., 0.26 Hz).
- **WHY IT BREAKS:** Each automatic protection relay trip removes transmission paths and strips away system damping, accelerating oscillation amplitude growth and breaking the synchronous network into isolated blackout islands.
- **PROOF:** 1996 Western North America blackouts (sequence of faults and automatic protection relay openings caused loss of damping and system islanding). ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-033` — power_grid_space_weather
- **DON'T:** DO NOT operate interconnected electric power distribution grids unhardened against quasi-DC geomagnetically induced currents (GICs) during solar maxima.
- **WHEN (Context/Regime):** Coronal mass ejections (CMEs) or corotating interaction regions (CIRs) compress Earth's magnetosphere and amplify magnetospheric/ionospheric currents.
- **WHY IT BREAKS:** Enhanced electric fields and currents in the magnetosphere and ionosphere drive ground-induced currents (GICs) into grounded transmission infrastructure, tripping and disrupting regional electric power distribution.
- **PROOF:** 1989 geomagnetic storm disruption of electric power distribution across most of Quebec. ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))

### `GRID-034` — power_grid_stability_and_damping
- **DON'T:** DO NOT dismiss sustained sub-1 Hz power-flow oscillations following grid disturbances as harmless negative-feedback control ringing.
- **WHEN (Context/Regime):** Interconnected AC power grids exhibiting low-frequency (< 1 Hz) periodic power-flow swings after switching events or faults.
- **WHY IT BREAKS:** Because oscillations originate from negative feedback in grid control algorithms, insufficient system damping allows oscillation amplitudes to grow instead of decay, ultimately fracturing the interconnected grid into disconnected islands and blacking out customers.
- **PROOF:** 1996 Western North America blackouts (0.26 Hz oscillations for ~30 seconds after each disturbance); Northeast blackout of 2003; 2009 Texas sub-synchronous oscillations. ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-035` — refinery_process_instrumentation
- **DON'T:** Do not operate a refinery distillation or isomerization tower with a level indicator whose measurement ceiling (e.g., 9 feet) is below the liquid height routinely reached during startups (e.g., 13 feet).
- **WHEN (Context/Regime):** Starting up hydrocarbon fractionation or isomerization towers where operators intentionally overfill the base above normal operating level (6.5 feet) to prevent low-level furnace damage.
- **WHY IT BREAKS:** Once liquid rises past the sensor's 9-foot maximum span (and an upper high-level alarm fails), control room readouts appear capped while actual inventory continues climbing unseen toward total tower flooding and overhead carryover.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the ISOM raffinate splitter tower's sole level transmitter could not measure above 9 feet, yet operators routinely filled above 9 feet during startup to protect the furnace, leaving them unaware the liquid actually stood at 13 feet when feed stopped at 3:30 a.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-036` — refinery_upset_response
- **DON'T:** Do not open bottom-outlet flow through a feed preheat exchanger during an unexplained tower high-pressure event before confirming liquid inventory inside the tower.
- **WHEN (Context/Regime):** Responding to unexplained high pressure in an overfilled hydrocarbon tower where bottom liquid is significantly hotter than incoming feed and shares a heat exchanger with the feed line.
- **WHY IT BREAKS:** Superheating the upper incoming feed flashes and swells the trapped liquid column, rapidly filling the overhead vapor line and imposing hydraulic head that pops emergency relief valves.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): after high-pressure alarms sounded at 12:41 p.m., operators opened the bottom valve to send hot liquid to storage through the feed heat exchanger, suddenly heating incoming tower feed by 141 °F; within minutes the tower liquid boiled and swelled into the overhead vapor line, opening three emergency relief valves 150 feet below at 1:14 p.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-037` — renewables_grid_integration
- **DON'T:** DO NOT integrate high-penetration variable solar generation into a utility grid without matching fast-dispatchable generation to cover non-solar demand ramps.
- **WHEN (Context/Regime):** Utility-scale grids with substantial daytime solar PV capacity where peak consumer demand does not align with solar output.
- **WHY IT BREAKS:** Variable solar depresses midday net demand and drops off abruptly relative to evening demand, creating a timing imbalance that destabilizes grid supply unless dispatchable units ramp in to fill the gap.
- **PROOF:** CAISO Duck Curve (coined 2012): subtracting variable solar output from daily demand reveals a deep daytime net-load trough and steep timing imbalance that must be filled by dispatchable generation. ([source](https://en.wikipedia.org/wiki/Duck_curve))

### `GRID-038` — reservoir_emergency_mitigation
- **DON'T:** DO NOT delay reservoir drawdown until slope failure is imminent, and DO NOT underestimate maximum credible landslide volume when sizing drawdown margins.
- **WHEN (Context/Regime):** Active reservoir slope instability displaying danger signals and adverse stability appraisals during impoundment.
- **WHY IT BREAKS:** Underestimating slide volume and initiating lake drawdown too late—when failure is almost imminent—leaves enough impounded water behind the dam for the landslide to displace a catastrophic overtopping wave.
- **PROOF:** Vajont Dam disaster (ENEL late lake-lowering attempt before the 9 October 1963 Monte Toc collapse). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-039` — smart_grid_contingency_latency
- **DON'T:** Do not rely on exact Integer Linear Programming (ILP) solvers for event-driven, self-updating K-contingency list generation on large coupled Smart Grids (e.g., IEEE 118-bus scale).
- **WHEN (Context/Regime):** When dynamically updating K-contingency lists after initial entity failures to arrest ongoing cascading failures in large Smart Grid Systems.
- **WHY IT BREAKS:** Because the K-contingency problem is NP-complete, exact ILP solver runtime scales poorly with grid size, becoming too slow for event-driven cascade arrest compared to an event-driven self-updating heuristic.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') proves the K-contingency problem is NP-complete with high ILP running time and demonstrates the speed advantage of an event-driven MIIM heuristic when scaling to the IEEE 118-Bus SGS. ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-040` — smart_grid_cyber_physical_coupling
- **DON'T:** Do not model Smart Grid cascading failures on the power network in isolation from the coupled communication network's intra- and inter-dependencies.
- **WHEN (Context/Regime):** When computing K-contingency critical entity lists or executing adaptive entity hardening to arrest cascading failures in a Smart Grid System (SGS).
- **WHY IT BREAKS:** Failures propagate across intra- and inter-dependencies coupling the power and communication layers; omitting the communication network misidentifies critical entities and fails to arrest cross-layer cascades.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') models the Smart Grid System as a joint power-and-communication network and validates K-contingency lists against a co-simulation of MATPOWER and Java Network Simulator (JNS). ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-041` — smart_grid_fdia_detection
- **DON'T:** Do not ignore the inherent graph structure of bus measurements by treating smart-grid telemetry as flat unstructured feature vectors in False Data Injection Attack (FDIA) detectors.
- **WHEN (Context/Regime):** When designing or deploying FDIA cyberattack detectors to protect measurement data integrity in large-scale AC smart grids.
- **WHY IT BREAKS:** Discarding the grid's bus-branch graph structure removes spatial measurement correlations across connected buses, degrading detection rates and elevating false alarm rates.
- **PROOF:** arXiv:2112.13166v1 ('Cyberattack Detection in Large-Scale Smart Grids using Chebyshev Graph Convolutional Networks') shows that modeling the spatial graph structure of measurements via CGCN outperforms state-of-the-art detectors that ignore graph structure by 7.86 in detection rate and 9.67 in false alarm rate on a 2848-bus AC grid. ([source](http://arxiv.org/abs/2112.13166v1))

### `GRID-042` — transmission_capacity_vs_stability
- **DON'T:** Do not optimize transmission line capacity limits purely from economic cost considerations without accounting for dynamical grid stability.
- **WHEN (Context/Regime):** When setting transmission line capacity constraints and operating margins in national power grids.
- **WHY IT BREAKS:** Economically minimizing transmission line capacity headroom conflicts with dynamical stability, leaving lines operating close to overload thresholds where a single line trip can initiate a massive cascading blackout.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid') shows in its dynamical network model of the Turkish grid (citing the 2015 single-overloaded-line blackout affecting ~75 million people) that economic considerations on transmission line capacity directly conflict with stability. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-043` — wireline_and_grid_protection
- **DON'T:** DO NOT run long grounded metallic wirelines (telegraph, communications, or control circuits) without GIC/surge isolation during extreme CME-driven geomagnetic storms.
- **WHEN (Context/Regime):** Extreme geomagnetic storms driven by major solar coronal mass ejections impacting Earth's magnetosphere.
- **WHY IT BREAKS:** Geomagnetically induced currents energize long metallic conductors directly to hazardous potentials and currents, igniting facility fires and electrocuting operators at terminals.
- **PROOF:** Carrington Event (September 1859), which disabled parts of the US telegraph network, started fires, and electrically shocked telegraph operators. ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))

## Tier A — Repeated Empirical Failure Modes & Postmortems (12)

### `GRID-044` — energy_infrastructure_governance
- **DON'T:** DO NOT conceal adverse geological appraisals or dismiss danger signals to avoid halting hydroelectric reservoir filling.
- **WHEN (Context/Regime):** Public-works or monopoly utility oversight of major hydroelectric impoundments facing contested geotechnical warnings.
- **WHY IT BREAKS:** Suppressing adverse reports prevents timely pre-impoundment rejection or early drawdown, locking the reservoir into an irreversible slope-failure catastrophe.
- **PROOF:** Vajont Dam disaster (SADE/ENEL and Italian Ministry of Public Works suppression of Monte Toc instability reports prior to 9 October 1963). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-045` — grid_market_regulation
- **DON'T:** DO NOT rely on deregulated wholesale price competition alone to fund grid winterization, or leave federal cold-weather failure warnings unmandated.
- **WHEN (Context/Regime):** Competitive wholesale electricity markets lacking enforceable reliability and winterization standards.
- **WHY IT BREAKS:** Wholesale price competition pressures operators to cut capex on rare-event contingency preparation, leaving generation fleet-wide vulnerable to correlated extreme-weather failures.
- **PROOF:** 2021 Texas power crisis: 1990s electricity market deregulation drove contingency cost-cutting, and Texas failed to act on a federal regulatory report 10 years earlier warning that its plants would fail in cold conditions; wholesale prices hit $9,000/MWh, bankrupting some firms while others profited billions. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-046` — hydro_dam_engineering
- **DON'T:** DO NOT clear upstream forest cover and natural catchment ecosystems above major reservoir basins for agricultural terracing or local industrial fuel.
- **WHEN (Context/Regime):** Upstream watersheds feeding flood-sensitive dams in monsoon or typhoon regions.
- **WHY IT BREAKS:** Loss of forest canopy and soil ecosystem retention eliminates natural rainfall absorption and lag, converting intense precipitation directly into rapid surface runoff into the reservoir.
- **PROOF:** 1975 Banqiao Dam failure: experts cited severe ecosystem and forest-cover destruction from Great Leap Forward peasant steel production and 'Learn from Dazhai' agricultural campaigns as a major cause of the catastrophic flood volume. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-047` — nuclear_control_room_human_factors
- **DON'T:** DO NOT design nuclear control-room annunciators with multiple similar alarms that trigger simultaneously during cascading plant faults.
- **WHEN (Context/Regime):** Off-normal reactor transients progressing from secondary-system failures into primary-system coolant loss.
- **WHY IT BREAKS:** Multiple indistinguishable alarms flood operator cognition during a deteriorating transient, obscuring the primary-system loss-of-coolant condition and delaying corrective recognition.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) partial nuclear meltdown, March 28, 1979. ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-048` — nuclear_emergency_response
- **DON'T:** DO NOT order sweeping indefinite mass evacuations around nuclear accidents without weighing non-radiological evacuation mortality against actual radiation dose risk.
- **WHEN (Context/Regime):** Post-accident radiological protective actions across large civilian populations including vulnerable hospital and elderly residents.
- **WHY IT BREAKS:** Rapid mass displacement imposes acute physical stress, medical-care disruption, and chronic dislocation fatalities that can exceed the health risk posed by low-level environmental radiation.
- **PROOF:** 2011 Fukushima Daiichi nuclear accident: evacuation of >=164,000 residents caused at least 51 displacement deaths (with >41,000 still evacuees 10 years later) and was criticized for causing more harm than it prevented, while UNSCEAR documented no health effects among residents directly attributable to radiation. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-049` — nuclear_emergency_response
- **DON'T:** DO NOT delay exclusion-zone evacuation or withhold public disclosure after an uncontained reactor meltdown and core fire.
- **WHEN (Context/Regime):** Active open-air core fire dispersing radioactive contaminants following reactor building destruction.
- **WHY IT BREAKS:** Waiting 36 hours to evacuate an undersized 10 km radius and delaying public acknowledgment for two days until cross-border detection (Sweden) exposes downwind populations and emergency crews to acute radiation syndrome (ARS) and widespread fallout.
- **PROOF:** Chernobyl disaster emergency response, 26–28 April 1986 (36-hour delay before 10 km evacuation, later expanded to 30 km; acknowledged after elevated radiation was detected in Sweden). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `GRID-050` — nuclear_epidemiology
- **DON'T:** DO NOT treat elevated post-accident disease detection rates from intensive population screening as proof of radiation causation without correcting for surveillance bias.
- **WHEN (Context/Regime):** Post-accident targeted ultrasound or diagnostic screening campaigns launched across exposed populations.
- **WHY IT BREAKS:** High-sensitivity screening uncovers pre-existing subclinical conditions far above baseline passive clinical rates, creating spurious statistical spikes if compared directly to unscreened historical baselines.
- **PROOF:** Fukushima Daiichi health surveys: large-scale pediatric thyroid screening reported elevated detection rates, which experts attributed largely to enhanced medical surveillance rather than radiation exposure itself. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-051` — nuclear_operations_and_procedures
- **DON'T:** DO NOT omit secondary-fault-initiated loss-of-coolant accident (LOCA) progression from reactor operator training and emergency operating procedures.
- **WHEN (Context/Regime):** Commercial reactor operations transitioning from non-nuclear secondary-system failures to primary relief-valve actuation.
- **WHY IT BREAKS:** Operators and management unprepared for LOCA deterioration misread the event trajectory, compounding mechanical and instrumentation failures until partial core meltdown and radioactive gas/iodine release occur.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) nuclear accident, March 28, 1979. ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-052` — offshore_spill_remediation
- **DON'T:** DO NOT apply bulk chemical oil dispersants indiscriminately over multi-month offshore blowouts without accounting for coastal sand sequestration and marine cardiotoxicity.
- **WHEN (Context/Regime):** Prolonged offshore crude blowouts near continental-shelf fisheries, estuaries, and sandy coastlines.
- **WHY IT BREAKS:** Chemically dispersed oil persists as an oil-dispersant mixture that embeds into coastal sediments far from the spill site and induces fatal cardiotoxicity and organ deformities in marine wildlife.
- **PROOF:** 2010 Deepwater Horizon oil spill (4.9 million bbl, Macondo Prospect): deployment of 1,840,000 US gal of dispersant left oil-dispersant mixtures embedded in Florida panhandle and Tampa Bay sands, with infant dolphin deaths at 6x normal rate (2013) and fatal heart/organ deformities in tuna and amberjack (2014). ([source](https://en.wikipedia.org/wiki/Deepwater_Horizon_oil_spill))

### `GRID-053` — renewable_grid_economics
- **DON'T:** DO NOT build transmission lines or storage to absorb 100% of surplus variable renewable generation without comparing against the cost of curtailment.
- **WHEN (Context/Regime):** Surplus wind or solar electricity output exceeding local grid demand or transmission capacity.
- **WHY IT BREAKS:** Capturing every remaining unit of surplus generation can require capital-intensive new power lines or storage whose cost exceeds the value of the curtailed energy, making zero-curtailment overbuild economically inferior to dispatching down surplus.
- **PROOF:** Grid-balancing curtailment economics in 21st-century wind and solar power projects. ([source](https://en.wikipedia.org/wiki/Curtailment_%28electricity%29))

### `GRID-054` — renewable_project_finance
- **DON'T:** DO NOT underwrite wind or solar power purchase agreements (PPAs) using conventional fuel-plant dispatch-down assumptions when grid curtailment is possible.
- **WHEN (Context/Regime):** Grid operators intentionally reduce renewable generation output ("dispatch down") to maintain grid stability.
- **WHY IT BREAKS:** Unlike conventional thermal generators that save expendable fuel costs when turned down, variable renewables have near-zero marginal production cost, so every curtailed MWh inflicts unoffset revenue loss directly on project economics and PPAs.
- **PROOF:** 21st-century variable renewable energy PPA impairment under grid-balancing curtailment. ([source](https://en.wikipedia.org/wiki/Curtailment_%28electricity%29))

### `GRID-055` — space_weather_navigation_and_grid
- **DON'T:** DO NOT rely on magnetic compass navigation or assume geomagnetic storm disruptions stay confined to high magnetic latitudes during CME main phases.
- **WHEN (Context/Regime):** Main phase of severe geomagnetic storms when enhanced ring currents weaken Earth's dayside magnetic field and solar wind pressure compresses the magnetopause inward.
- **WHY IT BREAKS:** Dayside field weakening and magnetopause compression shift auroral, GIC, ionospheric scintillation, and magnetic-compass disturbance regimes far equatorward of normal high-latitude boundaries, invalidating compass headings and mid-latitude risk exclusions.
- **PROOF:** 1989 geomagnetic storm (aurorae observed as far south as Texas alongside Quebec power collapse) and Carrington Event (September 1859). ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))
