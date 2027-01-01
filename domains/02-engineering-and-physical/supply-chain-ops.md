# Supply Chain & Logistics Operations (`161` walls · `19` code-provable [11.8%] · `142` informal-only · `38` Diamond S3)

> Cascading failures, JIT fragility, human factors, CRM & single points of failure  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (80)

### `OPS-005` — aviation_accidents (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume standard sequenced canopy-then-seat ejection timing remains collision-free during an aerodynamic flat spin.
- **WHEN:** Ejection from tandem-seat tactical aircraft (e.g., F-14) experiencing an aerodynamic flat spin.
- **WHY:** Ejection pyrotechnic timing is calibrated for forward airflow clearing the canopy rapidly; flat-spin low-pressure wake stalls the canopy directly in the vertical ejection corridor just long enough for the rear seat's rocket firing to intersect it.
- **PROOF:** In F-14 flat spins, a low-pressure wake above the fuselage stalls the jettisoned canopy so it bobbles for an extra few hundredths of a second over the cockpit, disrupting the canopy -> rear-seat -> front-seat timing sequence and causing the rear-seat occupant to strike the canopy (real Navy incident depicted in Top Gun). ([source](https://aviation.stackexchange.com/a/12828))

### `OPS-016` — aviation_safety (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT design commercial passenger aircraft fuselages as rigid, impact-proof structures expecting occupants to survive high-speed collisions.
- **WHEN:** High-speed commercial aircraft impact regimes (up to Mach 0.85) against rigid terrain or structures where stopping distance is severely constrained.
- **WHY:** Kinetic energy scales with velocity squared while human physiological deceleration tolerance drops sharply with duration; an unyielding fuselage transmits lethal peak g-forces and sustained deceleration directly to passengers rather than dissipating energy over survivable stopping distances.
- **PROOF:** Eiband diagrams show human deceleration tolerance is limited to 40 g for 0.1 s and 10 g for >1 s; by E = mv^2/2 = mas, stopping at 10 g (98.0665 m/s^2) requires s = v^2/(2a)—already 4.6 m at 30 m/s—whereas a Mach 0.85 crash provides nowhere near the required deceleration distance, leaving occupants dead inside an intact hull. ([source](https://aviation.stackexchange.com/a/16553))

### `OPS-031` — multilateral_supply_chain_clearing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not apply standard two-sided double-auction rules directly to multilateral supply-chain markets involving buyers, multiple sellers, transporters, and mediators without redefining competition as external competition and multilateral trade reduction.
- **WHEN:** Clearing markets where each valid trade requires coordinating more than two agent roles (e.g., buyers, heterogeneous sellers, transporters, and mediators).
- **WHY:** Two-sided double-auction pricing assumes every trade set has strictly one buyer and one seller; applying it without external competition and multi-category trade reduction breaks strong budget balance or truthfulness across multi-party trade chains.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") generalizes Segal-Halevi et al. (2016) from buyer-seller pairs to arbitrary multi-category trade sets using external competition, multilateral trade reduction, and multiple ascending prices to preserve obvious truthfulness and strong budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `OPS-007` — aviation_aerodynamics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT attempt a 180-degree engine-out turnback to the runway without sufficient altitude and climb-to-sink performance margin, especially at high true airspeeds.
- **WHEN:** After engine failure during climb-out in a single-engine aircraft, where true airspeed (which rises with altitude for a fixed indicated speed) dictates turn diameter.
- **WHY:** Turn radius grows quadratically with true airspeed (spanning ~0.42 nm at 60 kt, ~1.4 nm at 110 kt, and ~3 nm at 160 kt); if the aircraft's climb rate did not exceed its banked glide descent rate (+41% sink at 45° bank) long enough to accumulate altitude above the multi-mile turn path, the glide intersects terrain before reaching the runway.
- **PROOF:** Turnback kinematics: 'At 110 knots (true speed, not indicated) the turn will take about 1.4 nm, at 160 knots it will already be about 3 nm. At 60 knots it will only be 0.42 nm... the plane needs to have sufficient power to climb faster than it will descend in the glide and you have to be high enough.' ([source](https://aviation.stackexchange.com/a/857))

### `OPS-018` — aviation_safety (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER volunteer incident details on a post-landing FAA or ATC phone call before consulting aviation legal counsel or AOPA legal services.
- **WHEN:** Immediately after landing following an inadvertent controlled-airspace incursion (e.g., entering Class B without clearance) when ATC issues a phone number to call.
- **WHY:** Unprotected admissions made directly to FAA personnel during the post-landing call can be used as evidence in certificate enforcement actions, bypassing the statutory enforcement-immunity protections designed into ASRS self-reporting.
- **PROOF:** Following an inadvertent Class B airspace incursion, volunteering explanations on the controller-provided FAA phone line exposes the pilot to enforcement action, whereas filing an Aviation Safety Reporting System (ASRS) report bars the FAA from using submitted details against the pilot in enforcement proceedings. ([source](https://aviation.stackexchange.com/a/11))

### `OPS-049` — rail_consignee_demurrage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER list a third-party transloader or warehouseman as the sole consignee on a rail bill of lading unless they accept demurrage risk.
- **WHEN:** When a transloader, pier operator, or warehouse receives inbound railcars on behalf of cargo owners without being a party to the rail transportation contract.
- **WHY:** Under the Interstate Commerce Commission Termination Act consignee-agent provision, 49 U.S.C. § 10743(a)(1), an entity named on the bill of lading as sole consignee is presumptively liable by statute for railcar unloading demurrage regardless of lack of privity to the underlying freight contract.
- **PROOF:** CSX Transportation Co. v. Novolog Bucks County, 502 F.3d 247 (3d Cir. 2007): Third Circuit held transloader named as sole consignee on inbound steel railcars was presumptively liable under 49 U.S.C. § 10743(a)(1) despite not signing the rail contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-051` — shipper_consignee_default_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a bill-of-lading clause placing discharge and lighterage at the consignee's risk shields the shipper from detention liability.
- **WHEN:** When a shipper executes a bill of lading containing an express covenant that the consignee will receive cargo immediately and continuously upon vessel readiness.
- **WHY:** Because the shipper is a direct contracting party to the bill of lading, a consignee's failure to receive cargo continuously or provide lighters constitutes a breach by the shipper itself, making the shipper directly liable to the charterer or carrier for detention damages.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Second Circuit held respondents, as shippers and parties to the bills of lading, liable for the 18-day discharge delay despite Clause VI assigning lighterage risk and expense to consignees. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-054` — title_passage_demurrage_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume passing cargo title to the buyer at vessel loading extinguishes the seller's liability to the carrier for unloading demurrage.
- **WHEN:** When a seller ships under a cost-plus-freight supply contract transferring title on loading and bill-of-lading delivery while separately contracting for ocean carriage.
- **WHY:** Title transfer governs ownership between buyer and seller, not the seller's independent privity under its contract of affreightment; if the buyer delays discharge at destination, the vessel owner can still hold the seller liable for unloading demurrage, forcing the seller to seek buyer indemnification.
- **PROOF:** Woodcraft Works, Ltd. v. United States (Ct. Cl. 1957): lumber seller prepaid freight and passed title on loading for delivery to Okinawa, yet remained liable under its affreightment contract for buyer-caused unloading demurrage. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-056` — rail_demurrage_tariff_timing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER budget or contest railcar detention charges using the demurrage tariff in effect on the bill-of-lading shipment date.
- **WHEN:** When rail shipments are tendered in transit shortly before an Interstate Commerce Commission demurrage rate increase takes effect prior to arrival and unloading.
- **WHY:** Demurrage liability attaches upon detention after arrival at destination rather than at origin dispatch, so a higher ICC tariff taking effect mid-transit applies to all post-effective-date detention days and can nearly double accrued charges.
- **PROOF:** Illinois Central Railroad Co. v. Texas Eastern Transmission Corp., 533 F.2d 272 (5th Cir. 1976): 264 pipe carloads shipped April 21–28 were assessed the higher May 1 ICC rate upon May 5–20 unloading ($14,485 vs. $8,030 under the shipment-date rate). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-155` — dark_store_zoning_reclassification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign urban street-level retail leases for dark stores without binding zoning clearance confirming warehouse and fulfillment use.
- **WHEN:** When leasing dense residential or mixed-use storefronts (<400m²) to sustain 10-to-15-minute delivery radii.
- **WHY:** Dark stores black out storefront windows and replace retail foot traffic with constant courier staging, sidewalk congestion, and late-night restocking noise. City councils reclassify these sites from retail shops into banned warehouses or wholesale storage, issuing freeze orders and daily fines that strand multi-year lease liabilities and break delivery-radius coverage.
- **PROOF:** Paris reclassified dark stores (<400m²) as prohibited urban warehouses in central residential zones with mass closure notices and daily fines against Getir, Gorillas, Flink, and Cajoo; Amsterdam froze new dark stores in 2022; NYC DOB cited Gopuff, Gorillas, and Jokr sites for illegal storage use. ([source](https://reflexscience.univ-gustave-eiffel.fr/en/read/articles/flink-getir-cajoo-dark-stores-and-quick-commerce-are-reshaping-big-cities))

### `OPS-162` — digital_broker_winners_curse (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy unguarded algorithmic instant-bid pricing on spot or mini-bid truckload lanes without adverse-selection filters and hard margin floors.
- **WHEN:** Operating a digital freight brokerage where shippers query instant-quote APIs alongside incumbent brokers on mixed-difficulty lanes.
- **WHY:** Automated pricing suffers a two-sided winner's curse: shippers disproportionately route difficult, underpriced, or undesirable lanes to instant-quote APIs, and the algorithm wins tenders specifically when its rate error underestimates true carrier procurement cost—scaling negative gross-margin loads proportionally with volume.
- **PROOF:** Convoy reached 100% automated brokering in Atlanta, Dallas, and Los Angeles by December 2019, yet systematic underpricing in automated auctions compounded per-load losses into roughly $10M/month cash burn prior to its October 2023 shutdown. ([source](https://ideaproof.io/failure/convoy))

### `OPS-168` — cold_storage_occupancy_divergence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on high economic occupancy metrics alone to assume cold-storage warehouse net operating margins are insulated from inventory slowdowns.
- **WHEN:** Underwriting or managing temperature-controlled 3PL warehouses backed by minimum space or fixed-commitment customer contracts.
- **WHY:** Fixed space guarantees protect Rent/Storage revenue (economic occupancy) but not variable Warehouse Services revenue (handling, blast-freezing, case-picking); when physical occupancy and inventory turns fall, high-margin handling fees evaporate while fixed sub-zero refrigeration power bills keep running across empty cubic feet.
- **PROOF:** Americold Realty Trust's Form 10-K filings show economic occupancy exceeding physical occupancy by ~10.5–11 percentage points—77.4% vs. 66.9% in FY2024 and 74.6% vs. 63.6% in FY2025—while annual power cost stayed rigid at $147.45M (FY2024) and $144.35M (FY2025). ([source](https://ir.americold.com/press-releases/news-details/2026/Americold-Announces-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx))

### `OPS-176` — consignment_distributor_insolvency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER concentrate your entire print catalog on consignment with a single book distributor without auditing its secured lender priority and warehouse exit terms
- **WHEN:** When relying on a third-party book distributor or wholesaler to warehouse physical stock and collect retail receivables
- **WHY:** In distributor insolvency, secured credit facilities sweep cash proceeds first while publisher receivables become general unsecured claims recovering pennies on the dollar, and consignment stock gets stranded or shifted to third-party warehouses under costly retrieval or pulping deadlines.
- **PROOF:** Baker & Taylor's 2025 NJ Chapter 11 left ~$120M in unsecured liabilities (~$68M owed to publishers including >$23.3M to PRH, ~$16.5M to Simon & Schuster, ~$15.5M to HarperCollins) after paying secured lender CIT Northbridge Credit LLC; Small Press Distribution's March 2024 collapse stranded ~300,000 books across 300-400 presses (~16% claim recovery). ([source](https://www.wordsandmoney.com/bankruptcy-filing-offers-more-details-into-baker-taylors-stunning-collapse/))

### `OPS-177` — customs_mpf_fee_cliffs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model cross-border customs clearance at flat $2.62–$2.69 informal entry rates if shipments risk formal entry conversion
- **WHEN:** Consolidating cross-border shipments above $2,500 or clearing low-AOV parcels routed out of de minimis into formal CBP entry
- **WHY:** Once a shipment requires formal entry instead of informal clearance ($2.62–$2.69), the CBP Merchandise Processing Fee (MPF) hits a minimum floor of $32.71 (FY2025) to $33.58 (FY2026) per entry before customs brokerage charges—a >12x baseline fee jump that renders low-AOV parcel entries unit-negative.
- **PROOF:** CBP Merchandise Processing Fee (MPF) schedule: FY2025 formal entry minimum floor of $32.71 (FY2026 $33.58) for commercial shipments over $2,500 versus $2.62–$2.69 informal entry flat fees. ([source](https://www.egetrans.com/en/news/merchandise-processing-fee-increases-effective-october-1,-2025-204))

### `OPS-179` — eapa_retroactive_liquidation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume completed consumer deliveries or past customs releases close the books against retroactive AD/CVD assessments
- **WHEN:** Sourcing goods transshipped through third countries such as Vietnam, Mexico, or the Dominican Republic to bypass China-origin duties
- **WHY:** Under the Enforce and Protect Act (EAPA, 19 U.S.C. § 1517), competitors or domestic industries can file evasion allegations prompting CBP interim measures that suspend liquidation on past unliquidated entries. Because liquidation can remain open or extended, CBP reaches back years after retail sale to assess multi-million-dollar retroactive AD/CVD bills.
- **PROOF:** Enforce and Protect Act (EAPA / 19 U.S.C. § 1517) interim measures suspending liquidation on unliquidated entries and third-country transshipment probes (Vietnam, Mexico, Dominican Republic). ([source](https://www.hugheshubbard.com/news-insights/insights/cbp-interim-regulations-for-adcvd-evasion-claims))

### `OPS-180` — customs_bond_collateral_squeeze (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a standard continuous customs bond as a liability cap during an AD/CVD or country-of-origin dispute
- **WHEN:** Scaling import volumes on SKUs adjacent to AD/CVD orders while backed only by a baseline continuous import bond
- **WHY:** When CBP suspects AD/CVD evasion or imposes EAPA interim measures, it deems continuous bonds insufficient and can immediately demand Single Transaction Bonds (STBs) or cash deposits equal to full AD/CVD margins before any final ruling—instantly exhausting operating capital and causing insolvency.
- **PROOF:** CBP EAPA interim measures authority imposing Single Transaction Bonds (STBs) and cash deposits matching punitive AD/CVD rates (50% to >1,000%) prior to final ruling. ([source](https://greatlakescustomslaw.com/antidumping-transshipment-eapa-evasion/))

### `OPS-196` — cleanroom_contamination_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT estimate semiconductor fab recovery time from burned floor-area percentages when wet-process tools share cleanroom HVAC and ultrapure water.
- **WHEN:** Evaluating vendor business-continuity recovery timelines immediately after a localized industrial or fab fire
- **WHY:** Smoke, corrosive fumes, and firefighting damage to shared ultrapure water and cleanroom HVAC contaminate intact tools and work-in-process wafers across the entire building, turning a 5% physical burn into a multi-month facility shutdown.
- **PROOF:** March 19, 2021 Renesas Naka N3 Building (300mm line) Fire (Renesas official update, March 22, 2021): fire from overcurrent plating equipment burned only ~600 m² (~5% of the 12,000 m² cleanroom) and 11 machines (~2% of tools), yet pure-water and AC damage halted N3 at ~¥17B/month loss. ([source](https://www.renesas.com/en/about/press-room/notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-summary-updates))

### `OPS-203` — warehouse_collateral (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat blank-endorsed port or third-party warehouse receipts as negotiable documents of title in English-law commodity repo agreements
- **WHEN:** When a commodity repo lender accelerates a forward-sale notice to demand cash repayment for stored metal held in a third-party warehouse without direct warehousekeeper attornment
- **WHY:** Under Section 29(4) of the UK Sale of Goods Act 1979, goods in third-party custody cannot be legally delivered by blank-endorsing a non-title warehouse receipt without attornment; the lender's failure to deliver good title gives the borrower a complete circuity-of-action defense against paying the repurchase price.
- **PROOF:** In Mercuria Energy Trading Pte Ltd v Citibank NA [2015] EWHC 1481 (Comm) (22 May 2015), arising from Decheng Mining's 2014 Qingdao port multiple-pledged metal fraud, Mr Justice Phillips rejected Citibank's ~$271M counterclaim because under English law warehouse receipts (unlike LME Warrants) are not documents of title, so blank-endorsed receipts tendered on July 22, 2014 without warehousekeeper attornment failed Sale of Goods Act 1979 s.29(4) delivery. ([source](https://www.legal500.com/intelligence/united-kingdom/corporate-commercial-law/mercuria-v-citi-%E2%80%93-high-court-rules-on-qingdao-warehouse-financing-case))

### `OPS-184` — hazmat_emergency_response (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit emergency responders or local personnel to shut down the sole running locomotive on a parked train without verifying air-independent mechanical securement
- **WHEN:** Executing fire or mechanical emergency shutdowns on unattended hazmat freight trains parked on or above grades
- **WHY:** Killing the sole running prime mover to extinguish an engine fire simultaneously terminates the consist's compressed-air source; without verified handbrake-only securement or derails/chocks, responders inadvertently initiate a delayed runaway of hazmat tank cars
- **PROOF:** TSB Report R13D0054 documented that when an engine fire broke out on the sole running lead locomotive at Nantes, emergency responders and local personnel shut down the engine to extinguish it, cutting air supply and triggering the air-brake bleed-off runaway into Lac-Mégantic. ([source](https://www.tsb.gc.ca/eng/medias-media/fiches-facts/r13d0054/r13d0054-20140819a.html))

### `OPS-207` — customs_classification (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on the free-text cargo description on a Bill of Lading without cross-checking its 8-digit Harmonized System (HS) code against contract purity specifications
- **WHEN:** When a Bill of Lading states "LME Grade Nickel" or primary cathode in narrative text while declaring a customs HS tariff code for downstream alloys or fabricated articles
- **WHY:** Trade-finance desks and banks routinely check only the narrative commodity line while ignoring customs tariff digits, allowing shippers to clear low-value stainless steel or scrap through load-port customs under alloy HS codes while borrowing against "Nickel" BLs.
- **PROOF:** In [2026] EWHC 159 (Comm) ([138]–[139]), UIL's Bills of Lading described LME Grade Nickel on their face while systematically listing HS Code 75089090 ("other articles of nickel and nickel alloy" rather than refined nickel), a mismatch unchallenged by both Trafigura's buy-back operations team and Citibank's $850M repo financing facility. ([source](https://www.judiciary.uk/judgments/trafigura-v-gupta-and-others/))

### `OPS-185` — airline_irregular_operations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER run aircraft and passenger re-routing optimizers sequentially ahead of crew-legality optimizers without joint feasibility constraints
- **WHEN:** During airline irregular operations (IROPS) recovery when cancellations displace crews across a point-to-point network
- **WHY:** An aircraft-first optimizer constructs flight schedules that ignore FAA crew duty/rest limits and crew physical locations, producing locally valid aircraft plans that fail crew pairing downstream and trigger secondary cancellation waves that invalidate prior crew solutions.
- **PROOF:** SWAPA's Jan 6, 2023 postmortem of Southwest's Dec 2022 meltdown documents Dispatch's Baker optimizer ignoring crew rules and feeding infeasible plans into SkySolver (which also decoupled pilot and flight-attendant runs), forcing >50% daily schedule cuts Dec 26-29. ([source](https://www.swapa.org/news/2023/swapa-provides-in-depth-look-at-winter-meltdown/))

### `OPS-188` — operational_state_synchronization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT maintain asynchronous read replicas between crew-scheduling state and airport gate or dispatch execution systems
- **WHEN:** Reassigning pilots and flight attendants across multi-leg aircraft turns during high-velocity schedule perturbations
- **WHY:** Even hours after scheduling updates crew assignments, stale gate manifests cause ops agents and captains to hold departures for manual verification, burning finite crew duty clocks and triggering cascade illegalities on already-paired flights.
- **PROOF:** SWAPA (Jan 6, 2023, Key Point #8) documented OpsSuite gate crew manifests diverging from CWA/CSS flight-attendant revisions made hours earlier during Dec 2022, causing reconciliation delays, legality expirations, and scheduling phone overload. ([source](https://www.swapa.org/news/2023/swapa-provides-in-depth-look-at-winter-meltdown/))

### `OPS-189` — network_recovery_heuristics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER purge flights via a greedy "cancel anything un-crewed" rule without modeling downstream aircraft flows and deadhead promotion
- **WHEN:** Thinning an airline schedule to reset a disrupted point-to-point network after widespread crew displacement
- **WHY:** Canceling an un-crewed leg severs the through-routing of already-assigned crews and aircraft on downstream legs, stranding intact crews who then need deadhead repositioning—while rigid deadhead-promotion blocks force empty ferry flights to rebalance the network.
- **PROOF:** SWAPA (Jan 6, 2023, Key Points #9-#10) showed Southwest's un-crewed purge misconnected intact crews and failed to promote deadheaders to operating legs, requiring >500 empty ferry flights and contributing to nearly 17,000 canceled flights and a $140M DOT penalty (Prospect, Dec 18, 2023). ([source](https://prospect.org/2023/12/18/2023-12-18-140-million-fine-southwest-cancellations/))

### `OPS-006` — aviation_aerodynamics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT fly an uncoordinated turn or maintain straight-flight stall/best-glide speeds when executing an engine-out turnback.
- **WHEN:** During a steep (~45° bank) gliding turnback following engine failure in a single-engine aircraft.
- **WHY:** Banking increases aerodynamic load factor, raising both stall speed and optimal angle-of-attack glide speed by ~19% at 45° bank while increasing sink rate by ~41% over a straight glide; holding straight-flight speeds or flying uncoordinated induces excessive drag, rapid altitude loss, or an accelerated stall near the ground.
- **PROOF:** Aerodynamic turnback derivation: 'Calculating best glide rate turn leads to bank angle should be around 45°, speed should be about 19% higher to maintain best glide angle of attack and about 41% higher rate of descent than in straight glide... stall speed (which is also 19% higher than in straight flight)... coordinated turn; uncoordinated turn is always worse.' ([source](https://aviation.stackexchange.com/a/857))

### `OPS-003` — aviation_accidents (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abandon deep-ocean blackbox recovery searches solely on the assumption that multi-year saltwater immersion has rusted away the recorder data.
- **WHEN:** Deep-sea aircraft crash investigations (around 5 km depth) years after impact, such as AF447 or MH370.
- **WHY:** Applying shallow-water corrosion intuition to abyssal depths ignores oxygen depletion and near-freezing water temperatures that starve electrochemical oxidation, allowing solid-state recorder modules to survive intact for years.
- **PROOF:** Air France 447 flight recorders yielded complete accident data after spending two years on the ocean floor; at ~5 km depth, sharply lower temperatures and depleted dissolved oxygen suppress oxidative rusting, leaving only slow anaerobic bacterial sulfide corrosion. ([source](https://aviation.stackexchange.com/a/65774))

### `OPS-011` — aviation_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on unsupported 5-DoF arm-position deflection for primary flight controls inside high-G fighter cockpits.
- **WHEN:** High-G combat maneuvering (up to 9G) and severe cockpit turbulence where control precision must be maintained under heavy load factors.
- **WHY:** Human muscle-tone proprioception across a 5-DoF arm has poor unassisted positional accuracy, and under 9G loads or turbulence an unstabilized arm moving a position-deflecting stick is physically grabbed by G-forces, injecting involuntary control deflections.
- **PROOF:** F-16 pilots sustain up to 9G maneuvers using an inclined seat, two adjustable forearm rests, and a force-sensing side-stick because the 5-DoF arm accumulates serial proprioceptive position errors whereas finger skin force sensors provide precise feedback without arm movement. ([source](https://aviation.stackexchange.com/a/68280))

### `OPS-017` — aviation_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equip commercial airliners with break-apart explosive separation systems and whole-section recovery parachutes.
- **WHEN:** Commercial transport aircraft structural design and low-altitude takeoff/approach/landing phases below 1,000 feet AGL.
- **WHY:** Massive parachute weight and volume crush payload capacity and demand crane-equipped hangar maintenance, fuselage-lining explosives create unacceptable hazards, and large canopies need long deployment altitudes/times that only exist in cruise—the flight phase with the lowest accident rate.
- **PROOF:** Space Shuttle booster chutes weigh 990 kg each (3 required) plus a 550 kg drogue chute and pilot chute, require a crane and empty hangar for repacking, necessitate lining the airliner with explosives for orderly breakup, and remain useless below 1,000 ft AGL where most accidents occur. ([source](https://aviation.stackexchange.com/a/9245))

### `OPS-019` — aviation_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume passengers or crew can depressurize a commercial airliner and open cabin doors for an in-flight parachute bailout.
- **WHEN:** Pressurized commercial transport aircraft operating at high airspeed or above 12,000 feet altitude during an in-flight emergency.
- **WHY:** Dynamic airflow pressure physically pins forward-swinging doors shut even without cabin pressure, blowing doors off with explosives prevents orderly exits, and depressurizing above 12,000 ft incapacitates unmasked passengers before exit—while any aircraft controllable down below 12,000 ft does not need parachutes.
- **PROOF:** Pressurized airliner plug doors lock shut under differential pressure, forward-swinging doors cannot be pushed open against airflow at 5x thunderstorm wind speeds even after depressurization, and depressurizing above 12,000 ft causes rapid passenger unconsciousness from hypoxia. ([source](https://aviation.stackexchange.com/a/2223))

### `OPS-020` — aviation_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue emergency parachutes—especially steerable ram-air canopies—to untrained commercial passengers for bailouts from unstable or crippled airliners.
- **WHEN:** High-speed or spinning/unstable multi-engine transport emergencies involving untrained civilian passengers wearing street clothes.
- **WHY:** Aerodynamic shear and centrifugal spin forces throw exiting passengers into the tail or wing surfaces, exposed skin and street clothing fail in sub-zero high-speed air, and lack of canopy-flight training turns landing flare/steering of ram-air parachutes into high-impact ground injuries.
- **PROOF:** Exiting a spinning airliner without specialized jump doors and handles hurls jumpers away from the axis of rotation into airframe structures; high-speed slipstream shreds street clothes in freezing air; and untrained jumpers injure themselves landing modern steerable ram-air canopies. ([source](https://aviation.stackexchange.com/a/2223))

### `OPS-025` — aviation_training_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on written manual guidance for rare catastrophic emergencies (such as water ditching) while omitting practical scenarios from simulator training.
- **WHEN:** When designing pilot training curricula and standard operating procedures for low-probability, time-compressed emergencies where full checklists cannot be completed before impact.
- **WHY:** Unrehearsed manual prose provides no practiced motor memory or pre-calibrated triage shortcuts under extreme time compression, forcing crews to improvise trade-offs mid-crisis when sequential checklists cannot be finished in the available altitude.
- **PROOF:** NTSB US1549 findings: 'Since the incident occurred at such a low altitude right after takeoff, they didn't have time to complete all of the steps... The report also discusses in section 1.17.3.2 the ditching training the pilots received. There was guidance in the manual, but no specific scenarios included in their simulator training.' ([source](https://aviation.stackexchange.com/a/2707))

### `OPS-026` — frozen_cold_chain_pathogen_persistence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on "Keep Frozen / Perishable" cold-chain storage of assembled sandwiches to mitigate Listeria monocytogenes contamination from outsourced bakery components.
- **WHEN:** Manufacturing and distributing individually wrapped frozen breakfast sandwiches in multi-unit wholesale cases for retail or cafe chains.
- **WHY:** Freezing halts bacterial proliferation during storage and transit but does not kill Listeria monocytogenes; viable pathogens survive frozen distribution and pose an acute Class I listeriosis risk if thawed or unevenly warmed at the point of service.
- **PROOF:** FDA Food Recall H-0247-2027 (Class I): SK Food Group recalled 24-count cases of "Keep Frozen / Perishable" Aroma Joe's Sausage Egg and Cheddar Cheese on Buttermilk Biscuit (Item #7093747, UPC 1024683900379) after the supplier recalled the biscuits for potential Listeria monocytogenes contamination. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0247-2027))

### `OPS-048` — charter_anchorage_demurrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit a specific loading anchorage in a voyage charter-party if you expect to withhold demurrage when the master shifts offshore.
- **WHEN:** When a chartered vessel loads cargo at an open harbor or roadstead without a designated anchorage specified in the charter-party.
- **WHY:** Absent an agreed anchorage clause or proof of intent to delay or unfitness, the master enjoys a legal presumption that he best knows where to anchor for vessel safety, so moving a quarter-mile farther from shore and slowing loading still entitles the shipowner to full demurrage.
- **PROOF:** Three Hundred & Ninety-Three Tons of Guano (S.D.N.Y. 1873): master shifted guano-loading vessel a quarter-mile offshore at Surrano Cay for safety; court awarded four days' disputed demurrage to shipowners. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-050` — express_discharge_lighterage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign an exception-free bill of lading requiring immediate continuous receipt or lighterage if port lighters face sovereign disruption.
- **WHEN:** When a bill of lading includes an unqualified express covenant to receive cargo immediately upon readiness or discharge into lighters at consignee's risk and expense.
- **WHY:** Unlike an implied obligation to receive within a reasonable time, an unconditional express covenant eliminates force-majeure defenses for port-wide lighter shortages—even when caused by acts of a foreign government—leaving the contracting party strictly liable for discharge detention.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Clause VI required immediate continuous receipt or lightering at Takao and Keelung; lack of lighters caused by Japanese government acts did not excuse an 18-day delay. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-052` — unliquidated_demurrage_valuation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compute unliquidated detention damages by prorating net voyage profit across normal voyage days when no demurrage rate is fixed.
- **WHEN:** When a bill of lading or charter-party omits a stipulated daily demurrage rate and the carrier or charterer seeks damages in the nature of demurrage for delay.
- **WHY:** Dividing net voyage profit by planned no-delay voyage days and multiplying by delay days undercompensates the vessel operator because it excludes ongoing fixed and operating expenses necessarily incurred while the vessel sits idle during detention.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Second Circuit rejected the District Court's $588.96 award based on prorated net voyage profit over 18 delay days because it allowed nothing for vessel expenses. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-053` — lay_days_estoppel (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tender partial cargo and accept bills of lading before all ship hatches are ready if you intend to contest early lay-day commencement.
- **WHEN:** When a voyage charter grants fixed working lay days for loading and the vessel is not yet prepared to receive cargo at every hatch.
- **WHY:** Furnishing partial cargo and demanding and receiving bills of lading on an earlier date for the charterer's own commercial advantage estops the charterer from later claiming that loading lay days did not start until the vessel was fully ready at all hatches.
- **PROOF:** The Cyprus (C.C.E.D. La. 1884): freighters delivered cargo and took bills of lading on December 7 before the ship was ready at all hatches on December 11, estopping them from denying lay days commenced on December 7. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-055` — demurrage_indemnity_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a shipper's indemnity claim against a buyer for buyer-caused unloading demurrage as an exclusive admiralty maritime action.
- **WHEN:** When a seller/shipper sued or charged for unloading demurrage under its affreightment contract seeks reimbursement from the cargo buyer.
- **WHY:** While the shipowner's underlying claim for vessel detention is maritime, the shipper's indemnification claim against the buyer arises from the non-maritime procurement or sales contract, defeating an exclusive-admiralty-jurisdiction defense or filing strategy.
- **PROOF:** Woodcraft Works, Ltd. v. United States (Ct. Cl. 1957): Court of Claims rejected the Government's exclusive admiralty jurisdiction defense, distinguishing a vessel owner's maritime action from a shipper's non-maritime indemnity suit against the buyer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-058` — carrier_lien_transshipment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER surrender cargo custody to an intermediate forwarder at a leg terminus without collecting earned freight or expressly transferring your carrier lien.
- **WHEN:** When a shipment uses split bills of lading ending your carriage obligation at an intermediate port where consignor advances are deducted from earned freight.
- **WHY:** Delivering the goods at the intermediate port either transfers your lien to the forwarder or surrenders the property relieved of all lien, barring any legal presumption that you consented to collect freight from the downstream consignee or connecting railroad.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): carrier delivered goods to a Buffalo forwarder under a local bill directing $412.52 consignor-advance retention from $616 freight, surrendering its lien unless transferred. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-059` — intermediate_consignee_freight (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept delivery as an intermediate forwarder under a local bill of lading unless you are prepared to pay the carrier's earned leg freight immediately.
- **WHEN:** When a local bill consigns goods to you at a transfer port with consignor advances to be retained out of earned freight alongside a "care of" through bill.
- **WHY:** Even though the companion through bill puts the carrier on notice that you do not own the cargo and receive it solely to forward onward, the advance-retention structure proves payment was due at the transfer port and binds you to pay earned freight upon acceptance.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): Buffalo forwarder acting only to forward goods to Fox in Chicago was held bound to pay the carrier's earned leg freight upon accepting the shipment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-060` — intermediate_consignee_demurrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pursue or underwrite demurrage damages against an intermediate forwarding consignee who holds no ownership or property interest in the cargo.
- **WHEN:** When unreasonable vessel or freight detention occurs at a transshipment point while cargo is consigned "in care of" an intermediate forwarder.
- **WHY:** Under maritime and carriage law, an intermediate consignee cannot be held liable for damages in the nature of demurrage—even for unreasonable detention—unless they own or possess a beneficial interest in the property.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): New York Supreme Court reversed the referee's judgment, holding the Buffalo intermediate consignee not liable for demurrage despite alleged unreasonable detention because it lacked property ownership. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-061` — final_consignee_demurrage_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a final-destination consignee is shielded from demurrage liability merely because they lack ownership or title to the delivered cargo.
- **WHEN:** When receiving cargo as the named consignee at the place of final delivery under a carriage contract or bill of lading.
- **WHY:** Unlike an intermediate forwarding consignee, the consignee at the place of final delivery may be held legally liable for detention and demurrage damages even when they hold no ownership or financial interest in the underlying goods.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): Mullin, P.J. explicitly contrasted intermediate forwarders with final-destination receivers, noting the consignee at final delivery may be liable for demurrage although not interested in the property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-063` — government_deadfreight_proof_burden (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bring a deadfreight or full-tonnage claim under an "as might be offered, more or less" government haulage contract on a sparse factual record.
- **WHEN:** When seeking payment for the full stated estimate (e.g., 66,000 pounds, more or less) after a government agent tenders a substantially smaller cargo weight.
- **WHY:** Courts struggle to reconstruct field tender refusals from an under-documented record and will dispose to dismiss the petition for want of proof unless senior agency officials with direct transaction knowledge affirmatively recognize equities in the claim.
- **PROOF:** Power v. United States (Ct. Cl. 1883): Court of Claims stated it would have dismissed the claimant's 66,000-lb payment claim for want of proof in the "small record" had the Board of Indian Commissioners and Secretary of the Interior not opined there were equities. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-064` — admiralty_cross_libel_pleading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER plead freight-overpayment restitution or unliquidated voyage damages solely as a defensive response in an Admiralty freight suit.
- **WHEN:** When a vessel owner sues a charterer or shipper in Admiralty for additional freight moneys and the respondent seeks net affirmative recovery.
- **WHY:** In Admiralty practice, affirmative counterclaims raised only in response to the owner's libel are restricted to an offset against the libelant's claim; obtaining affirmative recovery for freight overpayments or unliquidated damages requires filing a separate cross-libel.
- **PROOF:** Alcoa S. S. Co. v. Elmhurst Contracting Co. (E.D.N.Y. 1945): respondent had to file a cross-libel to recover freight overpayment and unliquidated damages after proctors learned such affirmative claims are available in Admiralty only as an offset. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-065` — voyage_charter_transit_surcharge (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat port laytime limits and lump-sum freight as capping total charter liability when a Clause 12 sea-passage threshold prices excess voyage days.
- **WHEN:** When a lump-sum voyage charter separates port loading/discharge laytime (e.g., 8 running days) from a fixed sea-transit baseline (12 running days).
- **WHY:** Any port-to-port passage time consumed beyond the stated running-day trigger (13 days) imposes an automatic daily freight surcharge ($875/day pro rata) on the charterer unless the delay is caused by enumerated vessel-side off-hire events like crew/stores deficiency, hull or machinery breakdown, fire, or grounding.
- **PROOF:** Alcoa S. S. Co. v. Elmhurst Contracting Co. (E.D.N.Y. 1945): S.S. MARPESIA voyage charter paired 8-day port laytime with Clause 12 charging Charterer $875/day above 13 running days from readiness to sail until discharge-port arrival. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-066` — utility_peak_diversion_supply_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER backstop non-interruptible "firm" utility demand solely with peak-season gas diversion rights tied to an industrial cogenerator's pipeline flow.
- **WHEN:** When a regulated gas utility prohibited from interrupting residential/firm customers relies on winter peak diversion from a customer-owned transport contract.
- **WHY:** Because the cogenerator's gas flow depends on its downstream electricity sales, expiration of its power-purchase contract causes generation to cease and pipeline throughput to collapse—leaving no physical gas stream available to divert when winter peak demand arrives.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div. 2000): after Power City's electricity contract with Niagara Mohawk ended in June 1998, its Massena plant halted generation and pipeline gas flow dropped sharply ahead of the utility's Dec 1998 diversion notice. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-067` — cogeneration_diversion_contract_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grant a pipeline utility peak-winter gas diversion rights for an annual reservation credit without an explicit plant-shutdown or offtake-termination out.
- **WHEN:** When an electric cogeneration facility enters a multi-year gas transport agreement obligating it to supply Dec–Mar diversion gas for a $375,000/yr credit.
- **WHY:** Losing your downstream power customer and shutting down electricity generation reduces pipeline gas flow but does not automatically extinguish your diversion commitment or entitle you to summary judgment dismissing the utility's breach complaint when peak curtailment hits.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div. 2000): New York trial court denied Power City Partners' summary judgment motion to dismiss St. Lawrence Gas's complaint after Dec 1998 peak diversion notice was unmet following June 1998 plant shutdown. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-094` — package_manager_sandboxing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run `npm`, `pip`, or daily developer CLI tools directly on an unsandboxed host filesystem with unrestricted internet access when they only need the current working directory.
- **WHEN:** When installing packages or executing everyday build/package-manager commands (`npm`, `pip`, etc.) inside a project repo.
- **WHY:** Unsandboxed package installs grant arbitrary post-install scripts read/write access to home-directory secrets and outbound network exfiltration; wrapping commands in `bubblewrap` scoped to the current directory without internet access cuts off lateral host compromise.
- **PROOF:** HN Veteran johntash in the Bitwarden CLI Checkmarx supply chain compromise thread, recommending wrapping `npm`/`pip` and daily commands in `bubblewrap` confined to the working directory and offline. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-128` — fmcsa_dot_authority_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a dump truck assuming a USDOT number alone grants for-hire interstate authority or exempts intrastate-only haulers from state DOT rules.
- **WHEN:** When registering a new dump truck with FMCSA and state transportation agencies before hauling for hire or crossing state lines.
- **WHY:** A USDOT number only tracks safety while an MC operating authority is required for interstate for-hire hauling, and 37 states enforce separate intrastate USDOT rules; missing registration or lacking 50-ft readable contrasting side markings causes immediate out-of-service orders and safety-record hits that spike insurance to $20,000–$30,000/year.
- **PROOF:** Logrock ('Starting Your Dump Truck business NOW', Step 3) details FMCSA USDOT vs. MC authority traps, 37-state intrastate rules, and 50-ft cab marking enforcement. ([source](https://www.youtube.com/watch?v=1apCrtd-bmQ))

### `OPS-151` — instant_sla_batching_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER promise sub-20-minute delivery SLAs without order-holding windows that permit multi-order route batching.
- **WHEN:** When operating urban last-mile grocery or convenience delivery under a strict 10-to-15-minute fulfillment SLA.
- **WHY:** Traditional delivery economics achieve profitability by pooling multiple neighborhood orders onto one courier route, amortizing drop costs across baskets. A 15-minute SLA forces single-order dispatch the instant picking finishes, destroying route density and pinning one full courier trip against one thin basket so marginal orders scale losses linearly.
- **PROOF:** Quick-commerce postmortems (veloq.com, ibericmalls.com) show 15-minute SLAs forced single-order fulfillment on $25–$35 AOV baskets, causing operators like Gorillas to lose €5–€8 per order at peak scale before retreating or pivoting to 1-hour scheduled windows. ([source](https://veloq.com/resources/articles/delivery-windows-15-minute-slots))

### `OPS-152` — courier_modal_aov_ceiling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model weekly supermarket basket AOVs (€70–€100+) on a two-wheel e-bike or scooter backpack fleet.
- **WHEN:** When projecting unit economics for micro-fulfillment grocery using urban e-bike or scooter backpack couriers.
- **WHY:** Backpack weight and cubic-volume limits physically prevent shoppers from ordering heavy bulk staples (water cases, paper goods, large pet food), skewing baskets toward small top-up impulse items (€25–€30 AOV). Because picking and courier travel times remain largely fixed per trip, €5–€6 of gross profit cannot cover €10–€13 in fulfillment labor.
- **PROOF:** Gorillas and Getir unit-economic autopsies documented e-bike backpack volume/weight caps limiting AOV to ~€25–€30 (vs. €70–€100+ for Ocado or Instacart), yielding €5–€6 gross profit against -€4 to -€5 picker labor and -€6 to -€8 courier labor per order. ([source](https://ideaproof.io/failure/gorillas))

### `OPS-153` — w2_courier_utilization_variance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER staff an on-demand dark store with fixed-shift W-2 couriers sized to protect peak-hour delivery SLAs.
- **WHEN:** When operating direct-employed courier fleets in hyper-local delivery zones with sharp evening and weekend demand spikes.
- **WHY:** Grocery demand concentrates fiercely in narrow evening windows (5–8 PM) and rainy/weekend peaks while collapsing mid-day. Staffing hourly W-2 couriers and pickers to protect peak SLAs forces operators to pay full fixed payroll, social security, and benefits during 10–20% off-peak utilization troughs without multi-vertical demand smoothing.
- **PROOF:** Postmortems of W-2 quick-commerce fleets (Gorillas, Getir, veloq.com) show off-peak utilization dropping to 10–20% during mid-day windows (10 AM–2 PM) while Friday/Saturday evening surges still caused SLA breaches, driving -€6 to -€8 delivery cost per order. ([source](https://medium.com/@kjlabuz/misery-loves-company-getir-acquires-gorillas-8f99371feebb))

### `OPS-154` — retail_media_margin_masking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite standalone grocery delivery unit economics using consolidated GAAP gross margins inflated by CPG ad revenue.
- **WHEN:** When benchmarking an online grocery delivery business before achieving the traffic scale required for high-margin retail media monetization.
- **WHY:** Consolidated 72–76% gross margins on mature grocery platforms do not come from picking and delivering groceries; they depend on high-margin CPG sponsored-listing and enterprise SaaS revenue accounting for ~28–30% of total revenue. Emerging operators without brand-ad scale are exposed to raw logistics margins where fulfillment consumes transaction fees.
- **PROOF:** Maplebear (Instacart) SEC filings and financial analyses show GAAP gross margins of 72–76% are structurally supported by Advertising & Other Revenue (~28–30% of total revenue, exceeding $1B annually), whereas pure-play fulfillment models lacking ad scale collapsed. ([source](https://bullfincher.io/companies/instacart-maplebear/revenue-by-segment))

### `OPS-156` — municipal_courier_wage_floor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume independent-contractor courier status permanently shields unit economics from municipal hourly wage floors or checkout UI bans.
- **WHEN:** When operating third-party restaurant or grocery delivery networks in dense urban jurisdictions with active labor regulators.
- **WHY:** Municipalities can impose statutory active-time wage floors that legally exclude tips from counting toward the minimum, extend mandates from restaurant apps to grocery platforms, and ban checkout UI shifts that suppress tipping. Audits of canceled-trip pay and automated deactivations trigger massive back-pay penalties while pass-through surcharges erode consumer order volume.
- **PROOF:** NYC DCWP enforced a $22.13/hr (before tips) minimum pay standard expanded to grocery delivery platforms like Instacart, outlawed UI tip-diversion designs, and levied a $131.5M compliance settlement on DoorDash alongside penalties on Uber Eats, HungryPanda, and Fantuan. ([source](https://www.nyc.gov/site/dca/news/009-26/major-victory-nyc-delivery-workers-landmark-protections-take-effect-today))

### `OPS-158` — cold_chain_dim_un1845_surcharge (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price cold-chain parcel shipping using scale weight or omit Class 9 UN1845 dry-ice venting and per-box surcharges from unit margin models
- **WHEN:** Shipping perishable meal kits or frozen prepared meals via residential UPS or FedEx parcel networks
- **WHY:** Insulated liners and refrigerants inflate box dimensions so the 139 DIM divisor bills trapped air rather than food weight, while flat per-box dry-ice hazmat fees, residential surcharges, and fuel add-ons compound to devour gross margin on $50-$80 boxes, and airtight dry-ice sealing causes container rupture or hazmat rejection.
- **PROOF:** UPS and FedEx bill max(actual weight, L*W*H / 139), impose UN1845 Class 9 dry-ice net-kg marking and non-airtight venting rules, and FedEx increased its U.S. Package Dry Ice surcharge from $7.05 to $7.50 (2024) and $8.00 per package (2025) on top of Residential and Delivery Area Surcharges. ([source](https://www.fedex.com/content/dam/fedex/us-united-states/services/surcharge_and_fee_changes_2025.pdf))

### `OPS-161` — heavy_consumable_parcel_freight_drag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a pure-play DTC subscription model around heavy liquids or low-margin household consumables without a wholesale pallet channel
- **WHEN:** Fulfilling dense, low-AOV liquid or bulky consumable replenishment orders via single-box residential parcel shipping
- **WHY:** Shipping water-heavy liquids or bulky goods in individual residential cartons incurs steep weight and residential surcharges relative to AOV, making standalone DTC contribution margins unsustainable once digital acquisition ads slow and forcing a lower-gross-margin shift to wholesale retail pallets.
- **PROOF:** Form 10-K filings for Grove Collaborative (household liquids) and BARK (BarkBox pet goods) highlight individual-parcel fulfillment/freight as a major margin drag; Grove cut ad spend (contracting TTM DTC active customers to ~0.6-1.0M) and both pivoted into Target/Walmart wholesale retail to amortize freight via bulk pallets. ([source](https://www.sec.gov/Archives/edgar/data/1819574/000181957423000009/bark-20230331.htm))

### `OPS-163` — contract_spot_rate_inversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat multi-month enterprise shipper freight contracts as symmetric recurring revenue when procuring carrier capacity on the spot market.
- **WHEN:** Locking in fixed-rate 6-to-12-month enterprise shipper RFPs without locked back-to-back dedicated carrier capacity.
- **WHY:** Shipper freight contracts function as one-way options: when spot falls below contract, shippers divert volume to cheaper spot brokers; when spot spikes or tender rejections rise, shippers enforce the depressed contract rate, forcing the broker to buy spot trucks above collected revenue for a negative gross margin.
- **PROOF:** Convoy shifted from spot matching to enterprise contract freight and was crushed between rigid shipper commitments and spot carrier execution during the freight recession; C.H. Robinson's NAST adjusted gross margins compressed to ~14%–15% and RXO faced thin/negative EBITDA pressure at cycle turns. ([source](https://www.freightwaves.com/news/convoys-collapse-legacy-tied-to-ushering-tech-into-volatile-freight-markets))

### `OPS-165` — bmc84_bond_exhaustion_suspension (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat the statutory $75,000 BMC-84 bond as adequate counterparty credit protection or delay replenishing contested bond drawdowns past 7 days.
- **WHEN:** Operating or extending credit to an FMCSA-licensed property broker exposed to carrier non-payment claims or cargo-theft disputes.
- **WHY:** A $75,000 bond covers less than half of a single average stolen truckload and depletes on a first-come/pro-rata basis; once any claim drops available security below $75,000, FMCSA's 7-day replenishment guillotine immediately suspends the broker's legal authority to operate.
- **PROOF:** Under FMCSA's 49 U.S.C. § 13906 rulemaking, any BMC-84/BMC-85 drawdown below $75,000 not replenished within 7 calendar days triggers mandatory immediate suspension of broker operating authority (and restricts BMC-85 trusts to cash, FDIC irrevocable LOCs, or U.S. Treasuries), while average 2024 cargo thefts hit $202,364. ([source](https://www.fmcsa.dot.gov/registration/broker-and-freight-forwarder-financial-responsibility-rule-overview-and-compliance))

### `OPS-169` — cold_storage_power_seasonality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price cold-storage energy surcharges on flat annual averages without real-time peak-demand and seasonal ambient temperature pass-throughs.
- **WHEN:** Contracting multi-year temperature-controlled storage rates in regions with volatile grid tariffs and seasonal agricultural cycles.
- **WHY:** Physical pallet occupancy bottoms in late spring right as rising summer ambient temperatures drive peak compressor electricity draw and utility peak-demand charges, creating an inverse cost-to-utilization spike that lagged annual escalators fail to recover.
- **PROOF:** SEC filings for Americold and Lineage disclose that physical occupancy hits seasonal lows in May–June while power ($144.35M in FY2025 for Americold) spikes in summer and late fall, compressing warehouse NOI margins whenever competitive pressure or contract lag blocks full pass-through. ([source](https://content.edgar-online.com/ExternalLink/EDGAR/0001628280-24-008042.html?hash=2001824f1b22601e0ec6318b927037e37efa68252a67c23ab2a454489cffbb33&dest=firstamendmenttodec42018ar_htm))

### `OPS-170` — cold_storage_spoilage_refrigerant_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite older low-clear-height cold-storage warehouses on dry-industrial maintenance capex or standard general-liability spoilage limits.
- **WHEN:** Acquiring, leasing, or operating legacy temperature-controlled warehouses using regulated ammonia or HFC refrigeration systems.
- **WHY:** A single mechanical or grid outage can spoil entire sub-zero inventories far beyond insurance caps, while tightening EPA/OSHA refrigerant phase-outs and automated high-bay competition force punitive retrofit capex on buildings too shallow to modernize profitably.
- **PROOF:** Americold and Lineage SEC risk disclosures highlight that refrigeration breakdowns or power outages trigger massive product spoilage liabilities not fully covered by insurance, while legacy low-clear-height buildings face technical obsolescence and EPA/OSHA ammonia and HFC phase-out upgrade mandates. ([source](https://content.edgar-online.com/ExternalLink/EDGAR/0001628280-23-005236.html?hash=54dce989ce05850d64ffea79f60802386e126cb152bfb7ca8ba4b311720b033e&dest=exhibit41-descriptionofcap_htm))

### `OPS-174` — wholesaler_generic_deflation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model pharmaceutical wholesaler gross-profit growth on prescription unit volume during periods of GPO-driven generic price deflation.
- **WHEN:** Forecasting gross margin and distribution fee revenue for full-line pharmaceutical wholesalers.
- **WHY:** Because wholesale distribution spreads and percentage fees scale with invoice value, GPO consolidation pushing generic prices downward erodes absolute gross-profit dollars per bottle even as physical fulfillment costs and unit volumes climb.
- **PROOF:** Form 10-K Risk Factors and MD&A filings for McKesson, Cardinal Health, and Cencora disclose that generic drug price deflation compresses distribution revenue and gross profit margins even when physical unit volumes rise. ([source](https://investor.mckesson.com/news/financial-news/2021/Distributors-Announce-Proposed-Opioid-Settlement-Agreement/default.aspx))

### `OPS-178` — ad_cvd_section_321_exclusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter goods subject to Antidumping or Countervailing Duty (AD/CVD) orders under Section 321 or standard Type 01 entries
- **WHEN:** Dropshipping or importing sub-$800 hardware, metal components, textiles, or commodity goods without checking Commerce Department AD/CVD scope rulings
- **WHY:** Merchandise covered by AD/CVD orders is explicitly excluded from Section 321 de minimis relief regardless of parcel value and must be entered as Type 03. Entering AD/CVD-covered SKUs duty-free or as Type 01 triggers punitive duty assessments of 50% to over 1,000% plus civil enforcement penalties.
- **PROOF:** 19 U.S.C. § 1321 AD/CVD statutory exclusion; CBP Type 01 vs. Type 03 entry rules; AD/CVD duty margins ranging from 50% to over 1,000%. ([source](https://www.braumillerlaw.com/antidumping-countervailing-duties/))

### `OPS-181` — importer_reasonable_care_veil_piercing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on foreign suppliers' HTS codes or origin invoices—or disposable LLCs—to shield against CBP customs penalties
- **WHEN:** Acting as Importer of Record on dropshipped or wholesale cross-border SKUs classified using unverified factory paperwork
- **WHY:** Under 19 U.S.C. § 1592, the Importer of Record owes a non-delegable duty of reasonable care; trusting supplier origin or HTS claims without independent verification constitutes at least negligence, exposing the importer to penalties up to domestic value or duty multiples plus successor/officer liability if the entity dissolves.
- **PROOF:** 19 U.S.C. § 1592 non-delegable Importer of Record duty of reasonable care, negligence/gross-negligence/fraud penalties up to domestic merchandise value, and corporate veil-piercing / successor liability. ([source](https://www.torrestradelaw.com/posts/Import-Violations%3A-What-You-Need-to-Know-about-19-USC--1592/111))

### `OPS-186` — combinatorial_crew_scheduling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy an iterative local-repair crew solver whose per-run issue ceiling falls below peak simultaneous disruption volume
- **WHEN:** Designing or capacity-testing automated crew-reassignment engines for hub closures or winter-storm network shocks
- **WHY:** When simultaneous disruptions exceed the solver's batch ceiling inside a <24-hour window, schedulers must slice cancellations into sequential runs; each later wave destroys earlier pairings while crew duty clocks expire, collapsing optimization into unscalable manual pairing.
- **PROOF:** Per SWAPA (Jan 6, 2023), Southwest's SkySolver could only process 200-300 disruptions at a time; when Dec 22-25 short-notice winter storm cancellations exceeded that cap, later batches unraveled earlier pairings and forced manual phone routing. ([source](https://www.swapa.org/news/2023/swapa-provides-in-depth-look-at-winter-meltdown/))

### `OPS-187` — crew_rest_and_auxiliary_ops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an optimizer-computed crew reassignment is legally executable without real-time hotel and ground-rest booking capacity
- **WHEN:** Scheduling out-of-base crew layovers and short-notice reassignments near statutory FAA and union rest limits
- **WHY:** Statutory crew rest clocks cannot begin until lodging is secured; when manual hotel desks saturate under short-notice surges, crews lack rooms, forcing report-time resets that invalidate the optimizer's pairing graph and create more uncovered flights.
- **PROOF:** SWAPA's Jan 6, 2023 postmortem (Key Point #7) recorded that CHATNOC hotel-desk saturation during Dec 2022 left crews without rooms, forcing rest resets, ~1,000 pilot duty days >15 hours, and >350 non-domicile pairing terminations. ([source](https://www.swapa.org/news/2023/swapa-provides-in-depth-look-at-winter-meltdown/))

### `OPS-191` — aerospace_contract_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tie supplier payouts exclusively to final integrated system delivery when individual suppliers can cut local QA and engineering costs by delaying
- **WHEN:** Structuring multi-tier risk-sharing partnerships for complex, interdependent capital-goods development programs
- **WHY:** When Tier-1 partners self-fund upfront R&D and only collect upon prime delivery, controllable delay damages get socialized across all partners; locally, each firm maximizes profit by under-investing in engineers, testing, and training—making multi-year delays Nash-rational.
- **PROOF:** Yao Zhao's empirical-game-theoretic study ("Why 787 Slips Were Inevitable?", Rutgers, Dec 2013) proves Boeing's 787 risk-sharing partnerships turned controllable delays into a Prisoner's Dilemma, driving 4 of 7 major delays, a 40-month delivery slip (May 2008 to Sept 2011), and $11B+ Boeing cost overrun. ([source](http://zhao.rutgers.edu/787-paper-12-02-2013.pdf))

### `OPS-192` — tier_n_bottleneck_procurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow fragmented Tier-1 partners to procure shared specialized subcomponents independently without prime-level capacity and volume commitments
- **WHEN:** Launching a new hardware architecture (such as composite airframes) reliant on specialized Tier-2/3 parts across global suppliers
- **WHY:** Fragmented Tier-1 ordering masks aggregate demand from bottleneck Tier-2/3 suppliers and eliminates volume guarantees; when lead times stretch to 60 weeks and the prime squeezes unit price instead of securing capacity, shortages stall every parallel assembly line.
- **PROOF:** Zhao (Rutgers, Dec 2013, Exhibits 7-8 & 13) notes Alcoa quoted 60-week fastener lead times while bargaining for volume/price terms; Boeing's decentralized sourcing and subsequent price squeeze prolonged the fastener shortage behind the Oct 2007 7-month first-flight delay. ([source](http://zhao.rutgers.edu/787-paper-12-02-2013.pdf))

### `OPS-193` — contract_manufacturer_commitments (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue 12-month rolling OEM demand forecasts that trigger custom component buys at contract manufacturers without explicit demand-collar liability caps
- **WHEN:** Managing rolling forecasts with contract manufacturers for custom hardware during volatile demand regimes
- **WHY:** Even when top-level finished-goods purchase orders look cancellable, contract manufacturers procure Peloton-specific, non-returnable components off the 12-month rolling forecast—leaving the OEM liable for massive termination settlements and obsolete-part write-downs when demand drops.
- **PROOF:** Peloton's FY2022 Form 10-K (June 30, 2022, Notes 6 & 10) reports $337.6M accrued in supplier settlements to exit purchase commitments (plus $97.3M post-year-end), $334.7M remaining off-book CM component commitments, and $224.9M excess/obsolete inventory reserve adjustments, pushing Connected Fitness gross margin to -11.3%. ([source](https://www.sec.gov/Archives/edgar/data/1639825/000163982522000117/pton-20220630.htm))

### `OPS-200` — monopsony_procurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER award over half of a health system's essential IV or sterile consumables to one vendor without geographically decoupled plant redundancy.
- **WHEN:** Structuring GPO or national healthcare procurement contracts for high-volume sterile fluids and generics
- **WHY:** GPO buyer monopsony price compression forces manufacturers to consolidate into single hyper-efficient mega-plants; a single regional flood or storm then wipes out national clinical supply for nearly a year.
- **PROOF:** Sept 2024–Aug 2025 Hurricane Helene Baxter IV Fluid Crisis (American Hospital Association, Aug 11, 2025): Hurricane Helene flooded Baxter's Marion, North Carolina facility—which produced 60% of the U.S. IV solution supply—forcing national rationing until FDA ended the 0.9% saline shortage on Aug 8, 2025. ([source](https://www.aha.org/news/headline/2025-08-11-fda-announces-end-iv-saline-solution-shortage))

### `OPS-201` — cargo_weight_freeboard_erosion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT compute Ro/Ro departure stability and bow freeboard solely from waybill cargo declarations and original builder's lightship tables without physical draught indicators
- **WHEN:** When high-turnover freight ferries load commercial trucks under tight departure windows and accumulate years of structural refits, paint, and dunnage
- **WHY:** Systematic 10–13% freight under-declaration on manifests compounded by ~250–270 tonnes of untracked lightship growth silently adds ~0.17 m of mean sinkage, eroding forward freeboard and dropping the critical shallow-water speed at which squat floods open deck doors.
- **PROOF:** Herald of Free Enterprise (1987, UK Sheen Report Sec. 8.4–8.5): Test-weighing 105 vehicles at Dover revealed actual freight averaged 13% over waybills, and sister ships Pride/Spirit were ~270 tonnes heavier than builder's lightship (102–115 t modifications + ~148 t growth), yielding a 5.85 m departure draught (0.13 m overloaded) vs 5.68 m calculated. ([source](https://assets.publishing.service.gov.uk/media/54c1704ce5274a15b6000025/FormalInvestigation_HeraldofFreeEnterprise-MSA1894.pdf))

### `OPS-204` — warehouse_collateral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance bonded-port metal repos solely against secondary warehouse receipts issued on unverified port-operator "rukudans" without physical lot-level reconciliation
- **WHEN:** When domestic onshore interest rates sharply exceed offshore USD trade-finance rates and a private trader rapidly scales bonded-port metal repo collateral backed by port receipts
- **WHY:** Borrowers arbitrage the onshore-offshore rate gap by obtaining duplicate port receipts ("rukudans") over a small physical stockpile, inducing multiple warehousing firms and foreign banks to issue overlapping receipts against phantom metal until authorities lock down the port.
- **PROOF:** In May/June 2014 at Qingdao and Penglai ports, Decheng Mining exploited cheaper foreign-bank trade finance rates vs. mainland PRC credit by pledging warehouse receipts (issued on port-company "rukudans") multiple times against small quantities of aluminum and copper; Qingdao authorities sealed port warehouses, freezing hundreds of thousands of tons and triggering $271M+ international repo litigation. ([source](https://www.legal500.com/intelligence/united-kingdom/corporate-commercial-law/mercuria-v-citi-%E2%80%93-high-court-rules-on-qingdao-warehouse-financing-case))

### `OPS-205` — trade_finance_fraud (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute recurring first-leg purchase and second-leg buy-back commodity trades where sealed containers are never opened or sold through to end customers
- **WHEN:** When a counterparty repeatedly buys back its own CIF container shipments before port discharge in exchange for a 4%–6% annualized transit-financing margin
- **WHY:** If the seller repurchases every shipment while containers stay sealed, physical cargo contents are never verified by end buyers; the trade-finance loop degrades into unsecured lending against scrap or empty containers once the counterparty stops buying back.
- **PROOF:** In Trafigura Pte Ltd v Prateek Gupta & Ors [2026] EWHC 159 (Comm) (30 Jan 2026), Trafigura traded 542 purported LME Grade Nickel cargoes worth ~$3.3B (2019–2022) on CIF transit-financing buy-backs earning ~4.6%–5.75% interest without opening containers; for the 91 Main Trades among 107 disputed cargoes (~$500M paid), containers actually held carbon steel, stainless steel, iron briquettes, or worthless material worth <$10M (~2% recovery). ([source](https://www.judiciary.uk/judgments/trafigura-v-gupta-and-others/))

### `OPS-208` — trade_finance_fraud (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER release provisional payment against marine Bills of Lading without verifying original BL issuance and holder uniqueness directly with the ocean carrier
- **WHEN:** When a seller trades across multiple affiliated entities and routes containerized metal cargoes across multiple ocean carriers (e.g., OOCL, Maersk, Evergreen) under liquidity stress
- **WHY:** A shipper can procure or forge duplicate BL sets to sell the exact same container twice over to rival buyers; because the carrier delivers exclusively to the holder of the carrier-verified genuine original BL, the second buyer receives zero cargo and total loss.
- **PROOF:** In [2026] EWHC 159 (Comm) ([5], [353]–[357]), UIL Malaysia Ltd (D3) delivered duplicate OOCL Bills of Lading to both Trafigura ($6,639,926.82 paid) and third-party Hyphen Trading Ltd; OOCL confirmed Trafigura's BLs were invalid and delivered only to Hyphen, alongside 3 Maersk Trades refused for competing BLs and 1 Evergreen Trade (BL EGLV003200283851) seized and auctioned by Shanghai customs. ([source](https://www.judiciary.uk/judgments/trafigura-v-gupta-and-others/))

### `OPS-004` — aviation_accidents (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow repetitive ATC radio inquiries to pull crew attention away from flying and diagnosing an aircraft-control or fire emergency.
- **WHEN:** In-flight loss-of-control or cockpit-fire emergencies while ATC repeatedly requests status updates over the radio.
- **WHY:** Controllers keep asking questions to manage sector traffic, saturating crew working memory and displacing internal CRM fault diagnosis and primary flight-path control during the seconds when physical recovery is still possible.
- **PROOF:** LNI610 FDR/CVR evidence showed distractive ATC communication while the crew lacked aircraft control instead of diagnosing the fault internally (violating 'aviate - navigate - communicate'), echoed by cockpit-fire incidents where repeated ATC questioning distracted pilots from emergency checklists. ([source](https://aviation.stackexchange.com/a/57754))

### `OPS-010` — aviation_flight_operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave the autopilot engaged or spend critical seconds diagnosing automation behavior once an abnormal flight emergency begins.
- **WHEN:** Immediately upon a severe abnormal failure—especially at low altitude right after takeoff (such as US1549's dual engine failure)—where time and energy margins are minimal.
- **WHY:** Investigating unexpected automation mode transitions consumes scarce seconds when altitude is insufficient even to finish standard failure checklists; disconnecting the autopilot promptly lets the pilot fly directly within flight-envelope protections instead of fighting or debugging automation state.
- **PROOF:** US Airways Flight 1549 analysis: 'The autopilot is great for use in normal situations. However, as soon as anything is going wrong, the pilot should take control of the plane. You do not want to take time to figure out "what's it doing now" in a difficult situation.' ([source](https://aviation.stackexchange.com/a/2707))

### `OPS-021` — aviation_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open an aircraft cabin door upon gate arrival without first disarming the escape slide and verifying the external armed indicator is cleared.
- **WHEN:** Commercial aircraft gate arrival, jetbridge docking, and ground-crew door servicing immediately after flight.
- **WHY:** Because the armed girt bar mechanically couples door travel to slide-pack extraction, opening the door from either inside or outside triggers instantaneous explosive inflation against ground personnel, stairs, or boarding bridges.
- **PROOF:** Arming a door latches the slide's girt bar to floor/sill brackets so opening the door immediately yanks the slide pack from its bustle and inflates it into the jetbridge or apron; orange/yellow window tape is placed/removed during arrival crosschecks to warn ground staff. ([source](https://aviation.stackexchange.com/a/12954))

### `OPS-135` — tractor_trailer_turn_clearance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut tight right-hand turns near utility poles or assume an escort's clearance call eliminates your responsibility for trailer swing.
- **WHEN:** When turning a tractor-trailer or escorted oversized load through narrow urban intersections bordered by poles and parked work trucks.
- **WHY:** Trailer rear tandems off-track inside the tractor path and snag utility poles like toothpicks, snapping poles down onto nearby work trucks and equipment even when an escort fails to warn the driver.
- **PROOF:** Bonehead Truckers (Vol. 11) documents multiple tight right-hand turns snapping downtown poles onto a parked work truck, plus an escorted load tearing down a pole. ([source](https://www.youtube.com/watch?v=LhjO6oHyZmU))

### `OPS-144` — slip_seat_fleet_pretrip_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER skip a thorough physical pre-trip inspection—including checking all 100 wheel lug nuts for tightness and the seat belt for fraying—when taking over a slip-seated fleet truck.
- **WHEN:** Beginning a work week or shift in a shared company tractor after days off while another driver operated the truck.
- **WHY:** In slip-seating operations, a previous driver may have loosened wheel hardware, frayed restraints, or created unreported mechanical defects over the preceding two days, leading to catastrophic wheel-off hazards or restraint failure if unverified before rolling.
- **PROOF:** Wendover Productions ("How the Trucking Industry Got So Terrible", Walmart DC 6096 Johnstown driver walkthrough): shows a slip-seated driver returning after 2 days off inspecting all 100 lug nuts for tightness and seat belt fraying before hooking a trailer. ([source](https://www.youtube.com/watch?v=yIZRffLA294))

### `OPS-145` — distribution_center_gate_scale_check (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip the distribution center gate weight check before entering the highway, even when pulling dry-goods pallets that appear well under legal weight limits.
- **WHEN:** Pulling a freshly hooked trailer out of a distribution center dock toward the exit gate.
- **WHY:** Assuming dry freight cannot approach legal weight thresholds bypasses mandatory scale verification; undetected overweight loads or poor weight distribution create DOT enforcement exposure and unsafe braking distances once on public highways.
- **PROOF:** Wendover Productions ("How the Trucking Industry Got So Terrible", Walmart DC 6096 Johnstown driver walkthrough): notes that even when hauling pallets of dry food unlikely to approach legal limits, checking weight at the gate a few hundred feet from the dock is required. ([source](https://www.youtube.com/watch?v=yIZRffLA294))

### `OPS-175` — customs_reimport_duty_trap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER re-import unsold foreign-made luxury goods back into the U.S. after international consignment or exhibitions without documented prior export within 3 years and zero value advancement.
- **WHEN:** When shipping European-made watches, handbags, or sneakers internationally for temporary consignment, trunk shows, or cross-border returns.
- **WHY:** HTSUS 9801.00.10 permits duty-free re-entry of foreign-origin goods only within 3 years of exportation and only if unimproved abroad with strict CBP export documentation (such as CBP Form 4455); missing the 3-year clock or repairing and polishing items abroad triggers full ad valorem customs duties on re-entry.
- **PROOF:** Under HTSUS subheading 9801.00.10, foreign-origin luxury goods returned to the U.S. qualify for duty-free treatment only if re-imported within 3 years of exportation without advancement in value or improvement in condition abroad, backed by prior export proof. ([source](https://www.legal500.com/intelligence/united-states/international-law/updated-requirements-to-hts-98010010-%E2%80%93-us-and-foreign-goods-returned))

### `OPS-182` — cbp_prior_disclosure_timing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay filing a CBP Prior Disclosure once systemic misclassification or undervaluation is discovered in historical imports
- **WHEN:** Auditing past cross-border shipments and discovering Type 01 entries that should have been Type 03 AD/CVD or higher-duty HTS entries
- **WHY:** A Prior Disclosure under 19 U.S.C. § 1592 caps civil penalties, but that protection vanishes irreversibly the instant CBP opens an investigation or receives an EAPA allegation—leaving the business exposed to full statutory penalty multiples.
- **PROOF:** 19 U.S.C. § 1592 Prior Disclosure rule capping civil penalties only if filed prior to the commencement of a CBP or EAPA investigation. ([source](https://www.strtrade.com/trade-news-resources/str-trade-report/march/cbp-updates-regulations-on-investigating-ad-cv-duty-evasion-claims))

### `OPS-202` — hydrodynamic_squat_bank_effect (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accelerate an ultra-large container vessel above canal speed limits to counter crosswind drift in a narrow trapezoidal channel without escort tugs
- **WHEN:** When vessel length (400 m) exceeds the channel's navigable draft/bottom width (121–225 m) during 25–40 knot beam winds and speed exceeds 8.64 knots
- **WHY:** Squat and asymmetrical bank pressures (bow bank cushion pushing away, stern bank suction pulling toward the near bank) scale roughly with speed squared; boosting RPM to gain rudder lift amplifies bank-sheer torque faster than rudder authority, slingshotting the hull uncontrollably across the canal into the opposite bank.
- **PROOF:** Ever Given (2021, Panama Maritime Authority Final Report R-026-2021-DIAM): Transiting without the 2 Art. 58 escort tugs required for >170,000 SC.N.T ships in 25–40 kt southerly gusts, pilots raised speed to 12–13.5 kts (48–53 RPM vs 8.64 kt limit); close to the port bank at ~13 kts (07:38 LT), squat and bank suction/cushion violently swung the 400 m hull into the eastern bank at 12 kts (07:41 LT), blocking the Suez Canal for 6 days. ([source](https://gcaptain.com/wp-content/uploads/2023/07/Final-Investigation-Report-Ever-Given-23-March-2021.pdf))

## Tier A — Empirical Failure Modes & Postmortems (77)

### `OPS-072` — bullwhip_network_topology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER widen a supply network hoping to dampen the layer-wise bullwhip effect when market demand comes from the same stationary process.
- **WHEN:** Multi-tier supply networks facing market demand generated by a single homogeneous stationary process across downstream demand streams.
- **WHY:** Control-theoretic and Markov-chain analysis proves supply network structure has zero effect on the layer-wise bullwhip effect under identical stationary demand; widening only lowers layer-wise bullwhip under different stationary or non-stationary processes.
- **PROOF:** Paper "Bullwhip Effect of Supply Networks: Joint Impact of Network Structure and Market Demand" (analytical propositions validated via numerical simulations). ([source](http://arxiv.org/abs/2208.04459v1))

### `OPS-078` — order_batching_bullwhip_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume order batching guarantees a bullwhip effect by modeling random-period ordering retailer counts n as i.i.d. binomial.
- **WHEN:** Random-ordering or positively correlated order-batching models evaluating upstream order variance across a review cycle.
- **WHY:** The number of ordering retailers n in a randomly chosen period follows a sequential hypergeometric distribution, not an identically distributed binomial; correcting this and applying total-variance decomposition shows batching need not cause bullwhip even under i.i.d. demand.
- **PROOF:** Paper "A Critical Note on Information Distortion in a Supply Chain The Bullwhip Effect" (law-of-total-variance refutation of LPW 1997 order-batching theorem). ([source](http://arxiv.org/abs/2507.00556v1))

### `OPS-079` — supply_network_dynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume a supply network is oscillation-free simply because every individual production node and linear chain is non-oscillatory.
- **WHEN:** Production and supply networks with non-sequential topologies such as supply circles, supply ladders, and supply hierarchies.
- **WHY:** Material-flow coupling across network topologies introduces structural feedback that generates damped oscillations across the network even when every constituent unit and linear sub-chain responds monotonically without oscillating.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (balance-equation and production-speed adaptation analysis across topologies). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-080` — supply_network_instability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER interconnect individually damped-oscillator supply units expecting node-level damping to stabilize the coupled production network.
- **WHEN:** Decentralized multi-unit supply and production networks where nodes adjust production speeds locally in response to material imbalances.
- **WHY:** Coupling networks of damped oscillators causes resonance and phase interactions across material-flow links that invert local damping into growing oscillations, driving self-amplifying business cycles and pulsating output.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (analytical stability conditions for networks of damped oscillators). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-096` — jit_panic_hoarding_squeeze (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abandon small, steady Just-In-Time (JIT) order schedules for oversized defensive bulk orders during a supply disruption if you lack tier-one buyer scale.
- **WHEN:** When smaller or mid-sized manufacturers face supply chain nervousness and consider stockpiling large safety inventories to hedge shortages.
- **WHY:** When buyers jump off JIT into large hoarding orders, aggregate demand spikes far above capacity and suppliers prioritize the biggest buyers' giant orders, leaving smaller operators starved of stock they would have steadily received under small JIT orders.
- **PROOF:** HN Veteran RustyConsul in the HN supply chain bottlenecks thread, detailing how jumping off JIT into oversized inventory orders allowed big buyers to capture stock at the expense of smaller firms. ([source](https://news.ycombinator.com/item?id=29029825))

### `OPS-098` — incoterms_revenue_inventory_recognition (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Incoterms risk transfer determines legal ownership or automatically triggers revenue and inventory recognition.
- **WHEN:** When booking inventory purchases, recognizing sales revenue, or derecognizing stock on international trade contracts.
- **WHY:** Incoterms govern transport cost allocation, customs formalities, and physical transit risk rather than legal title; recording accounting entries solely from the three-letter trade term without verifying the sales contract and side letters causes premature or delayed inventory and revenue recognition.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): explicitly warns that Incoterms "do not say who owns the goods legally" and flags "confusing ownership and risk" as common mistake #1, advising accountants to confirm the sales contract and side letters. ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-100` — c_group_freight_vs_risk_mismatch (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay buyer risk assumption or inventory recognition until destination port arrival just because the seller pays freight under CFR or CIF.
- **WHEN:** When importing or accounting for ocean shipments contracted under C-group terms such as CFR or CIF.
- **WHY:** CFR and CIF split cost from risk—the seller pays main carriage (and minimum insurance under CIF) to the destination port, but risk and control transfer to the buyer once loaded onboard at origin; treating freight-paid status as seller-retained risk misstates goods in transit and leaves transit exposure unmanaged.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): highlights the CFR "mismatch between the timeline for covering transportation costs and transfer of risks" and demonstrates a $500 CIF Rotterdam sugar purchase is accounted for identically to FOB at origin loading. ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-106` — fca_loading_unloading_boundary (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume the seller must unload cargo at an external terminal under FCA, or skip loading at the seller's own premises.
- **WHEN:** When scheduling carrier pickup or terminal drop-off under FCA (Free Carrier) in Incoterms 2020.
- **WHY:** FCA reverses loading/unloading responsibility depending on venue: at the seller's facility the seller must load the buyer's vehicle, but at an off-site terminal the seller leaves goods on its arriving transport for the buyer to unload—misreading this causes equipment standby disputes and uninsured handling damage.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]"): contrasts the two FCA delivery points—at the seller's premises "the seller must load the goods," whereas at any other named location "the seller is not responsible for unloading." ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-107` — cpt_cip_first_carrier_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the seller carries transit risk across multi-leg main carriage under CPT or CIP simply because the seller pays the freight.
- **WHEN:** When shipping multimodal cargo involving multiple carriers under CPT or CIP where the seller contracts main carriage.
- **WHY:** Although the seller pays freight to the named destination, risk transfers to the buyer at handover to the very first carrier, exposing the buyer to all loss or damage across subsequent truck, rail, ocean, or air legs.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]"): warns under CPT that "risk is transferred from the seller to the buyer as soon as the goods are delivered to the first carrier, even if there are multiple transportations," echoed by FinDucation for both CPT and CIP. ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-109` — cif_minimum_insurance_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on CIF seller-arranged insurance for full-risk coverage or inland transit protection past the discharge port.
- **WHEN:** When importing cargo on CIF terms and evaluating transit insurance adequacy to the final warehouse.
- **WHY:** CIF only obligates the seller to procure minimum marine coverage terminating at the named port of discharge, leaving the buyer exposed for damage exclusions and the entire post-discharge onward leg even though risk transferred at origin loading.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]"): explains under CIF that the seller "pays for insurance until the port of discharge at the minimum coverage" while risk has already transferred to the buyer onboard at origin. ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-113` — exw_export_clearance_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use EXW (Ex Works) for cross-border international shipments unless you have a local representative in the seller's country capable of legally filing export customs and obtaining seller-issued clean cost proof.
- **WHEN:** When a foreign buyer imports goods across borders and considers an EXW factory-gate quote to minimize the headline purchase price.
- **WHY:** Under EXW, the foreign buyer is legally responsible for loading the truck and clearing export customs, export licenses, and export taxes in the seller's jurisdiction (e.g., China), where foreign buyers often cannot clear customs directly and customs may demand proof of EXW clean intrinsic value that only the seller can issue, stalling the shipment before it moves.
- **PROOF:** customs Advisor Directory (parts 3-4) detailing foreign buyers struggling with export customs/permits and seller-only EXW intrinsic value proof, alongside Simply Shipping And Logistics (part 1) noting export paperwork trouble in China before the container moves. ([source](https://www.youtube.com/watch?v=OKw72ZlDJN8))

### `OPS-114` — fca_delivery_point_loading (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume the seller is responsible for unloading at an external carrier terminal under FCA, nor assume the buyer loads the vehicle at the seller's own premises.
- **WHEN:** When executing an FCA (Free Carrier) shipment where the named delivery point is either the seller's facility or a third-party carrier warehouse, rail station, sea terminal, or airport hub.
- **WHY:** FCA flips physical handling liability based on the named location: at the seller's premises, the seller must load the buyer's transport at seller risk, whereas at any external terminal or warehouse, delivery completes while goods remain loaded on the seller's truck ready for unloading by the buyer's carrier.
- **PROOF:** customs Advisor Directory ("Incoterms 2020: Essential Tips for Importers, Exporters, and Freight Forwarders", part 3) contrasting FCA delivery at the seller's premises (seller loads buyer's transport) versus another carrier or warehouse (goods arrive on seller's transport ready for unloading). ([source](https://www.youtube.com/watch?v=OKw72ZlDJN8))

### `OPS-115` — containerized_fob_terminal_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use sea-only terms like FOB or FAS for containerized cargo handed over at a port terminal or inland depot before vessel loading; use FCA instead.
- **WHEN:** When exporting or importing containerized goods dropped off at a port container terminal days prior to the ocean vessel's scheduled arrival.
- **WHY:** Under FOB, risk only transfers when cargo is physically loaded on board the vessel; if a terminal fire or yard accident destroys a container dropped on day one before a day-five ship arrives, the seller absorbs the entire uninsured loss despite having surrendered physical custody days earlier, whereas FCA transfers risk at terminal handover.
- **PROOF:** Vanijja | Trade Insights ("Choosing the Right Incoterms 2020", part 2) illustrating the "container trap" timeline where a day-three terminal fire destroys a container waiting for a day-five ship under FOB, leaving the seller fully exposed. ([source](https://www.youtube.com/watch?v=pDz9gbNiO4o))

### `OPS-117` — c_terms_cost_risk_split (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the seller bears transit loss or damage risk under Group C Incoterms (CFR, CIF, CPT, CIP) simply because the seller pays the main freight invoice to destination.
- **WHEN:** When buying or selling internationally under CFR, CIF, CPT, or CIP where the seller contracts and pays carriage to a named destination port or place.
- **WHY:** Group C rules split cost and risk at two different geographical points: the seller pays freight to the destination, but physical risk transfers to the buyer early at origin upon vessel loading or first-carrier handover, leaving the buyer financially liable if a container washes overboard in a storm mid-ocean.
- **PROOF:** Simply Shipping And Logistics (part 1) warning that "sometimes the seller pays the freight but the buyer already carries the risk at sea," and Vanijja | Trade Insights (parts 1-2) explaining the C-term two-point split with a storm-lost container crossing the Atlantic. ([source](https://www.youtube.com/watch?v=pDz9gbNiO4o))

### `OPS-120` — cif_vs_cip_insurance_tier (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on CIF default insurance coverage for high-value manufactured or containerized goods expecting "all-risks" protection; CIF defaults to basic minimal coverage meant for bulk commodities, unlike CIP.
- **WHEN:** When shipping manufactured parts or containerized cargo under CIF where the seller purchases the minimum mandatory Incoterms insurance.
- **WHY:** Incoterms 2020 requires comprehensive all-risks insurance under multimodal CIP, but leaves sea-only CIF at a minimal limited coverage tier suited only for bulk commodities; buyers who fail to upgrade CIF coverage in writing face major unrecovered claims when containers suffer partial damage or non-covered perils.
- **PROOF:** Vanijja | Trade Insights ("Choosing the Right Incoterms 2020", part 2) contrasting CIP's mandatory comprehensive all-risks insurance against CIF's basic limited coverage suitable only for bulk commodities. ([source](https://www.youtube.com/watch?v=pDz9gbNiO4o))

### `OPS-125` — incoterms_title_payment_scope (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on an Incoterms 2020 clause to establish legal transfer of ownership (title) or payment deadlines without separate explicit provisions in a written sales contract.
- **WHEN:** When drafting international purchase contracts and assuming the chosen Incoterm governs when legal ownership passes or when invoices become due.
- **WHY:** Incoterms strictly govern logistics responsibilities, transit risk transfer, and freight/duty cost allocation; they have zero legal effect on transfer of title or payment schedules, leaving parties exposed to ownership disputes, buyer insolvency claims, or payment defaults if a comprehensive sales contract is omitted.
- **PROOF:** Vanijja | Trade Insights ("Choosing the Right Incoterms 2020", part 2) explicitly warning that Incoterms "absolutely do not transfer the legal ownership of your goods, and they do not establish your final payment deadlines" and must be backed by a comprehensive sales contract. ([source](https://www.youtube.com/watch?v=pDz9gbNiO4o))

### `OPS-206` — trade_finance_fraud (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT waive missing inspection, voyage-duration, or document controls on a financing structure merely because an initial year of "honest" trades exhibited identical anomalies
- **WHEN:** When a supplier builds a 6–12 month track record of genuine deliveries with skipped inspections, omitted buy-back clauses, and multi-month transit delays before scaling exposure
- **WHY:** Running honest trades with identical operational red flags conditions operations desks and financing banks to treat missing CoAs, absent inspections, and absurd transit times as benign routine, leaving zero behavioral tripwire when real metal is replaced by worthless material.
- **PROOF:** In [2026] EWHC 159 (Comm) ([71]–[72]), UIL conducted 27 honest nickel buy-back trades (~8,345 MT, ~$100M) from Oct 2018 to Sept 2019 with no inspections, Malaysia–Shanghai voyages up to 80 days, and >1-year buy-backs; from Oct 2019 onward, Prateek Gupta replicated those identical outward operational characteristics while swapping nickel for scrap and carbon steel across ~$3.3B of trades. ([source](https://www.judiciary.uk/judgments/trafigura-v-gupta-and-others/))

### `OPS-068` — multi_tier_material_consolidation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER optimize material consolidation within a single supply tier in isolation when managing multi-to-multi tier relationships.
- **WHEN:** Made-to-order complex manufacturing (e.g., aerospace) with multi-to-multi tier material dependencies, quantity discounts, and multiple machining options.
- **WHY:** Single-tier optimization blocks cross-tier trade-offs where accepting higher costs in one tier unlocks larger procurement and inventory holding cost reductions in the paired tier, especially as second-tier fixed ordering costs and machining options grow.
- **PROOF:** Paper "Exploitation of material consolidation trade-offs in multi-tier complex supply networks" (MILP tests on aerospace manufacturing networks). ([source](http://arxiv.org/abs/2210.11479v3))

### `OPS-073` — bullwhip_analytical_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT apply pure consecutive-layer control-theoretic bullwhip models to supply networks containing intra-layer or skip-layer links.
- **WHEN:** General supply networks where suppliers transact horizontally within a tier or across non-consecutive upstream/downstream tiers.
- **WHY:** Intra-layer and non-consecutive inter-layer links prevent suppliers from having a unique layer position, invalidating pure layered transfer-function assumptions unless coupled with an absorbing Markov chain formulation.
- **PROOF:** Paper "Bullwhip Effect of Supply Networks: Joint Impact of Network Structure and Market Demand" (Case (ii) absorbing Markov chain + control-theoretic model). ([source](http://arxiv.org/abs/2208.04459v1))

### `OPS-074` — llm_inventory_ordering_agents (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER let autonomous LLM ordering agents react unconstrained to probabilistic disruption warnings such as approaching typhoon forecasts.
- **WHEN:** Multi-echelon supply chains with import-port exposure receiving revised probabilistic storm warnings before potential port suspension.
- **WHY:** LLM agents order up to roughly four times more extra units than an expected-shortage benchmark, raising average chain cost across every tested model and failing to lower cost even when the storm hits and the port suspends.
- **PROOF:** Paper "How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain" (four-echelon beer-game simulation across four LLM models). ([source](http://arxiv.org/abs/2611.39259v1))

### `OPS-075` — multi_echelon_panic_hoarding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT expose downstream echelons not directly supplied by an import port to raw port-disruption warnings when controlled by LLM agents.
- **WHEN:** Multi-echelon distribution chains (retailer, wholesaler, importer) where only upstream nodes depend directly on port arrivals.
- **WHY:** Most LLM agents panic-stock-up even at the retailer and wholesaler tiers that the port does not supply directly, compounding chain-wide holding and imbalance penalties across every demand path compared to order-up-to benchmarks.
- **PROOF:** Paper "How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain" (echelon-level ordering comparison in four-echelon beer game). ([source](http://arxiv.org/abs/2611.39259v1))

### `OPS-076` — multi_retailer_information_sharing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER lock multi-retailer networks into static "always share" full-state or "never share" communication protocols when sharing incurs cost.
- **WHEN:** Multi-retailer inventory systems balancing stockout/holding costs against explicit per-event communication costs or frequency limits.
- **WHY:** Static always-share policies overpay communication overhead for marginal inventory gains while never-share starves coordination; state-dependent POMDP scheduling with limited private-data summaries preserves optimal control at lower cost.
- **PROOF:** Paper "Coordinated Communication and Inventory Optimization in Multi-Retailer Supply Chains" (centralized POMDP / PBVI-SARSOP vs. static sharing policies). ([source](http://arxiv.org/abs/2507.09223v1))

### `OPS-077` — order_batching_bullwhip_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER model batched orders Z_t in bullwhip analysis as a moving summation of previous demands that includes overlapping demands.
- **WHEN:** Analytical variance-ratio modeling of periodic order batching in multi-period inventory review cycles.
- **WHY:** Overlapping moving summation double-counts prior demand realizations across periods, creating artificial variance distortion; true batched orders must be modeled as a periodic summation of non-overlapping demands.
- **PROOF:** Paper "A Critical Note on Information Distortion in a Supply Chain The Bullwhip Effect" (critique of Lee, Padmanabhan, and Whang 1997 LPW formulation). ([source](http://arxiv.org/abs/2507.00556v1))

### `OPS-081` — bullwhip_resonance_physics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat the bullwhip effect purely as a localized demand-forecasting error while ignoring convective instability from network resonance.
- **WHEN:** Multi-stage production and transport networks governed by decentralized inventory balance and production-speed adaptation rules.
- **WHY:** Decentralized speed adjustments propagate upstream as a convective instability amplified by topological resonance; forecasting tweaks alone fail to eliminate cyclical amplification unless topological absolute and convective stability thresholds are stabilized.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (analytical derivation of absolute vs. convective instabilities in supply topologies). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-033` — aviation_accident_reconstruction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat news-media flight-path graphics or raw single-arc satellite ping sketches as valid crash trajectory solutions.
- **WHEN:** When reconstructing missing-aircraft trajectories from sparse satellite ping rings (e.g., Inmarsat distance arcs) during search-and-rescue or accident investigation.
- **WHY:** A single timing ping defines only a geometric range arc, not a track; media graphics extrapolate artistically without solving the coupled physics and signal inverse problem (satellite orbital/daylight-temperature variations, signal-processing latency, Doppler frequency shift, aircraft load/fuel burn, and autopilot mode transitions such as heading vs. track or magnetic vs. true).
- **PROOF:** MH370 Inmarsat analysis notes: 'Diagrams in news organisations graphics published in March and April 2014 vary widely in what they show and appear to be artistic impressions. These should not be relied on in any way.' Valid path reconstruction required fusing timing, Doppler frequency, orbital/thermal drift, equipment delays, aircraft performance, and autopilot modes. ([source](https://aviation.stackexchange.com/a/2516))

### `OPS-057` — pier_storage_split_pickup_pilferage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave bundled commodity cargo on a stevedore pier past free time for staggered multi-lot pickups without per-lot weight checks.
- **WHEN:** When a consignee holds discharged metal bundles on a port pier past free time awaiting resale and releases them to truckers in split lots over months.
- **WHY:** Even after an independent post-free-time weigher certifies 100% of the bill-of-lading tonnage present, prolonged uncollected pier storage across staggered withdrawals enables thieves to extract whole bundles and rebundle the remaining stock so the weight shortage is hidden until the final pickup.
- **PROOF:** Philipp Bros. Metal Corp. v. SS "Rio Iguazu", 498 F. Supp. 645 (S.D.N.Y. 1980): 118 tin bar bundles certified intact on Nov 17 suffered rebundling and a 5-bundle (2,326-lb) shortage discovered only at the third pickup on Jan 19, 1977. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-069` — supply_network_topology_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a "top hat" sourcing topology where upstream raw materials retain extensive downstream reach across finished goods.
- **WHEN:** Multi-echelon production networks with dense multi-tier sourcing dependencies subject to localized upstream supplier failures.
- **WHY:** Percolation and branching-process analysis shows extensive downstream reach turns a single localized raw-material failure into a cascade affecting a large fraction of finished products, unlike bounded-length, limited-connectivity "rolling pin" architectures.
- **PROOF:** Paper "Structural Measures of Resilience for Supply Chains" (node percolation and branching-process analysis validated on multi-echelon data). ([source](http://arxiv.org/abs/2303.12660v5))

### `OPS-083` — soc_sdk_kernel_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat kernel selection in ODM/OEM or branded SOHO device firmware as an independently upgradeable software layer when building atop vendor SoC SDKs.
- **WHEN:** Developing or sourcing router and IP-camera firmware across a multi-tier hardware supply chain (SoC vendor to ODM/OEM to device brand).
- **WHY:** System-on-chip (SoC) SDKs create structural kernel lock-in that pins downstream ODM/OEM firmware creators and device vendors to older kernel versions, forcing unpatched vulnerability debt to propagate down the supply chain until it is borne by end users.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — supply-chain trace of 306 SOHO devices showing SoC -> ODM/OEM -> device vendor -> end-user vulnerability debt inheritance. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-085` — supply_chain_patch_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on regulatory compliance mandates or isolated downstream vendor patching to remediate SoC-induced kernel lock-in across SOHO supply chains.
- **WHEN:** Designing governance, procurement, or security-remediation policies for multi-tier IoT/SOHO hardware ecosystems.
- **WHY:** Because kernel lock-in originates in upstream SoC SDKs rather than downstream brand packaging, regulatory compliance alone fails to lift the anchor; empirical analysis of regulations, social media, and community efforts showed viable mitigation only when SoC vendors engaged with communities on kernel upgradation.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — governance analysis of regulations, social media, and community efforts across 306 SOHO devices. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-086` — js_dependency_vendoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pull dozens of microscopic third-party npm packages for small utilities when a few complete, community-backed libraries or vendored files can solve the problem.
- **WHEN:** When selecting third-party dependencies for client-side web applications or production JavaScript builds.
- **WHY:** Micro-package dependency sprawl multiplies unvetted external maintainers in client-side code where OS-level boundaries no longer isolate user data, turning a single compromised utility package into mass data exfiltration.
- **PROOF:** HN Veteran skydhash in the Polyfill supply chain attack (100K+ sites) thread, contrasting vendoring small odd dependencies and using complete community-backed libraries against npm micro-package sprawl. ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-088` — solo_maintainer_dependency_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an unvetted single-developer external service at 100K+-site production scale without ownership-transfer monitoring or self-hosted fallbacks.
- **WHEN:** When production websites or build pipelines embed critical third-party infrastructure maintained by a lone individual rather than a multi-person organization.
- **WHY:** A solo maintainer faces personal financial pressure and lacks the organizational checks of dozens or hundreds of employees, making it far easier for a buyer or new owner to quietly weaponize the asset with malware instead of simply shutting it down.
- **PROOF:** HN Veteran theamk in the Polyfill supply chain attack (100K+ sites) thread, noting that single-developer scale lacks the organizational friction that keeps multi-person commercial acquisitions from turning to outright malware. ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-089` — commercial_vendor_continuity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume paid, closed-source commercial software vendors are immune to sudden shutdown or client denial-of-service after an acquisition.
- **WHEN:** When evaluating proprietary third-party software or SaaS dependencies for long-lived production systems on the assumption that commercial pricing guarantees survival.
- **WHY:** Private does not equal profitable; when revenues miss owner expectations, private software companies get acquired and abruptly shut down by new owners, inflicting immediate denial-of-service across dependent clients.
- **PROOF:** HN Veteran theamk in the Polyfill supply chain attack thread, noting private commercial vendors face the same economic pressures and regularly shut down post-acquisition (citing Tumblr/Our Incredible Journey). ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-091` — cargo_ai_dependency_sprawl (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let frictionless package managers (such as Cargo) or AI coding agents (such as Claude Code) pull hundreds of unreviewed transitive dependencies into a project.
- **WHEN:** When building applications with ergonomic package ecosystems or AI-assisted code generation under tight delivery pressure.
- **WHY:** Zero-friction dependency installation exploits developer laziness, causing engineers and coding agents to import hundreds of third-party crates for trivial tasks and vastly expanding the codebase's exposure to upstream supply chain compromises.
- **PROOF:** HN Veteran array_key_first in the Bitwarden CLI Checkmarx supply chain compromise thread, warning that Cargo's ergonomics and tools like Claude Code drive massive dependency bloat. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-092` — browser_vault_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bridge browser extensions directly into local host password managers or sensitive device stores, creating a 'dog door' out of the browser.
- **WHEN:** When configuring password managers and endpoint security boundaries on developer or corporate machines.
- **WHY:** The web browser carries the single largest attack surface on any modern device; integrating a password-manager extension with host software creates a direct exploit path from compromised browser content into the rest of the password store.
- **PROOF:** HN Veteran akimbostrawman in the Bitwarden CLI Checkmarx supply chain compromise thread, warning against bridging the browser to local password managers with extension 'dog doors'. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-097` — intercompany_jit_border_opacity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate cross-company Just-In-Time (JIT) supply chains with erratic, unsmoothed order flows without cross-company optimization or border-responsive flexible pricing.
- **WHEN:** When JIT inventory flows cross corporate boundaries between independent suppliers and buyers rather than staying inside one vertically integrated firm.
- **WHY:** Critical demand and capacity information is lost at every company border; without cross-company optimization or dynamic pricing that transmits border signals, only steady, predictable flows prevent upstream suppliers from missing sudden shifts and stalling.
- **PROOF:** HN Veteran freemint in the HN supply chain bottlenecks thread, diagnosing how information loss at company borders breaks JIT unless flows remain steady, centrally coordinated, or dynamically priced. ([source](https://news.ycombinator.com/item?id=29029825))

### `OPS-099` — fob_cif_goods_in_transit_cutoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for physical warehouse arrival to recognize FOB or CIF inventory across a fiscal year-end cutoff.
- **WHEN:** When goods purchased under FOB or CIF are loaded onboard a vessel before period-end close but arrive in the next fiscal period.
- **WHY:** Control and risk pass at the on-board loading date even if the vessel sails days later and arrives weeks after year-end; waiting for physical warehouse receipt omits goods in transit from the buyer's year-end balance sheet and creates a cutoff mismatch with the seller.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): walks through a $10,000 FOB Shanghai jar order loaded Dec 28, sailing Dec 30, fiscal year-end Dec 31, and arriving Jan 12—demonstrating buyer recognition as goods in transit and seller derecognition on Dec 28. ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-101` — dap_ddp_transit_inventory_derecognition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT derecognize inventory or book sales revenue upon carrier dispatch when shipping under DAP or DDP before arrival and import clearance.
- **WHEN:** When a seller dispatches finished goods via truck or carrier under DAP or DDP terms.
- **WHY:** Under DAP risk stays with the seller throughout transit until arrival at the named destination, and under DDP the seller must also clear and pay import duties before control passes; derecognizing stock at factory dispatch overstates period revenue and hides seller-owned inventory in transit.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): shows jam sold DAP Paris must remain in the seller's inventory while on the truck until arrival in Paris, and warns against "forgetting import clearance under DDP" as common mistake #3. ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-102` — partial_shipments_control_cutoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT recognize or derecognize an entire multi-shipment order on one date when partial shipments reach transfer points separately.
- **WHEN:** When fulfilling or receiving an international purchase or sales contract split across multiple partial shipments.
- **WHY:** Risk and control transfer independently for each batch at its own physical handover or on-board event; batching the entire contract onto the first or last delivery date misstates inventory balances, COGS, and payables or receivables across accounting periods.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): identifies "ignoring partial shipments" as common mistake #2, instructing practitioners to "recognize control for each batch when its own transfer point happens." ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-103` — exw_gate_inventory_recognition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit EXW-purchased inventory from your books while goods are riding on your own pickup truck before reaching your warehouse.
- **WHEN:** When collecting goods from a supplier's premises using buyer-arranged transport under EXW (Ex-Works).
- **WHY:** Under EXW, risk and control transfer at the seller's gate the moment the goods are made available and picked up; waiting until warehouse arrival leaves in-transit inventory unrecorded even though transport risk and accounts payable have already attached.
- **PROOF:** FinDucation ("Incoterms Explained | EXW, FOB, CIF, DDP and More for Beginners"): models an EXW Barcelona $5,000 apple pickup where the buyer debits raw-materials inventory upon truck pickup at the seller's gate because "it's not yet in our warehouse, but already belongs to us." ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-104` — incoterms_named_place_specification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write a bare three-letter Incoterms code in a contract without specifying the exact named place or port and Incoterms 2020 edition.
- **WHEN:** When drafting international sales contracts, purchase orders, or letters of credit referencing Incoterms.
- **WHY:** Without an explicit named port or delivery site and edition reference, counterparties cannot pinpoint the physical boundary where freight obligations and transit risk transfer, triggering disputes over terminal handling, onward carriage, and damage liability.
- **PROOF:** FinDucation ("Incoterms Explained...") cites "failing to specify the place or port" as common mistake #5, and Import Export USA ("Incoterms 2020 Explained [Complete Guide]") specifies using the full clause format "CIF, Hong Kong Incoterms 2020". ([source](https://www.youtube.com/watch?v=EJXW4mdCA_M))

### `OPS-105` — incoterms_transport_mode_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply FAS, FOB, CFR, or CIF to air, road, rail, or inland multimodal shipments that do not place cargo onboard or alongside a vessel.
- **WHEN:** When selecting an Incoterms 2020 rule for air freight, trucking, rail, or non-vessel multimodal shipments.
- **WHY:** FAS, FOB, CFR, and CIF define risk transfer around placing cargo alongside or onboard a ship at a port of shipment; forcing them onto non-maritime modes leaves no valid transfer point at an airport or inland hub instead of using FCA, CPT, or CIP.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]") separates the 11 rules into 7 for any transport mode and 4 strictly for sea and inland waterways, while FinDucation explicitly warns FAS and FOB apply "only to the sea and inland waterway." ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-108` — incoterms_cargo_insurance_gaps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect the seller to hold cargo insurance when contracting under EXW, FCA, CPT, DAP, DPU, DDP, FAS, FOB, or CFR.
- **WHEN:** When arranging risk coverage for international shipments governed by any Incoterms 2020 rule other than CIP or CIF.
- **WHY:** Nine of the eleven Incoterms 2020 rules impose zero contractual obligation on the seller (or buyer) to insure the cargo, leaving transit losses completely uninsured unless the party bearing risk proactively buys its own policy.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]"): explicitly notes no insurance contract is required from the seller under EXW, FCA, DAP, DPU, DDP, FAS, FOB, and CFR—highlighting that even DDP imposes "No obligation to insure the goods." ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-110` — d_group_unloading_and_customs_split (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expect the seller to unload goods at destination under DAP or DDP, or expect the seller to clear import customs under DPU.
- **WHEN:** When selecting among D-group rules (DAP, DPU, DDP) for door-to-door international deliveries.
- **WHY:** DPU requires seller unloading at destination but leaves import customs clearance to the buyer, while DAP and DDP put destination unloading on the buyer; choosing the wrong D-term causes unexpected forklift/crane charges or customs holds at destination.
- **PROOF:** Import Export USA ("Incoterms 2020 Explained [Complete Guide]"): states "DPU is the only Incoterms rule that requires the seller to unload goods at the place of destination" with buyer handling import clearance, whereas under DAP and DDP "the buyer is then responsible for unloading the goods at the end destination." ([source](https://www.youtube.com/watch?v=GTUTLRXcVuA))

### `OPS-111` — dpu_non_terminal_unloading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT select Incoterms 2020 DPU (Delivered at Place Unloaded) for a non-terminal destination without verifying you have the equipment and site capability to physically unload the cargo there.
- **WHEN:** When a seller contracts under DPU to deliver goods to a buyer's warehouse, factory yard, or other inland premises rather than a port or freight terminal.
- **WHY:** DPU replaced DAT specifically to allow delivery at any named place while still obligating the seller to unload the goods; arriving at a non-terminal buyer site without unloading gear or access leaves the seller unable to complete delivery, retaining risk and incurring detention costs.
- **PROOF:** customs Advisor Directory ("Incoterms 2020: Essential Tips for Importers, Exporters, and Freight Forwarders", part 2) warning that when DPU names a place outside a terminal such as a buyer's premises, the seller must ensure they are actually able to unload the goods there. ([source](https://www.youtube.com/watch?v=OKw72ZlDJN8))

### `OPS-112` — incoterms_edition_versioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit the explicit "Incoterms 2020" edition label or leave legacy Incoterms versions (such as DAT) in international sales contracts and purchase orders.
- **WHEN:** When drafting purchase orders, commercial invoices, or international sales contracts that specify a three-letter Incoterms delivery rule.
- **WHY:** Outdated or unversioned Incoterms trigger customs authorities to demand extra clarifications—delaying clearance and causing penalties—while leaving buyer and seller mismatched on updated 2020 rules for CIP all-risks insurance, FCA onboard bills of lading, and DPU unloading duties.
- **PROOF:** customs Advisor Directory ("Incoterms 2020: Essential Tips for Importers, Exporters, and Freight Forwarders", part 2) on outdated rules triggering customs clarification requests and delays, corroborated by Simply Shipping And Logistics (part 2) and Vanijja | Trade Insights (part 2) requiring explicit "Incoterms 2020" wording. ([source](https://www.youtube.com/watch?v=OKw72ZlDJN8))

### `OPS-116` — air_freight_maritime_incoterms (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use maritime-only Incoterms (FOB, FAS, CFR, or CIF) on air freight, rail, road, or multimodal shipments.
- **WHEN:** When contracting shipments moving via air cargo, rail, trucking, or combined multimodal transport rather than strictly sea or inland waterway vessels.
- **WHY:** Sea-only rules legally bind delivery and risk transfer to placing goods alongside or on board a ship at a port; applying FOB or CIF to air freight creates a void risk-transfer event with no vessel deck, causing insurance coverage gaps and legal disputes if cargo is damaged at an airport hub.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", parts 1-2) calling "FOB or CIF for air cargo" a classic beginner error, corroborated by Vanijja | Trade Insights (part 2) warning that sea-only rules fail immediately inside inland rail depots or non-water modes. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-118` — named_place_omission_disputes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT write a bare three-letter Incoterm (such as FOB, CIF, CFR, FCA, or DAP) on a purchase order or contract without specifying the exact geographical port, terminal, or street address.
- **WHEN:** When issuing purchase orders, commercial invoices, or sales contracts under any Incoterms 2020 rule.
- **WHY:** The named port, place, or address is legally part of the Incoterm and defines where costs and risk shift; omitting it—or under CFR/CIF naming only the loading port instead of the destination port—leaves both parties in dispute over who pays terminal handling, inland drayage, and transit losses.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", part 2) listing "three letters, no named place" as mistake #1, reinforced by customs Advisor Directory (parts 2 & 4) noting CFR contracts must name the destination port and parties must be as geographically specific as possible. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-119` — cargo_insurance_term_assumption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume cargo insurance is included in seller-arranged shipping quotes under EXW, FOB, CFR, CPT, or DAP; only CIF and CIP legally oblige the seller to arrange insurance.
- **WHEN:** When evaluating supplier shipping quotes or booking cross-border freight under non-insurance Incoterms while expecting transit losses to be covered by the seller.
- **WHY:** Under all rules except CIF and CIP, neither party is contractually obliged by Incoterms to buy cargo insurance; if a buyer wrongly assumes a CFR, CPT, or DAP quote carries insurance, a lost or damaged shipment at sea leaves the risk-bearing party completely uninsured.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", part 2) listing "assuming insurance is included" as mistake #3, explicitly noting that only CIF and CIP oblige the seller to arrange insurance. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-121` — dap_destination_duty_demurrage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a DAP (Delivered at Place) shipment as duty-paid or delay arranging import customs clearance and duty funds before the cargo reaches destination.
- **WHEN:** When importing goods under DAP where the seller arranges and pays transport all the way to the buyer's warehouse door.
- **WHY:** Under DAP, the buyer still owes import clearance, import duties/taxes ($1,600 on a $20,000 machinery shipment), and physical truck unloading at the door; if duty money and customs brokerage are not ready upon arrival, the cargo stalls in customs and racks up daily port/terminal storage charges.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", part 2) detailing a $20,000 Rotterdam machinery import under DAP where unpaid $1,600 duties stall cargo at arrival and grow storage charges while truck unloading remains the buyer's job. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-122` — ddp_importer_of_record_catch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept a foreign supplier's unusually cheap DDP (Delivered Duty Paid) quote without getting in writing how the seller will legally act as importer of record and pay destination duties.
- **WHEN:** When an overseas supplier offers a low-priced DDP rate promising hassle-free door delivery with import customs and taxes included.
- **WHY:** Many countries legally restrict or prohibit foreign non-resident sellers from acting as importer of record, making true DDP impossible; suppliers quoting artificially cheap DDP often cut corners on customs declarations or shift unannounced tax/clearance liability onto the buyer, causing border holds or legal exposure.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", part 2) warning that in some countries a foreign seller cannot easily be the importer of record and advising importers to treat very cheap DDP with suspicion and get legal clearance mechanics in writing. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-124` — cif_destination_port_charges_illusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget a CIF import assuming "freight paid to destination port" covers destination terminal handling, import customs clearance, duties, or final inland trucking.
- **WHEN:** When a first-time importer orders sea freight under CIF and expects the supplier's CIF invoice to cover costs up to the buyer's warehouse.
- **WHY:** CIF ends the seller's cost obligation at destination port arrival; on a $20,000 shipment, the buyer still faces ~$2,650 in unquoted destination port charges ($650), import duties ($1,600), and final delivery ($400), breaking landed-cost margins if unbudgeted.
- **PROOF:** Simply Shipping And Logistics ("Incoterms Explained", part 2) warning "Freight paid to the port… is not delivered to your door" and itemizing $2,650 in remaining destination charges and duties on a $20,000 CIF shipment. ([source](https://www.youtube.com/watch?v=d3bi8NfPCi8))

### `OPS-129` — commercial_dump_truck_insurance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy only the $750,000 FMCSA minimum auto liability policy or rely on general liability alone to insure a dump truck business.
- **WHEN:** When binding commercial insurance for a dump truck operation before onboarding with general contractors or freight brokers.
- **WHY:** Most contractors and brokers require $1 million auto liability, general liability policies exclude auto-related incidents, and neither replaces a totaled rig; spilling asphalt on a highway or injuring a subcontractor without properly layered auto, GL, physical damage, and workers' comp leaves cleanup and losses out of pocket and shuts the business down overnight.
- **PROOF:** Logrock ('Starting Your Dump Truck business NOW', Step 4) highlights highway asphalt spills, subcontractor injury exclusions, and the $750k vs. $1M contractor threshold. ([source](https://www.youtube.com/watch?v=1apCrtd-bmQ))

### `OPS-140` — box_truck_maintenance_history_due_diligence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy a used box truck based solely on exterior appearance, odometer mileage, or a test drive without verifying complete maintenance records for EGR cleanings, DPF services, and transmission services—not just oil changes.
- **WHEN:** Evaluating a used commercial box truck for purchase as a new owner-operator or small fleet buyer.
- **WHY:** Used truck sellers rarely volunteer deferred maintenance; skipped EGR and DPF servicing leaves carbon-clogged cooling passages that fail within months, producing a $5,600 EGR cooler replacement bill on top of $1,000 monthly truck payments and $1,200 insurance.
- **PROOF:** Bigg Vic Tv ("The $50,000 mistake every box truck owner makes"): bought a good-looking box truck without maintenance records and suffered a restricted EGR cooler and plugged ports two months later, costing $5,600 at a Cummins dealership. ([source](https://www.youtube.com/watch?v=_N6_BVJLMi4))

### `OPS-141` — commercial_truck_prepurchase_inspection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hire a passenger-car mechanic, relative, or generalist garage for a used box truck pre-purchase inspection instead of a Cummins dealership or dedicated commercial vehicle repair shop.
- **WHEN:** Arranging a pre-purchase mechanical and diagnostics inspection before closing on a used commercial box truck.
- **WHY:** Non-commercial mechanics lack heavy-duty diesel diagnostics and miss hidden emissions or powertrain wear such as restricted EGR coolers and plugged ports, transferring the previous owner's deferred $5,600+ dealership repair bills directly to the buyer.
- **PROOF:** Bigg Vic Tv ("The $50,000 mistake every box truck owner makes"): warns against using "your cousin who works on cars" or a random shop and specifies taking prospective box trucks to a Cummins dealership or commercial vehicle specialist. ([source](https://www.youtube.com/watch?v=_N6_BVJLMi4))

### `OPS-142` — box_truck_startup_maintenance_reserve (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a box truck operation with startup capital budgeted only for the monthly truck note and commercial insurance without reserving at least $5,000 for immediate maintenance in the first 6 months.
- **WHEN:** Structuring working capital before putting a newly purchased used box truck into service, even after it passes a pre-purchase inspection.
- **WHY:** Commercial trucks inevitably require unscheduled repairs early in ownership; when fixed costs already include obligations like a $1,000 truck note and $1,200 insurance, a single $5,600 emissions or drivetrain breakdown without a $5,000 reserve can force bankruptcy.
- **PROOF:** Bigg Vic Tv ("The $50,000 mistake every box truck owner makes"): nearly went bankrupt two months in from a $5,600 repair atop $1,000 truck and $1,200 insurance bills, and stresses setting aside at least $5,000 for the first 6 months even if inspection passes. ([source](https://www.youtube.com/watch?v=_N6_BVJLMi4))

### `OPS-147` — driver_compensation_accessorial_structure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take a regional or multi-stop delivery driving job compensated strictly per mile without itemized pay for live unloads, hooks/drops, detention delays, urban bridge choke points, and overnight layovers.
- **WHEN:** Evaluating a carrier pay package for regional store-delivery routes involving vendor-congested docks, live unloads, or urban bridges.
- **WHY:** Per-mile-only pay leaves drivers uncompensated during morning vendor dock congestion, multi-hour equipment delays, and bridge traffic; itemized accessorials ($12.50 live unload, $14/hr delay after 45 min, $10 hook, $11.50 drop, $42 layover, $50 bridge fee) prevent dead hours from collapsing daily earnings.
- **PROOF:** Wendover Productions ("How the Trucking Industry Got So Terrible"): contrasts pure mileage pay ($0.55/mile over 405 miles) with Walmart's itemized pay adding $10 hooks, $11.50 drops, $1.50 arrivals, $12.50 live unloads, $14/hr delays after 45 minutes, $42 layovers, and $50 Throgs Neck Bridge fees. ([source](https://www.youtube.com/watch?v=yIZRffLA294))

### `OPS-148` — leased_on_owner_operator_1099_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign on as a 1099 independent contractor / leased-on "owner-operator" for an asset-light logistics company expecting agreed per-mile or hourly rates to match W-2 company driver net pay.
- **WHEN:** Choosing between a W-2 private fleet position and a 1099 leased-on contractor arrangement with an asset-light carrier (such as XPO Logistics).
- **WHY:** Asset-light carriers avoid employee benefits, commercial insurance, maintenance, and fuel expenses while retaining authority to cut contractor fleets with minimal red tape, leaving 1099 leased drivers absorbing variable operating costs out of flat per-mile or hourly fees.
- **PROOF:** Wendover Productions ("How the Trucking Industry Got So Terrible"): reports 45% of 1.7M owner-operators (765,000 drivers, over 20% of the 3.5M US workforce) lease to motor carriers, detailing XPO Logistics' asset-light 1099 model shifting insurance, maintenance, gas, and benefit costs onto drivers. ([source](https://www.youtube.com/watch?v=yIZRffLA294))

### `OPS-150` — haas_refurbishment_reverse_logistics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite multi-cycle HaaS hardware residual value without reserving dedicated maintenance CapEx for physical recovery, data wiping, recertification, and proprietary part swaps.
- **WHEN:** When HaaS or RaaS unit economics assume returned or repossessed customer hardware will be redeployed across a second or third lease cycle.
- **WHY:** Customers return equipment in degraded condition needing costly de-installation, reverse freight, testing, and repairs; if incoming subscription cash funds operating burn instead of maintenance CapEx, returned hardware accumulates as un-deployable depreciating stock.
- **PROOF:** Stifel and Michel Johannsen HaaS postmortem analyses show that unbudgeted de-installation, reverse-shipping friction, recertification labor, and maintenance CapEx shortfalls strand returned fleets as impaired warehouse inventory and force steep residual-value write-downs. ([source](https://www.micheljohannsen.com/blog/stranded-gpus-and-the-spv-problem))

### `OPS-157` — dark_store_shrink_spoilage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply traditional supermarket shrink rates to high-velocity dark stores stocking fresh perishables under rapid pick SLAs.
- **WHEN:** When stocking fresh produce, dairy, and ready-to-eat SKUs inside cramped urban micro-fulfillment centers.
- **WHY:** Dark stores pack thousands of SKUs into tight urban footprints lacking traditional loss-prevention controls while pushing pickers for maximum speed over count accuracy. Erratic hyper-local demand swings cause perishable buffer stock to expire before picking, while rapid-pack damage, miscounts, and internal theft accelerate localized inventory write-offs.
- **PROOF:** Postmortems of Fridge No More, Buyk, Gorillas, and Missfresh show dark-store shrink and fresh-produce/dairy spoilage systematically outpaced traditional grocery rates, wiping out thin 15–25% grocery gross margins alongside steep urban rent and labor. ([source](https://startups.rip/company/racer))

### `OPS-160` — hyper_perishable_last_mile_waste (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate vertically integrated local kitchens with hyper-perishable prepared-meal inventory before achieving dense neighborhood route drop density
- **WHEN:** Running vertically integrated fresh prepared-meal delivery with multi-day shelf-life limits and dedicated local kitchens
- **WHY:** Fresh cooked dishes spoil within days if demand forecasts miss, turning unsold prep into 100% COGS write-offs, while low stops-per-driver-hour prevent last-mile delivery fees from covering local kitchen rent and chef labor.
- **PROOF:** Munchery raised >$120M in VC funding (Menlo Ventures, Greycroft) before abruptly shutting down in January 2019 with <24 hours' notice, owing millions to suppliers and stranding prepaid subscription holders due to severe daily food waste, kitchen labor overhead, and sparse last-mile routing. ([source](https://www.library.hbs.edu/working-knowledge/how-to-recover-gracefully-after-shutting-down-your-startup))

### `OPS-164` — drop_and_hook_trailer_overhang (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale leased drop-and-hook trailer pools inside a venture-backed digital brokerage without take-or-pay shipper asset commitments.
- **WHEN:** Adding leased physical trailers and drop-and-hook pools to win enterprise shipper tiers and differentiate from pure spot brokers.
- **WHY:** Pure brokerage carries zero idle-asset cost when volume drops, whereas leased trailer pools convert variable-cost intermediation into rigid daily lease, yard storage, insurance, and empty repositioning expenses that accelerate cash burn precisely when utilization falls.
- **PROOF:** Although Convoy Go and Automated Reloads reduced empty miles for participating users to ~19% (vs. ~35% industry average), daily trailer lease, yard, insurance, and maintenance costs became a massive liquidity anchor during the 2022–2023 downturn per FreightWaves' postmortem. ([source](https://www.freightwaves.com/news/death-from-overfunding-an-obituary-for-convoy))

### `OPS-167` — 3pl_merchant_minimum_erosion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT onboard long-tail DTC fulfillment merchants on pure pay-as-you-go storage and pick-pack pricing without enforceable monthly billing minimums.
- **WHEN:** Operating multi-client e-commerce 3PL warehouses targeting fast logo acquisition among emerging direct-to-consumer brands.
- **WHY:** Low-velocity SKUs consume fixed warehouse slotting, WMS integration labor, and account support regardless of order volume; without monthly minimums, merchant slowdowns convert profitable bays into fixed-overhead deadweight that cannot cover lease and labor floors.
- **PROOF:** Following post-pandemic destocking and cash-burn pressure (including mid-2022 layoffs of ~8% at Stord), cloud 3PLs restructured contracts to sharply raise monthly minimum volume commitments, storage minimums, and implementation fees to purge unprofitable small DTC accounts. ([source](https://www.supplychaindive.com/news/flexport-fulfillment-minimum-fee-2026-increase/757128/))

### `OPS-172` — retail_code_life_dock_rejection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept co-packer MOQs exceeding 25%-33% of guaranteed quarterly sell-through when shipping into grocery DCs or club stores.
- **WHEN:** Producing shelf-stable or perishable CPG food/beverage lots for big-box clubs, national supermarkets, or export channels with automated receiving gates.
- **WHY:** Manufacturer warehousing, primary freight, and DC queue dwell routinely burn 40%-60% of a product's code life before delivery; falling even days short of 66.7%-75% remaining life triggers instant dock rejection and 40%-60% closeout liquidation losses.
- **PROOF:** Club stores (e.g., Costco) enforce 2/3 (66.7%) remaining shelf-life rules and strict grocers/exporters enforce 75%-80% gates at dock; rejected or aged loads liquidate at 40%-60% losses. ([source](https://www.mulgogitrade.com/shelf-life-management-75-percent-rule-food-import/))

### `OPS-183` — carshare_utilization_parking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale free-floating or station-based urban car-sharing fleets on the "privately owned cars sit idle 95% of the time" utilization thesis without subsidized municipal curb rights.
- **WHEN:** When sizing unit economics, garage leases, and fleet density for urban car-sharing networks.
- **WHY:** Commercial fleet operators cannot store idle vehicles for free on residential driveways; one-way demand asymmetry clumps cars in low-demand zones overnight while commercial garage leases and municipal parking fines scale with fleet size, destroying utilization margins.
- **PROOF:** Car2Go (Share Now) exited North America, BlueIndy shut down in Indianapolis, Revel scaled back urban mobility, and Zipcar 10-K filings highlight fixed leased parking-space overhead and fleet utilization sensitivity against depreciation and maintenance. ([source](https://www.sec.gov/Archives/edgar/data/1131457/000119312512107248/d263579d10k.htm))

### `OPS-190` — logistics_event_semantics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse an overloaded timestamp field across suppliers, carriers, and distribution centers without strict state-transition semantics
- **WHEN:** Integrating greenfield ERP, warehouse management, and vendor EDI feeds under compressed rollout deadlines
- **WHY:** If upstream senders log a timestamp as dispatched-to-DC while downstream planners read it as received-and-put-away, allocation engines schedule store shipments against phantom stock not yet on the dock, triggering dock gridlock and store stockouts.
- **PROOF:** ZDNet's Target Canada investigation (Feb 11, 2016) documented the "in-DC" date being interpreted inconsistently as vendor ship-to-DC date versus physical arrival in the DC, compounding phantom inventory and warehouse overflow across 124-133 stores. ([source](https://www.zdnet.com/article/billion-dollar-failures-how-bad-decisions-and-poor-it-killed-target-canada/))

### `OPS-194` — demand_forecasting_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER replace advance retailer-committed order books with statistical demand-extrapolation engines on long-lead seasonal or hype-driven SKUs
- **WHEN:** Deploying predictive demand-planning software for product lines with 9-month manufacturing lead times and pre-committed retailer futures orders
- **WHY:** Historical statistical extrapolation misreads regime shifts and hype cycles, locking overseas factories into excess runs of weak SKUs while starving flagship launches months before retail sell-through can correct production.
- **PROOF:** In June 2000 (CIO.com, Jun 15, 2004), Nike's $40M+ i2 demand planner over-ordered slow sellers like Air Garnett and under-ordered Air Jordans, wiping out >$100M in sales, cutting Q3 earnings ~28%, dropping Nike's stock 19.8%, and forcing Nike back to order-grounded SAP ERP for sneakers. ([source](https://www.cio.com/article/264637/enterprise-resource-planning-nike-rebounds-how-nike-recovered-from-its-supply-chain-disaster.html))

### `OPS-195` — downstream_buffer_depletion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on downstream dealer-lot or regional distributor stock as an informal buffer when upstream chip lead times pass 15 weeks.
- **WHEN:** Forecasting retail and assembly continuity while upstream component lead times are actively stretching
- **WHY:** Channel inventory drains silently behind fixed factory schedules; once dealer lots empty, there is zero residual cushion left in the pipeline, triggering abrupt price spikes and showroom starvation before re-orders clear the fab.
- **PROOF:** 2021 North American Auto Chip Shortage (Ontario Trucking Association / AlixPartners & Cox Automotive, Sept 2021): chip order lead times hit a record 21 weeks, U.S. average vehicle prices hit $43,355 in Aug 2021, and dealers rented cars just to display in showrooms as lost output hit 7.7M units ($210B). ([source](https://ontruck.org/worsening-chip-woes-to-cost-vehicle-makers-210-billion/))

### `OPS-197` — geographic_concentration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a brief precursor disruption at a geographically clustered Tier-3/4 fab as benign once normal shipment cadence briefly resumes.
- **WHEN:** Post-incident review after a short-lived earthquake, grid fault, or weather outage at a single-source upstream plant
- **WHY:** Precursor outages silently strip away whatever safety stock existed in the channel; when a second shock hits the same vulnerable cluster weeks later, inventories hit zero instantaneously with no buffer left to absorb the restart lag.
- **PROOF:** Feb–March 2021 Renesas Naka Crisis (EcoComityChain): a Feb 2021 earthquake halted Naka production for 3 days in a region holding >75% of chip output, depleting safety stocks one month before the March 19 fire destroyed 23 machines and triggered a 3+ month halt. ([source](https://www.ecocomitychain.ai/resources/renesas-case/))

### `OPS-198` — escalation_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for formal supplier notice to escalate to executives when automated shipment telemetry flags unannounced delivery anomalies.
- **WHEN:** Operating cross-tier procurement monitoring and supplier-issue escalation channels in hierarchical organizations
- **WHY:** In punitive cultures, middle managers conceal bad supplier news hoping delays will self-resolve; every week spent waiting turns a survivable spot-market scramble into total competitor capture of backup supply.
- **PROOF:** March 2000 Philips Albuquerque Fire (Navo24 / NC State): Nokia's systems flagged delayed Philips shipments before Philips called on March 20, securing 1M chips each on 5-day lead times from Japan/U.S.; Ericsson staff hid the delay for weeks fearing reprimand, leaving zero spare supply. ([source](https://navo24.com/blog/supply-chain-resilience-what-nokia-had-and-ericsson-lacked/))

### `OPS-199` — subtier_fastener_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold demand forecasts or aggressively squeeze margins on low-unit-cost specialized fasteners during cyclical production ramps.
- **WHEN:** Managing C-class hardware, aerospace fasteners, or commodity fittings across a multi-tier assembly ramp
- **WHY:** Trivial-cost fasteners cannot be substituted without airworthiness certification; when poorly forecasted or margin-squeezed, fastener makers deprioritize orders, stranding multi-million-dollar airframes on the final assembly line over pennies of hardware.
- **PROOF:** Boeing 787 Fastener Shortage Postmortem (Whitehorn Capital / EXSYN): Boeing's inability to forecast cyclical aerospace fastener demand caused an industry shortage projected from 2007 to 2012, directly triggering a 3-month delay (Sept 2007) and a 6-month delay (Nov 2008) over missing/misinstalled fasteners. ([source](https://www.whitehorncapital.com/whitehorn-blog/outsourcing-the-dreamliner))

### `OPS-034` — aviation_accidents (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold a 'minimum fuel' or abnormal-system advisory from ATC when weather, icing, or vector delays threaten fuel reserves.
- **WHEN:** IFR operations in icing, heavy traffic, or prolonged vectoring when fuel margins approach legal reserves or abnormal gear/system issues arise.
- **WHY:** Pilots who stay silent to avoid formal 'emergency' paperwork forfeit ATC's workload-shedding, supervisor support, and priority-vectoring mechanisms, allowing routine holding or adverse vectors to erode remaining fuel below diversion minimums.
- **PROOF:** Declaring 'minimum fuel' during Christmas-rush icing delays triggered US ATC's unilateral emergency-handling authority—prompting an immediate handoff from Baltimore Approach to superior Dulles radar, supervisor assistance, and priority routing with zero further delays, landing 27 minutes above IFR night-diversion minimums. ([source](https://aviation.stackexchange.com/a/57754))

### `OPS-082` — firmware_vulnerability_auditing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT audit SOHO device firmware for kernel vulnerabilities solely by extracting the Linux version string and mapping CVEs by version number.
- **WHEN:** Auditing heavily customized vendor Linux kernels shipped inside SOHO router or IP-camera firmware images.
- **WHY:** SOHO firmware kernels are heavily customized, so simple version-number extraction cannot distinguish which anticipated CVEs actually exist in the shipped kernel; verifying real exposure requires code-level template-based CVE detection against GPL source releases.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — audited >900 firmwares across 306 SOHO devices via template-based CVE detection on GPL source releases. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-134` — commercial_truck_route_navigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on a consumer smartphone GPS for commercial truck routing instead of a trucker GPS and pre-trip route planning.
- **WHEN:** When navigating a full-length tractor-trailer through unfamiliar streets, intersections, or tight customer approaches.
- **WHY:** Phone car-routing apps direct 18-wheelers down restricted turns and tight corners with no room to maneuver, forcing drivers into impossible backing situations where trailers run over stop signs and street infrastructure.
- **PROOF:** Bonehead Truckers (Vol. 11) shows a Swift driver wedged at an intersection knocking over a stop sign after following phone GPS without trip planning or a trucker GPS. ([source](https://www.youtube.com/watch?v=LhjO6oHyZmU))

### `OPS-159` — combinatorial_kitting_error_multiplier (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expand weekly meal-kit recipe counts without gating ingredient-SKU proliferation and inline weight-check validation on manual kitting lines
- **WHEN:** Expanding weekly recipe/SKU options on manual pick-and-pass cold-chain assembly lines
- **WHY:** Every added recipe multiplies discrete perishable components on the packing line, driving down worker pick throughput and spiking human mis-picks; unlike single-item e-commerce, one missing sauce or protein ruins an entire dinner and forces full-box credits plus perishable waste.
- **PROOF:** Manual person-to-goods meal-kit lines max out at ~80-100 units/hour across rotating perishable SKUs; omitting a single spice packet or protein triggers full-meal/box customer refunds and destroys projected LTV on cohorts already underwater in Month 1. ([source](https://www.nanofulfillment.com/how-to-efficiently-automate-your-meal-kitting-operations))

### `OPS-166` — strategic_theft_carrier_vetting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on automated FMCSA active-authority and insurance-certificate database checks to clear carriers for high-value freight.
- **WHEN:** Onboarding carriers and dispatching pickup release numbers on open freight marketplaces or high-value lanes.
- **WHY:** Organized strategic theft rings hijack legitimate carriers' active USDOT/MC numbers via spoofed domains and VOIP phones or spin up chameleon authorities, passing every static FMCSA/COI check to legally obtain pickup codes and vanish with the cargo.
- **PROOF:** CargoNet recorded 3,625 cargo theft incidents in 2024 (+27% YoY) with ~$455M in estimated losses (and $202,364 average theft value, rising toward ~$725M in 2025), driven by strategic theft—identity spoofing, fictitious pickups, and double-brokering—representing roughly one-third of all cargo crime. ([source](https://www.travelers.com/resources/business-topics/supply-chain-management/strategic-cargo-theft))

### `OPS-171` — detention_lumper_accessorial_leakage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER approve or disburse carrier detention or lumper payouts without simultaneously capturing shipper-mandated timestamp, geofence, and receipt proof.
- **WHEN:** Paying immediate driver detention, layover, or warehouse lumper fees to release freight on behalf of enterprise shippers.
- **WHY:** Brokers pay carriers immediately under operational pressure to keep freight moving, yet shippers strictly enforce 24-hour pre-notification, signed BOL in/out timestamps, and receipt rules; any missing proof converts a pass-through fee into a 100% net-margin write-off weeks later.
- **PROOF:** Brokerage working-capital analyses (Navix, FreightWaves) document that unverified or late-submitted detention and lumper charges fail shipper audit windows, forcing brokers to absorb carrier-paid accessorials directly out of thin net margins while inflating DSO. ([source](https://www.navix.io/the-importance-of-dso-for-3pls-and-freight-brokers/))

### `OPS-173` — pharma_wholesaler_chargebacks (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume wholesale supply access is secure for a pharmacy or clinic without auditing manufacturer chargeback validation against DEA SOM flags.
- **WHEN:** Sourcing contracted pharmaceuticals through a wholesale distributor while dispensing controlled substances or high-volume specialty drugs.
- **WHY:** Wholesalers buy at WAC and bill manufacturers via chargebacks to fund discounted customer pricing; if a buyer trips a suspicious-order threshold, manufacturers can refuse to honor chargebacks for that account—severing regular wholesale supply overnight.
- **PROOF:** Post-settlement compliance regimes tie distributor chargeback validation to DEA Suspicious Order Monitoring (SOM) data; when a buyer triggers SOM thresholds, manufacturers can refuse chargebacks, abruptly cutting off wholesale purchases. ([source](https://www.frierlevitt.com/articles/pharmacy-alert-controlled-substance-chargeback-purchase-restrictions-by-wholesalers-manufacturers-and-other-trading-partners/))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `OPS-045` — aviation_human_factors (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT replace all-uppercase lettering with mixed-case text on compact cockpit displays and instrument labels dominated by short abbreviations.
- **WHEN:** When designing cockpit instrument bezels, glass-cockpit symbology, or terse control labels (e.g., ALT, HDG, NO STEP) constrained by small bounding boxes.
- **WHY:** Mixed-case typography gains reading speed from whole-word shape recognition in natural-language prose, which provides no benefit for short opaque abbreviations that pilots read as discrete symbols; meanwhile, reserving vertical space for ascenders and descenders forces mixed-case characters to roughly half the height of uniform-height capitals in the same panel footprint, degrading legibility at cockpit viewing distances.
- **PROOF:** 'Capitals are fixed height and allow for twice larger letters (thus more readable) within the same amount of space... Mixed case has superior readability for natural English, but the language used in aviation is a specific lingo with heavy use of abbreviations. The word-recognition advantage you use reading this post would not initially work in reading "ALT" or "HDG".' ([source](https://aviation.stackexchange.com/a/72502))

### `OPS-044` — aviation_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design primary cockpit flight instruments or night-mode displays as dark markings on bright white backgrounds.
- **WHEN:** Flight-deck analog dial and digital display design operating across both harsh direct-sunlight shadows and dark night-flight conditions.
- **WHY:** Strong cockpit shadows cast across a white dial face obscure black hands and numerals in daylight, while illuminating a white background at night emits excessive ambient glow that breaks the pilot's scotopic night-vision adaptation to outside terrain and traffic.
- **PROOF:** Cockpit instrument standardization since 1937/1939 uses white-on-black dials on dull black/matte-grey panels because inverted white faces suffer daylight shadow washout and excessive red/white electroluminescent or reflective glow at night, ruining outside dark adaptation. ([source](https://aviation.stackexchange.com/a/51875))

### `OPS-046` — hub_sort_labor_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not pay hub-and-spoke night-sort workers strictly by the hour and rely on moral persuasion when network integrity requires finishing the entire shift rapidly.
- **WHEN:** Operating a time-critical central sorting operation where every nightly batch must finish before outbound dispatch deadlines and hourly wages reward slower completion.
- **WHY:** Hourly pay creates a direct financial incentive for workers to stretch the shift for extra wages; moral appeals cannot override economic reinforcement, delaying the entire downstream delivery network until incentives reward shift completion.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Federal Express failed to clear its nightly central package sort on time despite moral persuasion while paying night workers by the hour, and only solved the breakdown when it switched to paying by the shift. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `OPS-149` — private_fleet_surveillance_tradeoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enter a high-paying W-2 corporate private fleet expecting traditional open-road autonomy without continuous electronic tracking, dash-cam surveillance, and strict pre-trip compliance oversight.
- **WHEN:** Transitioning from independent or lightly supervised trucking into a structured corporate private fleet such as Walmart's.
- **WHY:** Large private fleets trade competitive pay and 5-on/2-off predictability for tight operational control—including tracking tablets across 9,000 trucks, dash cams, and close pre-trip monitoring—causing rapid burnout and friction for drivers expecting hands-off independence.
- **PROOF:** Wendover Productions ("How the Trucking Industry Got So Terrible"): documents Walmart installing tracking tablets in 9,000 trucks in 2022 alongside dash cams and suspected pre-trip monitoring, creating privacy and micromanagement tension despite six-figure earning potential. ([source](https://www.youtube.com/watch?v=yIZRffLA294))
