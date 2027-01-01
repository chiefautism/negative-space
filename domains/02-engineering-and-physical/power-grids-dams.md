# Power Grids, Blackouts & Dams (`145` walls · `71` code-provable [49.0%] · `74` informal-only · `38` Diamond S3)

> Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (121)

### `GRID-013` — grid_topology_robustness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not evaluate or optimize electric power grid topology robustness against cascading failures using purely topological graph metrics that ignore power flow physics.
- **WHEN:** When assessing transmission grid vulnerability to deliberate attacks or optimizing grid topology for cascading-failure robustness (e.g., IEEE 118-bus scale).
- **WHY:** Purely topological metrics fail to capture how electric power flow reallocates across lines according to Kirchhoff's Laws after component loss, mispredicting actual overload propagation and cascading robustness.
- **PROOF:** arXiv:1401.4473v1 ('The Impact of the Topology on Cascading Failures in Electric Power Grids') shows purely topological approaches fail to capture electric power flow, whereas effective graph resistance—incorporating power flow allocation per Kirchhoff's Laws—accurately anticipates robustness against deliberate attacks and optimizes IEEE 118-bus grid topology. ([source](http://arxiv.org/abs/1401.4473v1))

### `GRID-059` — grid_expansion_braess_paradox (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assume adding a new transmission line to an existing power grid strictly increases its robustness against cascading failures.
- **WHEN:** When planning network capacity expansions by adding transmission lines near topologies containing Braess-prone sub-structures.
- **WHY:** Because electric currents redistribute according to Kirchhoff's laws rather than free routing, inserting an additional transmission line can alter effective graph resistance unfavorably and trigger Braess's paradox, actively decreasing overall grid robustness against cascades.
- **PROOF:** 'A network approach for power grid robustness against cascading failures' experimental demonstration of Braess's paradox and specific Braess-inducing sub-structures in power grid expansion. ([source](http://arxiv.org/abs/1505.06312v1))

### `GRID-063` — cascade_percolation_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT model power grid cascading line failures using local percolation or epidemic-spreading approximations.
- **WHEN:** When predicting post-contingency line flow increases, failure propagation paths, or minimum-yield critical line sets in transmission grids.
- **WHY:** Unlike epidemics that spread strictly to adjacent neighbors, linearized power flow redistribution after a single line failure is governed globally by resistance distance and the Moore-Penrose pseudo-inverse of the admittance matrix, causing flow surges and subsequent trips far from the initial fault.
- **PROOF:** 'Cascading Failures in Power Grids - Analysis and Algorithms' derivation using the Moore-Penrose pseudo-inverse of the admittance matrix and resistance distance, plus NP-hardness of minimum-yield line removal. ([source](http://arxiv.org/abs/1402.1780v1))

### `GRID-089` — geomagnetic_induced_current_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assume high-voltage transmission lines and static compensators are immune to earth-surface currents over hard-rock geology
- **WHEN:** Operating bulk AC transmission networks across poorly conductive bedrock shields during solar flares and coronal mass ejections
- **WHY:** Rapidly compressed geomagnetic fields induce surface electric currents that cannot dissipate into resistive hard rock, forcing them onto transmission lines where they first trip static compensators offline and trigger cascading regional blackouts.
- **PROOF:** Practical Engineering ("The Most Confusing Part of the Power Grid") citing the March 1989 geomagnetic storm over Quebec's hard-rock shield, where induced currents tripped seven static compensators first and blacked out much of Hydro-Quebec for nine hours. ([source](https://www.youtube.com/watch?v=ZwkNTwWJP5k))

### `GRID-095` — inverter_ride_through_configuration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER allow utility-scale solar and inverter-based resources to run uncoordinated power-conversion trip algorithms across a transmission grid
- **WHEN:** Operating grids where inverter-based solar and battery plants supply substantial peak share (16% to over 33% of generation) during routine line or plant faults
- **WHY:** Even without physical damage at the solar plants, disparate inverter algorithms and configuration settings react unexpectedly to a single localized grid disturbance and trip en masse, magnifying a minor 300 MW fault into a multi-gigawatt generation loss within seconds.
- **PROOF:** Practical Engineering ("Connecting Solar to the Grid is Harder Than You Think") detailing the June 4, 2022 Odessa, Texas disturbance, where a single 300 MW lightning arrestor fault caused distant solar inverters to trip simultaneously, losing 2,500 MW and dropping frequency to 59.7 Hz. ([source](https://www.youtube.com/watch?v=7G4ipM2qjfw))

### `GRID-109` — reactive_power_long_distance_import (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER attempt to solve a local voltage collapse by importing reactive power (VARs) over long-distance transmission lines.
- **WHEN:** Supplying heavy inductive motor loads (such as millions of air conditioners) on hot summer peak afternoons.
- **WHY:** High-voltage transmission lines possess inherent series inductance that consumes reactive power as current travels along them; trying to wheel VARs from distant generators compounds line current and losses while failing to support local bus voltage, requiring local capacitor banks or local excitation instead.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') explaining why FirstEnergy suffered low voltages in Cleveland despite heavy real-power imports from the south while at least four local capacitor banks were out of service. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-121` — zone3_distance_relay_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT leave Zone 3 impedance relays set so that heavy power surges paired with depressed voltage are misclassified as local short circuits.
- **WHEN:** During severe transmission contingencies when tripping a major corridor forces massive current onto parallel lines and drags bus voltage down.
- **WHY:** Low voltage divided by high load current mimics fault impedance to Zone 3 relays, causing healthy parallel lines and generators to false-trip; in 2003 this mechanism knocked 531 generating units across 263 power plants offline in roughly three minutes.
- **PROOF:** Scale & What If citing the DOE/FERC/NERC investigation of the August 14, 2003 Northeast blackout following the Sammis-Star 345 kV line trip. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-127` — black_start_energization_sequence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER attempt to restart large coal, gas, or nuclear steam plants directly or energize multiple unloaded high-voltage lines simultaneously during a black start.
- **WHEN:** After a continental or regional grid hits 0 Hz and dispatchers begin restoring power from a dead interconnection.
- **WHY:** Steam plants suffer the black start paradox—requiring hundreds of MW of external AC for boiler feedwater pumps, ID fans, circulators, and exciters—so hydro or battery-cranked aero-derivative gas turbines must energize one unloaded HV line at a time in strict sequence to prevent transformer magnetizing inrush currents and voltage spikes.
- **PROOF:** Scale & What If explaining the black start paradox, hydro/aero-derivative cranking, and sequential single-line energization, reinforced by Practical Engineering on black start unisolation order. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-142` — dcfc_demand_charges (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER deploy unbuffered 150kW-350kW+ DC fast chargers under commercial peak-kW demand tariffs without either guaranteed >10%-15% utilization or behind-the-meter battery peak shaving.
- **WHEN:** Operating public DC fast-charging (DCFC) stations on standard commercial/industrial utility tariffs with monthly peak-demand charges ($20-$30/kW+) during early-stage or spiky EV adoption.
- **WHY:** A single high-power charging session during a billing window sets the entire month's peak kW watermark; at 5%-8% utilization, fixed $/kW demand charges are amortized over too few kWh sold—consuming up to 90% of the utility bill and making every kWh dispensed loss-making.
- **PROOF:** RMI and EVgo tariff analyses show $20-$30/kW monthly demand charges at low utilization comprise up to 90% of electricity bills (~$2/kWh effective cost), whereas standalone DCFC breakeven requires 10%-15% utilization versus 5%-8% typical portfolio averages. ([source](https://rmi.org/app/uploads/2017/04/eLab_EVgo_Fleet_and_Tariff_Analysis_2017.pdf))

### `GRID-161` — ibr_pll_frequency_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER trip utility-scale inverters on raw sub-cycle PLL frequency derivatives without multi-cycle filtering and wide-area frequency validation.
- **WHEN:** When configuring under-frequency (81U) and over-frequency (81O) protective trip logic inside grid-following PV or battery inverters connected to transmission networks.
- **WHY:** Transmission faults cause near-instantaneous voltage phase-angle jumps as network impedance shifts; a fast PLL differentiates this step phase jump as an extreme transient frequency spike (<57 Hz) even while actual bulk-grid frequency barely moves (59.867 Hz), causing massive simultaneous inverter trips on normally cleared faults.
- **PROOF:** NERC/WECC "1200 MW Fault Induced Solar Photovoltaic Resource Interruption Disturbance Report" (Blue Cut Fire, Aug 16 2016): ~700 MW of solar PV tripped when inverter PLLs falsely calculated frequency <57 Hz during 500 kV/220 kV fault phase jumps while actual Western Interconnection FNET frequency only dipped to 59.867 Hz. ([source](https://www.edf.org/sites/default/files/content/second_partial_production.pdf))

### `GRID-163` — ibr_phase_jump_dc_link_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER enable rigid 10-degree phase-jump islanding lockouts or allow uncoordinated LVRT reactive current prioritization to starve active power evacuation without DC-link overvoltage headroom.
- **WHEN:** When tuning inverter OEM inner current limits, phase-jump anti-islanding thresholds, and DC-bus overvoltage protection for transmission-connected solar and wind plants.
- **WHY:** During a 3-cycle transmission fault and clearing, voltage phase angles jump >10 degrees at plants up to 200 miles away while DC-side PV arrays keep feeding power during AC sags; if AC current limits saturate on reactive injection or phase-jump logic triggers, DC-bus voltage spikes and sub-cycle AC overcurrent trips knock GW offline.
- **PROOF:** NERC/Texas RE Odessa Disturbance Reports (May 9, 2021: 1,112 MW solar / 1,340 MW total; June 4, 2022: 1,712 MW solar / 2,552 MW total on a normally cleared 3-cycle fault) and San Fernando Disturbance (July 7, 2020: ~1,000 MW loss) traced trips to 10-degree phase-jump thresholds, instantaneous AC overcurrent, and DC-bus overvoltage/unbalance. ([source](https://www.ercot.com/files/docs/2022/11/10/Odessa_Disturbance_JanuaryMeeting.pdf))

### `GRID-168` — ssci_series_compensation_resonance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER allow Type-3 DFIG wind farms to become radially connected into fixed series-compensated lines without sub-synchronous damping controls, automatic series-capacitor bypass, and EMT impedance-scan verification.
- **WHEN:** When planning or operating N-1 transmission topologies where line trips can isolate converter-interfaced wind or solar plants radially through series capacitors.
- **WHY:** Unlike slow mechanical shaft SSR, fast converter current-control loops exhibit negative resistance at sub-synchronous LC resonant frequencies (20-30 Hz on 60 Hz grids); once a fault clearing leaves the plant radial to a series capacitor, electrical oscillations grow exponentially within cycles to ~2 pu voltage, blowing converter crowbar circuits and destroying hardware.
- **PROOF:** 2009 & 2017 AEP/ERCOT South Texas (Zorillo) SSCI events: fault clearing left ~485 MW (~300 DFIG turbines) radial through an 80-mile, 50% series-compensated 345 kV line, exciting undamped 20-30 Hz oscillations that hit ~195% (2 pu) voltage, tripped crowbars, and physically damaged turbine converters. ([source](https://cigre-usnc.org/wp-content/uploads/2018/10/5C_2_C4_OKeefe-1.pdf))

### `GRID-169` — gic_transformer_saturation_harmonics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER set Static Var Compensator (SVC), capacitor bank, or V/Hz harmonic protections with fast uncoordinated thresholds that trip reactive support during GIC-induced transformer half-cycle saturation.
- **WHEN:** When designing protection coordination and NERC TPL-007 GMD mitigation for EHV grids over high-resistivity bedrock with grounded-wye transformers and shunt reactive banks.
- **WHY:** Quasi-DC geomagnetically induced currents (<0.1 Hz) bias transformer cores into asymmetric half-cycle saturation, simultaneously turning transformers into massive reactive power sinks while flooding the grid with even and odd harmonics (2nd, 3rd, 4th, 5th); if SVCs and capacitor banks trip on harmonic distortion, reactive support vanishes right as VAR demand explodes.
- **PROOF:** 1989 Hydro-Quebec Geomagnetic Storm Blackout: GIC-saturated transformers flooded 735 kV lines with harmonics and VAR deficits, tripping 7 SVCs in 92 seconds and collapsing ~9,500 MW from James Bay into a system-wide blackout. ([source](https://www.hydroquebec.com/learning/notions-de-base/tempete-mars-1989.html))

### `GRID-183` — ems_alarm_and_watchdog_architecture (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER deploy EMS alarm subsystems without independent queue-drain heartbeats that trigger automatic failover when alarm processing stalls silently
- **WHEN:** Multiple transmission line trips and voltage drops occur concurrently in an EMS control room during peak transfer conditions
- **WHY:** A race condition can lock the alarm-processing daemon in an infinite loop while leaving the HMI visually normal, queuing unprocessed events until both primary and backup servers exhaust memory and crash without triggering a failover alarm.
- **PROOF:** U.S.-Canada Power System Outage Task Force Final Report (2003 Northeast Blackout, FirstEnergy GE XA/21 EMS stalled after 14:14 EDT on Aug 14, 2003, primary crashed 14:41 EDT, backup 14:54 EDT; Implementation Report R15.A.10) ([source](https://www.energy.gov/oe/articles/blackout-2003-blackout-final-implementation-report))

### `GRID-184` — distance_protection_loadability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER set Zone 3 or Zone-3-like Zone 2 backup distance relays below emergency thermal loadability limits across EHV or key 100-138 kV flow-gate circuits
- **WHEN:** Adjacent lines trip and power flows redistribute onto parallel corridors under depressed bus voltages and heavy reactive demand
- **WHY:** High line current combined with depressed voltage lowers apparent impedance Z=V/I into the Zone 3 reach circle even with zero electrical fault on the line, causing healthy transmission corridors to trip and accelerate a wide-area cascade.
- **PROOF:** U.S.-Canada Power System Outage Task Force Final Implementation Report (Aug 14, 2003 Northeast Blackout; Recommendation R21.A triggered NERC SPCTF review of ~11,000 >=230 kV terminals by July 1, 2005 and 20,000-30,000 >=100 kV terminals) ([source](https://www.energy.gov/oe/articles/blackout-2003-blackout-final-implementation-report))

### `GRID-192` — topology_switching_contingency_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER execute substation busbar-coupling topology maneuvers under regulatory zero-cost merit-order rules without running a numerical load-flow and N-1 check first
- **WHEN:** An overloaded transmission corridor nears protection limits and operators face regulatory pressure to exhaust non-cost switching before paid redispatch
- **WHY:** Intuition about parallel substation impedance is unreliable in meshed EHV grids; coupling busbars can redirect current onto the already-overloaded tie line instead of relieving it, instantaneously tripping distance protection.
- **PROOF:** UCTE Final Report - System Disturbance on 4 November 2006 (Jan 30, 2007; German Energy Industry Act § 13(1) prioritized zero-cost switching over 15-min redispatch; E.ON Netz empirically coupled Landesbergen busbars at 22:10:11, adding 50 MW / 67 A to 1,274 MW and tripping Landesbergen-Wehrendorf, splitting Europe into 3 islands affecting >15M households) ([source](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/publications/ce/otherreports/Final-Report-20070130.pdf))

### `GRID-197` — reservoir_slope_geomechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT impound a deep canyon reservoir above dip-slope carbonate strata containing clay interbeds using peak intact-rock shear strength instead of residual friction angles.
- **WHEN:** Geologic mapping shows dip-slope limestone strata interlayered with thin clay or bentonite seams or prehistoric slide debris along steep reservoir walls.
- **WHY:** Prehistoric sliding polishes clay interbeds down to residual shear strength (~18 deg complete failure vs ~26 deg creep onset); rising reservoir water saturates the low-permeability clay membrane, trapping artesian pore pressure that drops effective normal stress and mobilizes the entire rock block en masse.
- **PROOF:** Vajont Dam, Oct 9, 1963 (SADE/ENEL, Italy; ASDSO): 200-300 million m3 (350 million yd3) of Monte Toc slid at 20-30 m/s in under 45 s into an 860-ft arch dam reservoir, driving a >330-ft wave over the intact dam crest that killed ~2,056 people (94% fatality rate among 1,328 residents in Longarone). ([source](https://damfailures.org/case-study/vajont-dam-italy-1963))

### `GRID-200` — spillway_chute_hydraulics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT embed herringbone underdrain pipes upward into a concrete spillway chute slab without contraction-joint waterstops and high-capacity collector drains.
- **WHEN:** As-built sections show 6-in underdrain pipes protruding into a 15-in slab (leaving <=7 in cover) and collector outfalls surge whenever chute gates open or leak.
- **WHY:** Thin concrete over drains develops reflection cracks; high-velocity chute flow injects water through unsealed joints and cracks at stagnation pressures exceeding collector drain capacity, backing water up around the drains to jack panels upward off shallow weathered-rock anchors—a failure mode commonly misdiagnosed as cavitation.
- **PROOF:** Oroville Dam Service Spillway, Feb 7, 2017 (FERC/DWR Independent Forensic Team Report Jan 2018): initial chute blowout near Sta. 33+50 at ~52,500 cfs was caused by hydrodynamic stagnation uplift over 6-in VCP herringbone drains intruding into a 15-in slab (<=7 in concrete cover, 5-ft anchors), whereas cavitation was proven insignificant below 100,000 cfs. ([source](http://npdp.stanford.edu/sites/default/files/other_materials/independent_forensic_team_report_final_01-05-18_-_copy.pdf))

### `GRID-204` — embankment_piping_fracture (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT place an erodible silty-sand embankment core inside a narrow steep-walled key trench over open-jointed volcanic rock without internal filter zones and continuous grouting.
- **WHEN:** Foundation slush grouting stops above a key-trench cutoff elevation across fissured rhyolite or basalt and no sand-gravel filter zones backstop the fine core.
- **WHY:** Differential settlement arches the stiff silty-sand core across steep trench walls, reducing vertical effective stress below reservoir water pressure and causing hydraulic fracturing; open rock joints channel high-velocity flow that pipes the unprotected core to crest collapse within hours.
- **PROOF:** Teton Dam, June 5, 1976 (USBR / Independent Panel 1976; ASDSO): slush grouting stopped above El. 5200 in fissured rhyolite on the 305-ft zoned earthfill dam; seepage jumped from <0.25 cfs (June 3) to 20-30 cfs (June 5), turned muddy, and piped to full crest breach at 11:55 a.m. (11 dead, $400M damage, 300 sq mi flooded). ([source](https://damfailures.org/case-study/teton-dam-idaho-1976))

### `GRID-036` — refinery_upset_response (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not open bottom-outlet flow through a feed preheat exchanger during an unexplained tower high-pressure event before confirming liquid inventory inside the tower.
- **WHEN:** Responding to unexplained high pressure in an overfilled hydrocarbon tower where bottom liquid is significantly hotter than incoming feed and shares a heat exchanger with the feed line.
- **WHY:** Superheating the upper incoming feed flashes and swells the trapped liquid column, rapidly filling the overhead vapor line and imposing hydraulic head that pops emergency relief valves.
- **PROOF:** US CSB safety video "Anatomy of a Disaster" (BP Texas City Refinery): after high-pressure alarms sounded at 12:41 p.m., operators opened the bottom valve to send hot liquid to storage through the feed heat exchanger, suddenly heating incoming tower feed by 141 °F; within minutes the tower liquid boiled and swelled into the overhead vapor line, opening three emergency relief valves 150 feet below at 1:14 p.m. ([source](https://www.youtube.com/watch?v=XuJtdQOU_Z4))

### `GRID-076` — gas_electric_interdependence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a merchant cogeneration plant's flowing pipeline gas as the peak winter diversion backstop for non-interruptible firm gas customers without supply obligations independent of power plant dispatch.
- **WHEN:** A local distribution company prohibited by PSC order from interrupting ~14,000 firm residential and small-business gas customers contracts for December-March gas diversion credits with an industrial cogeneration facility.
- **WHY:** If the cogeneration plant's electricity offtake agreement terminates during the off-peak summer months, the plant halts generation and sharply reduces gas flowing through the utility's pipeline, stranding the utility's winter curtailment reserve months before December peak demand hits.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div., 2000-04-06), where the Massena cogeneration facility stopped generating after its Niagara Mohawk power sale ended in June 1998, cutting pipeline gas flow ahead of December 1998 winter diversion demand despite a $375,000/yr reservation credit. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-078` — gas_supply_contracting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a contractual consequential or lost-profits damages disclaimer to block market-spread recovery when shorting a take-or-pay gas buyer that holds contractual resale rights.
- **WHEN:** A take-or-pay Gas Purchase Agreement at a fixed Commodity Charge grants the buyer discretion either to burn gas in its cogeneration plant or to resell the gas to third parties, and spot gas spikes 5x-10x during supplier curtailment.
- **WHY:** Because the buyer holds an express contractual right to resell the contracted commodity, the lost market value of undelivered gas during a 5x-10x price spike constitutes compensable direct benefit-of-the-bargain damages rather than barred consequential lost profits.
- **PROOF:** Cherokee County Cogeneration Partners, L.P. v. Dynegy Marketing & Trade, 305 S.W.3d 309 (Tex. App.—Houston [14th Dist.] 2009-12-22), reversing summary judgment for Dynegy after gas prices rose 5x-10x above the Commodity Charge during Aug 29-Oct 3, 2005 hurricane curtailments. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-080` — retail_gas_prudence_preemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume FERC approval of a wholesale natural gas supplier's tariff rate federally preempts a state PUC from disallowing retail pass-through based on imprudent supplier selection.
- **WHEN:** A regulated gas distribution utility purchases wholesale gas at FERC-approved interstate rates instead of cheaper available alternative sources and seeks automatic retail cost pass-through from a state commission.
- **WHY:** While FERC sets wholesale rates, evaluating the prudence of a utility's purchasing choice between competing gas sources is exclusively reserved to state regulation, so state disallowance of imprudent pass-throughs survives federal preemption, Commerce Clause, and takings challenges.
- **PROOF:** Kentucky West Virginia Gas Co. v. Pennsylvania Public Utility Commission (3d Cir., 1988-01-19), upholding Pa. Act 74 (66 Pa.C.S.A. §§ 1307(f), 1317-18) against Supremacy Clause, Commerce Clause, and Due Process taking challenges by Equitable Gas. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-083` — upstream_netback_economics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate an affiliate-owned crude oil pipeline tariff reduction solely by downstream delivered or retail fuel prices while ignoring wellhead netback and royalty incidence.
- **WHEN:** Regulating or modeling transportation tariff adjustments on an affiliate-owned crude trunkline where downstream delivery prices are unaffected by transport charges.
- **WHY:** Transportation tariff adjustments pass directly backward into the wellhead price of crude rather than consumer prices, distorting netbacks for non-affiliated shippers and directly reducing ad valorem royalty revenues owed to states and mineral owners.
- **PROOF:** Mobil Alaska Pipeline Co. v. United States (5th Cir., 1977-07-29) (Roney, J., dissenting), noting that TAPS interim transportation rate adjustments left delivery and consumer prices unchanged while directly altering wellhead oil prices and royalties to the State of Alaska and property owners. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-085` — fuel_adjustment_reconciliation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an automatic purchased-gas adjustment tariff that passes fuel costs through without prior commission approval as immune from retroactive prudence disallowance.
- **WHEN:** A gas utility recovers fuel or pipeline transportation capacity costs through an automatic purchased-gas adjustment clause while retiring legacy peaking assets such as a propane plant.
- **WHY:** Automatic rate adjustments remain subject to mandatory annual reconciliation hearings in which the utility bears the statutory burden of proof, allowing regulators to attack prior asset-retirement decisions and disallow replacement pipeline capacity costs long after rates took effect.
- **PROOF:** Illinois Power Co. v. Illinois Commerce Commission, 339 Ill. App. 3d 425, 790 N.E.2d 377 (2003-05-09), detailing mandatory annual 220 ILCS 5/9-220(a) prudence reconciliations where the ICC found Freeburg propane plant retirement imprudent and disallowed pipeline capacity costs (reversed on appeal). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-139` — securitized_lease_servicing_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume off-balance-sheet securitizations and tax-equity partnerships insulate a HaaS sponsor from O&M truck-roll costs or cash-trap waterfalls.
- **WHEN:** When a long-lived hardware-lease operator finances deployments via bankruptcy-remote Special Purpose Entities, tax equity partnerships, and asset-backed securitizations.
- **WHY:** Securitized debt waterfalls trap residual tail cash flows for senior noteholders while the parent sponsor remains on the hook for 20-25 year O&M truck rolls and component replacements to meet availability guarantees, driving the sponsor into Chapter 11.
- **PROOF:** SunPower filed Chapter 11 in August 2024 (transitioning lease servicing to SunStrong) and Sunnova filed Chapter 11 in June 2025 listing ~$10.67B in total debt after tax-equity/ABS debt waterfalls and ongoing O&M servicing obligations strained sponsor liquidity. ([source](https://bondoro.com/sunnova/))

### `GRID-141` — solar_loan_dealer_fees (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bury interest-rate buydown dealer fees inside inflated solar loan principal balances while marketing sub-3% nominal APRs and claiming the 30% ITC on the grossed-up balance.
- **WHEN:** Originating long-term (20-25 year) residential solar loans through point-of-sale contractor networks during elevated benchmark interest-rate regimes.
- **WHY:** Rolling 15%-30%+ upfront lender dealer fees into loan principal inflates homeowner debt above cash price, triggers state AG usury and deceptive-practice lawsuits plus federal TILA MDL claims, wipes out promised customer savings, and exposes lenders to restitution orders.
- **PROOF:** In March 2024, Minnesota AG Keith Ellison sued GoodLeap, Sunlight Financial, Solar Mosaic, and Dividend Solar Finance alleging hidden 15%-30%+ dealer fees added ~$35M across 5,000+ loans; federal MDL No. 3128 also challenges these fees as undisclosed finance charges under TILA. ([source](https://www.ag.state.mn.us/Office/Communications/2024/03/08_SolarLending.asp))

### `GRID-144` — ercot_bess_ancillary_saturation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite multi-year merchant battery storage debt or VPP cash flows on peak launch-year ancillary service (AS) clearing prices in finite-procurement grid markets.
- **WHEN:** Developing or financing merchant Battery Energy Storage Systems (BESS) or residential VPP aggregations in deregulated ISO markets like ERCOT where ancillary procurement caps are fixed.
- **WHY:** Grid ancillary services (ECRS, RRS, Regulation) have rigid, finite MW procurement ceilings; rapid fleet doubling saturates the order book within 12-18 months, collapsing clearing prices >70% and pushing assets into lower-margin energy arbitrage where midday solar also compresses spreads.
- **PROOF:** Modo Energy benchmarks show ERCOT fleet-average BESS revenues collapsed >71% YoY from ~$192/kW-year ($16/kW-month) in 2023—shortly after June 2023 ECRS launch—to ~$55/kW-year ($4.63/kW-month) in 2024 as AS (~70-80%+ of prior income) saturated. ([source](https://modoenergy.com/research/en/ercot-battery-energy-storage-revenues-energy-markets-ancillary-services-capacity-location-owners-operators-annual-report-2024))

### `GRID-153` — utility_tort_rate_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume constitutional strict liability for utility wildfires guarantees rate-case recovery from captive ratepayers.
- **WHEN:** Operating investor-owned electric transmission or distribution grids in jurisdictions enforcing inverse condemnation without cost-recovery safe harbors.
- **WHY:** Under California Article I, Section 19 and Barham v. Southern California Edison, courts impose strict liability on IOUs for equipment-sparked wildfires regardless of negligence. Yet utility commissions independently apply strict hindsight prudence tests to block passing those billions into customer rates, creating a fatal solvency pincer.
- **PROOF:** After the 2007 Witch, Guejito, and Rice fires ($2.4B claims), the CPUC denied SDG&E's $379M rate-recovery request under Public Utilities Code § 451's prudent-manager standard—upheld on appeal—while the same inverse-condemnation pincer drove PG&E into Jan 2019 Chapter 11 over >$30B in wildfire liabilities and a $25.5B settlement. ([source](https://www.utilitydive.com/news/sdge-urges-quick-action-by-california-supreme-court-on-wildfire-cost-recov/543288/))

### `GRID-156` — utility_ratemaking_constitutional_law (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume the Fifth Amendment Takings Clause bars regulators from disallowing sunk costs of cancelled utility plants.
- **WHEN:** Evaluating recovery risk on cancelled or indefinitely delayed regulated generation and transmission projects in US jurisdictions.
- **WHY:** Under Duquesne Light v. Barasch, regulators are not constitutionally required to use a prudent-investment formula; they may apply strict "used and useful" statutes to deny both return on and amortization of cancelled assets that never render public service.
- **PROOF:** In Duquesne Light Co. v. Barasch, 488 U.S. 299 (1989), the U.S. Supreme Court upheld Pennsylvania's statutory "used and useful" exclusion barring recovery of abandoned nuclear plant CapEx so long as the utility's overall rate structure remains just and reasonable. ([source](https://www.eba-net.org/wp-content/uploads/2023/02/25_8EnergyLJ3031987.pdf))

### `GRID-177` — demand_response_fuel_coupling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow natural-gas production, gathering, or compression meters feeding power generators to enroll in electric demand-response or interruptible-load curtailment programs.
- **WHEN:** Structuring utility interruptible-load tariffs, demand-response enrollment eligibility, and emergency curtailment contracts
- **WHY:** Demand-response curtailment triggers precisely during extreme grid capacity stress—the exact window when thermal generators require maximum fuel throughput—causing fuel-supply infrastructure to actively power itself down when the grid needs fuel most.
- **PROOF:** FERC-NERC February 2021 Winter Storm Uri joint report (ERCOT): investigations uncovered natural-gas supply meters directly linked to generator fuel chains enrolled in demand-response and emergency load-reduction programs, shutting down right at peak gas demand. ([source](https://www.ferc.gov/news-events/news/final-report-february-2021-freeze-underscores-winterization-recommendations))

### `GRID-182` — bess_clean_agent_deflagration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy clean-agent gaseous suppression (e.g., Novec 1230) in walk-in lithium-ion battery containers without forced deflagration venting and thermal-runaway cooling.
- **WHEN:** Designing fire protection, gas detection, and emergency responder entry protocols for containerized lithium-ion BESS units
- **WHY:** Clean-agent gases extinguish open flame by oxygen/heat displacement without cooling the cells, allowing silent thermal runaway to pump flammable pyrolysis gas into a sealed enclosure that detonates as a backdraft deflagration the moment responders open the door.
- **PROOF:** DNV GL & UL FSRI reports on the April 19, 2019 APS McMicken BESS explosion (Surprise, AZ): Novec 1230 failed to halt cell thermal runaway; combustible gases accumulated for ~3 hours until opening the door admitted oxygen and triggered a violent deflagration injuring firefighters. ([source](https://www.nfpa.org/news-blogs-and-articles/nfpa-journal/2021/07/26/ess))

### `GRID-189` — inverter_lvrt_fault_counting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER approve inverter-based wind farm grid registrations with undisclosed repetitive Low-Voltage Ride-Through (LVRT) fault-count trip thresholds
- **WHEN:** Connecting utility-scale wind or inverter-based generation where storm corridors can produce multiple auto-reclose faults within 2-30 minutes
- **WHY:** Turbines successfully ride through individual voltage dips and then simultaneously disconnect or zero output once an unmodeled rolling LVRT counter expires, converting a credible line fault into an unmodeled multi-hundred-MW generation loss.
- **PROOF:** AEMO Update Report - Black System Event in South Australia on 28 September 2016 (Oct 19, 2016; 5 faults in 88s caused 6 voltage dips; 9 of 13 wind farms dropped 445 MW; Group A 507 MW tripped at 16:18:08.8 on 2-in-2-min limit, Group B 372 MW at 16:18:15.1 on 5-in-30-min limit; settings omitted from NEM models) ([source](http://pfbach.dk/firma_pfb/references/aemo_sa_blackout_update_report_19_october_2016.pdf))

### `GRID-205` — pumped_storage_controls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply PLC software offsets to mask displaced level-sensor readings or wire backup overfill probes in dual-sensor AND logic above the lowest settled parapet elevation.
- **WHEN:** Submerged HDPE transducer conduits detach after liner work and operators apply PLC level offsets while mounting two backup Warrick probes in series above rim low spots.
- **WHY:** Dislodged pressure conduits under-read hydrostatic head, while wiring backup probes in AND logic above settled parapet points ensures pumps keep running past actual overtopping—turning a sensor-mounting defect into an unarrested perimeter dike failure.
- **PROOF:** Taum Sauk Upper Reservoir, Dec 14, 2005 (FERC No. P-2277 Investigation 2006; ASDSO): after a Sept 25 near-overtopping from detached HDPE conduits, AmerenUE programmed a PLC level offset and set backup Warrick probes above the northwest rim low point requiring both probes to trip, causing a 05:09 AM breach dumping 4,300 acre-ft in 25 min at 273,000 cfs ($1B damage). ([source](https://damfailures.org/case-study/taum-sauk-dam-missouri-2005))

### `GRID-002` — cascading_failure_interaction_graphs (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not restrict cascading-failure interaction analysis solely to physically adjacent components or static physical topology models.
- **WHEN:** When modeling component dependencies and failure propagation pathways for reliability and cascading-failure analysis in power grids.
- **WHY:** Power flow dynamics and cyber-functional couplings create non-local, at-a-distance failure interactions between topologically distant components that are invisible in static physical adjacency models.
- **PROOF:** arXiv:1911.00475v2 ('Interaction Graphs for Cascading Failure Analysis in Power Grids: A Survey') establishes that component interactions occur both locally and at a distance due to electricity physics plus functional and cyber dependencies, requiring data-driven or physics-based interaction graphs to expose information absent from static physical topologies. ([source](http://arxiv.org/abs/1911.00475v2))

### `GRID-003` — cascading_failure_vulnerability_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not evaluate transmission-line criticality for Power Grid Cascading Failures (PGCF) using deterministic or stochastic approximation methods that treat lines independently without modeling inter-line failure correlations.
- **WHEN:** When identifying the most critical or vulnerable transmission lines whose failure can trigger large cascading failures under power grid attack scenarios.
- **WHY:** Methods that omit explicit inter-line correlation structures fail to surface coupled failure pathways across transmission lines, causing critical cascade-initiating lines to be misranked or missed.
- **PROOF:** arXiv:2405.11311v1 ('A Dual Power Grid Cascading Failure Model for the Vulnerability Analysis') notes that existing deterministic and stochastic approximation algorithms struggle to reveal correlations between transmission lines, requiring an Attention Matrix and Attention Ranking algorithm in the Dual PGCF model to identify the most critical lines. ([source](http://arxiv.org/abs/2405.11311v1))

### `GRID-004` — distributed_resilience_telemetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not depend exclusively on centralized aggregation of local component telemetry for near real-time cascading-failure resilience monitoring and automated grid control.
- **WHEN:** When implementing runtime cascading-failure robustness monitoring and automated control in large, interdependent operational power grids.
- **WHY:** Complex grid interdependencies prevent centralized data collection from aggregating local component states into meaningful resilience metrics fast enough for real-time control, requiring self-stabilizing in-network distributed computation.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') identifies centralized aggregation of local component data as too slow and complex for runtime resilience assessment, proposing a self-stabilizing distributed computation pushed into network nodes to enable automated distributed control. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-006` — generation_distribution_resilience (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not concentrate power generation into centralized topologies when designing national-scale transmission grids for cascading-failure resilience.
- **WHEN:** When planning generation and load distribution across large synchronous transmission networks.
- **WHY:** Dynamical and complex-network modeling shows centralized generation concentrates power flows and vulnerability, yielding higher network damage under overload-induced cascades than decentralized generation.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid'), motivated by the 2015 Turkish blackout affecting ~75 million people from one overloaded line, demonstrates that centralized generation suffers greater cascading-failure damage than decentralized generation. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-009` — grid_loading_phase_transitions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not assume cascading-failure blackout size degrades smoothly or linearly as power grid loading increases.
- **WHEN:** When increasing power system loading levels or designing grid topologies for robustness across high-load operating regimes.
- **WHY:** Blackout damage undergoes sharp phase transitions at critical loading thresholds determined by the topology's spectral graph properties, meaning small incremental load increases near the threshold trigger sudden large-scale blackouts.
- **PROOF:** arXiv:1407.4953v1 ('A Topological Investigation of Phase Transitions of Cascading Failures in Power Grids') establishes on IEEE power systems that blackout size exhibits abrupt phase transitions as loading level increases, governed by spectral radius, effective graph resistance, and algebraic connectivity. ([source](http://arxiv.org/abs/1407.4953v1))

### `GRID-024` — multi_stage_cascade_mitigation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not rely exclusively on single-stage mitigation strategies when protecting power grids susceptible to multi-stage cascading failures.
- **WHEN:** When designing automated control policies to arrest cascading failures in grids where an initial disturbance triggers sequential multi-stage outage propagation.
- **WHY:** Single-stage mitigation optimizes only a one-step immediate response and ignores sequential multi-stage state transitions, allowing secondary and tertiary cascading waves to escalate into grid collapse.
- **PROOF:** arXiv:2505.09012v1 ('Deep Reinforcement Learning for Power Grid Multi-Stage Cascading Failure Mitigation') notes that existing single-stage mitigation strategies overlook multi-stage complexity, motivating deterministic policy gradient RL validated on IEEE 14-bus and IEEE 118-bus multi-stage simulations. ([source](http://arxiv.org/abs/2505.09012v1))

### `GRID-028` — operational_grid_monitoring (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not rely solely on monitoring individual component loading levels to detect and prevent impending cascading failures in operational power grids.
- **WHEN:** When monitoring runtime resilience or triggering automated protective controls in operational power transmission grids.
- **WHY:** Per-component loading levels omit topological and operational interdependencies across the grid, failing to reveal system-wide vulnerability to cascading failures until propagation is underway.
- **PROOF:** arXiv:1507.04933v1 ('Distributed Monitoring for Prevention of Cascading Failures in Operational Power Grids') states that monitoring individual component states fails to capture cascading-failure resilience, requiring a robustness metric combining both grid topology and operative state. ([source](http://arxiv.org/abs/1507.04933v1))

### `GRID-029` — power_grid_cascading_failures (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do NOT model or predict cascading power-grid failures solely from the physical topological adjacency graph of transmission lines.
- **WHEN:** Predicting how an emerging anomaly propagates into cascading failures across electric power transmission networks.
- **WHY:** Topological graphs capture only local physical interdependencies, whereas real cascading failures propagate through both local and non-local causal interdependencies across transmission lines, causing topology-only models to miss non-local failure paths.
- **PROOF:** arXiv paper 'Cascading Failure Prediction via Causal Inference' (arXiv:2410.19179v1) shows on IEEE 14-bus, 39-bus, and 118-bus systems that the directed causal latent graph of transmission-line failure propagation has a structure distinct from physical network topology. ([source](http://arxiv.org/abs/2410.19179v1))

### `GRID-039` — smart_grid_contingency_latency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not rely on exact Integer Linear Programming (ILP) solvers for event-driven, self-updating K-contingency list generation on large coupled Smart Grids (e.g., IEEE 118-bus scale).
- **WHEN:** When dynamically updating K-contingency lists after initial entity failures to arrest ongoing cascading failures in large Smart Grid Systems.
- **WHY:** Because the K-contingency problem is NP-complete, exact ILP solver runtime scales poorly with grid size, becoming too slow for event-driven cascade arrest compared to an event-driven self-updating heuristic.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') proves the K-contingency problem is NP-complete with high ILP running time and demonstrates the speed advantage of an event-driven MIIM heuristic when scaling to the IEEE 118-Bus SGS. ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-040` — smart_grid_cyber_physical_coupling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not model Smart Grid cascading failures on the power network in isolation from the coupled communication network's intra- and inter-dependencies.
- **WHEN:** When computing K-contingency critical entity lists or executing adaptive entity hardening to arrest cascading failures in a Smart Grid System (SGS).
- **WHY:** Failures propagate across intra- and inter-dependencies coupling the power and communication layers; omitting the communication network misidentifies critical entities and fails to arrest cross-layer cascades.
- **PROOF:** arXiv:2106.01438v2 ('A Leader-Follower Game Theoretic Approach to Arrest Cascading Failure in Smart Grid') models the Smart Grid System as a joint power-and-communication network and validates K-contingency lists against a co-simulation of MATPOWER and Java Network Simulator (JNS). ([source](http://arxiv.org/abs/2106.01438v2))

### `GRID-041` — smart_grid_fdia_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not ignore the inherent graph structure of bus measurements by treating smart-grid telemetry as flat unstructured feature vectors in False Data Injection Attack (FDIA) detectors.
- **WHEN:** When designing or deploying FDIA cyberattack detectors to protect measurement data integrity in large-scale AC smart grids.
- **WHY:** Discarding the grid's bus-branch graph structure removes spatial measurement correlations across connected buses, degrading detection rates and elevating false alarm rates.
- **PROOF:** arXiv:2112.13166v1 ('Cyberattack Detection in Large-Scale Smart Grids using Chebyshev Graph Convolutional Networks') shows that modeling the spatial graph structure of measurements via CGCN outperforms state-of-the-art detectors that ignore graph structure by 7.86 in detection rate and 9.67 in false alarm rate on a 2848-bus AC grid. ([source](http://arxiv.org/abs/2112.13166v1))

### `GRID-042` — transmission_capacity_vs_stability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** Do not optimize transmission line capacity limits purely from economic cost considerations without accounting for dynamical grid stability.
- **WHEN:** When setting transmission line capacity constraints and operating margins in national power grids.
- **WHY:** Economically minimizing transmission line capacity headroom conflicts with dynamical stability, leaving lines operating close to overload thresholds where a single line trip can initiate a massive cascading blackout.
- **PROOF:** arXiv:1907.05194v3 ('Dynamical modelling of cascading failures in the Turkish power grid') shows in its dynamical network model of the Turkish grid (citing the 2015 single-overloaded-line blackout affecting ~75 million people) that economic considerations on transmission line capacity directly conflict with stability. ([source](http://arxiv.org/abs/1907.05194v3))

### `GRID-087` — under_frequency_load_shedding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT delay manual or automatic load shedding once grid frequency falls below 59.4 Hz on a 60 Hz system
- **WHEN:** During an extreme generation-demand deficit when remaining online generators are bogged down by excess system load
- **WHY:** Once frequency drops below 59.4 Hz (1% below nominal 60 Hz), power plant protective relays start a countdown and trip generators offline if frequency does not recover within 9 minutes, triggering a cascading frequency drop that disconnects every generator on the grid.
- **PROOF:** Practical Engineering ("How Long Would Society Last During a Total Grid Collapse?") citing the February 2021 Texas winter storm, where grid frequency stayed below 59.4 Hz for over 4 minutes—less than five minutes short of the 9-minute relay trip threshold that would have caused total collapse. ([source](https://www.youtube.com/watch?v=_OpC4fH3mEk))

### `GRID-091` — grid_black_start_restoration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER re-energize transmission lines, substations, and consumer loads in an arbitrary order after a widespread grid collapse
- **WHEN:** Restoring bulk electricity service following a total blackout or loss of major interconnected sections of the transmission grid
- **WHY:** A de-energized grid is acutely sensitive to demand steps during restoration; reconnecting loads or lines out of sequence overwhelms the fragile initial generation before frequency and voltage stabilize, collapsing the recovering system back into a blackout.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") explaining why massive grid failures require strict black start sequencing rather than switching sections back on in any order. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-092` — inverter_black_start_and_islanding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT rely on grid-following solar, wind, or battery inverters to anchor an islanded microgrid or initiate a black start
- **WHEN:** Restarting a blacked-out grid section or operating an isolated electrical island without an online synchronous generator or grid-forming unit
- **WHY:** Grid-following inverters have no spinning mass and require a pre-existing stable grid frequency and voltage signal to latch onto; without a synchronous turbine or grid-forming inverter acting as the reference locomotive, they cannot export power at all.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") contrasting grid-following DC-to-AC inverters (which need an external reference like train carriages needing a locomotive) against grid-forming inverters and synchronous turbines that set their own 50 Hz reference. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-093` — grid_frequency_inertia_planning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER displace synchronous spinning generation with zero-inertia inverter resources without maintaining adequate physical or synthetic inertia
- **WHEN:** Operating an AC power grid with high inverter-based penetration exposed to sudden generator trips or rapid demand surges
- **WHY:** Physical inertia in spinning turbines resists instantaneous speed changes and buys crucial seconds for grid controls to respond; without sufficient real or synthetic inertia, a sudden supply-demand imbalance swings frequency too fast and too far, triggering a blackout.
- **PROOF:** The Electric Brit ("How to Restart the Grid after total collapse") explaining how spinning turbine mass buys critical seconds during sudden imbalances, whereas battery, solar, and most wind systems lack moving parts and inertia. ([source](https://www.youtube.com/watch?v=22T9-oknmLM))

### `GRID-110` — generator_overexcitation_var_trip (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT over-excite a local power plant generator past its protection limits to compensate for out-of-service capacitor banks.
- **WHEN:** Squeezing emergency reactive power (VARs) from remaining online generators during a local voltage depression.
- **WHY:** Pushing excitation beyond safe electrical or thermal limits triggers the generator's internal protection circuit, tripping the unit completely offline; losing a critical local voltage-support generator forces even heavier real and reactive power demands onto stressed transmission lines.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') detailing how FirstEnergy pushed Eastlake Unit 5 to supply VARs with four capacitor banks out, tripping its internal protection at ~1:30 PM and removing a vital Cleveland voltage source. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-116` — power_system_relay_protection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER rely solely on overcurrent trip thresholds for grid protection without differential current and frequency monitoring.
- **WHEN:** When configuring protective relays for substations, feeders, and interconnected transmission lines.
- **WHY:** High-current sensors cannot distinguish legitimate heavy loads from ground leaks or loss of synchronization; without differential current checks (comparing current in vs. out) and frequency monitoring, hidden faults and out-of-step components damage hardware before amps trip.
- **PROOF:** Practical Engineering (Grady) in "How Power Blackouts Work" explaining why amp-only breakers miss hidden faults without differential current and frequency synchronization relays. ([source](https://www.youtube.com/watch?v=R_HGnc63QKU))

### `GRID-117` — grid_contingency_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER trip or isolate a transmission line operating near peak capacity without accounting for instant load redistribution onto parallel lines.
- **WHEN:** During peak load periods when parallel transmission corridors are already running close to their thermal or stability limits.
- **WHY:** Isolating one faulted line automatically dumps its entire electrical load across the remaining parallel corridors, pushing those lines past their limits and triggering sequential trips in a runaway cascading blackout.
- **PROOF:** Practical Engineering (Grady) in "How Power Blackouts Work" demonstrating parallel line overload after single-line isolation and citing the 2003 U.S. Northeast and Ontario blackout. ([source](https://www.youtube.com/watch?v=R_HGnc63QKU))

### `GRID-118` — frequency_response_governors (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT rely on mechanical turbine governors or human dispatchers to arrest grid frequency collapse within the first 2 seconds of a major trip.
- **WHEN:** Immediately after a large generator or major transmission corridor trips offline and supply drops below demand.
- **WHY:** Grid wires store almost zero energy, so in seconds 0-2 only the swing equation and spinning turbine kinetic energy govern RoCoF; governors only respond at 2-10 seconds (NERC BAL-003), and boiler pressure and water columns carry mechanical lag that lets frequency keep falling.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" analyzing the sub-2-second swing equation window versus 2-10 second NERC BAL-003 governor lag. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-119` — under_frequency_load_shedding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER delay or disable automatic under-frequency load shedding (10-30% customer shedding under NERC PRC-006) as 60 Hz frequency approaches 58.5 Hz.
- **WHEN:** At 10-30 seconds into a severe generation deficit when primary governor response fails to stop frequency from sliding past 59.3 Hz toward 58.5 Hz.
- **WHY:** Between 58.0 and 58.5 Hz, long low-pressure steam turbine blades suffer violent resonant vibration off design frequency; plant protection relays automatically trip generators offline to save multi-million-dollar steel rotors, removing more supply and guaranteeing total grid collapse.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" detailing NERC PRC-006 step trip points (59.3 Hz down to 58.5 Hz) and low-pressure steam turbine blade resonance. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-122` — inverter_ride_through_compliance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER connect utility-scale solar, wind, or battery parks using legacy grid-following inverters without NERC PRC-024 and PRC-029 ride-through compliance.
- **WHEN:** On grids with high inverter-based resource penetration experiencing overvoltage, weak reactive margins, or rapid frequency swings.
- **WHY:** Legacy grid-following inverters automatically disconnect during sharp voltage or frequency transients, amplifying the initial power loss faster than relays can react; during the April 28, 2025 Spain and Portugal blackout, 15,000 MW tripped in 5 seconds and 31 GW hit 0 Hz in 27 seconds.
- **PROOF:** Scale & What If citing the March 2026 ENTSO-E expert panel final report on the April 28, 2025 Iberian blackout and NERC PRC-024 / PRC-029 ride-through mandates. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-123` — grid_inertia_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER retire heavy synchronous coal, gas, hydro, or nuclear spinning mass without replacing lost rotational inertia via synchronous condensers or grid-forming storage.
- **WHEN:** When transitioning an interconnection toward inverter-based generation while maintaining system stability against sudden N-1 contingencies.
- **WHY:** Stripping physical rotational inertia shrinks the survival window between a minor fault and total collapse from minutes to seconds (pushing RoCoF past 1 Hz/s, as in Iberia's 27-second collapse), leaving mechanical governors and load-shedding relays too slow to catch the drop.
- **PROOF:** Scale & What If comparing the 3-minute 2003 steam-grid collapse against the 27-second 2025 Iberian collapse (>1 Hz/s RoCoF) and explaining synchronous condensers and grid-forming inverters. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-128` — cold_load_pickup_restoration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER close too many distribution feeders simultaneously when reconnecting darkened neighborhoods after a blackout.
- **WHEN:** During grid restoration after power plants are synchronized and operators begin re-energizing residential and commercial distribution feeders.
- **WHY:** Outages destroy normal appliance cycling diversity so every thermostat, heat pump, AC, and water heater demands power at once while motors draw 3-5x normal running current at startup; that cold load pickup inrush spike drags frequency right back down and blacks out the newly rebuilt island.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" analyzing cold load pickup 3-5x motor startup inrush and island re-collapse. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-129` — grid_forming_virtual_inertia (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT expect standard grid-following storage or inverter systems to stabilize a black-started island or dead grid lacking an external voltage waveform.
- **WHEN:** When using utility-scale battery energy storage systems to stabilize weak grids or support system restoration without spinning fossil turbines.
- **WHY:** Passive grid-following inverters merely track an existing sine wave and drop out or fail to establish frequency and voltage stability; only grid-forming inverters that actively synthesize an alternating voltage waveform can inject virtual inertia electronically.
- **PROOF:** Scale & What If contrasting passive grid-following inverters against next-generation grid-forming battery storage inverters for fast frequency response and virtual inertia. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-133` — grid_black_start_cranking_paths (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT energize a transmission cranking path from a blackstart source before substations along the route disconnect their transformers.
- **WHEN:** Routing startup power from a designated blackstart generator over transmission lines to crank a large offline baseload plant.
- **WHY:** If intermediate substation transformers remain connected, the small blackstart source inadvertently tries to energize entire cities along the path and immediately collapses under the excessive load.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': explains that all substations along a predetermined cranking path must disconnect their transformers to isolate transmission lines before energizing them from a blackstart source. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-138` — cold_load_pickup_restoration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT reconnect all residential and commercial distribution loads at once after an extended blackout without staged load pickup.
- **WHEN:** Restoring customer service after a prolonged summer or winter outage while newly restarted generation capacity is still tight.
- **WHY:** Loss of appliance duty-cycle diversity causes every air conditioner, furnace, fridge, freezer, and water heater to start simultaneously, compounded by inductive motor inrush currents (e.g., 28 A startup vs 4 A no-load) that spike demand.
- **PROOF:** Practical Engineering (Grady) restoration load analysis: demonstrates a table saw inductive motor drawing 28 amps at startup before settling to 4 amps, explaining why simultaneous post-outage startup of air conditioners, fridges, furnaces, and water heaters creates enormous initial demand. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-162` — ibr_momentary_cessation_lvrt (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER configure bulk-connected IBRs to block gate firing commands into momentary cessation inside continuous or ride-through voltage envelopes (<0.9 pu).
- **WHEN:** When specifying Low-Voltage Ride-Through (LVRT) and High-Voltage Ride-Through (HVRT) control behavior for utility-scale solar PV, Type-4 wind, or BESS inverters.
- **WHY:** Blocking IGBT firing during transient voltage dips drops active and reactive current injection to zero simultaneously across an entire region, turning a minor fault into a GW-scale generation deficit; uncoordinated ramp-rate delays after voltage recovers further starve the grid during the post-fault swing.
- **PROOF:** NERC Blue Cut Fire Disturbance Report (Aug 2016, ~1,200 MW solar PV loss) and Palmdale Roost / Angeles Forest (Apr/May 2018, 900-1,100 MW loss) documented inverters blocking firing below ~0.9 pu and exhibiting prolonged post-fault active-power recovery delays, driving NERC PRC-024/PRC-028 and IEEE 2800 bans on momentary cessation in no-trip zones. ([source](https://transmission.bpa.gov/business/operations/GridModeling/Modeling_Notification_-_Modeling_Momentary_Cessation_-_2018-02-27.pdfXj%26.pdf))

### `GRID-164` — ibr_emt_vs_rms_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER certify grid-following IBR interconnections in weak grids (SCR < 3) using positive-sequence RMS phasor models (PSS/E, PSLF) alone without vendor-specific full-EMT (PSCAD/RTDS) validation.
- **WHEN:** When conducting interconnection stability studies, multi-plant screening, or fault-ride-through compliance verification in low Short-Circuit Ratio networks.
- **WHY:** In weak grids (high source impedance), an inverter's own active/reactive current perturbs local terminal voltage angle, causing the PLL to chase its own tail into underdamped oscillation or loss of synchronism; positive-sequence RMS models smooth out fast inner current loops, switching saturation, and negative-sequence coupling, falsely passing unstable plants.
- **PROOF:** NERC Odessa Disturbance analyses and ESIG/CIGRE studies showed plants that passed positive-sequence RMS studies failed catastrophically in real grid faults; FERC Order 901 and IEEE 2800 now mandate vendor EMT studies for weak-grid (SCR < 3) and Weighted/Composite SCR IBR interconnections. ([source](https://www.esig.energy/attachment/serve/weak-grid-connection-of-inverter-based-resources-why-are-we-still-talking-about-this-sebastian-achilles-2/))

### `GRID-166` — distance_relay_load_encroachment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER deploy large-reach Zone-3 mho distance relays for remote backup without load-encroachment blinders shaped to exclude emergency depressed-voltage load impedances.
- **WHEN:** When setting Zone-3 (and long-reach Zone-2) distance protection on bulk transmission lines per NERC PRC-023 loadability criteria.
- **WHY:** As parallel line outages drive current up and bus voltage sags, apparent impedance Z = V/I shrinks quadratically relative to power transfer (P proportional to V^2/Z), pulling healthy heavy-load impedance inside the large circular Zone-3 mho boundary; the relay trips healthy lines with no fault in seconds, leaving operators zero time to shed load.
- **PROOF:** U.S.-Canada Power System Outage Task Force Final Report (Aug 14, 2003 Blackout): after FirstEnergy's overloaded Sammis-Star 345 kV line tripped at 16:06 EDT, unblinded Zone-3 mho relays across Ohio and Michigan tripped healthy transmission lines on load encroachment, triggering the cascade. ([source](https://www.ferc.gov/sites/default/files/2020-05/ch5.pdf))

### `GRID-167` — power_swing_blocking_out_of_step (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER leave Zone-2 or Zone-3 distance elements unblocked by Power Swing Blocking (ANSI 68) or uncoordinated with Out-of-Step Tripping (ANSI 78) on major transmission corridors.
- **WHEN:** When designing distance protection for tie-lines and bulk corridors prone to electromechanical generator swings after fault clearing.
- **WHY:** During a recoverable electromechanical swing, voltage and current oscillate smoothly so apparent impedance Z(t) sweeps slowly across the R-X plane right through the Zone-3/Zone-2 mho circles; without dZ/dt concentric-blinder discrimination, distance relays mistake a survivable swing for a solid fault and sever healthy interconnectors.
- **PROOF:** IEEE PSRC reports on Power Swing and Out-of-Step Considerations show unblocked distance zones trip on recoverable swings because apparent impedance enters the mho circle at finite slip rates, unlike instantaneous short-circuit jumps. ([source](https://www.pes-psrc.org/kb/report/026.pdf))

### `GRID-170` — black_start_self_excitation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER energize long, lightly loaded HV/EHV transmission lines or cables directly from an isolated black-start generator without pre-connected shunt reactors, manual ramp-up, or verified reactive absorption headroom.
- **WHEN:** When developing and simulating NERC EOP-005 black-start cranking paths from isolated restoration units.
- **WHY:** Open-ended HV lines inject large leading capacitive charging MVARs (Ferranti effect); that leading armature current directly magnetizes the synchronous rotor field in positive feedback, driving terminal voltage uncontrollably upward even when the AVR drives field current to zero or negative limits, triggering instantaneous 59 overvoltage or 24 V/Hz trips and aborting black start.
- **PROOF:** CIGRE SC C4/B5 and NERC EOP-005 restoration analyses show uncompensated line-charging MVARs cause synchronous generator self-excitation where AVR buck capability is overwhelmed, requiring shunt reactors and staged energizing. ([source](https://electra.cigre.org/312-october-2020/technical-brochures/protection-and-automation-issues-of-islanded-systems-during-system-restoration-black-start.html))

### `GRID-190` — hvdc_inertia_and_frequency_response (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER credit non-grid-forming HVDC interconnectors with synthetic inertia or automatic AC frequency support during synchronous-link separation events
- **WHEN:** Evaluating frequency stability and contingency reserves for a sub-grid connected via both AC tie lines and line-commutated or fixed-power HVDC links
- **WHY:** Standard HVDC links hold scheduled power transfer regardless of AC frequency excursions, providing zero inertial damping or primary frequency response if the parallel AC interconnector trips and islands the region.
- **PROOF:** AEMO Update Report - Black System Event in South Australia on 28 September 2016 (Oct 19, 2016; Murraylink DC interconnector stayed connected through all 6 voltage disturbances but supplied zero inertia or frequency response when Heywood AC interconnector tripped at 16:18:15.8 losing 900 MW) ([source](http://pfbach.dk/firma_pfb/references/aemo_sa_blackout_update_report_19_october_2016.pdf))

### `GRID-195` — ufls_relay_frequency_tolerance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER allow uncalibrated UFLS relay frequency tolerances up to 0.15 Hz across interconnected TSOs near the Stage-1 load-shedding threshold
- **WHEN:** Under-frequency arrest settles right on the nominal first-stage load-shedding setpoint across a multi-country synchronous grid
- **WHY:** Legacy frequency relays with wide measurement tolerances either fail to trip or over-trip asymmetrically across borders, producing up to 6x regional disparity in shed load and severe post-arrest tie-line power swings.
- **PROOF:** UCTE Final Report - System Disturbance on 4 November 2006 (Jan 30, 2007; Western area lost 8,940 MW import and plunged to ~49.0 Hz in 8s; relay measurement tolerances of 0.005 Hz to 0.15 Hz caused actual shed load to vary from 3% in Netherlands to 19% in Portugal, totaling 17,000 MW load + 1,600 MW pump shed) ([source](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/publications/ce/otherreports/Final-Report-20070130.pdf))

### `GRID-203` — gravity_dam_uplift (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT raise the crest height of a concrete gravity dam during construction without proportionally widening its base and extending uplift-relief wells across both abutments.
- **WHEN:** Field changes add crest elevation without base widening, omit foundation grouting and hillside cutoff trenches, and limit uplift wells to the central riverbed section.
- **WHY:** Higher hydrostatic head increases overturning moment cubically while ungrouted abutment rock transmits full reservoir pressure under the base per Darcy's Law; unvented hydraulic uplift reduces effective concrete weight until abutment blocks float and shear out.
- **PROOF:** St. Francis Dam, March 12, 1928 (ASDSO / Geo-Institute): heightened to 205 ft during construction without widening its base, with zero grout curtain and only ten 2-in uplift wells beneath the central 120 ft of a 661-ft crest (leaving 270 ft per abutment undrained), Block 35 ruptured at 11:57 PM, killing ~425-450 people. ([source](https://damfailures.org/case-study/st-francis-dam-california-1928))

### `GRID-137` — synchroscope_breaker_closing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT close a synchronization breaker merely because the synchroscope needle passes straight up while still rotating.
- **WHEN:** Manually synchronizing a power plant or island grid to the main grid using a synchroscope or phase-difference lamp.
- **WHY:** A moving needle proves the two systems are still spinning at different frequencies; closing before the needle both stops moving and points straight up (or the phase lamp stays dark) causes destructive power surges across the breaker.
- **PROOF:** Practical Engineering (Grady) synchroscope and phase-light walkthrough: explains operators had to match both frequency and phase so the synchroscope needle both stopped moving and pointed directly up (or a phase light stayed off) before closing the breaker. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-075` — grid_blackout_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold internal utility engineering experts at trial hoping a tariff ordinary-negligence shield and bare proof of blackout occurrence will secure dismissal for lack of a prima facie case.
- **WHEN:** Defending a regulated electric utility in consolidated customer damages suits over a systemic grid blackout where the plaintiff concedes only the occurrence and damages while invoking a PSC-approved ordinary-negligence tariff defense.
- **WHY:** Because continuous electrical service means a grid failure signals an internal defect known exclusively to the utility's own specialists, withholding defendant-controlled experts forces the court to draw adverse inferences from the occurrence itself rather than dismissing for failure to prove a prima facie case.
- **PROOF:** Shankman v. Consolidated Edison Co. (Civ. Ct. City of N.Y., 1978-04-07), concerning the July 13-14, 1977 New York City power blackout, citing Texas Power & Light Co. v. Bristow, 213 S.W. 702, 705. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-077` — ancillary_services_ratemaking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume building a dedicated generating station to self-supply FERC-mandated regulation service guarantees full recovery of the plant's proposed tariff rate under 16 U.S.C. § 824d(a).
- **WHEN:** A transmitting electric utility replaces expensive FERC-approved third-party regulation-service purchases by constructing its own dedicated regulating power plant and filing a revised cost-recovery rate.
- **WHY:** FERC retains statutory authority under 16 U.S.C. § 824d(a) to find the utility's proposed self-supply regulation rate unjust and unreasonable, unilaterally substitute a lower modified rate, and order retroactive customer refunds for the overcollected rate differential.
- **PROOF:** Nw. Corp. v. Fed. Energy Regulatory Comm'n (D.C. Cir., 2018-03-16), denying APA review after FERC rejected NorthWestern's revised self-supply regulation-service rate, imposed a lower modified rate, and ordered customer refunds. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-079` — force_majeure_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT draft a natural gas force majeure 'full particulars' clause without an explicit, enforceable right to audit the supplier's financial and supply records during market spikes.
- **WHEN:** Sourcing physical fuel for a cogeneration plant under a take-or-pay gas contract exposed to correlated Gulf Coast hurricane force majeure declarations and 5x-10x spot price spikes.
- **WHY:** Without an enforceable audit mechanism over supplier records, a supplier declaring force majeure can short full contract volumes and refuse financial-record verification, forcing the buyer into prolonged diminished-capacity operation and multi-year litigation to challenge the excuse.
- **PROOF:** Cherokee County Cogeneration Partners, L.P. v. Dynegy Marketing & Trade, 305 S.W.3d 309 (Tex. App.—Houston [14th Dist.] 2009-12-22), where Dynegy declared force majeure after Hurricanes Katrina and Rita, refused Cherokee's financial-record audit demand, and forced diminished-capacity cogen operation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-081` — gas_transportation_tariffs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price a special industrial gas transportation discount below the regulator-approved tariff floor while assuming any resulting revenue shortfall can be recovered from captive customers.
- **WHEN:** A gas utility negotiates a special below-floor transportation discount contract (below the T-2 minimum floor of $0.2367/Mcf) to retain major industrial plants.
- **WHY:** State utility commissions can condition approval of below-floor special discount contracts on an explicit prohibition against socializing the revenue shortfall onto other ratepayers, forcing utility shareholders to absorb 100% of the discount gap.
- **PROOF:** Consumers Power Co. v. Public Service Commission, 226 Mich. App. 12, 572 N.W.2d 222 (1997-10-17), affirming the Michigan PSC proviso prohibiting recovery of revenue shortfalls below the $0.2367/Mcf T-2 tariff floor on James River Corp. discount contracts. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-082` — oil_pipeline_tariffs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a regulator-imposed interim crude oil pipeline tariff during a 7-month statutory suspension as genuinely voluntary or commercially avoidable by sitting out the suspension period.
- **WHEN:** An interstate common-carrier oil pipeline files an initial tariff and faces a seven-month statutory rate suspension paired with an agency-fixed interim rate.
- **WHY:** Because zero crude oil can legally flow through a common-carrier pipeline without a filed tariff, suspending operations for seven months is commercially impossible, leaving carriers economically compelled to accept unreviewable interim tariffs to commence throughput.
- **PROOF:** Mobil Alaska Pipeline Co. v. United States (5th Cir., 1977-07-29) (Roney, J., dissenting), analyzing ICC suspension of initial Trans-Alaska Pipeline rates under the Interstate Commerce Act and 43 U.S.C.A. § 1651. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-086` — natural_gas_pipeline_ratemaking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an NGA Section 5 order condemning a pipeline's selective discounting and imposing another pipeline's policy without an adequate individualized explanation.
- **WHEN:** When FERC acts under Section 5 of the Natural Gas Act to invalidate a natural gas pipeline's selective discounting practice and compel adoption of discounting policies from prior orders issued to other pipelines.
- **WHY:** Under Natural Gas Act Section 5 review in the D.C. Circuit, wholesale importation of discounting rules from other pipelines' orders without an adequate explanation for why the target pipeline's selective discounting is discriminatory, unjust, and unreasonable fails judicial review and results in vacatur of the orders.
- **PROOF:** Williston Basin Interstate Pipeline Co. v. FERC, 358 F.3d 45 (D.C. Cir. 2004-02-20): D.C. Circuit granted Williston's petition and vacated two FERC NGA § 5 orders for failing to provide an adequate explanation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GRID-102` — nuclear_common_mode_backup_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place emergency diesel generators, electrical switchgear, and DC battery banks within the same physical hazard envelope or flood elevation.
- **WHEN:** Designing or auditing on-site backup power architecture for nuclear safety trains against external natural hazards.
- **WHY:** Redundant backup trains sharing one common vulnerability fail simultaneously under a single external event; losing both AC diesels and DC battery/switchgear power eliminates both motive pumping power and control-room instrumentation, leaving operators blind to core state.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') citing the March 11, 2011 Fukushima Daiichi disaster, where the tsunami flooded diesels, electrical switchgear, and batteries simultaneously within an hour, causing loss of cooling and three reactor core meltdowns. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-105` — nuclear_grid_black_start_prohibition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to black-start a dead transmission grid using a nuclear reactor or restart a scrammed unit into an unstable grid.
- **WHEN:** Restoring bulk power system generation following a wide-area regional grid blackout.
- **WHY:** Nuclear plants require stable external offsite power to run large restart loads and maintain safe reactor operation; energizing into an unstable or dead grid risks immediate protection trips and secondary transients, forcing nuclear units to stay offline until black-start units stabilize the grid.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') noting that a nuclear plant cannot restart itself into a dead grid and that by the morning after the August 14, 2003 Northeast blackout, not a single nuclear restart had even been scheduled. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-107` — grid_state_estimator_topology_sync (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on manual phone-call updates to feed external transmission line outages into a reliability coordinator's State Estimator.
- **WHEN:** Operating real-time wide-area grid monitoring across interconnected reliability coordinator and control area boundaries.
- **WHY:** Raw SCADA measurements contain errors and timing skew; when external line trips are missing from the State Estimator's topology model, its mathematical solver cannot reconcile inconsistent inputs and fails to converge, blinding downstream contingency tools until manual troubleshooting catches up.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') citing the US-Canada 240-page task force report on MISO's State Estimator failing to converge from ~noon onward on August 14, 2003 because two external line trips lacked automatic data links. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-108` — grid_rtca_n_minus_1_blindness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a grid operating forecast as safe or 'in the green' while Real-Time Contingency Analysis (RTCA) is offline or non-convergent.
- **WHEN:** Managing bulk transmission flows during high peak demand and multiple forced generator outages.
- **WHY:** Grid flows shift across all parallel paths with every generation or load change; without active N-1 contingency simulations running on live State Estimator data, operators cannot identify which single line or unit trip will trigger an uncontrollable cascading failure.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') explaining how MISO's RTCA stayed offline until ~2 minutes before the cascade began, preventing MISO from seeing its N-1 vulnerability or issuing warnings to FirstEnergy. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-113` — transmission_thermal_sag_vegetation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit tree limbs inside transmission line clearance envelopes calculated for peak thermal sag under high current and zero wind.
- **WHEN:** Operating heavily loaded overhead transmission corridors on hot, still summer afternoons with minimal convective cooling.
- **WHY:** Resistive heating combined with hot ambient air and zero wind causes conductors to thermally elongate and sag closer to the ground; once one loaded line sags into a tree and trips, current redistributes onto parallel lines (jumping 70% to 88%+), heating and sagging them into trees in a domino cascade.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') tracing the sequential sag-into-tree faults on August 14, 2003: Harding-Chamberlin (~3:00 PM), Hanna-Juniper (surging from 70% to 88% capacity, tripping ~3:30 PM), and Star-South Canton (>100% capacity, locking out at 3:40 PM). ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-114` — unmonitored_auto_recloser_lockout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow repeated automatic circuit-breaker recloser operations on a transmission line to go uninvestigated as normal transient clears.
- **WHEN:** Monitoring overloaded overhead transmission lines equipped with automatic reclosers during peak thermal conditions.
- **WHY:** Auto-reclosers re-energize a line after transient faults, masking recurring physical contact such as thermal sag into vegetation; each trip-and-reclose stresses equipment until the breaker hits its lockout limit (e.g., third trip), permanently severing the corridor and dumping load onto lower-voltage 138 kV sub-transmission lines.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') noting that the overloaded Star-South Canton line tripped and auto-reclosed twice before locking out permanently on its third sag-into-tree fault at 3:40 PM, unnoticed due to dead alarms. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-120` — ems_situational_awareness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave congested 345 kV corridors uncurtailed when Energy Management System (EMS) alarm software freezes or reactive voltage support trips offline.
- **WHEN:** During high summer load when a major reactive-support generator trips and control room EMS alarms become unresponsive.
- **WHY:** Operators lose visibility into mounting overloads as lines sag into vegetation; in the August 14, 2003 blackout, failing to shed just 1,500 MW in northern Ohio before the Sammis-Star 345 kV line tripped turned a local tree-trimming failure into a 61.8 GW blackout across 50 million people.
- **PROOF:** Scale & What If citing the DOE/FERC/NERC joint task force report on the August 14, 2003 Northeast blackout (FirstEnergy Eastlake Unit 5 trip, frozen EMS alarm software, and Sammis-Star 345 kV trip). ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-124` — nuclear_edg_decay_heat_cooling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on offsite grid recovery or slow-starting backup diesels exceeding 10 seconds to cool a nuclear core after reactor scram.
- **WHEN:** Immediately after a grid collapse triggers automated control rod insertion (under 3 seconds) and loss of offsite power at a nuclear plant.
- **WHY:** Halting fission does not stop radioactive fission product decay heat; without emergency diesel generators cranking on compressed air, isolating safety buses, reaching rated speed and voltage, and loading cooling pumps within 10 seconds (backed by 7-day underground fuel), core coolant circulation is lost.
- **PROOF:** Scale & What If detailing U.S. NRC emergency diesel generator 10-second loading standards and the nine U.S. reactors that tripped during the August 2003 Northeast blackout. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-126` — hyperscale_datacenter_backup_cooling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume UPS batteries and standby diesel generators protect hyperscale AI data centers if backup cooling chillers fail to restart cleanly.
- **WHEN:** During a grid voltage collapse when city-scale data center loads transfer onto uninterruptible batteries and standby diesel generators.
- **WHY:** Even if compute racks stay powered through the UPS-to-diesel transition, any failure or delay in chiller restart causes server rack temperatures to spike within minutes, triggering emergency thermal shutdowns.
- **PROOF:** Scale & What If in "What Happens in 100 Seconds Without Electricity?" examining hyperscale AI data center power and chiller restart failure modes. ([source](https://www.youtube.com/watch?v=YxJkhaVNFYE))

### `GRID-131` — power_plant_black_start_bootstrapping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a large coal, gas, or nuclear baseload power plant can self-start from zero without an external cranking power source.
- **WHEN:** Planning or executing power plant restarts during a widespread blackout after large baseload units have tripped offline.
- **WHY:** Large plants consume 5 to 10 percent of their generated electricity (such as 18 MW at a quarter of nameplate capacity) just to power auxiliaries and excitation, requiring more than 100 typical standby generators if unsupported.
- **PROOF:** Practical Engineering (Grady) in 'What Is A Black Start Of The Power Grid?': notes power plants consume 5 to 10 percent of the electricity they generate (18 MW at a quarter nameplate capacity for his nearest plant, over 100 standby generators) and must bootstrap from designated blackstart sources. ([source](https://www.youtube.com/watch?v=uOSnQM1Zu4w))

### `GRID-140` — nem_export_tariff_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite rooftop solar-only unit economics on retail net-metering export assumptions in markets subject to avoided-cost net billing tariffs.
- **WHEN:** Operating a residential solar origination or TPO leasing/PPA business in a high-penetration grid market transitioning from retail net metering (NEM 2.0) to avoided-cost net billing (NEM 3.0).
- **WHY:** Slashing grid export credits by ~75% to wholesale avoided-cost rates destroys standalone solar payback unless paired with costly battery storage, triggering an immediate 66%-83% demand cliff that collapses fixed-overhead installation volumes and bankrupts dealer-reliant EPCs.
- **PROOF:** California CPUC NEM 3.0 (April 2023) cut export rates ~75% from ~$0.25-$0.30/kWh to ~$0.05-$0.08/kWh; CALSSA tracked a 66%-83% sales drop and ~70% of contractors in financial distress, preceding Titan Solar's June 2024 Chapter 7 liquidation and SunPower's August 2024 Chapter 11 ($1B-$10B liabilities). ([source](https://www.utilitydive.com/news/california-rooftop-solar-nem-30-outlook/702498/))

### `GRID-145` — grid_interconnection_queue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite utility-scale solar or standalone BESS development timelines on sub-2-year interconnection assumptions or refund-free serial queue positions.
- **WHEN:** Developing grid-connected solar or energy storage projects in congested U.S. RTO/ISO interconnection queues subject to FERC Order No. 2023 cluster reforms.
- **WHY:** Queue congestion totaling ~2,600 GW—over twice the entire U.S. installed generation fleet—stretches median request-to-COD timelines past 5 years (8+ years in PJM), while FERC Order 2023 imposes non-refundable study fees, strict site control, and withdrawal penalties that strand development capital.
- **PROOF:** LBNL's "Queued Up" report shows ~2,600 GW in U.S. queues at year-end 2023, median wait times exceeding 5 years (8+ years in PJM), ~75%-80% historical capacity withdrawal rates, and only ~13%-14% historical solar completion. ([source](https://emp.lbl.gov/queues))

### `GRID-146` — dcfc_pre_operational_lease_drag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute fixed site-host ground leases that commence rent obligations at lease signing or physical stall completion rather than utility energization (PTO).
- **WHEN:** Scaling DC fast-charging networks dependent on local utility grid upgrades, switchgear, and long-lead power transformers.
- **WHY:** Physical charger installation finishes months or years before utilities deliver transformers and energize sites; lease rent on unenergized stalls cannot sit in Cost of Sales under GAAP and hits G&A overhead directly, burning unmonetized cash before a single kWh is sold.
- **PROOF:** EVgo Form 10-K filings disclose that utility interconnection and power transformer delays stall completed chargers before energization, forcing site-host lease rent for non-operational sites to be expensed into G&A overhead rather than matched against charging revenues. ([source](https://content.edgar-online.com/ExternalLink/EDGAR/0001558370-22-004199.html?hash=9d4359789f43b2d38b470e37a0c1a5af93e18a5514ec289a9756229040ada8ed&dest=evgo-20211231x10k_htm))

### `GRID-147` — tax_equity_fmv_step_up (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lever a residential solar TPO business on aggressive appraisal-based Fair Market Value (FMV) step-ups above construction cost without funded tax-indemnity reserves or ITC insurance.
- **WHEN:** Monetizing Section 48/48E Investment Tax Credits by contributing or selling installed residential solar/storage systems into tax equity partnership flips or inverted leases.
- **WHY:** Tax equity investors size upfront capital on appraised FMV rather than wholesale cost-plus; if the IRS challenges the step-up valuation on audit, the investor faces credit disallowance plus interest/penalties and enforces corporate tax-indemnity cash calls against the sponsor.
- **PROOF:** Sunrun and Sunnova Form 10-K Risk Factors explicitly warn that IRS challenges to system FMV valuations can trigger material indemnification payouts to tax equity partners and restrict financing, requiring specialized ITC insurance policies. ([source](https://www.sec.gov/Archives/edgar/data/1772695/000177269525000020/nova-20241231.htm))

### `GRID-148` — bess_lease_residual_value_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER book sales-type lease or ABS collateral value on aggressive unguaranteed residual values for lithium-ion battery storage at 10-20 year lease expiration.
- **WHEN:** Securitizing or accounting for residential and C&I solar-plus-storage leases where battery hardware forms a material share of capitalized system value.
- **WHY:** Unlike 25-year silicon PV panels, lithium-ion batteries suffer calendar/cycle capacity fade and sharp capex price deflation; faster-than-modeled degradation or hardware obsolescence forces downward residual-value write-downs that erode SPE collateral coverage.
- **PROOF:** SEC 10-K filings for residential solar-plus-storage operators disclose that sales-type lease net investments rely on estimated unguaranteed residual values of hardware, creating collateral and impairment risk if battery values decline or degrade. ([source](https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/R10.htm))

### `GRID-151` — post_isa_transformer_stranding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit GPU debt or build capex on an approved Interconnection Service Agreement before substation transformers ship
- **WHEN:** When sequencing GPU procurement, construction financing, and commercial RFS dates after utility queue approval
- **WHY:** Signing an Interconnection Service Agreement no longer clears the critical path: 3-to-4-year substation transformer and transmission backlogs strand completed shells and GPU debt with zero revenue while six months of energization slip cuts project IRR nearly in half.
- **PROOF:** PJM data (Data Center Knowledge, May 2026) shows projects took 3+ years to sign an ISA plus 4+ more years waiting downstream post-approval (21 GW stuck in engineering/procurement); Wood Mackenzie cites substation transformer lead times >160 weeks (up to 210 weeks). Data Center Frontier shows a 6-month delay halves a 60 MW facility's IRR from 17.1% to 8.8%. ([source](https://www.datacenterknowledge.com/energy-power-supply/why-ai-data-center-projects-face-years-of-delays-after-approval))

### `GRID-152` — rto_large_load_curtailment_mandate (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite firm 99.99% uptime colocation in PJM or SPP without matching dedicated generation or upgrade cost buffers
- **WHEN:** When siting >20 MW AI data centers in PJM, SPP, or ERCOT wholesale transmission footprints
- **WHY:** Federal and RTO large-load rules increasingly condition fast-track interconnection on non-firm curtailable service or 100% network-upgrade cost assignment, violating standard enterprise/AI SLAs unless backed by expensive Bring-Your-Own-Generation (BYOG) capacity.
- **PROOF:** PJM's Independent Market Monitor filed a Nov 25, 2025 FERC complaint to block large data centers unless reliably served without blackouts after data center load drove $16.6B in higher capacity costs; DOE's Oct 23, 2025 § 403 ANOPR assigns 100% network upgrade costs to >20 MW loads and PJM's NCBL proposal mandates priority curtailment. ([source](https://www.utilitydive.com/news/pjm-data-center-interconnection-market-monitor-ferc-complaint/806527/))

### `GRID-154` — first_of_a_kind_rate_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fund first-of-a-kind utility generation inside a regulated rate base without binding pre-approved abandonment recovery.
- **WHEN:** Deploying unproven IGCC, clean-coal, or experimental generation assets within a traditional cost-of-service regulated utility subsidiary.
- **WHY:** Cost-of-service regulation imposes asymmetric technology risk: upside is capped at authorized ROE, while commissioning failures and cost tripling trigger "used and useful" disallowances and forced asset conversion—wiping out multiples of subsidiary equity.
- **PROOF:** Southern Company's Mississippi Power Kemper IGCC plant ballooned from a $2.2B-$2.9B budget to ~$7.5B before the coal gasifier was abandoned to run on natural gas alone, forcing >$6B in shareholder write-downs, ratepayer refunds, and federal investigations. ([source](https://www.utilitydive.com/news/doj-opens-investigation-into-kemper-plant-as-southern-warns-of-possible-ma/553936/))

### `GRID-155` — nuclear_megaproject_prudency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on initial regulatory project certification to shield multi-billion-dollar generation CapEx overruns from rate-base caps.
- **WHEN:** Executing multi-year regulated nuclear or baseload construction under state public service commission monitoring dockets.
- **WHY:** When EPC contractors collapse and schedules slip across multiple rate cycles, commissions pivot from ongoing construction monitoring to negotiated settlement caps that permanently strip billions of overrun CapEx from the rate base, leaving equity to absorb unrecoverable debt service.
- **PROOF:** On Georgia Power's Plant Vogtle Units 3 & 4 expansion (exceeding $10B for Georgia Power's share), a 2023 Georgia Public Service Commission stipulation capped capital cost recovery from ratepayers at ~$7.56B and forced shareholders to absorb a $2.6B disallowance. ([source](https://psc.ga.gov/site/assets/files/7668/media_advisory_8_30_23_vogtle_prudency_stipulation.pdf))

### `GRID-157` — regulated_water_balance_sheet (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER load a price-capped utility with heavy inflation-indexed debt solely because its Regulatory Capital Value (RCV) is inflation-linked.
- **WHEN:** Structuring Whole Business Securitizations or acquisition leverage for regulated water or grid utilities under five-year RPI/CPIH price reviews.
- **WHY:** Index-linked debt accretes inflation directly onto principal every period, whereas RCV inflation adjustments trickle into cash flows slowly over multi-year price determinations. Inflation spikes balloon nominal leverage and break interest-cover buffers just as mandatory CapEx spikes.
- **PROOF:** Thames Water's heavy RPI/CPIH index-linked bond stack drove statutory net debt above £15B while Ofwat's PR24 framework demanded massive sewage/network CapEx and ~70% target gearing with dividend restrictions, forcing emergency debt-for-equity restructuring talks. ([source](https://www.ofwat.gov.uk/wp-content/uploads/2024/12/PR24-final-determinations-Aligning-risk-and-return-appendix.pdf))

### `GRID-159` — eccs_multiphase_piping_hydraulics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave high-point piping segments unvented or unmonitored in standby ECCS, decay heat removal, and containment spray suction/discharge headers.
- **WHEN:** Maintaining and surveilling standby safety injection, residual heat removal, and containment spray piping under NRC GL 2008-01.
- **WHY:** Dissolved gas evolution, valve back-leakage, or nitrogen cover-gas intrusion slowly accumulates pockets in elevated piping loops. Upon pump start, swept suction voids cause immediate gas binding and loss of pump head, while compressed discharge voids trigger destructive water-hammer pressure surges or air-lock flow blockage.
- **PROOF:** NRC Generic Letter 2008-01 ("Managing Gas Accumulation in Emergency Core Cooling, Decay Heat Removal, and Containment Spray Systems") and LaSalle compliance evaluations detailing pump cavitation, flow blockage, and water hammer from entrapped piping voids. ([source](https://www.nrc.gov/docs/ml0729/ml072910759.pdf))

### `GRID-160` — bwr_suppression_pool_strainer_clogging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size BWR suppression-pool ECCS suction strainers on pure-fiber or coarse-debris assumptions when fine corrosion sludge co-exists in the wetwell.
- **WHEN:** Qualifying passive BWR ECCS suction strainers for post-blowdown suppression-pool recirculation.
- **WHY:** LOCA blowdown turbulence suspends wetwell corrosion sludge alongside torn fibrous insulation. A small mass of fibers forms a filtering matrix that captures dense particulate sludge, driving head loss orders of magnitude higher than either debris constituent alone and cavitating ECCS pumps within minutes.
- **PROOF:** NRC Bulletins 93-02 and 96-03 evaluations (referenced in IAPSAM/NRC strainer reviews) documenting rapid BWR ECCS suction strainer blockage and NPSH loss from mixed fibrous insulation and suppression-pool sludge debris. ([source](https://www.iapsam.org/psam14/proceedings/paper/paper_79_1.pdf))

### `GRID-165` — ibr_multiple_fault_ride_through (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit undisclosed OEM cumulative ride-through event counters to trip IBR plants offline after multiple closely spaced network voltage dips without grid-operator visibility and coordination.
- **WHEN:** When specifying converter fatigue protection and auto-reclosure coordination for wind or solar farms in storm-prone transmission corridors.
- **WHY:** Automated line reclosures and storm-induced faults deliver a rapid burst of successive voltage dips within 1-2 minutes; if converters silently enforce a rolling N-dip LVRT counter, multiple farms hit their counter limit simultaneously after surviving individual faults, causing an abrupt step-loss of generation that overloads interconnectors.
- **PROOF:** AEMO investigation of the September 28, 2016 South Australia Black System event: successive transmission faults/reclosures in ~89 seconds breached undocumented wind-turbine ride-through counters, abruptly tripping 456 MW of wind generation, overloading the Heywood Interconnector, and causing a statewide blackout. ([source](https://www.aemo.com.au/-/media/files/electricity/nem/market_notices_and_events/power_system_incident_reports/2017/integrated-final-report-sa-black-system-28-september-2016.pdf))

### `GRID-171` — black_start_cold_load_pickup (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restore feeder blocks based on pre-outage steady-state diversity load ratings during black start without applying 2-3x (up to 6-10x transient inrush) CLPU multipliers and staged block limits.
- **WHEN:** When sizing restoration load-pickup steps and setting feeder overcurrent/UFLS relays in NERC EOP-005 system restoration plans.
- **WHY:** After prolonged de-energization, thermal/compressor diversity collapses to 100% duty cycle simultaneously; energizing a nominal feeder triggers 2-3x sustained demand (with 6-10x motor-starting inrush at poor lagging power factor), collapsing frequency and voltage on the low-inertia island or tripping inverse-time overcurrent relays right back to black.
- **PROOF:** PNNL and OSTI black-start cold-load pickup studies document 2-3x sustained load loss-of-diversity (compounded by 6-10x motor inrush) tripping weak islanded generation and distribution feeders unless restored in small segmented blocks. ([source](https://pnnldoc.pnnl.gov/main/publications/external/technical_reports/PNNL-32773.pdf))

### `GRID-172` — bess_clean_agent_deflagration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on sealed-enclosure clean-agent gas suppression (such as Novec 1230) as a standalone mitigation for Li-ion BESS thermal runaway
- **WHEN:** Designing fire protection and HVAC damper interlocks for containerized or enclosed stationary BESS installations
- **WHY:** Clean agents extinguish open flames and seal enclosures by closing HVAC dampers, but they lack cooling capacity to halt thermal runaway; damaged cells continue venting unignited H2, CO, and CH4 for hours into an airtight container until air ingress forms an explosive mixture.
- **PROOF:** DNV GL forensic investigation of the April 19, 2019 APS McMicken (Surprise, AZ) BESS explosion established that Novec 1230 extinguished flames and closed dampers to seal the container, trapping unignited off-gas for hours before oxygen ingress triggered a violent deflagration injuring four firefighters (dnv.com). ([source](https://www.dnv.com/article/safety-first-energy-storage-industry-continues-to-learn-from-battery-fires-201703/))

### `GRID-173` — bess_deflagration_venting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit UL 9540A-sized mechanical off-gas purge ventilation and NFPA 68/69 deflagration relief panels on enclosed BESS structures
- **WHEN:** Engineering walk-in containers or indoor enclosures housing lithium-ion battery racks under NFPA 855
- **WHY:** Airtight containers and unvented indoor rooms act as confined pressure vessels during cell venting; without gas-detector-triggered purge ventilation and directional blast relief panels, accumulated off-gas produces catastrophic structural rupture upon ignition.
- **PROOF:** DNV GL forensic findings on McMicken (2019) and postmortem analysis of the 2021 Beijing Dahongmen indoor BESS detonation (which killed firefighters) established that lacking combustible gas detection, purge ventilation, and deflagration relief panels enabled fatal overpressure (vigilexenergy.com / epa.gov). ([source](https://vigilexenergy.com/wp-content/uploads/2024/05/Mitigating-Risks-of-Explosion-and-fire-for-BESS-v2.pdf))

### `GRID-174` — bess_water_suppression_shorting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy unsegregated overhead water sprinkler systems over exposed high-voltage DC racks without fault-tolerant activation and drainage isolation
- **WHEN:** Specifying fire suppression and false-trip protection for indoor multi-megawatt BESS rack halls
- **WHY:** Inadvertent sprinkler discharge or valve failure bridges high-voltage DC busbars, module interconnects, and BMS harnesses with conductive water, directly inducing ground faults, electrical arcs, melted wiring, and secondary thermal damage without a prior cell fire.
- **PROOF:** Sandia National Laboratories BESS failure tracking documented the September 2021 Vistra Moss Landing incident, where a sprinkler system malfunction and resulting water shorting caused severe smoke, localized heat damage, and melted wiring (sandia.gov). ([source](https://www.sandia.gov/app/uploads/sites/163/2023/06/2023ESSRF_Session6.2_Srinivasan_Lakshmi.pdf))

### `GRID-175` — ul9540a_gas_yield_scaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate BESS enclosure ventilation or explosion-venting capacity from single-cell datasheets instead of full-module UL 9540A propagation testing
- **WHEN:** Sizing deflagration panels, gas detectors, and exhaust fans for commercial or utility BESS installations under NFPA 855
- **WHY:** Single-cell tests omit multi-cell radiative/conductive cascades, secondary pyrolysis of module plastics, and peak transient gas release rates; sizing ventilation or blast panels from cell-only values causes overpressure failure during real propagation.
- **PROOF:** Post-McMicken code analyses (Exxfire / DNV) document that UL 9540A large-scale module and unit testing is required to measure actual gas generation rates, flammability, and thermal propagation behavior to size NFPA 855/68/69 controls (exxfire.com). ([source](https://exxfire.com/blog/what-is-deflagration-risk-in-battery-energy-storage-and-how-is-it-managed/))

### `GRID-176` — gas_electric_interdependency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave upstream natural-gas wellheads, processing plants, or electric pipeline compressors on standard rolling-blackout distribution feeders without critical-load exclusion.
- **WHEN:** Designing electric utility load-shed circuits and critical-load registries in grids dependent on gas-fired generation
- **WHY:** Manual or automatic electrical load shedding de-energizes gas compressors and wellheads, dropping pipeline pressure and starving thermal power plants of fuel—forcing more generator trips and deeper load shedding in a compounding grid-collapse feedback loop.
- **PROOF:** FERC-NERC February 2021 Winter Storm Uri joint report (ERCOT): local distribution companies omitted most gas production, processing, and compressor stations from critical-load lists, causing rolling blackouts to cut gas pressure and trip additional gas-fired power plants. ([source](https://www.ferc.gov/news-events/news/final-report-february-2021-freeze-underscores-winterization-recommendations))

### `GRID-178` — coupled_sector_winterization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mandate cold-weather winterization solely for electric power generators while leaving upstream gas wellheads, gathering lines, and processing plants un-winterized.
- **WHEN:** Establishing regional grid reliability standards and cold-weather readiness requirements across coupled gas-electric markets
- **WHY:** Even fully winterized power plants with uninterrupted station power trip offline when un-winterized upstream gas wells and processing trains freeze mechanically and cut pipeline supply pressure during prolonged cold snaps.
- **PROOF:** FERC-NERC February 2021 Winter Storm Uri joint report: frozen natural-gas components and lost gas production caused severe fuel shortages that tripped thermal generation offline, prompting FERC-NERC to require coordinated physical winterization across gas assets as well as power plants. ([source](https://www.ferc.gov/sites/default/files/2023-11/24_Winter-Storm_Elliot_1107_1300.pdf))

### `GRID-179` — bess_suppression_short_circuit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on building-level water deluge fire suppression as the primary thermal-runaway control in high-density indoor NMC battery storage halls without module-level electrical isolation and barriers.
- **WHEN:** Specifying fire-suppression architecture for multi-megawatt indoor Nickel Manganese Cobalt (NMC) lithium-ion battery energy storage facilities
- **WHY:** Water cannot halt oxygen-releasing internal cell thermal runaway and risks bridging energized high-voltage DC racks, forcing firefighters to shut down suppression mid-incident to avoid worsening electrical arcs and let the hall burn out.
- **PROOF:** WECC/CA reports on the January 16, 2025 Vistra Moss Landing Phase 1 (Moss 300, ~100,000 NMC modules) fire: responders disabled active fixed water suppression due to electrical short-circuit hazards and let sections burn out, damaging ~55% of batteries and forcing ~1,200 evacuations. ([source](https://www.waterboards.ca.gov/centralcoast/board_info/agendas/2025/apr/item11_stfrpt.pdf))

### `GRID-180` — bess_legacy_code_grandfathering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grandfather early pre-NFPA 855 indoor utility-scale battery storage halls without retroactive thermal-propagation, gas-venting, and state-of-charge hazard audits.
- **WHEN:** Auditing legacy utility-scale stationary energy storage installations built prior to modern NFPA 855 fire safety standards
- **WHY:** Pre-standard indoor halls pack tens of thousands of high-energy modules into a single uncompartmentalized volume lacking propagation separation and deflagration venting, allowing one cell fault to cascade across the entire building.
- **PROOF:** WECC and CPUC GESS reviews following the January 16, 2025 Vistra Moss Landing Phase 1 fire (~100,000 modules, ~55% damaged): legacy pre-NFPA 855 design prompted industry-wide retroactive evaluation and CPUC auditing of BESS suppression, SOC, and containment protocols. ([source](https://www.wecc.org/sites/default/files/documents/progress_report/2025/Moss%20Landing%20BESS%20Fire%20Report%20Final%2012.22.25.pdf))

### `GRID-185` — reactive_power_reserve_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume rated generator reactive power (VAR) capability is deliverable in emergencies if normal-condition tests were skipped to avoid overvoltage
- **WHEN:** Planning or operating a reactive-power-constrained load pocket with non-utility generators whose maximum VAR output has not been field-verified
- **WHY:** Excitation limiters, auxiliary bus voltage constraints, and unverified generator-owner contracts conceal unavailable dynamic VAR reserves under normal load, leaving operators blind to sudden voltage collapse during N-1 contingencies.
- **PROOF:** U.S.-Canada Power System Outage Task Force Final Report & Implementation Report (Aug 14, 2003 Northeast Blackout; Northern Ohio reactive shortage; R15.A.4 noted large FirstEnergy units could not be tested to max VAR limits without exceeding voltage limits) ([source](https://www.energy.gov/oe/articles/blackout-2003-blackout-final-implementation-report))

### `GRID-186` — cold_weather_generator_derating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a generating unit's stated ambient design temperature as a safe cold-weather operating floor without component-level wind-chill protection
- **WHEN:** Forecasted cold fronts combine freezing precipitation and sustained winds within or near a plant's nominal ambient rating
- **WHY:** Exposed uninsulated sensing lines, pressure transmitters, and wet auxiliary piping freeze rapidly under wind chill above nameplate ambient thresholds, tripping entire multi-hundred-megawatt units via false instrumentation signals.
- **PROOF:** FERC-NERC-Regional Entity Final Report on February 2021 Cold Weather Outages (Winter Storm Uri, Nov 16, 2021 release; 81% of freeze-related generating unit outages occurred at temperatures above the units' stated ambient design temperatures) ([source](https://www.spp.org/documents/66475/ferc%20nerc%20memo%20freeze%20release%20final%20111621.pdf))

### `GRID-187` — generator_auxiliary_winterization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defer freeze protection on minor plant sensing and auxiliary components while assuming major turbine/boiler enclosures ensure winter readiness
- **WHEN:** Auditing thermal or wind generation fleet readiness ahead of seasonal cold-weather reliability assessments
- **WHY:** Over two-thirds of cold-weather unit trips originate in just a handful of small exposed auxiliary components (sensing lines, valves, transmitters, wind-turbine blades/controls) whose failure forces automatic protective shutdown of intact primary machinery.
- **PROOF:** FERC-NERC-Regional Entity Final Report on February 2021 Cold Weather Outages (Nov 16, 2021; freezing [44.2%] and fuel issues [31.4%] caused 75.6% of outages; protecting just 4 component types could have cut outages 67% in ERCOT, 47% in SPP, 55% in MISO South) ([source](https://www.spp.org/documents/66475/ferc%20nerc%20memo%20freeze%20release%20final%20111621.pdf))

### `GRID-191` — inter_tso_tie_line_protection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate an inter-TSO EHV tie line without exchanging and aligning both terminals' distance/overcurrent protection trip settings against operator alarms
- **WHEN:** High cross-border power flows push tie lines near thermal limits between neighboring Transmission System Operators
- **WHY:** When one TSO's control-room alarm (2,000 A) sits almost on top of the neighboring TSO's automatic protection trip (2,100 A), a routine 50-67 A flow fluctuation trips the tie line before dispatchers recognize an emergency.
- **PROOF:** UCTE Final Report - System Disturbance on 4 November 2006 (Jan 30, 2007; on 380 kV Landesbergen-Wehrendorf tie, E.ON Netz alarm threshold was 2,000 A while RWE TSO protection trip at Wehrendorf was 2,100 A; RWE warned of 1,795 A safety limit at 21:41 CET) ([source](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/publications/ce/otherreports/Final-Report-20070130.pdf))

### `GRID-193` — day_ahead_congestion_forecast_coordination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance planned EHV double-circuit line outages past Day-Ahead firm capacity cutoffs while omitting the outage from regional DACF forecast files
- **WHEN:** External parties (e.g., shipyards or construction) request advancing a scheduled EHV transmission outage into an earlier evening peak or high-wind window
- **WHY:** Neighboring TSOs cannot reduce day-ahead cross-border exchange schedules after market firm-capacity deadlines pass, leaving unmodeled loop flows to violate N-1 security across adjacent grids without online contingency visibility.
- **PROOF:** UCTE Final Report - System Disturbance on 4 November 2006 (Jan 30, 2007; E.ON Netz moved 380 kV Conneforde-Diele outage 3h early to 21:38/21:39 Nov 4 after 08:00 D-1 capacity cutoff, omitted it from Nov 3 18:00 DACF file, and lacked automatic online N-1 contingency analysis in Lehrte SCADA/EMS) ([source](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/publications/ce/otherreports/Final-Report-20070130.pdf))

### `GRID-194` — distributed_generation_reconnection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow distribution-connected wind and CHP generators to auto-reconnect solely on local frequency thresholds without TSO release during system splits
- **WHEN:** An interconnected grid splits into an over-frequency generation-surplus island with limited TSO telemetry over distribution-connected generators
- **WHY:** As over-frequency momentarily settles toward nominal, uncoordinated auto-reconnection timers dump gigawatts of wind/CHP generation back into an already-surplus island where thermal units are at minimum load, overloading cross-border transformers.
- **PROOF:** UCTE Final Report - System Disturbance on 4 November 2006 (Jan 30, 2007; North-East island spiked to 51.4 Hz at 22:10; starting 22:13 windmills in Germany/Austria auto-reconnected as frequency eased to 50.3 Hz, driving frequency back to 50.45 Hz and overloading Poland's Krajnik 400/220 kV transformer to 147%) ([source](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/publications/ce/otherreports/Final-Report-20070130.pdf))

### `GRID-198` — francis_turbine_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT return a welded Francis hydro runner to load-regulating service across forbidden transition power bands without dynamic rotor rebalancing and stud ultrasonic inspection.
- **WHEN:** Runner blades undergo weld repairs for cavitation pitting (up to 12 mm deep) and bearing vibration rises to 0.15 mm post-repair before climbing past 4x peer-unit levels.
- **WHY:** Residual rotor unbalance couples with intense hydraulic pressure pulsations and water strokes inside non-recommended Band II (265-570 MW at 212 m head), driving high-cycle fatigue through head-cover hold-down studs until instantaneous overload unzipping ejects the rotating assembly.
- **PROOF:** Sayano-Shushenskaya Hydroelectric Station Unit 2, Aug 17, 2009 (Rostekhnadzor / Sedmak & Veg 2012): operating at 475 MW (256 m3/s) with 0.84 mm bearing vibration (>4x limit), 41 of 49 recovered 80-mm cover studs showed fatigue cracks (8 >90% cross-section, 6 missing nuts), ejecting the turbine cover, flooding 9 of 10 units, and killing 75-76 workers. ([source](http://divk.inovacionicentar.rs/ivk/ivk12/099-IVK2-2012-TS-EV.pdf))

### `GRID-199` — francis_turbine_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute repeated rapid load swings or unscheduled shutdowns through a high-pulsation hydro power band while vibration registers on plant seismic instruments.
- **WHEN:** An electro-hydraulic governor repeatedly ramps unit output between 100-200 MW and 600 MW across a prohibited mid-load band while station seismographs record turbine shaking.
- **WHY:** Repeatedly traversing the cavitation transition band under ~212 m head subjects runner and wicket gates to vertical hydraulic thrust spikes that push the rotor upward against an already fatigued head cover, triggering sudden fastener rupture during shutdown attempts.
- **PROOF:** Sayano-Shushenskaya Unit 2, Aug 16-17, 2009 (Sedmak & Veg 2012): after Jan-Mar 2009 installation of a new electro-hydraulic speed regulator, overnight load cycling (600 MW to 100-200 MW at 20:30, 600 MW at 03:00, 200 MW at 03:30, 600 MW at 03:45) produced seismic-registered vibrations and upward rotor thrust that ruptured the 80-stud cover at 08:13. ([source](http://divk.inovacionicentar.rs/ivk/ivk12/099-IVK2-2012-TS-EV.pdf))

### `GRID-201` — spillway_chute_hydraulics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place single-layer chute slab rebar and joint dowels together near the top surface over uncleaned clayey rock, nor normalize recurring drain flows via surface patches.
- **WHEN:** Chute slabs crack immediately after construction above drains, repair patches delaminate within 1-2 years, and collector outfalls discharge even when spillway gates are shut.
- **WHY:** Co-locating top rebar and dowels with 6-in aggregate creates a shallow delamination plane; chronic slab leakage erodes underlying clayey fines into shallow voids and corrodes rebar and anchors across cracks while cosmetic patches mask structural capacity loss until explosive uplift.
- **PROOF:** Oroville Dam Service Spillway, 1969-2017 (IFT Report Jan 2018, pp. 15-17, 34-37): up to 50% of weathered foundation had "compacted clayey fines" left in place, No. 5 joint dowels sat directly below the single top rebar mat with 6-in aggregate, and repeated 1-2 year patch failures preceded the Feb 7, 2017 slab uplift. ([source](http://npdp.stanford.edu/sites/default/files/other_materials/independent_forensic_team_report_final_01-05-18_-_copy.pdf))

### `GRID-206` — pumped_storage_controls (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate an uncompacted dumped-rockfill pumped-storage dike lacking an emergency spillway without periodic crest-settlement surveys tied directly to pump-cutoff setpoints.
- **WHEN:** Forty years of differential settlement lowers sections of a concrete parapet wall atop dumped rockfill protected only by a 3-ft outboard concrete footing.
- **WHY:** As overtopping head rises over the broad-crested parapet, the falling water nappe trajectory shifts outward beyond the narrow 3-ft footing directly onto exposed uncompacted rockfill, rapidly eroding and breaching the entire dike wall.
- **PROOF:** Taum Sauk Upper Reservoir, Dec 14, 2005 (FERC Report 2006; ASDSO): built of dumped uncompacted rockfill (90-ft dike + 10-ft parapet, 6,562-ft perimeter, zero spillway), differential settlement at the northwest rim let rising nappe flow clear the 3-ft outboard footing at 05:09 AM, unzipping a 656-ft breach in 25 minutes. ([source](https://damsafety.org/reference/taum-sauk-upper-dam-breach-ferc-no-p-2277-technical-reasons-breach-december-14-2005))

### `GRID-158` — nde_inspection_degradation_masking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defer bare-metal inspection and cleaning of reactor-vessel head penetration annuli when crusty white flange deposits obscure nozzle-to-head welds.
- **WHEN:** Conducting PWR outage walkdowns and Boric Acid Corrosion Control (BACC) inspections on insulated RPV heads.
- **WHY:** Dry surface crust from benign flange leaks visually conceals active wet sub-crust boric-acid corrosion tunneling sideways along CRDM J-groove welds beneath mirror insulation. Leaving deposits uncleaned allows deep structural cavities to grow undetected across multiple fuel cycles.
- **PROOF:** NRC NUREG-1823 and NRC Bulletins 2001-01 and 2002-01/02 findings on Davis-Besse, documenting how accumulated boric-acid crust and insulation interference masked multi-year active carbon-steel wastage beneath surface deposits. ([source](https://www.nrc.gov/docs/ML0430/ML043000274.pdf))

### `GRID-181` — bess_stranded_energy_remediation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an extinguished utility-scale lithium-ion BESS fire as electrochemically inert without staged de-energization and long-horizon thermal monitoring during cleanup.
- **WHEN:** Planning post-fire overhaul, stranded-energy decommissioning, and hazardous waste handling after a lithium-ion BESS fire
- **WHY:** Fire-damaged modules retain substantial stranded electrical and chemical energy behind compromised separators; mechanical disturbance, moisture shifts, or residual faults can trigger delayed short-circuits and flare-ups months into remediation.
- **PROOF:** EPA Region 9 and Moss Landing response records for the Jan 16, 2025 Vistra fire: remediation required submerging tens of thousands of still-charged damaged modules in controlled saltwater baths to de-energize them, yet a cleanup flare-up still occurred in September 2026. ([source](https://www.mosslandingresponse.com/))

### `GRID-202` — unlined_emergency_spillway (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cap damaged service spillway releases to spare downstream powerhouse assets if doing so forces overflow onto an untested, unarmored emergency spillway hillside.
- **WHEN:** Operators limit service spillway discharge to hold tailwater below powerhouse flooding levels while rising reservoir inflow approaches an unlined emergency ogee weir.
- **WHY:** Access roads and hillside gullies concentrate even <10% of design flow into erodible shear zones; at low head, the falling nappe hugs the rock face and generates intense backroller scour at knickpoints, driving rapid headcutting toward the weir apron much faster than high-flow tractive scour.
- **PROOF:** Oroville Dam Emergency Spillway, Feb 11-12, 2017 (IFT Report Jan 2018, pp. S-2, 39-41; ASDSO): 36 hours of overflow peaking at just 12,500 cfs (1.6 ft depth, ~3% of the 350,000 cfs design capacity) caused rapid headcut erosion toward the short ogee crest apron, forcing evacuation of ~188,000 people. ([source](https://damsafety.org/reference/dam-failure-case-study-oroville-dam-california-2017))

## Tier A — Empirical Failure Modes & Postmortems (24)

### `GRID-061` — n_minus_1_load_monotonicity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assume large-blackout cascading failure risk increases monotonically with system load level, even in N-1 secure grids.
- **WHEN:** When assessing expected blackout size across varying load regimes in transmission systems that already satisfy N-1 security criteria.
- **WHY:** Cascading risk depends heavily on pre-contingency dispatch states and multi-branch outage interactions, causing expected large-blackout risk to vary non-monotonically with system load rather than simply rising at peak demand.
- **PROOF:** 'Changes in Cascading Failure Risk with Generator Dispatch Method and System Load Level' Monte Carlo outage studies on N-1 secure IEEE RTS and 2383-bus cases. ([source](http://arxiv.org/abs/1308.5474v2))

### `GRID-065` — line_tolerance_first_order_collapse (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT expect gradual or linear load-loss degradation when transmission line tolerance alpha lies in the 1 < alpha < 2 regime.
- **WHEN:** When operating transmission grids with line maximal-to-initial load tolerance ratio 1 < alpha < 2 under single-line failure contingencies.
- **WHY:** Blackout yield follows a bimodal distribution characteristic of a first-order phase transition: a single random line trip either causes negligible current loss or escalates with high probability into a massive cascade leaving final consumed yield below 80%.
- **PROOF:** 'A study of cascading failures in real and synthetic power grid topologies using DC power flows' on the US Western Interconnect (USWI) and DADA topologies showing bimodal first-order collapse to <80% yield for 1 < alpha < 2. ([source](http://arxiv.org/abs/1609.07395v1))

### `GRID-096` — contingency_reserve_and_loss_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT size system redundancy and Resource Loss Protection Criteria solely around the capacity of the single largest physical plant fault
- **WHEN:** Calculating contingency reserves and N-1 protection margins in grids with high penetrations of inverter-based generation
- **WHY:** Correlated inverter-control responses across geographically dispersed solar plants can multiply a single localized fault by more than 8x within seconds, exhausting conventional single-contingency reserves and forcing emergency customer load shedding if a second fault occurs.
- **PROOF:** Practical Engineering ("Connecting Solar to the Grid is Harder Than You Think") showing how the 300 MW Odessa lightning arrestor failure multiplied into a 2,500 MW loss (~5% of Texas demand) that nearly breached ERCOT's Resource Loss Protection Criteria. ([source](https://www.youtube.com/watch?v=7G4ipM2qjfw))

### `GRID-196` — geomagnetic_induced_current_svc_protection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER expose Static Var Compensators (SVCs) with harmonic-sensitive protection to unmitigated GIC half-cycle saturation on long EHV transmission corridors
- **WHEN:** Severe solar-induced geomagnetic storms drive quasi-DC geomagnetically induced currents through grounded EHV transformer neutrals on long lines
- **WHY:** Half-cycle transformer core saturation injects harmonics and absorbs massive reactive power, tripping the very SVCs relied upon to hold corridor voltage and causing rapid voltage collapse and angular instability across parallel lines.
- **PROOF:** Australian Bureau of Meteorology Space Weather Services - Power Failure in Canada During 1989 (March 13, 1989 Hydro-Québec storm at 2:45 a.m.; transformer saturation tripped SVCs at Chibougamau and La Vérendrye, triggering voltage oscillations that tripped 5 James Bay 735 kV lines, losing 9,450 MW of 21,350 MW load in seconds) ([source](https://www.sws.bom.gov.au/Educational/1/3/12))

### `GRID-056` — adversarial_substation_hardening (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER rely on deterministic load-based (DLB) station hardening against adaptive adversaries even when it matches minimax performance on average.
- **WHEN:** When allocating limited cyber-physical hardening budgets across substations and generators under resource asymmetry favoring attackers.
- **WHY:** Power grids contain low-load yet high-payoff topological nodes that load-ranked heuristics leave undefended; an adaptive attacker computing a best response to DLB exploits those unprotected nodes to trigger larger cascading customer outages than under a minimax defense.
- **PROOF:** 'Power Grid Defense Against Malicious Cascading Failure' empirical game-theoretic evaluation on a real-world power grid network showing DLB underperforms minimax against best-response attacks due to low-load, high-payoff nodes. ([source](http://arxiv.org/abs/1401.1086v1))

### `GRID-058` — topological_robustness_metrics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assess or optimize power grid cascade robustness using purely topological graph metrics that ignore Kirchhoff's laws.
- **WHEN:** When ranking transmission grid designs or deliberate-attack vulnerabilities across meshed AC/DC power networks.
- **WHY:** Purely topological connectivity metrics fail to capture electrical power flow allocation governed by Kirchhoff's laws, misestimating true grid robustness compared to physics-aware metrics such as effective graph resistance.
- **PROOF:** 'The Impact of the Topology on Cascading Failures in Electric Power Grids' (IEEE 118-bus system validation of effective graph resistance over purely topological metrics). ([source](http://arxiv.org/abs/1401.4473v1))

### `GRID-064` — steady_state_cascade_approximation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT certify power grids against cascading failures using only sequences of steady-state power flow snapshots.
- **WHEN:** When evaluating national-scale AC transmission network resilience and line-trip propagation following disturbances.
- **WHY:** Cascading failures exhibit sub-minute flow transients on the order of seconds that interact with generator synchronization dynamics; steady-state step-by-step approximations omit these transient overshoots and miss dynamically induced secondary failures.
- **PROOF:** 'Dynamically induced cascading failures in power grids' analysis of synchronization dynamics across national European power grids showing second-scale flow transients drive collective cascades. ([source](http://arxiv.org/abs/1707.08018v2))

### `GRID-066` — blackout_latent_period_monitoring (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT delay cascade intervention simply because initial line overloads are few and served load yield remains high after a line trip.
- **WHEN:** During the early time steps immediately following an initial transmission line failure on grids susceptible to major cascading blackouts.
- **WHY:** Major blackouts exhibit a latent period whose duration scales with line tolerance alpha, during which only a few lines appear overloaded and yield stays high; treating that quiet window as steady containment forfeits the critical early-intervention period before abrupt collapse.
- **PROOF:** 'A study of cascading failures in real and synthetic power grid topologies using DC power flows' (USWI DC power flow study identifying a latent period proportional to line tolerance alpha before collapse). ([source](http://arxiv.org/abs/1609.07395v1))

### `GRID-067` — hidden_relay_failure_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT evaluate targeted-attack cascade resilience with structural or linear flow models that omit relay hidden failures and transient stability.
- **WHEN:** When simulating cascading outage extent under simultaneous cyber or physical attacks on critical transmission and control elements.
- **WHY:** Attacks introduce electromechanical transient instabilities and trigger dormant hidden failures in protection systems, causing relay misoperations that disconnect intact lines and drive severe cascades invisible to static structural or linear flow analyses.
- **PROOF:** 'Cascading Failures in Power Grids' dynamic stability and hidden-failure protection modeling of simultaneous targeted attacks on national power systems. ([source](http://arxiv.org/abs/2209.08116v2))

### `GRID-069` — grid_islanding_source_distribution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT deploy network-partitioning islanding algorithms for cascading-failure isolation when distributed generation sources are clustered or poorly distributed.
- **WHEN:** When partitioning an interconnected power grid (e.g., IEEE 118/300-bus or WSCC 179-bus scale) into fault-isolated islands to halt an overload cascade.
- **WHY:** Fault-isolation partitioning relies on well-distributed local generation to sustain separated subgrids; when distributed sources are sparse or poorly distributed, the partitioning algorithm fails to carve out small self-contained islands and instead merges buses into oversized superislands that cannot contain the cascade.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): islanding partitioning simulations on IEEE 118, IEEE 300, and WSCC 179-bus models show island formation degrades into superislands unless distributed sources are well distributed. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-070` — grid_homogeneous_load_shedding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER rely on homogeneous (uniform) load reduction across grid buses as the primary mitigation against an active cascading failure when targeted shedding is available.
- **WHEN:** During active overload cascades on multi-bus transmission networks (such as IEEE 118-bus, IEEE 300-bus, or WSCC 179-bus systems).
- **WHY:** Although homogeneous load reduction is simpler to implement, shedding load uniformly across all buses fails to prioritize relief on the bottleneck corridors propagating the overload, leaving the cascade substantially worse mitigated than under targeted load reduction.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): cascading-failure mitigation comparisons on IEEE 118, IEEE 300, and WSCC 179-bus networks show Targeted Load Reduction is much more effective than Homogeneous Load Reduction. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-071` — grid_topology_proxy_robustness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT extrapolate a power grid's cascading-failure robustness from synthetic graphs that only match aggregate network characteristics without preserving exact topology.
- **WHEN:** When evaluating topological resilience or designing grid upgrades against cascading failures using IEEE 118/300-bus benchmark equivalents or generated surrogate graphs.
- **WHY:** Generated graphs engineered to match the statistical characteristics of IEEE test networks still exhibit higher robustness to cascading failures than the actual IEEE test topologies, meaning surrogate models with matched summary metrics systematically underpredict real-topology cascade vulnerability.
- **PROOF:** Topological Analysis and Mitigation Strategies for Cascading Failures in Power Grid Networks (arXiv:1212.5620v1): generated graphs with characteristics similar to IEEE 118 and IEEE 300 test systems consistently proved more robust to cascading failures than the actual test topologies. ([source](http://arxiv.org/abs/1212.5620v1))

### `GRID-072` — grid_n_minus_1_cascade_efficiency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER treat a single-substation outage in an interconnected transmission grid as a localized N-1 perturbation bounded by the <1% topological node loss.
- **WHEN:** When assessing single-node contingency risk or transmission efficiency resilience on large interconnected networks such as the North American power grid.
- **WHY:** Long-distance interconnectivity propagates disturbances across the network via load redistribution onto neighboring substations; disrupting a single substation triggers an overload cascade across 40% of transmission substations and can cause a 25% drop in overall transmission efficiency.
- **PROOF:** Modeling Cascading Failures in the North American Power Grid (arXiv:cond-mat/0410318v1): modeling actual North American grid topology with substation load/overload behavior shows 40% of transmission substations trigger cascading failures when disrupted, with single-substation loss causing up to 25% transmission efficiency loss. ([source](http://arxiv.org/abs/cond-mat/0410318v1))

### `GRID-073` — grid_sequential_outage_nonlinearity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT model sequential multi-substation outages as causing linearly compounding cascade efficiency losses after an initial substation disruption.
- **WHEN:** When forecasting marginal transmission efficiency degradation across successive substation removals on the North American power grid after an initial overload cascade.
- **WHY:** A single critical substation removal inflicts the primary nonlinear jump in damage (up to 25% transmission efficiency loss via overload cascade), whereas subsequent node removals produce only incremental degradation in line with topological resilience to <1% node loss.
- **PROOF:** Modeling Cascading Failures in the North American Power Grid (arXiv:cond-mat/0410318v1): systematic node-disruption modeling finds that a single substation loss inflicts substantial cascade damage while subsequent removals produce only incremental effects. ([source](http://arxiv.org/abs/cond-mat/0410318v1))

### `GRID-074` — grid_sync_control_line_protection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT design post-fault synchronization controllers for node-failure recovery without explicitly modeling line overflow limits and per-line protection tripping.
- **WHEN:** Following large perturbations that cause a node failure in a high-voltage transmission grid (such as the Italian high-voltage power grid) equipped with line protection mechanisms.
- **WHY:** When a node fails, power flow redistributes immediately across surviving transmission lines; if control ignores overflow constraints, the redistributed flow activates per-line protection relays and triggers a cascading sequence of line failures alongside loss of synchrony.
- **PROOF:** Multilayer control of synchronization and cascading failures in power grids (arXiv:2312.16508v1): study of the Italian high-voltage power grid shows post-node-failure flow redistribution activates per-line protection mechanisms, requiring an overflow-aware multilayer proportional-integral control formulation. ([source](http://arxiv.org/abs/2312.16508v1))

### `GRID-090` — ac_reactive_power_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER size or operate AC transmission capacity assuming only devices that actively consume real energy drive current flow on the grid
- **WHEN:** Managing alternating-current power flow and equipment loading across transmission lines serving diverse end-user devices
- **WHY:** Specific grid-connected devices force generators and transmission lines to produce and shuttle power through the system without actually consuming it, consuming grid capacity and causing unexpected system behavior under disturbance.
- **PROOF:** Practical Engineering ("The Most Confusing Part of the Power Grid") demonstrating on a shop grid model that certain AC-connected devices force the grid to produce and move power back and forth even without consuming it. ([source](https://www.youtube.com/watch?v=ZwkNTwWJP5k))

### `GRID-103` — station_blackout_dc_load_shedding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave non-essential DC loads energized during a Station Blackout while relying on steam-driven turbine pumps.
- **WHEN:** Operating a nuclear plant after losing both offsite grid power and all on-site emergency AC diesel generators.
- **WHY:** Steam-driven decay-heat pumps require no AC motor because reactor steam spins the turbine, but their controls and key valves still depend on finite station battery banks; failing to shed non-essential loads exhausts amp-hours before cooling can be restored.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') explaining 1988 federal Station Blackout coping rules (4–8 hours) and noting operators strip non-essential DC loads to stretch battery amp-hours, which enabled a steam-driven pump at one Fukushima unit to run nearly three days. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-104` — nuclear_portable_flex_staging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on fixed installed safety equipment without hardened, diversely stored portable pumps, generators, and pre-built plant tie-in connections.
- **WHEN:** Preparing nuclear stations for extended loss of all AC power (ELAP) caused by beyond-design-basis natural disasters.
- **WHY:** Fixed on-site backups can all be destroyed simultaneously by a severe earthquake or flood; without hardened portable FLEX gear on site (Phase 2) and standardized external tie-in points for off-site 24-hour fly-in/truck-in SAFER equipment (Phase 3), operators cannot sustain core cooling once installed batteries deplete.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') citing the NRC's March 2012 post-Fukushima FLEX order and the two National SAFER Response Centers in Memphis, TN and Phoenix, AZ built to deliver portable generators, pumps, and hoses to any US plant within 24 hours. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-106` — emergency_diesel_fuel_logistics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a 7-day on-site diesel reserve guarantees multi-week blackout survival when regional fuel pipelines fail.
- **WHEN:** Planning extended station-blackout logistics for nuclear units running emergency diesel generators and portable FLEX pumps.
- **WHY:** Every backup layer—on-site EDGs, portable diesel pumps, and external resupply trucks—depends on refined diesel fuel; a concurrent regional pipeline outage can exhaust commercial fuel deliveries across an entire region within days, severing resupply before grid restoration completes.
- **PROOF:** Fault Margin ('What Happens to Nuclear Plants When the Power Grid Dies?') highlighting the 7-day federal EDG fuel guidance alongside the 2021 pipeline shutdown that cut ~45% of East Coast fuel for five days and ran gas stations dry across the Southeast. ([source](https://www.youtube.com/watch?v=HiP8Iof3NV8))

### `GRID-111` — scada_alarm_stall_it_silo (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER troubleshoot a hung control-room SCADA or alarm computer system in IT without immediately alerting live grid operators.
- **WHEN:** Experiencing EMS/SCADA display freezes, infinite loops, or unacknowledged alarm queue stalls during active grid operations.
- **WHY:** Control room operators rely on event-driven alarms rather than continuously watching every voltage and current trace; if IT investigates a silent alarm freeze without telling operators, operators drive blind—like watching a fuel gauge stuck on 'full'—missing consecutive line trips until cascade.
- **PROOF:** Practical Engineering (Grady, 'What Really Happened During the 2003 Blackout?') reporting that FirstEnergy's alarm system stalled in an infinite loop at ~2:15 PM and IT staff knew and troubleshot it without notifying operators, leaving them blind during three line trips. ([source](https://www.youtube.com/watch?v=KciAzYfXNwU))

### `GRID-150` — bess_thermal_runaway_insurance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER budget multi-decade utility-scale BESS opex on static property insurance rates or assume single-rack thermal events are cleanly isolated without prolonged stranded-energy demolition.
- **WHEN:** Developing, insuring, and operating large-scale lithium-ion Battery Energy Storage Systems (100+ MW / MWh) in dense indoor or multi-building enclosures.
- **WHY:** Thermal runaway fires damage adjacent modules while leaving stranded residual electrical energy that can re-ignite during remediation over a year later—causing underwriters to hike premiums, pull capacity, and mandate costly NFPA 855 separation and off-gas detection retrofits.
- **PROOF:** Vistra's 300 MW / 1,200 MWh Moss Landing BESS suffered a January 2025 fire damaging ~55% of modules and a September 2026 flare-up during demolition/remediation, tightening BESS property insurance markets around NFPA 855 compliance and stranded-energy risks. ([source](https://fireprotectionunlocked.com/article-moss-landing-again.html))

### `GRID-188` — market_scarcity_reliability_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on energy-only scarcity price caps without enforceable capacity/weatherization obligations to guarantee physical cold-weather survival
- **WHEN:** Designing wholesale electricity market incentives for extreme multi-day weather contingencies in isolated interconnections
- **WHY:** Without non-performance penalties or capacity obligations, extreme scarcity price spikes reward surviving capacity during shortages rather than funding pre-event capital winterization, leaving aggregate generation vulnerable to correlated weather collapse.
- **PROOF:** McCullough Research Review of FERC/NERC Feb 2021 ERCOT Blackouts (Oct 18, 2021; ERCOT administratively held $9,000/MWh scarcity pricing ~300x normal on Feb 15, 2021 during rolling blackouts; Granger causality showed rolling blackouts caused gas production & gas-plant drops at 99% significance) ([source](https://www.mresearch.com/wp-content/uploads/FERC-NERC-Feb-2021-Grid-Operations-Presentation-38-RM.pdf))

### `GRID-143` — dcfc_copper_vandalism (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget EV fast-charging maintenance solely around normal wear-and-tear while deploying exposed, unmonitored heavy-gauge or liquid-cooled copper cables in open 24/7 parking lots.
- **WHEN:** Operating unstaffed public DC fast-charging stations with 150kW-350kW+ copper charging cables during periods of elevated scrap copper prices.
- **WHY:** Extreme value asymmetry destroys site economics: a thief earns $25-$150 in scrap metal, but each severed cable forces an immediate stall outage, damages internal pins or liquid-cooling lines, triggers $2,500-$5,700+ in truck-roll replacement costs, and craters mandatory uptime metrics.
- **PROOF:** Industry security analyses and CISA alerts document that thieves net ~$25-$150 in scrap per cut DCFC cable while CPOs incur $2,500 to $5,700+ per incident in replacement parts, dispatch labor, and lost revenue across EVgo, ChargePoint, and Electrify America sites. ([source](https://www.3sisecurity.com/ev-charging-cable-theft-risks-costs-prevention-strategies/))

### `GRID-149` — dcfc_uptime_verification_gap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT measure EV charger uptime solely via backend OCPP heartbeat pings when government subsidies (NEVI 97%) and driver throughput depend on end-to-end physical session completion.
- **WHEN:** Operating public DC fast-charging fleets funded by federal/state grants with strict uptime SLAs (such as NEVI's 97% mandate) and complex payment/cellular stacks.
- **WHY:** A charger reporting "online" via backend telemetry still fails drivers at the stall due to payment terminal freezes, blank screens, broken connector latches, or OCPP handshake drops—creating a ~25-point gap between claimed uptime and actual functionality.
- **PROOF:** A UC Berkeley field study of Bay Area public DC fast chargers found only 72.5%-73.3% of EVSEs were fully functional (citing screen, connector, and payment errors), versus 95%-98% network-reported uptime and NEVI's mandatory 97% uptime threshold. ([source](https://ww2.arb.ca.gov/sites/default/files/BARCU/barcu-attach/20-electifyamericacycl4-AncCZ1QKVWQCYQBy.pdf))
