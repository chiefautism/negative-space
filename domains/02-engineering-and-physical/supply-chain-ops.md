# Supply Chain & Logistics Operations (`97` constraints)

> Cascading failures, JIT fragility, human factors, CRM & single points of failure  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (53)

### `OPS-003` — aviation_accidents (`PRIMARY`)
- **DON'T:** DO NOT abandon deep-ocean blackbox recovery searches solely on the assumption that multi-year saltwater immersion has rusted away the recorder data.
- **WHEN:** Deep-sea aircraft crash investigations (around 5 km depth) years after impact, such as AF447 or MH370.
- **WHY:** Applying shallow-water corrosion intuition to abyssal depths ignores oxygen depletion and near-freezing water temperatures that starve electrochemical oxidation, allowing solid-state recorder modules to survive intact for years.
- **PROOF:** Air France 447 flight recorders yielded complete accident data after spending two years on the ocean floor; at ~5 km depth, sharply lower temperatures and depleted dissolved oxygen suppress oxidative rusting, leaving only slow anaerobic bacterial sulfide corrosion. ([source](https://aviation.stackexchange.com/a/65774))

### `OPS-004` — aviation_accidents (`PRIMARY`)
- **DON'T:** DO NOT allow repetitive ATC radio inquiries to pull crew attention away from flying and diagnosing an aircraft-control or fire emergency.
- **WHEN:** In-flight loss-of-control or cockpit-fire emergencies while ATC repeatedly requests status updates over the radio.
- **WHY:** Controllers keep asking questions to manage sector traffic, saturating crew working memory and displacing internal CRM fault diagnosis and primary flight-path control during the seconds when physical recovery is still possible.
- **PROOF:** LNI610 FDR/CVR evidence showed distractive ATC communication while the crew lacked aircraft control instead of diagnosing the fault internally (violating 'aviate - navigate - communicate'), echoed by cockpit-fire incidents where repeated ATC questioning distracted pilots from emergency checklists. ([source](https://aviation.stackexchange.com/a/57754))

### `OPS-005` — aviation_accidents (`PRIMARY`)
- **DON'T:** DO NOT assume standard sequenced canopy-then-seat ejection timing remains collision-free during an aerodynamic flat spin.
- **WHEN:** Ejection from tandem-seat tactical aircraft (e.g., F-14) experiencing an aerodynamic flat spin.
- **WHY:** Ejection pyrotechnic timing is calibrated for forward airflow clearing the canopy rapidly; flat-spin low-pressure wake stalls the canopy directly in the vertical ejection corridor just long enough for the rear seat's rocket firing to intersect it.
- **PROOF:** In F-14 flat spins, a low-pressure wake above the fuselage stalls the jettisoned canopy so it bobbles for an extra few hundredths of a second over the cockpit, disrupting the canopy -> rear-seat -> front-seat timing sequence and causing the rear-seat occupant to strike the canopy (real Navy incident depicted in Top Gun). ([source](https://aviation.stackexchange.com/a/12828))

### `OPS-006` — aviation_aerodynamics (`PRIMARY`)
- **DON'T:** DO NOT fly an uncoordinated turn or maintain straight-flight stall/best-glide speeds when executing an engine-out turnback.
- **WHEN:** During a steep (~45° bank) gliding turnback following engine failure in a single-engine aircraft.
- **WHY:** Banking increases aerodynamic load factor, raising both stall speed and optimal angle-of-attack glide speed by ~19% at 45° bank while increasing sink rate by ~41% over a straight glide; holding straight-flight speeds or flying uncoordinated induces excessive drag, rapid altitude loss, or an accelerated stall near the ground.
- **PROOF:** Aerodynamic turnback derivation: 'Calculating best glide rate turn leads to bank angle should be around 45°, speed should be about 19% higher to maintain best glide angle of attack and about 41% higher rate of descent than in straight glide... stall speed (which is also 19% higher than in straight flight)... coordinated turn; uncoordinated turn is always worse.' ([source](https://aviation.stackexchange.com/a/857))

### `OPS-007` — aviation_aerodynamics (`PRIMARY`)
- **DON'T:** DO NOT attempt a 180-degree engine-out turnback to the runway without sufficient altitude and climb-to-sink performance margin, especially at high true airspeeds.
- **WHEN:** After engine failure during climb-out in a single-engine aircraft, where true airspeed (which rises with altitude for a fixed indicated speed) dictates turn diameter.
- **WHY:** Turn radius grows quadratically with true airspeed (spanning ~0.42 nm at 60 kt, ~1.4 nm at 110 kt, and ~3 nm at 160 kt); if the aircraft's climb rate did not exceed its banked glide descent rate (+41% sink at 45° bank) long enough to accumulate altitude above the multi-mile turn path, the glide intersects terrain before reaching the runway.
- **PROOF:** Turnback kinematics: 'At 110 knots (true speed, not indicated) the turn will take about 1.4 nm, at 160 knots it will already be about 3 nm. At 60 knots it will only be 0.42 nm... the plane needs to have sufficient power to climb faster than it will descend in the glide and you have to be high enough.' ([source](https://aviation.stackexchange.com/a/857))

### `OPS-010` — aviation_flight_operations (`PRIMARY`)
- **DON'T:** DO NOT leave the autopilot engaged or spend critical seconds diagnosing automation behavior once an abnormal flight emergency begins.
- **WHEN:** Immediately upon a severe abnormal failure—especially at low altitude right after takeoff (such as US1549's dual engine failure)—where time and energy margins are minimal.
- **WHY:** Investigating unexpected automation mode transitions consumes scarce seconds when altitude is insufficient even to finish standard failure checklists; disconnecting the autopilot promptly lets the pilot fly directly within flight-envelope protections instead of fighting or debugging automation state.
- **PROOF:** US Airways Flight 1549 analysis: 'The autopilot is great for use in normal situations. However, as soon as anything is going wrong, the pilot should take control of the plane. You do not want to take time to figure out "what's it doing now" in a difficult situation.' ([source](https://aviation.stackexchange.com/a/2707))

### `OPS-011` — aviation_human_factors (`PRIMARY`)
- **DON'T:** DO NOT rely on unsupported 5-DoF arm-position deflection for primary flight controls inside high-G fighter cockpits.
- **WHEN:** High-G combat maneuvering (up to 9G) and severe cockpit turbulence where control precision must be maintained under heavy load factors.
- **WHY:** Human muscle-tone proprioception across a 5-DoF arm has poor unassisted positional accuracy, and under 9G loads or turbulence an unstabilized arm moving a position-deflecting stick is physically grabbed by G-forces, injecting involuntary control deflections.
- **PROOF:** F-16 pilots sustain up to 9G maneuvers using an inclined seat, two adjustable forearm rests, and a force-sensing side-stick because the 5-DoF arm accumulates serial proprioceptive position errors whereas finger skin force sensors provide precise feedback without arm movement. ([source](https://aviation.stackexchange.com/a/68280))

### `OPS-016` — aviation_safety (`PRIMARY`)
- **DON'T:** DO NOT design commercial passenger aircraft fuselages as rigid, impact-proof structures expecting occupants to survive high-speed collisions.
- **WHEN:** High-speed commercial aircraft impact regimes (up to Mach 0.85) against rigid terrain or structures where stopping distance is severely constrained.
- **WHY:** Kinetic energy scales with velocity squared while human physiological deceleration tolerance drops sharply with duration; an unyielding fuselage transmits lethal peak g-forces and sustained deceleration directly to passengers rather than dissipating energy over survivable stopping distances.
- **PROOF:** Eiband diagrams show human deceleration tolerance is limited to 40 g for 0.1 s and 10 g for >1 s; by E = mv^2/2 = mas, stopping at 10 g (98.0665 m/s^2) requires s = v^2/(2a)—already 4.6 m at 30 m/s—whereas a Mach 0.85 crash provides nowhere near the required deceleration distance, leaving occupants dead inside an intact hull. ([source](https://aviation.stackexchange.com/a/16553))

### `OPS-017` — aviation_safety (`PRIMARY`)
- **DON'T:** DO NOT equip commercial airliners with break-apart explosive separation systems and whole-section recovery parachutes.
- **WHEN:** Commercial transport aircraft structural design and low-altitude takeoff/approach/landing phases below 1,000 feet AGL.
- **WHY:** Massive parachute weight and volume crush payload capacity and demand crane-equipped hangar maintenance, fuselage-lining explosives create unacceptable hazards, and large canopies need long deployment altitudes/times that only exist in cruise—the flight phase with the lowest accident rate.
- **PROOF:** Space Shuttle booster chutes weigh 990 kg each (3 required) plus a 550 kg drogue chute and pilot chute, require a crane and empty hangar for repacking, necessitate lining the airliner with explosives for orderly breakup, and remain useless below 1,000 ft AGL where most accidents occur. ([source](https://aviation.stackexchange.com/a/9245))

### `OPS-018` — aviation_safety (`PRIMARY`)
- **DON'T:** NEVER volunteer incident details on a post-landing FAA or ATC phone call before consulting aviation legal counsel or AOPA legal services.
- **WHEN:** Immediately after landing following an inadvertent controlled-airspace incursion (e.g., entering Class B without clearance) when ATC issues a phone number to call.
- **WHY:** Unprotected admissions made directly to FAA personnel during the post-landing call can be used as evidence in certificate enforcement actions, bypassing the statutory enforcement-immunity protections designed into ASRS self-reporting.
- **PROOF:** Following an inadvertent Class B airspace incursion, volunteering explanations on the controller-provided FAA phone line exposes the pilot to enforcement action, whereas filing an Aviation Safety Reporting System (ASRS) report bars the FAA from using submitted details against the pilot in enforcement proceedings. ([source](https://aviation.stackexchange.com/a/11))

### `OPS-019` — aviation_safety (`PRIMARY`)
- **DON'T:** DO NOT assume passengers or crew can depressurize a commercial airliner and open cabin doors for an in-flight parachute bailout.
- **WHEN:** Pressurized commercial transport aircraft operating at high airspeed or above 12,000 feet altitude during an in-flight emergency.
- **WHY:** Dynamic airflow pressure physically pins forward-swinging doors shut even without cabin pressure, blowing doors off with explosives prevents orderly exits, and depressurizing above 12,000 ft incapacitates unmasked passengers before exit—while any aircraft controllable down below 12,000 ft does not need parachutes.
- **PROOF:** Pressurized airliner plug doors lock shut under differential pressure, forward-swinging doors cannot be pushed open against airflow at 5x thunderstorm wind speeds even after depressurization, and depressurizing above 12,000 ft causes rapid passenger unconsciousness from hypoxia. ([source](https://aviation.stackexchange.com/a/2223))

### `OPS-020` — aviation_safety (`PRIMARY`)
- **DON'T:** DO NOT issue emergency parachutes—especially steerable ram-air canopies—to untrained commercial passengers for bailouts from unstable or crippled airliners.
- **WHEN:** High-speed or spinning/unstable multi-engine transport emergencies involving untrained civilian passengers wearing street clothes.
- **WHY:** Aerodynamic shear and centrifugal spin forces throw exiting passengers into the tail or wing surfaces, exposed skin and street clothing fail in sub-zero high-speed air, and lack of canopy-flight training turns landing flare/steering of ram-air parachutes into high-impact ground injuries.
- **PROOF:** Exiting a spinning airliner without specialized jump doors and handles hurls jumpers away from the axis of rotation into airframe structures; high-speed slipstream shreds street clothes in freezing air; and untrained jumpers injure themselves landing modern steerable ram-air canopies. ([source](https://aviation.stackexchange.com/a/2223))

### `OPS-021` — aviation_safety (`PRIMARY`)
- **DON'T:** NEVER open an aircraft cabin door upon gate arrival without first disarming the escape slide and verifying the external armed indicator is cleared.
- **WHEN:** Commercial aircraft gate arrival, jetbridge docking, and ground-crew door servicing immediately after flight.
- **WHY:** Because the armed girt bar mechanically couples door travel to slide-pack extraction, opening the door from either inside or outside triggers instantaneous explosive inflation against ground personnel, stairs, or boarding bridges.
- **PROOF:** Arming a door latches the slide's girt bar to floor/sill brackets so opening the door immediately yanks the slide pack from its bustle and inflates it into the jetbridge or apron; orange/yellow window tape is placed/removed during arrival crosschecks to warn ground staff. ([source](https://aviation.stackexchange.com/a/12954))

### `OPS-022` — aviation_safety (`PRIMARY`)
- **DON'T:** NEVER place or handle unsealed liquids (coffee, water, sugared beverages) over cockpit switch panels, pedestals, or avionics.
- **WHEN:** Normal and abnormal flight-deck operations in transport aircraft whose cockpit switches and avionics panels are not fully waterproof.
- **WHY:** Because cockpit switches and electronics lack full hermetic sealing, liquid ingress causes immediate electrical shorts in flight-critical actuators (uncommanded trim, yaw damper faults, comm failure) as well as delayed conductive/thermal smoke on subsequent flights from dried sugar/coffee residue.
- **PROOF:** Transport Accident Investigation Commission (NZ) cases document a Boeing 707 crash killing 3 after water on the autopilot panel rotated stabilizer trim; a B720 Dutch roll from a coffee-shorted yaw damper; a B737 with latent cockpit smoke from coffee/sugar; and comms-loss/smoke diversions on an A330 and other jets. ([source](https://aviation.stackexchange.com/a/13535))

### `OPS-025` — aviation_training_safety (`PRIMARY`)
- **DON'T:** DO NOT rely solely on written manual guidance for rare catastrophic emergencies (such as water ditching) while omitting practical scenarios from simulator training.
- **WHEN:** When designing pilot training curricula and standard operating procedures for low-probability, time-compressed emergencies where full checklists cannot be completed before impact.
- **WHY:** Unrehearsed manual prose provides no practiced motor memory or pre-calibrated triage shortcuts under extreme time compression, forcing crews to improvise trade-offs mid-crisis when sequential checklists cannot be finished in the available altitude.
- **PROOF:** NTSB US1549 findings: 'Since the incident occurred at such a low altitude right after takeoff, they didn't have time to complete all of the steps... The report also discusses in section 1.17.3.2 the ditching training the pilots received. There was guidance in the manual, but no specific scenarios included in their simulator training.' ([source](https://aviation.stackexchange.com/a/2707))

### `OPS-026` — frozen_cold_chain_pathogen_persistence (`PRIMARY`)
- **DON'T:** Do NOT rely on "Keep Frozen / Perishable" cold-chain storage of assembled sandwiches to mitigate Listeria monocytogenes contamination from outsourced bakery components.
- **WHEN:** Manufacturing and distributing individually wrapped frozen breakfast sandwiches in multi-unit wholesale cases for retail or cafe chains.
- **WHY:** Freezing halts bacterial proliferation during storage and transit but does not kill Listeria monocytogenes; viable pathogens survive frozen distribution and pose an acute Class I listeriosis risk if thawed or unevenly warmed at the point of service.
- **PROOF:** FDA Food Recall H-0247-2027 (Class I): SK Food Group recalled 24-count cases of "Keep Frozen / Perishable" Aroma Joe's Sausage Egg and Cheddar Cheese on Buttermilk Biscuit (Item #7093747, UPC 1024683900379) after the supplier recalled the biscuits for potential Listeria monocytogenes contamination. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0247-2027))

### `OPS-031` — multilateral_supply_chain_clearing (`PRIMARY`)
- **DON'T:** Do not apply standard two-sided double-auction rules directly to multilateral supply-chain markets involving buyers, multiple sellers, transporters, and mediators without redefining competition as external competition and multilateral trade reduction.
- **WHEN:** Clearing markets where each valid trade requires coordinating more than two agent roles (e.g., buyers, heterogeneous sellers, transporters, and mediators).
- **WHY:** Two-sided double-auction pricing assumes every trade set has strictly one buyer and one seller; applying it without external competition and multi-category trade reduction breaks strong budget balance or truthfulness across multi-party trade chains.
- **PROOF:** arXiv:1911.08094v2 ("Strongly Budget Balanced Auctions for Multi-Sided Markets") generalizes Segal-Halevi et al. (2016) from buyer-seller pairs to arbitrary multi-category trade sets using external competition, multilateral trade reduction, and multiple ascending prices to preserve obvious truthfulness and strong budget balance. ([source](http://arxiv.org/abs/1911.08094v2))

### `OPS-048` — charter_anchorage_demurrage (`PRIMARY`)
- **DON'T:** NEVER omit a specific loading anchorage in a voyage charter-party if you expect to withhold demurrage when the master shifts offshore.
- **WHEN:** When a chartered vessel loads cargo at an open harbor or roadstead without a designated anchorage specified in the charter-party.
- **WHY:** Absent an agreed anchorage clause or proof of intent to delay or unfitness, the master enjoys a legal presumption that he best knows where to anchor for vessel safety, so moving a quarter-mile farther from shore and slowing loading still entitles the shipowner to full demurrage.
- **PROOF:** Three Hundred & Ninety-Three Tons of Guano (S.D.N.Y. 1873): master shifted guano-loading vessel a quarter-mile offshore at Surrano Cay for safety; court awarded four days' disputed demurrage to shipowners. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-049` — rail_consignee_demurrage (`PRIMARY`)
- **DON'T:** NEVER list a third-party transloader or warehouseman as the sole consignee on a rail bill of lading unless they accept demurrage risk.
- **WHEN:** When a transloader, pier operator, or warehouse receives inbound railcars on behalf of cargo owners without being a party to the rail transportation contract.
- **WHY:** Under the Interstate Commerce Commission Termination Act consignee-agent provision, 49 U.S.C. § 10743(a)(1), an entity named on the bill of lading as sole consignee is presumptively liable by statute for railcar unloading demurrage regardless of lack of privity to the underlying freight contract.
- **PROOF:** CSX Transportation Co. v. Novolog Bucks County, 502 F.3d 247 (3d Cir. 2007): Third Circuit held transloader named as sole consignee on inbound steel railcars was presumptively liable under 49 U.S.C. § 10743(a)(1) despite not signing the rail contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-050` — express_discharge_lighterage (`PRIMARY`)
- **DON'T:** NEVER sign an exception-free bill of lading requiring immediate continuous receipt or lighterage if port lighters face sovereign disruption.
- **WHEN:** When a bill of lading includes an unqualified express covenant to receive cargo immediately upon readiness or discharge into lighters at consignee's risk and expense.
- **WHY:** Unlike an implied obligation to receive within a reasonable time, an unconditional express covenant eliminates force-majeure defenses for port-wide lighter shortages—even when caused by acts of a foreign government—leaving the contracting party strictly liable for discharge detention.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Clause VI required immediate continuous receipt or lightering at Takao and Keelung; lack of lighters caused by Japanese government acts did not excuse an 18-day delay. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-051` — shipper_consignee_default_liability (`PRIMARY`)
- **DON'T:** NEVER assume a bill-of-lading clause placing discharge and lighterage at the consignee's risk shields the shipper from detention liability.
- **WHEN:** When a shipper executes a bill of lading containing an express covenant that the consignee will receive cargo immediately and continuously upon vessel readiness.
- **WHY:** Because the shipper is a direct contracting party to the bill of lading, a consignee's failure to receive cargo continuously or provide lighters constitutes a breach by the shipper itself, making the shipper directly liable to the charterer or carrier for detention damages.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Second Circuit held respondents, as shippers and parties to the bills of lading, liable for the 18-day discharge delay despite Clause VI assigning lighterage risk and expense to consignees. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-052` — unliquidated_demurrage_valuation (`PRIMARY`)
- **DON'T:** NEVER compute unliquidated detention damages by prorating net voyage profit across normal voyage days when no demurrage rate is fixed.
- **WHEN:** When a bill of lading or charter-party omits a stipulated daily demurrage rate and the carrier or charterer seeks damages in the nature of demurrage for delay.
- **WHY:** Dividing net voyage profit by planned no-delay voyage days and multiplying by delay days undercompensates the vessel operator because it excludes ongoing fixed and operating expenses necessarily incurred while the vessel sits idle during detention.
- **PROOF:** Tweedie Trading Co. v. Strong & Trowbridge Co. (2d Cir. 1912): Second Circuit rejected the District Court's $588.96 award based on prorated net voyage profit over 18 delay days because it allowed nothing for vessel expenses. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-053` — lay_days_estoppel (`PRIMARY`)
- **DON'T:** NEVER tender partial cargo and accept bills of lading before all ship hatches are ready if you intend to contest early lay-day commencement.
- **WHEN:** When a voyage charter grants fixed working lay days for loading and the vessel is not yet prepared to receive cargo at every hatch.
- **WHY:** Furnishing partial cargo and demanding and receiving bills of lading on an earlier date for the charterer's own commercial advantage estops the charterer from later claiming that loading lay days did not start until the vessel was fully ready at all hatches.
- **PROOF:** The Cyprus (C.C.E.D. La. 1884): freighters delivered cargo and took bills of lading on December 7 before the ship was ready at all hatches on December 11, estopping them from denying lay days commenced on December 7. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-054` — title_passage_demurrage_exposure (`PRIMARY`)
- **DON'T:** NEVER assume passing cargo title to the buyer at vessel loading extinguishes the seller's liability to the carrier for unloading demurrage.
- **WHEN:** When a seller ships under a cost-plus-freight supply contract transferring title on loading and bill-of-lading delivery while separately contracting for ocean carriage.
- **WHY:** Title transfer governs ownership between buyer and seller, not the seller's independent privity under its contract of affreightment; if the buyer delays discharge at destination, the vessel owner can still hold the seller liable for unloading demurrage, forcing the seller to seek buyer indemnification.
- **PROOF:** Woodcraft Works, Ltd. v. United States (Ct. Cl. 1957): lumber seller prepaid freight and passed title on loading for delivery to Okinawa, yet remained liable under its affreightment contract for buyer-caused unloading demurrage. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-055` — demurrage_indemnity_jurisdiction (`PRIMARY`)
- **DON'T:** NEVER treat a shipper's indemnity claim against a buyer for buyer-caused unloading demurrage as an exclusive admiralty maritime action.
- **WHEN:** When a seller/shipper sued or charged for unloading demurrage under its affreightment contract seeks reimbursement from the cargo buyer.
- **WHY:** While the shipowner's underlying claim for vessel detention is maritime, the shipper's indemnification claim against the buyer arises from the non-maritime procurement or sales contract, defeating an exclusive-admiralty-jurisdiction defense or filing strategy.
- **PROOF:** Woodcraft Works, Ltd. v. United States (Ct. Cl. 1957): Court of Claims rejected the Government's exclusive admiralty jurisdiction defense, distinguishing a vessel owner's maritime action from a shipper's non-maritime indemnity suit against the buyer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-056` — rail_demurrage_tariff_timing (`PRIMARY`)
- **DON'T:** NEVER budget or contest railcar detention charges using the demurrage tariff in effect on the bill-of-lading shipment date.
- **WHEN:** When rail shipments are tendered in transit shortly before an Interstate Commerce Commission demurrage rate increase takes effect prior to arrival and unloading.
- **WHY:** Demurrage liability attaches upon detention after arrival at destination rather than at origin dispatch, so a higher ICC tariff taking effect mid-transit applies to all post-effective-date detention days and can nearly double accrued charges.
- **PROOF:** Illinois Central Railroad Co. v. Texas Eastern Transmission Corp., 533 F.2d 272 (5th Cir. 1976): 264 pipe carloads shipped April 21–28 were assessed the higher May 1 ICC rate upon May 5–20 unloading ($14,485 vs. $8,030 under the shipment-date rate). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-058` — carrier_lien_transshipment (`PRIMARY`)
- **DON'T:** NEVER surrender cargo custody to an intermediate forwarder at a leg terminus without collecting earned freight or expressly transferring your carrier lien.
- **WHEN:** When a shipment uses split bills of lading ending your carriage obligation at an intermediate port where consignor advances are deducted from earned freight.
- **WHY:** Delivering the goods at the intermediate port either transfers your lien to the forwarder or surrenders the property relieved of all lien, barring any legal presumption that you consented to collect freight from the downstream consignee or connecting railroad.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): carrier delivered goods to a Buffalo forwarder under a local bill directing $412.52 consignor-advance retention from $616 freight, surrendering its lien unless transferred. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-059` — intermediate_consignee_freight (`PRIMARY`)
- **DON'T:** DO NOT accept delivery as an intermediate forwarder under a local bill of lading unless you are prepared to pay the carrier's earned leg freight immediately.
- **WHEN:** When a local bill consigns goods to you at a transfer port with consignor advances to be retained out of earned freight alongside a "care of" through bill.
- **WHY:** Even though the companion through bill puts the carrier on notice that you do not own the cargo and receive it solely to forward onward, the advance-retention structure proves payment was due at the transfer port and binds you to pay earned freight upon acceptance.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): Buffalo forwarder acting only to forward goods to Fox in Chicago was held bound to pay the carrier's earned leg freight upon accepting the shipment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-060` — intermediate_consignee_demurrage (`PRIMARY`)
- **DON'T:** NEVER pursue or underwrite demurrage damages against an intermediate forwarding consignee who holds no ownership or property interest in the cargo.
- **WHEN:** When unreasonable vessel or freight detention occurs at a transshipment point while cargo is consigned "in care of" an intermediate forwarder.
- **WHY:** Under maritime and carriage law, an intermediate consignee cannot be held liable for damages in the nature of demurrage—even for unreasonable detention—unless they own or possess a beneficial interest in the property.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): New York Supreme Court reversed the referee's judgment, holding the Buffalo intermediate consignee not liable for demurrage despite alleged unreasonable detention because it lacked property ownership. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-061` — final_consignee_demurrage_liability (`PRIMARY`)
- **DON'T:** NEVER assume a final-destination consignee is shielded from demurrage liability merely because they lack ownership or title to the delivered cargo.
- **WHEN:** When receiving cargo as the named consignee at the place of final delivery under a carriage contract or bill of lading.
- **WHY:** Unlike an intermediate forwarding consignee, the consignee at the place of final delivery may be held legally liable for detention and demurrage damages even when they hold no ownership or financial interest in the underlying goods.
- **PROOF:** Dart v. Ensign (N.Y. Sup. Ct. 1870): Mullin, P.J. explicitly contrasted intermediate forwarders with final-destination receivers, noting the consignee at final delivery may be liable for demurrage although not interested in the property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-062` — pre_approval_fleet_mobilization (`PRIMARY`)
- **DON'T:** DO NOT dispatch full-capacity haulage fleets or incur mobilization costs before all contractually mandated multi-tier government approvals are executed.
- **WHEN:** When a government freight contract conditions validity on sequential sign-offs from multiple oversight officials (such as commissioner, board, and secretary).
- **WHY:** Mobilizing wagons or trucks before the required approvals are signed leaves you performing without an approved contract in force; if the local agent tenders only a fraction of the estimated load under an "as might be offered" clause, you lack clean contractual entitlement to full-load compensation.
- **PROOF:** Power v. United States (Ct. Cl. 1883): carrier appeared at Fort Peck Agency on Jan 21, 1878 with wagons for 66,000 lbs before Article 14 approvals were signed in Feb–Mar 1878, and was tendered only 11,235 lbs of bacon. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-063` — government_deadfreight_proof_burden (`PRIMARY`)
- **DON'T:** NEVER bring a deadfreight or full-tonnage claim under an "as might be offered, more or less" government haulage contract on a sparse factual record.
- **WHEN:** When seeking payment for the full stated estimate (e.g., 66,000 pounds, more or less) after a government agent tenders a substantially smaller cargo weight.
- **WHY:** Courts struggle to reconstruct field tender refusals from an under-documented record and will dispose to dismiss the petition for want of proof unless senior agency officials with direct transaction knowledge affirmatively recognize equities in the claim.
- **PROOF:** Power v. United States (Ct. Cl. 1883): Court of Claims stated it would have dismissed the claimant's 66,000-lb payment claim for want of proof in the "small record" had the Board of Indian Commissioners and Secretary of the Interior not opined there were equities. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-064` — admiralty_cross_libel_pleading (`PRIMARY`)
- **DON'T:** NEVER plead freight-overpayment restitution or unliquidated voyage damages solely as a defensive response in an Admiralty freight suit.
- **WHEN:** When a vessel owner sues a charterer or shipper in Admiralty for additional freight moneys and the respondent seeks net affirmative recovery.
- **WHY:** In Admiralty practice, affirmative counterclaims raised only in response to the owner's libel are restricted to an offset against the libelant's claim; obtaining affirmative recovery for freight overpayments or unliquidated damages requires filing a separate cross-libel.
- **PROOF:** Alcoa S. S. Co. v. Elmhurst Contracting Co. (E.D.N.Y. 1945): respondent had to file a cross-libel to recover freight overpayment and unliquidated damages after proctors learned such affirmative claims are available in Admiralty only as an offset. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-065` — voyage_charter_transit_surcharge (`PRIMARY`)
- **DON'T:** DO NOT treat port laytime limits and lump-sum freight as capping total charter liability when a Clause 12 sea-passage threshold prices excess voyage days.
- **WHEN:** When a lump-sum voyage charter separates port loading/discharge laytime (e.g., 8 running days) from a fixed sea-transit baseline (12 running days).
- **WHY:** Any port-to-port passage time consumed beyond the stated running-day trigger (13 days) imposes an automatic daily freight surcharge ($875/day pro rata) on the charterer unless the delay is caused by enumerated vessel-side off-hire events like crew/stores deficiency, hull or machinery breakdown, fire, or grounding.
- **PROOF:** Alcoa S. S. Co. v. Elmhurst Contracting Co. (E.D.N.Y. 1945): S.S. MARPESIA voyage charter paired 8-day port laytime with Clause 12 charging Charterer $875/day above 13 running days from readiness to sail until discharge-port arrival. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-066` — utility_peak_diversion_supply_risk (`PRIMARY`)
- **DON'T:** NEVER backstop non-interruptible "firm" utility demand solely with peak-season gas diversion rights tied to an industrial cogenerator's pipeline flow.
- **WHEN:** When a regulated gas utility prohibited from interrupting residential/firm customers relies on winter peak diversion from a customer-owned transport contract.
- **WHY:** Because the cogenerator's gas flow depends on its downstream electricity sales, expiration of its power-purchase contract causes generation to cease and pipeline throughput to collapse—leaving no physical gas stream available to divert when winter peak demand arrives.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div. 2000): after Power City's electricity contract with Niagara Mohawk ended in June 1998, its Massena plant halted generation and pipeline gas flow dropped sharply ahead of the utility's Dec 1998 diversion notice. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-067` — cogeneration_diversion_contract_trap (`PRIMARY`)
- **DON'T:** DO NOT grant a pipeline utility peak-winter gas diversion rights for an annual reservation credit without an explicit plant-shutdown or offtake-termination out.
- **WHEN:** When an electric cogeneration facility enters a multi-year gas transport agreement obligating it to supply Dec–Mar diversion gas for a $375,000/yr credit.
- **WHY:** Losing your downstream power customer and shutting down electricity generation reduces pipeline gas flow but does not automatically extinguish your diversion commitment or entitle you to summary judgment dismissing the utility's breach complaint when peak curtailment hits.
- **PROOF:** St. Lawrence Gas Co. v. Power City Partners, L.P. (N.Y. App. Div. 2000): New York trial court denied Power City Partners' summary judgment motion to dismiss St. Lawrence Gas's complaint after Dec 1998 peak diversion notice was unmet following June 1998 plant shutdown. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-087` — cdn_subresource_integrity (`PRIMARY`)
- **DON'T:** DO NOT omit HTML Subresource Integrity (`integrity`) hashes on external CDN script tags merely because the CDN serves multiple feature combinations.
- **WHEN:** When embedding third-party JavaScript bundles (such as feature-flagged polyfill services) from external CDNs in production HTML.
- **WHY:** Without `integrity` pinning, any upstream compromise or malicious domain sale injects arbitrary JavaScript into 100K+ downstream sites; the HTML `integrity` attribute accepts multiple space-separated hashes so valid feature-combination outputs can still be pinned.
- **PROOF:** HN Veteran tentacleuno in the Polyfill supply chain attack (100K+ sites) thread, citing MDN Subresource Integrity support for multiple hash values per feature combination. ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-094` — package_manager_sandboxing (`PRIMARY`)
- **DON'T:** DO NOT run `npm`, `pip`, or daily developer CLI tools directly on an unsandboxed host filesystem with unrestricted internet access when they only need the current working directory.
- **WHEN:** When installing packages or executing everyday build/package-manager commands (`npm`, `pip`, etc.) inside a project repo.
- **WHY:** Unsandboxed package installs grant arbitrary post-install scripts read/write access to home-directory secrets and outbound network exfiltration; wrapping commands in `bubblewrap` scoped to the current directory without internet access cuts off lateral host compromise.
- **PROOF:** HN Veteran johntash in the Bitwarden CLI Checkmarx supply chain compromise thread, recommending wrapping `npm`/`pip` and daily commands in `bubblewrap` confined to the working directory and offline. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-001` — aerospace_engineering (`ENCYC`)
- **DON'T:** DO NOT use flammable materials in an aircraft's concealed or structural assemblies.
- **WHEN:** Commercial aircraft structural design, material specification, and airworthiness certification.
- **WHY:** Once an in-flight fire ignites, flammable structural materials act as fuel and propagation conduits, accelerating fire growth faster than flight-crew firefighting procedures can contain it and causing loss of aircraft control.
- **PROOF:** On Swissair Flight 111 (Sept 2, 1998 MD-11 crash killing all 229 aboard), the TSB of Canada concluded that flammable material used in the aircraft's structure allowed fire to spread beyond crew control, leading to updated FAA flammability standards. ([source](https://en.wikipedia.org/wiki/Swissair_Flight_111))

### `OPS-002` — airport_operations (`ENCYC`)
- **DON'T:** DO NOT allow diverted aircraft to park on and block an airfield's sole taxiway, forcing departing widebodies to taxi along the active runway in fog.
- **WHEN:** Mass flight diversions overflowing onto a constrained secondary airfield experiencing intermittent dense fog.
- **WHY:** Obstructing the only taxiway eliminates physical separation between taxiing and departing traffic; putting heavy jets on the active runway while drifting fog blinds both pilots and the control tower leaves zero visual buffer against a collision.
- **PROOF:** In the March 27, 1977 Tenerife airport disaster, Gran Canaria bomb-threat diversions congested Los Rodeos with parked planes blocking the only taxiway, forcing KLM 4805 and Pan Am 1736 onto the runway in drifting thick fog and contributing to 583 deaths. ([source](https://en.wikipedia.org/wiki/Tenerife_airport_disaster))

### `OPS-008` — aviation_avionics_and_icing (`ENCYC`)
- **DON'T:** DO NOT assume autopilot engagement remains available when flying through high-altitude ice-crystal conditions with pitot-based airspeed sensing.
- **WHEN:** Cruising at high altitude in transport-category aircraft (such as the Airbus A330) encountering ice crystals capable of obstructing pitot probes.
- **WHY:** Ice-crystal obstruction corrupts pitot pressure readings and creates contradictory airspeed measurements across sensors, triggering automatic autopilot disconnection and forcing an abrupt manual handoff to the flight crew in degraded instrumentation conditions.
- **PROOF:** BEA final report on Air France Flight 447: 'the aircraft suffered temporary inconsistencies between the airspeed measurements—likely resulting from ice crystals obstructing the aircraft's pitot tubes—which caused the autopilot to disconnect.' ([source](https://en.wikipedia.org/wiki/Air_France_Flight_447))

### `OPS-009` — aviation_communications (`ENCYC`)
- **DON'T:** DO NOT initiate takeoff or assume runway clearance using non-standard radio phraseology when traffic has only stated it will "report when clear of the runway" in low visibility.
- **WHEN:** Runway operations in dense fog where neither pilots nor the ATC tower can visually confirm that preceding aircraft have exited the active runway.
- **WHY:** Non-standard radio phrasing creates mutual misunderstandings between flight crews and ATC; without visual verification, inferring takeoff clearance and runway vacation launches an accelerating jet directly into an occupied runway.
- **PROOF:** At Tenerife in 1977, the KLM 4805 captain initiated takeoff believing ATC had issued clearance and Pan Am 1736 had cleared the runway despite Pan Am radioing it would "report when clear of the runway," killing 583 people and driving global standard radio phraseology rules. ([source](https://en.wikipedia.org/wiki/Tenerife_airport_disaster))

### `OPS-012` — aviation_human_factors (`ENCYC`)
- **DON'T:** DO NOT trust inner-ear (vestibular), auditory, or proprioceptive sensations instead of the attitude indicator to judge aircraft orientation.
- **WHEN:** Night flight, poor weather, or instrument conditions (as well as low-visibility diving) where no visible horizon or strong visual cues are present.
- **WHY:** Vision is the dominant human orientation sense; absent a horizon, the vestibular, auditory, and proprioceptive systems generate illusory nonvisual sensations of balance and motion, inducing inadvertent turns, climbs, or descents.
- **PROOF:** Aviation physiology and safety doctrine establish that relying on nonvisual sensory cues in no-horizon conditions produces false attitude perception and inadvertent maneuvers unless pilots reference an attitude indicator. ([source](https://en.wikipedia.org/wiki/Spatial_disorientation))

### `OPS-013` — aviation_human_factors_and_flight_control (`ENCYC`)
- **DON'T:** DO NOT pull back repeatedly on the control stick after an unreliable-airspeed autopilot disconnect, and DO NOT allow cockpit miscommunication to leave nose-up inputs uncorrected.
- **WHEN:** During manual recovery immediately following an autopilot disconnect triggered by transient airspeed sensor inconsistencies at cruise altitude.
- **WHY:** Sustained back-stick inputs drive pitch and angle of attack past the critical stall threshold; when crew miscommunication hides conflicting or sustained nose-up inputs, the aircraft remains stalled until ocean impact, resulting in total loss of life and corporate criminal liability.
- **PROOF:** BEA findings on Air France Flight 447: 'inconsistent airspeed indications and resulting miscommunication between the pilots led to an unrecoverable stall... First Officer Pierre Bonin reacted incorrectly to this and repeatedly pulled back on the control stick, causing the aircraft to enter an aerodynamic stall which the pilots failed to correct... killing all 228 passengers and crew.' Both Airbus and Air France were later convicted of corporate manslaughter. ([source](https://en.wikipedia.org/wiki/Air_France_Flight_447))

### `OPS-014` — aviation_maintenance (`ENCYC`)
- **DON'T:** DO NOT turn off a backup fuel-quantity indicator sensor (FQIS) based on an ambiguous maintenance log when the primary sensor has failed and no working spare is available.
- **WHEN:** Turnaround line maintenance on aircraft types with high sensor failure rates when replacement inventory is also defective.
- **WHY:** Disabling the backup channel removes all electronic cockpit fuel indication, forcing ground and flight crews onto manual dripstick volume measurements and hand calculations prone to dispatch-critical errors.
- **PROOF:** On July 23, 1983 (Air Canada Flight 143 / Gimli Glider), the only available replacement FQIS was nonfunctional and maintenance misunderstood the logged fault and turned off the backup FQIS, forcing manual dripstick measurement. ([source](https://en.wikipedia.org/wiki/Gimli_Glider))

### `OPS-015` — aviation_operations (`ENCYC`)
- **DON'T:** DO NOT operate a mixed-unit aircraft fleet combining imperial (pounds) and SI (kilograms) fuel measurements, or dispatch flights on unverified manual volume-to-mass conversions.
- **WHEN:** Manual refueling and flight-computer data entry on aircraft requiring kilogram fuel inputs while operating within a mixed imperial/SI fleet.
- **WHY:** Mixed measurement conventions induce silent unit-mismatch errors during volume-to-mass conversion, causing both pilots and ground crew to agree on a grossly under-fueled load while entering the wrong figure into the navigational computer.
- **PROOF:** Air Canada Flight 143 loaded only 45% of required fuel after a pounds-versus-kilograms conversion error entered into a kilogram-expecting flight computer, running out of fuel at 41,000 ft; the Board of Inquiry recommended converting the entire fleet to SI units because mixed units were dangerous. ([source](https://en.wikipedia.org/wiki/Gimli_Glider))

### `OPS-023` — aviation_safety (`ENCYC`)
- **DON'T:** NEVER maintain an authoritarian cockpit command hierarchy in which co-pilots hesitate to question or challenge a captain's errors during flight anomalies.
- **WHEN:** Multi-crew flight operations during abnormal or high-workload troubleshooting (e.g., diagnosing mechanical or landing-gear faults in flight).
- **WHY:** An authoritarian cockpit culture suppresses error-checking and dissent from junior flight-deck crew, allowing task fixation on a secondary problem to consume critical safety margins such as fuel until exhaustion.
- **PROOF:** The 1978 United Airlines Flight 173 DC-8 crash over Portland, Oregon—where the crew ran out of fuel while troubleshooting a landing gear problem—prompted NTSB recommendations and CRM adoption starting in 1981 to let co-pilots question captains. ([source](https://en.wikipedia.org/wiki/Crew_resource_management))

### `OPS-024` — aviation_safety (`ENCYC`)
- **DON'T:** DO NOT treat the aircraft captain as infallible or suppress combined crew input during irreversible, high-energy flight maneuvers.
- **WHEN:** Multi-pilot cockpit decision-making under ambiguous ATC instructions and degraded visibility prior to takeoff thrust application.
- **WHY:** Deferring unconditionally to the captain's mental model silences dissenting situational awareness from other crew members, turning a single pilot's misread clearance into an unchallenged fatal maneuver.
- **PROOF:** Investigations of the 1977 Tenerife collision overturned the presumption of captain infallibility, mandated combined crew input during operations, and established crew resource management as core airline pilot training. ([source](https://en.wikipedia.org/wiki/Tenerife_airport_disaster))

### `OPS-027` — maritime_command_and_law (`ENCYC`)
- **DON'T:** DO NOT abandon a sinking or listing passenger vessel as commanding officer while passengers remain on board.
- **WHEN:** During emergency evacuation of a damaged passenger ship where hundreds of passengers remain stranded aboard (e.g., ~300 passengers left on Costa Concordia).
- **WHY:** Premature departure of the master collapses onboard evacuation leadership, forcing external air/sea assets to improvise rescues for stranded passengers and triggering severe criminal liability (16-year manslaughter sentence).
- **PROOF:** 'actions of its captain, Francesco Schettino, who left the ship prematurely. He left about 300 passengers on board the sinking vessel, most of whom were rescued by helicopter or motorboats in the area. Schettino was found guilty of manslaughter and sentenced to 16 years in prison.' ([source](https://en.wikipedia.org/wiki/Costa_Concordia_disaster))

### `OPS-028` — maritime_navigation (`ENCYC`)
- **DON'T:** DO NOT deviate a large passenger vessel from its planned navigation route near rocky coastlines to perform an unapproved close-shore 'sail-by salute'.
- **WHEN:** Navigating deep-draft passenger cruise ships near island coastlines with submerged rock formations.
- **WHY:** Abandoning the pre-vetted safe route brings the hull over shallow coastal rock hazards; a single hull strike floods compartments, induces severe listing onto uneven underwater ledges, kills passengers and crew (32 deaths), and turns a $612M ship into a constructive total loss.
- **PROOF:** 'Costa Concordia was on the first leg of a cruise around the Mediterranean Sea when the cruise ship deviated from her planned route at Isola del Giglio, Italy, in order to perform a sail-by salute, and as a consequence struck a rock formation on the sea floor... 32 people died... total cost of the disaster... is estimated at $2 billion.' ([source](https://en.wikipedia.org/wiki/Costa_Concordia_disaster))

### `OPS-029` — maritime_operations (`ENCYC`)
- **DON'T:** DO NOT route an aging cargo vessel along a corridor intersecting an active tropical storm under the assumption that departure storm strength will persist across a multi-day transit.
- **WHEN:** Multi-day ocean voyages (e.g., a 40-year-old Ro-Ro/Lo-Lo cargo vessel) departing near a tropical storm's projected path.
- **WHY:** A tropical storm can intensify into a Category 4 hurricane during the voyage, subjecting the vessel near the eyewall to 20–40 ft swells and >80 kn winds that breach hull integrity, flood compartments, and capsize or sink the ship.
- **PROOF:** SS El Faro departed Jacksonville on Sept 29, 2015 when Joaquin was a tropical storm several hundred miles east, encountered Category 4 eyewall swells of 20–40 ft and winds over 80 kn two days later, and sank on Oct 1 with all 33 crew. ([source](https://en.wikipedia.org/wiki/SS_El_Faro))

### `OPS-030` — maritime_safety (`ENCYC`)
- **DON'T:** DO NOT treat an initial crew report of contained flooding as a stable condition when a vessel is already severely listing inside hurricane-force seas.
- **WHEN:** Storm-damaged cargo vessels experiencing heavy water ingress and severe heel (e.g., a 15-degree list) while still exposed to eyewall swells and >80 kn winds.
- **WHY:** Continuous extreme wave impacts and wind loads on an already listing, flooded hull overwhelm temporary damage control and rapidly cause total loss of stability and communications.
- **PROOF:** Around 7:30 a.m. on Oct 1, 2015, SS El Faro had taken on water and was listing 15 degrees; Captain Davidson's final report stated the crew had contained the flooding, yet shore communications ceased shortly afterward and the vessel sank. ([source](https://en.wikipedia.org/wiki/SS_El_Faro))

### `OPS-032` — network_and_grid_operations (`ENCYC`)
- **DON'T:** DO NOT run interconnected network nodes near or above full capacity when single points of failure shift load onto neighboring elements.
- **WHEN:** In coupled power transmission, transportation, logistics, or computing networks operating near saturation without reserve capacity headroom.
- **WHY:** When one component fails, its workload automatically redistributes onto adjacent nodes; without spare capacity margin, those neighbors exceed their failure thresholds and trip in turn, driving a positive-feedback cascade across the entire interconnected system.
- **PROOF:** 'When this happens, other parts must then compensate for the failed component. This in turn overloads these nodes, causing them to fail as well, prompting additional nodes to fail one after another... a single point of failure (SPF) on a fully loaded or slightly overloaded [system].' ([source](https://en.wikipedia.org/wiki/Cascading_failure))

## Tier A — Empirical Failure Modes & Postmortems (40)

### `OPS-033` — aviation_accident_reconstruction (`PRIMARY`)
- **DON'T:** DO NOT treat news-media flight-path graphics or raw single-arc satellite ping sketches as valid crash trajectory solutions.
- **WHEN:** When reconstructing missing-aircraft trajectories from sparse satellite ping rings (e.g., Inmarsat distance arcs) during search-and-rescue or accident investigation.
- **WHY:** A single timing ping defines only a geometric range arc, not a track; media graphics extrapolate artistically without solving the coupled physics and signal inverse problem (satellite orbital/daylight-temperature variations, signal-processing latency, Doppler frequency shift, aircraft load/fuel burn, and autopilot mode transitions such as heading vs. track or magnetic vs. true).
- **PROOF:** MH370 Inmarsat analysis notes: 'Diagrams in news organisations graphics published in March and April 2014 vary widely in what they show and appear to be artistic impressions. These should not be relied on in any way.' Valid path reconstruction required fusing timing, Doppler frequency, orbital/thermal drift, equipment delays, aircraft performance, and autopilot modes. ([source](https://aviation.stackexchange.com/a/2516))

### `OPS-034` — aviation_accidents (`PRIMARY`)
- **DON'T:** DO NOT withhold a 'minimum fuel' or abnormal-system advisory from ATC when weather, icing, or vector delays threaten fuel reserves.
- **WHEN:** IFR operations in icing, heavy traffic, or prolonged vectoring when fuel margins approach legal reserves or abnormal gear/system issues arise.
- **WHY:** Pilots who stay silent to avoid formal 'emergency' paperwork forfeit ATC's workload-shedding, supervisor support, and priority-vectoring mechanisms, allowing routine holding or adverse vectors to erode remaining fuel below diversion minimums.
- **PROOF:** Declaring 'minimum fuel' during Christmas-rush icing delays triggered US ATC's unilateral emergency-handling authority—prompting an immediate handoff from Baltimore Approach to superior Dulles radar, supervisor assistance, and priority routing with zero further delays, landing 27 minutes above IFR night-diversion minimums. ([source](https://aviation.stackexchange.com/a/57754))

### `OPS-057` — pier_storage_split_pickup_pilferage (`PRIMARY`)
- **DON'T:** NEVER leave bundled commodity cargo on a stevedore pier past free time for staggered multi-lot pickups without per-lot weight checks.
- **WHEN:** When a consignee holds discharged metal bundles on a port pier past free time awaiting resale and releases them to truckers in split lots over months.
- **WHY:** Even after an independent post-free-time weigher certifies 100% of the bill-of-lading tonnage present, prolonged uncollected pier storage across staggered withdrawals enables thieves to extract whole bundles and rebundle the remaining stock so the weight shortage is hidden until the final pickup.
- **PROOF:** Philipp Bros. Metal Corp. v. SS "Rio Iguazu", 498 F. Supp. 645 (S.D.N.Y. 1980): 118 tin bar bundles certified intact on Nov 17 suffered rebundling and a 5-bundle (2,326-lb) shortage discovered only at the third pickup on Jan 19, 1977. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPS-068` — multi_tier_material_consolidation (`PRIMARY`)
- **DON'T:** NEVER optimize material consolidation within a single supply tier in isolation when managing multi-to-multi tier relationships.
- **WHEN:** Made-to-order complex manufacturing (e.g., aerospace) with multi-to-multi tier material dependencies, quantity discounts, and multiple machining options.
- **WHY:** Single-tier optimization blocks cross-tier trade-offs where accepting higher costs in one tier unlocks larger procurement and inventory holding cost reductions in the paired tier, especially as second-tier fixed ordering costs and machining options grow.
- **PROOF:** Paper "Exploitation of material consolidation trade-offs in multi-tier complex supply networks" (MILP tests on aerospace manufacturing networks). ([source](http://arxiv.org/abs/2210.11479v3))

### `OPS-069` — supply_network_topology_resilience (`PRIMARY`)
- **DON'T:** NEVER build a "top hat" sourcing topology where upstream raw materials retain extensive downstream reach across finished goods.
- **WHEN:** Multi-echelon production networks with dense multi-tier sourcing dependencies subject to localized upstream supplier failures.
- **WHY:** Percolation and branching-process analysis shows extensive downstream reach turns a single localized raw-material failure into a cascade affecting a large fraction of finished products, unlike bounded-length, limited-connectivity "rolling pin" architectures.
- **PROOF:** Paper "Structural Measures of Resilience for Supply Chains" (node percolation and branching-process analysis validated on multi-echelon data). ([source](http://arxiv.org/abs/2303.12660v5))

### `OPS-070` — supplier_diversification_risk (`PRIMARY`)
- **DON'T:** DO NOT rely on independent-failure supplier or input diversification metrics when suppliers share geographic or geopolitical exposure.
- **WHEN:** Multi-tier supply network design and buffer planning across regions vulnerable to correlated geographic or geopolitical shocks.
- **WHY:** Traditional diversification strategies assume independent failure probabilities; correlated regional or geopolitical disruptions disable multiple nominally distinct suppliers simultaneously, bypassing naive redundancy and collapsing aggregate output.
- **PROOF:** Paper "Structural Measures of Resilience for Supply Chains" (correlated-failure extension of percolation-based LP resilience metric). ([source](http://arxiv.org/abs/2303.12660v5))

### `OPS-071` — supply_chain_nl2sql_validation (`PRIMARY`)
- **DON'T:** NEVER trust self-reported LLM confidence scores to gate or validate LLM-generated SQL queries against supply chain databases.
- **WHEN:** Natural-language-to-SQL interfaces used by non-technical stakeholders to extract structured supply chain operational data.
- **WHY:** LLMs lack native uncertainty calibration and systematically emit overconfident self-reported scores even on wrong SQL, whereas embedding-based semantic similarity between the user question and generated SQL discriminates inaccurate queries.
- **PROOF:** Paper "Confidence Scoring for LLM-Generated SQL in Supply Chain Data Extraction" (comparative case study of self-reported confidence vs. embedding similarity and translation consistency). ([source](http://arxiv.org/abs/2506.17203v1))

### `OPS-072` — bullwhip_network_topology (`PRIMARY`)
- **DON'T:** NEVER widen a supply network hoping to dampen the layer-wise bullwhip effect when market demand comes from the same stationary process.
- **WHEN:** Multi-tier supply networks facing market demand generated by a single homogeneous stationary process across downstream demand streams.
- **WHY:** Control-theoretic and Markov-chain analysis proves supply network structure has zero effect on the layer-wise bullwhip effect under identical stationary demand; widening only lowers layer-wise bullwhip under different stationary or non-stationary processes.
- **PROOF:** Paper "Bullwhip Effect of Supply Networks: Joint Impact of Network Structure and Market Demand" (analytical propositions validated via numerical simulations). ([source](http://arxiv.org/abs/2208.04459v1))

### `OPS-073` — bullwhip_analytical_modeling (`PRIMARY`)
- **DON'T:** DO NOT apply pure consecutive-layer control-theoretic bullwhip models to supply networks containing intra-layer or skip-layer links.
- **WHEN:** General supply networks where suppliers transact horizontally within a tier or across non-consecutive upstream/downstream tiers.
- **WHY:** Intra-layer and non-consecutive inter-layer links prevent suppliers from having a unique layer position, invalidating pure layered transfer-function assumptions unless coupled with an absorbing Markov chain formulation.
- **PROOF:** Paper "Bullwhip Effect of Supply Networks: Joint Impact of Network Structure and Market Demand" (Case (ii) absorbing Markov chain + control-theoretic model). ([source](http://arxiv.org/abs/2208.04459v1))

### `OPS-074` — llm_inventory_ordering_agents (`PRIMARY`)
- **DON'T:** NEVER let autonomous LLM ordering agents react unconstrained to probabilistic disruption warnings such as approaching typhoon forecasts.
- **WHEN:** Multi-echelon supply chains with import-port exposure receiving revised probabilistic storm warnings before potential port suspension.
- **WHY:** LLM agents order up to roughly four times more extra units than an expected-shortage benchmark, raising average chain cost across every tested model and failing to lower cost even when the storm hits and the port suspends.
- **PROOF:** Paper "How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain" (four-echelon beer-game simulation across four LLM models). ([source](http://arxiv.org/abs/2611.39259v1))

### `OPS-075` — multi_echelon_panic_hoarding (`PRIMARY`)
- **DON'T:** DO NOT expose downstream echelons not directly supplied by an import port to raw port-disruption warnings when controlled by LLM agents.
- **WHEN:** Multi-echelon distribution chains (retailer, wholesaler, importer) where only upstream nodes depend directly on port arrivals.
- **WHY:** Most LLM agents panic-stock-up even at the retailer and wholesaler tiers that the port does not supply directly, compounding chain-wide holding and imbalance penalties across every demand path compared to order-up-to benchmarks.
- **PROOF:** Paper "How LLM Ordering Agents Respond to Imperfect Typhoon Warnings in a Multi-Echelon Supply Chain" (echelon-level ordering comparison in four-echelon beer game). ([source](http://arxiv.org/abs/2611.39259v1))

### `OPS-076` — multi_retailer_information_sharing (`PRIMARY`)
- **DON'T:** NEVER lock multi-retailer networks into static "always share" full-state or "never share" communication protocols when sharing incurs cost.
- **WHEN:** Multi-retailer inventory systems balancing stockout/holding costs against explicit per-event communication costs or frequency limits.
- **WHY:** Static always-share policies overpay communication overhead for marginal inventory gains while never-share starves coordination; state-dependent POMDP scheduling with limited private-data summaries preserves optimal control at lower cost.
- **PROOF:** Paper "Coordinated Communication and Inventory Optimization in Multi-Retailer Supply Chains" (centralized POMDP / PBVI-SARSOP vs. static sharing policies). ([source](http://arxiv.org/abs/2507.09223v1))

### `OPS-077` — order_batching_bullwhip_modeling (`PRIMARY`)
- **DON'T:** NEVER model batched orders Z_t in bullwhip analysis as a moving summation of previous demands that includes overlapping demands.
- **WHEN:** Analytical variance-ratio modeling of periodic order batching in multi-period inventory review cycles.
- **WHY:** Overlapping moving summation double-counts prior demand realizations across periods, creating artificial variance distortion; true batched orders must be modeled as a periodic summation of non-overlapping demands.
- **PROOF:** Paper "A Critical Note on Information Distortion in a Supply Chain The Bullwhip Effect" (critique of Lee, Padmanabhan, and Whang 1997 LPW formulation). ([source](http://arxiv.org/abs/2507.00556v1))

### `OPS-078` — order_batching_bullwhip_modeling (`PRIMARY`)
- **DON'T:** DO NOT assume order batching guarantees a bullwhip effect by modeling random-period ordering retailer counts n as i.i.d. binomial.
- **WHEN:** Random-ordering or positively correlated order-batching models evaluating upstream order variance across a review cycle.
- **WHY:** The number of ordering retailers n in a randomly chosen period follows a sequential hypergeometric distribution, not an identically distributed binomial; correcting this and applying total-variance decomposition shows batching need not cause bullwhip even under i.i.d. demand.
- **PROOF:** Paper "A Critical Note on Information Distortion in a Supply Chain The Bullwhip Effect" (law-of-total-variance refutation of LPW 1997 order-batching theorem). ([source](http://arxiv.org/abs/2507.00556v1))

### `OPS-079` — supply_network_dynamics (`PRIMARY`)
- **DON'T:** NEVER assume a supply network is oscillation-free simply because every individual production node and linear chain is non-oscillatory.
- **WHEN:** Production and supply networks with non-sequential topologies such as supply circles, supply ladders, and supply hierarchies.
- **WHY:** Material-flow coupling across network topologies introduces structural feedback that generates damped oscillations across the network even when every constituent unit and linear sub-chain responds monotonically without oscillating.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (balance-equation and production-speed adaptation analysis across topologies). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-080` — supply_network_instability (`PRIMARY`)
- **DON'T:** NEVER interconnect individually damped-oscillator supply units expecting node-level damping to stabilize the coupled production network.
- **WHEN:** Decentralized multi-unit supply and production networks where nodes adjust production speeds locally in response to material imbalances.
- **WHY:** Coupling networks of damped oscillators causes resonance and phase interactions across material-flow links that invert local damping into growing oscillations, driving self-amplifying business cycles and pulsating output.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (analytical stability conditions for networks of damped oscillators). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-081` — bullwhip_resonance_physics (`PRIMARY`)
- **DON'T:** DO NOT treat the bullwhip effect purely as a localized demand-forecasting error while ignoring convective instability from network resonance.
- **WHEN:** Multi-stage production and transport networks governed by decentralized inventory balance and production-speed adaptation rules.
- **WHY:** Decentralized speed adjustments propagate upstream as a convective instability amplified by topological resonance; forecasting tweaks alone fail to eliminate cyclical amplification unless topological absolute and convective stability thresholds are stabilized.
- **PROOF:** Paper "Supply and Production Networks: From the Bullwhip Effect to Business Cycles" (analytical derivation of absolute vs. convective instabilities in supply topologies). ([source](http://arxiv.org/abs/cond-mat/0411486v1))

### `OPS-082` — firmware_vulnerability_auditing (`PRIMARY`)
- **DON'T:** DO NOT audit SOHO device firmware for kernel vulnerabilities solely by extracting the Linux version string and mapping CVEs by version number.
- **WHEN:** Auditing heavily customized vendor Linux kernels shipped inside SOHO router or IP-camera firmware images.
- **WHY:** SOHO firmware kernels are heavily customized, so simple version-number extraction cannot distinguish which anticipated CVEs actually exist in the shipped kernel; verifying real exposure requires code-level template-based CVE detection against GPL source releases.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — audited >900 firmwares across 306 SOHO devices via template-based CVE detection on GPL source releases. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-083` — soc_sdk_kernel_lockin (`PRIMARY`)
- **DON'T:** NEVER treat kernel selection in ODM/OEM or branded SOHO device firmware as an independently upgradeable software layer when building atop vendor SoC SDKs.
- **WHEN:** Developing or sourcing router and IP-camera firmware across a multi-tier hardware supply chain (SoC vendor to ODM/OEM to device brand).
- **WHY:** System-on-chip (SoC) SDKs create structural kernel lock-in that pins downstream ODM/OEM firmware creators and device vendors to older kernel versions, forcing unpatched vulnerability debt to propagate down the supply chain until it is borne by end users.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — supply-chain trace of 306 SOHO devices showing SoC -> ODM/OEM -> device vendor -> end-user vulnerability debt inheritance. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-084` — upstream_sdk_eol_debt (`PRIMARY`)
- **DON'T:** DO NOT assume an upstream SoC vendor SDK ships a currently supported Linux kernel when qualifying a new SOHO hardware platform.
- **WHEN:** Integrating third-party SoC vendor SDKs into new SOHO routers, IP cameras, or embedded consumer hardware designs.
- **WHY:** Upstream SoC vendors ship SDKs built on stale kernels long past upstream maintenance—all five SoC vendors in the 306-device empirical trace used Linux kernels that had already reached End-of-Life (EoL) over a year before device integration, embedding pre-existing EoL debt at launch.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — 5 of 5 SoC vendors in the dataset used SDKs with Linux kernels >1 year past EoL prior to SOHO device usage. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-085` — supply_chain_patch_governance (`PRIMARY`)
- **DON'T:** DO NOT rely on regulatory compliance mandates or isolated downstream vendor patching to remediate SoC-induced kernel lock-in across SOHO supply chains.
- **WHEN:** Designing governance, procurement, or security-remediation policies for multi-tier IoT/SOHO hardware ecosystems.
- **WHY:** Because kernel lock-in originates in upstream SoC SDKs rather than downstream brand packaging, regulatory compliance alone fails to lift the anchor; empirical analysis of regulations, social media, and community efforts showed viable mitigation only when SoC vendors engaged with communities on kernel upgradation.
- **PROOF:** Anchors that Don't Lift: Understanding Supply Chain Driven Kernel Lock-In and Governance-Mediated Mitigation Strategies in SOHO Devices (arXiv:2606.11175v1) — governance analysis of regulations, social media, and community efforts across 306 SOHO devices. ([source](http://arxiv.org/abs/2606.11175v1))

### `OPS-086` — js_dependency_vendoring (`PRIMARY`)
- **DON'T:** DO NOT pull dozens of microscopic third-party npm packages for small utilities when a few complete, community-backed libraries or vendored files can solve the problem.
- **WHEN:** When selecting third-party dependencies for client-side web applications or production JavaScript builds.
- **WHY:** Micro-package dependency sprawl multiplies unvetted external maintainers in client-side code where OS-level boundaries no longer isolate user data, turning a single compromised utility package into mass data exfiltration.
- **PROOF:** HN Veteran skydhash in the Polyfill supply chain attack (100K+ sites) thread, contrasting vendoring small odd dependencies and using complete community-backed libraries against npm micro-package sprawl. ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-088` — solo_maintainer_dependency_risk (`PRIMARY`)
- **DON'T:** DO NOT rely on an unvetted single-developer external service at 100K+-site production scale without ownership-transfer monitoring or self-hosted fallbacks.
- **WHEN:** When production websites or build pipelines embed critical third-party infrastructure maintained by a lone individual rather than a multi-person organization.
- **WHY:** A solo maintainer faces personal financial pressure and lacks the organizational checks of dozens or hundreds of employees, making it far easier for a buyer or new owner to quietly weaponize the asset with malware instead of simply shutting it down.
- **PROOF:** HN Veteran theamk in the Polyfill supply chain attack (100K+ sites) thread, noting that single-developer scale lacks the organizational friction that keeps multi-person commercial acquisitions from turning to outright malware. ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-089` — commercial_vendor_continuity (`PRIMARY`)
- **DON'T:** DO NOT assume paid, closed-source commercial software vendors are immune to sudden shutdown or client denial-of-service after an acquisition.
- **WHEN:** When evaluating proprietary third-party software or SaaS dependencies for long-lived production systems on the assumption that commercial pricing guarantees survival.
- **WHY:** Private does not equal profitable; when revenues miss owner expectations, private software companies get acquired and abruptly shut down by new owners, inflicting immediate denial-of-service across dependent clients.
- **PROOF:** HN Veteran theamk in the Polyfill supply chain attack thread, noting private commercial vendors face the same economic pressures and regularly shut down post-acquisition (citing Tumblr/Our Incredible Journey). ([source](https://news.ycombinator.com/item?id=40791829))

### `OPS-090` — backup_credential_bootstrapping (`PRIMARY`)
- **DON'T:** DO NOT reuse a single password across cloud backup storage (e.g., Backblaze S3), backup encryption (`rclone`), and your password vault (`KeePass`) to avoid memorizing three secrets.
- **WHEN:** When backing up an offline password manager database to encrypted third-party object storage using layered CLI sync tools.
- **WHY:** Storing vault recovery layers inside the encrypted cloud backup creates a three-password bootstrap dilemma where convenience drives operators to reuse one master secret across storage, encryption, and vault layers, collapsing defense-in-depth if any single layer leaks.
- **PROOF:** HN Veteran kelvinjps10 in the Bitwarden CLI Checkmarx supply chain compromise thread, detailing the Backblaze S3 + rclone + KeePass three-password bootstrap failure mode. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-091` — cargo_ai_dependency_sprawl (`PRIMARY`)
- **DON'T:** DO NOT let frictionless package managers (such as Cargo) or AI coding agents (such as Claude Code) pull hundreds of unreviewed transitive dependencies into a project.
- **WHEN:** When building applications with ergonomic package ecosystems or AI-assisted code generation under tight delivery pressure.
- **WHY:** Zero-friction dependency installation exploits developer laziness, causing engineers and coding agents to import hundreds of third-party crates for trivial tasks and vastly expanding the codebase's exposure to upstream supply chain compromises.
- **PROOF:** HN Veteran array_key_first in the Bitwarden CLI Checkmarx supply chain compromise thread, warning that Cargo's ergonomics and tools like Claude Code drive massive dependency bloat. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-092` — browser_vault_isolation (`PRIMARY`)
- **DON'T:** DO NOT bridge browser extensions directly into local host password managers or sensitive device stores, creating a 'dog door' out of the browser.
- **WHEN:** When configuring password managers and endpoint security boundaries on developer or corporate machines.
- **WHY:** The web browser carries the single largest attack surface on any modern device; integrating a password-manager extension with host software creates a direct exploit path from compromised browser content into the rest of the password store.
- **PROOF:** HN Veteran akimbostrawman in the Bitwarden CLI Checkmarx supply chain compromise thread, warning against bridging the browser to local password managers with extension 'dog doors'. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-093` — curl_pipe_bash_installation (`PRIMARY`)
- **DON'T:** DO NOT install developer tools, dependency scanners, or CLI utilities by piping unverified remote URLs straight into a shell (`curl | bash`).
- **WHEN:** When installing third-party CLI tools, security utilities, or build dependencies onto developer workstations or CI environments.
- **WHY:** Piping remote HTTP output directly into `bash` executes uninspected, mutable payloads with full user privileges, turning any upstream CDN, repo, or maintainer compromise into immediate workstation takeover.
- **PROOF:** HN Veteran johntash in the Bitwarden CLI Checkmarx supply chain compromise thread, highlighting the hazard of `curl | bash` install commands when evaluating depsguard.com. ([source](https://news.ycombinator.com/item?id=47876043))

### `OPS-095` — cyclical_manufacturing_liquidity (`PRIMARY`)
- **DON'T:** DO NOT maintain full production runs or heavy component commitments in cyclical big-ticket manufacturing during severe plant-shutdown uncertainty without assured credit liquidity.
- **WHEN:** When capital-intensive manufacturers (such as automakers) face prolonged factory closures, 50% equity drops, and recession-driven demand shocks.
- **WHY:** Big-ticket discretionary goods (like cars) are the first consumer purchases to vanish in a downturn; locking cash into factory output and parts while plants risk multi-month closures causes an unrecoverable liquidity crisis if borrowing dries up.
- **PROOF:** HN Veteran evandijk70 in the HN supply chain bottlenecks thread, explaining why automakers slashed orders amid 50% stock-price drops, factory closures, and acute liquidity-crisis risk. ([source](https://news.ycombinator.com/item?id=29029825))

### `OPS-096` — jit_panic_hoarding_squeeze (`PRIMARY`)
- **DON'T:** DO NOT abandon small, steady Just-In-Time (JIT) order schedules for oversized defensive bulk orders during a supply disruption if you lack tier-one buyer scale.
- **WHEN:** When smaller or mid-sized manufacturers face supply chain nervousness and consider stockpiling large safety inventories to hedge shortages.
- **WHY:** When buyers jump off JIT into large hoarding orders, aggregate demand spikes far above capacity and suppliers prioritize the biggest buyers' giant orders, leaving smaller operators starved of stock they would have steadily received under small JIT orders.
- **PROOF:** HN Veteran RustyConsul in the HN supply chain bottlenecks thread, detailing how jumping off JIT into oversized inventory orders allowed big buyers to capture stock at the expense of smaller firms. ([source](https://news.ycombinator.com/item?id=29029825))

### `OPS-097` — intercompany_jit_border_opacity (`PRIMARY`)
- **DON'T:** DO NOT operate cross-company Just-In-Time (JIT) supply chains with erratic, unsmoothed order flows without cross-company optimization or border-responsive flexible pricing.
- **WHEN:** When JIT inventory flows cross corporate boundaries between independent suppliers and buyers rather than staying inside one vertically integrated firm.
- **WHY:** Critical demand and capacity information is lost at every company border; without cross-company optimization or dynamic pricing that transmits border signals, only steady, predictable flows prevent upstream suppliers from missing sudden shifts and stalling.
- **PROOF:** HN Veteran freemint in the HN supply chain bottlenecks thread, diagnosing how information loss at company borders breaks JIT unless flows remain steady, centrally coordinated, or dynamically priced. ([source](https://news.ycombinator.com/item?id=29029825))

### `OPS-035` — aviation_operations (`ENCYC`)
- **DON'T:** DO NOT restrict crew resource management training and safety communication solely to pilots and flight engineers while excluding cabin crew.
- **WHEN:** Commercial multi-crew passenger operations coordinating abnormal or emergency situations across the flight deck and cabin.
- **WHY:** Siloing safety communication inside the flight deck creates organizational barriers that cut off flight attendants as an additional layer of anomaly observation and collaborative problem solving.
- **PROOF:** NASA expanded "cockpit resource management" to "crew resource management" in 1979 to cover all aircraft crew, and United Airlines trained flight attendants alongside pilots, with studies showing reduced communication barriers and more effective problem solving. ([source](https://en.wikipedia.org/wiki/Crew_resource_management))

### `OPS-036` — global_supply_chain_logistics (`ENCYC`)
- **DON'T:** DO NOT build critical intercontinental freight schedules on single-channel maritime chokepoints without two-channel bypass redundancy or disruption buffers.
- **WHEN:** Routing Europe–Asia–Middle East container traffic through canals containing single-lane segments with zero overtaking or bypass capability.
- **WHY:** A single grounding outside a two-channel section physically seals 100% of directional throughput, generating exponential queue growth (369 queued vessels in five days) and multi-billion-dollar daily cargo freezes ($9.6B/day) while salvage proceeds.
- **PROOF:** 2021 Suez Canal obstruction: 'The obstruction occurred south of the two-channel section of the canal, so other ships could not pass... tying up goods worth an estimated US$9.6 billion per day. By 28 March, at least 369 ships were queuing to pass through the canal.' ([source](https://en.wikipedia.org/wiki/2021_Suez_Canal_obstruction))

### `OPS-037` — manufacturing_operations (`ENCYC`)
- **DON'T:** DO NOT adopt Just-In-Time (JIT) minimal-inventory receiving without fast, high-quality production processes and immediate worker-level abnormality correction.
- **WHEN:** Manufacturing facilities shifting from buffered inventory to on-demand Lean/JIT scheduling.
- **WHY:** Receiving goods only when needed strips away stock buffers that absorb defects and delays; if line processes are slow, low-quality, or fail to correct abnormalities immediately at the operator level, on-demand fulfillment stalls.
- **PROOF:** Lean manufacturing depends on pairing on-demand production ("produce only what is needed, when it is needed") with immediate abnormality correction, bottom-up worker process improvement, and fast, high-quality processes capable of generating on demand. ([source](https://en.wikipedia.org/wiki/Lean_manufacturing))

### `OPS-038` — maritime_logistics (`ENCYC`)
- **DON'T:** DO NOT rely on spill-contingency plans designed around overland road access when operating tankers in remote maritime corridors reachable only by air or sea.
- **WHEN:** Crude-oil supertanker transit through isolated coastal waters lacking road infrastructure (e.g., Prince William Sound, Alaska).
- **WHY:** Restricting all response mobilization to helicopters, planes, and boats severely bottlenecks personnel and equipment staging, rendering pre-written containment plans unworkable while spilled crude spreads across hundreds of miles of coastline.
- **PROOF:** During the March 24, 1989 Exxon Valdez spill (>10 million US gallons), Prince William Sound's helicopter-, plane-, and boat-only access made government and industry response difficult and existing response plans hard to implement, oiling 1,300 miles of coastline. ([source](https://en.wikipedia.org/wiki/Exxon_Valdez_oil_spill))

### `OPS-039` — maritime_navigation (`ENCYC`)
- **DON'T:** DO NOT transit narrow single-channel maritime waterways with ultra-large container ships in strong winds without accounting for crosswind drift and bank clearance.
- **WHEN:** Piloting 400 m-class (200,000+ ton) container vessels through confined single-lane canal segments during high-wind events.
- **WHY:** Strong crosswinds acting on massive hull/container sail area—compounded by technical or human errors—can push a 400 m vessel sideways across a narrow channel until both bow and stern ground firmly on opposite banks, locking the ship across the waterway until heavy multi-tug salvage (14 tugs over 6 days) frees it.
- **PROOF:** 2021 Suez Canal obstruction: 'The 400-metre-long (1,300 ft), 224,000-ton, 20,000 TEU vessel was buffeted by strong winds... ended up wedged across the waterway with its bow and stern stuck on opposite canal banks.' ([source](https://en.wikipedia.org/wiki/2021_Suez_Canal_obstruction))

### `OPS-040` — maritime_risk_and_salvage (`ENCYC`)
- **DON'T:** DO NOT model maritime catastrophe exposure around hull construction cost or assume low capped per-passenger settlements will contain liability.
- **WHEN:** Underwriting, reserving capital, or structuring post-grounding settlements and salvage operations for large passenger vessels.
- **WHY:** Two-thirds of survivors reject capped low settlements (€11,000), while multi-year marine salvage (parbuckling, welding flotation sponsons, refloating, long-distance towing, and scrapping—plus salvage-crew fatalities) escalates total disaster cost past three times the original vessel construction price ($2B vs. $612M).
- **PROOF:** 'total cost of the disaster, including victims' compensation, refloating, towing and scrapping costs, is estimated at $2 billion, more than three times the ship's $612 million construction cost. Costa Cruises offered compensation to passengers (to a limit of €11,000 per person)... however, only one third of the survivors took the offer.' Plus one salvage worker died during recovery. ([source](https://en.wikipedia.org/wiki/Costa_Concordia_disaster))

### `OPS-041` — operations_management (`ENCYC`)
- **DON'T:** DO NOT confine Lean optimization solely to shop-floor inventory reduction (JIT) while leaving cycle, flow, and throughput delays untouched in marketing and customer service.
- **WHEN:** Enterprise-wide Lean initiatives intended to optimize end-to-end customer value rather than isolated warehouse holding costs.
- **WHY:** Cutting inventory alone removes holding waste only on the production floor, leaving downstream cycle, flow, and throughput bottlenecks intact in marketing and customer service and degrading overall customer delivery.
- **PROOF:** Lean manufacturing research distinguishes JIT's narrow inventory-strategy focus from Lean's requirement to reduce cycle, flow, and throughput times across the entire system, including marketing and customer service. ([source](https://en.wikipedia.org/wiki/Lean_manufacturing))

### `OPS-042` — retail_supply_chain (`ENCYC`)
- **DON'T:** DO NOT execute a rapid, mass-scale retail store rollout into a new country while carrying higher prices and a narrower product selection than local incumbents and your domestic stores.
- **WHEN:** Cross-border big-box retail expansion acquiring bulk legacy store leases against entrenched low-price national competitors (e.g., Walmart Canada).
- **WHY:** Simultaneous nationwide store openings lock in heavy fixed lease and operating costs across over a hundred locations before assortment and pricing are competitive, driving customers to incumbents and compounding unit deficits into multi-billion-dollar insolvency.
- **PROOF:** Target Canada acquired Zellers leases in 2011, scaled to 133 stores between March 2013 and January 2015 with higher prices and limited selection vs. US Target and Walmart Canada, lost $2.1 billion, and shut down all stores by April 12, 2015. ([source](https://en.wikipedia.org/wiki/Target_Canada))

### `OPS-043` — safety_engineering (`ENCYC`)
- **DON'T:** DO NOT rely on a single defensive layer or homogeneous safeguard in human-operated safety systems without stacking distinct types of defenses behind it.
- **WHEN:** Designing risk-mitigation architectures for aviation, engineering, healthcare, emergency response, or IT defense-in-depth systems.
- **WHY:** Human and organizational defenses inevitably contain random weaknesses ("holes"); without distinct, independent defensive layers stacked behind the first, a single lapse lets a threat propagate directly into system failure.
- **PROOF:** James T. Reason's Swiss cheese model ("cumulative act effect") demonstrates that every defensive slice contains randomly placed and sized holes, requiring different types of layered defenses behind one another to stop a lapse from becoming a realized accident. ([source](https://en.wikipedia.org/wiki/Swiss_cheese_model))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `OPS-044` — aviation_human_factors (`PRIMARY`)
- **DON'T:** DO NOT design primary cockpit flight instruments or night-mode displays as dark markings on bright white backgrounds.
- **WHEN:** Flight-deck analog dial and digital display design operating across both harsh direct-sunlight shadows and dark night-flight conditions.
- **WHY:** Strong cockpit shadows cast across a white dial face obscure black hands and numerals in daylight, while illuminating a white background at night emits excessive ambient glow that breaks the pilot's scotopic night-vision adaptation to outside terrain and traffic.
- **PROOF:** Cockpit instrument standardization since 1937/1939 uses white-on-black dials on dull black/matte-grey panels because inverted white faces suffer daylight shadow washout and excessive red/white electroluminescent or reflective glow at night, ruining outside dark adaptation. ([source](https://aviation.stackexchange.com/a/51875))

### `OPS-045` — aviation_human_factors (`PRIMARY`)
- **DON'T:** DO NOT replace all-uppercase lettering with mixed-case text on compact cockpit displays and instrument labels dominated by short abbreviations.
- **WHEN:** When designing cockpit instrument bezels, glass-cockpit symbology, or terse control labels (e.g., ALT, HDG, NO STEP) constrained by small bounding boxes.
- **WHY:** Mixed-case typography gains reading speed from whole-word shape recognition in natural-language prose, which provides no benefit for short opaque abbreviations that pilots read as discrete symbols; meanwhile, reserving vertical space for ascenders and descenders forces mixed-case characters to roughly half the height of uniform-height capitals in the same panel footprint, degrading legibility at cockpit viewing distances.
- **PROOF:** 'Capitals are fixed height and allow for twice larger letters (thus more readable) within the same amount of space... Mixed case has superior readability for natural English, but the language used in aviation is a specific lingo with heavy use of abbreviations. The word-recognition advantage you use reading this post would not initially work in reading "ALT" or "HDG".' ([source](https://aviation.stackexchange.com/a/72502))

### `OPS-046` — hub_sort_labor_incentives (`PRIMARY`)
- **DON'T:** Do not pay hub-and-spoke night-sort workers strictly by the hour and rely on moral persuasion when network integrity requires finishing the entire shift rapidly.
- **WHEN:** Operating a time-critical central sorting operation where every nightly batch must finish before outbound dispatch deadlines and hourly wages reward slower completion.
- **WHY:** Hourly pay creates a direct financial incentive for workers to stretch the shift for extra wages; moral appeals cannot override economic reinforcement, delaying the entire downstream delivery network until incentives reward shift completion.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Federal Express failed to clear its nightly central package sort on time despite moral persuasion while paying night workers by the hour, and only solved the breakdown when it switched to paying by the shift. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `OPS-047` — operations_economics (`ENCYC`)
- **DON'T:** DO NOT factor unrecoverable retrospective expenditures (sunk costs) into future repair, continuation, or capital-allocation decisions.
- **WHEN:** Forward resource-allocation or asset-maintenance choices (e.g., whether to keep repairing a vehicle or property) where prior outlays cannot be recovered.
- **WHY:** Past costs cannot be recouped regardless of future action; weighting irrecoverable spending distorts comparison of avoidable prospective costs, trapping decision-makers into throwing good money after bad assets.
- **PROOF:** Economic decision theory establishes that sunk costs are unrecoverable and irrelevant compared with avoidable prospective costs, yet people routinely let prior expenditures on cars or houses distort future repair decisions. ([source](https://en.wikipedia.org/wiki/Sunk_cost))
