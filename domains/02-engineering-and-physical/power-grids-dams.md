# Power Grids, Blackouts & Dams (`143` constraints)

> Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (103)

### `GRID-001` — backup_power_flood_resilience (`PRIMARY`)
- **DON'T:** Do NOT mount emergency backup power generators on low concrete foundations (such as 2 feet above grade) at sites with a history of repeated flooding.
- **WHEN:** Installing diesel or emergency backup generators required to keep critical safety or refrigeration systems running during grid loss in flood-prone industrial sites.
- **WHY:** A generator standing in floodwater cannot operate, so grounding the machine base only 2 feet above grade caps backup-power survivability at 2 feet of inundation and guarantees simultaneous loss of main and emergency power in larger floods.
- **PROOF:** US CSB Arkema Crosby, Texas (2017) investigation: emergency backup generators meant to sustain sub-freezing peroxide warehouses rested on concrete foundations whose tops were only ~2 feet above ground, so Hurricane Harvey floodwaters submerged and disabled them. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `GRID-002` — cascading_failure_interaction_graphs (`PRIMARY`)
- **DON'T:** Do not restrict cascading-failure interaction analysis solely to physically adjacent components or static physical topology models.
- **WHEN:** When modeling component dependencies and failure propagation pathways for reliability and cascading-failure analysis in power grids.
- **WHY:** Power flow dynamics and cyber-functional couplings create non-local, at-a-distance failure interactions between topologically distant components that are invisible in static physical adjacency models.
- **PROOF:** arXiv:1911.00475v2 ('Interaction Graphs for Cascading Failure Analysis in Power Grids: A Survey') establishes that component interactions occur both locally and at a distance due to electricity physics plus functional and cyber dependencies, requiring data-driven or physics-based interaction graphs to expose information absent from static physical topologies. ([source](http://arxiv.org/abs/1911.00475v2))

### `GRID-003` — cascading_failure_vulnerability_analysis (`PRIMARY`)
- **DON'T:** Do not evaluate transmission-line criticality for Power Grid Cascading Failures (PGCF) using deterministic or stochastic approximation methods that treat lines independently without modeling inter-line failure correlations.
- **WHEN:** When identifying the most critical or vulnerable transmission lines whose failure can trigger large cascading failures under power grid attack scenarios.
- **WHY:** Methods that omit explicit inter-line correlation structures fail to surface coupled failure pathways across transmission lines, causing critical cascade-initiating lines to be misranked or missed.
- **PROOF:** arXiv:2405.11311v1 ('A Dual Power Grid Cascading Failure Model for the Vulnerability Analysis') notes that existing deterministic and stochastic approximation algorithms struggle to reveal correlations between transmission lines, requiring an Attention Matrix and Attention Ranking algorithm in the Dual PGCF model to identify the most critical lines. ([source](http://arxiv.org/abs/2405.11311v1))

### `GRID-004` — distributed_resilience_telemetry (`PRIMARY`)
- **DON'T:** Do not depend exclusively on centralized aggregation of local component telemetry for near real-time cascading-failure resilience monitoring and automated grid control.
- **WHEN:** When implementing runtime cascading-failure robustness monitoring and automated control in large, interdependent operational power grids.
- **WHY:** Complex grid interdependencies prevent centralized data collection from aggregating local component states into meaningful resilience metrics fast enough for real-time control, requiring self-stabilizing in-network distributed computation.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') identifies centralized aggregation of local component data as too slow and complex for runtime resilience assessment, proposing a self-stabilizing distributed computation pushed into network nodes to enable automated distributed control. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-005` — flare_siting_and_blowdown_systems (`PRIMARY`)
- **DON'T:** Do not route flammable hydrocarbon emergency relief valves into an open atmospheric blow-down drum or site occupied worker trailers adjacent to an atmospheric vent stack.
- **WHEN:** Operating hydrocarbon units capable of liquid relief carryover near temporary occupied structures or non-process personnel.
- **WHY:** Atmospheric blow-down drums cannot contain full-tower liquid carryover or safely combust vapors; overflowed hot hydrocarbons flash into a dense vapor cloud that blankets adjacent occupied trailers within seconds before finding an ignition source.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): three relief valves sent nearly 52,000 gallons of flammable liquid into a 1950s atmospheric blow-down drum whose high-level alarm failed, erupting as a geyser that formed a ground-level vapor cloud in 90 seconds and engulfed nearby double-wide trailers filled with returning contract workers. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-006` — generation_distribution_resilience (`PRIMARY`)
- **DON'T:** Do not concentrate power generation into centralized topologies when designing national-scale transmission grids for cascading-failure resilience.
- **WHEN:** When planning generation and load distribution across large synchronous transmission networks.
- **WHY:** Dynamical and complex-network modeling shows centralized generation concentrates power flows and vulnerability, yielding higher network damage under overload-induced cascades than decentralized generation.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid'), motivated by the 2015 Turkish blackout affecting ~75 million people from one overloaded line, demonstrates that centralized generation suffers greater cascading-failure damage than decentralized generation. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-009` — grid_loading_phase_transitions (`PRIMARY`)
- **DON'T:** Do not assume cascading-failure blackout size degrades smoothly or linearly as power grid loading increases.
- **WHEN:** When increasing power system loading levels or designing grid topologies for robustness across high-load operating regimes.
- **WHY:** Blackout damage undergoes sharp phase transitions at critical loading thresholds determined by the topology's spectral graph properties, meaning small incremental load increases near the threshold trigger sudden large-scale blackouts.
- **PROOF:** arXiv:1407.4953v1 ('A Topological Investigation of Phase Transitions of Cascading Failures in Power Grids') establishes on IEEE power systems that blackout size exhibits abrupt phase transitions as loading level increases, governed by spectral radius, effective graph resistance, and algebraic connectivity. ([source](http://arxiv.org/abs/1407.4953v1))

### `GRID-013` — grid_topology_robustness (`PRIMARY`)
- **DON'T:** Do not evaluate or optimize electric power grid topology robustness against cascading failures using purely topological graph metrics that ignore power flow physics.
- **WHEN:** When assessing transmission grid vulnerability to deliberate attacks or optimizing grid topology for cascading-failure robustness (e.g., IEEE 118-bus scale).
- **WHY:** Purely topological metrics fail to capture how electric power flow reallocates across lines according to Kirchhoff's Laws after component loss, mispredicting actual overload propagation and cascading robustness.
- **PROOF:** arXiv:1401.4473v1 ('The Impact of the Topology on Cascading Failures in Electric Power Grids') shows purely topological approaches fail to capture electric power flow, whereas effective graph resistance—incorporating power flow allocation per Kirchhoff's Laws—accurately anticipates robustness against deliberate attacks and optimizes IEEE 118-bus grid topology. ([source](http://arxiv.org/abs/1401.4473v1))

### `GRID-022` — interdependency_damage_modeling (`PRIMARY`)
- **DON'T:** Do not use the original Implicative Interdependency Model (IIM) to estimate K-contingency network damage in coupled Smart Grid Systems when the Modified Implicative Interdependency Model (MIIM) is applicable.
- **WHEN:** When quantifying expected network damage for K-contingency ranking in coupled power-communication Smart Grid Systems.
- **WHY:** Co-simulation against MATPOWER and JNS shows IIM produces less realistic damage estimates than MIIM, skewing which entities are ranked critical for hardening.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') validates IEEE 14-Bus K-contingency damage against MATPOWER + JNS co-simulation and shows MIIM-based ILP and heuristic solutions predict more realistic network damage than IIM. ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-024` — multi_stage_cascade_mitigation (`PRIMARY`)
- **DON'T:** Do not rely exclusively on single-stage mitigation strategies when protecting power grids susceptible to multi-stage cascading failures.
- **WHEN:** When designing automated control policies to arrest cascading failures in grids where an initial disturbance triggers sequential multi-stage outage propagation.
- **WHY:** Single-stage mitigation optimizes only a one-step immediate response and ignores sequential multi-stage state transitions, allowing secondary and tertiary cascading waves to escalate into grid collapse.
- **PROOF:** arXiv:2505.09012v1 ('Deep Reinforcement Learning for Power Grid Multi-Stage Cascading Failure Mitigation') notes that existing single-stage mitigation strategies overlook multi-stage complexity, motivating deterministic policy gradient RL validated on IEEE 14-bus and IEEE 118-bus multi-stage simulations. ([source](http://arxiv.org/abs/2505.09012v1))

### `GRID-028` — operational_grid_monitoring (`PRIMARY`)
- **DON'T:** Do not rely solely on monitoring individual component loading levels to detect and prevent impending cascading failures in operational power grids.
- **WHEN:** When monitoring runtime resilience or triggering automated protective controls in operational power transmission grids.
- **WHY:** Per-component loading levels omit topological and operational interdependencies across the grid, failing to reveal system-wide vulnerability to cascading failures until propagation is underway.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') states that monitoring individual component states fails to capture cascading-failure resilience, requiring a robustness metric combining both grid topology and operative state. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-029` — power_grid_cascading_failures (`PRIMARY`)
- **DON'T:** Do NOT model or predict cascading power-grid failures solely from the physical topological adjacency graph of transmission lines.
- **WHEN:** Predicting how an emerging anomaly propagates into cascading failures across electric power transmission networks.
- **WHY:** Topological graphs capture only local physical interdependencies, whereas real cascading failures propagate through both local and non-local causal interdependencies across transmission lines, causing topology-only models to miss non-local failure paths.
- **PROOF:** arXiv paper 'Cascading Failure Prediction via Causal Inference' (arXiv:2410.19179v1) shows on IEEE 14-bus, 39-bus, and 118-bus systems that the directed causal latent graph of transmission-line failure propagation has a structure distinct from physical network topology. ([source](http://arxiv.org/abs/2410.19179v1))

### `GRID-035` — refinery_process_instrumentation (`PRIMARY`)
- **DON'T:** Do not operate a refinery distillation or isomerization tower with a level indicator whose measurement ceiling (e.g., 9 feet) is below the liquid height routinely reached during startups (e.g., 13 feet).
- **WHEN:** Starting up hydrocarbon fractionation or isomerization towers where operators intentionally overfill the base above normal operating level (6.5 feet) to prevent low-level furnace damage.
- **WHY:** Once liquid rises past the sensor's 9-foot maximum span (and an upper high-level alarm fails), control room readouts appear capped while actual inventory continues climbing unseen toward total tower flooding and overhead carryover.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): the ISOM raffinate splitter tower's sole level transmitter could not measure above 9 feet, yet operators routinely filled above 9 feet during startup to protect the furnace, leaving them unaware the liquid actually stood at 13 feet when feed stopped at 3:30 a.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-036` — refinery_upset_response (`PRIMARY`)
- **DON'T:** Do not open bottom-outlet flow through a feed preheat exchanger during an unexplained tower high-pressure event before confirming liquid inventory inside the tower.
- **WHEN:** Responding to unexplained high pressure in an overfilled hydrocarbon tower where bottom liquid is significantly hotter than incoming feed and shares a heat exchanger with the feed line.
- **WHY:** Superheating the upper incoming feed flashes and swells the trapped liquid column, rapidly filling the overhead vapor line and imposing hydraulic head that pops emergency relief valves.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): after high-pressure alarms sounded at 12:41 p.m., operators opened the bottom valve to send hot liquid to storage through the feed heat exchanger, suddenly heating incoming tower feed by 141 °F; within minutes the tower liquid boiled and swelled into the overhead vapor line, opening three emergency relief valves 150 feet below at 1:14 p.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-039` — smart_grid_contingency_latency (`PRIMARY`)
- **DON'T:** Do not rely on exact Integer Linear Programming (ILP) solvers for event-driven, self-updating K-contingency list generation on large coupled Smart Grids (e.g., IEEE 118-bus scale).
- **WHEN:** When dynamically updating K-contingency lists after initial entity failures to arrest ongoing cascading failures in large Smart Grid Systems.
- **WHY:** Because the K-contingency problem is NP-complete, exact ILP solver runtime scales poorly with grid size, becoming too slow for event-driven cascade arrest compared to an event-driven self-updating heuristic.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') proves the K-contingency problem is NP-complete with high ILP running time and demonstrates the speed advantage of an event-driven MIIM heuristic when scaling to the IEEE 118-Bus SGS. ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-040` — smart_grid_cyber_physical_coupling (`PRIMARY`)
- **DON'T:** Do not model Smart Grid cascading failures on the power network in isolation from the coupled communication network's intra- and inter-dependencies.
- **WHEN:** When computing K-contingency critical entity lists or executing adaptive entity hardening to arrest cascading failures in a Smart Grid System (SGS).
- **WHY:** Failures propagate across intra- and inter-dependencies coupling the power and communication layers; omitting the communication network misidentifies critical entities and fails to arrest cross-layer cascades.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') models the Smart Grid System as a joint power-and-communication network and validates K-contingency lists against a co-simulation of MATPOWER and Java Network Simulator (JNS). ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-041` — smart_grid_fdia_detection (`PRIMARY`)
- **DON'T:** Do not ignore the inherent graph structure of bus measurements by treating smart-grid telemetry as flat unstructured feature vectors in False Data Injection Attack (FDIA) detectors.
- **WHEN:** When designing or deploying FDIA cyberattack detectors to protect measurement data integrity in large-scale AC smart grids.
- **WHY:** Discarding the grid's bus-branch graph structure removes spatial measurement correlations across connected buses, degrading detection rates and elevating false alarm rates.
- **PROOF:** arXiv:2112.13166v1 ('Cyberattack Detection in Large-Scale Smart Grids using Chebyshev Graph Convolutional Networks') shows that modeling the spatial graph structure of measurements via CGCN outperforms state-of-the-art detectors that ignore graph structure by 7.86 in detection rate and 9.67 in false alarm rate on a 2848-bus AC grid. ([source](http://arxiv.org/abs/2112.13166v1))

### `GRID-042` — transmission_capacity_vs_stability (`PRIMARY`)
- **DON'T:** Do not optimize transmission line capacity limits purely from economic cost considerations without accounting for dynamical grid stability.
- **WHEN:** When setting transmission line capacity constraints and operating margins in national power grids.
- **WHY:** Economically minimizing transmission line capacity headroom conflicts with dynamical stability, leaving lines operating close to overload thresholds where a single line trip can initiate a massive cascading blackout.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid') shows in its dynamical network model of the Turkish grid (citing the 2015 single-overloaded-line blackout affecting ~75 million people) that economic considerations on transmission line capacity directly conflict with stability. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-059` — grid_expansion_braess_paradox (`PRIMARY`)
- **DON'T:** DO NOT assume adding a new transmission line to an existing power grid strictly increases its robustness against cascading failures.
- **WHEN:** When planning network capacity expansions by adding transmission lines near topologies containing Braess-prone sub-structures.
- **WHY:** Because electric currents redistribute according to Kirchhoff's laws rather than free routing, inserting an additional transmission line can alter effective graph resistance unfavorably and trigger Braess's paradox, actively decreasing overall grid robustness against cascades.
- **PROOF:** 'A network approach for power grid robustness against cascading failures' experimental demonstration of Braess's paradox and specific Braess-inducing sub-structures in power grid expansion. ([source](http://arxiv.org/abs/1505.06312v1))

### `GRID-063` — cascade_percolation_modeling (`PRIMARY`)
- **DON'T:** DO NOT model power grid cascading line failures using local percolation or epidemic-spreading approximations.
- **WHEN:** When predicting post-contingency line flow increases, failure propagation paths, or minimum-yield critical line sets in transmission grids.
- **WHY:** Unlike epidemics that spread strictly to adjacent neighbors, linearized power flow redistribution after a single line failure is governed globally by resistance distance and the Moore-Penrose pseudo-inverse of the admittance matrix, causing flow surges and subsequent trips far from the initial fault.
- **PROOF:** 'Cascading Failures in Power Grids - Analysis and Algorithms' derivation using the Moore-Penrose pseudo-inverse of the admittance matrix and resistance distance, plus NP-hardness of minimum-yield line removal. ([source](http://arxiv.org/abs/1402.1780v1))

### `GRID-075` — grid_blackout_litigation (`PRIMARY`)
- **DON'T:** NEVER withhold internal utility engineering experts at trial hoping a tariff ordinary-negligence shield and bare proof of blackout occurrence will secure dismissal for lack of a prima facie case.
- **WHEN:** Defending a regulated electric utility in consolidated customer damages suits over a systemic grid blackout where the plaintiff concedes only the occurrence and damages while invoking a PSC-approved ordinary-negligence tariff defense.
- **WHY:** Because continuous electrical service means a grid failure signals an internal defect known exclusively to the utility's own specialists, withholding defendant-controlled experts forces the court to draw adverse inferences from the occurrence itself rather than dismissing for failure to prove a prima facie case.
- **PROOF:** Shankman v. Consolidated Edison Co. (Civ. Ct. City of N.Y., 1978-04-07), concerning the July 13-14, 1977 New York City power blackout, citing Texas Power & Light Co. v. Bristow, 213 S.W. 702, 705. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-076` — gas_electric_interdependence (`PRIMARY`)
- **DON'T:** NEVER rely on a merchant cogeneration plant's flowing pipeline gas as the peak winter diversion backstop for non-interruptible firm gas customers without supply obligations independent of power plant dispatch.
- **WHEN:** A local distribution company prohibited by PSC order from interrupting ~14,000 firm residential and small-business gas customers contracts for December-March gas diversion credits with an industrial cogeneration facility.
- **WHY:** If the cogeneration plant's electricity offtake agreement terminates during the off-peak summer months, the plant halts generation and sharply reduces gas flowing through the utility's pipeline, stranding the utility's winter curtailment reserve months before December peak demand hits.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div., 2000-04-06), where the Massena cogeneration facility stopped generating after its Niagara Mohawk power sale ended in June 1998, cutting pipeline gas flow ahead of December 1998 winter diversion demand despite a $375,000/yr reservation credit. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-077` — ancillary_services_ratemaking (`PRIMARY`)
- **DON'T:** NEVER assume building a dedicated generating station to self-supply FERC-mandated regulation service guarantees full recovery of the plant's proposed tariff rate under 16 U.S.C. § 824d(a).
- **WHEN:** A transmitting electric utility replaces expensive FERC-approved third-party regulation-service purchases by constructing its own dedicated regulating power plant and filing a revised cost-recovery rate.
- **WHY:** FERC retains statutory authority under 16 U.S.C. § 824d(a) to find the utility's proposed self-supply regulation rate unjust and unreasonable, unilaterally substitute a lower modified rate, and order retroactive customer refunds for the overcollected rate differential.
- **PROOF:** Nw. Corp. v. Fed. Energy Regulatory Comm'n (D.C. Cir., 2018-03-16), denying APA review after FERC rejected NorthWestern's revised self-supply regulation-service rate, imposed a lower modified rate, and ordered customer refunds. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-078` — gas_supply_contracting (`PRIMARY`)
- **DON'T:** NEVER rely on a contractual consequential or lost-profits damages disclaimer to block market-spread recovery when shorting a take-or-pay gas buyer that holds contractual resale rights.
- **WHEN:** A take-or-pay Gas Purchase Agreement at a fixed Commodity Charge grants the buyer discretion either to burn gas in its cogeneration plant or to resell the gas to third parties, and spot gas spikes 5x-10x during supplier curtailment.
- **WHY:** Because the buyer holds an express contractual right to resell the contracted commodity, the lost market value of undelivered gas during a 5x-10x price spike constitutes compensable direct benefit-of-the-bargain damages rather than barred consequential lost profits.
- **PROOF:** Cherokee County Cogeneration Partners, L.P. v. Dynegy Marketing & Trade, 305 S.W.3d 309 (Tex. App.—Houston [14th Dist.] 2009-12-22), reversing summary judgment for Dynegy after gas prices rose 5x-10x above the Commodity Charge during Aug 29-Oct 3, 2005 hurricane curtailments. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-079` — force_majeure_governance (`PRIMARY`)
- **DON'T:** DO NOT draft a natural gas force majeure 'full particulars' clause without an explicit, enforceable right to audit the supplier's financial and supply records during market spikes.
- **WHEN:** Sourcing physical fuel for a cogeneration plant under a take-or-pay gas contract exposed to correlated Gulf Coast hurricane force majeure declarations and 5x-10x spot price spikes.
- **WHY:** Without an enforceable audit mechanism over supplier records, a supplier declaring force majeure can short full contract volumes and refuse financial-record verification, forcing the buyer into prolonged diminished-capacity operation and multi-year litigation to challenge the excuse.
- **PROOF:** Cherokee County Cogeneration Partners, L.P. v. Dynegy Marketing & Trade, 305 S.W.3d 309 (Tex. App.—Houston [14th Dist.] 2009-12-22), where Dynegy declared force majeure after Hurricanes Katrina and Rita, refused Cherokee's financial-record audit demand, and forced diminished-capacity cogen operation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-080` — retail_gas_prudence_preemption (`PRIMARY`)
- **DON'T:** NEVER assume FERC approval of a wholesale natural gas supplier's tariff rate federally preempts a state PUC from disallowing retail pass-through based on imprudent supplier selection.
- **WHEN:** A regulated gas distribution utility purchases wholesale gas at FERC-approved interstate rates instead of cheaper available alternative sources and seeks automatic retail cost pass-through from a state commission.
- **WHY:** While FERC sets wholesale rates, evaluating the prudence of a utility's purchasing choice between competing gas sources is exclusively reserved to state regulation, so state disallowance of imprudent pass-throughs survives federal preemption, Commerce Clause, and takings challenges.
- **PROOF:** Kentucky West Virginia Gas Co. v. Pennsylvania Public Utility Commission (3d Cir., 1988-01-19), upholding Pa. Act 74 (66 Pa.C.S.A. §§ 1307(f), 1317-18) against Supremacy Clause, Commerce Clause, and Due Process taking challenges by Equitable Gas. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-081` — gas_transportation_tariffs (`PRIMARY`)
- **DON'T:** NEVER price a special industrial gas transportation discount below the regulator-approved tariff floor while assuming any resulting revenue shortfall can be recovered from captive customers.
- **WHEN:** A gas utility negotiates a special below-floor transportation discount contract (below the T-2 minimum floor of $0.2367/Mcf) to retain major industrial plants.
- **WHY:** State utility commissions can condition approval of below-floor special discount contracts on an explicit prohibition against socializing the revenue shortfall onto other ratepayers, forcing utility shareholders to absorb 100% of the discount gap.
- **PROOF:** Consumers Power Co. v. Public Service Commission, 226 Mich. App. 12, 572 N.W.2d 222 (1997-10-17), affirming the Michigan PSC proviso prohibiting recovery of revenue shortfalls below the $0.2367/Mcf T-2 tariff floor on James River Corp. discount contracts. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-082` — oil_pipeline_tariffs (`PRIMARY`)
- **DON'T:** DO NOT treat a regulator-imposed interim crude oil pipeline tariff during a 7-month statutory suspension as genuinely voluntary or commercially avoidable by sitting out the suspension period.
- **WHEN:** An interstate common-carrier oil pipeline files an initial tariff and faces a seven-month statutory rate suspension paired with an agency-fixed interim rate.
- **WHY:** Because zero crude oil can legally flow through a common-carrier pipeline without a filed tariff, suspending operations for seven months is commercially impossible, leaving carriers economically compelled to accept unreviewable interim tariffs to commence throughput.
- **PROOF:** Mobil Alaska Pipeline Co. v. United States (5th Cir., 1977-07-29) (Roney, J., dissenting), analyzing ICC suspension of initial Trans-Alaska Pipeline rates under the Interstate Commerce Act and 43 U.S.C.A. § 1651. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-083` — upstream_netback_economics (`PRIMARY`)
- **DON'T:** NEVER evaluate an affiliate-owned crude oil pipeline tariff reduction solely by downstream delivered or retail fuel prices while ignoring wellhead netback and royalty incidence.
- **WHEN:** Regulating or modeling transportation tariff adjustments on an affiliate-owned crude trunkline where downstream delivery prices are unaffected by transport charges.
- **WHY:** Transportation tariff adjustments pass directly backward into the wellhead price of crude rather than consumer prices, distorting netbacks for non-affiliated shippers and directly reducing ad valorem royalty revenues owed to states and mineral owners.
- **PROOF:** Mobil Alaska Pipeline Co. v. United States (5th Cir., 1977-07-29) (Roney, J., dissenting), noting that TAPS interim transportation rate adjustments left delivery and consumer prices unchanged while directly altering wellhead oil prices and royalties to the State of Alaska and property owners. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-084` — pipeline_right_of_way (`PRIMARY`)
- **DON'T:** NEVER rely on existing revocable railroad crossing licenses for a first pipeline as legal authorization to lay a parallel second pipeline across railroad rights-of-way.
- **WHEN:** Constructing a second parallel hydrocarbon or anhydrous ammonia pipeline along a corridor that intersects railroad easements originally crossed under revocable license agreements.
- **WHY:** Revocable crossing licenses are site- and facility-specific and convey no permanent easement for additional parallel lines, exposing multi-million-dollar interstate pipeline buildouts to injunctions and statutory eminent-domain delays at every intersecting track crossing.
- **PROOF:** Mid-America Pipe Line Co. v. Missouri Pacific Railroad (D. Kan., 1969-02-08), where Mid-America's 1960 petroleum line crossed under revocable licenses, leaving its parallel $13,300,000 anhydrous ammonia pipeline blocked at 7 Kansas crossings pending K.S.A. 17-618 eminent-domain litigation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-085` — fuel_adjustment_reconciliation (`PRIMARY`)
- **DON'T:** NEVER treat an automatic purchased-gas adjustment tariff that passes fuel costs through without prior commission approval as immune from retroactive prudence disallowance.
- **WHEN:** A gas utility recovers fuel or pipeline transportation capacity costs through an automatic purchased-gas adjustment clause while retiring legacy peaking assets such as a propane plant.
- **WHY:** Automatic rate adjustments remain subject to mandatory annual reconciliation hearings in which the utility bears the statutory burden of proof, allowing regulators to attack prior asset-retirement decisions and disallow replacement pipeline capacity costs long after rates took effect.
- **PROOF:** Illinois Power Co. v. Illinois Commerce Commission, 339 Ill. App. 3d 425, 790 N.E.2d 377 (2003-05-09), detailing mandatory annual 220 ILCS 5/9-220(a) prudence reconciliations where the ICC found Freeburg propane plant retirement imprudent and disallowed pipeline capacity costs (reversed on appeal). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-086` — natural_gas_pipeline_ratemaking (`PRIMARY`)
- **DON'T:** NEVER issue an NGA Section 5 order condemning a pipeline's selective discounting and imposing another pipeline's policy without an adequate individualized explanation.
- **WHEN:** When FERC acts under Section 5 of the Natural Gas Act to invalidate a natural gas pipeline's selective discounting practice and compel adoption of discounting policies from prior orders issued to other pipelines.
- **WHY:** Under Natural Gas Act Section 5 review in the D.C. Circuit, wholesale importation of discounting rules from other pipelines' orders without an adequate explanation for why the target pipeline's selective discounting is discriminatory, unjust, and unreasonable fails judicial review and results in vacatur of the orders.
- **PROOF:** Williston Basin Interstate Pipeline Co. v. FERC, 358 F.3d 45 (D.C. Cir. 2004-02-20): D.C. Circuit granted Williston's petition and vacated two FERC NGA § 5 orders for failing to provide an adequate explanation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-087` — under_frequency_load_shedding (`PRIMARY`)
- **DON'T:** DO NOT delay manual or automatic load shedding once grid frequency falls below 59.4 Hz on a 60 Hz system
- **WHEN:** During an extreme generation-demand deficit when remaining online generators are bogged down by excess system load
- **WHY:** Once frequency drops below 59.4 Hz (1% below nominal 60 Hz), power plant protective relays start a countdown and trip generators offline if frequency does not recover within 9 minutes, triggering a cascading frequency drop that disconnects every generator on the grid.
- **PROOF:** Practical Engineering ("How Long Would Society Last During a Total Grid Collapse?") citing the February 2021 Texas winter storm, where grid frequency stayed below 59.4 Hz for over 4 minutes—less than five minutes short of the 9-minute relay trip threshold that would have caused total collapse. ([source](https://www.youtube.com/watch?v=_OpC4fH3mEk))

### `GRID-088` — generation_winterization_reliability (`PRIMARY`)
- **DON'T:** NEVER leave power plants and their supporting fuel or auxiliary infrastructure unweatherized against freezing temperatures
- **WHEN:** Operating power generation fleets and fuel/auxiliary supply chains in regions exposed to severe winter storms and cold snaps
- **WHY:** Freezing weather simultaneously drives massive residential heating demand while knocking unprotected plants and supporting infrastructure offline, creating an unmanageable supply shortfall that forces widespread customer disconnections and pushes the grid toward total collapse.
- **PROOF:** Practical Engineering ("How Long Would Society Last During a Total Grid Collapse?") analyzing the February 2021 Texas power crisis, where unweatherized power plants and supporting infrastructure failed simultaneously during extreme cold. ([source](https://www.youtube.com/watch?v=_OpC4fH3mEk))

### `GRID-089` — geomagnetic_induced_current_protection (`PRIMARY`)
- **DON'T:** DO NOT assume high-voltage transmission lines and static compensators are immune to earth-surface currents over hard-rock geology
- **WHEN:** Operating bulk AC transmission networks across poorly conductive bedrock shields during solar flares and coronal mass ejections
- **WHY:** Rapidly compressed geomagnetic fields induce surface electric currents that cannot dissipate into resistive hard rock, forcing them onto transmission lines where they first trip static compensators offline and trigger cascading regional blackouts.
- **PROOF:** Practical Engineering ("The Most Confusing Part of the Power Grid") citing the March 1989 geomagnetic storm over Quebec's hard-rock shield, where induced currents tripped seven static compensators first and blacked out much of Hydro-Quebec for nine hours. ([source](https://www.youtube.com/watch?v=ZwkNTwWJP5k))

### `GRID-091` — grid_black_start_restoration (`PRIMARY`)
- **DON'T:** NEVER re-energize transmission lines, substations, and consumer loads in an arbitrary order after a widespread grid collapse
- **WHEN:** Restoring bulk electricity service following a total blackout or loss of major interconnected sections of the transmission grid
- **WHY:** A de-energized grid is acutely sensitive to demand steps during restoration; reconnecting loads or lines out of sequence overwhelms the fragile initial generation before frequency and voltage stabilize, collapsing the recovering system back into a blackout.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") explaining why massive grid failures require strict black start sequencing rather than switching sections back on in any order. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-092` — inverter_black_start_and_islanding (`PRIMARY`)
- **DON'T:** DO NOT rely on grid-following solar, wind, or battery inverters to anchor an islanded microgrid or initiate a black start
- **WHEN:** Restarting a blacked-out grid section or operating an isolated electrical island without an online synchronous generator or grid-forming unit
- **WHY:** Grid-following inverters have no spinning mass and require a pre-existing stable grid frequency and voltage signal to latch onto; without a synchronous turbine or grid-forming inverter acting as the reference locomotive, they cannot export power at all.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") contrasting grid-following DC-to-AC inverters (which need an external reference like train carriages needing a locomotive) against grid-forming inverters and synchronous turbines that set their own 50 Hz reference. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-093` — grid_frequency_inertia_planning (`PRIMARY`)
- **DON'T:** NEVER displace synchronous spinning generation with zero-inertia inverter resources without maintaining adequate physical or synthetic inertia
- **WHEN:** Operating an AC power grid with high inverter-based penetration exposed to sudden generator trips or rapid demand surges
- **WHY:** Physical inertia in spinning turbines resists instantaneous speed changes and buys crucial seconds for grid controls to respond; without sufficient real or synthetic inertia, a sudden supply-demand imbalance swings frequency too fast and too far, triggering a blackout.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") explaining how spinning turbine mass buys critical seconds during sudden imbalances, whereas battery, solar, and most wind systems lack moving parts and inertia. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-094` — grid_protection_relay_configuration (`PRIMARY`)
- **DON'T:** NEVER leave protection relays or grid control equipment deployed with unverified or improperly configured trip settings
- **WHEN:** Commissioning, maintaining, or modifying protection and control equipment on bulk transmission and urban distribution networks
- **WHY:** Incorrectly set protection equipment misclassifies routine transients or local events and trips healthy transmission or generation assets offline prematurely, escalating localized anomalies into widespread urban blackouts.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") citing the 2003 London blackout caused by incorrectly set grid equipment. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-095` — inverter_ride_through_configuration (`PRIMARY`)
- **DON'T:** NEVER allow utility-scale solar and inverter-based resources to run uncoordinated power-conversion trip algorithms across a transmission grid
- **WHEN:** Operating grids where inverter-based solar and battery plants supply substantial peak share (16% to over 33% of generation) during routine line or plant faults
- **WHY:** Even without physical damage at the solar plants, disparate inverter algorithms and configuration settings react unexpectedly to a single localized grid disturbance and trip en masse, magnifying a minor 300 MW fault into a multi-gigawatt generation loss within seconds.
- **PROOF:** Practical Engineering ("Connecting Solar to the Grid is Harder Than You Think") detailing the June 4, 2022 Odessa, Texas disturbance, where a single 300 MW lightning arrestor fault caused distant solar inverters to trip simultaneously, losing 2,500 MW and dropping frequency to 59.7 Hz. ([source](https://www.youtube.com/watch?v=7G4ipM2qjfw))

### `GRID-097` — transmission_voltage_transformation (`PRIMARY`)
- **DON'T:** DO NOT feed steady direct current into standard electromagnetic transformers expecting voltage step-up or step-down transformation
- **WHEN:** Stepping generation voltage up for low-loss long-distance transmission or stepping it down at substations for safe distribution
- **WHY:** Transformers operate via electromagnetic induction between adjacent coils driven by continuously alternating current; if current does not vary as in steady DC, no secondary voltage is induced and voltage cannot be stepped up or down across the AC grid.
- **PROOF:** Practical Engineering ("How Does the Power Grid Work?") explaining why bulk grids use 60 Hz AC rather than DC: a transformer relies on varying voltage in one coil to induce voltage in the other, which fails with steady DC. ([source](https://www.youtube.com/watch?v=v1BMWczn7JM))

### `GRID-099` — grid_power_quality_and_regulation (`PRIMARY`)
- **DON'T:** DO NOT allow substation voltage or AC grid frequency to drift outside tight nominal parameters under fluctuating demand
- **WHEN:** Regulating substation output voltage and generator frequency for interconnected industrial, commercial, and residential loads
- **WHY:** Connected equipment is engineered around strict nominal voltage and 60 Hz/50 Hz frequency tolerances; voltage excursions cause destructive brownouts or surges, while frequency deviations corrupt oscillation-counting timing hardware and destabilize connected loads.
- **PROOF:** Practical Engineering ("How Does the Power Grid Work?") detailing the grid's power-quality mandate, noting that voltage swings cause damaging brownouts or surges and many devices count AC oscillations to keep time. ([source](https://www.youtube.com/watch?v=v1BMWczn7JM))

### `GRID-101` — nuclear_decay_heat_cooling (`PRIMARY`)
- **DON'T:** NEVER treat a scrammed nuclear reactor as thermally safe without continuous active water cooling.
- **WHEN:** Immediately following an automatic or manual reactor scram triggered by a grid disturbance or turbine trip.
- **WHY:** Radioactive fission byproducts continue decaying and generating ~6% of full thermal power right after shutdown (~180 MWt on a 3,000 MWt core), ~1% (~30 MWt) at one hour—enough to boil ~40 tons of water per hour—and ~0.33% (~10 MWt) at 72 hours, so halting coolant flow boils water away and uncovers the fuel.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') detailing how nine US reactors scrammed within seconds during the August 14, 2003 blackout yet still required continuous emergency diesel pump cooling to remove ~30 MW of decay heat at one hour. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-102` — nuclear_common_mode_backup_isolation (`PRIMARY`)
- **DON'T:** DO NOT place emergency diesel generators, electrical switchgear, and DC battery banks within the same physical hazard envelope or flood elevation.
- **WHEN:** Designing or auditing on-site backup power architecture for nuclear safety trains against external natural hazards.
- **WHY:** Redundant backup trains sharing one common vulnerability fail simultaneously under a single external event; losing both AC diesels and DC battery/switchgear power eliminates both motive pumping power and control-room instrumentation, leaving operators blind to core state.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') citing the March 11, 2011 Fukushima Daiichi disaster, where the tsunami flooded diesels, electrical switchgear, and batteries simultaneously within an hour, causing loss of cooling and three reactor core meltdowns. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-105` — nuclear_grid_black_start_prohibition (`PRIMARY`)
- **DON'T:** NEVER attempt to black-start a dead transmission grid using a nuclear reactor or restart a scrammed unit into an unstable grid.
- **WHEN:** Restoring bulk power system generation following a wide-area regional grid blackout.
- **WHY:** Nuclear plants require stable external offsite power to run large restart loads and maintain safe reactor operation; energizing into an unstable or dead grid risks immediate protection trips and secondary transients, forcing nuclear units to stay offline until black-start units stabilize the grid.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') noting that a nuclear plant cannot restart itself into a dead grid and that by the morning after the August 14, 2003 Northeast blackout, not a single nuclear restart had even been scheduled. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-107` — grid_state_estimator_topology_sync (`PRIMARY`)
- **DON'T:** NEVER rely on manual phone-call updates to feed external transmission line outages into a reliability coordinator's State Estimator.
- **WHEN:** Operating real-time wide-area grid monitoring across interconnected reliability coordinator and control area boundaries.
- **WHY:** Raw SCADA measurements contain errors and timing skew; when external line trips are missing from the State Estimator's topology model, its mathematical solver cannot reconcile inconsistent inputs and fails to converge, blinding downstream contingency tools until manual troubleshooting catches up.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') citing the US-Canada 240-page task force report on MISO's State Estimator failing to converge from ~noon onward on August 14, 2003 because two external line trips lacked automatic data links. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-108` — grid_rtca_n_minus_1_blindness (`PRIMARY`)
- **DON'T:** DO NOT treat a grid operating forecast as safe or 'in the green' while Real-Time Contingency Analysis (RTCA) is offline or non-convergent.
- **WHEN:** Managing bulk transmission flows during high peak demand and multiple forced generator outages.
- **WHY:** Grid flows shift across all parallel paths with every generation or load change; without active N-1 contingency simulations running on live State Estimator data, operators cannot identify which single line or unit trip will trigger an uncontrollable cascading failure.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') explaining how MISO's RTCA stayed offline until ~2 minutes before the cascade began, preventing MISO from seeing its N-1 vulnerability or issuing warnings to FirstEnergy. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-109` — reactive_power_long_distance_import (`PRIMARY`)
- **DON'T:** NEVER attempt to solve a local voltage collapse by importing reactive power (VARs) over long-distance transmission lines.
- **WHEN:** Supplying heavy inductive motor loads (such as millions of air conditioners) on hot summer peak afternoons.
- **WHY:** High-voltage transmission lines possess inherent series inductance that consumes reactive power as current travels along them; trying to wheel VARs from distant generators compounds line current and losses while failing to support local bus voltage, requiring local capacitor banks or local excitation instead.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') explaining why FirstEnergy suffered low voltages in Cleveland despite heavy real-power imports from the south while at least four local capacitor banks were out of service. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-110` — generator_overexcitation_var_trip (`PRIMARY`)
- **DON'T:** DO NOT over-excite a local power plant generator past its protection limits to compensate for out-of-service capacitor banks.
- **WHEN:** Squeezing emergency reactive power (VARs) from remaining online generators during a local voltage depression.
- **WHY:** Pushing excitation beyond safe electrical or thermal limits triggers the generator's internal protection circuit, tripping the unit completely offline; losing a critical local voltage-support generator forces even heavier real and reactive power demands onto stressed transmission lines.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') detailing how FirstEnergy pushed Eastlake Unit 5 to supply VARs with four capacitor banks out, tripping its internal protection at ~1:30 PM and removing a vital Cleveland voltage source. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-113` — transmission_thermal_sag_vegetation (`PRIMARY`)
- **DON'T:** NEVER permit tree limbs inside transmission line clearance envelopes calculated for peak thermal sag under high current and zero wind.
- **WHEN:** Operating heavily loaded overhead transmission corridors on hot, still summer afternoons with minimal convective cooling.
- **WHY:** Resistive heating combined with hot ambient air and zero wind causes conductors to thermally elongate and sag closer to the ground; once one loaded line sags into a tree and trips, current redistributes onto parallel lines (jumping 70% to 88%+), heating and sagging them into trees in a domino cascade.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') tracing the sequential sag-into-tree faults on August 14, 2003: Harding-Chamberlin (~3:00 PM), Hanna-Juniper (surging from 70% to 88% capacity, tripping ~3:30 PM), and Star-South Canton (>100% capacity, locking out at 3:40 PM). ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-114` — unmonitored_auto_recloser_lockout (`PRIMARY`)
- **DON'T:** DO NOT allow repeated automatic circuit-breaker recloser operations on a transmission line to go uninvestigated as normal transient clears.
- **WHEN:** Monitoring overloaded overhead transmission lines equipped with automatic reclosers during peak thermal conditions.
- **WHY:** Auto-reclosers re-energize a line after transient faults, masking recurring physical contact such as thermal sag into vegetation; each trip-and-reclose stresses equipment until the breaker hits its lockout limit (e.g., third trip), permanently severing the corridor and dumping load onto lower-voltage 138 kV sub-transmission lines.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') noting that the overloaded Star-South Canton line tripped and auto-reclosed twice before locking out permanently on its third sag-into-tree fault at 3:40 PM, unnoticed due to dead alarms. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-115` — transmission_line_thermal_sag (`PRIMARY`)
- **DON'T:** DO NOT run overhead transmission lines near peak current ratings without maintaining vegetation clearance below maximum thermal sag.
- **WHEN:** During peak electrical demand when high current flows through overhead conductors in warm ambient conditions.
- **WHY:** Line resistance converts excess current into heat, causing metal conductors to thermally expand and sag downward into tree limbs, creating a low-resistance ground fault, arcing fires, and massive current spikes that trip or damage equipment.
- **PROOF:** Practical Engineering (Grady) in "How Power Blackouts Work" explaining resistive heating sag into tree limbs, corroborated by Scale & What If citing three 345 kV lines sagging into trees during the August 14, 2003 Northeast blackout. ([source](https://www.youtube.com/watch?v=R_HGnc63QKU))

### `GRID-116` — power_system_relay_protection (`PRIMARY`)
- **DON'T:** NEVER rely solely on overcurrent trip thresholds for grid protection without differential current and frequency monitoring.
- **WHEN:** When configuring protective relays for substations, feeders, and interconnected transmission lines.
- **WHY:** High-current sensors cannot distinguish legitimate heavy loads from ground leaks or loss of synchronization; without differential current checks (comparing current in vs. out) and frequency monitoring, hidden faults and out-of-step components damage hardware before amps trip.
- **PROOF:** Practical Engineering (Grady) in "How Power Blackouts Work" explaining why amp-only breakers miss hidden faults without differential current and frequency synchronization relays. ([source](https://www.youtube.com/watch?v=R_HGnc63QKU))

### `GRID-117` — grid_contingency_isolation (`PRIMARY`)
- **DON'T:** NEVER trip or isolate a transmission line operating near peak capacity without accounting for instant load redistribution onto parallel lines.
- **WHEN:** During peak load periods when parallel transmission corridors are already running close to their thermal or stability limits.
- **WHY:** Isolating one faulted line automatically dumps its entire electrical load across the remaining parallel corridors, pushing those lines past their limits and triggering sequential trips in a runaway cascading blackout.
- **PROOF:** Practical Engineering (Grady) in "How Power Blackouts Work" demonstrating parallel line overload after single-line isolation and citing the 2003 U.S. Northeast and Ontario blackout. ([source](https://www.youtube.com/watch?v=R_HGnc63QKU))

### `GRID-118` — frequency_response_governors (`PRIMARY`)
- **DON'T:** DO NOT rely on mechanical turbine governors or human dispatchers to arrest grid frequency collapse within the first 2 seconds of a major trip.
- **WHEN:** Immediately after a large generator or major transmission corridor trips offline and supply drops below demand.
- **WHY:** Grid wires store almost zero energy, so in seconds 0-2 only the swing equation and spinning turbine kinetic energy govern RoCoF; governors only respond at 2-10 seconds (NERC BAL-003), and boiler pressure and water columns carry mechanical lag that lets frequency keep falling.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" analyzing the sub-2-second swing equation window versus 2-10 second NERC BAL-003 governor lag. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-119` — under_frequency_load_shedding (`PRIMARY`)
- **DON'T:** NEVER delay or disable automatic under-frequency load shedding (10-30% customer shedding under NERC PRC-006) as 60 Hz frequency approaches 58.5 Hz.
- **WHEN:** At 10-30 seconds into a severe generation deficit when primary governor response fails to stop frequency from sliding past 59.3 Hz toward 58.5 Hz.
- **WHY:** Between 58.0 and 58.5 Hz, long low-pressure steam turbine blades suffer violent resonant vibration off design frequency; plant protection relays automatically trip generators offline to save multi-million-dollar steel rotors, removing more supply and guaranteeing total grid collapse.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" detailing NERC PRC-006 step trip points (59.3 Hz down to 58.5 Hz) and low-pressure steam turbine blade resonance. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-120` — ems_situational_awareness (`PRIMARY`)
- **DON'T:** DO NOT leave congested 345 kV corridors uncurtailed when Energy Management System (EMS) alarm software freezes or reactive voltage support trips offline.
- **WHEN:** During high summer load when a major reactive-support generator trips and control room EMS alarms become unresponsive.
- **WHY:** Operators lose visibility into mounting overloads as lines sag into vegetation; in the August 14, 2003 blackout, failing to shed just 1,500 MW in northern Ohio before the Sammis-Star 345 kV line tripped turned a local tree-trimming failure into a 61.8 GW blackout across 50 million people.
- **PROOF:** Scale & What If citing the DOE/FERC/NERC joint task force report on the August 14, 2003 Northeast blackout (FirstEnergy Eastlake Unit 5 trip, frozen EMS alarm software, and Sammis-Star 345 kV trip). ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-121` — zone3_distance_relay_protection (`PRIMARY`)
- **DON'T:** DO NOT leave Zone 3 impedance relays set so that heavy power surges paired with depressed voltage are misclassified as local short circuits.
- **WHEN:** During severe transmission contingencies when tripping a major corridor forces massive current onto parallel lines and drags bus voltage down.
- **WHY:** Low voltage divided by high load current mimics fault impedance to Zone 3 relays, causing healthy parallel lines and generators to false-trip; in 2003 this mechanism knocked 531 generating units across 263 power plants offline in roughly three minutes.
- **PROOF:** Scale & What If citing the DOE/FERC/NERC investigation of the August 14, 2003 Northeast blackout following the Sammis-Star 345 kV line trip. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-122` — inverter_ride_through_compliance (`PRIMARY`)
- **DON'T:** NEVER connect utility-scale solar, wind, or battery parks using legacy grid-following inverters without NERC PRC-024 and PRC-029 ride-through compliance.
- **WHEN:** On grids with high inverter-based resource penetration experiencing overvoltage, weak reactive margins, or rapid frequency swings.
- **WHY:** Legacy grid-following inverters automatically disconnect during sharp voltage or frequency transients, amplifying the initial power loss faster than relays can react; during the April 28, 2025 Spain and Portugal blackout, 15,000 MW tripped in 5 seconds and 31 GW hit 0 Hz in 27 seconds.
- **PROOF:** Scale & What If citing the March 2026 ENTSO-E expert panel final report on the April 28, 2025 Iberian blackout and NERC PRC-024 / PRC-029 ride-through mandates. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-123` — grid_inertia_management (`PRIMARY`)
- **DON'T:** NEVER retire heavy synchronous coal, gas, hydro, or nuclear spinning mass without replacing lost rotational inertia via synchronous condensers or grid-forming storage.
- **WHEN:** When transitioning an interconnection toward inverter-based generation while maintaining system stability against sudden N-1 contingencies.
- **WHY:** Stripping physical rotational inertia shrinks the survival window between a minor fault and total collapse from minutes to seconds (pushing RoCoF past 1 Hz/s, as in Iberia's 27-second collapse), leaving mechanical governors and load-shedding relays too slow to catch the drop.
- **PROOF:** Scale & What If comparing the 3-minute 2003 steam-grid collapse against the 27-second 2025 Iberian collapse (>1 Hz/s RoCoF) and explaining synchronous condensers and grid-forming inverters. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-124` — nuclear_edg_decay_heat_cooling (`PRIMARY`)
- **DON'T:** NEVER rely on offsite grid recovery or slow-starting backup diesels exceeding 10 seconds to cool a nuclear core after reactor scram.
- **WHEN:** Immediately after a grid collapse triggers automated control rod insertion (under 3 seconds) and loss of offsite power at a nuclear plant.
- **WHY:** Halting fission does not stop radioactive fission product decay heat; without emergency diesel generators cranking on compressed air, isolating safety buses, reaching rated speed and voltage, and loading cooling pumps within 10 seconds (backed by 7-day underground fuel), core coolant circulation is lost.
- **PROOF:** Scale & What If detailing U.S. NRC emergency diesel generator 10-second loading standards and the nine U.S. reactors that tripped during the August 2003 Northeast blackout. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-125` — nuclear_station_blackout_flex (`PRIMARY`)
- **DON'T:** NEVER treat a 4-to-8-hour station blackout battery and steam-pump coping window as sufficient without hardened FLEX portable pumps and generators (>72 hours).
- **WHEN:** During a total station blackout where both offsite transmission and all onsite emergency diesel generators fail simultaneously.
- **WHY:** As the 2011 Fukushima Daiichi disaster proved, regional catastrophes outlast 4-to-8-hour DC battery coping windows (10 CFR 50.63); without rugged portable FLEX equipment (NRC Order EA-12-049) in hardened bunkers and National SAFER Response Center support, core and spent fuel pool cooling fails.
- **PROOF:** Scale & What If reviewing 10 CFR 50.63, Regulatory Guide 1.155, the 2011 Fukushima Daiichi station blackout, and NRC Order EA-12-049 (FLEX). ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-126` — hyperscale_datacenter_backup_cooling (`PRIMARY`)
- **DON'T:** DO NOT assume UPS batteries and standby diesel generators protect hyperscale AI data centers if backup cooling chillers fail to restart cleanly.
- **WHEN:** During a grid voltage collapse when city-scale data center loads transfer onto uninterruptible batteries and standby diesel generators.
- **WHY:** Even if compute racks stay powered through the UPS-to-diesel transition, any failure or delay in chiller restart causes server rack temperatures to spike within minutes, triggering emergency thermal shutdowns.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" examining hyperscale AI data center power and chiller restart failure modes. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-127` — black_start_energization_sequence (`PRIMARY`)
- **DON'T:** NEVER attempt to restart large coal, gas, or nuclear steam plants directly or energize multiple unloaded high-voltage lines simultaneously during a black start.
- **WHEN:** After a continental or regional grid hits 0 Hz and dispatchers begin restoring power from a dead interconnection.
- **WHY:** Steam plants suffer the black start paradox—requiring hundreds of MW of external AC for boiler feedwater pumps, ID fans, circulators, and exciters—so hydro or battery-cranked aero-derivative gas turbines must energize one unloaded HV line at a time in strict sequence to prevent transformer magnetizing inrush currents and voltage spikes.
- **PROOF:** Scale & What If explaining the black start paradox, hydro/aero-derivative cranking, and sequential single-line energization, reinforced by Practical Engineering on black start unisolation order. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-128` — cold_load_pickup_restoration (`PRIMARY`)
- **DON'T:** NEVER close too many distribution feeders simultaneously when reconnecting darkened neighborhoods after a blackout.
- **WHEN:** During grid restoration after power plants are synchronized and operators begin re-energizing residential and commercial distribution feeders.
- **WHY:** Outages destroy normal appliance cycling diversity so every thermostat, heat pump, AC, and water heater demands power at once while motors draw 3-5x normal running current at startup; that cold load pickup inrush spike drags frequency right back down and blacks out the newly rebuilt island.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" analyzing cold load pickup 3-5x motor startup inrush and island re-collapse. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-129` — grid_forming_virtual_inertia (`PRIMARY`)
- **DON'T:** DO NOT expect standard grid-following storage or inverter systems to stabilize a black-started island or dead grid lacking an external voltage waveform.
- **WHEN:** When using utility-scale battery energy storage systems to stabilize weak grids or support system restoration without spinning fossil turbines.
- **WHY:** Passive grid-following inverters merely track an existing sine wave and drop out or fail to establish frequency and voltage stability; only grid-forming inverters that actively synthesize an alternating voltage waveform can inject virtual inertia electronically.
- **PROOF:** Scale & What If contrasting passive grid-following inverters against next-generation grid-forming battery storage inverters for fast frequency response and virtual inertia. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-130` — transmission_relay_protection (`PRIMARY`)
- **DON'T:** DO NOT leave protective relay settings unverified on critical transmission corridors when running the grid near maximum capacity.
- **WHEN:** Operating an interconnected AC transmission grid at peak seasonal demand, such as during an extreme cold snap.
- **WHY:** A single misconfigured relay tripping one key transmission line under maximum load can trigger cascading breaker trips across interconnected lines and collapse service for tens of millions of customers.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': cites the November 9, 1965 blackout where on a freezing evening at maximum grid capacity, a single misconfigured relay tripped a key transmission breaker and cascaded into an outage for over 30 million people. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-131` — power_plant_black_start_bootstrapping (`PRIMARY`)
- **DON'T:** NEVER assume a large coal, gas, or nuclear baseload power plant can self-start from zero without an external cranking power source.
- **WHEN:** Planning or executing power plant restarts during a widespread blackout after large baseload units have tripped offline.
- **WHY:** Large plants consume 5 to 10 percent of their generated electricity (such as 18 MW at a quarter of nameplate capacity) just to power auxiliaries and excitation, requiring more than 100 typical standby generators if unsupported.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': notes power plants consume 5 to 10 percent of the electricity they generate (18 MW at a quarter nameplate capacity for his nearest plant, over 100 standby generators) and must bootstrap from designated blackstart sources. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-133` — grid_black_start_cranking_paths (`PRIMARY`)
- **DON'T:** DO NOT energize a transmission cranking path from a blackstart source before substations along the route disconnect their transformers.
- **WHEN:** Routing startup power from a designated blackstart generator over transmission lines to crank a large offline baseload plant.
- **WHY:** If intermediate substation transformers remain connected, the small blackstart source inadvertently tries to energize entire cities along the path and immediately collapses under the excessive load.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': explains that all substations along a predetermined cranking path must disconnect their transformers to isolate transmission lines before energizing them from a blackstart source. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-135` — synchronous_generator_excitation (`PRIMARY`)
- **DON'T:** DO NOT spin a synchronous generator rotor without excitation current expecting voltage output, or ignore the mechanical load excitation adds.
- **WHEN:** Bringing a synchronous three-phase generator online and ramping rotor field current with a prime mover.
- **WHY:** Without rotor excitation current there is no magnetic field and two inert coils spin with zero power output; increasing excitation builds voltage but immediately imposes heavy mechanical drag on the prime mover.
- **PROOF:** Practical Engineering (Grady) modified 3-phase car alternator model power plant demonstration: shows zero voltage with unexcited brushes and sharply rising mechanical drag on the prime mover as excitation current increases. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-136` — grid_island_synchronization (`PRIMARY`)
- **DON'T:** NEVER close a breaker connecting two energized grid islands or a generator to the grid while their AC waveforms are out of sync.
- **WHEN:** Interconnecting separately blackstarted grid islands or paralleling an online generator onto a live transmission system.
- **WHY:** Closing out of sync forces magnetic fields to equalize current instantaneously so the generators jerk and fight each other like motors, producing violent power surges and severe equipment damage.
- **PROOF:** Practical Engineering (Grady) dual-plant model demonstration: switching two out-of-sync island generators together makes them jerk and try to drive each other like motors, which would cause tremendous equipment damage at real plant scale. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-137` — synchroscope_breaker_closing (`PRIMARY`)
- **DON'T:** DO NOT close a synchronization breaker merely because the synchroscope needle passes straight up while still rotating.
- **WHEN:** Manually synchronizing a power plant or island grid to the main grid using a synchroscope or phase-difference lamp.
- **WHY:** A moving needle proves the two systems are still spinning at different frequencies; closing before the needle both stops moving and points straight up (or the phase lamp stays dark) causes destructive power surges across the breaker.
- **PROOF:** Practical Engineering (Grady) synchroscope and phase-light walkthrough: explains operators had to match both frequency and phase so the synchroscope needle both stopped moving and pointed directly up (or a phase light stayed off) before closing the breaker. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-138` — cold_load_pickup_restoration (`PRIMARY`)
- **DON'T:** DO NOT reconnect all residential and commercial distribution loads at once after an extended blackout without staged load pickup.
- **WHEN:** Restoring customer service after a prolonged summer or winter outage while newly restarted generation capacity is still tight.
- **WHY:** Loss of appliance duty-cycle diversity causes every air conditioner, furnace, fridge, freezer, and water heater to start simultaneously, compounded by inductive motor inrush currents (e.g., 28 A startup vs 4 A no-load) that spike demand.
- **PROOF:** Practical Engineering (Grady) restoration load analysis: demonstrates a table saw inductive motor drawing 28 amps at startup before settling to 4 amps, explaining why simultaneous post-outage startup of air conditioners, fridges, furnaces, and water heaters creates enormous initial demand. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-139` — nuclear_decay_heat_natural_circulation (`PRIMARY`)
- **DON'T:** NEVER stop maintaining cool feedwater in nuclear steam generators after an automatic shutdown when primary coolant pumps lose power.
- **WHEN:** Managing reactor decay heat cooling after an automatic 2–3 second shutdown during an offsite or total station blackout.
- **WHY:** Shut-down fuel continues generating decay heat; natural circulation replaces powered coolant pumps only while steam generators remain filled with cool water, otherwise heat-transport heavy water boils away and damages fuel.
- **PROOF:** Canadian Nuclear Safety Commission (CNSC) in 'Understanding Nuclear Power Plants: Total Station Blackout': explains that after automatic 2–3 second shutdown, natural circulation cools decay heat only as long as steam generators are kept filled with cool water. ([source](https://www.youtube.com/watch?v=vggzl9OngaM))

### `GRID-140` — spent_fuel_pool_cooling_shielding (`PRIMARY`)
- **DON'T:** DO NOT leave nuclear spent fuel pools unmonitored or unreplenished with manual makeup water during a prolonged total station blackout.
- **WHEN:** Operating a nuclear station during a multi-day total station blackout with irradiated fuel stored in pools (6 to 10 years post-use).
- **WHY:** Even large spent fuel pool water volumes slowly heat up from decay heat when active cooling power is lost; failing to manually add water risks uncovering the fuel, losing both cooling and radiation shielding.
- **PROOF:** Canadian Nuclear Safety Commission (CNSC) in 'Understanding Nuclear Power Plants: Total Station Blackout': notes spent fuel sits in pools for 6 to 10 years for cooling and radiation shielding, and during a total station blackout workers must manually add water as it slowly heats up. ([source](https://www.youtube.com/watch?v=vggzl9OngaM))

### `GRID-141` — nuclear_station_blackout_mitigation (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on fixed onsite standby and emergency generators without staged portable pumps, generators, and fire-truck injection.
- **WHEN:** Preparing nuclear station blackout defenses against severe external hazards such as extreme flooding or a 15 m tsunami.
- **WHY:** Extreme common-cause flooding can knock out offsite power, unit generation, and fixed standby/emergency generators simultaneously, leaving battery instrumentation, gravity reserve tanks, and portable fire-truck/pump water injection as the essential barrier against core boil-off.
- **PROOF:** Canadian Nuclear Safety Commission (CNSC) in 'Understanding Nuclear Power Plants: Total Station Blackout': cites the 2011 Fukushima Daiichi 15 m tsunami flooding all power sources and details Canada's post-Fukushima layer of portable pumps, portable generators, and fire trucks. ([source](https://www.youtube.com/watch?v=vggzl9OngaM))

### `GRID-142` — candu_calandria_vault_emergency_injection (`PRIMARY`)
- **DON'T:** NEVER abandon emergency water injection after heat-transport heavy water boils away; immediately supply fire-truck water to the calandria and vault.
- **WHEN:** Mitigating a beyond-design-basis total station blackout after limited fuel damage occurs and the 250,000 L calandria starts heating.
- **WHY:** Even after heat-transport boil-off, the 250,000 L calandria and 500,000 L reactor vault provide major cooling buffers; failing to inject emergency water into them allows complete evaporation, core collapse, and fuel melting onto the concrete slab.
- **PROOF:** Canadian Nuclear Safety Commission (CNSC) in 'Understanding Nuclear Power Plants: Total Station Blackout': emphasizes across successive stages (250,000 L calandria heating, heavy water boiling, and 500,000 L vault heating) that supplying water via fire trucks stops core collapse. ([source](https://www.youtube.com/watch?v=vggzl9OngaM))

### `GRID-143` — nuclear_containment_pressure_relief (`PRIMARY`)
- **DON'T:** DO NOT allow reactor building pressure to climb unchecked during severe heavy-water boil-off without passive relief and controlled filtered venting.
- **WHEN:** Managing containment integrity in a severe total station blackout as boiling heavy water releases radioactive steam into the reactor building.
- **WHY:** Unrelieved steam and hot gas overpressure risks breaching containment and causing unfiltered releases; engaging passive dowsing sprays (single-unit) or vacuum building relief (multi-unit) plus post-evacuation controlled filtered venting reduces pressure and radiation release.
- **PROOF:** Canadian Nuclear Safety Commission (CNSC) in 'Understanding Nuclear Power Plants: Total Station Blackout': details passive dowsing tank spray (single-unit), vacuum building relief (multi-unit), and post-evacuation controlled filtered venting to reduce pressure and radiation release. ([source](https://www.youtube.com/watch?v=vggzl9OngaM))

### `GRID-007` — grid_communications_resilience (`ENCYC`)
- **DON'T:** DO NOT depend on short-wave (HF) radio as an unbacked emergency communication link for daylight-side grid or remote energy operations during active solar cycles.
- **WHEN:** Solar flare electromagnetic bursts irradiating the daylight side of Earth's upper atmosphere with extreme ultraviolet (EUV) and X-ray radiation.
- **WHY:** Although surface equipment is shielded from the flare EUV/X-rays, absorption in the sunlit ionosphere abruptly increases ionospheric ionization, corrupting or blacking out short-wave skywave radio links when needed most.
- **PROOF:** Daylight-side short-wave radio interference during 11-year solar cycle flare events via EUV/X-ray ionospheric absorption. ([source](https://en.wikipedia.org/wiki/Solar_flare))

### `GRID-008` — grid_interconnection_policy (`ENCYC`)
- **DON'T:** DO NOT electrically isolate a large regional power grid from major synchronous national interconnections with minimal cross-border tie capacity to avoid federal oversight.
- **WHEN:** Regional grid emergencies where domestic generation trips offline while neighboring national interconnections hold surplus supply.
- **WHY:** Limited inter-tie transmission capacity physically bottlenecks emergency power imports from neighboring grids, forcing involuntary rolling blackouts or total frequency collapse.
- **PROOF:** 2021 Texas power crisis: ERCOT's separation from the two major U.S. national grids left too few external ties to import power during Winter Storm Uri, bringing the grid 4 minutes 37 seconds away from complete failure before partial shutdowns were enforced. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-010` — grid_restoration_black_start (`ENCYC`)
- **DON'T:** DO NOT rely on the external transmission network to restart a tripped power station after a grid blackout.
- **WHEN:** Total or partial grid shutdowns where external transmission lines are de-energized.
- **WHY:** Without external grid voltage to power plant auxiliaries and excitation, main generators cannot bootstrap themselves, creating a system-wide restoration deadlock unless local standby power or an energized tie-line exists.
- **PROOF:** Black-start restoration architecture: generating stations recovering from total or partial shutdown require either an on-site black-start standby generator or a dedicated tie-line to another energized generating plant/emergency generator before reconnecting main units. ([source](https://en.wikipedia.org/wiki/Black_start))

### `GRID-011` — grid_restoration_black_start (`ENCYC`)
- **DON'T:** DO NOT designate arbitrary or distant generating plants as black-start resources without dedicated black-start hardware, standby contracts, and proximity to load centers.
- **WHEN:** System restoration planning after wide-area blackouts.
- **WHY:** Non-equipped plants lack the complex self-starting hardware to energize dead buses, and plants sited far from users cannot safely re-energize long unloaded transmission paths to restore local loads.
- **PROOF:** Black-start grid planning rules: not all plants are technically suitable for black start, capability requires costly specialized technology and contractual agreements, and black-start plants must be located close to electricity users. ([source](https://en.wikipedia.org/wiki/Black_start))

### `GRID-012` — grid_scada_control (`ENCYC`)
- **DON'T:** DO NOT run regional grid control rooms on alarm software capable of silently failing without independent fallback telemetry to alert operators to overloaded line voltage drops.
- **WHEN:** High-load interconnected transmission grids experiencing line overloads and voltage depression requiring rapid operator load redistribution.
- **WHY:** Silent alarm-system failure blinds dispatchers to incipient voltage drops and line trips, turning a localized, manageable contingency into a regional cascading blackout within minutes.
- **PROOF:** Northeast blackout of 2003: a software bug in FirstEnergy's control-room alarm system left operators unaware of the need to redistribute load after overloaded lines dropped in voltage, cascading a local outage into a collapse affecting 55 million people across 8 U.S. states and Ontario. ([source](https://en.wikipedia.org/wiki/Northeast_blackout_of_2003))

### `GRID-014` — grid_transmission_resilience (`ENCYC`)
- **DON'T:** DO NOT leave isolated grid sub-regions dependent on a single subsea or overland transmission link without dedicated local contingency generation.
- **WHEN:** Peripheral or islanded electricity zones fed by single-corridor transmission cables exposed to severe weather.
- **WHY:** When storms sever the feeder corridor or trigger a mainland cascading grid trip, unbacked peripheral networks have no local synchronous source to island onto and suffer total blackout.
- **PROOF:** 2016 South Australian blackout: storm damage triggered a cascading transmission collapse cutting power to 850,000 SA customers, while Kangaroo Island retained supply via its local power station built specifically for Backstairs Passage subsea cable failure contingency. ([source](https://en.wikipedia.org/wiki/2016_South_Australian_blackout))

### `GRID-015` — grid_winterization_generation (`ENCYC`)
- **DON'T:** DO NOT skip cold-weather winterization on natural gas infrastructure and wind turbines in warm-climate power grids.
- **WHEN:** Multi-day sub-freezing winter storms striking grids heavily reliant on uninsulated natural gas supply and thermal/wind generation.
- **WHY:** Unwinterized gas supply chains and thermal/wind plants freeze offline simultaneously just as electric heating demand peaks, collapsing available generation capacity.
- **PROOF:** 2021 Texas power crisis (Winter Storm Uri): failure to winterize natural gas systems (which suffered >5x the output drop of wind turbines) and wind turbines left >4.5 million homes/businesses powerless, killed 246–702 people, and caused >=$26.5 billion in damages. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-016` — high_voltage_electrical_safety (`ENCYC`)
- **DON'T:** NEVER rely on Category-4 arc-flash PPE alone as protection against high-energy electrical arc faults without engineering or procedural blast controls.
- **WHEN:** Energized electrical systems where a phase-to-ground or phase-to-phase air fault can vaporize conductors into rapidly expanding plasma.
- **WHY:** An arc fault generates both radiative heat/light (arc flash) and a supersonic shockwave from rapidly expanding plasma (arc blast); Category-4 PPE shields against fatal flash burns but cannot stop violent concussion, molten metal, or flying debris from a large blast.
- **PROOF:** Category-4 arc-flash PPE failure limits against supersonic plasma arc-blast concussion, molten metal, and flying projectiles in high-voltage arc faults. ([source](https://en.wikipedia.org/wiki/Arc_flash))

### `GRID-017` — hydro_dam_engineering (`ENCYC`)
- **DON'T:** DO NOT design or construct earthen/embankment dams by maximizing water-retention storage while neglecting spillway flood-discharge capacity and structural build quality.
- **WHEN:** Major embankment dams built under rapid-mobilization quotas in typhoon-exposed river basins.
- **WHY:** Undersized flood-discharge pathways and degraded structural integrity prevent controlled drawdown during extreme inflow, causing overtopping and cascading dam breaches downstream.
- **PROOF:** 1975 Banqiao Dam failure (Henan, China): Banqiao and 61 other dams collapsed after Typhoon Nina, flooding 12,000 km2, collapsing 5–6.8 million houses, and killing 26,000–240,000 people after Great Leap Forward construction prioritized water retention over flood prevention and compromised dam quality. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-018` — hydro_dam_engineering (`ENCYC`)
- **DON'T:** DO NOT size dam flood-control capacity solely to nominal 1-in-1,000-year daily rainfall averages (e.g., 300 mm/day) without margin for an entire year's rainfall arriving in 24 hours.
- **WHEN:** Hydrological design of reservoirs located in stalled-typhoon or extreme convective rainfall corridors.
- **WHY:** Extreme cyclonic stagnation can deliver >3.5x the 1,000-year daily design storm in one day, exhausting reservoir freeboard and overwhelming spillways before emergency releases can compensate.
- **PROOF:** 1975 Banqiao Dam failure: Banqiao Dam was engineered for a 1-in-1,000-year rainfall event of 300 mm/day, but Typhoon Nina dropped 1,060 mm in a single day near the storm center, exceeding normal annual rainfall. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-019` — hydro_dam_engineering (`ENCYC`)
- **DON'T:** DO NOT use an unarmored, untested barren hillside as an emergency dam spillway below a concrete weir.
- **WHEN:** Sustained reservoir overtopping events requiring emergency diversion away from a damaged primary concrete spillway.
- **WHY:** High-velocity spillway discharge scours bare soil far faster than anticipated, propagating headward erosion upslope until it undermines the concrete weir foundation and risks an uncontrolled reservoir wall release.
- **PROOF:** 2017 Oroville Dam crisis: diverting flow onto the never-used barren-hillside emergency spillway (Feb 11) caused rapid headward erosion that threatened to undermine the concrete weir and release a 30-foot (10 m) flood wall into the Feather River, forcing evacuation of >180,000 people. ([source](https://en.wikipedia.org/wiki/Oroville_Dam_crisis))

### `GRID-020` — hydro_dam_engineering (`ENCYC`)
- **DON'T:** DO NOT assume soils emerging from multi-year drought can absorb extreme storm runoff at baseline rates when managing reservoir inflows and damaged spillways.
- **WHEN:** Severe wet storms hitting reservoirs immediately following multi-year droughts (e.g., 5-year drought).
- **WHY:** Drought-degraded soils fail to absorb excess precipitation, accelerating reservoir rise and trapping operators between eroding an unarmored emergency spillway or exacerbating structural scour on a damaged main spillway.
- **PROOF:** 2017 Oroville Dam crisis: after a 5-year California drought, the ground could not absorb severe storm precipitation, rapidly filling Lake Oroville, fracturing the main spillway (Feb 7), forcing emergency spillway use, and worsening main spillway/hillside damage when main outflow was raised again (Feb 13). ([source](https://en.wikipedia.org/wiki/Oroville_Dam_crisis))

### `GRID-021` — hydroelectric_dam_geotechnics (`ENCYC`)
- **DON'T:** NEVER impound a high-head hydroelectric reservoir against valley slopes with documented geological instability, even when the concrete dam structure itself is statically sound.
- **WHEN:** Initial filling of deep reservoirs (e.g., 262 m dam height) flanked by slopes showing adverse geological appraisals and instability signals.
- **WHY:** Reservoir filling destabilizes the valley slope (Monte Toc), triggering a 50,000,000 m3 landslide into the lake that generates a 250 m megatsunami overtopping the intact dam crest and devastating downstream towns.
- **PROOF:** Vajont Dam disaster (ENEL/SADE, Monte Toc landslide into Piave Valley, 9 October 1963; 1,900–2,500 deaths while the 262 m dam remained almost intact). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-023` — maritime_oil_logistics (`ENCYC`)
- **DON'T:** DO NOT route oil supertankers through isolated, roadless coastal waters accessible only by air or boat using response plans that depend on rapid overland logistics.
- **WHEN:** Crude tanker transit through remote fjords or sounds lacking road and heavy-port response infrastructure.
- **WHY:** Air- and sea-only access bottlenecks containment equipment deployment immediately after a hull breach, allowing crude to oil hundreds of miles of habitat before plans can be implemented.
- **PROOF:** 1989 Exxon Valdez oil spill: grounding on Bligh Reef released >10 million US gallons (240,000 bbl) of Prudhoe Bay crude, and Prince William Sound's helicopter/plane/boat-only access crippled response plans as oil contaminated 1,300 miles of coastline. ([source](https://en.wikipedia.org/wiki/Exxon_Valdez_oil_spill))

### `GRID-025` — nuclear_grid_safety (`ENCYC`)
- **DON'T:** DO NOT leave nuclear plant backup power sources vulnerable to the same earthquake-and-tsunami hazard that knocks out the external electrical grid.
- **WHEN:** Coastal nuclear power plants sited in coupled seismic and tsunami inundation zones requiring continuous post-shutdown decay-heat removal.
- **WHY:** A common-mode external hazard severs off-site transmission and floods/destroys on-site backup generators simultaneously; losing active core cooling after reactor shutdown leads to containment breach and radionuclide release.
- **PROOF:** 2011 Fukushima Daiichi nuclear accident: the Tōhoku earthquake and tsunami caused external grid failure and damaged nearly all backup energy sources, preventing post-shutdown reactor cooling, compromising containment, and releasing radioactive contaminants. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-026` — nuclear_instrumentation_and_control (`ENCYC`)
- **DON'T:** NEVER infer primary-system pilot-operated relief valve (PORV) closure from control commands without direct physical valve-position and coolant-inventory level indication.
- **WHEN:** Pressurized reactor primary coolant loop experiencing pressure relief after a non-nuclear secondary system failure.
- **WHY:** When a PORV sticks open and instrumentation fails to display either valve position or coolant-inventory level, large amounts of water escape the pressurized isolated coolant loop unnoticed, turning a secondary trip into an unrecognized loss-of-coolant accident (LOCA) and partial core meltdown.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) partial nuclear meltdown, March 28, 1979 (INES Level 5). ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-027` — nuclear_reactor_testing_and_control (`ENCYC`)
- **DON'T:** NEVER execute a blackout-cooling test or trigger reactor shutdown from an unstable low-power state in a reactor with positive-surge design flaws.
- **WHEN:** Performing a station-blackout cooling simulation after an accidental drop in reactor power leaves the core in an unstable operating condition.
- **WHY:** Shutting down the reactor from an unstable regime activates underlying design flaws that drive a massive uncontrollable power surge, rupturing reactor components, losing coolant, and causing steam explosions, core meltdown, and a radioactive core fire.
- **PROOF:** Chernobyl Nuclear Power Plant Unit 4 explosion and meltdown, 26 April 1986 (INES Level 7; US$700 billion estimated cost). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `GRID-030` — power_grid_dispatch_margins (`ENCYC`)
- **DON'T:** DO NOT operate transmission corridors within ~10 MW of an uncharacterized damping limit or assume operators will receive advance warning before oscillations turn unstable.
- **WHEN:** High-transfer AC grids operating with decaying oscillations near their stability damping boundary.
- **WHY:** A power-flow increment as small as 10 MW can flip the grid from stable decaying oscillations into growing-amplitude instability, while operators frequently receive zero warning because pinpointing instability sources in live grids remains difficult.
- **PROOF:** 1996 Western North America blackouts and Northeast blackout of 2003 (10 MW flow-margin bifurcation threshold in grid oscillation damping). ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-031` — power_grid_protection_dynamics (`ENCYC`)
- **DON'T:** DO NOT rely on slow manual operator response as the primary mitigation for geomagnetic storms on long-distance transmission grids.
- **WHEN:** Severe-to-extreme geomagnetic storms during active solar cycles (e.g., Solar Cycle 22) exhibiting exceptionally rapid onset upon Earth impact.
- **WHY:** Exceptionally rapid storm onset drives GIC-induced transmission collapse faster than manual dispatchers can diagnose and reconfigure the grid, resulting in multi-hour system-wide blackouts.
- **PROOF:** March 13, 1989 geomagnetic storm causing a 9-hour outage of Hydro-Québec's electricity transmission system. ([source](https://en.wikipedia.org/wiki/March_1989_geomagnetic_storm))

### `GRID-032` — power_grid_protection_relays (`ENCYC`)
- **DON'T:** DO NOT allow sequential automatic protection relay openings during lightly damped low-frequency grid oscillations without accounting for damping loss.
- **WHEN:** Cascading line/equipment faults occurring while an interconnected grid is already oscillating below 1 Hz (e.g., 0.26 Hz).
- **WHY:** Each automatic protection relay trip removes transmission paths and strips away system damping, accelerating oscillation amplitude growth and breaking the synchronous network into isolated blackout islands.
- **PROOF:** 1996 Western North America blackouts (sequence of faults and automatic protection relay openings caused loss of damping and system islanding). ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-033` — power_grid_space_weather (`ENCYC`)
- **DON'T:** DO NOT operate interconnected electric power distribution grids unhardened against quasi-DC geomagnetically induced currents (GICs) during solar maxima.
- **WHEN:** Coronal mass ejections (CMEs) or corotating interaction regions (CIRs) compress Earth's magnetosphere and amplify magnetospheric/ionospheric currents.
- **WHY:** Enhanced electric fields and currents in the magnetosphere and ionosphere drive ground-induced currents (GICs) into grounded transmission infrastructure, tripping and disrupting regional electric power distribution.
- **PROOF:** 1989 geomagnetic storm disruption of electric power distribution across most of Quebec. ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))

### `GRID-034` — power_grid_stability_and_damping (`ENCYC`)
- **DON'T:** DO NOT dismiss sustained sub-1 Hz power-flow oscillations following grid disturbances as harmless negative-feedback control ringing.
- **WHEN:** Interconnected AC power grids exhibiting low-frequency (< 1 Hz) periodic power-flow swings after switching events or faults.
- **WHY:** Because oscillations originate from negative feedback in grid control algorithms, insufficient system damping allows oscillation amplitudes to grow instead of decay, ultimately fracturing the interconnected grid into disconnected islands and blacking out customers.
- **PROOF:** 1996 Western North America blackouts (0.26 Hz oscillations for ~30 seconds after each disturbance); Northeast blackout of 2003; 2009 Texas sub-synchronous oscillations. ([source](https://en.wikipedia.org/wiki/Grid_oscillation))

### `GRID-037` — renewables_grid_integration (`ENCYC`)
- **DON'T:** DO NOT integrate high-penetration variable solar generation into a utility grid without matching fast-dispatchable generation to cover non-solar demand ramps.
- **WHEN:** Utility-scale grids with substantial daytime solar PV capacity where peak consumer demand does not align with solar output.
- **WHY:** Variable solar depresses midday net demand and drops off abruptly relative to evening demand, creating a timing imbalance that destabilizes grid supply unless dispatchable units ramp in to fill the gap.
- **PROOF:** CAISO Duck Curve (coined 2012): subtracting variable solar output from daily demand reveals a deep daytime net-load trough and steep timing imbalance that must be filled by dispatchable generation. ([source](https://en.wikipedia.org/wiki/Duck_curve))

### `GRID-038` — reservoir_emergency_mitigation (`ENCYC`)
- **DON'T:** DO NOT delay reservoir drawdown until slope failure is imminent, and DO NOT underestimate maximum credible landslide volume when sizing drawdown margins.
- **WHEN:** Active reservoir slope instability displaying danger signals and adverse stability appraisals during impoundment.
- **WHY:** Underestimating slide volume and initiating lake drawdown too late—when failure is almost imminent—leaves enough impounded water behind the dam for the landslide to displace a catastrophic overtopping wave.
- **PROOF:** Vajont Dam disaster (ENEL late lake-lowering attempt before the 9 October 1963 Monte Toc collapse). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-043` — wireline_and_grid_protection (`ENCYC`)
- **DON'T:** DO NOT run long grounded metallic wirelines (telegraph, communications, or control circuits) without GIC/surge isolation during extreme CME-driven geomagnetic storms.
- **WHEN:** Extreme geomagnetic storms driven by major solar coronal mass ejections impacting Earth's magnetosphere.
- **WHY:** Geomagnetically induced currents energize long metallic conductors directly to hazardous potentials and currents, igniting facility fires and electrocuting operators at terminals.
- **PROOF:** Carrington Event (September 1859), which disabled parts of the US telegraph network, started fires, and electrically shocked telegraph operators. ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))

## Tier A — Empirical Failure Modes & Postmortems (39)

### `GRID-056` — adversarial_substation_hardening (`PRIMARY`)
- **DON'T:** NEVER rely on deterministic load-based (DLB) station hardening against adaptive adversaries even when it matches minimax performance on average.
- **WHEN:** When allocating limited cyber-physical hardening budgets across substations and generators under resource asymmetry favoring attackers.
- **WHY:** Power grids contain low-load yet high-payoff topological nodes that load-ranked heuristics leave undefended; an adaptive attacker computing a best response to DLB exploits those unprotected nodes to trigger larger cascading customer outages than under a minimax defense.
- **PROOF:** 'Power Grid Defense Against Malicious Cascading Failure' empirical game-theoretic evaluation on a real-world power grid network showing DLB underperforms minimax against best-response attacks due to low-load, high-payoff nodes. ([source](http://arxiv.org/abs/1401.1086v1))

### `GRID-057` — centralized_capacity_optimization (`PRIMARY`)
- **DON'T:** DO NOT optimize transmission line capacities purely on economic cost under centralized generation architectures.
- **WHEN:** When sizing transmission corridors and generation siting in national-scale high-voltage grids dominated by centralized bulk generation.
- **WHY:** Economic line-capacity minimization directly conflicts with dynamical grid stability, and centralized generation renders the network topology more susceptible to disturbances so that a single overloaded transmission line can cascade into a nationwide blackout.
- **PROOF:** 'Dynamical modelling of cascading failures in the Turkish power grid' citing the 2015 Turkish power grid cascading failure triggered by one overloaded line affecting ~75 million people. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-058` — topological_robustness_metrics (`PRIMARY`)
- **DON'T:** DO NOT assess or optimize power grid cascade robustness using purely topological graph metrics that ignore Kirchhoff's laws.
- **WHEN:** When ranking transmission grid designs or deliberate-attack vulnerabilities across meshed AC/DC power networks.
- **WHY:** Purely topological connectivity metrics fail to capture electrical power flow allocation governed by Kirchhoff's laws, misestimating true grid robustness compared to physics-aware metrics such as effective graph resistance.
- **PROOF:** 'The Impact of the Topology on Cascading Failures in Electric Power Grids' (IEEE 118-bus system validation of effective graph resistance over purely topological metrics). ([source](http://arxiv.org/abs/1401.4473v1))

### `GRID-060` — stochastic_renewable_penetration (`PRIMARY`)
- **DON'T:** DO NOT treat stochastic renewable distributed generation as functionally equivalent to classical local distributed generation for grid stability.
- **WHEN:** When scaling distributed renewable generation penetration on multi-bus transmission and distribution grids up to 2000-bus scale.
- **WHY:** Unlike classical local generation that buffers anomalous consumption peaks, renewable sources inject intrinsically erratic power inputs; increasing their penetration drives the grid through a sharp failure transition rather than gradual capacity degradation.
- **PROOF:** 'Cascade Failures from Distributed Generation in Power Grids' simulations on IEEE test networks up to 2000 buses demonstrating a sharp transition to cascade failure under erratic renewable penetration. ([source](http://arxiv.org/abs/1209.3733v2))

### `GRID-061` — n_minus_1_load_monotonicity (`PRIMARY`)
- **DON'T:** DO NOT assume large-blackout cascading failure risk increases monotonically with system load level, even in N-1 secure grids.
- **WHEN:** When assessing expected blackout size across varying load regimes in transmission systems that already satisfy N-1 security criteria.
- **WHY:** Cascading risk depends heavily on pre-contingency dispatch states and multi-branch outage interactions, causing expected large-blackout risk to vary non-monotonically with system load rather than simply rising at peak demand.
- **PROOF:** 'Changes in Cascading Failure Risk with Generator Dispatch Method and System Load Level' Monte Carlo outage studies on N-1 secure IEEE RTS and 2383-bus cases. ([source](http://arxiv.org/abs/1308.5474v2))

### `GRID-062` — min_cost_generator_dispatch (`PRIMARY`)
- **DON'T:** DO NOT schedule generator dispatch strictly by minimum economic cost without constraining long-distance power transfers.
- **WHEN:** When determining pre-contingency generator dispatch schedules across spatially distributed transmission networks subject to random branch outages.
- **WHY:** Minimum-cost economic dispatch concentrates generation at distant low-cost units and induces larger long-distance power transfers, which stresses intermediate corridors and increases expected cascading blackout sizes when branch contingencies occur.
- **PROOF:** 'Changes in Cascading Failure Risk with Generator Dispatch Method and System Load Level' comparison of pre-contingency dispatch methods on IEEE RTS and 2383-bus power grids. ([source](http://arxiv.org/abs/1308.5474v2))

### `GRID-064` — steady_state_cascade_approximation (`PRIMARY`)
- **DON'T:** DO NOT certify power grids against cascading failures using only sequences of steady-state power flow snapshots.
- **WHEN:** When evaluating national-scale AC transmission network resilience and line-trip propagation following disturbances.
- **WHY:** Cascading failures exhibit sub-minute flow transients on the order of seconds that interact with generator synchronization dynamics; steady-state step-by-step approximations omit these transient overshoots and miss dynamically induced secondary failures.
- **PROOF:** 'Dynamically induced cascading failures in power grids' analysis of synchronization dynamics across national European power grids showing second-scale flow transients drive collective cascades. ([source](http://arxiv.org/abs/1707.08018v2))

### `GRID-065` — line_tolerance_first_order_collapse (`PRIMARY`)
- **DON'T:** DO NOT expect gradual or linear load-loss degradation when transmission line tolerance alpha lies in the 1 < alpha < 2 regime.
- **WHEN:** When operating transmission grids with line maximal-to-initial load tolerance ratio 1 < alpha < 2 under single-line failure contingencies.
- **WHY:** Blackout yield follows a bimodal distribution characteristic of a first-order phase transition: a single random line trip either causes negligible current loss or escalates with high probability into a massive cascade leaving final consumed yield below 80%.
- **PROOF:** 'A study of cascading failures in real and synthetic power grid topologies using DC power flows' on the US Western Interconnect (USWI) and DADA topologies showing bimodal first-order collapse to <80% yield for 1 < alpha < 2. ([source](http://arxiv.org/abs/1609.07395v1))

### `GRID-066` — blackout_latent_period_monitoring (`PRIMARY`)
- **DON'T:** DO NOT delay cascade intervention simply because initial line overloads are few and served load yield remains high after a line trip.
- **WHEN:** During the early time steps immediately following an initial transmission line failure on grids susceptible to major cascading blackouts.
- **WHY:** Major blackouts exhibit a latent period whose duration scales with line tolerance alpha, during which only a few lines appear overloaded and yield stays high; treating that quiet window as steady containment forfeits the critical early-intervention period before abrupt collapse.
- **PROOF:** 'A study of cascading failures in real and synthetic power grid topologies using DC power flows' (USWI DC power flow study identifying a latent period proportional to line tolerance alpha before collapse). ([source](http://arxiv.org/abs/1609.07395v1))

### `GRID-067` — hidden_relay_failure_modeling (`PRIMARY`)
- **DON'T:** DO NOT evaluate targeted-attack cascade resilience with structural or linear flow models that omit relay hidden failures and transient stability.
- **WHEN:** When simulating cascading outage extent under simultaneous cyber or physical attacks on critical transmission and control elements.
- **WHY:** Attacks introduce electromechanical transient instabilities and trigger dormant hidden failures in protection systems, causing relay misoperations that disconnect intact lines and drive severe cascades invisible to static structural or linear flow analyses.
- **PROOF:** 'Cascading Failures in Power Grids' dynamic stability and hidden-failure protection modeling of simultaneous targeted attacks on national power systems. ([source](http://arxiv.org/abs/2209.08116v2))

### `GRID-068` — targeted_physical_attack_hardening (`PRIMARY`)
- **DON'T:** DO NOT concentrate grid hardening exclusively on cyber defenses or broad-area blast scenarios while leaving small sets of critical physical assets exposed.
- **WHEN:** When prioritizing national power grid hardening budgets across physical substations, transmission corridors, and cyber protection layers.
- **WHY:** While a large-area tactical strike inflicts heavy local damage without necessarily inducing a regional cascade, simultaneously disabling a small number of critical physical components triggers transient instabilities and protection misoperations that propagate outages over a wide region.
- **PROOF:** 'Cascading Failures in Power Grids' comparative analysis showing simultaneous targeted small-component attacks trigger wide regional cascades whereas broad tactical strikes need not. ([source](http://arxiv.org/abs/2209.08116v2))

### `GRID-069` — grid_islanding_source_distribution (`PRIMARY`)
- **DON'T:** DO NOT deploy network-partitioning islanding algorithms for cascading-failure isolation when distributed generation sources are clustered or poorly distributed.
- **WHEN:** When partitioning an interconnected power grid (e.g., IEEE 118/300-bus or WSCC 179-bus scale) into fault-isolated islands to halt an overload cascade.
- **WHY:** Fault-isolation partitioning relies on well-distributed local generation to sustain separated subgrids; when distributed sources are sparse or poorly distributed, the partitioning algorithm fails to carve out small self-contained islands and instead merges buses into oversized superislands that cannot contain the cascade.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): islanding partitioning simulations on IEEE 118, IEEE 300, and WSCC 179-bus models show island formation degrades into superislands unless distributed sources are well distributed. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-070` — grid_homogeneous_load_shedding (`PRIMARY`)
- **DON'T:** NEVER rely on homogeneous (uniform) load reduction across grid buses as the primary mitigation against an active cascading failure when targeted shedding is available.
- **WHEN:** During active overload cascades on multi-bus transmission networks (such as IEEE 118-bus, IEEE 300-bus, or WSCC 179-bus systems).
- **WHY:** Although homogeneous load reduction is simpler to implement, shedding load uniformly across all buses fails to prioritize relief on the bottleneck corridors propagating the overload, leaving the cascade substantially worse mitigated than under targeted load reduction.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): cascading-failure mitigation comparisons on IEEE 118, IEEE 300, and WSCC 179-bus networks show Targeted Load Reduction is much more effective than Homogeneous Load Reduction. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-071` — grid_topology_proxy_robustness (`PRIMARY`)
- **DON'T:** DO NOT extrapolate a power grid's cascading-failure robustness from synthetic graphs that only match aggregate network characteristics without preserving exact topology.
- **WHEN:** When evaluating topological resilience or designing grid upgrades against cascading failures using IEEE 118/300-bus benchmark equivalents or generated surrogate graphs.
- **WHY:** Generated graphs engineered to match the statistical characteristics of IEEE test networks still exhibit higher robustness to cascading failures than the actual IEEE test topologies, meaning surrogate models with matched summary metrics systematically underpredict real-topology cascade vulnerability.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): generated graphs with characteristics similar to IEEE 118 and IEEE 300 test systems consistently proved more robust to cascading failures than the actual test topologies. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-072` — grid_n_minus_1_cascade_efficiency (`PRIMARY`)
- **DON'T:** NEVER treat a single-substation outage in an interconnected transmission grid as a localized N-1 perturbation bounded by the <1% topological node loss.
- **WHEN:** When assessing single-node contingency risk or transmission efficiency resilience on large interconnected networks such as the North American power grid.
- **WHY:** Long-distance interconnectivity propagates disturbances across the network via load redistribution onto neighboring substations; disrupting a single substation triggers an overload cascade across 40% of transmission substations and can cause a 25% drop in overall transmission efficiency.
- **PROOF:** Modeling Cascading Failures in the North American Power Grid (arXiv:cond-mat/0410318v1): modeling actual North American grid topology with substation load/overload behavior shows 40% of transmission substations trigger cascading failures when disrupted, with single-substation loss causing up to 25% transmission efficiency loss. ([source](http://arxiv.org/abs/cond-mat/0410318v1))

### `GRID-073` — grid_sequential_outage_nonlinearity (`PRIMARY`)
- **DON'T:** DO NOT model sequential multi-substation outages as causing linearly compounding cascade efficiency losses after an initial substation disruption.
- **WHEN:** When forecasting marginal transmission efficiency degradation across successive substation removals on the North American power grid after an initial overload cascade.
- **WHY:** A single critical substation removal inflicts the primary nonlinear jump in damage (up to 25% transmission efficiency loss via overload cascade), whereas subsequent node removals produce only incremental degradation in line with topological resilience to <1% node loss.
- **PROOF:** Modeling Cascading Failures in the North American Power Grid (arXiv:cond-mat/0410318v1): systematic node-disruption modeling finds that a single substation loss inflicts substantial cascade damage while subsequent removals produce only incremental effects. ([source](http://arxiv.org/abs/cond-mat/0410318v1))

### `GRID-074` — grid_sync_control_line_protection (`PRIMARY`)
- **DON'T:** DO NOT design post-fault synchronization controllers for node-failure recovery without explicitly modeling line overflow limits and per-line protection tripping.
- **WHEN:** Following large perturbations that cause a node failure in a high-voltage transmission grid (such as the Italian high-voltage power grid) equipped with line protection mechanisms.
- **WHY:** When a node fails, power flow redistributes immediately across surviving transmission lines; if control ignores overflow constraints, the redistributed flow activates per-line protection relays and triggers a cascading sequence of line failures alongside loss of synchrony.
- **PROOF:** Multilayer control of synchronization and cascading failures in power grids (arXiv:2312.16508v1): study of the Italian high-voltage power grid shows post-node-failure flow redistribution activates per-line protection mechanisms, requiring an overflow-aware multilayer proportional-integral control formulation. ([source](http://arxiv.org/abs/2312.16508v1))

### `GRID-090` — ac_reactive_power_management (`PRIMARY`)
- **DON'T:** NEVER size or operate AC transmission capacity assuming only devices that actively consume real energy drive current flow on the grid
- **WHEN:** Managing alternating-current power flow and equipment loading across transmission lines serving diverse end-user devices
- **WHY:** Specific grid-connected devices force generators and transmission lines to produce and shuttle power through the system without actually consuming it, consuming grid capacity and causing unexpected system behavior under disturbance.
- **PROOF:** Practical Engineering ("The Most Confusing Part of the Power Grid") demonstrating on a shop grid model that certain AC-connected devices force the grid to produce and move power back and forth even without consuming it. ([source](https://www.youtube.com/watch?v=ZwkNTwWJP5k))

### `GRID-096` — contingency_reserve_and_loss_protection (`PRIMARY`)
- **DON'T:** DO NOT size system redundancy and Resource Loss Protection Criteria solely around the capacity of the single largest physical plant fault
- **WHEN:** Calculating contingency reserves and N-1 protection margins in grids with high penetrations of inverter-based generation
- **WHY:** Correlated inverter-control responses across geographically dispersed solar plants can multiply a single localized fault by more than 8x within seconds, exhausting conventional single-contingency reserves and forcing emergency customer load shedding if a second fault occurs.
- **PROOF:** Practical Engineering ("Connecting Solar to the Grid is Harder Than You Think") showing how the 300 MW Odessa lightning arrestor failure multiplied into a 2,500 MW loss (~5% of Texas demand) that nearly breached ERCOT's Resource Loss Protection Criteria. ([source](https://www.youtube.com/watch?v=7G4ipM2qjfw))

### `GRID-098` — generation_dispatch_and_ramping (`PRIMARY`)
- **DON'T:** NEVER treat large baseload thermal power plants as rapid-response peaking units to balance sudden load or renewable fluctuations
- **WHEN:** Dispatching real-time generation across mixed portfolios of slow baseload plants, peaking plants, and intermittent wind or solar resources
- **WHY:** Large baseload units require hours, days, or weeks to start up and shut down; relying on them to chase rapid demand changes or unpredictable wind and solar sloshes creates severe real-time supply-demand mismatches that destabilize grid frequency.
- **PROOF:** Practical Engineering ("How Does the Power Grid Work?") noting that large power plants take hours, days, or even weeks to start up and shut down while wind and solar create irregular power sloshes. ([source](https://www.youtube.com/watch?v=v1BMWczn7JM))

### `GRID-100` — real_time_grid_balancing (`PRIMARY`)
- **DON'T:** NEVER design real-time grid operations assuming electricity can be stored natively on AC lines or that users will give advance notice before drawing load
- **WHEN:** Forecasting and dispatching generation across wide-area AC interconnections serving uncoordinated consumer loads
- **WHY:** Unlike water or gas utilities, an AC grid cannot buffer electricity in pipes for later use; unannounced consumer load changes must be matched instantaneously by online dispatch and spinning reserves, or voltage and frequency immediately degrade.
- **PROOF:** Practical Engineering ("How Does the Power Grid Work?") emphasizing that electricity is consumed the microsecond it is generated and utilities receive zero prior warning when consumers turn on devices. ([source](https://www.youtube.com/watch?v=v1BMWczn7JM))

### `GRID-103` — station_blackout_dc_load_shedding (`PRIMARY`)
- **DON'T:** DO NOT leave non-essential DC loads energized during a Station Blackout while relying on steam-driven turbine pumps.
- **WHEN:** Operating a nuclear plant after losing both offsite grid power and all on-site emergency AC diesel generators.
- **WHY:** Steam-driven decay-heat pumps require no AC motor because reactor steam spins the turbine, but their controls and key valves still depend on finite station battery banks; failing to shed non-essential loads exhausts amp-hours before cooling can be restored.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') explaining 1988 federal Station Blackout coping rules (4–8 hours) and noting operators strip non-essential DC loads to stretch battery amp-hours, which enabled a steam-driven pump at one Fukushima unit to run nearly three days. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-104` — nuclear_portable_flex_staging (`PRIMARY`)
- **DON'T:** NEVER rely solely on fixed installed safety equipment without hardened, diversely stored portable pumps, generators, and pre-built plant tie-in connections.
- **WHEN:** Preparing nuclear stations for extended loss of all AC power (ELAP) caused by beyond-design-basis natural disasters.
- **WHY:** Fixed on-site backups can all be destroyed simultaneously by a severe earthquake or flood; without hardened portable FLEX gear on site (Phase 2) and standardized external tie-in points for off-site 24-hour fly-in/truck-in SAFER equipment (Phase 3), operators cannot sustain core cooling once installed batteries deplete.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') citing the NRC's March 2012 post-Fukushima FLEX order and the two National SAFER Response Centers in Memphis, TN and Phoenix, AZ built to deliver portable generators, pumps, and hoses to any US plant within 24 hours. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-106` — emergency_diesel_fuel_logistics (`PRIMARY`)
- **DON'T:** DO NOT assume a 7-day on-site diesel reserve guarantees multi-week blackout survival when regional fuel pipelines fail.
- **WHEN:** Planning extended station-blackout logistics for nuclear units running emergency diesel generators and portable FLEX pumps.
- **WHY:** Every backup layer—on-site EDGs, portable diesel pumps, and external resupply trucks—depends on refined diesel fuel; a concurrent regional pipeline outage can exhaust commercial fuel deliveries across an entire region within days, severing resupply before grid restoration completes.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') highlighting the 7-day federal EDG fuel guidance alongside the 2021 pipeline shutdown that cut ~45% of East Coast fuel for five days and ran gas stations dry across the Southeast. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-111` — scada_alarm_stall_it_silo (`PRIMARY`)
- **DON'T:** NEVER troubleshoot a hung control-room SCADA or alarm computer system in IT without immediately alerting live grid operators.
- **WHEN:** Experiencing EMS/SCADA display freezes, infinite loops, or unacknowledged alarm queue stalls during active grid operations.
- **WHY:** Control room operators rely on event-driven alarms rather than continuously watching every voltage and current trace; if IT investigates a silent alarm freeze without telling operators, operators drive blind—like watching a fuel gauge stuck on 'full'—missing consecutive line trips until cascade.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') reporting that FirstEnergy's alarm system stalled in an infinite loop at ~2:15 PM and IT staff knew and troubleshot it without notifying operators, leaving them blind during three line trips. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-132` — black_start_resource_designation (`PRIMARY`)
- **DON'T:** DO NOT designate standard wind turbines or solar plants as primary blackstart sources unless specifically configured for 24/7 dispatch.
- **WHEN:** Selecting and maintaining designated blackstart generation assets across a regional grid restoration plan.
- **WHY:** Most wind and solar installations are not configured for blackstart operation and do not produce power 24/7, risking loss of cranking power before baseload plants can spin up and stabilize.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': contrasts hydropower blackstart sources with wind turbines and solar plants, noting most are not set up for blackstart because they do not produce power 24/7. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-134` — black_start_islanding_sequence (`PRIMARY`)
- **DON'T:** DO NOT attempt to re-energize an entire collapsed grid simultaneously instead of sequentially bootstrapping isolated islands.
- **WHEN:** Restoring service after a region-wide blackout when only small blackstart generators (e.g., 12 MW gas units or hydro) are initially available.
- **WHY:** Because it takes power to make power, trying to pick up a wide interconnected area at once exceeds limited blackstart capacity; restoration must step up card-by-card from small units to larger stations and then cities.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': recounts the 1965 restoration starting from a single 12 MW gas generator in Southampton, NY to restart Long Island plants, then NYC, then 30 million customers, and demonstrates blackstarting individual islands. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-044` — energy_infrastructure_governance (`ENCYC`)
- **DON'T:** DO NOT conceal adverse geological appraisals or dismiss danger signals to avoid halting hydroelectric reservoir filling.
- **WHEN:** Public-works or monopoly utility oversight of major hydroelectric impoundments facing contested geotechnical warnings.
- **WHY:** Suppressing adverse reports prevents timely pre-impoundment rejection or early drawdown, locking the reservoir into an irreversible slope-failure catastrophe.
- **PROOF:** Vajont Dam disaster (SADE/ENEL and Italian Ministry of Public Works suppression of Monte Toc instability reports prior to 9 October 1963). ([source](https://en.wikipedia.org/wiki/Vajont_Dam))

### `GRID-045` — grid_market_regulation (`ENCYC`)
- **DON'T:** DO NOT rely on deregulated wholesale price competition alone to fund grid winterization, or leave federal cold-weather failure warnings unmandated.
- **WHEN:** Competitive wholesale electricity markets lacking enforceable reliability and winterization standards.
- **WHY:** Wholesale price competition pressures operators to cut capex on rare-event contingency preparation, leaving generation fleet-wide vulnerable to correlated extreme-weather failures.
- **PROOF:** 2021 Texas power crisis: 1990s electricity market deregulation drove contingency cost-cutting, and Texas failed to act on a federal regulatory report 10 years earlier warning that its plants would fail in cold conditions; wholesale prices hit $9,000/MWh, bankrupting some firms while others profited billions. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `GRID-046` — hydro_dam_engineering (`ENCYC`)
- **DON'T:** DO NOT clear upstream forest cover and natural catchment ecosystems above major reservoir basins for agricultural terracing or local industrial fuel.
- **WHEN:** Upstream watersheds feeding flood-sensitive dams in monsoon or typhoon regions.
- **WHY:** Loss of forest canopy and soil ecosystem retention eliminates natural rainfall absorption and lag, converting intense precipitation directly into rapid surface runoff into the reservoir.
- **PROOF:** 1975 Banqiao Dam failure: experts cited severe ecosystem and forest-cover destruction from Great Leap Forward peasant steel production and 'Learn from Dazhai' agricultural campaigns as a major cause of the catastrophic flood volume. ([source](https://en.wikipedia.org/wiki/1975_Banqiao_Dam_failure))

### `GRID-047` — nuclear_control_room_human_factors (`ENCYC`)
- **DON'T:** DO NOT design nuclear control-room annunciators with multiple similar alarms that trigger simultaneously during cascading plant faults.
- **WHEN:** Off-normal reactor transients progressing from secondary-system failures into primary-system coolant loss.
- **WHY:** Multiple indistinguishable alarms flood operator cognition during a deteriorating transient, obscuring the primary-system loss-of-coolant condition and delaying corrective recognition.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) partial nuclear meltdown, March 28, 1979. ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-048` — nuclear_emergency_response (`ENCYC`)
- **DON'T:** DO NOT order sweeping indefinite mass evacuations around nuclear accidents without weighing non-radiological evacuation mortality against actual radiation dose risk.
- **WHEN:** Post-accident radiological protective actions across large civilian populations including vulnerable hospital and elderly residents.
- **WHY:** Rapid mass displacement imposes acute physical stress, medical-care disruption, and chronic dislocation fatalities that can exceed the health risk posed by low-level environmental radiation.
- **PROOF:** 2011 Fukushima Daiichi nuclear accident: evacuation of >=164,000 residents caused at least 51 displacement deaths (with >41,000 still evacuees 10 years later) and was criticized for causing more harm than it prevented, while UNSCEAR documented no health effects among residents directly attributable to radiation. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-049` — nuclear_emergency_response (`ENCYC`)
- **DON'T:** DO NOT delay exclusion-zone evacuation or withhold public disclosure after an uncontained reactor meltdown and core fire.
- **WHEN:** Active open-air core fire dispersing radioactive contaminants following reactor building destruction.
- **WHY:** Waiting 36 hours to evacuate an undersized 10 km radius and delaying public acknowledgment for two days until cross-border detection (Sweden) exposes downwind populations and emergency crews to acute radiation syndrome (ARS) and widespread fallout.
- **PROOF:** Chernobyl disaster emergency response, 26–28 April 1986 (36-hour delay before 10 km evacuation, later expanded to 30 km; acknowledged after elevated radiation was detected in Sweden). ([source](https://en.wikipedia.org/wiki/Chernobyl_disaster))

### `GRID-050` — nuclear_epidemiology (`ENCYC`)
- **DON'T:** DO NOT treat elevated post-accident disease detection rates from intensive population screening as proof of radiation causation without correcting for surveillance bias.
- **WHEN:** Post-accident targeted ultrasound or diagnostic screening campaigns launched across exposed populations.
- **WHY:** High-sensitivity screening uncovers pre-existing subclinical conditions far above baseline passive clinical rates, creating spurious statistical spikes if compared directly to unscreened historical baselines.
- **PROOF:** Fukushima Daiichi health surveys: large-scale pediatric thyroid screening reported elevated detection rates, which experts attributed largely to enhanced medical surveillance rather than radiation exposure itself. ([source](https://en.wikipedia.org/wiki/Fukushima_nuclear_accident))

### `GRID-051` — nuclear_operations_and_procedures (`ENCYC`)
- **DON'T:** DO NOT omit secondary-fault-initiated loss-of-coolant accident (LOCA) progression from reactor operator training and emergency operating procedures.
- **WHEN:** Commercial reactor operations transitioning from non-nuclear secondary-system failures to primary relief-valve actuation.
- **WHY:** Operators and management unprepared for LOCA deterioration misread the event trajectory, compounding mechanical and instrumentation failures until partial core meltdown and radioactive gas/iodine release occur.
- **PROOF:** Three Mile Island Unit 2 (TMI-2) nuclear accident, March 28, 1979. ([source](https://en.wikipedia.org/wiki/Three_Mile_Island_accident))

### `GRID-052` — offshore_spill_remediation (`ENCYC`)
- **DON'T:** DO NOT apply bulk chemical oil dispersants indiscriminately over multi-month offshore blowouts without accounting for coastal sand sequestration and marine cardiotoxicity.
- **WHEN:** Prolonged offshore crude blowouts near continental-shelf fisheries, estuaries, and sandy coastlines.
- **WHY:** Chemically dispersed oil persists as an oil-dispersant mixture that embeds into coastal sediments far from the spill site and induces fatal cardiotoxicity and organ deformities in marine wildlife.
- **PROOF:** 2010 Deepwater Horizon oil spill (4.9 million bbl, Macondo Prospect): deployment of 1,840,000 US gal of dispersant left oil-dispersant mixtures embedded in Florida panhandle and Tampa Bay sands, with infant dolphin deaths at 6x normal rate (2013) and fatal heart/organ deformities in tuna and amberjack (2014). ([source](https://en.wikipedia.org/wiki/Deepwater_Horizon_oil_spill))

### `GRID-053` — renewable_grid_economics (`ENCYC`)
- **DON'T:** DO NOT build transmission lines or storage to absorb 100% of surplus variable renewable generation without comparing against the cost of curtailment.
- **WHEN:** Surplus wind or solar electricity output exceeding local grid demand or transmission capacity.
- **WHY:** Capturing every remaining unit of surplus generation can require capital-intensive new power lines or storage whose cost exceeds the value of the curtailed energy, making zero-curtailment overbuild economically inferior to dispatching down surplus.
- **PROOF:** Grid-balancing curtailment economics in 21st-century wind and solar power projects. ([source](https://en.wikipedia.org/wiki/Curtailment_%28electricity%29))

### `GRID-054` — renewable_project_finance (`ENCYC`)
- **DON'T:** DO NOT underwrite wind or solar power purchase agreements (PPAs) using conventional fuel-plant dispatch-down assumptions when grid curtailment is possible.
- **WHEN:** Grid operators intentionally reduce renewable generation output ("dispatch down") to maintain grid stability.
- **WHY:** Unlike conventional thermal generators that save expendable fuel costs when turned down, variable renewables have near-zero marginal production cost, so every curtailed MWh inflicts unoffset revenue loss directly on project economics and PPAs.
- **PROOF:** 21st-century variable renewable energy PPA impairment under grid-balancing curtailment. ([source](https://en.wikipedia.org/wiki/Curtailment_%28electricity%29))

### `GRID-055` — space_weather_navigation_and_grid (`ENCYC`)
- **DON'T:** DO NOT rely on magnetic compass navigation or assume geomagnetic storm disruptions stay confined to high magnetic latitudes during CME main phases.
- **WHEN:** Main phase of severe geomagnetic storms when enhanced ring currents weaken Earth's dayside magnetic field and solar wind pressure compresses the magnetopause inward.
- **WHY:** Dayside field weakening and magnetopause compression shift auroral, GIC, ionospheric scintillation, and magnetic-compass disturbance regimes far equatorward of normal high-latitude boundaries, invalidating compass headings and mid-latitude risk exclusions.
- **PROOF:** 1989 geomagnetic storm (aurorae observed as far south as Texas alongside Quebec power collapse) and Carrington Event (September 1859). ([source](https://en.wikipedia.org/wiki/Geomagnetic_storm))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `GRID-112` — control_room_dismissing_field_calls (`PRIMARY`)
- **DON'T:** DO NOT dismiss repeated external phone reports of voltage swings and relay trips merely because local control-room displays show no alarms.
- **WHEN:** Receiving urgent anomaly calls from neighboring plants, substations, or customers while control-room telemetry appears quiet.
- **WHY:** Automation bias toward seemingly clean local screens hides silent EMS/SCADA telemetry or alarm failures; discounting corroborated field reports—such as neighboring power plants reporting bouncing transformer meters and relay trips—wastes the final minutes available for emergency load shedding before cascade.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') quoting call transcripts where FirstEnergy operators discounted low-voltage reports until a nearby nuclear plant warned repeatedly of bouncing meters, voltage spikes, relay trips, and imminent loss of survival. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))
