# Piloting, IFR/IMC & ATC (`314` constraints)

> Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (268)

### `AVIA-006` — aircraft_turnaround_maintenance_isolation (`PRIMARY`)
- **DON'T:** Do NOT re-engage a tagged-out circuit breaker on a faulted dual-channel FQIS processor during an aircraft turnaround to verify an earlier diagnosis without restoring single-channel isolation (or grounding the aircraft if gauges remain blank).
- **WHEN:** During a line turnaround when channel 2 of a dual-channel FQIS processor with a failover-lockup bug has been collared/tagged out under an MEL to keep healthy channel 1 online.
- **WHY:** Powering both channels up simultaneously re-triggers the processor's fault-transfer flaw, locking the system onto the defective channel and wiping out cockpit fuel indications right before the next crew arrives.
- **PROOF:** At Dorval Airport on July 23, 1983 ('The WORST Pilot Mistakes In Aviation!'), an avionics technician alone in the Air Canada Boeing 767 C-GAUN cockpit re-engaged the yellow-tagged channel 2 FQIS breaker to power both channels and verify the Edmonton diagnosis, causing all cockpit fuel gauges to immediately go blank again. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-009` — airline_spare_parts_dispatch_readiness (`PRIMARY`)
- **DON'T:** Do NOT send an airline fleet's sole spare safety-critical avionics processor (FQIS) away to external test programs without retaining an inspected, serviceable spare on hand.
- **WHEN:** When introducing and operating a new commercial aircraft fleet (e.g., initial Boeing 767 deliveries) with minimal component spare depth.
- **WHY:** If the sole fleet spare is unavailable or returns defective from external testing, a single component failure forces prolonged operations on Minimum Equipment List workarounds with degraded system redundancy across the fleet.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' on the July 1983 Air Canada Boeing 767 C-GAUN incident, Air Canada's only spare FQIS processor was overseas in a manufacturer test program and arrived defective when recalled, leaving the entire fleet with zero replacement backup. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-012` — avionics_redundancy_failover_design (`PRIMARY`)
- **DON'T:** Do NOT design dual-channel safety-critical avionics processors (such as a Fuel Quantity Indicator System) such that a single-channel fault locks the system onto the failed channel instead of automatically transferring to the healthy channel.
- **WHEN:** When a fault occurs in one processing channel of a dual-redundant cockpit instrumentation computer.
- **WHY:** Failure to complete automatic fault isolation and channel transfer leaves the system frozen on the broken channel, causing total loss of cockpit instrument indication despite an intact redundant channel.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' detailing the July 1983 Air Canada Boeing 767 C-GAUN incident, a design flaw in the FQIS processor prevented automatic failover from defective channel 2 to healthy channel 1, causing all cockpit fuel gauges to go dark until a technician manually pulled both breakers and reset channel 1 only. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-019` — crew_maintenance_handover_communication (`PRIMARY`)
- **DON'T:** Do NOT rely on ambiguous verbal maintenance briefings ('worked on this problem before') that let incoming flight crews assume a fault has been continuously present on prior flights, rather than explicitly clarifying exact defect history against the technical logbook.
- **WHEN:** During pre-flight crew handovers involving recurring avionics defects temporarily cleared via circuit-breaker reset and MEL deferral.
- **WHY:** Ambiguous verbal phrasing induces pilots to misread fault recency and continuity, corrupting their mental model of system health and MEL applicability ahead of flight.
- **PROOF:** On July 23, 1983 in Edmonton on Air Canada Boeing 767 C-GAUN ('The WORST Pilot Mistakes In Aviation!'), when the technician told the outgoing crew he had worked on the FQIS issue before, the captain mistakenly assumed the aircraft had already been flying with that fault the previous day, which was false. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-021` — flight_management_automation_verification (`PRIMARY`)
- **DON'T:** Do NOT rely on a two-pilot glass-cockpit Flight Management System (FMS) to detect, sanity-check, or reject erroneous pilot-entered fuel or performance data.
- **WHEN:** When entering fuel and flight-planning parameters into an automated glass-cockpit FMS on a two-crew wide-body aircraft lacking an onboard flight engineer.
- **WHY:** Without a third crewmember providing an independent human backup, the automated system propagates garbage-in-garbage-out inputs without warning, silently corrupting all downstream range and fuel burn outputs.
- **PROOF:** As recounted in 'The WORST Pilot Mistakes In Aviation!' on the 1983 Air Canada Boeing 767 (registration C-GAUN, Ottawa to Edmonton), removing the flight engineer left two pilots whose FMS blindly computed fuel burn, range, climb, and descent profiles under garbage-in-garbage-out behavior without flagging bad entered data. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-025` — minimum_equipment_list_compliance (`PRIMARY`)
- **DON'T:** Do NOT dispatch an aircraft under a single-channel FQIS Minimum Equipment List (MEL) deferral if cockpit fuel gauges are blank or without performing a manual dripstick check of the fuel load.
- **WHEN:** When dispatching a commercial aircraft with one Fuel Quantity Indicator System channel tagged inoperative under MEL provisions.
- **WHY:** The MEL permits single-channel operation solely because active cockpit display on the healthy channel plus manual dripstick verification preserves fuel-monitoring redundancy; departing with blank gauges leaves pilots with zero in-flight fuel indication.
- **PROOF:** As documented in 'The WORST Pilot Mistakes In Aviation!' regarding Air Canada Boeing 767 C-GAUN in July 1983, the MEL strictly forbade total loss of cockpit fuel indication (requiring grounding if blank) and allowed single-channel flight only when channel 1 gauges displayed fuel and a manual dripstick check replaced lost redundancy. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-050` — asrs_vnav_stepdown_capture (`PRIMARY`)
- **DON'T:** DO NOT rely passively on LNAV/VNAV PATH automation to initiate step-down descents after setting zeros in the altitude alerter at an initial approach fix.
- **WHEN:** When flying an RNP approach with closely spaced waypoints and mandatory descending crossing restrictions (e.g., 5,000 ft at IAF to 4,400 ft at the next fix).
- **WHY:** Even with the FMC programmed and MCP in LNAV/VNAV PATH, setting zeros in the altitude alerter does not guarantee automatic descent initiation, leaving the aircraft level above profile until manual Vertical Speed intervention or an ATC deviation query.
- **PROOF:** NASA ASRS Report ACN 0: Crew on SNA RNP-Z Runway 20R stayed level at 5,000 ft past KLEVR IAF despite LNAV/VNAV PATH and zeros set, missing the mandatory 4,400 ft MNNIE descent until intervening with Vertical Speed and requesting a visual approach. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-051` — asrs_pfd_flicker_imc_disorientation (`PRIMARY`)
- **DON'T:** DO NOT enter IMC or fly an instrument approach behind a flickering or hot Primary Flight Display after dismissing the symptom as a benign screen-temperature issue.
- **WHEN:** When operating VFR on top or preparing for an ILS descent and the glass PFD begins flickering or feels abnormally hot to the touch.
- **WHY:** A thermal or hardware PFD fault that first presents as brief screen flicker can degrade in IMC into erroneous attitude depictions, inducing spatial disorientation, stall buffet, and low-altitude alerts until the pilot transitions to standby attitude instruments.
- **PROOF:** NASA ASRS Report ACN 2: SR22 pilot felt a hot, flickering PFD while VFR on top, opened fresh air vents assuming heat only affected the screen, then entered IMC on ILS 10 where erroneous PFD attitude caused disorientation, stall buffet, and low-altitude alerts. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-052` — asrs_pitot_loss_ahrs_cascade (`PRIMARY`)
- **DON'T:** DO NOT treat an iced-over pitot tube and lost airspeed indication as an isolated minor failure compensable with GPS groundspeed on integrated glass-panel avionics.
- **WHEN:** When descending through icing conditions and pitot heat fails, causing loss of pitot airspeed input on an AHRS-equipped glass cockpit.
- **WHY:** Loss of pitot input alone can corrupt AHRS air-data aiding, cascading within moments into intermittent heading dropouts, false dangerous-attitude flags in standard-rate turns, and total glass-panel faults across attitude, HSI, glideslope, and altimeter down to minimums.
- **PROOF:** NASA ASRS Report ACN 3: BE58 lost pitot heat below 8,000 ft in minimal icing; within moments AHRS flagged false attitudes in holding turns and the entire glass panel faulted repeatedly, forcing backup-instrument ILS flight to 300 ft / 1/2-mile minimums. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-053` — asrs_silent_pressurization_warning_failure (`PRIMARY`)
- **DON'T:** DO NOT depend on the master warning or cabin altitude warning light as the primary detector of cabin depressurization at high cruise altitudes.
- **WHEN:** When cruising above 10,000 ft MSL (such as FL240) in a pressurized turboprop or transport-category aircraft.
- **WHY:** Pressurization warning annunciators can fail to illuminate even when differential pressure drops (5.5 PSI) and cabin altitude climbs past 10,000 ft, allowing silent hypoxia progression unless crews physically scan cabin altitude and differential pressure gauges on cruise checklists.
- **PROOF:** NASA ASRS Report ACN 5: DHC8-100 First Officer discovered 5.5 PSI differential pressure and cabin altitude climbing past 10,000 ft at FL240 during the cruise checklist with zero master warning or cabin altitude warning light illuminated, requiring descent to FL200. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-054` — asrs_tower_unconfirmed_go_around_and_exits (`PRIMARY`)
- **DON'T:** DO NOT pass an inter-position go-around recommendation without verifying Local Controller receipt when terminal-side runway exits are blocked.
- **WHEN:** When a landing aircraft rolls past open terminal-side exits toward occupied taxiways (e.g., G1/G2) while trailing traffic approaches the landing threshold.
- **WHY:** Leaving the landed aircraft on the runway instead of turning it off onto an open opposite-side taxiway, combined with an unconfirmed go-around suggestion between Handoff and Local controllers, allows trailing traffic to cross the threshold over an occupied runway and causes an Operator Error.
- **PROOF:** NASA ASRS Report ACN 6: A320 rolled past G3 while G2/G1 were occupied and was not turned left onto Taxiway Hotel; Handoff's go-around advice was not confirmed by Local, and the trailing MD80 crossed the Runway XXL threshold before self-initiating a go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-055` — asrs_unannounced_final_to_base_maneuver (`PRIMARY`)
- **DON'T:** DO NOT maneuver from an established final approach leg back onto a base leg inside sequenced downwind traffic without immediately advising ATC.
- **WHEN:** When sequenced as number one on final approach (e.g., 3-mile final) with multiple aircraft extended on downwind behind you.
- **WHY:** Tower controllers expect established final traffic to continue straight in and cannot track sudden lateral deviations in time; cutting inside the downwind makes controllers misidentify aircraft in the sequence and creates an immediate near mid-air collision hazard with downwind traffic.
- **PROOF:** NASA ASRS Report ACN 8: At PRC, Aircraft X—number 1 on 3-mile final for Runway 3R ahead of three extended downwind aircraft—maneuvered unannounced onto a right base inside the downwind, causing controller misidentification and an NMAC reported by Aircraft Z. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-056` — asrs_nonstandard_climb_for_go_around (`PRIMARY`)
- **DON'T:** NEVER issue a bare altitude climb instruction instead of standard go-around or missed-approach phraseology to cancel a landing clearance on final.
- **WHEN:** When cancelling an active landing clearance on short final, especially in environments bounded by international borders, adjacent parallel traffic, or high terrain.
- **WHY:** Ambiguous or garbled climb clearances mixed with similar company callsigns delay pilot recognition that landing clearance is cancelled and omit lateral escape instructions, pushing an unplanned go-around toward border airspace, conflicting parallel runway traffic, or nearby 7,900-ft terrain.
- **PROOF:** NASA ASRS Report ACN 9: On visual approach to ELP Runway 22, Tower issued climb-to-7,000 instructions to another company callsign and then to the crew without standard 'go around' phraseology, forcing a late 1,500-AGL go-around boxed in by Ciudad Juarez, parallel traffic, and 7,900-ft terrain. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-057` — asrs_ambiguous_hold_short_post_construction (`PRIMARY`)
- **DON'T:** NEVER act on an ambiguous ATC instruction to 'move up to the hold short line' based on visual assumptions or outdated post-construction taxi charts.
- **WHEN:** When taxiing through an airport segment modified by recent construction where taxiways or holding points (e.g., K4) are missing or misdepicted on the chart.
- **WHY:** When a chart omits or misrepresents post-construction intersections, crews looking ahead toward active runway traffic can mistake a distant runway hold-short line for the cleared taxiway hold-short line, rolling past the intended holding point and triggering a runway incursion.
- **PROOF:** NASA ASRS Report ACN 11: At LLBG, outdated post-construction charts omitted K4; after stopping at Taxiway F on K, Ground told the crew to 'move up to the hold short line,' and both pilots rolled 60-100 ft past Taxiway F toward the visible Runway 21 hold-short line. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-058` — asrs_visual_unstabilized_overspeed_continuation (`PRIMARY`)
- **DON'T:** NEVER continue a high, fast visual approach past final-approach stabilization gates after receiving flap-overspeed or low-altitude SINK RATE warnings.
- **WHEN:** When turning onto short final (around 500 ft AGL or below) in VMC while still high, off-centerline, or above flap speed limitations with the runway assured.
- **WHY:** Visual runway assurance creates confirmation bias to salvage an unstabilized energy state by clicking off the autopilot and forcing the descent, producing multiple overspeed alerts (171 kts vs 165-kt limit) and SINK RATE alerts down to 30 ft AGL with elevated tailstrike or runway-overrun risk.
- **PROOF:** NASA ASRS Report ACN 12: EMB175 crew turned final high at ~500 ft AGL on a VMC visual approach, disconnected autopilot to force the descent, triggered 4-5 'HIGH SPEED' warnings at 171 kts (6 kts over limit) and two 'SINK RATE' warnings at 40-50 ft and 30 ft before landing. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-059` — asrs_nontowered_sun_glare_opposite_traffic (`PRIMARY`)
- **DON'T:** DO NOT cross a non-towered runway hold-short line solely on a silent CTAF frequency and a quick upwind/final visual scan when sun glare obscures the opposite end.
- **WHEN:** When departing into light winds at a non-towered airport where opposite-direction traffic could land silently into or out of sun glare.
- **WHY:** No-radio aircraft using the opposite runway do not appear on CTAF, and low-angle sun glare completely masks an aircraft in the landing flare against the sky or runway surface, putting a departing aircraft directly onto an active head-on collision course.
- **PROOF:** NASA ASRS Report ACN 13: At non-towered CEW holding short of Runway 35 with 6-7 minutes of CTAF silence and winds favoring 35, an FBO vehicle alerted the pilot just before takeoff to a silent light aircraft flaring opposite-direction on Runway 17 hidden by sun glare. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-060` — asrs_nontowered_holdshort_blindspot_and_abort (`PRIMARY`)
- **DON'T:** DO NOT initiate takeoff at a non-towered airport immediately after switching back from an ATC clearance frequency without checking the opposite-runway final, and NEVER continue the roll if opposing traffic appears.
- **WHEN:** When hold-short line geometry faces only the approach end of your departure runway and you were off CTAF copying an IFR clearance in hazy sky conditions.
- **WHY:** Being off CTAF misses position calls from arriving traffic, hold-short orientation physically hides the departure end until entering the runway, and white aircraft blend into haze—so failing to visually clear the opposite final or failing to abort upon sighting causes a runway NMAC.
- **PROOF:** NASA ASRS Report ACN 14: Crew copied an IFR release off CTAF at a hold-short line blind to the Runway 23 final, entered Runway 5 into a hazy sky, encountered a silent white aircraft on short final for Runway 23, and failed to abort takeoff, creating an NMAC. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-061` — asrs_scud_running_across_ifr_star (`PRIMARY`)
- **DON'T:** NEVER scud-run between IMC cloud layers without ATC radio communication along active IFR arrival corridors over mountainous terrain.
- **WHEN:** When operating VFR near scattered or broken cloud bases over high terrain beneath a published STAR (e.g., LYNXX 8 into BUR).
- **WHY:** Non-communicating VFR pilots making rapid descending turns to dodge clouds cross blindly through descending IFR traffic breaking out of IMC, triggering urgent TCAS 'Increase Descent' RAs that force airliners down toward underlying mountain peaks with minimal terrain and separation margin.
- **PROOF:** NASA ASRS Report ACN 15: A non-communicating Stearman scud-running in a rapid descending left turn out of clouds near Oat Mountain (3,800 ft MSL) forced an airliner off the LYNXX 8 STAR into BUR into a TCAS 'Increase Descent' RA down to 4,000 ft, passing within 200 ft vertically and 500 ft horizontally. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-062` — asrs_cabin_crew_jumpseat_shortfall (`PRIMARY`)
- **DON'T:** NEVER staff or dispatch an aircraft cabin zone with more working flight attendants than there are belted, shoulder-harnessed jumpseats available in that zone.
- **WHEN:** When scheduling or operating narrowbody flights (e.g., A321) where three main-cabin flight attendants work the aft galley area.
- **WHY:** During sudden severe turbulence, crew members cannot safely transit the aisle to remote door jumpseats (such as 3L) while fighting negative-G lift, leaving the excess flight attendant unrestrained and exposed to severe ceiling impact injury.
- **PROOF:** NASA ASRS Report ACN 16: On an A321 staffed with three flight attendants in the main cabin, sudden turbulence hit while only two single belted/harnessed jumpseats existed in the aft, leaving the third flight attendant unable to reach 3L and completely unrestrained. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-063` — asrs_rotor_blade_verbal_sn_handoff (`PRIMARY`)
- **DON'T:** DO NOT sign off rotor-blade swap logbooks or ship unserviceable blades on a Repair Order using verbal mechanic reports without physically reading the part and serial numbers off each blade.
- **WHEN:** When performing multi-blade track-and-balance swaps or replacements and later packaging removed unserviceable rotor blades for repair shipment under time pressure or poor lighting.
- **WHY:** Verbal handoffs of swapped or replaced serial numbers during fast-paced track-and-balance work frequently scramble component identities, corrupting aircraft airworthiness logbooks and causing mismatched or wrong physical blades to be boxed and shipped under inaccurate Repair Orders.
- **PROOF:** NASA ASRS Report ACN 17: During helicopter main-rotor track-and-balance blade swaps and replacements, a technician trusted verbal mechanic S/N reports for logbook sign-offs and later shipped unserviceable rotor blades under Repair Orders without physically checking P/Ns or S/Ns on the blades. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-064` — asrs_sid_speed_restriction_ambiguity (`PRIMARY`)
- **DON'T:** DO NOT guess between conflicting SID speed restriction entries upon reaching 10,000 feet without ATC clarification.
- **WHEN:** When flying a published RNAV SID whose speed restriction box lists both a 280 KIAS post-10,000-ft speed and an airport-specific 250 KIAS limit.
- **WHY:** Ambiguous phrasing between 'Upon reaching 10,000 feet' and airport-only speed notes can cause crews to maintain 250 KIAS when ATC expects 280 KIAS (or vice versa), creating procedural deviation and climb separation conflicts.
- **PROOF:** NASA ASRS Report ACN 18 (Falcon 900 on KCLT KRITR 1 RNAV SID clarified 280 vs 250 KIAS requirement with Charlotte Departure prior to 10,000 ft) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-065` — asrs_atc_radar_maintenance_scheduling (`PRIMARY`)
- **DON'T:** NEVER schedule elective preventive RADAR maintenance outages during daylight peak practice-approach hours.
- **WHEN:** When managing terminal or enroute sectors (such as ZMA Sector 3 / VRB / MLB) with high volumes of VFR/IFR practice instrument approaches and altitude-stacked vector traffic.
- **WHY:** Taking primary or secondary radar offline mid-day abruptly strips radar tracking from aircraft transitioning to or from practice approaches amidst vectored traffic at the same altitude, forcing overwhelmed controllers into unplanned non-radar separation deals.
- **PROOF:** NASA ASRS Report ACN 20 (ZMA Controller report on VRB RADAR daylight outage losing F11-VRB-SGJ aircraft amidst vectored traffic) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-066` — asrs_hazmat_load_planning_override (`PRIMARY`)
- **DON'T:** DO NOT manually alter bag counts in load planning software to bypass a missing-baggage validation alert on a hazmat flight.
- **WHEN:** When finalizing weight-and-balance and load planning for a departure carrying dangerous goods that requires a minimum bag count (e.g., 15 bags) for cargo restraint configuration.
- **WHY:** Overriding the load-planning software count clears the software finalization gate without physically securing the dangerous goods, allowing the aircraft to depart the gate with unsecured hazmat cargo.
- **PROOF:** NASA ASRS Report ACN 21 (Air Carrier ramp lead manually changed bag count after 4 failed finalization attempts, leaving dangerous goods unsecured) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-067` — asrs_b787_composite_oxygen_bottle_handling (`PRIMARY`)
- **DON'T:** DO NOT store or ship B787 composite crew oxygen bottles unsecured in plastic containers that allow sliding or standing on end.
- **WHEN:** When transporting or storing pressurized (2,000 psi) B787 composite crew oxygen bottles fitted with valve-head pressure gauges.
- **WHY:** Unsecured composite bottles slide inside plastic boxes and impact the container when stood on end, bending the valve-head gauges and bleeding 2,000 psi oxygen down to low or empty before installation.
- **PROOF:** NASA ASRS Report ACN 23 (AMT inspection found all three received B787 composite oxygen bottles with bent gauges and depleted pressure traced to plastic storage containers) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-068` — asrs_non_radar_random_direct_handoff (`PRIMARY`)
- **DON'T:** NEVER hand off an aircraft on a random direct route outside radar coverage instead of an approved non-radar route.
- **WHEN:** When transferring an IFR aircraft (e.g., Cessna Caravan at 11,000 ft) into a sector where it is below radar coverage across high terrain and active military airspace.
- **WHY:** The receiving controller's scope cannot display waypoints along an unapproved random direct track without radar returns, violating FAAH 7110.65 and stripping terrain and military-airspace separation assurance until rerouted to a VOR within NAVAID service limits.
- **PROOF:** NASA ASRS Report ACN 25 (ZLC ARTCC controller received non-radar Cessna Caravan at 11,000 ft on random direct route to KSGU across high terrain and military airspace) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-069` — asrs_suas_military_airspace_activation_mismatch (`PRIMARY`)
- **DON'T:** DO NOT rely solely on scheduled GI/SAMS activation times or single unverified TMU callbacks when military airspace suddenly illuminates early on radar scopes.
- **WHEN:** When special-use military airspace (e.g., WIANG A/B/C) activates ahead of published schedule while TMU positions are combined under low staffing.
- **WHY:** Combined-position TMU overload delays phone verification and produces contradictory status reports (confusing accidental activation with adjacent VOK airspace activation), exposing high-altitude or overflying traffic to active military airspace incursions.
- **PROOF:** NASA ASRS Report ACN 26 (Northeast Area FLM received conflicting TMU status after WIANG A/B/C activated 15 minutes before SAMS/GI XX00Z schedule) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-070` — asrs_part107_part61_currency_trap (`PRIMARY`)
- **DON'T:** DO NOT continue exercising Part 107 remote pilot privileges using a Part 61 recurrent certificate after your manned-aircraft flight review expires.
- **WHEN:** When an ASEL or rotorcraft pilot renews Part 107 currency via the 'Part 61 Pilots Recurrent' course and subsequently allows Part 61 flight currency to lapse.
- **WHY:** The Part 61 recurrent path remains valid only while maintaining a current Part 61 flight review; once manned currency expires, flying UAS without completing the 'Non-Part 61 Pilot Recurrent' course constitutes unauthorized Part 107 flight operations.
- **PROOF:** NASA ASRS Report ACN 28 (ASEL/rotorcraft pilot and Part 107 instructor flew UAS for months after Part 61 currency expired before taking Non-Part 61 Pilot Recurrent course) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-071` — asrs_etops_maintenance_signoff_complacency (`PRIMARY`)
- **DON'T:** DO NOT assume an outstation Pre-Departure Check sign-off guarantees hydraulic quantity limits or engine fan-blade FOD clearance before an ETOPS flight.
- **WHEN:** When accepting an aircraft (e.g., B737-800) at a remote or island station prior to ETOPS departure after maintenance signs off Pre-Departure Checks.
- **WHY:** Outstation mechanics can sign off PDCs while overlooking overserviced hydraulic reservoirs (106% on System A) and ingested FOD (paper lodged in fan blades leaving spinner and blade streaks), compounding flight-crew hesitation to report ambiguous walkaround observations.
- **PROOF:** NASA ASRS Report ACN 29 (B737-800 Captain discovered 106% 'A' hydraulic quantity and paper lodged in #1 engine fan blades after island PDC sign-off) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-072` — asrs_cabin_fume_neurotoxic_dispatch (`PRIMARY`)
- **DON'T:** DO NOT dispatch or fly a subsequent turn after a strong 'smelly sock' cabin odor accompanied by flight-attendant headaches or neurological symptoms.
- **WHEN:** When crewmembers report a pungent 'smelly sock' oil/bleed odor on descent followed by feeling 'off', headaches, dizziness, or speech difficulty at the gate.
- **WHY:** Dismissing the odor as normal APU activation ignores potential oil leaks; re-pressurizing the cabin on the next takeoff escalates crew exposure to acute incapacitation symptoms (speech impairment, lip quivering, dizziness), forcing an airborne return.
- **PROOF:** NASA ASRS Report ACN 30 (A319 flight returned 15 minutes after takeoff when Captain and all 3 FAs developed headaches, dizziness, and speech difficulty after earlier descent 'smelly sock' odor) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-073` — asrs_apu_generator_intermittent_load_dispatch (`PRIMARY`)
- **DON'T:** DO NOT release an aircraft requiring continuous APU electrical backup into flight after an unaddressed APU generator load-drop repeats across engine shutdowns.
- **WHEN:** When operating an unverified-ETOPS or maintenance ferry flight (e.g., B767) whose APU generator previously dropped the electrical bus on engine shutdown, even if one ground test passes.
- **WHY:** A single successful ground load-transfer test masks an intermittent APU generator/bus fault; relying on that APU in flight risks cascading loss of navigation and communication systems during repositioning, forcing an air turnback.
- **PROOF:** NASA ASRS Report ACN 31 (B767 APU generator failed repeatedly to pick up load on engine shutdown at ZZZ and ZZZ2, culminating in inflight loss of nav/comm systems) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-074` — asrs_closed_runway_turnoff_night_lighting (`PRIMARY`)
- **DON'T:** DO NOT ease off deceleration on a night rollout expecting to use a closed intersecting runway as a high-speed turnoff without verifying its lighting status.
- **WHEN:** When landing at night on an active runway (e.g., KORD RWY 27L) and planning to exit onto a closed runway (e.g., RWY 4L) not visited since closure.
- **WHY:** Closed runways authorized for exit often have lead-off lines, taxiway centerline lights, and taxiway edge lights permanently removed, turning the exit into an unlit dark gap between runway edge lights while the aircraft still carries excessive rollout speed.
- **PROOF:** NASA ASRS Report ACN 32 (Air carrier Captain lost orientation at night on KORD RWY 27L rollout after easing brakes for unlit closed RWY 4L) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-075` — asrs_fmc_arrival_clearance_bypassed_iaf (`PRIMARY`)
- **DON'T:** DO NOT execute a full STAR/arrival insertion in the FMC without deleting bypassed upstream fixes when previously cleared direct to an intermediate fix.
- **WHEN:** When ATC clears an aircraft direct to a downstream fix on an arrival (e.g., second fix on ZSPD SAS12I) and subsequently issues 'cleared for the arrival' starting at an earlier IAF.
- **WHY:** Loading the full arrival re-inserts the upstream IAF (SASAN) as the active waypoint behind the aircraft; if the LEGS page is not cleaned up to sequence direct to the cleared second fix, engaging LNAV immediately commands a sharp reversal turn toward the bypassed IAF.
- **PROOF:** NASA ASRS Report ACN 33 (B747-400 turned 30 degrees left toward bypassed IAF SASAN after loading SAS12I arrival following prior direct-to-second-fix clearance) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-076` — asrs_legal_rest_cumulative_sleep_deficit (`PRIMARY`)
- **DON'T:** DO NOT equate a legally sufficient layover or trip-pairing rest period with fitness to fly when cumulative sleep across nights is severely fragmented.
- **WHEN:** When a pilot accumulates under 7 hours of restless sleep across two nights on a multi-day pairing and begins committing visual-motor switch-substitution errors.
- **WHY:** Legal rest hours on paper do not prevent acute sleep-deprivation cognitive tunneling, causing the pilot to stare directly at one overhead panel switch (air-conditioning packs) while actuating it in place of a neighboring critical system (hydraulics).
- **PROOF:** NASA ASRS Report ACN 500 (B717 FO turned off pack switches while looking directly at them instead of hydraulic switches after <7 hours restless sleep over two nights) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-077` — asrs_inactive_runway_helicopter_hold_forgetting (`PRIMARY`)
- **DON'T:** DO NOT leave a landed helicopter parked on the numbers of an inactive runway awaiting taxi instructions for minutes during multi-runway tower distractions.
- **WHEN:** When a tower controller sequences a helicopter onto an inactive runway threshold to segregate it from active parallel operations amidst concurrent pattern, IFR, and wrong-runway events.
- **WHY:** Holding an aircraft on an 'inactive' runway for 5+ minutes while managing off-nominal events (IFR clearance changes and wrong-parallel approaches) induces working-memory decay, leading the controller to clear a fixed-wing takeoff from the opposite end directly over the occupied threshold.
- **PROOF:** NASA ASRS Report ACN 501 (Tower cleared Aircraft Y for takeoff on inactive runway XY opposite a helicopter waiting 5 minutes on the numbers for taxi instructions) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-078` — asrs_wake_vortex_visual_spacing (`PRIMARY`)
- **DON'T:** DO NOT accept a tight visual-approach turn behind a heavier aircraft without requesting reduced airspeed or wider longitudinal spacing from ATC before intercepting final.
- **WHEN:** When sequenced on a close-in visual approach intercept (e.g., 180 kt turn to final) behind a larger category or heavier preceding jet.
- **WHY:** Turning into tight trail behind a heavier jet places the trailing aircraft directly into the preceding wake vortex core, inducing an uncommanded 50-60 degree roll, autopilot disconnect, repeated wake encounters, and forced early deceleration below ATC speed clearances to preserve stall margin.
- **PROOF:** NASA ASRS Report ACN 503 (CRJ900 trailing A320 on ATL Runway 27L visual approach; Pilot Monitoring failed to request slower speed before wake encounter) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-079` — asrs_winter_closed_taxiway_habit (`PRIMARY`)
- **DON'T:** NEVER issue taxi clearances along habitual outbound-push routes during snow and low-visibility operations without verifying active taxiway plow and closure status.
- **WHEN:** During active snow and very low visibility when ground or tower controllers rely on routine outbound-push taxi routing.
- **WHY:** Reverting to muscle-memory routing clears aircraft onto unplowed, closed taxiways indistinguishable in snow and low visibility, causing the aircraft to slide off pavement into grass near runway hold-short lines and forcing runway closure for tow recovery.
- **PROOF:** NASA ASRS Report ACN 504 (Tower Controller cleared Air Carrier X onto closed, unplowed Taxiway Delta Two during snow and very low visibility) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-080` — asrs_bleed_air_fume_event (`PRIMARY`)
- **DON'T:** NEVER continue normal flight or dismiss a cockpit 'dirty sock' odor after an initial negative cabin check when prior fume-event write-ups exist in the aircraft logbook.
- **WHEN:** During cruise or descent on bleed-air-pressurized aircraft when cockpit crew detect a dirty-sock odor and logbook history shows unresolved fume events.
- **WHY:** Contaminated bleed-air fumes can appear transiently across cabin zones and re-intensify during descent and landing thrust changes, exposing crew and cabin staff to toxic fumes that cause metallic/acid taste, headaches, raw throat, burning eyes, coughing, and voice loss.
- **PROOF:** NASA ASRS Report ACN 506 (A321 with prior logbook fume-event write-ups; recurring dirty-sock odor caused headache, metallic/acid taste, burning eyes, and voice loss in flight attendants) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-081` — asrs_silent_flap_elec_failure (`PRIMARY`)
- **DON'T:** NEVER assume flaps have extended during approach deceleration solely from the absence of an EICAS warning; verify flap position indicators and check status messages.
- **WHEN:** During initial approach deceleration (e.g., slowing 210 to 190 kt while selecting flaps 1 and 5) on EICAS-equipped aircraft such as the B757-200.
- **WHY:** A `SLAT/FLAP ELEC` electrical failure can prevent flap actuation completely while posting only a lower-priority status message and no EICAS warning, leaving the aircraft clean and forcing a high-speed (167 kt), heavy-weight zero-flap landing with severe brake thermal loading.
- **PROOF:** NASA ASRS Report ACN 509 (B757-200 flaps stayed up with zero EICAS warning and only a `SLAT/FLAP ELEC` status message, forcing a 167 kt flaps-up landing at 163,000 lbs) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-082` — asrs_polar_satlink_latency (`PRIMARY`)
- **DON'T:** DO NOT rely on Iridium SATLINK data messaging for time-critical operational coordination on polar routes under the assumption of near-real-time delivery.
- **WHEN:** After switching aircraft data communications from SATCOM to Iridium SATLINK while operating on high-latitude polar routes (e.g., over ABERI intersection).
- **WHY:** Polar SATLINK data routing can introduce severe asymmetric delivery latencies—50 minutes aircraft-to-dispatch and 20 minutes dispatch-to-aircraft—breaking timely operational or contingency coordination if treated as interactive datalink.
- **PROOF:** NASA ASRS Report ACN 510 (Polar route over ABERI: XA:25 crew message took 50 minutes to reach dispatch at XB:15; XB:16 reply took 20 minutes to arrive at XB:36) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-083` — asrs_star_via_vs_descend_via (`PRIMARY`)
- **DON'T:** NEVER descend to an 'expect' or published STAR crossing altitude when cleared 'via' an RNAV arrival unless ATC explicitly issues a 'descend via' clearance.
- **WHEN:** During late-stage arrival amendments (<30 NM from fix) involving hurried FMC reprogramming after prior 'expect' crossing-altitude advisories.
- **WHY:** Rapid FMC reprogramming pressure causes crews to misread a lateral 'via [STAR]' clearance as a vertical 'descend via' clearance and descend to an unpublished/unassigned 'expect' altitude, producing an immediate altitude excursion and airborne conflict.
- **PROOF:** NASA ASRS Report ACN 511 (B737 crew initiated descent toward 12,000 ft 'expect' crossing at ESSPO after ATC cleared them 'via the ESSPO 1 RNAV arrival', causing an altitude excursion) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-084` — asrs_tower_crossing_takeoff_conflict (`PRIMARY`)
- **DON'T:** NEVER clear an aircraft for takeoff on a departure runway after verbally approving a Ground Control crossing until confirming the crossing aircraft has completely exited the runway.
- **WHEN:** In tower cab operations when Local Control is sequencing delayed APREQ/TMU departure lineups concurrently with an approved ground runway crossing.
- **WHY:** Dividing attention to departure lineup spacing after granting verbal crossing approval breaks mental tracking of the crossing aircraft, leading Local Control to initiate a takeoff roll while the crossing aircraft is still vacating the active runway.
- **PROOF:** NASA ASRS Report ACN 513 (LGA Runway 4: Local Controller cleared Aircraft Y for departure roll while Aircraft X was still clearing Taxiway G crossing) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-085` — asrs_tow_bypass_pin_interphone (`PRIMARY`)
- **DON'T:** NEVER release aircraft parking brakes or allow tug towing to start without active headset interphone communication and verification that the steering bypass pin is installed.
- **WHEN:** During ramp or taxiway tow hookup on transport-category aircraft when ground crew omit headset contact and rely on ad-hoc hand signals.
- **WHY:** Without interphone coordination and steering bypass pin installation, the tug can surge repeatedly against locked brakes or pressurized nose-wheel steering, fracturing the towbar under load and causing the nose gear to roll over the broken towbar.
- **PROOF:** NASA ASRS Report ACN 515 (B767 towbar sheared free after 15-20 seconds of towing and nose gear rolled over it because ground crew skipped headset comm and omitted steering bypass pin) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-086` — asrs_tower_uncoordinated_tracon_turn (`PRIMARY`)
- **DON'T:** NEVER turn an IFR aircraft on a visual approach off its final heading for VFR pattern traffic while it remains inside TRACON airspace without prior TRACON coordination.
- **WHEN:** After TRACON transfers radio communications for a straight-in visual approach (4-5 mile final) before the aircraft enters delegated tower airspace.
- **WHY:** Communications transfer does not confer lateral vectoring authority outside tower airspace limits; turning an IFR arrival out of final inside TRACON airspace injects it directly into adjacent-airport arrival flows under TRACON separation.
- **PROOF:** NASA ASRS Report ACN 517 (Tower turned IFR visual-approach aircraft from 240 to 200 heading outside its airspace in TRACON airspace, conflicting with south-landing traffic at an adjacent airport) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-087` — asrs_expectation_bias_wrong_runway (`PRIMARY`)
- **DON'T:** NEVER fly a pre-briefed habitual runway approach setup under heavy deceleration workload without verifying the cleared and read-back runway against the loaded approach course.
- **WHEN:** On descent into a high-familiarity airport while simultaneously managing steep speed reduction (e.g., 250 to 180 kt) and vertical-path tracking.
- **WHY:** High deceleration and vertical-path workload suppresses error detection on verbal readbacks, allowing expectation bias from flying a familiar runway 99% of the time to keep the crew tracking and aligning on the wrong parallel or alternate runway.
- **PROOF:** NASA ASRS Report ACN 518 (B757 crew read back ILS RWY XX while busy slowing 250 to 180 kt on path, yet lined up for habitual RWY XY until ATC halted descent at 7,000 ft) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-088` — touch_and_go_directional_control (`PRIMARY`)
- **DON'T:** DO NOT apply full takeoff power during a touch-and-go rollout before confirming flaps are retracted and centerline directional control is stabilized.
- **WHEN:** During the landing-to-takeoff transition of a touch-and-go, especially with student or low-time solo pilots.
- **WHY:** Rushing to full power while the aircraft is still unsettled from touchdown and before flap reconfiguration amplifies yaw asymmetry; accidental over-application of left rudder accelerates the aircraft off the runway side faster than pulling power and applying opposite rudder can arrest it.
- **PROOF:** NASA ASRS ACN 521: A C172 student pilot on his second solo rushed into full power during a touch-and-go after a centerline touchdown without verifying flaps were up, over-applied left rudder, and veered 5 feet off the left side of the runway before power reduction and right rudder regained control. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-089` — cabin_crew_rest_minimums (`PRIMARY`)
- **DON'T:** NEVER restrict an enclosed crew rest facility to a single flight attendant while displacing remaining relief crew to rest in an active passenger cabin.
- **WHEN:** During long-haul air carrier cruise operations enforcing distancing or single-occupancy limits on dedicated crew rest facilities.
- **WHY:** Isolating one flight attendant inside the rest facility removes immediate backup if that crew member suffers a sudden medical emergency and leaves fewer than the required minimum flight attendants to fight an inflight fire, gather equipment, and communicate with the flight deck, while cabin break seats expose resting crew to PA announcements, open window-shade light, foot traffic, and passenger noise.
- **PROOF:** NASA ASRS ACN 522: An air carrier flight attendant reported that limiting the crew rest facility to one FA forced other FAs into passenger-zone break seats near families with infants/toddlers and a malfunctioning video system, causing fatigue and leaving insufficient rest-facility personnel for medical emergencies or minimum-crew fire response. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-090` — tracon_missed_approach_mva_alert (`PRIMARY`)
- **DON'T:** DO NOT delay issuing an explicit low-altitude safety alert while continuing only routine heading or climb vectors when a missed-approach aircraft stops climbing and fails to turn.
- **WHEN:** When a TRACON controller vectors a short-final go-around aircraft near rising terrain or higher Minimum Vectoring Altitude (MVA) sectors and crew compliance degrades.
- **WHY:** A flight crew dealing with an inflight malfunction prioritizes troubleshooting over ATC communications and may level off well below cleared altitude and fly straight through assigned turns; without an urgent low-altitude safety alert to break task fixation, the aircraft continues level flight into higher-MVA terrain.
- **PROOF:** NASA ASRS ACN 523: After initiating a short-final go-around and reading back a turn to 240 and climb to 9,000 ft, the crew flew level at ~5,400 ft for about 5 miles and intermittently ignored repeated 280+ northwest vectors while troubleshooting a malfunction, entering a higher MVA southwest of the airport without an early low-altitude alert. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-091` — star_expect_altitude_fms_trap (`PRIMARY`)
- **DON'T:** DO NOT descend to a charted "expect" altitude pre-loaded in the FMS when cleared direct to resume a STAR at an assigned altitude without an explicit "descend via" clearance.
- **WHEN:** When ATC vectors an aircraft off a STAR, assigns a hard altitude, and then clears it direct to a fix to resume the arrival where downstream fixes carry charted "expect" altitudes.
- **WHY:** Pre-briefing and loading informational "expect" altitudes into the FMS creates a false constraint cue on the flight deck; after re-joining the arrival on a "direct" clearance, crews mistake the FMS-displayed "expect" altitude for a mandatory hard restriction under a "descend via" clearance and vacate their assigned altitude prematurely.
- **PROOF:** NASA ASRS ACN 524: Cleared to maintain 6,000 ft and direct BOJID to resume the BOJID2 Arrival into KPHL, the crew followed the pre-loaded "expect 4,000" altitude at FERUS in the FMS and descended through 5,300 ft between BOJID and HIFAL—the second identical pilot deviation at that exact location and altitude in two months. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-092` — runway_incursion_abrupt_exit (`PRIMARY`)
- **DON'T:** DO NOT execute a sharp or 180-degree off-runway turn prior to a designated taxiway exit to vacate an active runway under traffic go-around pressure.
- **WHEN:** When a solo or low-time pilot realizes they have entered an active runway ahead of arriving traffic calling go-arounds and tries to clear the runway quickly.
- **WHY:** Perceived urgency and fear of being in trouble cause the pilot to hold constant rudder and force an abrupt 180-degree turn off the paved runway before reaching an actual exit taxiway, resulting in loss of ground directional control, a runway excursion, and aircraft damage.
- **PROOF:** NASA ASRS ACN 525: On his first solo, a student pilot taxied onto the runway, heard two downwind aircraft call go-around, panicked while holding position as planes overflew, then taxied and turned hard left 180 degrees before the runway exit with constant left rudder, causing a runway excursion and aircraft damage. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-093` — engine_control_linkage_safetying (`PRIMARY`)
- **DON'T:** NEVER release an aircraft after engine installation without verifying that every flight and engine control attachment nut-and-bolt assembly has its locking cotter pin installed.
- **WHEN:** During engine installation, rigging, or post-maintenance inspection of throttle control linkages connected to the fuel servo.
- **WHY:** Engine vibration in flight progressively backs off an unpinned attachment nut until both the nut and bolt drop free, completely severing mechanical throttle control at the fuel servo and locking engine RPM, forcing the pilot to shut down the engine with the mixture control and execute a power-off landing.
- **PROOF:** NASA ASRS ACN 526: A maintenance technician omitted the cotter pin on a throttle control attachment nut and bolt during engine installation; inflight vibration loosened the nut and bolt until the linkage disconnected at the fuel servo, freezing engine power at 2100 RPM and forcing an inflight mixture shutdown and power-off landing. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-094` — aircraft_tow_shear_pin_repositioning (`PRIMARY`)
- **DON'T:** DO NOT park ground vehicles behind an active pushback tug/aircraft whose beacons are on, and DO NOT back a tug to reposition after a tow-bar shear-pin break without re-clearing the rear area.
- **WHEN:** During aircraft towing or pushback operations in poor lighting, especially immediately after a tow-bar shear pin breaks and the tow bar is removed.
- **WHY:** A broken shear pin interrupts the move mid-operation while aircraft beacons remain on; if a ground vehicle parks behind the tug assuming the pushback is static and the tug operator backs slowly to reposition without re-clearing the rear blind spot, the move results in a vehicle-aircraft collision.
- **PROOF:** NASA ASRS ACN 527: While moving an aircraft in poor lighting, the tow-bar shear pin broke when the main gear struck steel plates; after removing the tow bar while aircraft beacons were still on, the pushback backed slowly to reposition and struck a cleaning van that had parked behind it, damaging the aircraft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-095` — dual_instruction_rollout_transfer (`PRIMARY`)
- **DON'T:** DO NOT keep foot pressure on rudder pedals or toe brakes after the flight instructor calls for flight controls during an unstable landing rollout, and DO NOT apply opposing rudder and brakes simultaneously.
- **WHEN:** During dual-instruction landing rollouts, particularly at night into unfamiliar airports when directional stability begins to deteriorate.
- **WHY:** Simultaneously applying left and right rudder alongside toe brakes induces lateral instability on rollout; if the student keeps foot pressure on the pedals after the instructor calls for flight controls, the trapped inputs override the instructor's recovery control and drive the aircraft off the runway into terrain.
- **PROOF:** NASA ASRS ACN 528: On a night cross-country into an unfamiliar airport, a student applied both left and right rudder and brakes after touchdown, destabilizing the rollout; despite the CFI calling for flight controls, the student's foot stayed on the rudder and brakes, causing a sharp left runway excursion into dirt that damaged the prop, wingtip, and nosewheel. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-096` — high_empennage_damage_triage (`PRIMARY`)
- **DON'T:** DO NOT accept a Maintenance Control dismissal of an exterior airframe discrepancy as a previously logged "minor dent" when ground inspection indicates skin penetration or larger damage.
- **WHEN:** During preflight or turnaround inspections—especially after rain walk-arounds or bird advisories—when damage is reported high on the vertical stabilizer (~40 ft up).
- **WHY:** Rain and poor lighting obscure high empennage leading-edge defects during ground walk-arounds; relying on Maintenance Control's assumption that a reported defect matches an already-logged minor dent allows potential structural skin punctures or bird-strike damage to remain uninspected until close-up access proves the aircraft unairworthy.
- **PROOF:** NASA ASRS ACN 530: After a walk-around in moderate rain missed any defect despite ATC reporting birds near the runway, a ramp agent spotted a 3x2 inch dent/hole 1.5 ft from the top of the vertical stabilizer (~40 ft high); Maintenance Control initially cited an already-reported "small dent," but close-up inspection by station mechanics revealed damage requiring flight cancellation. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-097` — flap_lock_overspeed_pitch_down (`PRIMARY`)
- **DON'T:** DO NOT abruptly push the nose down to level off beneath cloud bases before reducing thrust when a flap-lock ECAM/fault occurs near the current flap configuration's maximum speed.
- **WHEN:** During third-segment climb acceleration (e.g., flaps at 1+F) close to the configuration's maximum placard speed while attempting to stay VMC below clouds.
- **WHY:** When flaps lock at an intermediate setting while the aircraft is already accelerating toward clean speed near the configuration limit, abruptly pitching the nose down to avoid IMC converts potential energy into airspeed faster than pulling thrust levers to idle can arrest acceleration, driving the locked flaps into overspeed.
- **PROOF:** NASA ASRS ACN 534: On an A319 third-segment climb, ECAM "F/CTL Flaps Lock" appeared at 1+F while accelerating near max configuration speed; the captain immediately pushed the nose over to level off before entering a cloud base, causing the aircraft to accelerate into flap overspeed even as thrust levers were pulled to idle. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-098` — wildfire_tfr_vertical_clearance (`PRIMARY`)
- **DON'T:** DO NOT assume an IFR preferred route cleared above the vertical ceiling of a wildfire TFR is clear of hazardous smoke or convective turbulence.
- **WHEN:** When ATC clears or refuses to reroute an IFR flight on a preferred route passing directly over an active wildfire TFR above its published altitude limit (e.g., >9,000 ft).
- **WHY:** A wildfire TFR's vertical ceiling only separates traffic from aerial firefighting operations and does not contain smoke plumes or pyro-convective energy; overflying the fire above the TFR exposes the cockpit to dense smoke causing eye irritation and reduced visibility, plus towering cumulus and convective cells.
- **PROOF:** NASA ASRS ACN 1500: Center refused to reroute an IFR pilot around a wildfire TFR because the preferred route placed the aircraft above the TFR's 9,000 ft ceiling; flying over the fire exposed the pilot to burning-eye smoke and forced a diversion away from a towering cumulus and green ADS-B radar returns 20 nm ahead. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-099` — multi_leg_hazmat_offload_verification (`PRIMARY`)
- **DON'T:** NEVER depart an intermediate transit station on a multi-leg flight without positive verification that hazardous materials scheduled for offload at that stop have been removed from the cargo hold.
- **WHEN:** During turnaround ground handling on multi-segment airline flights carrying dangerous goods (such as diesel fuel) in cargo compartments.
- **WHY:** Communication breakdowns between flight crew and ground offloading teams at intermediate transit stops leave leg-specific hazardous cargo aboard for subsequent sectors, creating unmanifested hazmat carriage, FAR violations, and weight-and-balance discrepancies discovered only at downstream stations.
- **PROOF:** NASA ASRS ACN 1501: A B737 carried Hazmat/diesel fuel in the forward cargo compartment that was supposed to be offloaded at HNL, but ground/crew communication breakdown failed to remove it at HNL and it was erroneously transported to the next destination (ZZZ) before an agent discovered and offloaded it. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-100` — phase_inspection_cb_and_engine_release (`PRIMARY`)
- **DON'T:** NEVER sign off or release an aircraft from a phase inspection without confirming all safety-critical flight-control circuit breakers (such as the stick pusher CB) pulled during maintenance are reset.
- **WHEN:** When returning an aircraft to the flight line immediately after a scheduled phase maintenance inspection prior to passenger boarding and engine start.
- **WHY:** Maintenance personnel pull circuit breakers such as the stick pusher CB during phase inspections; failing to reset them dispatches an aircraft with disabled stall-protection systems, while hurried or improper engine maintenance performed in the same inspection can also leave thermal/burn damage on the engine cowling.
- **PROOF:** NASA ASRS ACN 1502: A PC-12 fresh out of phase inspection failed three stick-pusher pre-takeoff tests with passengers onboard, forcing shutdown and deplaning before a local mechanic discovered maintenance had never reset the pusher circuit breaker; postflight also revealed burn marks on the cowl from improper engine maintenance. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-101` — disguised_hazmat_checked_baggage (`PRIMARY`)
- **DON'T:** DO NOT assume liquid containers labeled as benign household goods (e.g., laundry detergent bottles) in checked baggage are non-hazardous during security screening or cargo-leak response.
- **WHEN:** During passenger checked-baggage security screening and when investigating liquid spills inside aircraft cargo compartments.
- **WHY:** Hazardous liquids repackaged inside ordinary consumer containers such as laundry detergent bottles can defeat routine TSA checked-baggage screening; once loaded into the forward cargo pit, container leakage spills hazardous chemicals in flight or on the ramp, triggering hazmat violations, work refusal, and maintenance grounding.
- **PROOF:** NASA ASRS ACN 1503: A B737 First Officer reported a hazardous liquid spill in the forward cargo compartment caused by a checked passenger bag containing hazardous liquid concealed inside laundry detergent containers that TSA screening missed, resulting in work refusal and maintenance action. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-102` — asrs_cockpit_efb_mount_ergonomics (`PRIMARY`)
- **DON'T:** NEVER fly or taxi an aircraft with a cockpit iPad or EFB mount that drops below the clipboard or window line
- **WHEN:** During ground taxi and crosswind landings requiring large lateral arm and elbow control deflections in B-737 flight decks
- **WHY:** A mount hanging several inches below the window/clipboard line physically blocks arm travel during taxi and strikes the pilot's elbow and forearm during crosswind landing control inputs
- **PROOF:** NASA ASRS ACN 1504: B-737 Captain reported newly upgraded cockpit iPad holders dropped below the clipboard/window line, impeding taxi arm movement and bumping elbow/forearm during multiple crosswind landings ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-103` — asrs_visual_approach_handoff (`PRIMARY`)
- **DON'T:** NEVER issue a Tower frequency change to an aircraft on a visual-approach base-leg vector before issuing the visual approach clearance
- **WHEN:** During congested approach radio traffic when an aircraft has reported the airport in sight near the extended runway centerline
- **WHY:** Transferring frequency without an explicit approach clearance or confirmed callsign/position leaves the crew un-cleared to descend or turn onto final, causing them to fly through the final approach course and force a go-around
- **PROOF:** NASA ASRS ACN 1505: Pilot on a base-leg visual-approach vector reported airport in sight during radio congestion; Approach lost track of callsign/position and switched crew to Tower without approach clearance, causing overshoot of final and missed approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-104` — asrs_engine_out_volcanic_ash_routing (`PRIMARY`)
- **DON'T:** NEVER select a default company Engine-Out missed approach procedure without plotting its lateral path against active volcanic ash SIGMETs
- **WHEN:** When departing or shooting approaches near active volcanoes with ash plumes and SIGMET areas extending from the surface through missed-approach altitudes
- **WHY:** Company Engine-Out special procedures optimize obstacle/climb gradients around terrain and can route directly between volcanoes (e.g., Pacaya and Agua at MGGT) straight through active volcanic ash clouds where the published VOR missed approach remains clear
- **PROOF:** NASA ASRS ACN 1506: Air carrier Captain arriving MGGT Runway 20 discovered the company Engine-Out procedure split the gap between Pacaya and Agua directly through active volcanic ash SIGMETs (surface to 14,000 ft), unlike the VOR Z Runway 20 missed approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-105` — asrs_recat_wake_turbulence_tailwind (`PRIMARY`)
- **DON'T:** NEVER apply tight RECAT wake-turbulence spacing and minimum runway-occupancy compression when a tailwind is present on final approach
- **WHEN:** During heavy-jet arrivals (such as MD-11) on close-in final approach in tailwind conditions with Tower expediting runway clearance
- **WHY:** A tailwind on final approach holds the preceding aircraft's wake vortices directly along the glide path rather than blowing them clear, causing trailing aircraft to fly through persistent vortices while slow and close to the ground
- **PROOF:** NASA ASRS ACN 1509: MD-11 Captain on MEM arrival reported RECAT spacing combined with tight close-in approaches and tailwinds held preceding aircraft vortices directly on the glide path, causing avoidable wake vortex encounters ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-106` — asrs_throttle_friction_lock_takeoff (`PRIMARY`)
- **DON'T:** NEVER rotate for takeoff in a multi-engine turboprop without verifying the throttle friction lock is set
- **WHEN:** During pre-takeoff checklist execution and initial climb immediately after rotation when releasing power levers to retract landing gear, especially in unfamiliar or newly delivered airframes
- **WHY:** Without friction lock tension holding the levers in position, removing a hand from the throttles to raise the landing gear allows a power lever to vibrate or slip back to idle, causing sudden asymmetric thrust loss and auto-feather activation right after liftoff
- **PROOF:** NASA ASRS ACN 1510: BE90 First Officer flying a newly received aircraft lost left-engine power upon releasing throttles after rotation to raise gear because the throttle friction lock was unset and the left power lever slipped to idle ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-107` — asrs_post_paint_window_gasket (`PRIMARY`)
- **DON'T:** NEVER release an aircraft into normal cruise operations directly out of a paint shop without verifying proper seating of reinstalled window gaskets
- **WHEN:** On the first flight following exterior aircraft painting or cabin door window reassembly in pressurized or unpressurized rotorcraft
- **WHY:** Improperly installed door window gaskets fail to retain the transparency under cruise aerodynamic loads and vibration, causing the window to pop out and depart the airframe in flight
- **PROOF:** NASA ASRS ACN 1511: AS350 helicopter just out of paint lost a cabin door window in cruise flight due to an improperly installed gasket, forcing a deceleration to 50-60 KTS and precautionary landing ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-108` — asrs_vfr_tower_ifr_separation_handoff (`PRIMARY`)
- **DON'T:** NEVER hand off an IFR arrival on a visual approach to a VFR Tower lacking IFR-separation authority when another IFR arrival is circling to the same runway without visual acquisition
- **WHEN:** When sequencing an IFR visual approach and an IFR ILS-to-circle approach to the same active runway at an airport whose Tower operates under a VFR LOA
- **WHY:** A VFR Tower is not authorized under its LOA to provide IFR separation; if the visual-approach pilot repeatedly fails to spot the circling traffic and Approach imposed no altitude restrictions, the two IFR aircraft converge opposite-direction within 1 mile
- **PROOF:** NASA ASRS ACN 1512: Chino VFR Tower controller reported SCT Approach switched an IFR MU2 on a visual approach while an IFR BE33 was circling from ILS 26R to Runway 3; MU2 never acquired BE33 and passed opposite-direction under 1 mile apart ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-109` — asrs_rnav_star_fix_nomenclature (`PRIMARY`)
- **DON'T:** NEVER issue or reprogram a late terminal RNAV arrival containing same-initial-letter fixes or overlaid transition labels without verifying exact fix spelling and runway-transition notes
- **WHEN:** When a crew is cleared to join an RNAV arrival (such as MHT ROZZE.ROZZE2) or change transitions while already approaching the high-workload terminal environment
- **WHY:** Multiple fixes starting with the same letter combined with graphically overlaid fixes (e.g., PNARD and NUUKM) obscure which transition applies to north versus south runways, inviting wrong-fix FMS entry under time pressure
- **PROOF:** NASA ASRS ACN 1513: Small Transport pilot flying ROZZE.ROZZE2 RNAV arrival into MHT documented multiple same-first-letter fixes and overlaid fixes (PNARD/NUUKM) creating high-workload FMS selection ambiguity across Runways 17/24/6/35 ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-110` — asrs_rnav_arrival_class_b_speed (`PRIMARY`)
- **DON'T:** NEVER rely unmonitored on FMC-commanded VNAV speeds during RNAV arrivals that pass beneath Class B airspace shelves
- **WHEN:** When flying new or modified RNAV STARs (such as into OAK) whose lateral and vertical profile transitions under Class B airspace
- **WHY:** FMC arrival speed schedules can command airspeeds exceeding the 200-knot regulatory limit beneath Class B airspace, causing an automatic FAR speed violation unless the crew intervenes manually
- **PROOF:** NASA ASRS ACN 1514: B737 Captain flying relatively new RNAV arrivals into OAK reported FMC-commanded speeds exceeded the 200-knot below-Class-B speed limit on multiple flights without manual pilot intervention ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-111` — asrs_eicas_troubleshooting_altitude_bust (`PRIMARY`)
- **DON'T:** NEVER dive into troubleshooting EICAS miscompare checklists at low altitude before engaging the autopilot or stabilizing vertical flight path, nor dismiss visually normal white static-port deposits
- **WHEN:** During initial climb (e.g., 900 ft AGL) when repeating EICAS chimes and air-data miscompare alerts fire, and during preflight inspection of static ports
- **WHY:** Mud dauber nests made of white material in static ports look normal on preflight but corrupt air-data sensors after liftoff; hand-flying while distracted by scrolling EICAS checklists causes immediate overshoot of low assigned altitudes
- **PROOF:** NASA ASRS ACN 1515: Cirrus Vision SJ50 pilot experienced SFD ALT and two other EICAS miscompare alerts at 900 ft from white mud dauber nests in all 4 static ports, busting 1,500 ft assigned altitude to 1,750 ft while checklist troubleshooting before engaging autopilot ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-112` — asrs_ojt_downwind_holding_separation (`PRIMARY`)
- **DON'T:** NEVER climb an arrival onto an ILS downwind at the exact altitude of traffic holding at an adjacent fix, nor let an OJT trainee delay descending the conflicting aircraft
- **WHEN:** When vectoring an arrival (twin turboprop) onto downwind near an occupied holding fix (single piston at 3,000 ft) or supervising an OJT trainee immediately after position relief
- **WHY:** Turning an aircraft onto downwind at the holder's altitude relies on a timely descent to preserve separation; giving an OJT trainee too long a leash after turning allows horizontal closure inside 3 miles before the descent takes effect
- **PROOF:** NASA ASRS ACN 1516: F11 OJT instructor reported a twin turboprop climbed to 3,000 ft on ILS 9L downwind conflicted with a piston holding at KIZER at 3,000 ft when the trainee turned the aircraft before descending it, breaching 3-mile separation ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-113` — asrs_night_approach_unlit_obstacle (`PRIMARY`)
- **DON'T:** NEVER fly a standard or low night glidepath to a runway with known unlit approach obstacles without holding an above-glideslope margin
- **WHEN:** During night visual approaches (such as ICL Runway 20) where red obstacle warning lights on structures in the approach path are reported burned out
- **WHY:** Without an active red warning light, unlit structures like grain bins are invisible against dark terrain at night, so any wind-shift drift or student tracking error places the aircraft on a near-CFIT trajectory
- **PROOF:** NASA ASRS ACN 1518: Flight instructor on a night landing flight to ICL Runway 20 had to take immediate evasive action when wind drift pushed the student close to unlit grain bins whose red obstacle light had been burned out for weeks ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-114` — asrs_tower_late_go_around_staffing (`PRIMARY`)
- **DON'T:** NEVER wait until a trailing arrival crosses the landing threshold to issue a go-around when preceding rollout traffic cannot clear the runway in time, nor staff rush-hour combined Tower positions with non-proficient supervisors
- **WHEN:** During arrival rushes on combined Local Control positions when sequencing close-in trails behind aircraft rolling past multiple high-speed exits, or when sick-leave shortages leave staffing below baseline
- **WHY:** Delaying the missed-approach call while attempting to squeeze exit sequencing—especially by a non-proficient supervisor substituting for OT CPCs—leaves the trailing jet crossing the threshold over an occupied runway without early exit briefing or separation
- **PROOF:** NASA ASRS ACN 1519: Combined LC3/4 Tower position staffed by a non-proficient supervisor (7 of 10 CPCs on shift, no OT called) sent an A320 around only as it crossed the landing threshold while an A319 was still rolling on the runway ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-115` — asrs_premature_tower_handoff_parallel_runways (`PRIMARY`)
- **DON'T:** NEVER switch an arrival to Tower frequency before the aircraft is established on final course and clear of parallel-runway traffic
- **WHEN:** When vectoring arrivals to closely spaced parallel runways (such as JFK Runway 4L and 4R) controlled by separate Local Tower frequencies
- **WHY:** If an unestablished aircraft is switched prematurely and tunes the wrong Local frequency while overshooting final, neither Approach nor the target Local controller has radio contact while the aircraft conflicts with parallel-runway arrivals
- **PROOF:** NASA ASRS ACN 1521: JFK Local 2 Tower controller reported a Runway 4L arrival switched prematurely before establishing on course checked in on Local 2 instead of Local 1, then overshot final into conflict with a Runway 4R arrival while off both Local 1 and Approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-116` — asrs_unannunciated_odor_rto_delay (`PRIMARY`)
- **DON'T:** NEVER continue a takeoff roll waiting for EICAS chimes or fire annunciations after smelling a strong acrid electrical or burning odor
- **WHEN:** During the low-speed takeoff roll regime (< 80 kts) when unannunciated electrical-short odors appear in the flight deck
- **WHY:** Electrical shorts and incipient fires can produce intense acrid fumes without triggering warning chimes or EICAS fault annunciations; continuing the roll for even 2–3 seconds burns runway and pushes the aircraft toward high-speed abort or V1 regimes
- **PROOF:** NASA ASRS ACN 1522: EMB-145 Captain smelled a strong acrid electrical odor in the low-speed takeoff roll with zero EICAS annunciations or warning chimes, continued for 2-3 seconds, then executed a rejected takeoff below 80 kts ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-117` — asrs_speed_tape_logbook_placarding (`PRIMARY`)
- **DON'T:** NEVER apply speed tape as a Temporary Repair (TR) to flight-surface structure without creating a dedicated logbook placard, discrepancy entry, and mandatory re-inspection interval.
- **WHEN:** When executing or releasing a Temporary Repair using speed tape on aerodynamic surfaces such as a B737-800 horizontal stabilizer leading edge.
- **WHY:** Recording the application only in aircraft damage history without a logbook placard or follow-on inspection schedule hides the open airworthiness limitation from subsequent flight crews and line maintenance, allowing the aircraft to operate indefinitely on an uninspected temporary repair.
- **PROOF:** NASA ASRS ACN 1523: A B737-800 flew for over 16 months after speed tape was applied to a damaged right horizontal stabilizer leading edge in January 2011 because no logbook placard form or follow-on inspection requirement was entered (only a right wheel well vapor barrier placard existed). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-118` — asrs_autopilot_fight_hand_flying (`PRIMARY`)
- **DON'T:** DO NOT hand-fly turns or pitch corrections without first disconnecting the autopilot while troubleshooting uncommanded roll or fluctuating airspeed.
- **WHEN:** During climb or pre-cloud transition when the autopilot is engaged in HDG mode and the crew encounters roll anomalies or fluctuating airspeed.
- **WHY:** Manually commanding a turn or climb arrest while the autopilot remains engaged forces the pilot to fight the autopilot servos, masking genuine control or wake-turbulence cues, increasing cockpit workload, and delaying the decision to abort the climb and return.
- **PROOF:** NASA ASRS ACN 1525: A pilot receiving training engaged the autopilot in HDG mode after small left rolls and fluctuating airspeed, then began turning to a right downwind while discontinuing the climb until the instructor alerted him that the autopilot was ON and he was fighting it. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-119` — asrs_circuit_breaker_reset_short (`PRIMARY`)
- **DON'T:** NEVER attempt to reset a tripped pitot-heat circuit breaker in flight when electrical anomalies indicate a potential wire-bundle short.
- **WHEN:** Prior to cloud penetration when selecting pitot heat ON causes the pitot-heat circuit breaker to trip immediately.
- **WHY:** An instantaneous trip indicates a dead short rather than a transient overload; re-energizing a shorted wire bundle supplies ignition energy capable of igniting residual cabin heater fuel or nearby contaminants and causing cascading electrical failures and in-flight smoke or fire.
- **PROOF:** NASA ASRS ACN 1525: When both pitot heat switches were turned ON prior to cloud entry, the right pitot heat circuit breaker blew immediately and an unsuccessful reset was attempted; callback investigation attributed multiple electrical failures and an in-flight fire to a wire-bundle short igniting residual cabin heater fuel. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-120` — asrs_truncated_callsign_class_b_transition (`PRIMARY`)
- **DON'T:** DO NOT issue or act upon truncated or mismatched aircraft callsigns during time-critical climb deconfliction near overlapping Class D and Class B shelves.
- **WHEN:** When transitioning VFR through a Class D midfield crossover beneath a low Class B shelf (e.g., 3,000 ft floor) with jet traffic nearby.
- **WHY:** Altered or truncated callsigns leave pilots uncertain whether urgent stop-climb clearances apply to their aircraft, delaying vertical arrest in complex jurisdictional boundaries and causing unintentional Class B airspace penetration and near mid-air collisions.
- **PROOF:** NASA ASRS ACN 1526: A single-engine pilot transitioning west through ZZZ2 Class D under a 3,000-ft Class B floor climbed after ATC used an incorrect callsign and then issued urgent stop-climb instructions to 'XYY' and 'YY', causing extreme addressee confusion, Class B penetration, and an NMAC with a small jet at 3,000 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-121` — asrs_turbulence_cabin_confirmation (`PRIMARY`)
- **DON'T:** NEVER descend into clouds or forecasted moderate turbulence on the assumption that a PA announcement seated the cabin crew without explicit seated confirmation.
- **WHEN:** During descent (e.g., approaching FL290) within minutes of cloud entry where moderate turbulence is expected and flight attendants have not called back to confirm they are belted.
- **WHY:** Without closed-loop confirmation from the cabin, flight attendants may still be securing galleys or standing when turbulence begins; issuing last-minute PA commands 1 minute prior to cloud entry denies sufficient time to sit and belt in, leading to crew injuries.
- **PROOF:** NASA ASRS ACN 1528: A B737 Captain told FAs 5 minutes prior to clean up and call when seated, gave two PA reminders 1 minute before cloud entry despite receiving no confirmation, and descended through FL290 into moderate turbulence while the third FA was still standing in the aft galley, causing injury and passenger sickness. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-122` — asrs_final_360_gear_lock (`PRIMARY`)
- **DON'T:** DO NOT execute a steep 360-degree turn on short final after receiving landing clearance to force a reluctant nose landing gear into a down-and-locked indication.
- **WHEN:** On final approach in a retractable-gear aircraft when gear extension leaves the nose wheel partially extended in the mirror with no green light.
- **WHY:** Performing tight low-altitude 360s inside the final corridor compresses approach workload, masks secondary instrumentation or fuel/mixture faults (such as stuck RPM gauges), and leaves the aircraft committed to short final with minimal margin if an engine fails when reducing power to idle.
- **PROOF:** NASA ASRS ACN 1530: A PA-23 pilot on final with no nose-gear green light and partial extension in the mirror conducted a steep right 360 after landing clearance to lock the gear, then discovered stuck RPM gauges on short final and suffered a right engine failure at idle 300 yards from Runway XX. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-123` — asrs_biohazard_mel_deferral (`PRIMARY`)
- **DON'T:** NEVER defer a cabin vomit or bodily-fluid spill as an uncleaned seat-row MEL/CDL item or mask it with coffee grounds in place of biohazard sanitization.
- **WHEN:** During aircraft turnarounds when a bodily-fluid spill has occurred in the cabin and line cleaning lacks supplies or time before departure.
- **WHY:** Removing only solids and masking odor with coffee grounds leaves active biohazard contamination and pungent fumes in the cabin across multiple flight segments, exposing crew and passengers to health hazards and forcing downstream crews to refuse the aircraft.
- **PROOF:** NASA ASRS ACN 1531: An A320 flew for over 24 hours across unknown legs with an entire row deferred on the MEL after vomit chunks were picked up and covered with coffee grounds without sanitization, until cleaning staff claimed no supplies or time and the incoming Captain refused aircraft acceptance. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-124` — asrs_dispatch_convective_workload_passdown (`PRIMARY`)
- **DON'T:** NEVER overload a single dispatch desk with over 20 airborne flights in convective tornado weather alongside pending releases and a trainee shift pass-down.
- **WHEN:** During shift handoffs across widespread marginal and convective tornado weather when multiple pending releases and departures compete with active flight following.
- **WHY:** Dividing a single dispatcher's attention between release generation and 20+ airborne tracks causes severe flight-following blind spots, allowing airborne aircraft to enter tornado watch areas unnotified, landings to go unanalyzed, and alternate weather awareness to collapse.
- **PROOF:** NASA ASRS ACN 1532: After receiving 17 flights in a pass-down while handling 6–8 pending releases, 14 pending departures, and >20 airborne flights in tornado/convective weather before handing off to a <2-month trainee, an air carrier dispatcher missed notifying a flight until it was nearly through a tornado watch area and lost alternate awareness. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-125` — asrs_hazmat_wet_package_cleanup (`PRIMARY`)
- **DON'T:** DO NOT order untrained ramp personnel without Dangerous Goods PPE to wipe up uncharacterized liquid around a wet Class 9 Hazmat package as if it were just water.
- **WHEN:** During cargo pit offload whenever liquid surrounds a marked Class 9 Dangerous Goods package and only general cleaning supplies (paper towels, Clorox wipes) are on hand.
- **WHY:** Treating unverified moisture on a wet Hazmat container as harmless water exposes unequipped, untrained ramp workers to potential Dangerous Goods spills, violates Hazmat cleanup mandates, and precipitates safety work stoppages and departure delays.
- **PROOF:** NASA ASRS ACN 1533: When an arrival aircraft had forward pit 3 soaked and a Class 9 Hazmat package base wet, managers declared it just water and aggressively ordered ramp agents armed only with paper towels and Clorox wipes to clean it, forcing a Shop Steward-backed work refusal until trained PPE personnel handled it. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-126` — asrs_tailwheel_linkage_slop (`PRIMARY`)
- **DON'T:** NEVER conduct tailwheel landing or stop-and-go training in an aircraft exhibiting excessive side-to-side free play in the tailwheel steering linkage.
- **WHEN:** During ground inspection or rollout/power transitions on stop-and-go landings in conventional-gear (tailwheel) aircraft.
- **WHY:** Lateral deadband between rudder deflection and tailwheel steering (such as 5 inches of sloppy travel) delays or eliminates positive ground directional authority during rollout and power-up, triggering sudden yaw divergence and runway excursion into edge signage.
- **PROOF:** NASA ASRS ACN 1534: During tailwheel stop-and-go training, directional control was lost and the aircraft ended up facing ~230 degrees after striking a runway electrical hold-short sign; post-incident inspection found ~5 inches of side-to-side sloppy tailwheel travel with the rudder held stationary. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-127` — asrs_deice_apu_intake_rotation_smoke (`PRIMARY`)
- **DON'T:** DO NOT allow Type I/IV de-ice fluid near the APU or aft-fuselage area or rely solely on a 3-minute post-deice pack-off ground timer to prevent takeoff bleed smoke.
- **WHEN:** On rear-APU/pack regional jets (e.g., CRJ200) after Type I and Type IV de-icing application prior to takeoff.
- **WHY:** De-ice fluid sprayed into the APU/aft-fuselage area remains pooled while the aircraft sits or taxis flat, outlasting a timed ground delay; at takeoff rotation, nose-up pitch shifts the pooled fluid directly into the packs, flooding cockpit and cabin vents with smoke at 200–300 ft AGL.
- **PROOF:** NASA ASRS ACN 3501: A CRJ200 crew waited longer than the SOP 3-minute post-deice delay using the nav clock before turning packs on, yet at 200–300 ft AGL after rotation white smoke from de-ice fluid sprayed into the APU area flooded the cockpit and cabin, forcing an emergency return and evacuation. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-128` — asrs_atc_fusion_radar_false_targets (`PRIMARY`)
- **DON'T:** NEVER continue working terminal arrivals in multi-sensor FUSION radar mode once a contributing radar site fails or phantom discrete-code targets appear.
- **WHEN:** In TRACON approach control whenever a contributing radar sensor fails or phantom targets track outbound/converging near active ILS localizers.
- **WHY:** A degraded sensor input causes FUSION to reflect and synthesize false discrete-code targets on converging paths with live arrivals, forcing controllers to issue spurious traffic alerts and eroding pilot confidence in genuine ATC conflict advisories.
- **PROOF:** NASA ASRS ACN 3502: At SCT TRACON, after one San Diego radar failed, FUSION generated multiple false discrete-code targets converging within 1–2 miles of B737 arrivals on the 25L ILS; switching immediately to single-sensor mode eliminated all false targets. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-129` — asrs_step_climb_datablock_interim_conflict (`PRIMARY`)
- **DON'T:** NEVER overwrite an active cleared interim altitude in the ATC datablock with a higher requested altitude for handoff pre-staging while traffic remains directly above.
- **WHEN:** When step-climbing departing traffic in IMC to level 1,000 ft beneath an overhead aircraft (e.g., FL300 below FL310) prior to sector handoff.
- **WHY:** Pre-entering the higher requested altitude (FL330) into the handoff datablock while withholding traffic calls until aircraft are side-by-side obscures the active altitude cap and allows high vertical closure rates toward FL310 in IMC, triggering an avoidable TCAS Resolution Advisory before level-off.
- **PROOF:** NASA ASRS ACN 3504: While a jet climbed to FL300 beneath a transport at FL310, the D-side changed the datablock interim altitude to FL330 for handoff and ATC did not call traffic until the aircraft were side-by-side, leading to an IMC TCAS RA that arrested the climb at FL296. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-130` — asrs_ils_faf_glideslope_altitude_discrepancy (`PRIMARY`)
- **DON'T:** NEVER ignore a repeatable discrepancy between the charted ILS Final Approach Fix glideslope crossing altitude and your actual barometric altitude on the electronic glideslope.
- **WHEN:** When crossing a DME/GPS-defined Final Approach Fix while tracking an ILS electronic glideslope (e.g., CEKRA at 9.9 DME on RUT ILS Z RWY 19).
- **WHY:** A consistent 400-ft mismatch across multiple airframes and weather regimes signals either an erroneous approach-plate crossing altitude or a misaligned electronic glideslope beam, creating a systematic vertical-profile hazard if left unreported or unverified against raw DME/GPS altitudes.
- **PROOF:** NASA ASRS ACN 3506: On three consecutive days across different aircraft and weather conditions on the RUT ILS Z RWY 19 approach, aircraft centered on the glideslope crossed FAF CEKRA (9.9 DME / GPS) at 4,300 ft instead of the charted 3,900 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-131` — asrs_compressor_stall_no_egt_warning (`PRIMARY`)
- **DON'T:** DO NOT wait for EGT overtemp or vibration exceedances before reducing thrust and executing the compressor-stall QRH during initial climb.
- **WHEN:** Initial climb or high-power phase when multiple bangs, airframe shudder, momentary yaw, or N1 surges appear without EGT or vibration warnings.
- **WHY:** Compressor stalls produce violent airflow disruption, thrust asymmetry, and visible smoke well before thermal limits or vibration sensors trip; holding climb power risks uncontained stall progression or structural engine damage.
- **PROOF:** NASA ASRS ACN 3507: During initial climb at ~1,000 ft MSL, the #3 engine suffered 5-7 loud bangs, airframe shudder, yawing, N1 gauge surges, and black smoke reported by tower, with zero overtemp or excessive vibration indications until thrust was manually reduced to ~2/3 power. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-132` — asrs_digital_atis_trailing_timestamp (`PRIMARY`)
- **DON'T:** DO NOT accept a digital ATIS altimeter setting from the header time alone without verifying the observation timestamp following the ATIS body.
- **WHEN:** Obtaining digital ATIS during descent (especially through FL180) when observed winds diverge from the forecast or pressure is changing rapidly.
- **WHY:** Digital ATIS formats can display the message retrieval time above the text while placing the stale weather-observation timestamp at the bottom; applying an outdated altimeter setting shifts indicated altitude linearly (~1,000 ft per 1.00 inHg), causing uncommanded altitude busts below assigned ATC clearances.
- **PROOF:** NASA ASRS ACN 3508: A CRJ900 crew descending through FL180 into MSP saw XL:44Z above the digital ATIS body, missed the trailing XA:53Z observation timestamp, set stale altimeter 30.11 instead of 29.52, and descended to 8,600 ft mode-C when cleared to 9,000 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-133` — asrs_tailwind_glideslope_gpws_trigger (`PRIMARY`)
- **DON'T:** DO NOT carry high approach speeds (e.g., 170 KIAS at partial flaps) down an ILS glideslope when a strong tailwind aloft is present.
- **WHEN:** Flying a coupled or manual glideslope approach around 2,000 ft AGL or lower with high indicated airspeed and a ~30 kt or greater tailwind aloft.
- **WHY:** A tailwind increases groundspeed above indicated airspeed, forcing a proportionally higher vertical descent rate (VVI) to stay on a fixed glideslope angle; that elevated sink rate can exceed GPWS terrain-closure thresholds and force a mandatory terrain-avoidance go-around even when on LOC/GS.
- **PROOF:** NASA ASRS ACN 3509: A B737 coupled on ILS 34L into RNO at Flaps 5 and ~170 KIAS encountered a ~30 kt tailwind at altitude, increasing descent VVI enough to trigger a GPWS terrain warning at ~2,000 ft AGL despite being visually aligned on LOC/GS. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-134` — asrs_bleed_duct_uncontrollable_temp (`PRIMARY`)
- **DON'T:** DO NOT continue climbing into high flight levels when cockpit temperature becomes uncontrollable after an unexplained takeoff thud, even if engine gauges read normal.
- **WHEN:** Climbing past 10,000 ft after an unattributed structural or mechanical thud during takeoff power application followed by loss of cabin/cockpit temperature control.
- **WHY:** A partially cracked bleed or air-conditioning pack duct can leave engine parameters normal and hold marginal cabin pressure at low differential pressure, then rupture catastrophically under higher differential pressure at altitude—triggering rapid decompression, loud cabin noise masking interphone chimes, and an emergency descent/overweight landing.
- **PROOF:** NASA ASRS ACN 3510: After a dull thud at takeoff power with normal engine indications, cockpit temperature became uncontrollable through 10,000 ft; at FL280 a left AC pack stainless steel duct peeled open completely at a weld joint, causing cabin altitude >10,000 ft at 1,000 fpm, acoustic masking of call chimes, and failure of passenger O2 masks to deploy. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-135` — asrs_intact_breaker_alternator_failure (`PRIMARY`)
- **DON'T:** DO NOT assume an un-tripped alternator circuit breaker means charging is intact or continue enroute after simultaneous RF/avionics anomalies.
- **WHEN:** Experiencing uncommanded radio static, a stuck transmit key, or unexpected ELT activation in flight even when no electrical circuit breakers have popped.
- **WHY:** Alternator or voltage-regulator failures frequently occur without tripping the alternator circuit breaker, while a stuck transmitter and active ELT rapidly deplete battery capacity and sever ATC/tower communications if the flight continues past the nearest suitable airport.
- **PROOF:** NASA ASRS ACN 3511: Enroute in a BE-35, persistent static progressed to a stuck mic and spurious ELT activation before the pilot checked the panel and found the alternator not charging despite an un-tripped circuit breaker; cycling the field switch and breaker failed to restore power, requiring immediate diversion. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-136` — asrs_partial_hazmat_shipment_acceptance (`PRIMARY`)
- **DON'T:** DO NOT accept remaining uninspected boxes from a multi-piece cargo shipment once any box in that shipment is identified as undeclared or prohibited HAZMAT.
- **WHEN:** Preflight or ramp loading whenever a multi-box consignment reveals mislabeled, undeclared, or prohibited dangerous goods (e.g., Oxidizer 5.1 or suspected batteries).
- **WHY:** Clearing unlabeled or unverified companion boxes from a partially non-compliant shipment assumes packaging consistency that has already been disproven, risking carriage of hidden oxidizers or lithium batteries in an inaccessible cargo compartment.
- **PROOF:** NASA ASRS ACN 3512: On a parked CRJ-900 with 4 aft-cargo boxes, 2 bore 'Oxidizer 5.1' labels while ramp initially suspected a battery; the on-duty HAZMAT specialist cleared the other 2 unknown boxes to fly until the Captain refused carriage without inspection or removal. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-137` — asrs_vnav_missing_perf_pitchover (`PRIMARY`)
- **DON'T:** DO NOT remain in VNAV pitch mode or rely on pre-takeoff FMA verification if the aircraft pitches over around 400 ft RA with VNAV ALT annunciated below MCP altitude.
- **WHEN:** Initial climb around 400 ft RA on an LNAV/VNAV departure when unexpected pitch-over, deceleration, or VNAV ALT appears despite a higher cleared MCP altitude.
- **WHY:** Missing or dropped CDU performance/legs data causes VNAV to command premature level-off and deceleration right after takeoff regardless of MCP altitude and pre-takeoff FMA checks; staying in VNAV risks low-altitude stall/flap-speed exceedance unless overridden immediately with FLCH and manual speed selection.
- **PROOF:** NASA ASRS ACN 3513: During an 820,000 lb LNAV/VNAV takeoff from VHHH with proper takeoff FMAs, the aircraft decelerated and pitched over at ~400 ft RA displaying VNAV ALT instead of VNAV SPD despite 5,000 ft in the MCP window because all CDU legs/performance data was missing, requiring manual switch to FLCH and manual speed setting. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-138` — asrs_high_sink_rate_visual_trail (`PRIMARY`)
- **DON'T:** DO NOT sustain steep autopilot descent rates (e.g., 2,400 fpm) when sequenced closely in trail behind traffic on a visual approach.
- **WHEN:** Following preceding arrival traffic within ~6 NM on a visual approach where the lead aircraft may maneuver, slow, or execute a 360 to lose altitude.
- **WHY:** High vertical momentum (~2,400 fpm) on autopilot consumes hundreds of feet of altitude during arrest and turn initiation; if the lead aircraft maneuvers unexpectedly and ATC issues an immediate level-off and vector, disconnecting the autopilot still produces high G-loads and 200-300 ft altitude excursions.
- **PROOF:** NASA ASRS ACN 3514: A corporate jet descending at 2,400 fpm and 210 kts 6 NM behind an airliner on visual approach 07R at LAS could not arrest its sink rate before overshooting an emergency 8,000 ft level-off down to 7,700-7,800 ft while turning aggressively after the lead airliner executed an unplanned right 360. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-139` — asrs_notam_taxiway_closure_runway_exits (`PRIMARY`)
- **DON'T:** DO NOT treat taxiway-closure NOTAMs as leaving runway turnoffs open or rely on unlabeled A/FD diagrams to plan runway exits.
- **WHEN:** Planning landing or departure at an airport with active taxiway construction NOTAMs and airport diagrams lacking explicit taxiway labels.
- **WHY:** Taxiway closures frequently sever every mid- and end-runway turnoff (leaving zero asphalt) without an explicit runway-exit NOTAM; without verified exit availability, a non-STOL landing forces an unplanned back-taxi on the active runway into the path of trailing final-approach traffic.
- **PROOF:** NASA ASRS ACN 3515: At GAI, NOTAMs closed Taxiways F, E, D, the parallel taxiway, and self-fuel ramp taxiway without stating runway exits had zero asphalt, and the A/FD omitted taxiway labels; an RV12 landing Rwy 32 found no exits past the first STOL turnoff, had to back-taxi ahead of short-final traffic, and exited onto grass. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-140` — asrs_visual_sep_active_departure_corridor (`PRIMARY`)
- **DON'T:** DO NOT rely on Tower visual separation or management accommodation to route low-altitude crossing aircraft across an active jet departure corridor.
- **WHEN:** Authorizing or sequencing slow/loitering VFR or photo-mission flights at ~1,000-2,000 ft across the initial climb path of departing turbine aircraft.
- **WHY:** High climb rates of departing jets close horizontal and vertical separation inside 0.5 NM within seconds of liftoff, outpacing visual-separation reaction times and causing radar tag merges and terminal conflict alerts directly in the initial climb segment.
- **PROOF:** NASA ASRS ACN 3518: Management forced TRACON/Tower to accommodate an eastbound photo-mission aircraft at 1,900 ft across the departure path using Tower visual separation; a departing passenger jet climbing through 1,000 ft converged within 0.5 NM with merging radar tags and a Conflict Alert on TRACON scope. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-141` — asrs_ctaf_reciprocal_runway_takeoff (`PRIMARY`)
- **DON'T:** DO NOT treat CTAF radio silence and a pre-lineup visual scan as confirmation that the reciprocal runway is clear of short-final traffic.
- **WHEN:** Departing a non-towered airport with intersecting or bidirectional runway operations after zero CTAF replies.
- **WHY:** NORDO aircraft or pilots on the wrong frequency routinely fly straight-in or short-final approaches to the opposite runway without transmitting; a single scan before entering the runway can miss low-profile traffic aligned head-on, forcing a high-speed rejected takeoff after power is set.
- **PROOF:** NASA ASRS ACN 3519: A Beechjet 400A crew broadcast taxi and Rwy 10 departure calls on CTAF 123.075 at Statesville Regional, heard no traffic, and scanned visually before lineup, yet 5 seconds into takeoff roll encountered unannounced traffic on short final for opposite-direction Rwy 28, forcing an aborted takeoff. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-142` — asrs_mel_no_penalty_cross_check (`PRIMARY`)
- **DON'T:** DO NOT accept an MEL item's "no landing penalties" note on a flight-control computer without cross-checking the Flight Manual for dependent surface penalties.
- **WHEN:** Evaluating MEL dispatch release for any multi-system flight-control computer (e.g., A320 SEC/ELAC) that drives spoilers, elevators, or transducers.
- **WHY:** Top-level computer MEL entries can omit landing-distance or hydraulic-check penalties that reside under the resulting secondary surface-inoperative Flight Manual procedure (such as GND SPLR 5 INOP), leading crews to dispatch with uncalculated landing-distance margins or incomplete Maintenance verification across all hydraulic systems.
- **PROOF:** NASA ASRS ACN 3520: An A320 MEL for 'SEC 2 indication INOP F/CTL page' stated no landing penalties under flight crew notes, contradicting the Flight Manual 'F/CTL GND SPLR 5 INOP' requirement (Spoiler 5 loss from SEC 2) that imposed a landing-distance procedure, plus ambiguous hydraulic/sidestick-transducer check wording Maintenance could not clarify; the Captain refused the aircraft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-143` — asrs_lineup_flicker_warning_suppression (`PRIMARY`)
- **DON'T:** DO NOT withhold or dismiss a momentary Master Warning blink observed during runway lineup just because engine gauges appear normal afterward.
- **WHEN:** Lining up on the runway or completing before-takeoff flows when any transient Master Warning or caution flicker occurs prior to setting takeoff power.
- **WHY:** Intermittent electrical/cannon-plug faults or borderline fluid pressures frequently manifest as brief blinks at idle/taxi power and convert into hard warnings under takeoff vibration and acceleration near V1, turning a benign zero-speed gate return into a high-energy rejected takeoff.
- **PROOF:** NASA ASRS ACN 3523: A DHC-8-100 FO saw the Master Warning faintly blink during before-takeoff flow lining up on Rwy 34 and stayed silent because indications looked normal; just before V1 (~85-90 kts) Master Warning and #1 Engine Low Oil Pressure lit continuously, forcing a high-speed RTO (cannon plug cleaned and oil added at gate). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-144` — asrs_fmc_step_climb_fuel_burn (`PRIMARY`)
- **DON'T:** NEVER accept a minimum-fuel release with no alternate based on VMC weather without verifying FMC step-climb feasibility against aircraft weight.
- **WHEN:** Dispatching or accepting a flight release near takeoff fuel minimums with step-planned altitudes (e.g., FL370/FL390) and no alternate.
- **WHY:** Computer flight plans can schedule unrealistic step climbs (even near top-of-descent) that aircraft weight and FMC performance limits forbid; being trapped below planned altitude (e.g., FL350 instead of FL370/FL390) burns ~1,500 lbs extra fuel and erodes holding/landing reserves even in perfect weather.
- **PROOF:** NASA ASRS ACN 3526 (A321 dispatched with Contingency Fuel + 300 lb taxi + 35 min hold, no alternate; flight plan assumed FL370/FL390 including FL390 59 NM from destination, whereas FMC capped cruise at FL350, delayed FL370 by 1:25, never allowed FL390, and left the aircraft at 15,500 ft at 59 NM, landing with 5,900 lbs vs 7,400 lbs planned). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-145` — asrs_lnav_offset_atc_clearance (`PRIMARY`)
- **DON'T:** DO NOT engage an FMS/LNAV lateral route offset for wake turbulence avoidance prior to obtaining explicit ATC clearance unless declaring an emergency deviation.
- **WHEN:** Cruising in trail (~10-11 NM) at the same altitude when headwinds align wake turbulence with the trailing track and non-emergency LNAV offset is contemplated.
- **WHY:** Activating an LNAV offset commands an aggressive autopilot intercept cut (45 degrees or more) rather than a gentle drift; executing that sudden lateral vector before ATC coordination produces an unannounced track excursion on radar and triggers a pilot deviation even without loss of separation.
- **PROOF:** NASA ASRS ACN 3527 (B767 cruising 11 NM in trail of preceding aircraft entered 1 NM left LNAV offset when 100 mph headwinds blew wake straight back, before requesting ABQ ATC approval; autopilot executed an aggressive >=45-degree intercept cut, triggering a pilot deviation inquiry despite >10 NM separation). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-146` — asrs_pushback_brake_release_clearance (`PRIMARY`)
- **DON'T:** NEVER release aircraft parking brakes upon a ground crew's request before receiving explicit ATC or Ramp pushback clearance.
- **WHEN:** Preparing for gate departure at congested ramps where ground handlers under turnaround pressure request early brake release prior to Ramp/ATC approval.
- **WHY:** Releasing brakes before pushback clearance surrenders positive immobilization of the aircraft to ground personnel who lack ramp traffic situational awareness, risking unannounced pushback into conflicting taxiing aircraft or ramp equipment.
- **PROOF:** NASA ASRS ACN 3528 (A320 pushback crew in Mexico requested parking brake release without pushback clearance under on-time pressure before Ramp cleared push to spot 5). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-147` — asrs_ground_headset_relay_stop_signal (`PRIMARY`)
- **DON'T:** DO NOT rely solely on headset voice commands or resume headset explanations without visual hold confirmation when a non-tug ground walker fails to stop pushback.
- **WHEN:** Executing pushback with a headset operator walking off the tug, especially under potential language barriers when ATC/Ramp issues an urgent hold or stop order.
- **WHY:** When the headset person is not driving the tug and has partial comprehension of urgent commands like 'stop', verbal headset relays fail to halt the tug and continued headset chatter after a pause can be misread by the tug driver as a signal to resume pushing into conflicting traffic.
- **PROOF:** NASA ASRS ACN 3528 (During A320 pushback after Ramp ordered hold for traffic behind, non-tug headset handler did not comprehend 'stop', kept pushing until Captain yelled and waved out the window, then resumed pushing again while Captain explained the hold on headset). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-148` — asrs_cpdlc_aircraft_swap_verification (`PRIMARY`)
- **DON'T:** DO NOT assume an ATC route clearance was verified or matches the filed route merely because the CPDLC display shows no pending acknowledgment message.
- **WHEN:** Splitting preflight duties under time pressure or after an unscheduled aircraft swap where one pilot leaves the flight deck before joint briefing.
- **WHY:** Once a CPDLC message is acknowledged or cleared from the pending queue, no visual alert remains on the display; a returning pilot checking panel state misinterprets the quiet queue as clearance confirmation, leaving unbriefed ATC route revisions undetected in the FMC.
- **PROOF:** NASA ASRS ACN 3530 (Following a 55-minute late arrival and unscheduled aircraft swap at MCO, FO checked cockpit setup, saw no CPDLC message needing acknowledgment, and assumed Captain had accepted the clearance, masking a route revision until radar vector departure to JCT). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-149` — asrs_post_distraction_route_reverify (`PRIMARY`)
- **DON'T:** DO NOT verbally brief an IFR departure route 'as filed' from memory or skip post-distraction FMC/CPDLC re-verification after pushback cautions or ramp moves.
- **WHEN:** Conducting rushed Pilot Flying briefings followed by Master Caution QRH actions or unplanned ramp repositioning between pushback and takeoff.
- **WHY:** Expectation bias during a verbal 'as filed' briefing suppresses visual verification of revised clearances, and subsequent abnormal-checklist and ramp-maneuvering interruptions consume working memory so the FMC discrepancy remains unchallenged until departure radar vectors.
- **PROOF:** NASA ASRS ACN 3530 (Captain briefed route 'as filed' without re-reading CPDLC, then handled an Equipment Cooling Exhaust OFF Master Caution QRH and moved to a different ramp spot for a company aircraft, discovering an ATC-to-FMC route mismatch when vectored to JCT on initial climb). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-150` — asrs_arts_radar_cst_xxx_imc_upset (`PRIMARY`)
- **DON'T:** DO NOT dismiss radar data-tag 'XXX' altitude dropouts and 'CST' coast status as routine equipment glitches when an IFR aircraft is maneuvering in low IMC.
- **WHEN:** Controlling IFR aircraft on legacy terminal radar (e.g., ARTS IIE) during climbs or heading vectors inside low-ceiling IMC (e.g., 600 ft OVC).
- **WHY:** Legacy radar trackers display 'XXX' and switch to 'CST' specifically when rapid altitude excursions or abrupt speed/heading changes exceed tracking filter limits; treating the dropout as benign radar lag delays ATC intervention during spatial disorientation and loss of control.
- **PROOF:** NASA ASRS ACN 3531 (TRACON controller on ARTS IIE turned IFR C172 right heading 250 in 600 ft OVC; tag dropped from 1,700 ft to 'XXX' and 'CST' off primary target, then re-acquired northbound at 1,100 ft as pilot reported a problem requiring emergency declaration). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-151` — asrs_lsa_nose_gear_cycle_limit (`PRIMARY`)
- **DON'T:** DO NOT treat light-sport aircraft nose landing gear assemblies as indefinite on-condition parts solely because prior landings lacked hard or side-loaded touchdowns.
- **WHEN:** Operating or maintaining high-utilization training light-sport aircraft (e.g., Flight Design CTLS) performing repeated touch-and-go landings without cycle-based nose-gear replacement.
- **WHY:** Cumulative fatigue from repeated touch-and-go ground rollouts degrades the nose-gear strut assembly even when every individual touchdown is gentle and aligned; failure manifests suddenly under routine takeoff-roll loads without any preceding hard-landing exceedance.
- **PROOF:** NASA ASRS ACN 3533 (Flight Design CTLS nose gear collapsed during normal touch-and-go rollout after an on-centerline, main-gear-first landing with no significant side loading, forcing an emergency shutdown and evacuation). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-152` — asrs_aerotow_steep_turn_slack_release (`PRIMARY`)
- **DON'T:** DO NOT allow a glider on aerotow to drift outside a steep turn or cycle yaw and airbrakes to pull out slack near the runway without expecting tow release.
- **WHEN:** Performing an aerotow climb in a steep continuous turn close to the runway pattern where lateral drift induces tow-line slack.
- **WHY:** Drifting to the outside of a steep tow turn creates slack and abrupt line-tension surges when yaw and airbrakes are applied and retracted; this instability triggers an unplanned low-altitude tow release while poorly positioned, leaving minimal altitude (~350 ft AGL) and alignment margin to reach the runway.
- **PROOF:** NASA ASRS ACN 3534 (Second-solo student glider drifted right/outside during tow plane's steep continuous left turn, used yaw and airbrakes to remove slack, and had the tow line release 1-2 seconds after airbrake retraction at ~350 ft AGL, 1/4 mile from threshold and 30 degrees off centerline). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-153` — asrs_aerotow_post_release_collision (`PRIMARY`)
- **DON'T:** DO NOT level wings straight ahead after an unexpected aerotow release without continuously tracking the tow plane's breakaway turn, nor turn across the glider's path.
- **WHEN:** Immediately following an intentional or unexpected aerotow rope release during a steep turning climb.
- **WHY:** A glider leveling wings straight ahead out of a left-turning tow becomes co-altitude and convergent if the tow pilot reverses into a right breakaway turn after release; losing continuous visual separation on breakaway creates an immediate head-on or crossing Near Mid-Air Collision vector.
- **PROOF:** NASA ASRS ACN 3534 (Immediately after tow release in a steep left turn, student glider pilot leveled wings straight ahead while the tow plane turned right onto a collision course, forcing an evasive pitch-up as the tow plane passed underneath in a Near Mid-Air Collision). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-154` — tailwheel_ground_handling (`PRIMARY`)
- **DON'T:** DO NOT apply heavy or aggressive wheel brakes while turning in a tailwheel aircraft—use only feather-light brake pressure until rolling straight.
- **WHEN:** Exiting a runway onto a taxiway at excess taxi speed in a conventional-gear (tailwheel) aircraft while initiating or holding a turn.
- **WHY:** Because main wheels sit forward of the center of gravity, strong braking creates a nose-down pitching moment around the main axle; combined with lateral turning inertia, the tail lifts violently, causing a propeller strike and flipping the aircraft inverted.
- **PROOF:** NASA ASRS ACN 20001: solo tailwheel pilot exited onto Taxiway XX in a left turn, braked too hard to slow down, lifted the tail, struck the prop, and flipped the airplane upside down. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-155` — cockpit_smoke_oxygen_crm (`PRIMARY`)
- **DON'T:** NEVER mix cockpit speaker audio with headset audio between pilots after donning quick-donning oxygen masks during a smoke or fumes emergency.
- **WHEN:** At low altitude shortly after takeoff (e.g., 500 ft AGL) when smoke or burning odors trigger oxygen mask use and an immediate emergency return.
- **WHY:** Oxygen mask regulator noise and speaker/headset channel mismatch degrade intra-cockpit voice clarity right when pilots must rapidly coordinate ATC priority handling, cabin checks, and FMGC direct-to diversion inputs.
- **PROOF:** NASA ASRS ACN 20003: A319 Captain on oxygen and cockpit speaker struggled to communicate with the First Officer on oxygen and headset after smelling smoke at 500 ft on takeoff, compounding FMGC diversion workload. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-156` — icing_non_normal_approach_workload (`PRIMARY`)
- **DON'T:** NEVER press straight down a tight downwind arrival toward final while simultaneously troubleshooting a closed-bleed anti-ice duct failure in icing conditions.
- **WHEN:** Descending on a STAR or downwind leg below 8,000 ft in IMC icing conditions when an ANTI-ICE DUCT warning closes the anti-ice bleeds and forces a QRH non-normal checklist.
- **WHY:** Concurrent descent management, QRH troubleshooting confusion, and querying cabin crew for wing-ice checks saturate both Pilot Flying and Pilot Monitoring, causing an unstabilized approach that forces a go-around in icing conditions.
- **PROOF:** NASA ASRS ACN 20005: CRJ-900 crew experienced ANTI-ICE DUCT warning and bleed closure at 8,000 ft / 210 IAS in IMC with frost on wings; QRH distraction on downwind produced an unstabilized approach and go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-157` — fatigue_ramp_taxi_clearance (`PRIMARY`)
- **DON'T:** NEVER taxi onto a terminal ramp or toward an assigned gate without explicit clearance and visible ground marshallers, wands, or active gate guidance.
- **WHEN:** Arriving at the end of a severely disrupted, fatiguing duty day involving unplanned deicing, negated holdover times, and mid-arrival schedule changes.
- **WHY:** Acute mental fatigue and schedule frustration induce expectation bias toward the briefed gate, causing crews to cross onto an unmonitored, completely dark, unstaffed ramp without clearance and risk ground conflicts.
- **PROOF:** NASA ASRS ACN 20006: air carrier crew after snow-squall deicing delays and an overnight reassignment taxied onto the ramp without clearance toward an empty, unlit Gate X with no rampers or wands. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-158` — low_visibility_prm_monitoring (`PRIMARY`)
- **DON'T:** NEVER wait until inside the 1-mile Transfer Control Point to intervene on erratic localizer tracking during a low-visibility ILS PRM approach.
- **WHEN:** Monitoring or flying an ILS PRM approach in 1 SM / 300 ft ceiling weather when an aircraft oscillates north and south of the localizer outside the 1-mile TCP.
- **WHY:** Failure of the final monitor to transmit before the 1-mile TCP allows lateral drift inside 1 mile (e.g., 1,400 ft) where an aircraft can align with a parallel taxiway and miss the first tower go-around call, leaving only ASDE-X AMASS alerts.
- **PROOF:** NASA ASRS ACN 20007: ATL ILS PRM Runway 9R arrival with silent A80 monitor drifted south inside 1 mile aligned for Taxiway R and missed the initial tower go-around call until ASDE-X AMASS alerted. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-159` — tis_evasive_maneuver_lag (`PRIMARY`)
- **DON'T:** NEVER select a blind evasive turn direction based solely on a TIS traffic dot when fast-maneuvering aerobatic traffic is behind your aircraft.
- **WHEN:** Flying VFR holds near civil airports where military or aerobatic aircraft are maneuvering unannounced on UNICOM and TIS shows a co-altitude target behind you.
- **WHY:** TIS update latency lags behind rapid aerobatic bank and altitude reversals, collapsing the displayed target into an ambiguous co-altitude dot over your ownship with zero reliable cue on whether to climb, descend, or turn left or right.
- **PROOF:** NASA ASRS ACN 20008: VFR instructor in a practice hold south of CPK saw TIS jump from 1,000 ft high behind them to a co-altitude blob hovering over ownship from silent military T-6 aerobatics, unable to tell which way to evade until spotting the T-6 banking away 10 seconds later. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-160` — instrument_approach_traffic_conflict (`PRIMARY`)
- **DON'T:** NEVER continue descending on an ATC-cleared instrument approach waiting for TRACON to cancel your clearance when a 12 o'clock TA shows co-altitude traffic.
- **WHEN:** Approaching the Final Approach Fix on an ATC-cleared GPS/instrument approach while cockpit traffic displays show a yellow TA within 100 ft at 12 o'clock.
- **WHY:** Controller workload or inexperience can delay approach cancellation or climb vectors past loss of separation; immediate pilot action to arrest descent and turn off final is required to avoid a head-on mid-air collision.
- **PROOF:** NASA ASRS ACN 20009: C310 cleared for GPS approach received a G500 TXI/GTN 750 yellow TA at 12 o'clock (-100 ft) before the FAF with no ATC intervention; arresting descent and turning 30 degrees right put the conflict directly under the left wing. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-161` — night_visual_mountain_glideslope_capture (`PRIMARY`)
- **DON'T:** NEVER set the Final Approach Fix minimum altitude and arm early glideslope capture on a night visual base turn in mountainous terrain without verifying intermediate ridge elevations.
- **WHEN:** Turning base 4 to 5 miles outside the FAF at night into an unfamiliar high-terrain airport (e.g., RNO Runway 16R) on a visual approach backed by an ILS.
- **WHY:** Misinterpreting glideslope intercept geometry while descending to the FAF minimum (6,400 ft at DICEY) before reaching the FAF lets early glideslope capture descend the aircraft toward un-briefed intermediate terrain (a 6,219 ft hill between TAKLE and DICEY).
- **PROOF:** NASA ASRS ACN 20010: crew flying night visual to RNO 16R dialed 6,400 ft and armed approach 4-5 miles outside DICEY, capturing glideslope through 7,000 ft and triggering EGPWS Terrain and Tower low-altitude alerts over a 6,219 ft hill. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-162` — parallel_runway_hold_short_geometry (`PRIMARY`)
- **DON'T:** NEVER advance past intermediate hold-short markings onto short taxiway stubs between closely spaced parallel runways without explicit ATC approval.
- **WHEN:** Taxiing a large transport aircraft between parallel runways (e.g., MDW Taxiway Echo E1/E2/E3 between Runway 31R and Runway 31C) for departure.
- **WHY:** The fuselage length of air-carrier aircraft exceeds the buffer between parallel runway edges, so lining up on E3 without approval leaves the tail fouling the Runway 31R landing zone while traffic is cleared to land on 31R.
- **PROOF:** NASA ASRS ACN 20012: MDW First Officer reported ~90% of Captains unaware of the Company Safety Alert routinely line up on Taxiway E3 without ATC approval, leaving aircraft inside the 31R approach/landing zone while GA traffic lands on 31R. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-163` — autothrottle_lvl_chg_alt_hold_trap (`PRIMARY`)
- **DON'T:** NEVER manually retard autothrottles to idle in LVL CHG and then snap into ALT HOLD without immediately verifying thrust recovery and airspeed trend.
- **WHEN:** Intercepting an approach early in a B737NG with Flaps 5, open speed window, and autothrottles engaged, then arresting a LVL CHG descent into ALT HOLD to honor an airspace floor.
- **WHY:** Pulling thrust to idle during LVL CHG and abruptly switching to ALT HOLD while heads-down reprogramming VNAV path leaves high-drag flaps out at idle/low thrust, bleeding airspeed rapidly (180 to 155 kts) as pitch holds altitude.
- **PROOF:** NASA ASRS ACN 20013: B737NG FO on HYDRR1 arrival to PHX 25L retarded throttles to idle in LVL CHG at Flaps 5/180 kts, leveled at 3,900 ft in ALT HOLD for Class B, and bled down to ~155 kts while setting up VNAV until pushing throttles to stops. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-164` — convective_missed_approach_trap (`PRIMARY`)
- **DON'T:** NEVER initiate an approach inside the FAF when severe convective cells sit on the departure end of the runway, eliminating a safe windshear go-around corridor.
- **WHEN:** Approaching an airport with active windshear alerts on final while radar paints severe thunderstorm/microburst cells along the missed-approach path.
- **WHY:** Encountering windshear inside the FAF (+20/-10 kt surge, flap overspeed, and GPWS pull-up) traps the crew between an unsafe go-around directly into microbursts and forcing an unstabilized, flap-overspeeded landing.
- **PROOF:** NASA ASRS ACN 20014: air carrier crew on IAH approach inside FAF hit EGPWS windshear (+20/-10 kts, flap overspeed, GPWS pull-up) and continued an unstabilized landing because severe weather sat off the opposite side of the airport. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-165` — simulated_imc_briefing_stepdown (`PRIMARY`)
- **DON'T:** NEVER brief an instrument approach plate while already under view-limiting foggles and descend straight to circling minimums at an outer intersection.
- **WHEN:** Conducting simulated instrument training approaches (e.g., VOR circle-to-land) under foggles when navigating past outer approach fixes toward the airport.
- **WHY:** Briefing charts under foggles degrades spatial and stepdown comprehension while removing outside visual height references, causing premature descent to the circling minimum (540 ft) before reaching the missed-approach/circling segment.
- **PROOF:** NASA ASRS ACN 20015: pilot shooting simulated VOR 24 circle Runway 14 at MJX briefed the plate under foggles and descended to the 540 ft circling minimum around AYCEE intersection until the instructor ordered an immediate climb. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-166` — vfr_flight_following_handoff_vector (`PRIMARY`)
- **DON'T:** NEVER execute an ATC collision-avoidance turn while descending on VFR flight following across a sector handoff without visually confirming the traffic's actual position and altitude.
- **WHEN:** Immediately after an enroute radar handoff while initiating a VFR descent and receiving a Mode C traffic call and small heading vector from the new controller.
- **WHY:** Controller handoff miscorrelation or stale/misread Mode C data can report traffic at the wrong clock bearing and altitude (e.g., 9,500 ft at 12 o'clock when actually ~8,600 ft at 10 o'clock), causing an avoidance turn to vector you directly into an NMAC.
- **PROOF:** NASA ASRS ACN 20016: BE36 handed off between OAK Center controllers descending below 9,000 ft was told traffic was 12 o'clock at 9,500 Mode C and given a 15-degree left turn, passing within 100 ft laterally and 200 ft above a Cessna at 10 o'clock. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-167` — frozen_gps_moving_map_airspace (`PRIMARY`)
- **DON'T:** NEVER climb above an overlying Class B airspace floor relying solely on an EFB or glide-computer moving map without verifying live map rotation during circling turns.
- **WHEN:** Thermalling or circling in a glider near or beneath a Class B airspace shelf (e.g., 3,500 ft MSL) while depending on GPS moving-map boundaries and audible airspace alerts.
- **WHY:** Silent GPS signal loss freezes the moving map at the last valid fix outside the Class B lateral boundary and disables audible airspace warnings, letting a climb above the floor penetrate Class B undetected until the pilot notices the map no longer rotates.
- **PROOF:** NASA ASRS ACN 20017: Mini-LAK glider pilot thermalling near ZZZ1 3,500 ft Class B shelf climbed to 4,000-4,100 ft because the glide computer map froze outside lateral boundaries after GPS signal loss. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-168` — emergency_diversion_mel_pressurization (`PRIMARY`)
- **DON'T:** NEVER assume the nearest airport on an FMS alternate divert page is open, staffed, or reachable via ACARS during an enroute MEL-degraded depressurization.
- **WHEN:** Cruising with one air conditioning pack deferred under MEL when the remaining pack fails, forcing an emergency descent to 10,000 ft without SATCOM.
- **WHY:** FMS divert pages surface physical proximity rather than real-time tower/airport staffing hours, while low-altitude terrain or sparse datalink coverage blocks ACARS dispatch coordination, costing critical time and fuel before re-routing to a staffed field.
- **PROOF:** NASA ASRS ACN 20018: Boeing 757 with a MEL-deferred right A/C pack lost its left pack valve at FL300, descended to 10,000 ft without SATCOM or ACARS coverage, and had to abandon its initial FMS nearest-divert choice (ZZZZ) when ATC advised it was unstaffed and closed until later. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-169` — radar_departure_release_expectation_bias (`PRIMARY`)
- **DON'T:** NEVER treat an initial climbing Mode C hit or standard LOA climb ceiling as proof a hustled departure is climbing above Minimum IFR Altitude.
- **WHEN:** Receiving radar handoff of a departure released by a busy tower under visual separation where an LOA requires climbing to 14,000 ft across high-MIA terrain.
- **WHY:** Tower time pressure to launch ahead of an arrival induces a pilot-tower altitude readback error (e.g., 4,000 ft instead of 14,000 ft), while an intermediate Mode C readout (4,100 ft) confirms the controller's expectation bias of a continuing climb and masks a level-off below the 6,000 ft MIA.
- **PROOF:** NASA ASRS ACN 20019: Center controller missed a departure checking in level at 4,000 ft—below the 6,000 ft Minimum IFR Altitude—after Tower rushed its release and a 4,100 ft Mode C hit reinforced expectations of the LOA-mandated 14,000 ft climb. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-170` — unstabilized_approach_fms_resequencing (`PRIMARY`)
- **DON'T:** NEVER disconnect the autopilot to force a tailwind inbound turn at idle thrust to capture glideslope after an FMS mis-sequences abeam the runway.
- **WHEN:** Cleared for an ILS approach while passing abeam the airport with a tailwind, high groundspeed, and an FMS that prematurely sequences to the runway.
- **WHY:** Stopping the turn with HDG mode and fighting to resequence the FMS delays course alignment, while turning inbound manually at idle thrust without a procedure turn bleeds airspeed rapidly during descent in an attempt to meet the 1,000 ft AGL stabilization gate, triggering a stick shaker.
- **PROOF:** NASA ASRS ACN 20021: ERJ crew cleared for an ILS abeam the airport encountered premature FMS runway sequencing, skipped a procedure turn, and turned inbound manually at idle thrust with a tailwind to force glideslope capture, resulting in a speed deviation, stick shaker, and go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-171` — oceanic_datalink_cpdlc_ui_error (`PRIMARY`)
- **DON'T:** NEVER step away from an oceanic datalink sector after issuing a flight-level clearance without confirming SEND executed rather than VHF selection.
- **WHEN:** Transmitting an oceanic boundary altitude change on an Ocean21/ATOP workstation shortly before a controller relief break.
- **WHY:** Pressing VHF instead of SEND on the ATOP interface fails to transmit the CPDLC clearance to the aircraft while leaving the controller convinced the descent was issued, causing the flight to cross the oceanic FIR boundary at the wrong flight level.
- **PROOF:** NASA ASRS ACN 20022: ZNY Ocean21/ATOP controller hit VHF instead of SEND on a B767 FL340-to-FL310 descent clearance before taking a break, causing an airspace boundary altitude error into Santa Maria (LPAZ); multiple CPCs reported making the identical ATOP VHF-vs-SEND mistake. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-172` — sid_chart_dme_transcription_error (`PRIMARY`)
- **DON'T:** NEVER fly initial SID turn points from a handwritten scratchpad note or unhighlighted multi-departure chart without directly verifying the active DME.
- **WHEN:** Executing a complex initial climb departure procedure containing multiple overlapping transitions and closely numbered DME turn fixes (e.g., 2.5 vs 4.5 DME).
- **WHY:** Dense multi-procedure charts induce visual transposition between adjacent DME numbers, and relying on an FO's pre-copied note propagates the wrong fix into cockpit execution, delaying the initial climb turn by miles and risking airspace or traffic conflict.
- **PROOF:** NASA ASRS ACN 20023: Crew flying the LGA5 Whitestone climb misread the crowded Jeppesen chart and relied on the FO's wrong DME note, turning to 040 at 4.5 DME instead of 2.5 DME until queried by ATC. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-173` — ground_pushback_wet_apron_clearance (`PRIMARY`)
- **DON'T:** NEVER continue an aircraft pushback across a wet ramp when surface glare obscures the painted clearance lines, even with two wing walkers posted.
- **WHEN:** Pushing back a low-wing/underwing-engine airliner on a wet apron adjacent to staged baggage tugs and carts.
- **WHY:** Water sheen hides the painted safety limit line used by the tug driver for lateral wingtip and engine clearance, allowing the tug to swing the wing and engine pylon directly over occupied ground equipment despite wing-walker presence.
- **PROOF:** NASA ASRS ACN 20026: A320 pushback with two wing walkers swung the left wing directly over two tugs and baggage carts—narrowly missing the left engine and personnel—because the tug driver could not see the wet painted clearance line. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-174` — flight_duty_period_dispatch_coercion (`PRIMARY`)
- **DON'T:** NEVER accept a dispatcher's optimistic half-time ground-turn estimate or verbal takeoff-time legality claim when block time exceeds your remaining FDP limit.
- **WHEN:** Operating a late multi-segment airline rotation with single-digit minutes remaining before Max Wheels Up Time against a hard Flight Duty Period cutoff.
- **WHY:** Dispatch compresses planned load/unload durations to half normal to mask impending duty-time overruns and misrepresents wheels-up cutoffs (claiming takeoff at XJ:00 is legal when a 49-minute leg ends past XJ:30), coercing crews into illegal FAR duty extensions under threat of stranding.
- **PROOF:** NASA ASRS ACN 20027: With 6 minutes before Max Wheels Up Time for a 49-minute block leg ending past the XJ:30 FDP limit, Dispatch assumed half-time loading and falsely told the crew an XJ:00 takeoff was legal, resulting in an involuntary FDP extension. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-175` — multiengine_prop_governor_vibration_triage (`PRIMARY`)
- **DON'T:** NEVER continue a takeoff after a multi-second engine power-up lag, nor repeatedly test a prop RPM setting that triggers severe airframe vibration in climb.
- **WHEN:** Operating a twin-engine piston aircraft where throttle response lags on takeoff power-up and prop reduction to cruise-climb RPM induces severe vibration.
- **WHY:** An initial throttle lag signals a fuel, governor, or propeller anomaly masked at static full-forward prop settings, and repeatedly pulling props back into the resonant vibration band stresses the failing powerplant until uncommanded 150 RPM surges develop on short final.
- **PROOF:** NASA ASRS ACN 20028: Cessna twin crew continued takeoff after a 5-second right-engine power lag, repeatedly tested 2450 RPM cruise-climb despite severe vibration that only stopped at full-forward props, and suffered twice-commanded 150 RPM surges on short final. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-176` — parallel_runway_hold_short_incursion (`PRIMARY`)
- **DON'T:** NEVER assume an aircraft exiting a parallel runway onto a crossing runway will hold short of your active runway during your landing flare and rollout.
- **WHEN:** Landing on a parallel runway intersected by a crossing runway/exit (e.g., BOS 4L/33R) while preceding traffic exits the adjacent parallel runway.
- **WHY:** Pilots focused on runway exit and after-landing flow routinely overshoot intermediate hold-short bars on intersecting runways, entering the active parallel runway at touchdown speed and forcing emergency maximum braking to stop before downstream runway intersections.
- **PROOF:** NASA ASRS ACN 20029: ERJ-170 landing BOS 4L had to apply heavy braking to stop near Taxiway Quebec short of 33L when a Gulfstream exiting 4R onto 33R crossed onto 4L despite Tower hold-short and STOP instructions. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-177` — atc_loa_vs_airspace_design_mismatch (`PRIMARY`)
- **DON'T:** NEVER assume published STAR floor altitudes guarantee procedural separation from neighboring departures unless the matching departure cap is codified in the active LOA.
- **WHEN:** Opening or working enroute sectors beneath newly redesigned arrival STARs where departures climb out from an adjacent ATC facility.
- **WHY:** If airspace offices omit the designed departure route and altitude ceiling (e.g., over GRD at 16,000 ft) from the inter-facility Letter of Agreement, the adjacent center climbs departures straight into the STAR's "at or above 17,000 ft" stream, forcing tactical stop-offs and vectors.
- **PROOF:** NASA ASRS ACN 20030: ZTL Center had to cap a KCAE departure at 16,000 ft and vector it clear of KCLT BANKR STAR arrivals because ZTL's Airspace office omitted the GRD/16,000 ft procedural separation rule from the ZTL-ZJX Letter of Agreement. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-178` — uncoordinated_tracon_visual_runway_conflict (`PRIMARY`)
- **DON'T:** NEVER clear an IFR arrival for an unadvertised or non-standard runway visual approach without explicit Tower coordination during runway closures.
- **WHEN:** TRACON feeds a towered airport whose primary runway is closed by a disabled aircraft while Tower shifts IFR departures to an intersecting runway.
- **WHY:** Without verbal TRACON-Tower coordination, Tower launches IFR departures from the newly active intersecting runway/intersection at the exact moment TRACON routes a visual arrival to a conflicting runway, producing an immediate airborne separation breakdown.
- **PROOF:** NASA ASRS ACN 20031: After RWY 16 closed at HPN for a flat-tire aircraft, Tower launched an IFR departure off RWY 29 intersection A while N90/LGA TRACON simultaneously cleared an uncoordinated IFR visual approach to RWY 11, forcing an immediate turn-away. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-179` — combined_frequency_hearback_readback_gap (`PRIMARY`)
- **DON'T:** NEVER initiate an adjacent-facility landline coordination call immediately after issuing a descent clearance on combined frequencies without verifying full readback.
- **WHEN:** Working combined radar/TRACON frequencies with multiple aircraft checked in and an adjacent-sector handoff coordination pending.
- **WHY:** Diverting attention to the landline masks a partial or wrong-aircraft readback on the combined frequency, allowing a different inbound aircraft to execute the lower altitude clearance (3,000 ft) and descend below the Minimum Vectoring Altitude (3,400 ft MVA).
- **PROOF:** NASA ASRS ACN 20033: PIT TRACON controller on combined frequencies cleared departing Aircraft Y to 3,000 ft, immediately picked up the landline to YNG Approach, and missed inbound Aircraft X taking the clearance and descending to 3,300 ft inside JST's 3,400 ft MVA. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-180` — late_runway_swap_before_takeoff_checklist (`PRIMARY`)
- **DON'T:** NEVER call for the "below the line" Before Takeoff checklist or roll onto the runway while either pilot is heads-down updating FMS runway and V-speed data.
- **WHEN:** Taxiing out at a multi-parallel airport after back-to-back runway reassignments (e.g., 25L to 25R) followed by an immediate line-up-and-wait or rolling takeoff clearance.
- **WHY:** Re-entering flight plan data and performance V-speeds consumes pilot-monitoring bandwidth across the normal "above the line" configuration check, so calling "below the line" prematurely and rolling straight out of the taxiway turn skips flap/slat deployment until the takeoff warning horn sounds on thrust advance.
- **PROOF:** NASA ASRS ACN 35000: At LAX after two 25L/25R swaps, the crew ran the "below the line" checklist while the FO re-entered 25R FMS/V-speeds, accepted takeoff clearance mid-turn from Taxiway B, and triggered the zero-flaps/slats takeoff warning horn at 10-15 kt. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-181` — atc_runway_status_verification (`PRIMARY`)
- **DON'T:** NEVER clear an aircraft for approach based on an absent web NOTAM and an unverified after-hours phone confirmation when AWOS and the pilot report the airport closed.
- **WHEN:** When an inbound flight reports an active AWOS closure broadcast or ambiguous-time NOTAM (missing Local vs. Zulu designator) that conflicts with ATC's online NOTAM display.
- **WHY:** Web NOTAM portals can lag or omit local closures, and generic after-hours telephone transfers (answering "Oakland airport" instead of confirming Oakland Troy/VLL) fail to reach active airfield operations, sending landing traffic onto a closed runway occupied by men and equipment.
- **PROOF:** NASA ASRS ACN 35001 (D21 TRACON / VLL Oakland Troy Airport): TRACON supervisor saw no FAA website NOTAM and got a "Yes" from an after-hours phone transfer answering "Oakland airport", clearing the aircraft despite AWOS closure broadcast and forcing a go-around on UNICOM due to men and equipment on the runway. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-182` — flight_dispatch_diversion_control (`PRIMARY`)
- **DON'T:** DO NOT omit an amended dispatch release, fuel recalculation, or weather and NOTAM packet solely because a close-proximity diversion flight has already touched down.
- **WHEN:** When an air carrier flight (such as a CRJ-700) diverts to a nearby alternate for an abnormal condition like an uncorrectable fuel imbalance and lands before dispatch paperwork finishes.
- **WHY:** Updating only the computer flight record and notifying the diversion station leaves the legal dispatch release unamended for the actual destination and bypasses required fuel-burn, weather, and NOTAM verification under operational control procedures.
- **PROOF:** NASA ASRS ACN 35003 (CRJ-700 uncorrectable fuel imbalance diversion): Dispatcher updated the computer and notified the diversion station, then skipped amending the release, computing fuel, and sending weather/NOTAMs upon seeing the aircraft had already landed, later recognizing all three remained mandatory. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-183` — cabin_security_deplanement_control (`PRIMARY`)
- **DON'T:** NEVER allow a passenger who has already deplaned up the jetway to step back onto the aircraft to retrieve a forgotten bag, even when cabin crew want to avoid passenger conflict.
- **WHEN:** During post-flight deplanement at the gate after passengers have exited the cabin and entered the jetway, regardless of prior crew briefings.
- **WHY:** Once a passenger exits the sterile aircraft boundary into the jetway, unverified re-entry violates company security policy and FAR compliance; flight attendants yielding to "just left a bag" requests to avoid confrontation silently defeat explicit flight-deck briefings.
- **PROOF:** NASA ASRS ACN 35005 (A319 parked post-flight): Captain explicitly briefed the 1st Flight Attendant that deplaned passengers could not re-board, yet the FA admitted a female passenger who had gone up the jetway to retrieve a bag without challenging her until the Captain intervened. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-184` — ils_glideslope_automation_monitoring (`PRIMARY`)
- **DON'T:** NEVER leave an autopilot-coupled ILS approach unmonitored at glideslope capture on facilities with known glideslope anomalies such as TEB Runway 19.
- **WHEN:** When established on the localizer at 2,000 ft inside TUGGZ with autopilot engaged awaiting glideslope capture on the TEB ILS Runway 19 approach.
- **WHY:** Disturbed glideslope guidance at known-problem facilities commands an abrupt, uncommanded autopilot pitch-up at capture, causing a sudden altitude excursion and unstabilized approach unless the crew immediately overrides automation and flies a visual path backed by the localizer.
- **PROOF:** NASA ASRS ACN 35007 (TEB ILS Runway 19 inside TUGGZ): Medium transport established level at 2,000 ft with autopilot engaged experienced an abrupt, unexpected climb upon glideslope capture, requiring immediate manual override and visual/localizer tracking; noted as a known TEB users-group hazard. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-185` — avionics_power_cycle_dispatch (`PRIMARY`)
- **DON'T:** DO NOT accept an aircraft for takeoff after critical PFD or ND flags (such as red MAG and FD annunciations) merely because a maintenance-advised shutdown and power reset cleared the warning on the ground.
- **WHEN:** During taxi or pre-departure troubleshooting when primary flight/navigation display or heading/attitude flags appear and disappear following a full aircraft electrical shutdown and restart.
- **WHY:** A cold shutdown and restart clears latched fault annunciations without fixing underlying Status Display Unit (SDU) or sensor degradation, allowing dual-side intermittent blackouts of both Captain and First Officer PFDs/NDs to recur during climbout and force an abnormal air return.
- **PROOF:** NASA ASRS ACN 35008 (BE-400 PFD/ND & SDU failure): Red MAG and FD flags appeared on Captain's PFD/ND during taxi and cleared after a maintenance-advised complete shutdown and restart, only for both Captain and First Officer SDUs to fail intermittently during climbout and force a return to departure. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-186` — fms_runway_change_takeoff_abort (`PRIMARY`)
- **DON'T:** NEVER advance thrust levers from FLEX to TOGA and continue a takeoff roll after a Master Caution "ding" at thrust application by assuming only a flex temperature dropped out.
- **WHEN:** During a takeoff roll initiated shortly after a late runway-change entry in the FMS/MCDU (such as switching from SFO 28L to 28R while holding short or lining up).
- **WHY:** An incomplete or unexecuted runway-change input in the FMS can wipe all takeoff V-speeds from the PFD upon thrust engagement and trigger the Master Caution; pushing to TOGA without diagnosing the alert leaves the crew accelerating past V1/V2 with blank V-speed bugs and invalid performance cues.
- **PROOF:** NASA ASRS ACN 35011 (A320 SFO Runway 28L to 28R): First Officer did not fully complete the FMS runway-change entry; setting MAN/FLEX triggered a Master Caution "ding" and purged PFD V-speeds, while the Captain assumed only flex dropped out, selected TOGA, and passed ~160 kt before V-speed loss was announced. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-187` — maintenance_ots_work_package_control (`PRIMARY`)
- **DON'T:** DO NOT return a disabled aircraft from an unscheduled Out-of-Service (OTS) maintenance event to service without generating and releasing an OTS Bill of Work (BOW) work-package when no scheduled check covers it.
- **WHEN:** When a revenue aircraft becomes disabled between scheduled checks (such as a hydraulic leak the day after Periodic Service release) and cannot be assigned a trip until repaired.
- **WHY:** Treating an unscheduled disabling defect as an informal repair outside both a scheduled check BOW and an OTS BOW bypasses mandatory maintenance work-package tracking and formal OTS Release controls specified in the carrier Procedures Manual.
- **PROOF:** NASA ASRS ACN 35012 (B767-300 hydraulic leak OTS): Aircraft placed OTS one day after Periodic Service release and returned to service the next morning with no OTS Bill of Work generated, violating Procedures Manual chapters requiring a BOW/OTS work-package and release for disabled aircraft lacking a scheduled check. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-188` — vfr_traffic_pattern_sequencing (`PRIMARY`)
- **DON'T:** NEVER assume the first landing traffic you sight ahead in a mixed left- and right-traffic pattern is the aircraft immediately preceding your sequence number.
- **WHEN:** When flying as #3 (or later) to land on a runway simultaneously fed by opposing left and right VFR traffic patterns where preceding aircraft may extend downwind for spacing.
- **WHY:** An aircraft cleared #2 in the opposite pattern that extends downwind creates a spatial gap behind #1, causing #3 to lock onto #1 visually, misidentify it as #2, and overtake the unseen #2 aircraft from above directly over the runway threshold.
- **PROOF:** NASA ASRS ACN 35013 (Cessna 172 critical ground conflict): #2 C172 in left traffic extended downwind behind a #1 Cherokee in right traffic; #3 Cessna apparently mistook the Cherokee for #2 and overtook the C172 from above 15-20 ft over the runway numbers until Tower ordered a go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-189` — fms_nav_database_cycle_verification (`PRIMARY`)
- **DON'T:** DO NOT depart or accept a "descend via" STAR clearance without verifying the active FMS navigation database effective dates match the current cycle, even if the procedure name matches.
- **WHEN:** During preflight FMS setup and STAR/arrival transitions around navigation database cycle changeover dates when both current and next cycles reside in the FMS.
- **WHY:** An inadvertently selected future database cycle can preserve the exact STAR identifier while relocating key waypoints to completely different coordinates, silently steering the aircraft off the published arrival while preventing in-flight database reversion until landing.
- **PROOF:** NASA ASRS ACN 35014 (STAR lateral deviation): Crew cleared on [STAR 1] displayed the correct STAR name in the FMS yet tracked southeast off course because the next database cycle was active (which moved [waypoint ZZZ1] southeast for [STAR 2]), and the FMS barred switching databases back until on the ground. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-190` — mel_dispatch_physical_verification (`PRIMARY`)
- **DON'T:** NEVER accept verbal maintenance assurances that abnormal hardware states "will clear once airborne" to release an aircraft under an active MEL placard without verifying exact MEL switch and light criteria.
- **WHEN:** During preflight under a MEL-placarded system (such as Forward Equipment Cooling Supply Fan in STBY) when walkaround or flight-deck checks reveal contradictory physical signs.
- **WHY:** Reliance on undocumented mechanic claims ("normal for the placard") masks improper valve configuration and total cooling-airflow loss—evidenced by hot flight-deck temperatures, illuminated VALVE lights, open valves with zero airflow, and heavy pack water drainage—forcing an airborne emergency return.
- **PROOF:** NASA ASRS ACN 35015 (B767-300 FWD EQPT COOLING MEL): Despite a hot cockpit, illuminated VALVE light, open cooling valve with zero airflow, and large pack water drainage, maintenance told the crew this was normal and would resolve airborne; the crew departed and had to declare an emergency and return. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-191` — atc_automated_handoff_verification (`PRIMARY`)
- **DON'T:** NEVER assume an accepted automated radar handoff in an aircraft's data block was taken by the intended downstream sector without verifying the receiving sector's identifier.
- **WHEN:** During high-workload enroute climb, descent, and crossing-traffic vectoring as an aircraft with an interim altitude approaches a complex multi-sector boundary.
- **WHY:** Automated handoff logic can initiate and complete a handoff to an adjacent unintended sector (e.g., WRN instead of DKK); under split attention, mistaking the accepted status for the expected sector leaves the aircraft crossing boundaries uncoordinated and causes an airspace incursion.
- **PROOF:** NASA ASRS ACN 35016 (ZOB Center airspace incursion): Managing crossing DTW/BUF climbs and descents, the controller saw an automated handoff accepted on Air Carrier X at interim FL270, presumed DKK Sector had taken it, and missed that it auto-handed off to WRN Sector, causing an airspace incursion. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-192` — flight_control_fod_recurrence_triage (`PRIMARY`)
- **DON'T:** DO NOT close out or defer repeated flight-control deflection discrepancies after autopilot disconnect without opening and inspecting internal control-run access panels for trapped tools or FOD.
- **WHEN:** Whenever a pilot reports abnormal control-surface deflection upon autopilot disconnect—especially when prior logbook entries document the same unresolved discrepancy.
- **WHY:** Left-behind tools inside control-run panels (such as a flashlight) can physically jam or sever against moving linkages without disabling autopilot servos on the ground check, allowing an uncommanded aileron deflection hazard to persist across multiple revenue flights.
- **PROOF:** NASA ASRS ACN 35017 (B757 aileron FOD jam): Crew experienced an aileron deflection upon autopilot disconnect at 1,500 ft AGL; maintenance duplicated the fault at the gate and extracted a severed flashlight from an access panel after two earlier logbook entries had already reported the same discrepancy. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-193` — vfr_weather_diversion_commitment (`PRIMARY`)
- **DON'T:** NEVER abort an active weather turnaround mid-retreat to climb back over the top of a storm system in VFR hoping to find an opening near your destination.
- **WHEN:** In mountain GA VFR cruise after already encountering MVFR and rime icing (-20C at 14,500 ft) when a single-app preflight (ForeFlight plus webcams) missed in-flight icing.
- **WHY:** Familiarity complacency and the visual illusion of clear airspace "on top" at higher altitude (17,500 ft) entice pilots to reverse a sound escape decision and fly above closing cloud decks, trapping the VFR flight into inadvertent IMC and an airspace incursion.
- **PROOF:** NASA ASRS ACN 35018 (GA VFR-into-IMC mountain flight): After ForeFlight and live webcams missed icing and the pilot encountered MVFR and light rime icing at 14,500 ft (-20C), the pilot initially turned back, then reversed course again at 17,500 ft to go "over the top", resulting in VFR-into-IMC and an airspace incursion. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-194` — visual_approach_obstacle_clearance (`PRIMARY`)
- **DON'T:** NEVER accept an ATC direct-to-FAF vector and descent clearance for a visual approach without cross-checking Safety Alert obstacle pages along the off-airway direct track.
- **WHEN:** When vectored from off-course toward an instrument final approach fix (FAF) for a visual approach near high terrain or tall man-made towers.
- **WHY:** Clearing an aircraft direct to the FAF (e.g., MCDEN at 3,000 ft MSL) from an oblique sector routes it straight over obstacles (such as a 2,049 ft MSL tower SE of MCDEN); maintaining obstacle clearance forces an excessively high approach, while descending early after receiving visual clearance risks an EGPWS warning or obstacle conflict if the crew is task-saturated.
- **PROOF:** NASA ASRS ACN 35019: Air carrier crew vectored from the southeast for BHM Runway 6 visual approach was cleared direct MCDEN at 3,000 ft, routing directly over a 2,049 ft MSL tower; crew caught it via the Safety Alert Page and requested direct CEMPO instead. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-195` — vfr_tfr_airspace_avoidance (`PRIMARY`)
- **DON'T:** NEVER extend a local VFR pattern flight into an unplanned cross-country route relying solely on GPS airspace boundary displays without checking active TFRs along the new path.
- **WHEN:** When improvising a VFR diversion or sightseeing leg in complex terminal airspace where Class B shelves overlie busy general-aviation corridors.
- **WHY:** Pilot attention fixates on avoiding static charted Class B and Class D boundaries on a panel or portable GPS, leaving active temporary VIP TFRs unchecked; when a TFR's vertical ceiling (e.g., 4,100 ft MSL) abuts the base of overlying Class B airspace, the compressed vertical corridor leaves no unbriefed VFR transit margin and causes an airspace violation.
- **PROOF:** NASA ASRS ACN 35020: A PA28 pilot who originally planned pattern touch-and-goes extended to Gila Bend, E63, and back toward FFZ using a Garmin 695 to avoid GYR, GEU, and Class B, inadvertently entering an active VIP TFR up to 4,100 ft MSL between Phoenix and Scottsdale. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-196` — visual_approach_clearance_phraseology (`PRIMARY`)
- **DON'T:** DO NOT engage Heading mode and turn toward the final approach course after reporting the airfield in sight unless ATC explicitly issues an unambiguous visual approach clearance with join terms.
- **WHEN:** During an initial approach descent off a STAR when Approach Control queries airfield sight and the crew anticipates an imminent turn onto final.
- **WHY:** Ambiguous ATC phrasing following a field-in-sight report can cause both pilots to misinterpret a traffic or position call as a visual approach clearance even without an assigned join heading; turning autonomously to intercept final creates a lateral track and altitude deviation that conflicts with ATC's intended southerly intercept vector and 5,000 ft restriction.
- **PROOF:** NASA ASRS ACN 35021: On the EAGUL 6 Arrival into Sky Harbor passing DERVL (~5,300 ft), a B737 crew reported the field in sight, believed they were cleared for the Runway 26 visual, and turned in Heading mode to 230; ATC queried their heading, stated they were not cleared for the visual, and issued a southerly vector at 5,000 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-197` — parallel_runway_hold_short_markings (`PRIMARY`)
- **DON'T:** NEVER assume the first hold-short line encountered after crossing a parallel runway is the trailing clear-of-runway marking without verifying whether a shared mid-field pad has a relocated hold line.
- **WHEN:** When taxiing across one parallel runway into a closely spaced intermediate run-up pad toward a second parallel runway, especially in reduced visibility or at diagram hot spots.
- **WHY:** Airport surface markings can be repositioned—such as moving the second runway's hold-short line into the middle of the run-up pad—before the published airport diagram reflects the change; when hold-short lines sit at equal spacing on opposite sides in low visibility, exiting crews mistake the entry hold-short line for the second runway as the exit line of the runway just crossed, causing a runway incursion.
- **PROOF:** NASA ASRS ACN 35022: At SFF, a crew cleared to Runway 22R via D-B-A crossed Runway 22L intending to hold in the run-up pad, but crossed past the Runway 22R hold-short line that had been moved into the middle of the pad (unmarked on the chart) and had to make an immediate U-turn. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-198` — circling_missed_approach_atc_separation (`PRIMARY`)
- **DON'T:** NEVER issue an IFR clearance over an adjacent VOR assuming a preceding aircraft on a circling VOR approach is diverging straight-in until confirming it has landed or its missed approach track is clear.
- **WHEN:** When holding VFR-to-IFR departure or approach traffic over a VOR while another IFR aircraft executes a circling approach and potential missed approach at a nearby underlying airport.
- **WHY:** An aircraft cleared for a VOR circling approach (e.g., VOR-A to KOKB circling to Runway 24) can appear to descend away from the VOR initially, only to reverse course onto short final for the opposite runway and execute the published missed approach back toward the VOR—placing it head-on or in conflict with newly cleared IFR traffic departing the same VOR.
- **PROOF:** NASA ASRS ACN 35023: SoCal TRACON held Aircraft Y VFR over OCN VOR above Aircraft X on the KOKB VOR-A approach; as ATC cleared Y IFR into CRQ once X descended SE out of 2,500 ft, X circled under 1,800 ft overcast to Runway 24 and flew the published missed approach east-to-west back toward OCN VOR into Y. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-199` — nmac_radio_reporting_phraseology (`PRIMARY`)
- **DON'T:** NEVER report an airborne drone or traffic conflict to ATC using informal descriptions without explicitly stating the words "near miss" on the initial radio transmission if formal ATC NMAC logging is required.
- **WHEN:** Immediately after experiencing a close airborne traffic or UAV conflict during approach or terminal operations when reporting to Tower.
- **WHY:** ATC facility reporting criteria can hinge on explicit keyword triggers in the pilot's initial radio transmission; omitting the literal phrase "near miss" allows Tower to decline filing an official near-miss report even when a drone passes within 100 ft below the nose on final approach, forcing flight crew and dispatch to file separately.
- **PROOF:** NASA ASRS ACN 35025: An Airbus Captain on visual approach to SAN Runway 27 at 1,200 ft MSL passed less than 100 ft above a drone after REEBO and immediately reported it to Tower; the SAN Tower Controller later stated she would not file a near-miss report because the initial radio call did not include the exact phrase "near miss". ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-200` — fms_managed_descent_monitoring (`PRIMARY`)
- **DON'T:** NEVER treat a pre-descent MCDU and ND profile check as a guarantee that FMS managed descent will honor STAR altitude constraints without active vertical monitoring approaching each fix.
- **WHEN:** During an automated FMS managed-mode arrival descent toward a published crossing altitude restriction (e.g., 11,000 ft at KRANN).
- **WHY:** Even when both pilots verify the arrival restriction on the MCDU and ND prior to top-of-descent with autopilot engaged in managed mode, uncommanded or unexplained vertical profile deviations can drive the aircraft below the crossing altitude prior to the fix; failing to monitor altitude continuously delays autopilot disconnect and recovery climb.
- **PROOF:** NASA ASRS ACN 35027: On the KRANN 3 arrival into BOS with AP2 in FMS managed altitude/airspeed, an A319 crew verified the 11,000 ft / 270 KIAS KRANN constraint on ND and MCDU, yet the aircraft descended below 11,000 ft to ~10,300 ft prior to KRANN with no identified procedural or equipment fault. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-201` — ramp_pushback_no_headset_ops (`PRIMARY`)
- **DON'T:** NEVER initiate or assume normal ramp pushback coordination when lightning is near the airport without confirming whether "No Headset" ramp procedures are active and establishing positive stop-signal authority.
- **WHEN:** During gate pushback into an active ramp alley or taxiway environment when local lightning has prompted unannounced ground-crew safety protocols.
- **WHY:** When ground operations switch to "No Headset" procedures due to lightning without advising the flight deck, ramp crews can abruptly push the aircraft into the alley without cockpit or Ground Control clearance; with no headset comms, the Captain cannot halt the tug, while Ground frequency congestion delays warning inbound taxiing aircraft forced to yield.
- **PROOF:** NASA ASRS ACN 35029: A B737 ramp crew abruptly initiated an unauthorized pushback into the alley without communicating with the Captain because ZZZ Ramp had switched to unannounced "No Headset" operations for lightning; frequency congestion prevented warning Ground Control while an inbound aircraft on Taxiway Y had to yield. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-202` — bleed_air_odor_diagnosis (`PRIMARY`)
- **DON'T:** NEVER dismiss a strong cockpit odor detected at takeoff powerup as external exhaust simply because it dissipates during climbout, nor rely on APU bleed as a permanent fix.
- **WHEN:** When an acrid or oil-like cabin or cockpit odor appears during high-thrust takeoff powerup, fades in climb, and the aircraft continues toward cruise and idle descent.
- **WHY:** Internal engine-oil bleed contamination can clear or thin out at sustained climb thrust and airflow and then resurface during low-thrust idle descent (e.g., below 23,000 ft) and spread into the passenger cabin; switching bleed source to the APU may suppress the smell for only a few minutes before contamination returns.
- **PROOF:** NASA ASRS ACN 35030: A B737 crew noted a strong cockpit odor during takeoff powerup that dissipated in climbout, continued flight, and experienced the odor returning during idle descent below 23,000 ft and entering the cabin; starting APU bleed below 17,000 ft helped only for a few minutes, and maintenance later serviced engine oil and washed the engines. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-203` — low_altitude_handoff_radar_radio_gaps (`PRIMARY`)
- **DON'T:** NEVER clear an aircraft direct off-airway into a low-altitude sector with known radar and VHF blind spots, nor assume radar proximity equals airway establishment without verbal confirmation.
- **WHEN:** During inter-facility ATC handoffs below FL140/14,000 ft in fringe-coverage airspace where radio communications are scratchy and radar coverage is limited.
- **WHY:** Issuing direct off-airway clearances when the receiving sector requires airway routing for low-altitude radar coverage forces last-second re-routing in poor radio reception; because degraded VHF audio causes fix misidentification (e.g., mistaking a request for "Bard"/BZA), unverified radar appearance can mask that the aircraft is off-airway right before radar contact drops.
- **PROOF:** NASA ASRS ACN 35031: During a Nellis-to-ZLA16 handoff of a Shorts 330 at 13,000 ft where radar and radio coverage below 140 are poor, Nellis cleared the aircraft direct CLARR instead of requested V135; although the target looked on-airway, verbal check revealed it was not established on V135 and scratchy audio caused fix confusion over "Bard" (BZA). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-204` — uncontrolled_airport_helicopter_conflicts (`PRIMARY`)
- **DON'T:** NEVER treat a silent CTAF frequency and a clear hold-short visual scan as proof that the runway corridor is free of low-level crossing rotorcraft during takeoff roll.
- **WHEN:** When departing a non-towered airport where helicopters operate from ramps or pads across the active runway.
- **WHY:** Helicopters air-taxiing laterally across an airfield at ~50 ft AGL without transmitting on CTAF can remain unseen from the hold-short line and enter the runway centerline right as fixed-wing traffic reaches rotation speed, leaving minimal margin for a high-speed rejected takeoff.
- **PROOF:** NASA ASRS ACN 35032: After repeated CTAF calls and confirming a silent frequency and clear visual check at hold-short of Runway 1, a crew accelerated to rotation speed when a non-communicating R44 helicopter air-taxied across the runway at 50 ft AGL toward east parking, forcing an immediate rejected takeoff. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-205` — hydraulic_leak_synoptic_false_recovery (`PRIMARY`)
- **DON'T:** NEVER stop troubleshooting at a benign Level 1 hydraulic QRH message without checking reservoir synoptics for active depletion, nor trust a post-shutoff quantity jump as system recovery.
- **WHEN:** In cruise when a minor hydraulic annunciation appears whose QRH lists no immediate actions, and pumps are subsequently turned off after observing falling reservoir quantity.
- **WHY:** A Level 1 annunciation can precede any low-quantity warning while a hydraulic leak rapidly drains the reservoir (e.g., 4.5 to 0.1 gal); shutting off the pumps can cause an unpressurized quantity rebound (e.g., jumping to 12.0 gal) that mimics fluid restoration, yet re-engaging pumps for approach still triggers system failure and leaves the aircraft without nose-wheel steering after landing.
- **PROOF:** NASA ASRS ACN 35033: At FL380 after a Level 1 #3 Hydraulic Elev annunciation whose QRH had no steps, a crew checked the Hydraulic Synoptic, saw #3 reservoir drop from 4.5 to 0.1 gal, and shut off #3 pumps—whereupon quantity displayed 12.0 gal within 2 minutes; re-engaging pumps at 5,000 ft triggered Hyd 3 Fail and lost nose-wheel steering after landing, requiring a tow. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-206` — convective_weather_structural_failure (`PRIMARY`)
- **DON'T:** NEVER fly a light piston aircraft into moderate rain and heavy turbulence near thunderstorms while relying on an ARTCC clearance to keep you clear of convective cells.
- **WHEN:** En route operations in light single-engine piston aircraft (e.g., Piper PA-24-180) under ARTCC control near thunderstorm activity.
- **WHY:** Moderate rain and heavy turbulence near thunderstorms can exceed structural airframe limits and trigger sudden inflight structural breakup before the pilot can exit the cell, and an ARTCC clearance provides no physical guarantee against convective encounters.
- **PROOF:** Hensley v. United States, 728 F. Supp. 716 (S.D. Fla. 1989): Piper PA-24-180 (N7554P) suffered fatal inflight structural failure near Pomona, NJ shortly after reporting moderate rain and heavy turbulence while handled by New York ARTCC. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-207` — low_visibility_fog_smoke_approach (`PRIMARY`)
- **DON'T:** NEVER press a low-visibility approach into smoke and ground fog or attempt to salvage a bounced touchdown after receiving repeated FAA controller visibility warnings.
- **WHEN:** Unscheduled or charter transport approaches (e.g., DC-3) into fields actively reported by FAA controllers as obscured by smoke and ground fog.
- **WHY:** Smoke and ground fog strip visual runway and depth cues during flare; attempting to force a landing after ATC fog warnings causes a bounced touchdown that escalates into a catastrophic crash on the runway, killing crew and passengers.
- **PROOF:** In Re Air Crash Disaster at New Orleans (Moisant Field), 544 F.2d 270 (6th Cir. 1976): Unscheduled DC-3 charter warned several times by FAA controllers of smoke and ground fog crashed after bouncing off the runway at Moisant Field, killing all 3 crew and 13 of 24 passengers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-208` — partial_runway_construction_rollout (`PRIMARY`)
- **DON'T:** NEVER touch down on an airport runway whose approach end looks clear without checking closure NOTAMs and full-length surface conditions for far-end construction.
- **WHEN:** Arriving at airports where multi-day construction has torn up only the far half of the primary runway while leaving the threshold end unobstructed.
- **WHY:** Touching down safely on an unobstructed first half does not protect the rollout; at high landing speed the aircraft enters torn-up construction on the far half, collapsing the nose wheel, causing major airframe damage ($214,528), and saddling the pilot with 25% comparative negligence.
- **PROOF:** Brooks v. United States, 695 F.2d 984 (5th Cir. 1983): Pilot landed at Calhoun County Airport (Port Lavaca, TX) four days after far-half construction began; nose wheel collapsed on the torn-up second half ($214,528 damage), with 25% comparative fault assigned to plaintiffs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-209` — runway_closure_notam_liability (`PRIMARY`)
- **DON'T:** DO NOT treat simply logging an airport FBO's runway-closure NOTAM request as fulfilling FAA warning duties while runway surface construction remains active.
- **WHEN:** FAA air traffic and flight-service personnel handling FBO-requested runway-closure NOTAMs during ongoing airport construction.
- **WHY:** Merely receiving and filing a closure NOTAM requested by the airport FBO does not immunize the government if operational warning or NOTAM handling fails; the United States was apportioned 75% of the $214,528 causal negligence for the resulting nose-wheel collapse.
- **PROOF:** Brooks v. United States, 695 F.2d 984 (5th Cir. 1983): Calhoun County Airport FBO requested and filed a runway-closure NOTAM on Jan. 10, 1977, yet the United States was apportioned 75% causal negligence for the Jan. 14 landing accident on torn-up pavement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-210` — ems_medevac_fuel_exhaustion (`PRIMARY`)
- **DON'T:** NEVER launch an urgent EMS helicopter medevac flight over coastal water without verified round-trip and reserve fuel margins regardless of patient-transfer urgency.
- **WHEN:** Emergency medical evacuation (air-carrier) helicopter dispatches crossing open coastal waters such as Casco Bay.
- **WHY:** Under patient-transfer time pressure, insufficient fuel for the coastal leg causes total fuel exhaustion and engine power loss over open water, resulting in an unrecoverable water impact and passenger fatalities.
- **PROOF:** Echo, Inc. v. Hinson, 48 F.3d 8 (1st Cir. 1995): Emergency medical evacuation helicopter dispatched to fly a burn victim from Ellsworth, Maine to Portland ran out of fuel, lost engine power, and crashed into Casco Bay, killing three passengers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-211` — air_carrier_split_entity_revocation (`PRIMARY`)
- **DON'T:** NEVER rely on splitting aircraft ownership and medical staffing into a separate company while consolidating management and chief-pilot roles to shield an air carrier certificate.
- **WHEN:** Commercial air-ambulance operations where a separate entity owns the helicopter and employs medical crew while contracting pilots under one person's air carrier certificate.
- **WHY:** Holding president, director of operations, director of maintenance, and chief pilot roles in one person while splitting aircraft ownership (Airmed) and pilot supply (Echo) fails to shield the air carrier certificate; after a fatal fuel-exhaustion crash, FAA emergency revocation was upheld by the NTSB and First Circuit.
- **PROOF:** Echo, Inc. v. Hinson, 48 F.3d 8 (1st Cir. 1995): Airmed owned the helicopter and medical staff while Echo supplied pilots under its certificate (with one person serving as president, DO, DOM, and chief pilot); after a fatal fuel-exhaustion crash, FAA emergency certificate revocation was upheld by the NTSB and First Circuit. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-212` — dual_control_bfr_pic_attribution (`PRIMARY`)
- **DON'T:** NEVER conduct a Biennial Flight Review in a side-by-side dual-control airplane without contemporaneous proof establishing which pilot is manipulating the controls.
- **WHEN:** Dual-instruction or Biennial Flight Review flights in side-by-side dual-control trainers (e.g., Piper PA-38 Tomahawk) with two certificated pilots aboard.
- **WHY:** Because side-by-side dual flight controls permit either the CFI/owner or the private pilot to fly the airplane, a fatal crash leaves no admissible evidence of who held the controls at impact, defeating negligence claims against the other pilot's estate on summary judgment.
- **PROOF:** Friesen-Hall v. Colle, 270 Kan. 611, 17 P.3d 349 (Kan. 2001): Piper PA-38 Tomahawk crashed during Kimbrough's BFR with CFI/owner Hall; summary judgment for defendant estate was upheld because dual controls prevented proving which occupant was piloting at the time of the crash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-213` — out_of_service_runway_charting (`PRIMARY`)
- **DON'T:** NEVER keep an approach to an out-of-service runway listed in published aeronautical materials where low-altitude final segments pass near guy-wired towers.
- **WHEN:** Aeronautical charting, publication, and FAA approach-plate maintenance for regional airports with closed runways and adjacent tower obstacles.
- **WHY:** Publishing materials that list an approach to a runway that is actually out of service directs arriving aircraft along unguarded low-altitude paths into hazards such as guy wires on microwave communications towers, producing fatal crashes and FTCA negligent-publication claims.
- **PROOF:** Schalliol v. Fare, 206 F. Supp. 2d 689 (E.D. Pa. 2002): Aircraft attempting to land near Somerset, KY collided with a microwave communications tower guy wire and crashed; FTCA claims cited negligent publication of materials listing an approach to an out-of-service runway. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-214` — published_approach_obstacle_verification (`PRIMARY`)
- **DON'T:** NEVER fly a published runway approach without independently verifying the target runway is in service and checking the approach corridor for guy-wired communications towers.
- **WHEN:** Executing a published landing approach into an unfamiliar regional airport surrounded by tall obstacles such as microwave communications towers.
- **WHY:** Relying on a published approach listing when the target runway is actually out of service puts the aircraft on a low-altitude trajectory where thin microwave-tower guy wires intersect the descent path, causing catastrophic impact loss.
- **PROOF:** Schalliol v. Fare, 206 F. Supp. 2d 689 (E.D. Pa. 2002): Airplane landing at an airport near Somerset, KY struck a guy wire on a microwave communications tower and crashed while flying an approach listed in published materials to a runway that was not in service. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-215` — non_english_balloon_landing_briefing (`PRIMARY`)
- **DON'T:** NEVER launch a commercial hot air balloon flight carrying non-English-speaking passengers without ensuring comprehensible landing-brace instructions and controlled descent arrest.
- **WHEN:** Multi-passenger commercial balloon tours carrying international, non-English-speaking passengers toward fence-bounded landing sites.
- **WHY:** When a pilot fails to slow descent and has not delivered pre-launch landing instructions understood by non-English-speaking passengers, passengers cannot brace for basket impact into ground fences, suffering severe limb fractures.
- **PROOF:** Grotheer v. Escape Adventures, Inc. (Cal. Ct. App. 5th Dist. 2017): Non-English-speaking German passenger suffered a fractured leg when a balloon basket carrying 8–9 people crash-landed into a fence after alleged failure to slow descent and give safe pre-launch landing instructions. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-216` — balloon_common_carrier_assumption_of_risk (`PRIMARY`)
- **DON'T:** DO NOT assume a commercial sightseeing hot air balloon operator is legally classified as a common carrier owed a heightened duty of care under California law.
- **WHEN:** Negligence and injury litigation arising from crash landings of recreational sightseeing hot air balloon rides in California.
- **WHY:** California courts hold that a balloon tour operator is not a common carrier subject to a heightened duty of care under Cal. Civ. Code § 2100 and that primary assumption of risk bars ordinary landing-impact claims, eliminating heightened-duty recovery.
- **PROOF:** Grotheer v. Escape Adventures, Inc. (Cal. Ct. App. 5th Dist. 2017): Appellate court held a balloon tour company is not a common carrier under Cal. Civ. Code § 2100 and affirmed summary judgment for defendants based on primary assumption of risk. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-217` — vfr_route_ceiling_verification_duty (`PRIMARY`)
- **DON'T:** NEVER depart or continue a VFR-only flight into deteriorating cloud ceilings or visibility assuming ATC or the government shares responsibility for your VFR route compliance.
- **WHEN:** Cross-country flights conducted by private pilots restricted to Visual Flight Rules (VFR) privileges near marginal ceilings or visibility.
- **WHY:** VFR pilots are legally prohibited from flying in IFR cloud-ceiling and visibility conditions and bear the affirmative legal duty to verify VFR conditions across the entire route or plan VFR detours; entering IMC results in fatal crashes where estates fail to prove government FTCA liability.
- **PROOF:** Pierce v. United States, 679 F.2d 617 (6th Cir. 1982): Following fatal crash of VFR-only private pilot Richard Pierce, Sixth Circuit affirmed judgment for the United States, holding VFR pilots cannot fly in IFR conditions and must ascertain VFR ceilings and visibility along the entire route or detours. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-218` — ifr_approach_fog (`PRIMARY`)
- **DON'T:** DO NOT treat clear, calm en-route VFR skies as assurance of safe visual transition at decision height when dense fog is moving onto the destination airport.
- **WHEN:** Conducting an ATC-cleared IFR instrument approach in a single-engine aircraft after a short flight in clear skies while dense fog moves in from the east.
- **WHY:** Advancing dense coastal fog can abruptly engulf the aircraft at decision height with soupy visibility, causing loss of visual references and a fatal crash into wooded terrain near the runway within seconds.
- **PROOF:** Worthington v. United States, 21 F.3d 399 (11th Cir. 1994), reversing 807 F.Supp. 1545 (S.D.Ga. 1992) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-219` — atc_comparative_negligence (`PRIMARY`)
- **DON'T:** DO NOT assume under Florida tort law in FTCA suits that a pilot's fatal error at decision height supersedes prior ATC negligence as the sole proximate cause.
- **WHEN:** Litigating or assessing government air traffic controller liability under the FTCA (28 U.S.C. §§ 1346(b), 2671-2680) following an IFR decision-height crash in Florida.
- **WHY:** The Eleventh Circuit reversed a bench-trial defense judgment holding the pilot solely liable, ruling that under Florida negligence principles the pilot's intervening actions at decision height did not automatically supersede ATC negligence to absolve the United States.
- **PROOF:** Worthington v. United States, 21 F.3d 399 (11th Cir. 1994), reversing 807 F.Supp. 1545 (S.D.Ga. 1992) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-220` — final_approach_terrain_clearance (`PRIMARY`)
- **DON'T:** NEVER wander off the published instrument approach procedure after receiving final approach clearance near mountainous terrain.
- **WHEN:** Flying a single-engine aircraft cleared for final approach into an airport adjacent to mountain ridges such as Frederick, Maryland near the Blue Ridge Mountains.
- **WHY:** Deviating from the published approach procedure forfeits procedure-protected obstacle clearance and caused a Piper PA-28 to impact the Blue Ridge Mountains at Gambrill State Park.
- **PROOF:** Spring v. United States, 833 F. Supp. 575 (E.D. Va. 1993) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-221` — ftca_multistate_atc_choice_of_law (`PRIMARY`)
- **DON'T:** DO NOT assume the law of the state where an approach control facility is located governs substantive liability or wrongful death damages in a cross-border crash.
- **WHEN:** Handling an FTCA claim where alleged ATC negligence occurred at facilities in one or more jurisdictions (e.g., Dulles Approach in Virginia) and the crash occurred in another state (Maryland).
- **WHY:** Under FTCA lex loci delicti, the crash state's substantive law governs liability and the measure of wrongful-death damages (barring parents from recovering nonpecuniary losses for adult children), whereas lex fori governs only procedural remedies.
- **PROOF:** Spring v. United States, 833 F. Supp. 575 (E.D. Va. 1993) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-222` — faa_chart_tort_choice_of_law (`PRIMARY`)
- **DON'T:** DO NOT assume issue-by-issue depecage will let plaintiffs apply District of Columbia substantive law to an FAA-chart claim when the crash occurred elsewhere.
- **WHEN:** Litigating multi-state aviation wrongful-death claims against the United States over an FAA chart published in Washington, D.C. in a forum whose conflict rules follow Indiana law.
- **WHY:** The Indiana Supreme Court held that Indiana rejects depecage and the Restatement (Second) policy-analysis component, creating a true conflict with D.C. choice-of-law rules and preventing fragmented issue-by-issue application of D.C. law.
- **PROOF:** Simon v. United States, 805 N.E.2d 798 (Ind. 2004) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-223` — aircraft_heavy_maintenance_pylon_rigging (`PRIMARY`)
- **DON'T:** NEVER remove an underwing engine pylon with the jet engine still attached using a forklift to bypass unbolting the engine first.
- **WHEN:** During C-check structural maintenance or pylon bearing servicing on a DC-10 where hundreds of connections link engine to pylon.
- **WHY:** Supporting and maneuvering the combined engine-pylon mass on a forklift saves roughly 200 man-hours but damages the wing flange assembly, initiating a fatigue crack that fractures under takeoff rotation loads two months later.
- **PROOF:** Pilot Debrief (Hoover) analysis of the May 25, 1979 American Airlines Flight 191 DC-10 crash (NTSB investigation), where mechanics used a forklift during a C-check two months earlier to save ~200 man-hours instead of removing the engine from the pylon before removing the pylon from the wing. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-225` — multi_engine_takeoff_loss_of_control (`PRIMARY`)
- **DON'T:** DO NOT blindly hold standard V2 climb pitch after a violent takeoff jolt if asymmetric wing hydraulic loss could retract the leading-edge slats.
- **WHEN:** After takeoff rotation (145 knots) on a multi-engine jet when thrust loss and yaw follow a loud metallic crack and dead flight displays.
- **WHY:** Bled hydraulic pressure allows the damaged wing's slats to retract, raising its stall speed from 124 knots to 159 knots—6 knots above V2 (153 knots)—causing an immediate unrecoverable roll into a 90-degree bank and ground impact.
- **PROOF:** Pilot Debrief (Hoover) breakdown of American Airlines Flight 191, where FO James Dillard pitched to hold V2 (153 knots) per standard engine-out training after No. 1 engine separation severed left-wing hydraulics, stalling the slatless left wing at 325 ft AGL and crashing 31 seconds after liftoff. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-226` — cockpit_instrumentation_stall_warning (`PRIMARY`)
- **DON'T:** NEVER assume the absence of a stick shaker means your wing is safely above stall speed after major structural or electrical-bus damage.
- **WHEN:** Climbing after an airframe or pylon separation event in a cockpit where only one pilot position has a stick shaker installed.
- **WHY:** Severed wing wiring can simultaneously kill the stall warning system and blank the captain's displays while the first officer's side lacks any stick shaker, leaving the flying pilot with zero tactile warning before stall.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191, explaining that severed electrical wiring from the detached pylon disabled the stall warning system and blanked the captain's displays while no stick shaker was installed on the first officer's side. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-228` — multi_engine_takeoff_abort_decision (`PRIMARY`)
- **DON'T:** NEVER abort a takeoff once V1 (139 knots) is called, and DO NOT take the Pilot Monitoring's hand off the throttles prior to V1.
- **WHEN:** During the takeoff acceleration roll on a 10,000-foot runway between setting takeoff thrust and reaching V1 decision speed.
- **WHY:** The Pilot Monitoring guards the throttles specifically to execute any pre-V1 abort instantaneously; once V1 passes, insufficient runway remains to stop safely, requiring the crew to take the jet airborne.
- **PROOF:** Pilot Debrief (Hoover) detailing AA Flight 191's Runway 32R takeoff procedure where Captain Walter Lux (PM) kept his hand on the throttles after takeoff thrust was set until calling V1 at 139 knots and Rotate at 145 knots. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-231` — aircraft_structural_decompression_control (`PRIMARY`)
- **DON'T:** DO NOT treat a survived in-flight cargo-door blowout as acceptable proof that floor-routed flight controls can survive rapid decompression.
- **WHEN:** Evaluating fleet airworthiness after a rear cargo door opens in flight, causing rapid cabin decompression and cable damage.
- **WHY:** Rapid decompression collapses the cabin floor onto control cables and can knock out the tail engine; surviving one close call (AA96) without eliminating the failure mode leaves the fleet exposed to a fatal repeat (THY981).
- **PROOF:** Pilot Debrief (Hoover) citing the 1972 American Airlines Flight 96 DC-10 cargo-door blowout near Detroit (damaged flight control cables and lost No. 2 engine, safely landed) followed two years later by the fatal 1974 Turkish Airlines Flight 981 Paris crash from the same door failure. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-233` — high_altitude_jet_climb_aerodynamics (`PRIMARY`)
- **DON'T:** DO NOT apply large, aggressive pitch inputs during climbout toward maximum operating altitude in a CRJ-200.
- **WHEN:** Climbing an empty, lightly loaded regional jet late at night toward its maximum certified ceiling.
- **WHY:** Large pitch excursions at high altitude bleed airspeed into a thin stall margin, driving the aircraft into a fully developed stall, over 80-degree bank angle, and dual-engine failure with healthy systems.
- **PROOF:** Mentour Pilot breakdown of Pinnacle Airlines Flight 3701 (Bombardier CRJ-200), explaining that several large pitch inputs during climbout drove the aircraft to its maximum altitude in a fully developed stall on an over-80-degree left bank with both engines failed despite healthy aircraft systems. ([source](https://www.youtube.com/watch?v=DCMmCekKO_c))

### `AVIA-235` — jet_thrust_reverser_operations (`PRIMARY`)
- **DON'T:** NEVER initiate a go-around after deploying thrust reversers on landing rollout.
- **WHEN:** During landing rollout on a transport-category jet once reverser levers have been actuated to deploy the thrust reversers.
- **WHY:** Reverser mechanisms take significant time to move from deployed back to idle, stow, and lock before engines can spool up to takeoff thrust, risking runway overrun; lifting off while buckets are still open also cuts hydraulic stow power via the air/ground interlock.
- **PROOF:** Mentour Pilot on Pacific Western Airlines Flight 314 (Boeing 737-200): Boeing's 1977 FCOM warning and industry-wide prohibition after reverser deployment because lifting off leaves reversers stuck open with high overrun risk. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-236` — thrust_reverser_lockout_design (`PRIMARY`)
- **DON'T:** DO NOT rely on a rotating mechanical cam rather than a binary electrical solenoid to lock out forward thrust while reverser doors are open.
- **WHEN:** Designing or operating mechanical forward-thrust interlocks on bucket-style jet thrust reversers.
- **WHY:** Unlike a binary solenoid that strictly blocks forward thrust until doors are closed, a rotating cam creates continuous intermediate positions that progressively release the throttle lockout as doors approach stowage, permitting forward thrust before the buckets are locked shut.
- **PROOF:** Mentour Pilot analysis of the Boeing 737-200 bucket reverser lockout flaw in PWA Flight 314, where a mechanical cam allowed proportional forward thrust as doors approached stowage. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-237` — air_ground_interlock_operations (`PRIMARY`)
- **DON'T:** DO NOT allow the main landing gear to lift off the runway before verifying thrust reverser bucket doors are fully stowed and locked.
- **WHEN:** Transitioning from thrust-reverser deployment back toward flight on aircraft equipped with weight-on-wheels hydraulic cutoffs.
- **WHY:** As soon as main-gear weight-on-wheels switches sense the aircraft is airborne, the air/ground interlock cuts hydraulic power to the reverser door actuators to prevent in-flight deployment—leaving any un-stowed reverser buckets hydraulically trapped open in flight.
- **PROOF:** Mentour Pilot on PWA Flight 314 (737-200): Boeing issued a 1977 FCOM caution that weight-on-wheels switches cut hydraulic door-actuating power upon liftoff, stranding open reversers in flight. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-238` — uncontrolled_airport_ground_separation (`PRIMARY`)
- **DON'T:** NEVER use en-route ATC-estimated Initial Approach Fix arrival times to separate snowplows or ground vehicles from landing aircraft at uncontrolled airports.
- **WHEN:** Coordinating runway snow removal or vehicle clearing between en-route ATC and an airport advisory station during continuous snowfall.
- **WHY:** Without standardized ETA rules or carrier-specific profile knowledge, ATC can overpredict arrival times by 10+ minutes; because those ETAs were never built for vehicle separation, pulling a snowplow 5 minutes before ATC's inflated ETA puts the plow on the runway at touchdown.
- **PROOF:** Mentour Pilot on PWA Flight 314 (1978): Calgary ATC predicted a 13:05 arrival instead of the actual 25-minute 12:55 arrival, causing Cranbrook Air Radio to keep a snowplow on the runway until 13:00. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-244` — pressurized_airframe_control_routing (`PRIMARY`)
- **DON'T:** DO NOT route primary flight-control cables or critical engine controls through fuselage floors vulnerable to rapid decompression from cargo-door failure.
- **WHEN:** Designing pressurized multi-engine airliner cargo-door latches and under-floor control-cable pathways.
- **WHY:** When a lower cargo door blows open in flight, explosive cabin decompression collapses the cabin floor above it, simultaneously severing or jamming primary flight-control cables and disabling adjacent engine systems.
- **PROOF:** Pilot Debrief (Hoover) citing DC-10 precursors to AA 191: American Airlines Flight 96 (1972) and Turkish Airlines Flight 981 (1974), where rear cargo doors blew open, damaging flight-control cables and knocking out engine two. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-245` — rotation_structural_anomaly_triage (`PRIMARY`)
- **DON'T:** DO NOT assume two remaining healthy engines guarantee controlled climb at V2 after a loud metallic crack and airframe jolt at takeoff rotation.
- **WHEN:** Experiencing an unexplained impact sound and violent jolt at takeoff rotation in a multi-engine jet where wing engines sit outside cockpit view.
- **WHY:** Pilots cannot visually verify underwing pylon separation and may lose CVR/electrical clues instantly; relying purely on normal engine-out V2 climb assumptions can mask severe wing configuration or aerodynamic damage that overwhelms full opposite aileron and rudder within 325 feet AGL.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191 (DC-10): left engine and pylon tore off unseen over the wing at rotation while CVR went silent; despite two normal engines at 153-kt V2, the jet rolled 90 degrees left at 325 ft AGL despite full right aileron and rudder. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-246` — engine_out_v2_climb_profile (`PRIMARY`)
- **DON'T:** NEVER lower the nose to accelerate or reconfigure high-lift devices below engine-out acceleration altitude (800 feet AGL) while climbing at V2.
- **WHEN:** Climbing immediately after takeoff following an engine-loss or severe thrust-anomaly event at rotation.
- **WHY:** V2 (e.g., 153 knots) is the minimum engine-out safety climb speed; pitching down prematurely to accelerate or clean up flaps/slats below 800 feet AGL bleeds altitude and aerodynamic stall margin close to the ground.
- **PROOF:** Pilot Debrief (Hoover) on AA Flight 191: First Officer James Dillard pitched to hold the 153-knot V2 engine-out safety speed, intending to climb to at least 800 feet AGL before lowering the nose to accelerate and reconfigure. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-247` — multi_crew_takeoff_v1_protocol (`PRIMARY`)
- **DON'T:** NEVER attempt a rejected takeoff once V1 decision speed is reached, and DO NOT remove Pilot Monitoring throttle guard before V1 is called.
- **WHEN:** Conducting a multi-crew jet takeoff roll on a finite runway (e.g., 10,000 feet) with assigned Pilot Flying and Pilot Monitoring abort duties.
- **WHY:** The Pilot Monitoring must guard throttles until V1 (139 knots) to execute an immediate abort; past V1, runway stopping distance is no longer guaranteed, so aborting risks a catastrophic high-speed overrun even if an anomaly occurs at rotation.
- **PROOF:** Pilot Debrief (Hoover) on AA Flight 191: Captain Walter Lux (PM) kept his hand on the throttles from takeoff thrust setting until calling V1 at 139 knots, after which the crew committed to takeoff and rotated at 145 knots. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-248` — heavy_maintenance_engine_pylon (`PRIMARY`)
- **DON'T:** NEVER remove an aircraft engine and wing pylon together as one unit with a forklift when the manufacturer manual requires detaching the engine first.
- **WHEN:** During a C-check or pylon bearing repair when disconnecting hundreds of engine-to-pylon lines tempts technicians to unbolt only three wing bolts.
- **WHY:** Supporting the combined engine-and-pylon weight on a forklift induces unapproved stresses into the wing flange assembly, creating a hidden crack that propagates over flight cycles until the pylon breaks off on takeoff.
- **PROOF:** Pilot Debrief breakdown of American Airlines Flight 191 (DC-10): mechanics used an unapproved forklift workaround during a C check two months prior to save ~200 man-hours, cracking the wing flange so the left engine and pylon tore off at takeoff. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-251` — flight_control_hydraulic_design (`PRIMARY`)
- **DON'T:** DO NOT design or operate leading-edge wing slats that retract automatically upon hydraulic pressure loss without positive mechanical retention.
- **WHEN:** During takeoff rotation at V2 speed if an engine or pylon separation severs wing hydraulic lines and bleeds pressure out.
- **WHY:** Uncommanded retraction of one wing's slats spikes its stall speed above V2 (from 124 kt to 159 kt versus a 153 kt V2 on the DC-10), stalling that wing while the opposite slatted wing keeps lifting and rolls the aircraft.
- **PROOF:** Pilot Debrief analysis of American Airlines Flight 191 (DC-10): pylon separation severed wing hydraulic lines, bleeding pressure so left slats retracted and raised left-wing stall speed from 124 kt to 159 kt—6 kt above the 153 kt V2. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-252` — cockpit_stall_warning_redundancy (`PRIMARY`)
- **DON'T:** DO NOT omit a stall-warning stick shaker on the first officer's side or route all stall-warning and captain-instrument power through one pylon area.
- **WHEN:** When certifying or flying commercial jets whose takeoff V2 climb profile has no margin if wing damage forces a slat retraction.
- **WHY:** Severed wing wiring simultaneously blanks the captain's instruments and disables the sole stick shaker, leaving pilots pitching to V2 with zero tactile stall warning and no cue to lower the nose before rolling inverted.
- **PROOF:** Pilot Debrief on American Airlines Flight 191: torn wiring from engine/pylon separation killed the captain's displays and stall warning while no stick shaker was installed on the first officer's side, leaving the crew flying 153 kt V2 into a 159 kt stall unwarned. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-254` — flight_control_rigging_verification (`PRIMARY`)
- **DON'T:** NEVER clear an EICAS "Flight Controls No Dispatch" alert after cable replacement using only computer module tests without checking surface movement from the yoke.
- **WHEN:** During post-maintenance power-up and troubleshooting after a C2 check or service bulletin that replaced primary aileron control cables.
- **WHY:** Flight-control computer diagnostics and static physical continuity checks cannot detect reversed roll polarity; only watching aileron deflection against cockpit yoke input catches crossed mechanical rigging.
- **PROOF:** Mentour Pilot on Air Astana Flight 1388 (Embraer 190-100LR maintained at OGMA in Portugal): after aileron cable replacement triggered "Flight Controls No Dispatch", technicians tested flight control modules and physical connections without checking how the ailerons moved when the yoke was moved. ([source](https://www.youtube.com/watch?v=5ywaMkMTwWk))

### `AVIA-258` — engine_out_glide_management (`PRIMARY`)
- **DON'T:** DO NOT intentionally reduce airspeed to near stall during an engine-out emergency instead of pitching for glide toward a reachable landing strip.
- **WHEN:** Immediately following an in-flight engine failure while maneuvering within gliding distance of suitable landing strips or open terrain.
- **WHY:** Slowing near stall causes the propeller to stop turning over rather than windmilling, destroys controllable glide performance toward nearby landing strips, and leaves the aircraft on the edge of an unrecoverable departure.
- **PROOF:** HN Veteran K0balt (pilot) dissecting the engine-out sequence in 'FAA investigating controversial crash video' where the pilot slowed near stall despite nearby strips along the river. ([source](https://news.ycombinator.com/item?id=29729307))

### `AVIA-260` — propeller_windmill_restart (`PRIMARY`)
- **DON'T:** DO NOT pull the mixture back and slow down on a fixed-pitch piston single like a Cessna 150 Aerobat unless you intend to stop the propeller.
- **WHEN:** Troubleshooting an engine issue or practicing simulated engine-out procedures in flight on a Cessna 150 Aerobat or similar light piston aircraft.
- **WHY:** Pulling mixture while bleeding airspeed arrests windmilling completely; once the propeller stops rotating, airflow at normal glide speed cannot restart it and you must dive steeply—sacrificing critical altitude—just to get it spinning again.
- **PROOF:** HN Veteran mannykannot reporting supervised training experience on a Cessna 150 Aerobat in 'FAA investigating controversial crash video'. ([source](https://news.ycombinator.com/item?id=29729307))

### `AVIA-261` — avionics_automation_training (`PRIMARY`)
- **DON'T:** NEVER omit dedicated crew training for an automated flight-control system or bury it in manuals on the assumption that its failure matches generic runaway-stabilizer drills.
- **WHEN:** Certifying or qualifying flight crews on new aircraft variants (such as the 737 MAX 8 with MCAS) whose automation only activates in narrow regimes like manual flight, flaps up, and high angle of attack.
- **WHY:** When a system activates unexpectedly outside crew mental models due to sensor faults, pilots unaware of its existence and trigger conditions cannot diagnose why generic runaway-stabilizer checklists fail to resolve repeated trim inputs, leading to loss of control.
- **PROOF:** HN Veteran janoc analyzing MCAS documentation and runaway-stabilizer training assumptions in 'Ethiopian Max Crash Simulator Scenario Stuns Pilots'. ([source](https://news.ycombinator.com/item?id=19902068))

### `AVIA-262` — fly_by_wire_reversion (`PRIMARY`)
- **DON'T:** DO NOT assume a fly-by-wire airliner gives pilots full manual reversion control authority if the primary flight computers fail.
- **WHEN:** Operating or designing contingency procedures for fly-by-wire commercial aircraft (such as Airbus platforms) experiencing multi-computer or flight-law failures.
- **WHY:** Unlike mechanically linked aircraft, fly-by-wire platforms only provide minimal manual reversion when computers drop offline, making it extremely difficult for pilots to insert themselves directly back into the control loop during severe upsets.
- **PROOF:** HN Veteran janoc on minimal Airbus manual reversion and computer failure recovery in 'Ethiopian Max Crash Simulator Scenario Stuns Pilots'. ([source](https://news.ycombinator.com/item?id=19902068))

### `AVIA-268` — aerodynamic_stall_recovery (`PRIMARY`)
- **DON'T:** NEVER pull back on the yoke or stick to pitch up when the aircraft enters an aerodynamic stall, regardless of instinctive panic.
- **WHEN:** Experiencing a stall warning or aerodynamic stall during approach, icing, or high-stress flight-deck emergencies.
- **WHY:** Pulling up is the natural human intuition in a crisis, and under high stress poorly conditioned pilots revert to that reflex; pitching up increases angle of attack, deepens the stall instead of unloading the wing to regain airspeed, and causes fatal loss-of-control crashes.
- **PROOF:** HN Veteran skookumchuck in 'The Colgan Air disaster was a milestone in aviation safety' explaining stall-induced pull-up reversion at the air-carrier level. ([source](https://news.ycombinator.com/item?id=19144957))

### `AVIA-270` — blind_lubrication_purge_verification (`PRIMARY`)
- **DON'T:** NEVER consider a blind grease-fitting lubrication complete merely because the grease gun clicked onto the nipple and you squeezed the handle.
- **WHEN:** When lubricating recessed tail or flight-control fittings through small access holes where you cannot directly see your hand or the joint.
- **WHY:** Feeling the gun click only tells you what your hand did, not whether new grease displaced old grease inside the bearing; dry spots let load-bearing threads wear down to 90% loss until catastrophic failure, so you must verify clean grease purging from every joint using a mirror and flashlight.
- **PROOF:** Shiftworth account of lead mechanic Bev sending the mechanic back up in sleet with a mirror and flashlight until clean grease visibly pushed out of every tail joint, contrasted with Alaska Flight 261. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-271` — critical_wear_measurement_tooling (`PRIMARY`)
- **DON'T:** DO NOT rely on shop-fabricated measuring fixtures instead of the manufacturer's specified tooling for critical wear limits.
- **WHEN:** When measuring end-play or thread wear on flight-critical assemblies such as a horizontal stabilizer jackscrew nut during a heavy check.
- **WHY:** Non-OEM fixtures yield inconsistent readings across technicians and shifts (reading right on the 0.040-inch limit on one check and safely inside it on a repeat check), allowing fatally degraded hardware to be certified airworthy.
- **PROOF:** Shiftworth breakdown of the September 1997 Oakland heavy check on the Alaska Airlines MD-83 jackscrew nut (0.040-inch wear limit), where investigators found the hangar used a self-made fixture that did not match the OEM's. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-272` — shift_handover_disposition_override (`PRIMARY`)
- **DON'T:** DO NOT cross out another shift's component replacement order based on a lower repeat measurement without resolving the discrepancy and notifying the originating lead.
- **WHEN:** When picking up an open heavy-check write-up on a borderline wear item across a shift change under parts delays or schedule pressure.
- **WHY:** Drawing a line through a replacement card (such as a $60,000 jackscrew assembly) and re-measuring it within limits masks active wear progression and leaves the originating lead believing the part was changed, culminating in in-flight structural failure.
- **PROOF:** Shiftworth account of Oakland lead mechanic John Liotine's September 27, 1997 order to replace the MD-83 jackscrew nut, which a graveyard-shift lead lined out after repeat measurements without informing Liotine. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-275` — night_shift_fatigue_signoff (`PRIMARY`)
- **DON'T:** DO NOT work consecutive double night shifts or sign maintenance cards when fatigue erases your short-term memory of what you just fastened.
- **WHEN:** When taking heavy overtime on overnight hangar or line shifts where sleep averages five hours a day or less.
- **WHY:** Severe sleep deprivation makes mechanics re-read job cards from the top and lose track of whether a panel was fastened today or yesterday, creating acute risk of missed fasteners on the jet and catastrophic accidents off-shift.
- **PROOF:** Shiftworth account of night-shift mechanics averaging ~5 hours of sleep, where Nico held a pen over a panel sign-off asking 'Did I just do that, or was that yesterday?' before a double-shift crash ended his career. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-276` — post_shift_commute_fatigue_safety (`PRIMARY`)
- **DON'T:** DO NOT drive home after an overnight double shift with only a saucer-sized peephole scraped through a frosted windshield while exhausted.
- **WHEN:** When leaving the hangar at dawn in freezing conditions after working straight through an overnight double shift.
- **WHY:** Microsleep can hit within a mile of your driveway while restricted windshield visibility removes peripheral road cues, causing severe off-road crashes and permanent hand injuries that destroy the fine tactile dexterity needed for blind access work.
- **PROOF:** Shiftworth account of mechanic Nico scraping a saucer-sized frost hole after working straight through a Tuesday November double shift, then falling asleep a mile from home and crushing his right hand in a ditch crash. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-277` — fan_cowl_unattended_securing (`PRIMARY`)
- **DON'T:** NEVER leave engine fan cowl doors resting slightly apart on small props instead of securing them fully open on stays or latching them closed.
- **WHEN:** When pausing mid-task on under-wing engine servicing (such as checking IDG oil) to go fetch missing tools or fluids from stores.
- **WHY:** Partially propped fan cowl doors look nearly closed from a distance while all four bottom latches hang unfastened; pre-flight walk-arounds miss the gap, and takeoff airflow rips both doors off, severing fuel lines and sparking an in-flight fire.
- **PROOF:** Overdue Work Order / AAIB investigation of the May 24, 2013 London Heathrow British Airways A319 (G-EUOE) emergency, where unlatched cowls tore off at takeoff and damaged a fuel pipe, causing an engine fire. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-278` — cockpit_placard_and_open_entry_discipline (`PRIMARY`)
- **DON'T:** DO NOT walk away from an incomplete engine servicing task without installing required cockpit warning notices and logging an open defect entry.
- **WHEN:** When interrupting a scheduled line check mid-procedure because specialized servicing equipment (like an IDG oil gun) is missing from your van.
- **WHY:** Relying solely on an unfinished weekly check card without cockpit placards or an explicit open defect entry removes both crew-facing alerts and task tracking, allowing paperwork to be closed prematurely on an unlatched aircraft.
- **PROOF:** Overdue Work Order / AAIB report on the Heathrow A319 emergency: technicians omitted the manual's cockpit warning notices and made no separate open log entry for low IDG oil levels when leaving stand 513. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-279` — aircraft_registration_stand_verification (`PRIMARY`)
- **DON'T:** DO NOT begin or resume maintenance on an aircraft at a parking stand without physically verifying its tail registration against your work order.
- **WHEN:** When returning from a break or equipment run to service one of multiple similar airliners parked on adjacent ramp stands (e.g., A319 and A321 at Terminal 5).
- **WHY:** Familiarity with previously serviced aircraft and overnight fatigue cause crews to stop at the wrong stand, leading them to verify and close up an already-serviced jet while certifying paperwork for the jet still sitting unlatched.
- **PROOF:** Overdue Work Order / AAIB investigation of Heathrow May 2013: two technicians drove past A319 Oscar Echo at stand 513, stopped at A321 X-ray India at stand 517 they had worked earlier, and latched the wrong jet. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-282` — under_cowl_walkaround_blindspot (`PRIMARY`)
- **DON'T:** DO NOT count on a pilot or pushback tug walk-around to catch unfastened under-cowl latches on low-slung jet engines.
- **WHEN:** When evaluating the safety risk of leaving low-clearance under-wing engine fan cowl doors unlatched prior to morning departure.
- **WHY:** Under-wing engine nacelles sit so close to the tarmac that mechanics must lie down to fasten the bottom latches; from standing walk-around height, protruding handles and panel gaps go unnoticed until takeoff aerodynamic loads rip the doors off.
- **PROOF:** Overdue Work Order / AAIB finding on Heathrow A319 (G-EUOE): both the co-pilot and tug driver walked around the jet and missed protruding latch handles and a panel gap visible in training photos. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-283` — crew_room_logbook_signoff (`PRIMARY`)
- **DON'T:** DO NOT sign off completed maintenance task cards in the crew room without confirming the physical technical log on the correct aircraft.
- **WHEN:** When closing out line maintenance or fluid-servicing paperwork after leaving the ramp and returning to the maintenance office.
- **WHY:** Completing paperwork remotely in the crew room severs the physical check between tail registration, unused consumables, and the tech log—allowing mechanics to legally release an unlatched aircraft while thinking they finished it on the ramp.
- **PROOF:** Overdue Work Order / AAIB Heathrow A319 case: A321 X-ray India's tech log had already gone to the office, so the crew returned unused oil and signed off Oscar Echo's weekly check back in the crew room. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-284` — single_point_flight_control_actuation (`PRIMARY`)
- **DON'T:** DO NOT underestimate thread wear on a single-point flight-control actuator like a horizontal stabilizer jackscrew nut under overnight turnaround pressure.
- **WHEN:** When inspecting or servicing primary pitch-trim actuators on commercial aircraft (such as MD-83s) compressed into overnight checks before morning departure.
- **WHY:** On jackscrew-actuated tails, the nut threads are the sole load path controlling pitch attitude; once stripped threads allow the nut to separate from the screw, aerodynamic forces jam or free-float the stabilizer beyond pilot recovery.
- **PROOF:** Mayday: Air Disaster ('Science of Disaster') analysis of Alaska Airlines Flight 261 (Jan 31, 2000), where the MD-83 horizontal stabilizer jackscrew unmated completely from its stripped nut, killing all 88 aboard. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-285` — flight_control_jackscrew_lubrication (`PRIMARY`)
- **DON'T:** NEVER stretch inspection and greasing intervals on non-redundant flight-control jackscrews from 500-700 hours to 2,000-2,500 hours while doubling daily fleet utilization.
- **WHEN:** Setting lubrication and inspection intervals for single-point-of-failure stabilizer jackscrews with no backup mechanism on high-utilization fleets.
- **WHY:** Extending greasing cycles to 2,000-2,500 hours strips away protective lubrication barriers, allowing metal-to-metal contact and catastrophic wear on a non-redundant control component with no mechanical backup.
- **PROOF:** Mayday: Science of Disaster ("The Consequences Of Overlooking Aviation Maintenance And Repair") postmortem on Alaska Airlines MD-80/MD-83 jackscrew failures, where six of 34 MD-80s failed inspection after intervals were stretched from 500-700 hours to 2,500 hours. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-288` — airframe_structural_splice_repair (`PRIMARY`)
- **DON'T:** NEVER splice a cracked rear pressure bulkhead using a single row of rivets when the structural repair requires two rows of rivets.
- **WHEN:** Performing unscheduled sheet-metal splice repairs on a pressurized cabin bulkhead after a runway tail-strike incident.
- **WHY:** Cabin pressurization repeatedly loads the bulkhead against the unpressurized tail section; a single rivet row concentrates cyclic stress, fatiguing and rupturing the splice so cabin air blasts into the hollow tail fin, tears it off, and severs all four hydraulic lines.
- **PROOF:** Mayday: Science of Disaster investigation of Japan Airlines Flight 123 (Boeing 747), where a tail-strike bulkhead repair performed seven years earlier used one row of rivets instead of two. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-289` — pressurization_cycle_fatigue_tracking (`PRIMARY`)
- **DON'T:** NEVER estimate the fatigue life of a structural fuselage repair by calendar years alone on aircraft flying short-haul domestic routes.
- **WHEN:** Evaluating structural repair durability or inspection frequency on widebody jets operated on high-frequency domestic legs rather than long-haul routes.
- **WHY:** Short domestic hops rack up multiple takeoffs, landings, and cabin pressurization cycles per day, pushing marginal structural repairs past their cycle fatigue limit years earlier than long-range fleet averages suggest.
- **PROOF:** Mayday: Science of Disaster postmortem on JAL Flight 123, noting the repaired 747 accumulated over 12,000 pressurization cycles in 7 years of short domestic flights, exceeding the splice's ~10,000-cycle limit. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-290` — ndt_structural_bulkhead_inspection (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on visual inspection—even after stripping cabin wall insulation—to rule out fatigue inside a repaired pressure bulkhead seam.
- **WHEN:** Conducting heavy-check inspections of previously spliced pressure bulkheads and overlapping structural seams.
- **WHY:** A missing inner rivet row and subsurface metal fatigue cracks hidden between spliced bulkhead layers produce no obvious external cue during visual checks until explosive structural failure occurs.
- **PROOF:** Mayday: Science of Disaster analysis of JAL Flight 123, explaining how detailed visual inspections during seven years of heavy maintenance checks with insulation removed failed to spot the missing rivet row and growing bulkhead fatigue. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-291` — turbine_borescope_inspection (`PRIMARY`)
- **DON'T:** NEVER clear a turbine engine on external checks alone without borescoping internal rotor blades for missing material, hot-spot burn-through, and radial or axial cracks.
- **WHEN:** Performing scheduled or unscheduled internal gas-path inspections on commercial turbofan engines in the hangar.
- **WHY:** Thermal hot-spot wear, chipped blade material, and radial or axial fatigue cracks develop deep inside the rotor stages invisible from outside, and any missed blade crack can cause catastrophic in-flight failure.
- **PROOF:** Mayday: Science of Disaster hangar walkthrough with Southwest Airlines maintenance inspectors using flexible borescope cameras on jet engine rotor blades. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-292` — propeller_blade_fatigue_triage (`PRIMARY`)
- **DON'T:** DO NOT overlook concentric beach marks radiating from a flat fracture origin or dismiss prior identical propeller failures in the fleet as isolated events.
- **WHEN:** Inspecting turboprop propeller assemblies or investigating blade failures when the same blade model has already fractured on earlier flights.
- **WHY:** A flat fracture face with concentric beach marks signals progressive fatigue cracking rather than sudden overload; treating earlier fleet fractures as one-offs allows identical fatigue cracks to sever a blade in flight and cripple aircraft control.
- **PROOF:** Mayday: Science of Disaster interview with NTSB propeller maintenance group lead Jim Hookey on Atlantic Southeast Airlines Flight 529 (Embraer Brasilia), where an identical propeller blade had failed 17 months earlier in Canada and Brazil. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-293` — aircraft_fastener_parts_verification (`PRIMARY`)
- **DON'T:** NEVER pick replacement airframe fasteners by matching the old bolts removed from the aircraft instead of verifying the official parts catalog.
- **WHEN:** Sourcing replacement bolts after removing damaged hardware during an unscheduled or overnight structural installation.
- **WHY:** Previously installed hardware may already be out of spec (the old 7D windshield bolts were 0.1 inch short yet held for four years), so matching the removed sample propagates prior errors or leads to substituting an even weaker fastener when stock runs low.
- **PROOF:** Small Mistakes, Big Disasters ("84 Wrong Bolts Sucked a Pilot Out of His Plane") postmortem of British Airways Flight 5390 (BAC One-Eleven), where the maintenance manager matched removed 7D bolts that were already 0.1 inch too short. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-294` — fastener_bin_identification (`PRIMARY`)
- **DON'T:** NEVER select structural bolts by eye in dim lighting or from faded storage bin labels without wearing required reading glasses and checking exact part codes.
- **WHEN:** Pulling small-tolerance structural hardware from unstaffed parts stores or poorly lit bins with worn labels.
- **WHY:** Critical structural bolts can differ by just 0.026 inches in diameter (less than a credit card's thickness), making visual side-by-side comparison without corrective lenses and legible labels virtually guaranteed to mispick undersized hardware.
- **PROOF:** Small Mistakes, Big Disasters account of the BA 5390 BAC One-Eleven windshield replacement, where the manager went to an unstaffed cross-airport parts store with dim light, faded labels, and no reading glasses, grabbing 84 8C bolts instead of 8D or 7D. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-295` — fastener_torque_and_thread_fit (`PRIMARY`)
- **DON'T:** NEVER assume a bolt is the right diameter just because it threads smoothly into the nut and causes your torque-limiting screwdriver to slip or click.
- **WHEN:** Driving countersunk windshield or structural fasteners with a torque-limiting driver when an undersized diameter shares the target thread pitch.
- **WHY:** Matching thread pitch lets an undersized bolt engage and then slip inside the nut before reaching design clamping load, mimicking the feel of a calibrated driver slipping at target torque and leaving the panel unable to resist flight loads.
- **PROOF:** Small Mistakes, Big Disasters technical breakdown of BA 5390, showing 8C bolts shared the same thread spacing as 8D bolts, allowing them to screw in and slip inside the nut while feeling identical to the screwdriver's torque clutch. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-298` — required_inspection_items_pressurization (`PRIMARY`)
- **DON'T:** NEVER allow one mechanic to self-inspect and release an externally bolted, non-plug pressurized windshield without a second-person check or ground pressure test.
- **WHEN:** Replacing outward-mounted cockpit windshields or pressure-vessel panels where cabin differential pressure pushes directly against the fasteners.
- **WHY:** Unlike inward-seating plug windows tightened by cabin pressure, outward-mounted panels load every bolt in tension as altitude increases; without independent verification or ground pressure testing, installation defects blow the window out on first climb.
- **PROOF:** Small Mistakes, Big Disasters postmortem of BA 5390, noting the 60-lb BAC One-Eleven windshield was bolted from the outside rather than seated like a plug, had no duplicate inspection requirement, and received no ground pressure test before blowing out at 17,300 ft under >5,000 lbs of force. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-300` — helicopter_ground_resonance_recovery (`PRIMARY`)
- **DON'T:** DO NOT stay on the ground or hesitate to pick up into a hover if ground resonance starts while sufficient rotor RPM is available.
- **WHEN:** During startup, liftoff, touchdown, or immediately after setting a three-or-more-bladed articulated-rotor helicopter down when unusual rocking and vibration begins and hover RPM is available.
- **WHY:** On the ground, rotor vibrations bounce through the airframe and landing gear at matching natural frequencies, amplifying in a positive-feedback ping-pong loop that destroys the airframe in seconds; breaking ground contact removes the landing gear bounce path and immediately stops the resonance.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance, citing the 2012 Para, Brazil Eurocopter AS350 medevac helicopter destruction and recovery procedure. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-301` — helicopter_ground_resonance_recovery (`PRIMARY`)
- **DON'T:** DO NOT attempt to pick up off the ground if ground resonance begins when rotor RPM is too low to sustain a hover; instead shut off the engine and apply the rotor brake immediately.
- **WHEN:** During engine startup or shutdown on a helicopter with three or more articulated blades when ground resonance develops below hover-capable rotor RPM.
- **WHY:** Without sufficient rotor RPM the aircraft cannot break ground contact to interrupt the coupled rotor-to-landing-gear oscillation loop, leaving the fuselage rocking violently on the ground until the rotor and airframe shake apart; only cutting engine power and braking the rotor arrests the energy buildup.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance recovery when insufficient RPM is available to hover. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-302` — helicopter_ground_resonance_prevention (`PRIMARY`)
- **DON'T:** DO NOT apply abrupt or uneven cyclic or collective inputs while on the ground, or perform hard or bumpy running landings in an articulated-rotor helicopter.
- **WHEN:** During ground operations, running landings on rough terrain, or touchdowns in a helicopter with three or more blades and lead-lag drag hinges.
- **WHY:** An abrupt control input or landing impact bump displaces the articulated blades unevenly around their lead-lag hinges, shifting the rotor center of gravity off the rotational axis so unbalanced centrifugal forces feed directly into the landing gear and ignite ground resonance.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance triggers (unintended rotor inputs, hard landings, and running landings on bumpy terrain). ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-303` — helicopter_rotor_and_gear_airworthiness (`PRIMARY`)
- **DON'T:** DO NOT operate a three-or-more-bladed articulated helicopter with defective lead-lag dampers, poorly serviced landing-gear shock absorbers, uneven tire pressures, or uncorrected blade ice, moisture, or track-and-balance anomalies.
- **WHEN:** During preflight inspection and maintenance release before ground runs or landings, especially in frost, snow, moisture, or gusty conditions.
- **WHY:** Faulty drag dampers let blades space unevenly off symmetry while uneven mass from frost, moisture, or debris throws the rotor out of track and balance; combined with degraded gear damping or uneven tire pressure, the landing gear and rotor couple at the same frequency and escalate into destructive ground resonance.
- **PROOF:** Fly High with Caro The Pilot breakdown of rotor drag-hinge dampers, 120-degree blade spacing, track-and-balance ice/moisture asymmetry, shock absorber maintenance, and tire pressure factors in ground resonance. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-305` — helicopter_vortex_ring_state_recovery (`PRIMARY`)
- **DON'T:** DO NOT raise the collective to stop an unexpected descent when the helicopter starts shuddering abnormally, controls go sloppy, and uncommanded yawing begins at low airspeed.
- **WHEN:** During a slow approach or out-of-ground-effect hover below effective translational lift (under ~30 knots in a Robinson) with a sink rate above 300 ft/min and over 20% power.
- **WHY:** Because blade roots sit at the highest angle of incidence due to washout twist, upward airflow through the inner rotor disc during Vortex Ring State stalls the blade root; pulling up collective increases pitch and angle of attack further, deepening the root stall and accelerating the fall.
- **PROOF:** Fly High with Caro The Pilot on Vortex Ring State, detailing the steep tree-lined garden approach scenario and rotor blade root washout stall physics. ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-306` — helicopter_approach_profile_management (`PRIMARY`)
- **DON'T:** DO NOT decelerate below effective translational lift (around 30 knots in a Robinson) while maintaining a descent rate greater than 300 feet per minute with more than 20% power applied.
- **WHEN:** Flying steep approaches over obstacles like trees, tailwind approaches, or descending under power toward a confined landing zone.
- **WHY:** Entering the simultaneous regime of airspeed below effective translational lift, sink rate exceeding 300 ft/min, and power above 20% traps the helicopter inside its own downwash, forming a self-reinforcing turbulent vortex ring around the rotor that destroys lift and causes uncontrollable yaw and rapid descent.
- **PROOF:** Fly High with Caro The Pilot Golden Rule for avoiding Vortex Ring State (reduce descent rate below 300 ft/min before reducing airspeed below 30 knots) and 3-condition threshold. ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-308` — helicopter_vuichard_recovery_technique (`PRIMARY`)
- **DON'T:** DO NOT apply a fixed Robinson-style right-cyclic and left-pedal Vuichard recovery input blindly across different helicopter models without accounting for main-rotor rotation direction.
- **WHEN:** Executing a lateral Vuichard VRS escape maneuver across helicopters with opposite main-rotor rotation and power-pedal polarity (e.g., Robinson vs. Lama).
- **WHY:** The Vuichard technique uses tail-rotor thrust combined with matching cyclic to slide sideways out of the vortex ring; because a Lama's power pedal is opposite to a Robinson's, applying the wrong pedal and cyclic direction fights tail-rotor thrust instead of accelerating laterally into clean air.
- **PROOF:** Fly High with Caro The Pilot demonstrating the Vuichard Recovery Aviation Safety Foundation technique (up collective + left pedal + right cyclic in a Robinson vs. exiting left in a Lama). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-309` — helicopter_vortex_ring_state_recovery (`PRIMARY`)
- **DON'T:** DO NOT pull up on the collective immediately after lowering it and pitching forward during a standard VRS recovery before forward airspeed builds and shuddering clears.
- **WHEN:** Recovering from Vortex Ring State using the standard lower-collective and forward-cyclic dive maneuver when sufficient altitude exists.
- **WHY:** Raising collective before forward cyclic accelerates the rotor disc out of the turbulent downwash ring re-stalls the inner blades and traps the helicopter back inside the vortex, whereas holding the forward attitude briefly lets airspeed build and clears the disc into clean airflow before climbing out.
- **PROOF:** Fly High with Caro The Pilot citing the helicoptertrainingvideos.com 6,000 ft VRS training demo ("lower collective, hold that attitude for a second, wait for it, airspeed's building, keep the trim, right pedal, now up collective"). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-310` — helicopter_dynamic_rollover_mechanics (`PRIMARY`)
- **DON'T:** DO NOT rely on lowering the collective or applying counter-cyclic to save a helicopter once the center of gravity has crossed over the hooked skid's pivot point.
- **WHEN:** During a takeoff or slope/snag liftoff where one skid is caught on the ground and roll angle progresses past the critical balance point into static rollover.
- **WHY:** While counter-cyclic and lowering collective arrest dynamic rollover before the center of mass crosses the fulcrum, once the center of gravity passes over the pivot point gravity itself pulls the airframe over so neither dropping collective nor full opposite cyclic can flatten the helicopter back onto its skids.
- **PROOF:** Pilot Yellow explaining the boundary between dynamic rollover (recoverable with counter-cyclic and lower collective) and static rollover (CG past pivot point). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-311` — helicopter_takeoff_and_hover_check (`PRIMARY`)
- **DON'T:** DO NOT yank into a maximum-power takeoff or push forward cyclic immediately after lifting into a low hover without first rising slowly to a ~3-foot hover and confirming both skids are completely free.
- **WHEN:** Taking off from logs, brush, snow, ice, mud, wet freezing concrete, or unimproved pads after setting down or unloading passengers.
- **WHY:** A flexible branch, log snag, mud suction, or frozen surface can hook over or hold one skid and flex upward invisibly during a low hover; applying max power and forward cyclic while tethered pivots the helicopter violently around the hooked skid toward the ground.
- **PROOF:** Pilot Yellow lakeside log-landing story at 150-200 flight hours where a long flexible branch hooked over his skid flexed into the hover and pitched him nose-down/left on max-power takeoff until the branch broke. ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-313` — helicopter_dynamic_rollover_recovery (`PRIMARY`)
- **DON'T:** DO NOT continue pulling collective or hesitate to lower it if you feel or see one skid rising while the opposite skid remains anchored to the ground.
- **WHEN:** At the moment of liftoff when asymmetric skid release or uncommanded rolling begins around a grounded skid.
- **WHY:** Continuing to add collective increases the rolling moment around the pinned skid pivot, rapidly driving the center of mass toward and past the critical rollover angle in a fraction of a second instead of letting the aircraft settle squarely back down.
- **PROOF:** Pilot Yellow in-cockpit demonstration deliberately holding the right skid down while lifting the left skid to show how continuing to pull collective rotates the helicopter around the pinned skid. ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-001` — aircraft_fuel_systems (`ENCYC`)
- **DON'T:** DO NOT feed an engine from an empty fuel tank while usable fuel remains in another tank, and DO NOT equate fuel-system power loss solely with empty tanks.
- **WHEN:** In-flight engine power loss or stoppage in multi-tank internal-combustion aircraft with fuel still aboard.
- **WHY:** Selecting an empty tank—or encountering line blockage, vapor lock, water contamination, or fuel-pump malfunction—prevents fuel delivery to the engine (fuel starvation), causing engine stoppage identical to total fuel exhaustion despite usable fuel remaining.
- **PROOF:** Fuel starvation from tank mismanagement, blockage, vapor lock, or pump failure ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-002` — aircraft_fuel_systems (`ENCYC`)
- **DON'T:** NEVER perform hard maneuvers, steep climbs, or uncoordinated flight when tank fuel levels are low.
- **WHEN:** Low-fuel flight regimes in aircraft susceptible to unporting or restricted by steep-climb low-fuel operating limitations.
- **WHY:** Inertial and lateral accelerations from steep climbs, hard maneuvers, or uncoordinated flight slosh shallow remaining fuel away from the tank pickup line (unporting), interrupting fuel flow and stopping the engine mid-maneuver.
- **PROOF:** Low-fuel tank unporting starvation ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-003` — aircraft_fuel_systems (`ENCYC`)
- **DON'T:** NEVER fly with wing- or fuselage-mounted fuel tank filler caps omitted or improperly refitted.
- **WHEN:** Flight in aircraft equipped with fuel tank filler caps located on upper wing or external fuselage surfaces.
- **WHY:** Airflow over the wing or fuselage drops external static air pressure below internal tank pressure, actively sucking fuel out of an unsealed filler opening during flight until fuel exhaustion occurs.
- **PROOF:** In-flight aerodynamic low-pressure fuel siphon exhaustion ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-004` — aircraft_fuel_systems (`ENCYC`)
- **DON'T:** DO NOT wash an aircraft or park it outdoors in wet weather with defective fuel filler cap seals without draining and inspecting fuel afterward.
- **WHEN:** Aircraft with wing or fuselage filler caps exposed to rain or washing when cap seals are worn or unmaintained.
- **WHY:** A defective cap seal admits water into the fuel tank during washing or wet outdoor parking, contaminating the fuel supply and causing in-flight fuel starvation and engine stoppage.
- **PROOF:** Water ingress fuel starvation via degraded filler cap seals ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-005` — aircraft_structures_tailstrike (`ENCYC`)
- **DON'T:** NEVER return an aircraft to service after an apparently minor tailstrike without thorough structural inspection and repair.
- **WHEN:** Post-incident inspection and dispatch following any takeoff, landing, or ground-proximity tailstrike, regardless of superficial appearance.
- **WHY:** Even a minor tailstrike can weaken load-bearing empennage or aft-fuselage structure without immediate loss of control, allowing latent damage to progress into a catastrophic structural failure later in operating life.
- **PROOF:** Latent structural weakening following minor tailstrike incident ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-007` — airframe_and_engine_icing (`ENCYC`)
- **DON'T:** DO NOT fly an aircraft lacking Flight Into Known Icing (FIKI) certification into areas where icing conditions are certain or likely.
- **WHEN:** General aviation or non-FIKI-certified flights when pilot reports, observations, or forecasts indicate certain or likely icing conditions.
- **WHY:** Without certified ice protection systems, water ice accretes unchecked on external aerodynamic surfaces or engine intakes/carburetors, degrading lift/control or engine power and causing fatal accidents.
- **PROOF:** Non-FIKI ice accretion on unprotected airframes and engines ([source](https://en.wikipedia.org/wiki/Icing_%28aeronautics%29))

### `AVIA-008` — airframe_and_engine_icing (`ENCYC`)
- **DON'T:** DO NOT assume clean external airframe surfaces guarantee the absence of carburetor or air-inlet icing.
- **WHEN:** Flight in potential icing regimes where wings, windshield, and external airframe surfaces remain free of visible ice.
- **WHY:** Airframe icing and engine icing (carburetor or air-inlet icing) do not necessarily occur together, allowing internal induction ice to accumulate and choke engine operation with zero external visual warning.
- **PROOF:** Decoupled airframe icing and engine/carburetor/inlet icing ([source](https://en.wikipedia.org/wiki/Icing_%28aeronautics%29))

### `AVIA-010` — airport_surface_ops (`ENCYC`)
- **DON'T:** NEVER position vehicles or personnel inside an active airport runway or its protected area during arrival or departure operations.
- **WHEN:** Active airport runway and protected area while aircraft are arriving or departing, including ILS approaches
- **WHY:** Unauthorized vehicles or personnel on the runway or protected zone create an immediate surface collision hazard and can interfere with Instrument Landing System (ILS) guidance signals.
- **PROOF:** Active runway incursion collision hazard and ILS signal interference ([source](https://en.wikipedia.org/wiki/Runway_incursion))

### `AVIA-011` — atmospheric_performance (`ENCYC`)
- **DON'T:** DO NOT treat field elevation or pressure altitude as equivalent to aircraft lift and engine power capability in hot, low-pressure, or humid weather.
- **WHEN:** Operations in high ambient temperature, low atmospheric pressure, or high humidity where density altitude rises significantly above true altitude
- **WHY:** Lower air density simultaneously reduces lift generated by the airfoils and cuts engine power output due to reduced air density and altered atmospheric composition.
- **PROOF:** High density altitude aerodynamic lift and engine power degradation ([source](https://en.wikipedia.org/wiki/Density_altitude))

### `AVIA-013` — cabin_toxicology_co (`ENCYC`)
- **DON'T:** DO NOT rely on odor, taste, visual cues, or floor-level pooling to detect carbon monoxide from fuel-burning heaters or blocked flues.
- **WHEN:** Occupied enclosed spaces or cabins using fuel-burning heating systems (wood, kerosene, oil, natural gas, propane) or experiencing partial combustion / blocked flues.
- **WHY:** Carbon monoxide is colorless, odorless, flavorless, and slightly less dense than air, so lethal concentrations from malfunctioning heaters or blocked flues mix invisibly throughout breathable cabin air without sensory warning.
- **PROOF:** Carbon monoxide sensory invisibility and acute air poisoning ([source](https://en.wikipedia.org/wiki/Carbon_monoxide))

### `AVIA-014` — carburetor_icing (`ENCYC`)
- **DON'T:** DO NOT assume float-type carburetors are immune to icing in hot ambient air up to 38 °C (100 °F).
- **WHEN:** Piston aircraft with float-type carburetors operating at outside air temperatures up to 38 °C (100 °F), particularly below 21 °C (70 °F) with relative humidity > 80%
- **WHY:** Fuel vaporization and the venturi pressure drop cool intake air by up to 39 K (39 °C / 70 °F), dropping 38 °C air to −1 °C (30 °F) and freezing water vapor onto the throttle valve and internal carburetor surfaces.
- **PROOF:** Venturi-effect carburetor throat freezing at up to 38 °C OAT ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-015` — carburetor_icing (`ENCYC`)
- **DON'T:** DO NOT reduce engine power to partial throttle during descent in humid air without applying carburetor heat.
- **WHEN:** Partial-power descent in piston light aircraft with float-type carburetors when OAT < 21 °C (70 °F) and relative humidity > 80%
- **WHY:** A partly closed butterfly throttle valve intensifies venturi cooling, accelerating throat ice accretion that initially strengthens the venturi drop further, then blocks airflow and jams mechanical throttle linkages.
- **PROOF:** Partial-power descent carburetor icing and butterfly throttle valve jamming ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-016` — carburetor_icing (`ENCYC`)
- **DON'T:** DO NOT ignore an uncommanded rich-running piston engine symptom during humid flight without applying carburetor heat or leaning mixture.
- **WHEN:** Carbureted piston aircraft operating in moist air (> 80% relative humidity) without carburetor heat or manual air–fuel ratio adjustment
- **WHY:** Ice narrowing the carburetor throat chokes intake airflow while fuel delivery persists, driving the air–fuel ratio progressively richer until it falls outside the operable combustion range.
- **PROOF:** Carburetor throat airflow blockage causing over-rich combustion failure ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-017` — convective_downbursts (`ENCYC`)
- **DON'T:** DO NOT treat the absence of rain beneath convective clouds or behind decaying squall lines as proof against severe downburst wind shear.
- **WHEN:** Takeoff or approach beneath cumulus congestus/cumulonimbus with minimal rainfall, or on the backside of old outflow boundaries and squall lines.
- **WHY:** Dry downbursts and heat bursts form without heavy precipitation; descending currents undergo compressional heating without rain-cooled air and strike the ground to burst radially outward in straight-line gusts, generating lethal vertical wind shear.
- **PROOF:** Dry downburst and compressional heat burst phenomenon ([source](https://en.wikipedia.org/wiki/Downburst))

### `AVIA-018` — convective_downbursts (`ENCYC`)
- **DON'T:** DO NOT take off or land through an active convective downburst or airport wind-shear alert zone.
- **WHEN:** Takeoff and landing phases beneath deep, moist convection (cumulus congestus or cumulonimbus) where airspeed performance windows are narrowest.
- **WHY:** A downburst produces a transient (seconds-to-minutes) downward and radially outward straight-line wind system from a point source aloft, creating rapid vertical wind shear that overwhelms aircraft operating near minimum airspeed margins.
- **PROOF:** Convective downburst vertical wind shear in narrow takeoff/landing airspeed envelopes ([source](https://en.wikipedia.org/wiki/Downburst))

### `AVIA-020` — flight_dynamics (`ENCYC`)
- **DON'T:** DO NOT operate swept-wing or high-wing transport aircraft at low airspeed and high altitude with the yaw damper inoperative or disengaged.
- **WHEN:** Swept-wing, dihedral, or high-wing aircraft operating as airspeed decreases and altitude increases
- **WHY:** High wing placement above the center of gravity, wing sweep, and dihedral amplify roll-restoring force while Dutch roll damping degrades at lower airspeed and higher altitude, sustaining out-of-phase yaw-roll coupling without a yaw damper.
- **PROOF:** High-altitude low-airspeed Dutch roll yaw-roll oscillation instability ([source](https://en.wikipedia.org/wiki/Dutch_roll))

### `AVIA-022` — high_altitude_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT execute turning maneuvers or fly unstabilized through clear air turbulence near the high-altitude aerodynamic ceiling.
- **WHEN:** High-altitude steady flight at the aerodynamic ceiling (coffin corner / Q corner), where high-speed Mach buffet and low-speed stall buffet boundaries converge
- **WHY:** The allowable speed corridor between Mach buffet and stall buffet narrows so severely that turning load factors or clear air turbulence gusts push the aircraft beyond either aerodynamic limit, inducing loss of control.
- **PROOF:** Coffin corner (Q corner) dual Mach-buffet and stall-buffet loss of control ([source](https://en.wikipedia.org/wiki/Coffin_corner_%28aerodynamics%29))

### `AVIA-023` — high_altitude_physiology (`ENCYC`)
- **DON'T:** DO NOT continue ascending or remain at high altitude without supplemental oxygen once generalized hypoxia or altitude sickness develops.
- **WHEN:** Ascent to high altitude breathing ambient hypoxic air without pressurization or supplemental oxygen.
- **WHY:** Inadequate inspired oxygen causes generalized tissue hypoxia and altitude sickness that can progress to potentially fatal high-altitude pulmonary edema (HAPE) and high-altitude cerebral edema (HACE).
- **PROOF:** High-altitude pulmonary edema (HAPE) and high-altitude cerebral edema (HACE) ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-024` — high_altitude_physiology (`ENCYC`)
- **DON'T:** DO NOT breathe from a closed-circuit rebreather or mixed-gas loop without verifying delivered oxygen concentration.
- **WHEN:** Use of closed-circuit rebreather systems or artificial gas mixtures regulating oxygen fraction.
- **WHY:** A malfunctioning oxygen-control system supplies a gas mixture with insufficient oxygen content, inducing acute generalized hypoxia even in healthy individuals with normal lungs and circulation.
- **PROOF:** Closed-circuit rebreather hypoxic breathing-gas failure ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-026` — pitot_static_instruments (`ENCYC`)
- **DON'T:** DO NOT treat an erroneous airspeed, Mach, or altitude indication as an isolated single-instrument fault when pitot-static pressure is suspect.
- **WHEN:** Any flight regime exhibiting erratic or implausible airspeed, Mach number, altitude, or altitude-trend readings.
- **WHY:** The pitot tube and static port simultaneously supply pressure data to airspeed/altimeter indicators, air data computers, flight data recorders, altitude encoders, cabin pressurization controllers, and airspeed switches, causing correlated multi-system failure.
- **PROOF:** Pitot-static shared pressure bus multi-system corruption ([source](https://en.wikipedia.org/wiki/Pitot%E2%80%93static_system))

### `AVIA-027` — runway_hydroplaning (`ENCYC`)
- **DON'T:** DO NOT expect steering or braking control authority once standing runway water separates all tires from the pavement.
- **WHEN:** High-speed takeoff or landing rolls on flooded runways where a layer of water builds beneath the tires.
- **WHY:** Water trapped between tire treads and pavement eliminates tire-surface traction, preventing control inputs from steering or decelerating; when all wheels aquaplane simultaneously, the aircraft slides as an uncontrolled sled.
- **PROOF:** Simultaneous all-wheel aquaplaning (uncontrolled sled state) ([source](https://en.wikipedia.org/wiki/Aquaplaning))

### `AVIA-028` — spatial_disorientation (`ENCYC`)
- **DON'T:** NEVER fly by "seat of the pants" equilibrium sensations at night or in instrument meteorological conditions (IMC) without a visible horizon.
- **WHEN:** Night flight or poor weather in actual or simulated IMC lacking a natural horizon, especially for pilots not trained or proficient in instrument flight
- **WHY:** Without visual horizon feedback, misleading inner-ear equilibrium cues distort perceived attitude, leading the pilot into an unrecognized tightening spiral dive ending in CFIT or secondary mechanical failure.
- **PROOF:** Graveyard spiral (deadly/suicide spiral) and controlled flight into terrain (CFIT) ([source](https://en.wikipedia.org/wiki/Graveyard_spiral))

### `AVIA-029` — stall_spin_aerodynamics (`ENCYC`)
- **DON'T:** NEVER apply sustained yaw input while at the stall point in any flight attitude unless intentionally entering a spin.
- **WHEN:** Any flight attitude while the wing reaches its stall point with sufficient yaw present
- **WHY:** Yaw creates unequal angle of attack, lift, and drag between the inside and outside wings (inside wing stalled while outside wing flies, or uneven dual stall), driving uncommanded autorotation toward the higher-drag stalled wing.
- **PROOF:** Asymmetric-wing stall autorotation spin entry ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-030` — stall_spin_aerodynamics (`ENCYC`)
- **DON'T:** NEVER confuse an aerodynamic spin with a spiral dive or apply spiral-dive recovery controls to a spin (or vice versa).
- **WHEN:** Rotating downward flight upset requiring discrimination between high-AoA stalled autorotation (airspeed below stall on at least one wing, shallow descent) and low-AoA high-airspeed spiral dive
- **WHY:** In a spin at least one wing is stalled and conventional control inputs fail, whereas in a spiral dive neither wing is stalled and controls respond conventionally—each requires a distinct recovery procedure.
- **PROOF:** Spin vs. spiral dive misidentification and mismatched recovery control inputs ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-031` — stall_spin_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT attempt to arrest an established aerodynamic spin using intuitive conventional roll/pitch control inputs.
- **WHEN:** Established spin with high angle of attack, below-stall airspeed on at least one wing, and shallow rotating downward path
- **WHY:** Differential lift loss and higher drag on the stalled inside wing sustain autorotation about the longitudinal axis, requiring a specific counter-intuitive recovery sequence to break the stall and rotation.
- **PROOF:** Established autorotation spin ("tailspin") crash from intuitive control misuse ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-032` — stall_spin_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT equate an aerodynamic stall with engine failure or zero forward motion, or assume engine power prevents a stall.
- **WHEN:** Fixed-wing aircraft or unpowered glider flight whenever wing angle of attack exceeds the critical angle (~15°, varying with foil shape, size, finish, and Reynolds number)
- **WHY:** Stall is caused by upper-surface airflow separation when critical angle of attack is exceeded, producing sudden lift loss regardless of whether engines are running or stopped.
- **PROOF:** Power-independent critical-angle-of-attack upper-surface airflow separation stall ([source](https://en.wikipedia.org/wiki/Stall_%28fluid_dynamics%29))

### `AVIA-033` — stall_spin_aerodynamics (`ENCYC`)
- **DON'T:** NEVER rely on clean-wing critical angle of attack (~15°) or clean stall speeds once ice has accreted on the wings.
- **WHEN:** Fixed-wing flight with ice accretion altering wing airfoil shape and surface finish
- **WHY:** Ice contamination reduces the wing's critical angle of attack below its clean value (~15°), causing sudden upper-surface airflow separation and lift loss at lower angles of attack and higher airspeeds than expected.
- **PROOF:** Wing-ice accretion lowering critical angle of attack and triggering premature stall ([source](https://en.wikipedia.org/wiki/Stall_%28fluid_dynamics%29))

### `AVIA-034` — takeoff_landing_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT rotate the nose upward too rapidly during takeoff in a tricycle-undercarriage fixed-wing aircraft.
- **WHEN:** Takeoff rotation roll on tricycle-gear fixed-wing aircraft before main wheels leave the runway.
- **WHY:** Excessive pitch-up rate pivots the aft fuselage around the main undercarriage past geometric ground clearance, driving the tail or empennage directly into the runway surface.
- **PROOF:** Takeoff over-rotation empennage tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-035` — takeoff_landing_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT raise the nose sharply during final approach or flare in an attempt to land right near the runway threshold.
- **WHEN:** Final approach and landing flare in tricycle-undercarriage fixed-wing aircraft aiming for an early touchdown near the threshold.
- **WHY:** Abrupt pitch-up close to the surface lowers the empennage below safe clearance while sink rate persists, striking the tail against the runway before or during main-gear touchdown.
- **PROOF:** Landing excessive-flare threshold tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-036` — takeoff_landing_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT maneuver a helicopter close to the ground near stationary objects without maintaining verified tail clearance.
- **WHEN:** Helicopter low-hover, taxi, or confined-area operations close to ground level and stationary obstacles.
- **WHY:** Inadvertent contact between the helicopter's extended tail assembly and a stationary ground object causes immediate structural impact and potential loss of directional control.
- **PROOF:** Helicopter ground-proximity tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-037` — transonic_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT assume transonic nose-down pitch instability ("Mach tuck" / tuck under) only begins at Mach 1.0.
- **WHEN:** High-subsonic flight significantly below Mach 1.0 as local airflow over the wing reaches supersonic speed
- **WHY:** Supersonic flow develops locally over the wing well before aircraft flight Mach reaches 1.0, pitching the nose downward in an uncommanded tuck-under diving tendency.
- **PROOF:** Sub-Mach-1 onset of transonic Mach tuck (tuck under) diving tendency ([source](https://en.wikipedia.org/wiki/Mach_tuck))

### `AVIA-038` — turbine_propulsion (`ENCYC`)
- **DON'T:** NEVER allow local compressor blade airflow disruption to persist unchecked in early or non-FADEC gas turbine engines.
- **WHEN:** Gas turbine or turbocharger operation with simple aerodynamics and manual or hydromechanical fuel control units lacking FADEC protection
- **WHY:** A local disruption of compressor airflow can propagate through the entire compressor stage as a compressor surge, escalating from momentary power loss to complete loss of compression.
- **PROOF:** Gas turbine compressor stall propagating into full compressor surge ([source](https://en.wikipedia.org/wiki/Compressor_stall))

### `AVIA-039` — wake_turbulence (`ENCYC`)
- **DON'T:** DO NOT trail closely behind another aircraft during takeoff or landing phases near an airport.
- **WHEN:** Low-speed, low-altitude airport takeoff and landing phases behind lift-generating aircraft operating at high angle of attack
- **WHY:** High angle of attack maximizes trailing wingtip vortex strength while low speed and low altitude leave insufficient height above ground to recover from a wake-induced upset.
- **PROOF:** High-AoA wingtip-vortex wake turbulence upset at low recovery altitude ([source](https://en.wikipedia.org/wiki/Wake_turbulence))

### `AVIA-040` — wind_shear_meteorology (`ENCYC`)
- **DON'T:** DO NOT assume clear skies and calm surface winds exclude severe low-level vertical wind shear.
- **WHEN:** Operations under clear skies and calm surface winds where radiation inversions form, or near low-level jets, mountains, buildings, and wind turbines.
- **WHY:** Radiation inversions and local terrain obstacles decouple air layers, creating steep changes in wind speed or direction over a short vertical or horizontal distance that abruptly alter aircraft control response.
- **PROOF:** Radiation-inversion vertical wind shear under clear skies and calm winds ([source](https://en.wikipedia.org/wiki/Wind_shear))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `AVIA-224` — airline_maintenance_procedures_compliance (`PRIMARY`)
- **DON'T:** DO NOT adopt an unapproved structural maintenance shortcut simply because competing airlines use it without incident.
- **WHEN:** Evaluating shop-floor time-saving workarounds that deviate from the airframe manufacturer's published servicing manual.
- **WHY:** Unapproved shortcuts bypass engineering load tolerances and propagate hidden structural damage across multiple operators' fleets until a catastrophic failure forces an emergency fleetwide FAA grounding.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191, noting that other airlines copied the unapproved forklift engine-pylon removal procedure to save time and money until the crash forced the first FAA grounding of an entire large commercial jet fleet (138 US DC-10s). ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-227` — abnormal_procedures_situational_awareness (`PRIMARY`)
- **DON'T:** DO NOT diagnose sudden takeoff yaw, thrust loss, and blanked instruments as a routine engine failure just because no fire is visible.
- **WHEN:** During initial climbout on an airliner whose wing-mounted engines cannot be seen directly from the flight deck.
- **WHY:** Because pilots cannot visually inspect underwing nacelles, physical pylon separation presents like an ordinary engine flameout while secretly severing flight-control hydraulics, slat actuators, and stall warning wires.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191, noting the crew could not see the missing No. 1 engine from the cockpit and likely treated the yaw, lost thrust, and blanked captain's displays as a standard engine failure while left-wing hydraulics bled out. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-230` — aviation_accident_investigation_metallurgy (`PRIMARY`)
- **DON'T:** NEVER announce a single recovered wreckage part as the probable cause of a crash before laboratory metallurgy confirms how and when it failed.
- **WHEN:** Within the first 48 hours of an aviation crash investigation when prominent fractured hardware is found on the runway.
- **WHY:** Premature public speculation mistakes impact damage for the root cause—the sheared titanium pylon bolt shown to the press two days after AA191 actually snapped only when the engine hit the runway, not during flight.
- **PROOF:** Pilot Debrief (Hoover) recounting how the NTSB vice chairman held up a sheared titanium bolt at a press conference two days after AA Flight 191 crashed as the suspected cause, only for Washington DC lab testing days later to prove it snapped on runway impact. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-239` — airline_dispatch_eta_coordination (`PRIMARY`)
- **DON'T:** DO NOT restrict accurate company-internal arrival ETAs to passenger-handling ground staff when flying into non-towered airports with active runway maintenance.
- **WHEN:** Operating predictable short-haul sectors (such as 25-minute scheduled hops) into uncontrolled airports undergoing snow clearing.
- **WHY:** Airline ops often know arrival times within 1 minute based on routine flight times, whereas external ATC may transmit estimates off by 10 minutes; keeping the accurate ETA siloed inside passenger handling deprives runway vehicle controllers of critical conflict timing.
- **PROOF:** Mentour Pilot on PWA Flight 314: PWA Calgary ground staff passed Cranbrook counterparts an ETA accurate within 1 minute for passenger handling, while Cranbrook Air Radio only received Calgary ATC's 10-minute-late 13:05 estimate. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-240` — non_towered_instrument_approach_comms (`PRIMARY`)
- **DON'T:** DO NOT omit direct flight-crew arrival time updates to an uncontrolled airport's air radio station during active snowplow operations.
- **WHEN:** Conducting an instrument approach into a non-towered destination with advisory radio during active winter runway clearing.
- **WHY:** Advisory air radio operators lack control-tower authority over en-route ATC estimates and default to recalling ground vehicles against whatever ETA ATC relayed—leaving the flight crew's own radio call as the only warning of an early arrival.
- **PROOF:** Mentour Pilot on Cranbrook Air Radio in PWA Flight 314: the 5-year veteran operator knew Calgary ETAs were unreliable, yet without a crew update he only had Calgary's 13:05 ETA to recall the snowplow at 13:00. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-241` — winter_runway_clearing_procedures (`PRIMARY`)
- **DON'T:** NEVER enforce a narrow 5-minute snowplow recall buffer from an unstandardized advisory manual without verifying upstream ATC ETA error bounds.
- **WHEN:** Setting ground-vehicle exit margins during continuous snowfall at airports governed by advisory stations rather than regulated ATC towers.
- **WHY:** Tight 5-minute recall windows intended to minimize snow accumulation between plow exit and touchdown collapse whenever upstream ATC calculates ETAs with informal methods that routinely drift by 10 minutes or more.
- **PROOF:** Mentour Pilot on Cranbrook Air Radio procedures (1978): an advisory manual outside official Canadian aviation rules called for snowplow recall 5 minutes before ETA, proving incompatible with ad-hoc Calgary ATC ETA methods. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-242` — non_towered_ils_operations (`PRIMARY`)
- **DON'T:** DO NOT assume an airport with a 6,000-foot runway, full approach lighting, and an ILS has a regulated control tower or positive runway separation.
- **WHEN:** Planning or flying scheduled jet instrument approaches into regional mountain airports during low-visibility winter weather.
- **WHY:** Full ILS and lighting amenities create the impression of a towered airport, masking the reality that an advisory air radio station lacks ATC authority and may manage ground vehicles under informal, non-regulatory manuals.
- **PROOF:** Mentour Pilot on Cranbrook Airport (PWA Flight 314): despite a 6,000-ft runway, ILS, and full lighting in 3/4-mile snowfall visibility, Cranbrook had only an advisory air radio station with no tower authority. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-243` — jet_landing_deceleration_planning (`PRIMARY`)
- **DON'T:** DO NOT treat jet thrust reversers as the primary stopping mechanism rather than a braking-assistance and brake-cooling aid.
- **WHEN:** Evaluating landing braking performance, turnaround brake temperatures, and abnormal rollout decisions on transport-category jets.
- **WHY:** Wheel brakes deliver the vast majority of aircraft deceleration; over-attributing stopping power to reversers or mismanaging reverser deployment versus wheel-brake stopping distance skews landing and rejected-landing risk decisions.
- **PROOF:** Mentour Pilot debrief on 737-200 bucket reversers in PWA Flight 314: explaining that regular wheel brakes supply most real deceleration while reversers assist on slippery runways and cut brake heat for quick turnarounds. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-249` — maintenance_quality_compliance (`PRIMARY`)
- **DON'T:** NEVER copy another airline's unofficial C-check maintenance shortcut across your fleet without manufacturer approval, even to save 200 man-hours.
- **WHEN:** When operators hear peers are bypassing time-consuming manufacturer engine-pylon disassembly procedures to cut turnaround costs.
- **WHY:** Spreading an unapproved structural handling shortcut across competing carriers creates latent wing-flange cracking on multiple aircraft, leading to catastrophic separations and fleet-wide FAA groundings.
- **PROOF:** Pilot Debrief on American Airlines Flight 191: investigators discovered other airlines had adopted the same unapproved forklift engine-pylon removal workaround to save time and money, prompting the FAA to ground all 138 US DC-10s. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-250` — accident_investigation_forensics (`PRIMARY`)
- **DON'T:** NEVER publicly identify a sheared fastener found in runway crash debris as the initiating failure before lab metallurgy tests confirm it.
- **WHEN:** During the first 24-72 hours of an on-scene crash investigation when a prominent broken bolt is recovered thousands of feet downrange.
- **WHY:** Violent ground impact shears bolts that remained intact in flight; speculating in early media briefings misattributes the failure mode and delays identifying the true fatigue crack in the wing structure.
- **PROOF:** Pilot Debrief on the American Airlines Flight 191 investigation: two days post-crash, the NTSB vice chairman held up a sheared titanium pylon bolt at a press conference as a possible initiator before Washington DC lab analysis proved it snapped on ground impact. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-253` — takeoff_emergency_mental_models (`PRIMARY`)
- **DON'T:** DO NOT treat standard V2 engine-out pitch training as sufficient guarantee of lift margin when thrust loss coincides with total captain-display blackout.
- **WHEN:** At takeoff rotation on aircraft where wing-mounted engines are invisible from the cockpit and a sudden yaw accompanies instrument loss.
- **WHY:** Because pilots cannot visually confirm whether an engine simply flamed out or physically tore away, severed wing hydraulics and wiring can raise clean-wing stall speed above V2 while disabling stall cues.
- **PROOF:** Pilot Debrief on American Airlines Flight 191: pilots could not see the missing #1 engine from the cockpit and pitched to 153 kt V2 as trained for engine failure while severed hydraulics caused an unwarned 159 kt stall. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-255` — service_bulletin_flight_controls (`PRIMARY`)
- **DON'T:** DO NOT reconnect completely stripped primary flight-control cables using confusing Service Bulletins that lack clear graphic connection diagrams.
- **WHEN:** During heavy maintenance requiring total removal of old stainless-steel aileron cables to install upgraded carbon-steel routing.
- **WHY:** With all baseline cables removed, poorly written instructions lacking visual diagrams cause mechanics to miswire control runs, triggering prolonged, uncontrollable flight upsets upon return to service.
- **PROOF:** Mentour Pilot on Air Astana Flight 1388 (Embraer 190 at OGMA): technicians had to remove all stainless-steel aileron cables to fit carbon-steel ones under confusing instructions lacking graphic material, culminating in nearly two hours of uncontrolled roller-coaster flight. ([source](https://www.youtube.com/watch?v=5ywaMkMTwWk))

### `AVIA-257` — emergency_forced_landing (`PRIMARY`)
- **DON'T:** DO NOT bail out and abandon an airworthy-gliding aircraft in flight when a controlled glider landing is achievable.
- **WHEN:** During an in-flight engine failure or emergency descent over terrain when you still have flight control and glide range.
- **WHY:** Abandoning the controls leaves an unguided aircraft to crash unpredictably, turning a survivable controlled off-field landing into reckless endangerment for people on the ground and triggering FAA enforcement.
- **PROOF:** HN Veteran CRConrad in 'FAA investigating controversial crash video' thread analyzing the staged aircraft bailout video. ([source](https://news.ycombinator.com/item?id=29729307))

### `AVIA-259` — emergency_landing_wilderness_risk (`PRIMARY`)
- **DON'T:** DO NOT assume remote wilderness terrain is unoccupied or consequence-free when deciding to ditch or crash an aircraft.
- **WHEN:** Operating over mountainous or unpopulated-looking wilderness areas, particularly in dry regions like Southern California.
- **WHY:** Hikers and bystanders can still be present in remote terrain directly or indirectly at risk from an uncontrolled descent, and an aircraft impact with hot engine components or fuel in dry mountains can ignite destructive wildfires.
- **PROOF:** HN Veteran akiselev in 'FAA investigating controversial crash video' warning about bystanders and Southern California mountain wildfire ignition from remote crashes. ([source](https://news.ycombinator.com/item?id=29729307))

### `AVIA-264` — atc_clearance_readback (`PRIMARY`)
- **DON'T:** NEVER skip or abbreviate standard ATC clearance readbacks (callsign, assigned runway, and clearance action) even when the instruction matches what you expected.
- **WHEN:** Receiving and acknowledging runway, takeoff, or landing clearances from Air Traffic Control during terminal area operations.
- **WHY:** Aviation phraseology intentionally encodes low conceptual bit-rate redundancy as a distributed state-machine handshake; omitting the full readback eliminates the tower controller's ability to catch a misheard runway or clearance before the crew advances to the next flight step.
- **PROOF:** HN Veteran VLM breaking down the Skywest 5452 San Francisco Tower 28R readback handshake in 'Asiana Airlines Boeing 777 crashes at SFO'. ([source](https://news.ycombinator.com/item?id=5999662))

### `AVIA-267` — pilot_currency_economics (`PRIMARY`)
- **DON'T:** DO NOT take on heavy flight-training debt (such as $100,000 for a 737 license) without factoring in monthly type-currency flight hours and aircraft rental costs.
- **WHEN:** Planning commercial airline career financing and type-rating progression while trying to keep a jet license current.
- **WHY:** Because pilots must log minimum monthly hours in the specific aircraft type to keep their license valid—and renting a 737 out-of-pocket is prohibitively expensive—indebted pilots get trapped into accepting $0/hour or sub-living-wage jobs just to retain currency.
- **PROOF:** HN Veteran Someone detailing the 737 currency-hour and $100,000 training-debt trap in 'The Colgan Air disaster was a milestone in aviation safety'. ([source](https://news.ycombinator.com/item?id=19144957))

### `AVIA-269` — maintenance_job_card_compliance (`PRIMARY`)
- **DON'T:** DO NOT skip reading any step on a maintenance job card, even for routine tasks you think you know by heart.
- **WHEN:** When performing any scheduled or unscheduled airframe or powerplant task on an aircraft, regardless of how many times you have done it before.
- **WHY:** Relying on memory causes technicians to miss subtle procedural steps, tooling requirements, or inspection tolerances, turning a familiar component swap into an unairworthy sign-off.
- **PROOF:** Shiftworth practitioner account of lead mechanic Bev's rule on first-night tire change: every job has a card with steps, and mechanics spend longer preparing and reading than turning wrenches. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-273` — work_order_follow_through (`PRIMARY`)
- **DON'T:** DO NOT assume that writing a replacement order on a paper work card and moving on guarantees the part will actually be replaced.
- **WHEN:** When ordering replacement of an expensive or long-lead flight-critical component that sits right at the wear limit during a multi-shift heavy check.
- **WHY:** Subsequent shifts facing parts shortages or impending return-to-service deadlines can legally re-measure the part, cancel the order on paper, and release the aircraft without ever notifying the mechanic who flagged it.
- **PROOF:** Shiftworth analysis of Oakland lead mechanic John Liotine, who wrote up the Alaska MD-83 jackscrew nut replacement with an inspector's co-signature yet trusted the paperwork to carry it through and never learned it was overridden. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-280` — state_mismatch_sanity_check (`PRIMARY`)
- **DON'T:** DO NOT rationalize away an unexpected aircraft condition—like doors you left open now appearing fastened—before checking the tail registration.
- **WHEN:** When returning from the parts room or tool crib and finding that the panel, latch, or fluid reading you left open is suddenly secured or normal.
- **WHY:** Inventing explanations ('someone else must have closed it') conceals the immediate clue that you are standing beside the wrong aircraft, causing you to skip re-opening/servicing the actual aircraft assigned to your work order.
- **PROOF:** Overdue Work Order analysis of Heathrow May 2013: upon reaching A321 X-ray India and finding the fan cowls closed and oil normal, technicians tried to explain it away instead of matching the tail number to the work order. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-281` — independent_verification_work_order_check (`PRIMARY`)
- **DON'T:** DO NOT perform a mutual or second-person verification of another technician's latches without holding and checking the active work order yourself.
- **WHEN:** When driving in convoy or acting as the second pair of eyes to inspect engine cowl latches or panels fastened by a partner.
- **WHY:** Following a partner's lead vehicle without independently matching the work order to the airframe's tail number causes both inspectors to doubly certify the wrong aircraft while leaving the target aircraft unlatched.
- **PROOF:** Overdue Work Order breakdown of Heathrow May 2013: both technicians followed the same van route to stand 517 and meticulously cross-checked each other's front and rear cowl latches on the wrong airplane. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-286` — maintenance_program_intervals (`PRIMARY`)
- **DON'T:** NEVER treat FAR maintenance minimums as an operational target ceiling when economic pressure tempts management to stretch inspection intervals.
- **WHEN:** Operating commercial airliners under tight cost competition where extending checks from 400 to 500+ hours yields immediate labor and downtime savings.
- **WHY:** Regulations define only the absolute floor of safety; running at that floor eliminates safety margins and eats through protective barriers before wear or defects are caught.
- **PROOF:** Mayday: Science of Disaster analysis of Alaska Airlines cutting maintenance regimes during the 1990s recession to operate at the bare minimum of Federal Aviation Regulations. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-287` — maintenance_record_compliance (`PRIMARY`)
- **DON'T:** NEVER falsify maintenance logs or sign off inspection and greasing tasks as completed when turnaround or schedule pressure prevented doing the work.
- **WHEN:** Working under heavy airline schedule pressure to release aircraft quickly during tight turnaround windows.
- **WHY:** Signing off unperformed lubrication or inspection steps leaves real mechanical degradation untracked in computer and paper logs, allowing critical components to fail silently between scheduled checks.
- **PROOF:** Mayday: Science of Disaster investigator interviews with Alaska Airlines mechanics who reported extreme pressure to keep planes flying and falsified maintenance records instead of completing MD-80 inspections. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-297` — ergonomic_access_visual_verification (`PRIMARY`)
- **DON'T:** NEVER install or sign off countersunk airframe fasteners from a misplaced work stand where awkward reach or your own hand blocks sight of bolt-head seating depth.
- **WHEN:** Installing flush or countersunk structural fasteners around cockpit windshields or curved fuselage noses at night.
- **WHY:** Obstructed line-of-sight hides unmistakable visual cues—such as smaller bolt heads sinking too deep into countersinks—that would immediately expose undersized fasteners before sign-off.
- **PROOF:** Small Mistakes, Big Disasters report on BA 5390, noting the undersized 8C bolt heads sat visibly too deep in their windshield holes, but the poorly positioned platform forced the mechanic to stretch across the nose with his hand blocking his view. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-304` — helicopter_landing_site_selection (`PRIMARY`)
- **DON'T:** DO NOT set down routinely on slopes, bumpy ground, or hard slick non-absorbent surfaces in strong gusty winds without treating the touchdown as a high-risk ground resonance event.
- **WHEN:** Landing an articulated-rotor helicopter on sloped, uneven, slick, or rigid ground during strong and gusty wind conditions.
- **WHY:** Hard, slick, or sloped surfaces fail to absorb airframe vibrations and cause uneven gear contact on touchdown, reflecting rotor-induced oscillations back up through the landing gear in phase with blade lead-lag motion and triggering rapid destructive rocking.
- **PROOF:** Fly High with Caro The Pilot warning on slopes, hard slick non-absorbent terrains, bumpy ground, and strong gusty winds triggering ground resonance. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-307` — helicopter_confined_area_approach (`PRIMARY`)
- **DON'T:** DO NOT execute steep downwind/tailwind approaches or vertical out-of-ground-effect descents when operating hot, high, or heavy with minimal power margin.
- **WHEN:** Approaching confined landing areas surrounded by obstacles or hovering out of ground effect without confirmed upwind alignment and power reserve.
- **WHY:** A tailwind erodes translational airspeed relative to the airmass while steep or vertical descents under high power push the rotor into its own recirculating downwash, and limited power reserves eliminate the margin needed to escape an incipient Vortex Ring State.
- **PROOF:** Fly High with Caro The Pilot on Vortex Ring State risk factors (tailwind approaches, high-angled approaches, OGE vertical descents, and hot/high/heavy low power margin). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-312` — helicopter_confined_area_takeoff (`PRIMARY`)
- **DON'T:** DO NOT pull collective rapidly during liftoff without testing gently with subtle cyclic and pedal inputs to feel whether both skids are rising cleanly and evenly.
- **WHEN:** Initiating liftoff from snow, wet or icy concrete, soft mud or swamp, rocks, or timber where one skid may freeze, sink, or wedge beneath an obstacle.
- **WHY:** Rapid collective application turns a caught skid into an instant fulcrum with high upward thrust, accelerating roll rate past the critical angle before the pilot can react, whereas a slow collective lift with light cyclic/pedal feel reveals binding early enough to lower collective safely.
- **PROOF:** Pilot Yellow demonstration and prevention briefing with Simon on slow collective lift, pedal/cyclic feel test, and skid-snag surfaces (snow, freezing wet concrete, mud, logs, rocks). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-041` — atmospheric_performance (`ENCYC`)
- **DON'T:** DO NOT use indicated airspeed (IAS) as a direct proxy for true airspeed (TAS) margins at high density altitude.
- **WHEN:** Hot, humid, or low-pressure atmospheric conditions producing elevated density altitude
- **WHY:** Air-density reductions shift the relationship between IAS and TAS so a normal IAS corresponds to a significantly higher TAS, masking degraded climb, takeoff, and maneuvering margins.
- **PROOF:** Density-altitude IAS-to-TAS divergence masking reduced performance margins ([source](https://en.wikipedia.org/wiki/Density_altitude))

### `AVIA-042` — flight_dynamics (`ENCYC`)
- **DON'T:** NEVER design a high-wing aircraft with excessive positive dihedral without compensating roll-to-yaw coupling via anhedral or artificial yaw damping.
- **WHEN:** Aircraft airframes with wings mounted well above the center of gravity or with swept wings
- **WHY:** Excessive roll-restoring stiffness overpowers directional damping and drives persistent out-of-phase tail-wagging yaw and side-to-side roll oscillations (Dutch roll), requiring slight anhedral or yaw dampers.
- **PROOF:** High-wing dihedral-driven Dutch roll tendency requiring anhedral geometry ([source](https://en.wikipedia.org/wiki/Dutch_roll))

### `AVIA-043` — pitot_static_instruments (`ENCYC`)
- **DON'T:** DO NOT operate a US-registered aircraft beyond 24 calendar months without testing and inspecting its pitot-static system.
- **WHEN:** US-registered aircraft approaching or exceeding 24 calendar months since the previous pitot-static test and inspection.
- **WHY:** Uninspected leaks, obstructions, or calibration drift in pitot tubes, static ports, or connected encoders corrupt safety-critical altitude and airspeed outputs relied upon for flight control, pressurization, and separation.
- **PROOF:** CFR 24-calendar-month pitot-static inspection requirement ([source](https://en.wikipedia.org/wiki/Pitot%E2%80%93static_system))

### `AVIA-044` — runway_hydroplaning (`ENCYC`)
- **DON'T:** DO NOT assume dry-runway braking or directional traction remains intact on wet pavement simply because full aquaplaning has not occurred.
- **WHEN:** Ground roll, braking, or cornering on wet runways with surface moisture insufficient to lift tires into full hydroplaning.
- **WHY:** Even before hydrodynamic separation occurs, surface water acts as a lubricant between tire rubber and pavement, measurably diminishing friction and directional/braking traction.
- **PROOF:** Wet-pavement boundary lubrication traction loss ([source](https://en.wikipedia.org/wiki/Aquaplaning))

## Tier B — Behavioral, Cognitive & Social Mechanics (16)

### `AVIA-229` — crew_resource_management_control_transfer (`PRIMARY`)
- **DON'T:** DO NOT allow both the Pilot Flying and Pilot Monitoring to fight the flight controls simultaneously during an unexpected roll upset.
- **WHEN:** Recovering from a rapid, uncommanded roll at low altitude (around 325 ft AGL) while one pilot already holds full corrective input.
- **WHY:** Both pilots pulling and rolling simultaneously without an explicit control handover splits authority and obscures control authority limits during the few seconds available before ground impact.
- **PROOF:** Pilot Debrief (Hoover) on AA Flight 191's final seconds, noting FO James Dillard applied full right aileron and right rudder at ~325 ft AGL while Captain Walter Lux may also have intervened, with both pilots fighting to level the wings before crashing 31 seconds after takeoff. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-232` — ferry_positioning_flight_discipline (`PRIMARY`)
- **DON'T:** NEVER treat an empty passenger-free positioning flight as a special, relaxed joyride while piling non-flight cabin duties onto pilots.
- **WHEN:** Operating a rare empty ferry flight with no passengers or flight attendants where pilots must secure galleys and airstairs.
- **WHY:** The absence of passengers and cabin crew creates a false sense of doing something special alongside extra ground chores, eroding standard airline cockpit discipline and enabling reckless high-altitude maneuvering.
- **PROOF:** Mentour Pilot on Pinnacle Airlines Flight 3701 (Oct 14, 2004 CRJ-200 Little Rock–Minneapolis ferry flight), warning that rare positioning flights without cabin crew create a feeling of doing something special alongside extra chores like operating airstairs and securing galleys and trolleys. ([source](https://www.youtube.com/watch?v=DCMmCekKO_c))

### `AVIA-234` — crew_pairing_ferry_operations (`PRIMARY`)
- **DON'T:** DO NOT dispatch two pilots who have never flown together onto an unusual late-night positioning flight without extra guardrails.
- **WHEN:** Calling in an ad-hoc standby captain and junior first officer (e.g., 222 hours on type) for an empty night ferry leg.
- **WHY:** Pairing strangers without cabin crew on a rare empty leg strips away established crew coordination norms, allowing aggressive pitch inputs to escalate unchecked into a dual-engine stall.
- **PROOF:** Mentour Pilot on Pinnacle Airlines Flight 3701, noting that the 31-year-old standby captain (973 hrs on CRJ-200) and 23-year-old first officer (222 hrs on CRJ-200, six months at airline) had never flown together before the late-night empty ferry flight from Little Rock to Minneapolis. ([source](https://www.youtube.com/watch?v=DCMmCekKO_c))

### `AVIA-256` — positioning_flight_crew_discipline (`PRIMARY`)
- **DON'T:** DO NOT treat an empty positioning flight without passengers or cabin crew as a relaxed "special" leg or skip pilot checks of air stairs, galleys, and trolleys.
- **WHEN:** When a standby crew who have never flown together operates a rare empty ferry flight with no cabin crew or passengers onboard.
- **WHY:** The novelty of an empty jet fosters casual "special flight" complacency while shifting cabin-securing duties onto pilots, eroding the standard airline crew discipline that prevents pilot-induced upsets.
- **PROOF:** Mentour Pilot on Pinnacle Airlines Flight 3701 (CRJ-200): highlights how rare empty positioning flights with unfamiliar crew pairings create a "doing something special" mindset while adding pilot duties for air stairs, galleys, and trolleys prior to the flight's non-systems-induced double-engine-out stall. ([source](https://www.youtube.com/watch?v=DCMmCekKO_c))

### `AVIA-263` — cockpit_authority_gradient (`PRIMARY`)
- **DON'T:** NEVER obey a senior pilot's control command (such as 'pull up') out of cockpit hierarchy when your flight instruments show contradictory critical state data.
- **WHEN:** Flying multi-crew approaches where the pilot monitoring or co-pilot observes critical energy or stall-margin decay while the captain issues an opposing command.
- **WHY:** If the authority figure holds a false mental model (such as believing airspeed is high when the aircraft is actually near stall) and the subordinate complies instead of speaking up or intervening, the aircraft is driven directly into a stall or impact.
- **PROOF:** HN Veteran brazzy dissecting authority-vs-information failure modes in 'Asiana Airlines Boeing 777 crashes at SFO'. ([source](https://news.ycombinator.com/item?id=5999662))

### `AVIA-265` — crew_resource_management (`PRIMARY`)
- **DON'T:** DO NOT allow flight-deck decisions to be made by unilateral deference to the captain's authority instead of Crew Resource Management (CRM) consensus.
- **WHEN:** Resolving ambiguous operational situations, takeoff/landing decisions, or abnormal indications in any multi-pilot cockpit.
- **WHY:** Unquestioned deference to a single authority figure removes cross-checking by the rest of the crew and allows one pilot's blind spot or misjudgment to cause catastrophic runway or approach accidents, as demonstrated at Tenerife.
- **PROOF:** HN Veteran mseebach in 'Asiana Airlines Boeing 777 crashes at SFO' citing the Tenerife disaster and the resulting creation of Crew Resource Management. ([source](https://news.ycombinator.com/item?id=5999662))

### `AVIA-266` — military_to_civilian_crm (`PRIMARY`)
- **DON'T:** DO NOT carry over military-style unquestioning hierarchy deference or elevated military risk acceptance into civilian commercial cockpits.
- **WHEN:** Transitioning military-trained pilots into multi-crew civilian airline operations or pairing junior first officers with authoritarian captains.
- **WHY:** Over-strong cultural or military respect for rank conditions subordinates to comply with dangerous instructions rather than challenge errors, while higher military risk tolerance erodes conservative civilian safety margins.
- **PROOF:** HN Veteran eshvk in 'Asiana Airlines Boeing 777 crashes at SFO' analyzing military hierarchy deference and risk acceptance in civilian crashes. ([source](https://news.ycombinator.com/item?id=5999662))

### `AVIA-274` — seniority_deference_signoff_challenge (`PRIMARY`)
- **DON'T:** DO NOT silently accept a closed-out defect write-up just because a mechanic with twenty years of seniority signed it 'within limits'.
- **WHEN:** When a wear defect you documented on a structural or door component is closed out without repair on a later shift before you can follow up.
- **WHY:** Assuming veterans automatically know something you do not prevents junior mechanics from challenging rushed or fixture-flawed re-measurements, leaving degraded components in active passenger service.
- **PROOF:** Shiftworth practitioner account of writing up a worn cargo door hinge only to find it closed 'within limits, okay to continue' a few nights later and hesitating to challenge senior mechanics. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-296` — maintenance_parts_authority_bias (`PRIMARY`)
- **DON'T:** NEVER override a parts-store clerk's catalog-backed callout for a specified fastener just because the wrong bolts you removed held the assembly in service before.
- **WHEN:** Receiving conflicting part-number guidance from a stores specialist while trying to finish an overnight job quickly.
- **WHY:** Trusting "it held for 4 years" over specialist parts knowledge discards an active safety barrier, driving the mechanic to hunt for scarce wrong-spec stock and ultimately substitute even thinner 8C bolts.
- **PROOF:** Small Mistakes, Big Disasters account of BA 5390, where the first parts-store clerk explicitly told the maintenance manager the BAC One-Eleven windshield required 8D bolts, not the 7D bolt he brought in. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-299` — post_repair_discrepancy_escalation (`PRIMARY`)
- **DON'T:** NEVER rationalize a fastener mismatch spotted on a sister aircraft of the same type as "built differently" without immediately re-inspecting the earlier job before it flies.
- **WHEN:** Discovering different hardware specifications while performing the exact same repair on a second aircraft of the same fleet type while the first aircraft is still grounded.
- **WHY:** Explaining away conflicting fastener sizes across identical airframes as minor fleet variation suppresses a critical last-chance warning, allowing an airframe with 84 undersized bolts to launch into pressurized flight.
- **PROOF:** Small Mistakes, Big Disasters account of BA 5390, where the manager changed another BAC One-Eleven windshield the next night, saw it used 8D bolts, assumed the two planes were built differently, and let the first jet depart hours later to suffer an in-flight blowout. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-314` — helicopter_preflight_hazard_mindset (`PRIMARY`)
- **DON'T:** DO NOT assume your skids are clear on takeoff simply because the landing spot looks flat or benign—even in an open grassy field, expect a skid to be snagged on every liftoff.
- **WHEN:** Before every takeoff after landing on natural terrain, wet concrete in freezing weather, logs, grass, or unimproved pads.
- **WHY:** Dynamic rollover catches pilots off guard precisely when they stop expecting a snag (such as after a seemingly solid log landing or on innocent-looking grass or wet pavement that freezes a skid down), leading to an aggressive takeoff input instead of a guarded slow pickup.
- **PROOF:** Pilot Yellow concluding takeaway from his near-rollover accident ("expect that that skid stuck to the ground even if you're in a nice grassy field area... it's in those instances where you don't expect it that's when dynamic rollover will get you"). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-045` — cockpit_automation_human_factors (`ENCYC`)
- **DON'T:** DO NOT bind identical operator control gestures to multiple different responses governed by a system state outside the operator's current locus of attention.
- **WHEN:** Flight-deck, avionics, or human-machine interfaces where the operator's locus of attention ("heedstead") shifts away from mode indicators.
- **WHY:** Per Jef Raskin's modality definition, once the current interface state leaves the operator's locus of attention, the operator loses state awareness and the identical physical gesture triggers an unintended mode-dependent system response.
- **PROOF:** Jef Raskin's locus-of-attention modality trap ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))

### `AVIA-046` — cockpit_automation_human_factors (`ENCYC`)
- **DON'T:** DO NOT allow automated system mode transitions without strong state-change annunciation directly at the operator's locus of interaction.
- **WHEN:** Automated or modal control interfaces undergoing state changes not explicitly initiated by the operator or occurring while attention is directed elsewhere.
- **WHY:** Operators maintain mode awareness only when state changes are purposefully self-initiated or strongly signaled at the exact point of interaction; peripheral or silent transitions detach system behavior from the operator's mental model.
- **PROOF:** Silent/peripheral mode-change loss of operator state awareness ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))

### `AVIA-047` — high_altitude_physiology (`ENCYC`)
- **DON'T:** DO NOT rule out tissue hypoxia solely because blood oxygen concentration is normal (absence of hypoxemia).
- **WHEN:** Clinical or physiological evaluation where arterial blood oxygenation appears adequate despite suspected cellular oxygen deprivation.
- **WHY:** Hypoxia is insufficient oxygen at the tissue level rather than in the blood; compromised local or general perfusion or inability of tissues to extract or metabolically process oxygen from oxygenated blood still produces tissue hypoxia.
- **PROOF:** Hypoxia vs. hypoxemia dissociation via perfusion or cellular extraction failure ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-048` — spatial_disorientation (`ENCYC`)
- **DON'T:** DO NOT override or ignore flight-instrument attitude readings when somatic sensations conflict during IMC maneuvers.
- **WHEN:** Actual or simulated IMC when physiological sensory illusions produce spatial disorientation
- **WHY:** The pilot's misperceived sense of equilibrium masks an accelerating spiral dive; failing to recognize and respond to instrument readings is a primary cause of controlled flight into terrain.
- **PROOF:** Sensory-illusion graveyard spiral from failure to trust instrument attitude indications ([source](https://en.wikipedia.org/wiki/Graveyard_spiral))

### `AVIA-049` — spatial_disorientation (`ENCYC`)
- **DON'T:** NEVER rely on vestibular, auditory, or proprioceptive cues to determine aircraft pitch or bank when external visual references are lost.
- **WHEN:** Night operations or poor weather visibility without a visible horizon
- **WHY:** Vision is the dominant orientation sense; without it, inner-ear vestibular, auditory, and skin/muscle/joint proprioceptive receptors generate illusory motion cues that cause inadvertent turns, climbs, or descents unless referenced to an attitude indicator.
- **PROOF:** Nonvisual sensory illusions causing inadvertent turning, climbing, or descending in degraded visibility ([source](https://en.wikipedia.org/wiki/Spatial_disorientation))
