# Railways, Signaling, Freight & High-Speed Transit — Negative-Space Constraints (`36` verified)

> Sun kink buckling, Lac-Mégantic runaway, hot-box derailments, SPAD & rolling contact fatigue  
> **Compressed constraints:** `36` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `RAIL-001` — air_brake_failsafe_logic
- **DON'T:** NEVER design or configure a railway air brake system so that positive air-line pressure is required to apply the brakes rather than to release them.
- **WHEN (Context/Regime):** Multi-car railway rolling stock operating with compressed-air continuous braking.
- **WHY IT BREAKS:** In a fail-safe Westinghouse system, full air pressure holds brakes released while pressure reduction or loss applies them; requiring positive pressure to brake would leave cars unbraked upon train-line pressure loss or rupture.
- **PROOF:** George Westinghouse fail-safe railway air brake (patented April 13, 1869). ([source](https://en.wikipedia.org/wiki/Railway_air_brake))

### `RAIL-002` — air_brake_reservoir_charge
- **DON'T:** NEVER dispatch or attempt to operate Westinghouse-air-braked railcars without adequately charged per-car air reservoirs.
- **WHEN (Context/Regime):** Charging, releasing, and braking multi-car trains equipped with Westinghouse compressed-air brakes.
- **WHY IT BREAKS:** Brake application upon train-line air pressure reduction relies on compressed air stored locally in each car's reservoir; uncharged reservoirs deprive cars of stored braking energy when line pressure drops.
- **PROOF:** Westinghouse railway air brake per-car reservoir architecture. ([source](https://en.wikipedia.org/wiki/Railway_air_brake))

### `RAIL-003` — commuter_speed_control
- **DON'T:** NEVER operate multi-car commuter trains above safe speed limits on alignments adjacent to buildings or tight urban corridors.
- **WHEN (Context/Regime):** Multi-car commuter rail service (e.g., 7-car trainsets) approaching urban junctions/stations adjacent to residential or commercial buildings.
- **WHY IT BREAKS:** Excessive speed causes the train to leave the tracks; the kinetic weight of trailing cars drives lead carriages into adjacent structures, forcing the lead car into ground-floor spaces and crushing the second car into an L-shape against building corners.
- **PROOF:** 2005 Amagasaki derailment on JR West Fukuchiyama Line (106 passengers and driver killed, 562 injured). ([source](https://en.wikipedia.org/wiki/2005_Amagasaki_derailment))

### `RAIL-004` — freight_securement
- **DON'T:** NEVER leave a loaded hazardous-freight train unattended on a sloped main line without an independent backup safety mechanism.
- **WHEN (Context/Regime):** Heavy hazardous-liquid unit train (73 cars of Bakken Formation crude oil) parked on a 1.2% main-line grade
- **WHY IT BREAKS:** Without an attendant or backup safety system, loss of primary braking allows gravity to accelerate the consist down the 1.2% grade into populated areas, derailing and exploding multiple tank cars (>30 buildings destroyed, widespread petroleum contamination).
- **PROOF:** Lac-Mégantic rail disaster (73-car Bakken crude oil train, 47 killed, 1 km blast radius) ([source](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster))

### `RAIL-005` — freight_securement
- **DON'T:** NEVER park a heavy freight consist on a 1.2% or steeper grade with an insufficient number of manually applied handbrakes.
- **WHEN (Context/Regime):** Stationary loaded freight cars held on a 1.2% descending main-line grade
- **WHY IT BREAKS:** Down-slope gravitational force of the heavy consist overcomes insufficient handbrake friction once primary holding fades, initiating an uncontrolled runaway derailment.
- **PROOF:** Lac-Mégantic rail disaster (TSB Canada principal finding: failure to set enough handbrakes) ([source](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster))

### `RAIL-006` — high_speed_corridor_design
- **DON'T:** NEVER construct or retain road-grade level crossings on high-speed railway corridors instead of overpasses or tunnels.
- **WHEN (Context/Regime):** High-speed rail lines intersecting roadways, paths, or runways
- **WHY IT BREAKS:** At-grade intersections expose high-speed trains to road-traffic intrusions that are incompatible with high-speed kinetic energy and stopping distances; grade separation via overpass or tunnel is required.
- **PROOF:** European high-speed rail operations (virtually non-existent road-grade crossings vs >100,000 conventional European crossings) ([source](https://en.wikipedia.org/wiki/Level_crossing))

### `RAIL-007` — high_speed_operations
- **DON'T:** NEVER continue running a high-speed train over railroad switches (points) without halting after a wheel rim fracture or abnormal running event.
- **WHEN (Context/Regime):** High-speed passenger consist approaching turnouts/switches after wheel-rim failure
- **WHY IT BREAKS:** Passing over switch points with a broken wheel causes the detached rim segment to jam and reverse the points mid-consist, forcing trailing carriages onto a diverging track and causing catastrophic derailment.
- **PROOF:** Eschede train disaster (failure to stop train before switch points) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-008` — high_speed_operations
- **DON'T:** NEVER enter a sharp terminal-approach curve at over twice its posted 80 km/h (50 mph) speed limit.
- **WHEN (Context/Regime):** High-speed train approaching a bend ~4 km outside a station posted at 80 km/h (50 mph)
- **WHY IT BREAKS:** Entering the curve at >160 km/h (over 2x posted speed) exceeds lateral flange and curve containment limits, derailing all 13 train cars and overturning four passenger coaches.
- **PROOF:** Santiago de Compostela derailment (Alvia high-speed train, 79 killed, 178 injured) ([source](https://en.wikipedia.org/wiki/Santiago_de_Compostela_derailment))

### `RAIL-009` — high_speed_rolling_stock
- **DON'T:** DO NOT deploy high-speed train wheel designs whose rim geometry permits fatigue crack initiation under service loads.
- **WHEN (Context/Regime):** High-speed passenger rail operations (e.g., ICE 1 on Hanover-Hamburg line)
- **WHY IT BREAKS:** A single fatigue crack propagates to fracture on the wheel rim; a detached rim fragment catches in a railroad switch (points), throwing the switch under the moving train and splitting carriages across two tracks.
- **PROOF:** Eschede train disaster (ICE 1, 101 killed, >=88 injured) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-010` — hsr_signal_integrity
- **DON'T:** NEVER rely on moderate cruising speeds (<=99 km/h / 62 mph) as a safety margin when signaling systems fail to warn a following train of a stationary train on the same track.
- **WHEN (Context/Regime):** High-speed rail lines (including elevated viaduct sections) even when trains travel at <=99 km/h (62 mph).
- **WHY IT BREAKS:** Faulty signal design that fails to detect or warn of a stationary preceding train allows a following train to strike it from behind, causing catastrophic derailment and viaduct carriage falls even below true high-speed regimes.
- **PROOF:** 2011 Wenzhou high-speed train collision on the Yong-Tai-Wen railway viaduct (40 killed, >=192 injured, 4 carriages fell off viaduct). ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))

### `RAIL-011` — loading_gauge_clearance
- **DON'T:** NEVER operate a rail vehicle or cargo load whose 2D cross-section exceeds the corridor's loading gauge envelope.
- **WHEN (Context/Regime):** Rolling stock sizing and freight load configuration on any railway track corridor.
- **WHY IT BREAKS:** All rail vehicles and maximum-sized loads must stay inside the 2D loading gauge envelope encompassing the track and vehicle cross-section; exceeding it violates guaranteed trackside clearances.
- **PROOF:** Railway loading gauge 2D maximum vehicle-and-load envelope rule. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-012` — pneumatic_braking
- **DON'T:** NEVER operate a train without verifying that air-brake pipe valves between every wagon are open along the entire consist.
- **WHEN (Context/Regime):** Multi-wagon trains coupled with continuous air-brake piping after switching or crew intervention
- **WHY IT BREAKS:** An accidentally closed inter-wagon pipe valve isolates all downstream wagons from air-brake actuation, drastically reducing total braking power so the train cannot stop safely and becomes a runaway.
- **PROOF:** 1953 Pennsylvania Railroad train wreck and 1988 Gare de Lyon train accident ([source](https://en.wikipedia.org/wiki/Runaway_train))

### `RAIL-013` — post_buckling_capacity
- **DON'T:** NEVER apply additional unredistributed load to an already buckled structural member unless the surrounding assemblage is explicitly engineered for post-buckling load sharing or buckled-skin load carrying.
- **WHEN (Context/Regime):** Structural members that have already deformed past critical buckling load without immediate complete collapse.
- **WHY IT BREAKS:** Incremental loading beyond the buckling point triggers large, unpredictable deformations and can cause complete loss of the member's load-carrying capacity unless loads redistribute into an engineered surrounding structure.
- **PROOF:** Post-buckling collapse behavior vs. engineered aircraft thin-skin post-buckling load redistribution. ([source](https://en.wikipedia.org/wiki/Buckling))

### `RAIL-014` — rail_metallurgy_maintenance
- **DON'T:** NEVER maintain full line speed over mainline rail sections exhibiting unaddressed rolling contact fatigue (RCF) defects.
- **WHEN (Context/Regime):** High-speed or high-tonnage mainline steel rails accumulating rolling contact fatigue
- **WHY IT BREAKS:** Cyclic wheel loads propagate RCF cracks through the rail until brittle/sudden rail fracture occurs under traffic, derailing passenger trains at line speed.
- **PROOF:** Hatfield rail crash (4 killed, >70 injured; nationwide speed restrictions) ([source](https://en.wikipedia.org/wiki/Hatfield_rail_crash))

### `RAIL-015` — rail_wheel_tribology
- **DON'T:** NEVER leave rails or wheels containing subsurface crack-like flaws such as white etching cracks in continued cyclic rolling/sliding service.
- **WHEN (Context/Regime):** Wheel-on-rail rolling/sliding contact where small contact patches create very high contact pressure
- **WHY IT BREAKS:** Repeated passes of high contact-pressure wheels nucleate white etching cracks that grow and coalesce into larger cracks, producing surface spalling or complete rail break and derailment.
- **PROOF:** Rolling contact fatigue (RCF) rail break and surface spalling failure mechanism ([source](https://en.wikipedia.org/wiki/Rolling_contact_fatigue))

### `RAIL-016` — signaling_manual_authority
- **DON'T:** NEVER permit a train to pass stop boards, hand signals, or a limit point specified by verbal or written railway regulations without explicit movement authority.
- **WHEN (Context/Regime):** Degraded, shunting, or manually controlled railway movements governed by stop boards, hand signals, or verbal/written regulatory authorisations (distinct from buffer stops).
- **WHY IT BREAKS:** Crossing manual or regulatory stop boundaries without authority constitutes a Signal Passed at Danger (SPAD), violating safe block/track occupancy protection when automated signaling is absent or bypassed.
- **PROOF:** Directive 2014/88/EU Signal Passed at Danger (SPAD) unauthorised movement criteria (excluding buffer stops). ([source](https://en.wikipedia.org/wiki/Signal_passed_at_danger))

### `RAIL-017` — signaling_movement_authority
- **DON'T:** NEVER allow any part of a train to proceed past a trackside colour-light signal or semaphore at danger, past an order to stop when a Train Protection System (TPS) is non-operational, or beyond the end of a TPS safety-related movement authority.
- **WHEN (Context/Regime):** Any mainline or transit railway operation operating under trackside signals, semaphores, or an active/degraded Train Protection System (TPS).
- **WHY IT BREAKS:** Proceeding beyond authorised movement boundaries constitutes an unauthorised movement (SPAD/SSO), eliminating signal-enforced train separation and creating immediate collision or overrun hazards.
- **PROOF:** Directive 2014/88/EU Signal Passed at Danger (SPAD) / US Stop Signal Overrun (SSO) definition. ([source](https://en.wikipedia.org/wiki/Signal_passed_at_danger))

### `RAIL-018` — structural_buckling_mechanics
- **DON'T:** NEVER design compressive columns or shear-loaded plates solely against material yield/failure stress without checking Euler's critical load and Johnson's parabolic buckling criteria.
- **WHEN (Context/Regime):** Structural components under gradually increasing axial compression or shear loading.
- **WHY IT BREAKS:** Once load reaches the critical buckling threshold, sudden geometric deformation (column bowing or plate wrinkling) occurs even while internal material stresses remain well below material failure limits.
- **PROOF:** Euler's critical load and Johnson's parabolic structural buckling instability. ([source](https://en.wikipedia.org/wiki/Buckling))

### `RAIL-019` — structure_gauge_clearance
- **DON'T:** NEVER allow bridges, platforms, or lineside equipment to encroach inside the railway structure gauge outline.
- **WHEN (Context/Regime):** Design, placement, and maintenance of bridges, station platforms, and lineside equipment along rail corridors.
- **WHY IT BREAKS:** The structure gauge defines the protected clearance boundary around the loading gauge; any structural encroachment inside this outline creates direct collision risk for compliant trains and loads.
- **PROOF:** Railway structure gauge non-encroachment standard. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-020` — track_civil_structures
- **DON'T:** NEVER locate unshielded concrete overpass support pillars immediately downstream of high-speed railroad switches without derailment containment.
- **WHEN (Context/Regime):** High-speed railway lines with road overpasses positioned directly beyond turnouts/points
- **WHY IT BREAKS:** Carriages split onto separate tracks at a fouled switch derail laterally into the bridge piers, collapsing the concrete road deck directly onto passenger coaches and causing rear cars and the rear power car to slam into the wreckage.
- **PROOF:** Eschede train disaster (collapsed concrete road bridge crushing two carriages) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-021` — track_gauge_compatibility
- **DON'T:** NEVER route rail vehicles onto a railway network whose track gauge does not match the vehicle's wheelsets.
- **WHEN (Context/Regime):** Rolling stock deployment or cross-network operation between railway lines.
- **WHY IT BREAKS:** Track gauge fixes the exact distance between the two rails; incompatible wheelset spacing physically prevents safe vehicle operation and blocks cross-network interoperability.
- **PROOF:** Track gauge wheelset compatibility constraint across rail networks. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-022` — traction_electrification_safety
- **DON'T:** NEVER install an exposed continuous live third rail along street-running or non-grade-separated alignments.
- **WHEN (Context/Regime):** Street-running tramways or rail corridors not fully segregated from the outside environment.
- **WHY IT BREAKS:** An exposed rigid live conductor rail alongside or between running rails creates an unacceptable electrical injury hazard unless isolated by full grade separation or replaced by segmented ground-level power energized only under a covering vehicle.
- **PROOF:** Third-rail grade-separation safety constraint vs. street-running segmented ground-level power supply. ([source](https://en.wikipedia.org/wiki/Third_rail))

### `RAIL-023` — yard_and_siding_operations
- **DON'T:** NEVER leave parked trains or cut-off railcars unsecured without tying down a sufficient number of manual hand brakes.
- **WHEN (Context/Regime):** Parked consists or cut-off railcars left stationary adjacent to or grading toward main-line tracks
- **WHY IT BREAKS:** Without adequate manual hand brakes tied down, unbraked rolling stock rolls onto the active main line, resulting in derailment or collision with another train.
- **PROOF:** Runaway train wrecks from unattended rolling stock rolling onto main lines ([source](https://en.wikipedia.org/wiki/Runaway_train))

## Tier A — Repeated Empirical Failure Modes & Postmortems (10)

### `RAIL-024` — braking_safety_systems
- **DON'T:** NEVER rely on a dead man's control to prevent unattended rolling stock movement when the underlying brake system is degraded or non-functional.
- **WHEN (Context/Regime):** Unattended locomotives or rolling stock fitted with dead man's controls
- **WHY IT BREAKS:** A dead man's control only triggers braking commands; if the brakes themselves are unpressurized, isolated, or otherwise non-functional, the control cannot arrest rolling stock movement.
- **PROOF:** Runaway train failure mode (dead man's control dependency on working brakes) ([source](https://en.wikipedia.org/wiki/Runaway_train))

### `RAIL-025` — freight_operations_and_hazmat
- **DON'T:** NEVER increase freight train lengths and tonnage under Precision Scheduled Railroading (PSR) while cutting per-train crew, deferring maintenance, and operating without modern brake safety standards on hazmat routes.
- **WHEN (Context/Regime):** Long, heavy Class I freight consists transporting hazardous materials under PSR staffing and legacy brake regulations
- **WHY IT BREAKS:** Combining longer, heavier trains with reduced crew per train, under-invested maintenance, and legacy brake regulations reduces inspection and braking safety margins, culminating in massive hazmat pileups, multi-day fires, toxic HCl/phosgene plumes, and widespread soil/water contamination.
- **PROOF:** East Palestine, Ohio, train derailment (38 hazmat cars derailed, HCl and phosgene release, 1-mile evacuation, >167,000 tons contaminated soil) ([source](https://en.wikipedia.org/wiki/East_Palestine%2C_Ohio%2C_train_derailment))

### `RAIL-026` — low_adhesion_railhead
- **DON'T:** NEVER apply full traction power or unmodified braking profiles over railheads contaminated by fallen leaves ("leaves on the line").
- **WHEN (Context/Regime):** Rail operations during autumn leaf-fall or railhead contamination events reducing wheel-rail contact friction.
- **WHY IT BREAKS:** Fallen leaves adhering to the top surface of the railhead drastically lower wheel-rail friction, causing wheelslip when taking power, wheelslide during braking, and in extreme cases rendering the track temporarily unusable.
- **PROOF:** Slippery rail / low railhead adhesion ("leaves on the line") operational degradation. ([source](https://en.wikipedia.org/wiki/Slippery_rail))

### `RAIL-027` — passenger_crashworthiness
- **DON'T:** DO NOT equip high-speed passenger coaches with emergency windows that resist rapid breaking during crash egress.
- **WHEN (Context/Regime):** High-speed passenger carriages following high-energy derailment or structural crush
- **WHY IT BREAKS:** When doors jam or coaches are crushed by collapsed infrastructure, overly resistant glazing delays passenger escape and blocks rescue access into the wreckage.
- **PROOF:** Eschede train disaster (post-crash redesign of train windows for emergency breakage) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-028` — rolling_stock_bearings
- **DON'T:** DO NOT continue operating rolling-contact bearings, gears, or coated/hybrid-ceramic interfaces once alternating stress fields initiate pitting or delamination.
- **WHEN (Context/Regime):** Rolling/sliding components in conventional bearing steels, hybrid ceramics, or overlay coatings under alternating stress fields
- **WHY IT BREAKS:** Cyclic rolling/sliding contact stress drives progressive material removal—from micro- and macro-pitting in steels to overlay delamination in hybrid ceramics and coatings—culminating in structural fracture.
- **PROOF:** Rolling contact fatigue (RCF) micro-/macro-pitting and delamination mechanism ([source](https://en.wikipedia.org/wiki/Rolling_contact_fatigue))

### `RAIL-029` — signaling_and_atp
- **DON'T:** NEVER operate trains on critical or statutory corridors without automatic train protection (such as Positive Train Control) that bounds travel to an explicit movement authority.
- **WHEN (Context/Regime):** Mainline rail corridors carrying freight or passengers subject to overspeed or authority-overrun risk
- **WHY IT BREAKS:** Without PTC monitoring train location against an explicit movement authority and halting the train upon invalidation, unsafe movement or human overspeed error goes unarrested.
- **PROOF:** US Positive Train Control (PTC) mandate across statutory-required trackage (operational Dec 29, 2020) ([source](https://en.wikipedia.org/wiki/Positive_train_control))

### `RAIL-030` — signaling_and_track_protection
- **DON'T:** DO NOT allow an uncontrolled or errant rail movement to stay routed onto a high-consequence main line when derails or catch points can deliberately derail it.
- **WHEN (Context/Regime):** Emergency runaway or unauthorized movement approaching conflicting main-line traffic or hazards
- **WHY IT BREAKS:** Failing to divert an uncontrolled consist off the rails via derails or catch points allows it to reach occupied tracks or high-consequence zones, turning a localized derailment into a much deadlier accident.
- **PROOF:** Deliberate derailment emergency protection via derails and catch points ([source](https://en.wikipedia.org/wiki/Derailment))

### `RAIL-031` — traction_power_distribution
- **DON'T:** NEVER select low-voltage DC third-rail electrification (<=750 V) for long-distance main-line railways requiring wide substation spacing.
- **WHEN (Context/Regime):** Long-distance main-line railway electrification design (outside small-tunnel rapid transit/metro niches).
- **WHY IT BREAKS:** Low third-rail operating voltages (rarely above 750 V DC) cannot support the long distances between electrical substations achieved by higher-voltage overhead line systems.
- **PROOF:** Third-rail <=750 V substation spacing limitation relative to high-voltage overhead lines. ([source](https://en.wikipedia.org/wiki/Third_rail))

### `RAIL-032` — wheel_rail_braking_lockup
- **DON'T:** NEVER allow a locomotive or railcar wheelset to lock and stop rotating while the train remains in motion during emergency braking or low-adhesion conditions.
- **WHEN (Context/Regime):** Emergency brake applications or slippery rail conditions caused by autumn fallen leaves or winter ice.
- **WHY IT BREAKS:** When a non-rotating steel wheel slides against hardened steel rails, localized frictional scraping ablates the wheel tread, creating a structural flat spot (spalling/shelling).
- **PROOF:** Rail wheel flat spot (spalling / shelling) ablation defect. ([source](https://en.wikipedia.org/wiki/Flat_spot))

### `RAIL-033` — wheel_rail_contact_maintenance
- **DON'T:** NEVER neglect rail-head fatigue, wheel-rim wear, or longitudinal rail movement under traction and braking forces on adhesion railways.
- **WHEN (Context/Regime):** Adhesion railways relying on frictional grip at the wheel-rail contact patch for propulsion, braking, and centering forces.
- **WHY IT BREAKS:** Running friction and transmitted traction/braking forces at the contact patch increase energy consumption, induce fatigue damage and wear on rail heads and wheel rims, and physically displace rails.
- **PROOF:** Adhesion railway wheel-rail contact-patch wear and rail-movement degradation. ([source](https://en.wikipedia.org/wiki/Adhesion_railway))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (3)

### `RAIL-034` — accident_response_forensics
- **DON'T:** NEVER conduct hasty on-site burial of derailed carriages, rush crash-site clearance, or restrict media coverage following a high-speed rail disaster.
- **WHEN (Context/Regime):** Immediate post-accident rescue and investigation phase after a major passenger rail derailment or collision.
- **WHY IT BREAKS:** On-site burial of derailed rolling stock and censorship directives provoke public backlash, erode public confidence in high-speed rail, reduce passenger volume, and force network-wide construction suspensions and speed cuts.
- **PROOF:** Aftermath of the 2011 Wenzhou train collision (ridership drop, HSR construction suspension, and network speed reductions). ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))

### `RAIL-035` — infrastructure_stewardship
- **DON'T:** NEVER fragment track stewardship between an infrastructure owner and maintenance contractors without verified staff awareness of maintenance procedures and closed-loop communication.
- **WHEN (Context/Regime):** Privatized or contracted railway maintenance regimes (infrastructure owner + track contractor)
- **WHY IT BREAKS:** Lack of cross-organization communication and staff unfamiliarity with maintenance procedures allow known RCF rail defects to remain unremediated until catastrophic rail failure.
- **PROOF:** Hatfield rail crash (Railtrack and Balfour Beatty guilty of health and safety breaches; Railtrack administration) ([source](https://en.wikipedia.org/wiki/Hatfield_rail_crash))

### `RAIL-036` — rail_safety_management
- **DON'T:** NEVER allow railway officials to omit or fail to carry out due operational management procedures during signaling malfunctions.
- **WHEN (Context/Regime):** High-speed rail operations experiencing signal system faults or degraded block supervision.
- **WHY IT BREAKS:** Combining underlying railway signal design defects with management failures to execute due operational procedures removes procedural safeguards and leads directly to multi-train collisions.
- **PROOF:** December 2011 official investigation findings of the Wenzhou train collision. ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))
