# Naval Architecture & Shipping (`123` walls · `18` code-provable [14.6%] · `105` informal-only · `33` Diamond S3)

> Free surface effect, parametric rolling, bow-door capsizing & Vasa stability  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (90)

### `SHIP-097` — fixed_ballast_freeboard_erosion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on massive fixed bottom ballast to offset heavy upper-deck container foundations without accounting for lost freeboard.
- **WHEN:** When reinforcing a Ro-Ro main deck for stacked LO-LO and electric-refrigerated containers while adding thousands of tons of iron-ore ballast.
- **WHY:** Adding 4,875 tons of fixed bottom ballast alongside heavy main-deck steel foundations drives the hull deeper into the water, increasing maximum draft by over 2 feet, cutting freeboard, and bringing hull openings closer to the waterline.
- **PROOF:** Brick Immortar on SS El Faro's 2006 Atlantic Marine conversion, where adding main-deck container foundations and 4,875 tons of iron-ore ballast increased draft over 2 ft and lowered hull openings closer to the waterline. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-153` — list_induced_suction_loss (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER place main propulsion lubricating-oil pump suction bellmouths asymmetrically off-center without baffling or dual-side pickups rated for sustained heavy heel
- **WHEN:** Designing or certifying main propulsion sump geometry and lube-oil pump intakes for vessels subject to severe storm rolling and sustained wind-induced heel
- **WHY:** Even with full sump oil inventory, sustained list shifts the free surface laterally away from an off-center bellmouth, causing air ingestion, sudden lube-oil pressure trip, and total loss of propulsion precisely when steering into heavy seas is vital.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, October 1, 2015): under a sustained starboard list calculated at 18 degrees or greater in Hurricane Joaquin, the starboard-biased main lube-oil pump bellmouth became unsubmerged, starving suction and tripping main steam propulsion on low oil pressure. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/spc1801.pdf))

### `SHIP-149` — angle_of_loll_counterflooding (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER counterflood opposite intact compartments to level a heel before verifying that the vessel does not have negative GM at an angle of loll
- **WHEN:** Deciding whether to shift ballast or flood opposite wing tanks in response to an unexplained static heel after damage or slack-tank transfer
- **WHY:** At an angle of loll (KG > KM), transverse righting arm at upright is negative; shifting weight across the centerline forces the hull to snap past vertical onto its opposite loll angle or past downflooding immersion.
- **PROOF:** Naval stability analyses and damage-control engineering studies show that adding slack water to counterflood a negative-GM ship increases free-surface moment and lowers freeboard, driving violent flopping to the opposite side or immediate capsizing instead of uprighting. ([source](https://www.researchgate.net/publication/344064507_Chapter_7_Effect_of_free_surface_of_liquids_on_stability))

### `SHIP-155` — confined_channel_hydrodynamics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER exceed critical squat speed or apply reactive hard-over rudder angles to fight bank-induced yaw in narrow shallow canals under beam winds
- **WHEN:** Piloting ultra-large container vessels with towering windage stacks through confined, shallow single-lane waterways under strong crosswinds
- **WHY:** High speed increases shallow-water squat (degrading rudder effectiveness) while narrow banks pair bow cushion pushing the bow away with stern suction pulling the stern in; hard-over corrections overshoot into self-amplifying yaw oscillations across the channel.
- **PROOF:** Panama Maritime Authority (PMA) investigation into Ever Given (March 23, 2021; 400 m x 59 m): excessive Suez Canal speed in crosswinds/sandstorm amplified squat, bow cushion, and stern bank suction; reactive hard-over rudder orders drove oscillating bank-to-bank yaw culminating in wedged grounding. ([source](https://gcaptain.com/wp-content/uploads/2023/07/Final-Investigation-Report-Ever-Given-23-March-2021.pdf))

### `SHIP-043` — maritime_wrongful_death_preemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume general federal maritime wrongful-death law (Moragne) displaces state wrongful-death and survival statutes for non-seafarers in territorial waters.
- **WHEN:** When a recreational boater, jet-ski rider, or other person not engaged in a maritime trade is killed on navigable waters and no federal statute specifies relief.
- **WHY:** General federal maritime wrongful-death remedies recognized in Moragne do not preempt state survival and wrongful-death statutes in non-seafarer deaths where Congress has not prescribed relief, leaving manufacturers and vessel defendants exposed to state tort damages.
- **PROOF:** Yamaha Motor Corp., USA v. Calhoun, 516 U.S. 199 (1996) (unanimous Supreme Court holding in defective jet-ski fatality off Puerto Rico resort). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-055` — in_rem_release_bond_intervention (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a vessel's already-posted admiralty in rem release bond to secure post-release claims by intervening third parties, even immediate family members.
- **WHEN:** After a foreign vessel arrested in rem by an injured seaman is released on a surety bond and non-party family members attempt to intervene over a year later to assert loss of consortium.
- **WHY:** Under The Oregon (158 U.S. 186), an in rem release bond substitutes for the seized vessel solely for the claims of the parties before the court when the bond is given; later-intervening claimants asserting independent or newly recognized causes of action cannot reach that surety bond.
- **PROOF:** Overstreet v. The Water Vessel "Norkong", 706 F.2d 641 (5th Cir. 1983) — estranged wife and children denied intervention over a year after M/V NORKONG was released from seizure on bond. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-056` — cogsa_navigation_error_immunity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expect cargo jettisoned or spoiled by delay after a vessel stranding to trigger carrier liability if the casualty resulted from navigational or ship-management neglect.
- **WHEN:** When perishable cargo is jettisoned or lost through rehandling delay after a stranding under bills of lading incorporating US COGSA (46 U.S.C. §§ 1300–1315) or the Canadian Water Carriage of Goods Act, 1936.
- **WHY:** Article IV, sub. 2(a) of the statutory rules explicitly immunizes both the carrier and the ship from responsibility for loss or damage arising from any act, neglect, or default of the master, mariner, pilot, or carrier servants in the navigation or management of the ship.
- **PROOF:** Waterman v. Aakre, 122 F.2d 469 (2d Cir. 1941) — M/V Aakre stranded on Cheney Island in the Bay of Fundy, leading to potato cargo jettison and delay loss under Canadian Water Carriage of Goods Act Art. IV, sub. 2(a). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-071` — in_rem_salvage_exclusivity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that discovering an abandoned deep-water shipwreck, filing an in rem admiralty action, and receiving initial court permission to salvage guarantees exclusive title against a rival salvor who recovers artifacts.
- **WHEN:** Conducting undersea salvage on a sunken, abandoned ocean liner (~300 feet deep, ~60 miles offshore, encroaching on an international Traffic Separation Scheme) under an in rem salvage filing where a competing salvor operates.
- **WHY:** Neither initial discovery, commencing an in rem admiralty suit for salvage rights and title, nor obtaining an initial judicial order permitting salvage operations automatically prevents a federal court from awarding title to retrieved artifacts to a rival salvor that actually recovers them.
- **PROOF:** Martha's Vineyard Scuba Headquarters, Inc. v. The Unidentified, Wrecked and Abandoned Steam Vessel, Etc., 833 F.2d 1059 (1st Cir. 1987): despite Mavis discovering the 1909 S.S. Republic wreck (~300 ft deep encroaching on a TSS), filing in rem in 1982, and getting 1983 salvage permission, rival Marshallton, Inc. recovered artifacts and won title affirmed on appeal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-072` — non_seafarer_wrongful_death_preemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on federal judge-declared maritime wrongful-death law (Moragne) to preempt or exclude state survival and wrongful-death remedies when a non-seafarer is killed on navigable waters.
- **WHEN:** Defending a fatal recreational watercraft or marine product-liability wrongful-death claim occurring on navigable waters where no federal statute specifies the appropriate relief and the decedent was not a seaman, longshore worker, or maritime trade worker.
- **WHY:** The federal maritime wrongful-death action recognized in Moragne v. States Marine Lines, Inc. does not displace state wrongful-death and survival statutes for non-seafarers killed in navigable waters, leaving manufacturers and vessel defendants exposed to state statutory tort remedies.
- **PROOF:** Yamaha Motor Corp., U.S.A. v. Calhoun, 516 U.S. 199 (1996): unanimous Supreme Court held state survival and wrongful-death statutes remained applicable against a jet ski manufacturer after a 12-year-old vacationer died in navigable waters off a Puerto Rico beachfront resort. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-076` — pilotage_clause_indemnification_boomerang (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume hiring a towing company's licensed tug master as docking pilot insulates the assisted shipowner from third-party casualty liability when a pilotage clause governs the towage contract.
- **WHEN:** Contracting a towing company's licensed tug master to board and act as docking pilot for a vessel moving partially under its own power under a contract containing a pilotage clause.
- **WHY:** Even where the towing company is impleaded and held jointly and severally liable alongside the shipowner for third-party damages caused by the docking pilot's and crews' negligence, the pilotage clause entitles the towing company to cross-claim indemnification from the assisted shipowner for any damages the towing company pays.
- **PROOF:** Pennsylvania Railroad v. Beatrice (2d Cir., Feb. 15, 1960; aff'g 161 F. Supp. 136): Dalzell Towing Co.'s docking pilot Capt. Mattisen negligently contributed to sinking a moored barge while piloting S.S. Beatrice, yet Dalzell was granted indemnification on its cross-claim against shipowner A.H. Bull Steamship Co. under the contract's pilotage clause. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-078` — naval_collision_limitation_cap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget or litigate collision recovery against a commercial vessel owner assuming damages above the vessel's value are recoverable—even for a U.S. Navy destroyer damaged in formation.
- **WHEN:** Pursuing admiralty collision damages against a commercial vessel owner following a collision in international waters near harbor approaches where the owner petitions for limitation of liability to the vessel's value.
- **WHY:** Once a commercial shipowner's admiralty petition for limitation of liability is allowed, total recovery for collision damages—even by the United States for a naval destroyer steaming in formation—is legally capped at the adjudicated value of the commercial vessel ($410,000).
- **PROOF:** United States v. S.S. Malden, 224 F. Supp. 705 (E.D. Va. 1963): after a July 10, 1959 collision in international waters near the Norfolk Harbor entrance between USS Gearing (DD-710) steaming in naval formation and S.S. Malden, S.S. Malden's owners' petition for limitation of liability was allowed, capping liability at $410,000. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-082` — admiralty_jurisdiction_pier (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an injury suffered during vessel container-loading operations on a shore-side pier qualifies for federal admiralty jurisdiction.
- **WHEN:** Litigating negligence or unseaworthiness claims without diversity of citizenship for a marine clerk struck by land-based cargo vehicles on a pier prior to shipboard crane hoisting.
- **WHY:** Because straddle carriers moving container vans from the pier front to the water's edge operate on land rather than navigable water, a federal district court lacking diversity jurisdiction can dismiss both the negligence and unseaworthiness claims at the threshold for want of admiralty jurisdiction.
- **PROOF:** Marvin W. Gebhard v. S.S. Hawaiian Legislator (9th Cir. 1970, 425 F.2d 1303) — District Court dismissed negligence and unseaworthiness claims for want of admiralty jurisdiction (no diversity) when a marine clerk directing straddle carriers on a Wilmington, CA pier had his leg crushed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-106` — controllable_pitch_propeller_hydraulics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT replace a main-engine-driven mechanical standby hydraulic pump on a controllable-pitch propeller (CPP) with a second electric pump.
- **WHEN:** When repairing or modifying an electrohydraulic controllable-pitch propeller system originally designed with one electric main pump and one engine-driven standby pump.
- **WHY:** Replacing the mechanically driven standby pump with an electric pump due to part availability or repair expense puts both primary and backup hydraulic pressure on shipboard electrical power; any loss of electrical power causes both pumps to fail and drives the propellers into full reverse pitch.
- **PROOF:** Brick Immortar ('DEADLY DISREPAIR: The Loss of FV Alaska Ranger', part 4), citing the NTSB and a marine surveyor's report on Transmarine Propulsion Systems replacing the vessel's damaged mechanically driven standby pumps with dual electric pumps per propeller in late 1989. ([source](https://www.youtube.com/watch?v=ZK6fs-F--pk))

### `SHIP-109` — wood_core_wet_slip_degradation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a wood-core stringer or plywood-transom boat in a wet saltwater slip without strict bilge drainage maintenance, and DO NOT assume saltwater prevents fungal wood rot.
- **WHEN:** When storing or operating production fiberglass boats built with marine plywood or wood-core stringers and transoms in coastal wet slips.
- **WHY:** While saltwater slightly slows fungal decay, rainwater and bilge condensation supply the freshwater that fuels fungal rot inside wood cores whenever bilge drainage backs up or a penetration leaks, destroying stringer/transom strength while the outer fiberglass shell still looks intact.
- **PROOF:** Open Tides inspection of a wet-slipped Tampa Bay Sea Hunt Ultra 254 (wood-core stringers/transom) showed 14%–17% moisture and soft stringers, corroborated by Open Tides' breakdown of wood-core rot mechanisms noting rainwater and condensation drive fungal rot even in saltwater slips. ([source](https://www.youtube.com/watch?v=2eUqMhSjve4))

### `SHIP-145` — submarine_battery_isolation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume electrically isolating a seawater-flooded submarine battery bank and running on a split circuit eliminates delayed hydrogen explosion risk
- **WHEN:** Continuing submerged transit after disconnecting a saltwater-contaminated high-capacity storage battery section via main bus breakers
- **WHY:** Individual flooded cells remain electrochemically active internally across conductive brine paths, continuously outgassing hydrogen into the isolated, unventilated well until a local arc ignites it.
- **PROOF:** Official reporting on the 2017 loss of ARA San Juan notes snorkel seawater ingress into Battery Tank No. 3 caused a short-circuit and smoke; after isolating that bank to operate on a split circuit, continuing electrochemical hydrogen buildup is linked to the fatal internal explosion. ([source](https://www.arabnews.com/world/argentina-water-caused-battery-to-short-circuit-1200396))

### `SHIP-147` — bulkhead_cable_penetrations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a bolted multi-cable transit or stuffing gland prevents progressive flooding when stranded cable conductors are unpotted on the wet side
- **WHEN:** Routing multi-core electrical cables through watertight bulkheads or pressure-hull boundaries subject to sustained flooding head
- **WHY:** External elastomeric seals only grip the outer jacket; once a jacket is breached in a flooded space, hydrostatic pressure forces water through interstitial conductor strands directly into distant dry switchboards.
- **PROOF:** The DMAIB investigation into the Emma Mærsk stern flooding and US Navy damage reports established that unsealed transits fail under hydrostatic backpressure while water wicks longitudinally inside stranded cable cores past intact bulkhead glands into dry compartments. ([source](https://cdn1.gopublic.dk/dmaib/media/8645/emma-maersk-flooding-of-engine-room-on-1-february-2013.pdf))

### `SHIP-166` — dynamic_positioning_common_mode_failure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a single unmonitored redundant communication bus (RBUS) hardware or earthing fault in a DP control cabinet to silently freeze I/O modules into a simultaneous zero-thrust failsafe across all redundant DP computers.
- **WHEN:** When conducting saturation or air diving operations from an IMO Class 2 or Class 3 Dynamically Positioned (DP) dive support vessel.
- **WHY:** A jammed field bus coupled with ungrounded cabinet shields or loose fuses blocks gyro-ready, position-reference, and environmental inputs simultaneously across redundant controllers; modules drop into zero-thrust failsafe while the vessel drifts downwind, turning diver umbilicals into anchor tethers against seabed templates.
- **PROOF:** IMCA SF 02/13 (Nov 29, 2013) on the Sept 18, 2012 DSV Bibby Topaz incident at 90 m depth: DPC-3 cabinet RBUS jamming (with loose fuse and missing hull/instrument earthing) dropped thrusters to zero thrust, causing a 240 m drift-off in 7 bft wind / 4 m seas that snagged and severed a diver's 27 m umbilical. ([source](https://www.imca-int.com/resources/safety/safety-flashes/0213-serious-dp-diving-incident/))

### `SHIP-174` — propulsion_automation_interlocks (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure slow-speed main propulsion engines with a 6-second low cooling-water pressure shutdown during transient electrical blackouts
- **WHEN:** When auxiliary jacket cooling-water pumps depend on an electrically fed low-voltage bus without shaft-driven backup or sub-6-second automatic power failover
- **WHY:** An LV blackout immediately stops electric cooling pumps; if the engine safety system initiates a low-cooling-water shutdown within 6 seconds unless overridden at the active control station, main propulsion trips before power can recover, requiring a manual stop-lever reset and sequential pump restart while drifting.
- **PROOF:** MV Dali (2024, NTSB MIR-25-40): Built to GL rules later adapted under ABS, the 55,626-hp Hyundai-MAN B&W 9S90ME-C9.2 had a 6-second cancellable low-cooling-water pressure shutdown; when the initial LV blackout stopped cooling pumps, the bridge failed to override within 6 seconds, killing propulsion 200 feet from Pier 17. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-176` — emergency_generator_start_interlocks (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gate emergency diesel generator (EDG) cranking solely on an electromechanical radiator louver damper limit switch confirming full-open position
- **WHEN:** When designing or verifying IMO Rule 43 emergency generator auto-start sequences required to energize essential navigation and steering buses within 45 seconds
- **WHY:** Any mechanical binding, sluggish actuator, or limit-switch contact delay in the radiator ventilation louver blocks the EDG start relay indefinitely before cranking begins, silently breaching the 45-second statutory recovery window during an underway blackout.
- **PROOF:** MV Dali (2024, NTSB MIR-25-40): Although tested within 12 hours before departure, the EDG took 70 seconds to start and connect (01:26:10) after the initial blackout—exceeding the 45-second IMO Rule 43 mandate—because the radiator damper actuator limit switch failed to indicate open on time. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-179` — cargo_securing_piping_protection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route unprotected below-waterline sea-chest or fire-main suction piping inside Ro/Ro vehicle holds secured only by shared athwartships chains
- **WHEN:** When water on a steel Ro/Ro vehicle deck lowers tire-to-deck friction and vehicles are chained to a common cross-deck line rather than tensioned at all four corners
- **WHY:** One sliding vehicle transfers load down the shared chain and breaks adjacent lashings; loose floating vehicles then strike unprotected below-waterline seawater piping, creating an unisolable ~2,600 gpm hull-side breach that cannot be stopped by a normally closed skin valve and overwhelms bilge pumps.
- **PROOF:** SS El Faro (2015, NTSB MAR-17/01): Hold 3 automobiles were attached to shared chains rather than tensioned individually to deck D-rings; after water entered an open 2nd-deck scuttle, loose cars ("gear adrift" at 05:44) ruptured the unprotected 6-inch emergency fire pump suction 22 ft below the waterline, flooding ~600 long tons/hr (~2,600 gpm) vs <850 gpm bilge capacity. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-180` — ro_ro_stability_free_surface (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exclude cargo-hold ventilation closures from intact or damage stability downflooding points if the vessel's Certificate of Inspection requires them open at sea
- **WHEN:** When transporting fueled vehicles in closed Ro/Ro holds where manually operated ventilation closures are labeled solely as "fire dampers" rather than flooding controls
- **WHY:** Stability booklets assume the dampers are closed when computing righting energy, while operational COIs prohibit closing them at sea; crews never close them in heavy weather or list, so once list and hold flooding lower freeboard, seawater pours directly down the open trunks.
- **PROOF:** SS El Faro (2015, NTSB MAR-17/01): El Faro's COI mandated supply fans and natural exhaust dampers stay open at sea for car gasoline-vapor dilution, while stability/load-line assessments excluded them as downflooding points because manual "fire damper–cargo spaces" closures existed; left open throughout, submerged vents caused fatal port-side downflooding. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-185` — submarine_pneumatic_emergency_blow (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER validate high-pressure emergency ballast-blow reducers solely at reduced dockside bank pressures or leave temporary commissioning strainers upstream of orifices
- **WHEN:** When transitioning submarine main ballast tank (MBT) air banks from 3000 psi to 4500 psi through reducing valves, or testing blow lines at 500–1000 psi dockside.
- **WHY:** Conical debris strainers backed by 1/4-inch orifices survive low-pressure dockside tests (500–1000 psi) and routine 3000 psi service, but collapse inward under full 4500 psi emergency flow, triggering Joule-Thomson adiabatic cooling that freezes entrained moisture into solid ice plugs and chokes over 90% of deballasting airflow into intermittent bursts.
- **PROOF:** USS Thresher (SSN-593, April 10, 1963) transmitted "attempting to blow" as SOSUS recorded intermittent air bursts; subsequent 4500 psi dockside blow tests on sister ship USS Tinosa by the Court of Inquiry depleted banks by only ~400 psi (to ~4100 psi) over 6 minutes—<10% of expected deballasting—because undocumented Marotta Valve Company conical strainers collapsed and iced solid, whereas earlier 500 psi and 1000 psi Tinosa tests showed only nominal ~1 psi MBT back pressure. ([source](https://archive.navalsubleague.org/2018/observations-related-to-the-loss-of-uss-thresher-ssn-693-on-10-april-1963))

### `SHIP-186` — naval_reactor_scram_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mandate automatic local main-turbine inlet trips and a 20–30 minute scram-recovery lockout that blocks immediate decay-heat propulsion during deep-submergence flooding
- **WHEN:** When saltwater piping leaks short-circuit electrical panels during deep-dive trials and trigger an automatic reactor scram while the submarine is negatively buoyant.
- **WHY:** If engine-room watchstanders must locally trip main turbine inlet valves and cannot draw steam from reactor decay heat until completing a 20–30 minute full scram recovery, the commanding officer loses dynamic Full Bell propeller drive toward the surface precisely when main ballast blow capacity is degraded or disabled.
- **PROOF:** During USS Thresher's April 10, 1963 deep dive, an early reactor scram deprived the ship of propeller thrust while local scram rules required tripping main turbine inlet valves for 20–30 minutes; post-loss trials on sister ship USS Tinosa proved reactor decay heat could sustain several minutes of emergency propulsion, prompting Naval Reactors to change the procedure. ([source](https://archive.navalsubleague.org/2018/observations-related-to-the-loss-of-uss-thresher-ssn-693-on-10-april-1963))

### `SHIP-139` — demurrage_time_bar_timezone (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER log completion-of-discharge timestamps or count 30-day/90-day charterparty demurrage claim deadlines using your trading desk's home time zone or UTC.
- **WHEN:** Submitting or defending tanker demurrage claims under Shellvoy 5/6 or similar strict-documentation voyage charterparty time-bar clauses.
- **WHY:** Standard Shellvoy Clause 15 clauses completely extinguish demurrage liability if full supporting documents (NOR, time sheets, pumping logs) arrive even one day late. English High Court precedent holds that the completion-of-discharge trigger date is governed by the discharge port's local time zone, silently shifting the calendar cutoff earlier than UTC or office time.
- **PROOF:** Euronav NV v Repsol Trading SA (The "Maria") [2021] EWHC 2565 (Comm): English High Court ruled completion of discharge is determined by the discharge port's local time zone (California), shifting the 30-day/90-day Shellvoy time-bar calculation. ([source](https://www.ukdefence.com/knowledge/news/october-2021-the-maria-calculating-demurrage-time-bars-and-the-applicable-time-zone/))

### `SHIP-150` — electrical_blackout_cascade (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER seat wire-label banding sleeves onto or adjacent to metal ferrules inside spring-clip terminal blocks for safety-critical control loops
- **WHEN:** Wiring marine switchboard undervoltage release (UVR) and breaker control circuits exposed to continuous propulsion and auxiliary diesel vibration
- **WHY:** An enlarged sleeve diameter prevents the ferrule from locking deep inside the spring-clip cage, passing static continuity checks in port until engine vibration intermittently opens the UVR holding circuit and trips primary power breakers simultaneously.
- **PROOF:** NTSB MIR-25-40 (DCA24MM031, March 26, 2024): MV Dali lost electrical power approaching Baltimore's Francis Scott Key Bridge after improper wire-label banding on a wire ferrule prevented full seating in a spring-clip terminal block, causing vibration-induced open-circuiting of an undervoltage release (UVR) loop that tripped main supply breakers. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-151` — fuel_system_redundancy (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a maintenance fuel flushing pump lacking redundancy or automatic restart as an online service pump for propulsion or generator diesels
- **WHEN:** Configuring auxiliary diesel generator fuel supply lines during restricted-waterway or pilotage transits where blackout recovery seconds determine allision risk
- **WHY:** Even after main bus power or emergency generators recover, a non-auto-restarting flushing pump remains latched off, starving recovering online generators of fuel pressure and converting a recoverable transient blackout into an unrecoverable propulsion and steering outage.
- **PROOF:** NTSB MIR-25-40 (March 26, 2024): MV Dali crew used a low-capacity maintenance fuel flushing pump without redundancy or auto-restart to feed online diesel generators DG3 and DG4; when the initial blackout stopped the pump, fuel pressure collapse tripped the generators into a second catastrophic blackout before Pier 17 impact. ([source](https://www.ntsb.gov/investigations/Documents/Board%20Summary%20Contact%20of%20Containership%20Dali%20with%20Francis%20Scott%20Key%20Bridge.pdf))

### `SHIP-152` — weather_routing_latency (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on graphical third-party weather-routing overlays for storm avoidance without accounting for cumulative model-generation and satellite download latency
- **WHEN:** Routing vessels near intensifying tropical cyclones using graphical onboard routing software fed by asynchronous offshore email files
- **WHY:** Clean graphical tracks obscure end-to-end data staleness; compounding forecast production lag and shipboard polling delays can place a vessel across a storm's actual recurving eye wall even as stale charts project safe clearance.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, October 1, 2015): Bon Voyage System (BVS) cyclone data carried an inherent ~6-hour generation lag plus a 5h43m download delay (emailed Sept 30 at 23:02, downloaded Oct 1 at 04:45), leaving the graphical plot ~12 hours stale while fresher NHC text advisories arrived via Sat-C. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-157` — integrated_bridge_control_transfer (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engage backup manual steering mode as a precaution on networked touchscreen bridges, or misread zeroed rudder angle as mechanical steering loss.
- **WHEN:** Operating IBNS in backup manual mode when another watchstander touches a station transfer control and active rudders snap to 0 degrees without any audible alarm.
- **WHY:** Backup manual mode allows unilateral station takeover without handoff confirmation and snaps rudders to the gaining station's wheel—or 0° if wheel-less—emitting zero loss-of-steering alarm; misinterpreting the override-to-manual button as aft-steering transfer delays recovery for minutes.
- **PROOF:** NTSB/MAR-19/01 (USS John S. McCain, 2019): at 05:20:39 steering shifted unilaterally from helm (3° starboard) to wheel-less lee helm in computer-assisted mode, zeroing rudders without alarm; helmsman shunned the emergency-override-to-manual button for >2 min as heading swung 13.3° port. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1901.pdf))

### `SHIP-159` — marine_machinery_flooding_stability (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER induce a deliberate opposite heel by turning across storm winds or shifting ballast when main engine sump oil sits near low-end operating height.
- **WHEN:** Investigating starboard cargo-hold flooding by swinging heading 60° to port to put storm wind on the starboard beam while main lube oil sump level is ~25–26 inches.
- **WHY:** When the main lube-oil pump suction bellmouth is offset laterally in the sump (e.g., 22 inches starboard of centerline, 10 inches off bottom), reversing into a sustained port list uncovers the bellmouth, inducts air, trips the low-oil-pressure steam cutoff, and kills propulsion.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, 2017): Section 2.4.1 showed sump oil kept at 26 inches with the suction bellmouth 22 inches starboard of centerline lost suction when the captain turned ~60° port at 0552 to inspect a starboard scuttle, tripping main propulsion off around 18° port list. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-172` — electrical_switchgear_protection (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place heat-shrink wire-label banding over the insulated collar of a crimp ferrule inserted into a spring-clamp terminal block
- **WHEN:** When terminating high-voltage switchboard undervoltage-release (UVR) control circuits subject to shipboard vibration or infrequent transformer switching
- **WHY:** The label sleeve enlarges the ferrule collar circumference, preventing full seating past the spring-clamp gate; the ferrule tip rests on the outer gate face, passing continuity checks until vibration breaks the 110V DC UVR circuit and trips the breaker silently with no PMS abnormality alarm (mimicking a manual open command).
- **PROOF:** MV Dali (2024, NTSB MIR-25-40): Wire 1's label band covered its blue ferrule collar in WAGO 280-681 Terminal Block 381, backed out under vibration after TR1 sat unused for 7+ months, de-energized HR1's 110V DC UVR, and caused the 01:25 LV blackout with zero ACONIS/PMS alarms prior to striking the Francis Scott Key Bridge. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-183` — ro_ro_stability_free_surface (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on full opposite rudder to arrest a sheer once free-surface flooding on a wide vehicle deck induces a severe (>15°–30°) heel
- **WHEN:** When a multi-screw, shallow-water Ro/Ro ferry develops a rapid 15°–30° port list while running at high combinator pitch settings
- **WHY:** Severe heel deeply immerses the low-side propeller (continuing full thrust) while lifting the high-side propeller and rudder partially out of the water, generating an asymmetric yaw torque toward the high side that overpowers hard-over helm and whips the capsizing vessel onto a reciprocal heading.
- **PROOF:** Herald of Free Enterprise (1987, UK Sheen Report Appendix IV): BMT simulations and 3.397 m Feltham model tests confirmed strong port-heel to starboard-yaw coupling; with the port screw deeply immersed and the starboard screw/rudder emerging, the helmsman could not check the starboard turn even with full port helm, resting on reciprocal heading 136°. ([source](https://assets.publishing.service.gov.uk/media/54c1704ce5274a15b6000025/FormalInvestigation_HeraldofFreeEnterprise-MSA1894.pdf))

### `SHIP-051` — tug_assist_channel_maneuvering (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER put an assisted ship at full speed ahead with hard-starboard helm near a channel mud bank while a low-freeboard tug is tethered alongside by a high bow line.
- **WHEN:** When executing a sharp channel turn (e.g., 7 knots through the water) with an assisting tug (~1 ft freeboard) whose bow line is secured to the ship's deck above the tug's starboard beam.
- **WHY:** Striking the mud bank forces the tug's rudder and steering gear beyond normal stops and slows it as its propeller digs into the bank, while the ship's momentum drags the tug sideways through the turn by its high-mounted bow line, inducing a heavy port list, flooding over the minimal freeboard, and capsizing.
- **PROOF:** In re Marina Mercante Nicaraguense, S.A., 2d Cir. (1966) — M/V El Salvador's 7-knot hard-starboard turn in Port Elizabeth Channel drove Tug Russell 18 into a mud bank, killing three crewmen. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-052` — towline_emergency_release_stability (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on cutting the securing line after an assisting tug has already developed a heavy list and begun taking water over a minimal freeboard.
- **WHEN:** When a tethered harbor tug with roughly one foot of freeboard is heeled sharply during an assisted vessel's turn and starts shipping water over its deck.
- **WHY:** Once bank-induced rudder jamming and lateral towline drag heel the tug past its low freeboard and flood the deck, reserve righting stability is already compromised; severing the securing line does not arrest the roll and the tug capsizes rapidly, trapping crew aboard.
- **PROOF:** In re Marina Mercante Nicaraguense, S.A., 2d Cir. (1966) — after Tug Russell 18 took water under a heavy port list, cutting the line to M/V El Salvador was immediately followed by quick capsizing, trapping one crewman and drowning two others. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-079` — narrow_channel_hydrodynamics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER hug the far-to-starboard bank of a narrow ship channel at speed during a port-to-port passing with an oncoming vessel.
- **WHEN:** Navigating a vessel at 10-12 knots through a ~400-foot-wide ship channel under Inland Rules during an agreed one-whistle passing with an 11-knot oncoming ship.
- **WHY:** Running too close to the channel edge makes the vessel acutely susceptible to the oncoming ship's bow wave, triggering sudden loss of steering control and a port sheer across the centerline into the passing vessel's midship, resulting in joint collision fault.
- **PROOF:** Stolt Achievement, Ltd. v. Lindholm (5th Cir. 2006) — dredge B.E. LINDHOLM accelerating to 10-12 knots along the far starboard side of the 400-ft Houston Ship Channel lost control from STOLT ACHIEVEMENT's bow wave, sheered to port across the centerline, and struck STOLT ACHIEVEMENT midship. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-148` — free_surface_firefighting (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT pump high-volume firefighting water into upper unbaffled decks faster than overboard scupper drainage can clear it
- **WHEN:** Deploying boundary-cooling hoses, fixed deluge sprinklers, or shoreside fireboat streams onto wide hangar, vehicle, or superstructure decks
- **WHY:** Free-surface moment scales with the cube of compartment width; pooling water high in the hull simultaneously raises the center of gravity and induces a massive virtual GM loss that flips the vessel.
- **PROOF:** Accident investigations and IMO/SHK free-surface modeling (including MV Estonia wide-deck sloshing and SS Normandie upper-deck firefighting water accumulation) prove thin uncompartmentalized water sheets erase transverse metacentric height (GM) and cause rapid capsizing. ([source](https://shk.se/download/18.4687375319b230b9ea9a7/1765884979411/S-200_20%20ESTONIA%20-%20MV%20ESTONIA%20Final%20Report%20-%20ONLINE2.pdf))

### `SHIP-041` — maritime_wrongful_death_damages (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on loss-of-society damages for surviving nondependent parents or siblings in a maritime wrongful-death suit on state territorial waters.
- **WHEN:** When a decedent with no surviving spouse or issue dies on state territorial navigable waters and was not residing with the claimant parents or siblings at death.
- **WHY:** General maritime wrongful-death law bars surviving, nondependent parents and siblings who did not live with the decedent from recovering loss-of-society damages when no spouse or issue survives, causing those claims to fail on motions to dismiss or summary judgment.
- **PROOF:** Truehart v. Blandon, 672 F. Supp. 929 (E.D. La. 1987) (claims dismissed and certified under 28 U.S.C. § 1292(b) after fatal Hatteras yacht accident on Lake Pontchartrain). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-042` — maritime_crew_wage_contracts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a maritime hiring quoted at a monthly wage rate without a specified term as guaranteeing advance discharge notice or a full month's pay.
- **WHEN:** When a scow captain, vessel engineer, or mariner is hired for an indefinite duration at a monthly rate (e.g., $50/month) without proof of a settled port custom.
- **WHY:** Absent proof of a settled usage or custom of the port, an indefinite maritime employment at a monthly wage rate is terminable at any time—either during or at the end of a month—without prior notice, capping wage recovery strictly to the days actually served.
- **PROOF:** Razukas v. New York Trap Rock Co. (D.N.J. 1918), adopting The Rescue (116 F. 380), The Pacific (18 F. 703), and The Pokanoket (156 F. 241) for New York Harbor scow employment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-045` — vessel_ownership_veil_and_privity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume vesting legal vessel title in a corporation insulates the de facto individual operator from personal privity-and-knowledge findings in limitation proceedings.
- **WHEN:** When an individual acts as the de facto, equitable, and true owner of a vessel whose formal legal title is held by a corporate entity.
- **WHY:** Admiralty courts can pierce nominal corporate title to treat the controlling individual as the de facto and equitable owner, imputing his operational privity and knowledge regarding crew and safety omissions directly to defeat limitation of liability.
- **PROOF:** District Court ownership and privity ruling recounted in Admiral Towing Co. v. Woolen, 290 F.2d 641 (9th Cir. 1961) (Walter B. Martinson held de facto/equitable owner despite corporate title in Admiral Towing Co.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-046` — limitation_of_liability_pleasure_craft (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on the federal Limitation of Liability Act to cap corporate or owner exposure for collisions involving small recreational pleasure boats.
- **WHEN:** When a corporate or private owner petitions under the Limitation Act to cap injury claims arising from a pleasure boat or recreational pontoon collision.
- **WHY:** Because the 19th-century Limitation of Liability Act was enacted to aid the commercial merchant marine rather than recreational watercraft, courts reject petitions covering pleasure boats such as company-owned recreational pontoons as outside the statute and a gross miscarriage of justice.
- **PROOF:** Baldassano v. Larsen, 580 F. Supp. 415 (D. Minn. 1984) (rejecting Union Oil's limitation petition after collision between its 28-foot recreational pontoon boat and a 20-foot speedboat on Rainy Lake). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-047` — sovereign_immunity_admiralty_extension (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file an admiralty suit against the United States for vessel-caused land damage or injury without first submitting an administrative claim six months in advance.
- **WHEN:** When suing the United States under the Extension of Admiralty Jurisdiction Act (Public Law 695) for personal injury or property damage on land caused by a vessel on navigable waters.
- **WHY:** The concluding statutory mandate of Public Law 695 requires filing a formal claim with the responsible government agency six months prior to instituting suit against the United States, exposing any suit filed without that six-month pre-suit claim to jurisdictional dismissal.
- **PROOF:** Henz v. United States (N.D. Cal. 1949) (construing Public Law 695, 80th Congress, Extension of Admiralty Jurisdiction Act six-month claim requirement). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-053` — limitation_fund_indemnification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a mutually liable tug owner can shift crew-death exposure via cross-indemnification or recover tug hull damage from the assisted ship.
- **WHEN:** In admiralty limitation proceedings following a fatal tug-assist capsizing where both the tug owner and assisted-vessel owner are held jointly liable.
- **WHY:** Death claimants can be awarded sequential satisfaction—first exhausting the tug's smaller limitation fund ($70,000) before drawing the remainder of a $406,175 aggregate award from the ship's larger fund ($535,172)—while the court dismisses mutual indemnification claims and denies the tug owner's vessel-damage claim.
- **PROOF:** In re Marina Mercante Nicaraguense, S.A., 2d Cir. (1966) (aff'g 248 F. Supp. 15) — death claims tapped Tug Russell 18's $70,000 fund first and M/V El Salvador's $535,172 fund second, with mutual indemnification dismissed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-057` — cogsa_unseaworthiness_due_diligence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat unseaworthiness alone as strict grounds for carrier cargo-loss liability under COGSA-equivalent bills of lading without proving lack of carrier due diligence.
- **WHEN:** When litigating cargo jettison or delay losses from a stranding under bills incorporating the Canadian Water Carriage of Goods Act, 1936 or US COGSA (46 U.S.C. §§ 1300–1315).
- **WHY:** Article IV, sub. 1 shields both the carrier and the ship from liability for loss or damage arising from unseaworthiness unless the cargo claimant establishes that it was caused by want of due diligence on the carrier's part to make the ship seaworthy and properly manned, equipped, and supplied.
- **PROOF:** Waterman v. Aakre, 122 F.2d 469 (2d Cir. 1941) — quoting Canadian Water Carriage of Goods Act, 1936 Art. IV, sub. 1 (identical in material respects to 46 U.S.C.A. §§ 1300–1315) in Bay of Fundy stranding cargo litigation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-074` — unmanned_barge_in_rem_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect an oncoming vessel's last-second slow-ahead and hard-left helm order upon sighting a towed barge in fog to shift proximate or contributory fault away from a negligent tug.
- **WHEN:** Litigating a fog collision between an oncoming powered ship and an unmanned towed barge whose tug negligently operated the flotilla with an unshortened 1,200-foot hawser.
- **WHY:** When a tug's negligent tow operation causes an unmanned barge to suddenly appear ahead of an oncoming ship in fog, the court can dismiss cross-libels between the ship and the unmanned barge, reject fault-shifting based on the ship's emergency last-moment maneuver, and impose 100% of both vessels' damages on the tug.
- **PROOF:** White Stack Towing Corp. v. Bethlehem Steel Co. (4th Cir., June 1, 1960): although tug owner White Stack argued M/S Bornholm's pilot's slow-ahead and hard-left orders moments before impact caused or contributed to hitting unmanned barge Bethcoal No. 1, the district court dismissed libels between ship and barge and held the tug solely liable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-077` — admiralty_joint_several_secondary_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a one-third primary fault split across three concurrently negligent vessel interests as a hard ceiling on your payout in admiralty collision litigation.
- **WHEN:** Three distinct maritime interests—such as an assisted shipowner, an assisting tug owner, and a docking-pilot towing company—commit concurrent negligent acts (docking pilot negligence plus independent crew negligence on both vessels) that sink a third party's barge.
- **WHY:** Admiralty decrees imposing equal primary liability shares (one-third each) can simultaneously impose joint and several liability across all three respondents, authorizing the injured libelant to enforce an insolvent respondent's uncollected share directly against the remaining solvent respondents.
- **PROOF:** Pennsylvania Railroad v. Beatrice (2d Cir., Feb. 15, 1960; aff'g 161 F. Supp. 136): Judge Levet apportioned primary liability one-third each among Beatrice/Bull, Gillen/Gillen's Sons, and Dalzell, but held all three jointly and severally liable with a right for the libelant to collect any unpaid share from the other respondents. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-081` — jones_act_vs_seaworthiness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a jury finding that a barge is physically seaworthy shields the maritime employer from majority Jones Act negligence liability.
- **WHEN:** Evaluating tort exposure or defending multi-vessel cargo-transfer operations where a crewmember is injured during line release with a third-party tug.
- **WHY:** Jones Act operational negligence and vessel unseaworthiness are independent legal grounds; even when the barge's physical hull and gear are judged seaworthy, unsafe crew supervision or line-release coordination with an adjacent tug still yields majority employer fault.
- **PROOF:** Simeon v. T. Smith & Son, Inc. (5th Cir. 1988) — jury explicitly found derrick barge PENNY seaworthy yet still assessed 58% Jones Act negligence against owner T. Smith & Son, Inc. over a premature mooring-line towing injury. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-085` — maritime_wrongful_death_damages (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on state wrongful death damages—child companionship, consortium, and full future earnings—remaining unchallenged after a Limitation of Liability filing.
- **WHEN:** Calculating or litigating wrongful death recoveries for maritime fatalities (including juveniles and spouses) originally filed as negligence actions in state court.
- **WHY:** Vessel owners and demise charterers can petition for federal Exoneration from or Limitation of Liability and assert general maritime law and federal statutes like DOHSA (46 U.S.C. § 761), which permit a much smaller quantum of damages than expansive state wrongful death statutes.
- **PROOF:** In Re Complaint of American Commercial Lines, Inc. (E.D. Ky. 1973, 366 F. Supp. 134) — after state-court negligence suits invoked Kentucky Wrongful Death Statutes (K.R.S. 411.130, 411.135, 411.145) for juvenile and spouse fatalities, barge lines sought Limitation of Liability to apply general maritime law and DOHSA (46 U.S.C. § 761). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-086` — vessel_watertight_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave portholes or overhead decks above interior crew stairways non-watertight, even when routine maintenance reflects no provable negligence.
- **WHEN:** Operating vessels with portholes and weather decks positioned directly above interior crew access stairways such as lounge-to-galley steps.
- **WHY:** Water seeping through non-watertight portholes and decks accumulates on interior steps, causing severe slip-and-fall spinal injuries and exposing the vessel owner to strict unseaworthiness liability even where a jury expressly finds zero negligence.
- **PROOF:** McAllister v. Magnolia Petroleum Co. (U.S. 1958) — jury returned special verdicts that non-watertight portholes and deck above the lounge-to-galley stairs allowed water to accumulate and caused a seaman's fall and ruptured discs, even though the defects were not due to owner negligence. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-087` — maritime_limitations_pleading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait up to the three-year Jones Act deadline to file a joined general maritime unseaworthiness claim in a state court with a shorter two-year statute of limitations.
- **WHEN:** Bringing a seaman's personal-injury suit in state court that joins general maritime unseaworthiness with Jones Act negligence more than two years after the incident.
- **WHY:** Filing beyond a forum state's two-year personal-injury limitations window gives defendants a threshold statute-of-limitations and laches defense against the joined unseaworthiness count—the very count that survives a finding of no Jones Act negligence—forcing protracted appellate litigation.
- **PROOF:** McAllister v. Magnolia Petroleum Co. (U.S. 1958) — seaman injured Oct 19, 1950 waited until Aug 27, 1953 to file joined Jones Act and unseaworthiness claims in Dallas County, Texas, triggering a two-year state statute-of-limitations and laches bar defense litigated to the U.S. Supreme Court. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-091` — pot_fishing_topside_icing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underestimate ice buildup on crab pot vessels carrying high deck stacks in freezing temperatures and high seas.
- **WHEN:** When operating pot-fishing vessels with crab pots stacked up to bridge height in freezing Alaskan waters and heavy seas.
- **WHY:** Topside ice accumulation adds uncompensated weight onto an already high center of gravity from bridge-high crab pot stacks, eroding vessel stability with deadly speed even under veteran captains.
- **PROOF:** Brick Immortar on FV Scandies Rose (130-ft crabber lost Dec 2019 under 45-year veteran Captain Gary Cobban Jr.), identifying ice buildup as an often underestimated silent killer on pot-fishing decks. ([source](https://www.youtube.com/watch?v=KFevuP5ua_8))

### `SHIP-094` — successive_hull_conversions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stack successive capacity-expanding hull conversions and thousands of tons of fixed iron-ore ballast onto an aging Ro-Ro hull.
- **WHEN:** When repeatedly reconfiguring an older trailership across decades—first with mid-body inserts and spar decks, then with reinforced LO-LO container decks.
- **WHY:** Each conversion adds heavy structural foundations and higher cargo weight, requiring ever-larger amounts of fixed bottom ballast (1,830 tons then another 4,875 tons) that increases draft, shrinks freeboard, and degrades righting behavior.
- **PROOF:** Brick Immortar on SS El Faro: converted in 1992 with a mid-body insert, spar deck, and 1,830 tons of iron-ore ballast, then converted again in 2006 for LO-LO containers with another 4,875 tons of iron ore. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-104` — osv_to_bering_trawler_conversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT convert a Gulf-of-Mexico-engineered offshore supply vessel hull into a multi-deck enclosed factory trawler for Bering Sea service.
- **WHEN:** When razing an offshore supply vessel to the main deck to enclose factory spaces and add two-deck-higher shell plating and wider accommodations.
- **WHY:** Supply ship hulls built for low-profile Gulf of Mexico oilfield support are engineered for vastly milder conditions and open aft decks, creating severe structural and environmental mismatch when rebuilt top-heavy for Bering Sea trawling.
- **PROOF:** Brick Immortar on FV Alaska Ranger (USCG/NTSB reports): built in 1973 in Louisiana for Gulf of Mexico supply work and converted in 1989 with enclosed factory decks, wider house, and 2-deck-higher shell plating for Bering Sea fishing. ([source](https://www.youtube.com/watch?v=ZK6fs-F--pk))

### `SHIP-107` — fiberglass_hull_moisture_inspection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT make an offer on a used fiberglass boat before running a moisture meter across the entire hull bottom, transom, and stringers, and NEVER proceed without a marine surveyor if readings exceed 12% (or 15% for active intrusion).
- **WHEN:** When inspecting any used fiberglass boat prior to submitting a purchase offer, especially hulls kept in saltwater wet slips.
- **WHY:** Clean exterior gelcoat masks subsurface water saturation inside transoms and stringers, so skipping quantitative moisture mapping (>12% elevated, >15% active intrusion) leaves the buyer inheriting hidden delamination and a $6,000–$10,000+ structural rebonding bill.
- **PROOF:** Open Tides destructive tear-down of a wet-slipped 2021 Sea Hunt Ultra 254 (<60 engine hours) revealed 14%–17% transom/stringer moisture and early wood-core stringer softness requiring $6,000–$10,000+ in repairs despite clean gelcoat; Open Tides specifies <8% as dry, >12% as elevated requiring a surveyor, and >15% as active intrusion. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-111` — bilge_plumbing_and_drain_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conclude a pre-purchase inspection without pulling the bilge access panels to trace where every fish box and compartment drain line actually terminates—and DO NOT route drains into the bilge cavity instead of overboard.
- **WHEN:** During factory rigging checks, refits, or pre-purchase surveys of production center-console and offshore fishing boats.
- **WHY:** Misdirected fish box or locker drains dump washdown water directly into the bilge every time the boat is cleaned, creating chronic standing moisture that corrodes bilge pump housings, rust-stains liners, and accelerates every moisture-driven failure mode simultaneously.
- **PROOF:** Open Tides tear-down of a one-owner 47-hour 2021 Robalo R242 found forward fish box drain lines terminating inside the bilge rather than overboard, causing 3 years of chronic bilge pump housing corrosion and rust staining across the liner. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-119` — osmotic_blistering_resin_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT laminate or specify an offshore saltwater hull bottom with standard polyester resin alone when long-term resistance to osmotic blistering is required; use 100% vinyl ester resin or a vinyl ester barrier coat.
- **WHEN:** When evaluating hull laminate schedules for saltwater wet-slipped boats or specifying fiberglass layups below the waterline.
- **WHY:** Standard polyester resin permits water molecules to permeate the resin-to-glass interface during prolonged immersion, reacting with uncured solubles to build osmotic pressure that blisters and weakens the outer structural laminate.
- **PROOF:** Open Tides structural analysis of Contender, Yellowfin, and Everglades hulls highlights that vinyl ester resin resists water absorption at the resin-to-glass interface and prevents osmotic blistering far better than standard polyester resin. ([source](https://www.youtube.com/watch?v=2eUqMhSjve4))

### `SHIP-132` — laminate_voids_and_stringer_encapsulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave structural stringer grids unencapsulated or rely on air-void-prone open hand lamination for high-load offshore hulls.
- **WHEN:** When laminating primary hull structures and bonding internal stringer grids on offshore sportfishing or motor yachts.
- **WHY:** Open hand lamination traps microscopic air voids that reduce laminate strength and retain moisture, while unencapsulated stringers expose structural edges and secondary bonds to bilge water intrusion and cyclic delamination.
- **PROOF:** Open Tides explains that Viking Yachts achieves 30-year structural durability by vacuum-infusing hulls to eliminate air voids left by open hand lamination, and separately infusing stringer grids that are bonded and fully encapsulated in fiberglass. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-134` — stern_deadrise_offshore_slamming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER choose or design an offshore planing hull whose deep-V deadrise flattens out at the stern if sustained heavy-sea structural longevity is required.
- **WHEN:** When evaluating or designing planing hulls intended to run at speed in 6-foot offshore seas and following swells over decades.
- **WHY:** Flattening deadrise toward the transom causes the stern to slam violently against wave energy in following seas instead of slicing through it, multiplying repetitive impact fatigue across every hull laminate bond over decades.
- **PROOF:** Open Tides documents that 1960s Bertram 31 hulls still fish the Gulf Stream today because C. Raymond Hunt carried full deep-V deadrise all the way back to the transom, avoiding the stern-slamming fatigue of production hulls that flatten aft. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-135` — fuel_tank_hull_interface_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave offshore fuel tanks mechanically isolated from the hull structure in a way that permits independent flex at the tank-to-hull interface.
- **WHEN:** When engineering or inspecting heavy fuel tank installations inside long-range offshore motor yachts.
- **WHY:** High-mass fuel tanks that flex independently from the hull under continuous offshore pounding concentrate cyclic shear and bending loads at mounting interfaces, causing fatigue cracking and structural failure over long-term sea service.
- **PROOF:** Open Tides details Maritimo's patented molded monocoque liner process where fuel tanks are glassed directly to the solid fiberglass hull to eliminate flex and fatigue cracking at the tank-to-hull interface under sustained offshore loads. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-140` — emissions_trading_forward_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price multi-year forward cruise voyages or charters in Europe without indexing ticket fares to escalating EU ETS, UK ETS, and FuelEU Maritime carbon allowance liabilities
- **WHEN:** Pricing long-dated cruise itineraries, expedition charters, or European port deployments 12–24 months ahead of sailing
- **WHY:** Cruises sell cabins up to two years before departure at fixed brochure prices, while EU ETS allowance obligations nearly double year-over-year and are surrendered in arrears. Failing to bake forward carbon-allowance curves into dynamic fare pricing or non-commissionable surcharges directly compresses voyage contribution margin.
- **PROOF:** Carnival Corporation's FY2025 10-K reports EU ETS compliance costs jumped to $91M in 2025 and are projected at ~$170M in 2026 as the surrender obligation ramps toward 100% of annual emissions, alongside FuelEU Maritime (effective Jan 2025) and UK national ETS expansion to domestic legs in July 2026. ([source](https://www.carnivalcorp.com/wp-content/uploads/2025/03/2025-Form-10-K_MA_final.pdf))

### `SHIP-141` — submersible_handling_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude surface towing, outdoor freezing thermal cycles, and LARS slamming from the fatigue budget of a composite submersible pressure hull
- **WHEN:** Transporting, storing, or recovering fiber-reinforced composite pressure vessels in sub-freezing marine air or open-ocean swell states
- **WHY:** Differential thermal contraction between resin matrix, fibers, and metal end-rings plus dynamic impact slamming opens micro-cracks and propagates existing delaminations even at 1 atm surface pressure.
- **PROOF:** The USCG Marine Board of Investigation on OceanGate Titan determined that prior hull delaminations were aggravated between dives by outdoor Newfoundland cold thermal cycling, North Atlantic surface-towing loads, and slamming against the Launch and Recovery System platform. ([source](https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/CG-5PC/INV/MBOIs/TITAN_7724663_MBIR_Redacted.pdf))

### `SHIP-142` — saturation_thermal_survival (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT size saturation diver emergency bailout endurance on breathing-gas duration alone without accounting for simultaneous hot-water heating loss in heliox
- **WHEN:** Specifying bailout bottles, umbilical redundancy, or bell-return rescue timelines for deep heliox saturation dives
- **WHY:** Dense helium-oxygen gas conducts body heat away far faster than air, inducing rapid hypothermic incapacitation and unconsciousness well before emergency gas cylinders run empty.
- **PROOF:** A 2012 North Sea dynamic-positioning drift-off umbilical severance at 90 msw documented in peer-reviewed hyperbaric literature showed that while bailout gas lasted 33 minutes, concurrent hot-water loss in high-conductivity heliox drives core hypothermia toward 27-28 C within ~30 minutes. ([source](https://pubmed.ncbi.nlm.nih.gov/35326931/))

### `SHIP-144` — submarine_battery_chemistry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat seawater intrusion into a lead-acid submarine battery compartment solely as an electrical short-circuit hazard without mitigating chlorine and hydrogen evolution
- **WHEN:** Designing submarine battery-well ventilation, bilge drainage, or damage-control entry doctrine for conventional diesel-electric lead-acid banks
- **WHY:** Sodium-chloride seawater reacts electrochemically with sulfuric acid and live DC buses to liberate dense chlorine gas that incapacitates unprotected crew while hydrogen accumulates to lower explosive limits.
- **PROOF:** Official investigations of USS Cochino (1949) and USS Bonefish (1988) documented seawater contacting live lead-acid battery wells simultaneously generating lethal toxic chlorine gas (Cl2) from chloride electrolysis and explosive hydrogen (H2) deflagrations inside confined compartments. ([source](https://archive.navalsubleague.org/1990/the-bonefish-fire-and-the-people-who-saved-the-ship))

### `SHIP-146` — submarine_piping_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use un-X-rayed silver-brazed socket joints on deep-submergence secondary seawater piping routed near propulsion switchboards
- **WHEN:** Specifying non-primary hull-pressure seawater lines inside submerged machinery compartments where spray can reach vital electrical buses
- **WHY:** Brazed socket joints hide partial-bond voids undetectable without radiography; a submergence-pressure pinhole sprays directly across unshielded panels, tripping propulsion power needed to drive the hull upward.
- **PROOF:** The USS Thresher (SSN-593) Court of Inquiry traced the loss sequence to a likely engine-room silver-braze piping failure spraying pressurized seawater onto electrical panels, triggering an automatic reactor scram and establishing the NAVSEA SUBSAFE full-penetration weld standard. ([source](https://archive.navalsubleague.org/2012/the-fatal-thresher-deep-dive-different-ocean-different-outcome))

### `SHIP-160` — marine_machinery_flooding_stability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on bilge pumps or unmonitored deck scuttles to contain ingress where unarmored below-waterline sea-suction piping runs inside vehicle holds.
- **WHEN:** Rolling in heavy seas with an unlogged open watertight deck scuttle above a vehicle hold housing an unprotected emergency fire pump 22 feet below the waterline.
- **WHY:** Initial ingress floats lashed vehicles off the deck; adrift vehicles act as battering rams that sever the 6-inch sea-suction pipe (~2,600 gpm), outstripping 850-gpm bilge pumps 3:1, sinking freeboard, and submerging cargo-hold ventilation baffles to trigger fatal downflooding.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, 2017): Section 2.4.2 calculated a severed 6-in fire pump inlet 22 ft below waterline admits ~600 long tons/hr (~2,600 gpm) vs 600–850 gpm bilge capacity, sinking freeboard until port cargo-hold ventilation trunks downflooded hold 3. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-162` — electrical_blackout_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute a non-auto-restarting fuel flushing pump for redundant diesel-generator service pumps, or leave standby HV breakers in Manual in channels.
- **WHEN:** Operating marine diesel generators on a single flushing pump to avoid stagnant/contaminated booster piping, with standby transformer breaker HR2 in Manual and EDG radiator dampers in series.
- **WHY:** After a blackout, a flushing pump requires manual restart two decks below the ECR while Manual HV breakers prevent 10-second TR2 auto-failover and a jammed radiator-damper limit switch blocks the 45-second EDG auto-start—causing a second fatal blackout as fuel pressure collapses.
- **PROOF:** NTSB/MIR-25-40 (MV Dali, 2025): 7-month flushing-pump workaround forced a manual restart two decks down (causing blackout #2), Manual HR1/HR2 cost 48 s vs 10 s auto-transfer, and an un-signaled EDG radiator damper limit switch delayed emergency bus power to 70 s (vs 45 s IMO limit). ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-163` — roro_watertight_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use "negative reporting" ("no deficiency reported means ready for sea") for watertight hull closures, or accelerate to full speed while trimmed by the head.
- **WHEN:** Departing a single-deck ramp berth with forward ballast tanks flooded for bow-down trim (0.75–0.83 m by head) when bow-door status relies on silence rather than positive bridge verification.
- **WHY:** Ambiguous handover plus negative reporting lets an asleep crewmember leave bow doors open; accelerating from 14 to 18 knots while bow-trimmed creates squat and a 2-meter bow wave over the spade, flooding an undivided car deck whose free-surface effect capsizes the ship within a minute.
- **PROOF:** UK DoT Court Report No. 8074 (MV Herald of Free Enterprise, 1987): Standing Order 01.09 negative reporting plus ambiguous Chief/Second Officer handover, 0.75–0.83 m bow trim, and Combinator 6 acceleration to 18 kt drove a ~2 m bow wave over G deck, capsizing the ferry (>90°, 193 fatalities). ([source](https://assets.publishing.service.gov.uk/media/54c1704ce5274a15b6000025/FormalInvestigation_HeraldofFreeEnterprise-MSA1894.pdf))

### `SHIP-164` — saturation_diving_hyperbaric_interlocks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit mechanical release of a diving-bell-to-trunk clamp unless differential-pressure interlocks confirm both trunk equalization to 1 atm and full latching of every adjacent habitat chamber door.
- **WHEN:** When transferring saturation divers between a pressurized diving bell and deck hyperbaric living chambers via a shared transfer trunk.
- **WHY:** Opening the bell clamp while the trunk remains at saturation pressure and a chamber hatch is unsealed vents the entire habitat from 9 atm to 1 atm in under a second, creating supersonic blast ejection forces and instantaneous blood boiling that denatures lipoprotein complexes and precipitates insoluble intravascular fat throughout cardiac chambers and liver vessels.
- **PROOF:** 1983 Byford Dolphin North Sea rig accident (Giertsen et al., Am J Forensic Med Pathol 1988, PMID 3381801): premature clamp release decompressed chambers from 9 atm to 1 atm instantly, fatally ejecting and mutilating one diver at the trunk door and killing three others in situ with denatured intravascular lipid precipitation. ([source](https://pubmed.ncbi.nlm.nih.gov/3381801/))

### `SHIP-173` — fuel_system_redundancy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route online diesel generator fuel supply through a maintenance flushing pump that lacks redundancy and automatic post-blackout restart
- **WHEN:** When modifying or operating multi-fuel generator fuel systems (such as post-scrubber retrofits or stagnant-fuel concerns) where crew bypass dedicated supply/booster pumps
- **WHY:** Unlike dedicated service and booster pumps wired for automatic restart when bus power returns, a maintenance flushing pump stays latched off after an LV outage and requires manual local restart; generator fuel pressure collapses within seconds, causing an underfrequency trip that disconnects the HV bus and turns a recoverable LV dip into a total blackout.
- **PROOF:** MV Dali (2024, NTSB MIR-25-40): For 7+ months crew ran DG3 and DG4 solely on the MGO flushing pump (manual restart two decks below ECR in the purifier room); after the initial LV blackout, fuel pressure loss caused an underfrequency trip at 01:27:02 and a second total HV+LV blackout, repeating a March 25 in-port blackout. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-177` — lube_oil_suction_inclination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate main propulsion in storm seas with minimum nominal lube-oil sump levels or off-center suction bellmouths below heavy-weather marks
- **WHEN:** When sustained wind-heel or flooding list approaches or exceeds the 15° static machinery inclination limit with lube-oil service pumps mounted above the sump
- **WHY:** An off-center suction bellmouth uncovers during an opposite-side list; once air enters, pumps mounted ~9.5 feet above the sump suffer vapor lock and lose prime, tripping low-oil-pressure steam/fuel shutoffs permanently—even after the 3,200-gallon gravity tank drains into the sump—because the pumps cannot self-prime.
- **PROOF:** SS El Faro (2015, NTSB MAR-17/01): Departing with 1,226 gal (25 in) in the sump below TOTE's 1,426 gal manual target (and 32 in prior heavy-weather practice), USCG MSC modeled that at an 18° port list (05:58 turn), the bellmouth (22 in starboard of centerline) broke surface, vapor-locking pumps 9.5 ft above and stopping the plant at 06:13. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-181` — distress_telemetry_sar_parsing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ingest Inmarsat-C distress coordinates (DD.MM period-separated format) into SAR plotting software without strict delimiter-to-degrees parsing checks
- **WHEN:** When relaying distress alerts across incompatible maritime coordinate protocols (Inmarsat-C periods, SSAS colons, USCG hyphens, and decimal degrees) alongside non-GPS EPIRBs
- **WHY:** Software expecting decimal degrees reads period-separated minutes (DD.MM) as hundredths of a degree, shifting the search datum by tens of nautical miles during time-critical rescue dispatch, compounded if non-GPS EPIRBs fail to overlap a low-earth-orbit satellite pass.
- **PROOF:** SS El Faro (2015, NTSB MAR-17/01): El Faro's Inmarsat-C alert transmitted 23.28N, 73.48W (23°28'N, 73°48'W); USCG SAROPS interpreted the period as a decimal point and plotted 23-16.800N, 073-28.800W—a 23 nm datum error—while the non-GPS 406-MHz EPIRB stopped transmitting after 24 min (6 min before a LEO satellite pass). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-182` — ro_ro_stability_free_surface (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accelerate a bow-trimmed Ro/Ro ferry in shallow harbor channels without positive bridge-indicated confirmation that inner and outer bow doors are closed
- **WHEN:** When berth ramp geometry forces temporary bow-down ballasting (~0.8 m trim by the head) and low-capacity ballast stripping leaves the bow low during departure acceleration
- **WHY:** Above a sharp critical shallow-water speed, hydrodynamic squat plus bow-wave buildup drops forward freeboard below the sill; seawater floods an undivided beam-wide car deck, destroying transverse GM via free-surface effect and snapping the hull to a ~30° angle of loll within 6–7 seconds before full capsize.
- **PROOF:** Herald of Free Enterprise (1987, UK Sheen Report MSA 1894): Trimmed ~0.8 m by the head (No. 14 deep tank partially filled) with no bridge door-indicator lights, setting Combinator 6 (14–18 kts in 12.2–16.5 m water) produced ~0.58 m squat, 0.18 m bow trim, and a 2 m bow wave over the spade, causing a 30° lurch in 6–7s and capsize past 90° in 1–4 min (188+ dead). ([source](https://assets.publishing.service.gov.uk/media/54c1704ce5274a15b6000025/FormalInvestigation_HeraldofFreeEnterprise-MSA1894.pdf))

### `SHIP-184` — watertight_integrity_deck_machinery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place unverified bolted inspection covers of retractable anchor-handling housings directly inside an aft Z-Drive propulsion compartment without gasketed hose-testing and jaw plate covers
- **WHEN:** When an AHTS vessel sails in heavy seas where green water washes over retracted deck Shark Jaws/towing pins positioned directly above the steering/thruster space
- **WHY:** Seawater enters gaps around retracted deck jaws faster than 2-inch drains can evacuate; if ambiguous maintenance logs conflate optional top "jaw plate covers" with below-deck "inspection covers," unsealed covers flood the Z-Drive electrical space, causing immediate thruster declutching and a fatal dilemma between containment and steering.
- **PROOF:** Bourbon Rhode (2019, Luxembourg AET Interim Report): Leaking Shark Jaws housing inspection covers (flagged in March and May 2019 inspections, then confused with optional "jaw plate covers" in Task Assistant) overwhelmed five 2-inch drains in Hurricane Lorenzo (110 kt winds, 10 m+ swell), triggering automatic Z-Drive declutching at 07:34 and loss of steering/propulsion. ([source](https://aet.gouvernement.lu/dam-assets/l-administration/transports-maritimes/bourbonrhode/AET-Marine-Safety-investigation-BourbonRhode-interim-final-15042021.pdf))

### `SHIP-187` — submarine_hull_piping_integrity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route full-submergence-pressure seawater directly through unradiographed silver-brazed piping inside vital propulsion and electrical compartments
- **WHEN:** When designing or overhauling internal cooling circuits for submarines operating near 396 m test depth without intermediate low-pressure freshwater heat exchangers.
- **WHY:** Silver-brazed pipe joints exhibit high workmanship variance that cannot be verified without full radiographic inspection; when a joint parts under deep ambient sea pressure, high-velocity seawater sprays electrical switchboards, causing an immediate reactor scram and catastrophic loss of reserve buoyancy.
- **PROOF:** Following the April 10, 1963 loss of USS Thresher (SSN-593) near 396 m test depth (129 crew lost), the U.S. Navy instituted SUBSAFE, ending unradiographed silver-brazed joints in hull-pressure systems and interposing large heat exchangers so low-pressure fresh water rather than extreme-pressure seawater cools internal equipment. ([source](https://www.navsource.net/archives/08/08593.htm))

### `SHIP-188` — torpedo_guidance_self_sinking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fire early-production electric torpedoes in close-range surface attacks without anti-circular-run gyro/rudder fail-safes and evasive clearance
- **WHEN:** When conducting a night surface torpedo attack with electric-propulsion weapons (such as WWII Mark 18 torpedoes) whose rudder or gyro controls can lock hard-over.
- **WHY:** A rudder-jammed electric torpedo broaches, porpoises, and executes a tight circular run back toward the firing submarine faster than a surfaced boat can accelerate clear of its turning radius, leaving emergency flank speed and hard rudder able only to shift impact from amidships to the stern.
- **PROOF:** On October 24–25, 1944 in the Formosa Strait, USS Tang (SS-306) fired her 24th and final Mark 18 electric torpedo after a careful check-over; it curved sharply left, broached, porpoised, and struck Tang's after torpedo room despite emergency full speed and hard rudder, flooding three compartments, sinking her in 180 ft, and killing 78 of 87 crew. ([source](http://www.navsource.net/archives/08/SS-306_Tang.pdf))

### `SHIP-190` — diesel_electric_snorkel_battery_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow snorkel seawater ingress to drain into lead-acid battery compartments or continue submerged transit after isolating a seawater-shorted battery bank
- **WHEN:** When a diesel-electric submarine snorkels in rough seas and experiences seawater ingress followed by a forward battery short-circuit alarm.
- **WHY:** Seawater bridging energized lead-acid battery banks causes severe short-circuit arcing and water electrolysis that liberates explosive hydrogen gas; continuing submerged on a single backup battery leaves trapped hydrogen, damaged electrical buses, and zero surface-ventilation margin against secondary failure.
- **PROOF:** Before vanishing on November 15, 2017 (44 crew lost), ARA San Juan (S-42) reported seawater entered through its snorkel, causing a battery short circuit that the crew isolated before continuing submerged toward Mar del Plata on another battery; CTBTO stations recorded an explosion/implosion noise 3 hours after 07:30 AM last contact. ([source](https://www.theguardian.com/world/2017/nov/27/argentinas-missing-submarine-water-caused-battery-to-short-circuit))

### `SHIP-050` — overtaking_and_lookout_watchkeeping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT follow in the wake of a steamer ahead at night at overtaking speed without verifying whether its masthead lights indicate a tow astern.
- **WHEN:** When closing on or trailing a slower vessel in a coastal channel at night (e.g., overtaking at 9 mph behind a 5 mph vessel showing stern and side lights).
- **WHY:** Failing to observe the lead vessel's two vertical white masthead towing lights leaves the overtaking bridge crew unaware that a low-freeboard or unlit barge is being towed astern on a long hawser, guaranteeing they enter dangerous proximity before spotting the tow.
- **PROOF:** The Ernest A. Hamill (D. Wash. 1900) (steamer Beaver trailing steamer Ernest A. Hamill for miles in Bellingham Channel without observing Hamill's two masthead lights before striking towed scow). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-073` — towing_hawser_length_in_fog (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an unmanned barge tow on a lengthened 1,200-foot towing hawser without shortening it before entering fog in confined coastal bays such as the Chesapeake Bay.
- **WHEN:** Towing an unmanned laden barge in coastal bay shipping lanes after lengthening the towing hawser from 1,000 feet to 1,200 feet upon bay entry and subsequently encountering fog.
- **WHY:** Maintaining an unshortened 1,200-foot hawser in fog separates the unmanned barge far astern of the tug in low visibility, creating an unexpected collision hazard for oncoming vessels and exposing the tug and its owner to sole fault for damages to both the barge and the colliding ship.
- **PROOF:** White Stack Towing Corp. v. Bethlehem Steel Co. (4th Cir., June 1, 1960): Tug Fort Moultrie lengthened its hawser on unmanned coal barge Bethcoal No. 1 from 1,000 ft to 1,200 ft upon entering Chesapeake Bay and did not shorten it before fog; after M/S Bornholm collided with the barge in fog, the district court held the tug solely at fault. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-075` — slip_entry_bow_tug_castoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cast off an assisting bow tug from the port bow of a steamer moving partially under its own power inside a narrow pier slip flanked by moored barges.
- **WHEN:** Shifting a steamship partially under its own power into a pier slip with assisting tugs and a docking pilot aboard while barges are moored along the north pier of the slip.
- **WHY:** Casting off a bow tug inside a confined slip alongside moored craft leaves insufficient clearance if vessel or tug handling errs, wedging the detached tug between the steamer's hull and the pier-moored barge and crushing/sinking the barge within roughly an hour.
- **PROOF:** Pennsylvania Railroad v. Beatrice (2d Cir., Feb. 15, 1960; aff'g 161 F. Supp. 136): during a Brooklyn berth shift of S.S. Beatrice moving partially under its own power, Tug Lester J. Gillen cast off from Beatrice's port bow inside the slip, became wedged between Beatrice and moored Barge No. 416, and sank the barge in just over an hour. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SHIP-096` — tender_ship_heavy_weather_handling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a tender, high-center-of-gravity Ro-Con vessel in heavy swells as if it handles like a stiff ship.
- **WHEN:** When carrying stacked containers on upper decks and observing slow roll recovery or noticeable listing from rudder commands alone.
- **WHY:** Raised container loads make the vessel tender with sluggish righting force, so routine rudder inputs or heavy swells push it into deep, slow-returning heels with real risk that the ship will fail to right itself adequately.
- **PROOF:** Brick Immortar on SS El Faro, quoting a 25-year Ponce Class Master's testimony that heavily loaded Ro-Cons turned tender, listed on rudder commands alone, and returned slowly in heavy swell. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-110` — cored_laminate_penetration_sealing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drill hardware screws or mount through-hull fittings into a cored fiberglass deck, hull, or transom without epoxy-sealing every bore or surrounding through-hulls with solid fiberglass.
- **WHEN:** When installing deck hardware, transducers, or through-hull fittings on any cored fiberglass hull, transom, or deck.
- **WHY:** Fiberglass skins only protect organic or structural cores while completely intact; a single unsealed screw hole or unaddressed gelcoat crack channels water directly into the core around the penetration, triggering localized saturation, swelling, and eventual structural delamination.
- **PROOF:** Open Tides saltwater longevity analysis explaining why pre-2010s and modern wood/cored boats fail at unsealed screw penetrations, contrasted with Yellowfin's practice of using solid fiberglass around all through-hull fittings to prevent core saturation. ([source](https://www.youtube.com/watch?v=2eUqMhSjve4))

### `SHIP-116` — galvanic_corrosion_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss powder-coat bubbling around aluminum T-top feet or stainless-to-aluminum joints as minor cosmetic paint peeling—treat it as active subsurface galvanic corrosion.
- **WHEN:** During pre-purchase visual surveys or routine maintenance inspections of powder-coated aluminum structures on saltwater boats.
- **WHY:** Powder coating traps salt brine against the aluminum substrate once breached at a fastener interface, allowing hidden galvanic pitting to hollow out structural T-top bases beneath intact-looking paint until the mounting foot fractures under offshore load.
- **PROOF:** Open Tides inspection protocol demonstrated on the Scout 355 LXF explicitly warns buyers to inspect every aluminum component touching stainless hardware for powder-coat bubbling, which signaled active corrosion spreading beneath the coating at two T-top mounting feet. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-125` — hull_bottom_moisture_meter_thresholds (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close a used boat purchase without running a moisture meter across the hull bottom first, and DO NOT ignore readings above 12% elevated or 15% active moisture.
- **WHEN:** When inspecting a used fiberglass yacht hull bottom prior to money changing hands in a saltwater market.
- **WHY:** Recognized dry composite hulls measure below 8% moisture even after years in saltwater slips; readings above 12% signal trapped moisture and readings above 15% confirm active saturation that drives core rot, blistering, and structural delamination.
- **PROOF:** Open Tides cites marine surveyor moisture-meter benchmarks showing dry Grady-White hulls consistently read below 8% in saltwater slips, while hull-bottom readings above 12% indicate elevated moisture and readings above 15% indicate active water intrusion. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-154` — roro_downflooding_cascade (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave unmonitored weather-deck scuttles or openings above cargo holds containing lashed vehicles or exposed internal seawater piping
- **WHEN:** Securing semi-exposed weather decks and Ro-Ro cargo holds prior to heavy-weather passages where deck-edge water pooling can occur
- **WHY:** Localized ingress through a single open scuttle breaks vehicle lashings via buoyancy before gross freeboard drops, turning floating cars into battering rams that rupture internal seawater piping and multiply flooding rates beyond bilge capacity.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, October 1, 2015): seawater pooled on the semi-exposed second deck drained through an unsealed watertight scuttle into cargo hold No. 3, floating stowed automobiles off their lashings so loose vehicles ruptured internal seawater piping and accelerated downflooding. ([source](https://maritime-executive.com/article/video-ntsb-meets-to-consider-el-faro-conclusions))

### `SHIP-156` — integrated_bridge_control_transfer (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transfer propeller thrust control one shaft at a time between touchscreen bridge stations in a congested strait expecting throttles to stay ganged.
- **WHEN:** Splitting helm and lee-helm duties on an Integrated Bridge and Navigation System (IBNS) touchscreen console while maneuvering near traffic in a Traffic Separation Scheme.
- **WHY:** Shifting shaft control individually automatically decouples ("ungangs") port and starboard virtual throttles without physical lever mismatch feedback; subsequent speed reductions applied to one slider generate uncommanded asymmetric thrust that turns the vessel rapidly across traffic.
- **PROOF:** NTSB/MAR-19/01 (USS John S. McCain, 2019): transferring port shaft control between 05:20:32 and 05:20:48 automatically unganged the IBNS throttles; the lee helmsman slowed only port thrust, creating unbalanced starboard thrust that drove DDG 56 port into tanker Alnic MC (10 sailors killed). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1901.pdf))

### `SHIP-158` — hurricane_weather_routing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat scheduled commercial weather-routing graphic packages as current tropical cyclone telemetry without verifying raw NHC advisory issuance timestamps.
- **WHEN:** Downloading emailed 6-hourly weather routing bundles (e.g., BVS) for storm avoidance when tropical update files are unselected or delayed by captain-to-bridge forwarding.
- **WHY:** Regular commercial routing bundles embed NHC advisories already ~6 hours stale at delivery, and a server update fault silently duplicated the prior file to create 12-hour latency (plus 5+ hour inbox lag)—convincing the master he was clearing an outdated storm center.
- **PROOF:** NTSB/MAR-17/01 (SS El Faro, 2017): Table 4 and Section 1.10.3 showed BVS regular files lagged NHC advisories by ~6 hr, the 0500 Sept 30 file duplicated the 2300 Sept 29 file (12-hr latency), and the 2300 Sept 30 file wasn't downloaded until 0445 Oct 1 before sinking (33 fatalities). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

### `SHIP-161` — electrical_blackout_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER heat-shrink wire-label identification bands over the insulated collar of spring-clamp terminal ferrules in high-voltage switchboard control circuits.
- **WHEN:** Inspecting spring-clamp terminal blocks on shipboard HV step-down transformer undervoltage release (UVR) loops that pass static checks yet suffer vibration-induced trips.
- **WHY:** Covering the ferrule's insulated collar increases outer circumference so the conductor pin stops short of full engagement in the spring-clamp gate; hull vibration causes arcing and micro-separation in the 110V DC UVR hold-in loop, instantly tripping both HV and LV main breakers.
- **PROOF:** NTSB/MIR-25-40 (MV Dali / Key Bridge, 2025): heat-shrink label banding over Wire 1's blue ferrule collar in Terminal Block 381 blocked full insertion, causing intermittent arcing and opening the 110V DC HR1 UVR circuit—triggering underway blackout and Key Bridge collapse (6 fatalities). ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-168` — differential_pressure_diving_hazards (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a subsea pipe or caisson with partially open valves is pressure-equalized and safe from Delta P suction without physically verifying zero internal flow and absence of hidden debris or concrete plugs.
- **WHEN:** When divers are preparing to blind off, inspect, or inject air into submerged rig pontoon pipes, thruster tubes, or intake culverts.
- **WHY:** An undetected internal blockage—such as cured concrete or debris resting above a valve—can sustain a full hydrostatic pressure head despite open equalizing valves; disturbing the plug with air or tools causes sudden blowout and massive suction flow that pins the diver's head or limb inside the bore.
- **PROOF:** IMCA SF 20/16 / IOGP Safety Alert 275 (Aug 2, 2016): while blinding off the seventh 0.45 m diameter, 13 m long torpedo pipe on a rig pontoon under NORSOK U-103 with upper/lower valves partly open, injected air broke an undiscovered concrete plug above the upper valve, sucking the diver's head and left arm into the pipe; he died two days later. ([source](https://www.imca-int.com/resources/safety/safety-flashes/2016-fatal-diver-incident-due-to-uncontrolled-differential-pressure/))

### `SHIP-169` — subsea_cable_anchor_drag_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on a windlass brake without engaging bow stoppers and twin tensioned wire lashings/devil's claws before sea passage, especially on aft-bridge vessels where an accidentally dropped anchor goes unnoticed.
- **WHEN:** When securing bower anchors prior to getting underway or transiting shallow continental-shelf submarine cable corridors.
- **WHY:** On large aft-bridge ships, an unlashed anchor running out via brake slip in heavy seas rarely alters steering or speed enough for bridge watchstanders to notice; the dragged anchor shears cable armor and induces tensile strain damage hundreds of meters along the seabed in both directions.
- **PROOF:** ICPC Loss Prevention Bulletin (March 18, 2009, doc 139): post-2006 AIS correlation off SW UK reversed industry attribution from 67% fishing / 8% anchors (pre-2007) to 33% fishing / 48% anchors (2007-2008), where all 10 anchor-fault cases involved vessels underway with deployed anchors; claims exceeded US$1M per incident. ([source](https://www.iscpc.org/documents/?id=139))

### `SHIP-170` — anchorage_charting_and_watchkeeping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gauge anchor-watch dragging using distant radar ranges or interpret large-scale chart latitude subdivisions without verifying whether each tick equals one cable (0.1 nm) rather than one nautical mile.
- **WHEN:** When anchoring hastily off-limits near charted submarine cable or pipeline corridors and monitoring vessel position on large-scale harbor/approach charts.
- **WHY:** Misreading 1-cable latitude divisions as 1-mile ticks shrinks planned cable clearance by a factor of 10 (e.g., 0.4 nm instead of 4 nm), and monitoring ship position against distant radar targets masks slow wind-rode anchor drag across days until the flukes hook and sever subsea telecom cables.
- **PROOF:** MARS Report 200840 in ICPC Document 139 (June 2008): a general cargo ship's master misread 1-cable ticks as 1-mile divisions, anchoring 0.4 miles (not 4 miles) from a cable in 25 m depth with 5 shackles; bridge watch using distant radar ranges missed 4 days of slow dragging before snagging the cable. ([source](https://www.iscpc.org/documents/?id=139))

### `SHIP-175` — electrical_switchgear_protection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave redundant low-voltage step-down transformer high-voltage breakers in Manual control mode while maneuvering in restricted waters
- **WHEN:** When a vessel's dual-transformer HV-to-LV distribution architecture relies on standby transformer auto-transfer to sustain steering gear and propulsion auxiliaries
- **WHY:** In Manual mode, an unexpected trip of the online transformer breaker leaves the LV bus dead until engineers diagnose the fault and manually close both HV and LV breakers (~58 seconds), whereas Automatic mode connects the standby transformer in ~10 seconds, preventing cooling-pump and fuel-pump starvation cascades.
- **PROOF:** MV Dali (2024, NTSB MIR-25-40): Both HR1 and HR2 step-down transformer breakers were set to Manual mode (neither ABS nor Synergy specified Automatic); manually closing the standby breaker took 58 seconds (01:25:00 to 01:25:58) versus ~10 seconds proven in post-accident Automatic-mode testing. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/MIR2540.pdf))

### `SHIP-178` — meteorological_routing_latency (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on scheduled email weather-routing graphical packages for hurricane avoidance without checking raw NHC SafetyNET issuance timestamps
- **WHEN:** When navigating near rapidly intensifying tropical cyclones where onboard routing software uses scheduled 6-hourly email bundles routed only to the master's office PC
- **WHY:** Scheduled email weather bundles can carry built-in 6-hour tropical-advisory latency, silent software file-duplication bugs (12-hour lag), and single-recipient download delays, causing bridge officers to plot an outdated storm center and steer into the dangerous semicircle.
- **PROOF:** SS El Faro (2015, NTSB MAR-17/01): BVS weather packages lagged NHC SafetyNET advisories by 6 hours (opt-in tropical updates were disabled), the 05:00 Sept 30 BVS file duplicated the 23:00 Sept 29 file (12-hour lag), and a 5h41m captain download gap left the bridge viewing 12-hour-old Hurricane Joaquin positions at 05:00 Oct 1 (33 lost). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1701.pdf))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `SHIP-122` — offshore_flotation_and_safety_assumptions (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume boats longer than 20 feet have full below-deck closed-cell flotation foam, because USCG flotation regulations do not require it above 20 feet and most builders omit it.
- **WHEN:** When evaluating offshore safety and reserve buoyancy claims on center-console and sportfishing hulls over 20 feet LOA.
- **WHY:** Buyers routinely assume all modern offshore hulls are unsinkable like smaller USCG-regulated craft, when in reality hulls over 20 feet often contain large empty unfoamed void compartments that flood rapidly and sink if a through-hull or bilge pump fails.
- **PROOF:** Open Tides quotes Grady-White factory documentation confirming that Coast Guard flotation above 20 feet is not legally required and most production manufacturers skip filling non-mandated hull voids with closed-cell foam. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-171` — subsea_infrastructure_cascade_failures (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute unexplained vessel speed loss during heavy weather solely to wind resistance without immediately checking anchor windlass brakes, chain stoppers, and draft/hawsepipe status.
- **WHEN:** When a vessel loses speed unexpectedly in gale-force winds or rough seas while transiting coastal cable or pipeline corridors.
- **WHY:** An anchor held only by its windlass brake (without an engaged chain stopper) can pay out and drag along the seabed, mimicking headwind speed loss while carving a multi-hundred-kilometer trench that severs multiple transoceanic telecom and power cables simultaneously and overwhelms regional cable-ship repair queues.
- **PROOF:** ICPC Viewpoint (Feb 24, 2025): container ship Aconcagua cut 3 of 4 US-Europe cables in 2002 (captain blamed gale wind for speed drop; chain stopper was unused), a 2008 Sicily drag severed 6 cables over 300 km, and a Great Lakes drag ran 36 hours over ~600 km damaging pipelines and 5 cables; power cable repairs cost £10M-£100M. ([source](https://www.iscpc.org/publications/icpc-viewpoints/damage-to-submarine-cables-from-dragged-anchors/))

### `SHIP-058` — stochastic_capsize_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT use classical autonomous deterministic transition state theory unmodified to estimate ship capsize rates in stochastic sea states.
- **WHEN:** When predicting ship capsize rates or transition paths in stochastic sea states modeled as dissipative non-autonomous Markovian systems.
- **WHY:** Realistic sea-state capsize is a dissipative non-autonomous process driven by a probability distribution over forcing functions; omitting non-autonomous transition state extensions, stochastic reachability, and large-deviation transition path theory mispredicts Markovian capsize rates.
- **PROOF:** A new stochastic framework for ship capsizing (arXiv:2105.05965v1) ([source](http://arxiv.org/abs/2105.05965v1))

### `SHIP-059` — nonlinear_capsize_phase_space (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT classify initial ship states as safe or unsafe from static potential-well equilibria alone under damped aperiodic forcing.
- **WHEN:** When assessing capsize boundaries in a two-degree-of-freedom ship motion model subject to damping and aperiodic wave forcing.
- **WHY:** Potential-well escape during ship capsize occurs via passage over a normally hyperbolic submanifold (NHS), so under damping and aperiodic forcing the true separation between safe and unsafe initial states is governed by the stable manifolds of that NHS.
- **PROOF:** Escape from a potential well under forcing and damping with application to ship capsize (arXiv:2311.00065v2) ([source](http://arxiv.org/abs/2311.00065v2))

### `SHIP-061` — naval_architecture_conversions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume stripping internal mezzanine platforms and vehicle ramps offsets the topside weight added by main-deck container reinforcement and LO-LO deck cargo.
- **WHEN:** Converting a Roll-on/Roll-off trailership into a Ro-Con / Con-Ro hybrid configured for Lift-on/Lift-off stacked general-purpose and electric-refrigerated containers on the main deck.
- **WHY:** Supporting stacked containers on an existing Ro-Ro weather deck requires heavy structural reinforcement and support foundations that add net weight above the removed internal ramps; combined with elevated main-deck container stacks, this raises the center of gravity and forces massive compensatory bottom ballast.
- **PROOF:** SS El Faro 2006 Ro-Con conversion at Atlantic Marine Shipyard (removing mezzanine platform and ramps still resulted in net main-deck weight gain requiring 4,875 tons of added bottom iron-ore ballast). ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-062` — freeboard_and_ballast_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER compensate for topside conversion weight solely by dumping thousands of tons of fixed ballast into bottom tanks when the combined weight increases maximum allowable draft and erodes freeboard.
- **WHEN:** Re-ballasting an existing cargo vessel with fixed heavy bottom ballast (such as iron ore) alongside upper-deck structural reinforcement and increased cargo capacity.
- **WHY:** Adding thousands of tons of fixed bottom ballast to pull down a raised center of gravity drives lightship displacement up and pushes maximum allowable draft deeper (over 2 ft on SS El Faro); the resulting freeboard reduction lowers hull openings closer to the waterline and shrinks downflooding margin in heavy seas.
- **PROOF:** SS El Faro 2006 modifications: adding another 4,875 tons of fixed iron-ore ballast and increasing cargo capacity raised maximum allowable draft by over 2 ft and reduced freeboard, lowering hull openings closer to the waterline. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-064` — naval_architecture_conversions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER stack a main-deck container conversion onto a legacy hull that previously underwent a major mid-body lengthening without correcting the cumulative shift from stiff to tender stability.
- **WHEN:** Evaluating or executing secondary structural cargo conversions on a multi-decade-old vessel (such as a 1975-built Ponce de Leon class trailership) after an earlier major hull-lengthening conversion.
- **WHY:** Successive structural alterations—first inserting a mid-body section, then adding main-deck LO-LO foundations, stacked topside containers, and heavy fixed ballast—compound lightship and vertical center-of-gravity growth across decades, progressively turning a stiff hull into a tender vessel with sluggish righting behavior.
- **PROOF:** SS El Faro (Hull No. 670, 1975): 1992 major mid-body insert conversion followed by 2006 Ro-Con deck conversion (documented under "MULTIPLE CONVERSIONS and CHANGE FROM STIFFER TO TENDER"). ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-065` — vessel_stability_engineering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat a post-conversion shift from stiff to tender roll behavior as acceptable operating trim when stability deficits require physically lowering the vessel's center of gravity.
- **WHEN:** Post-modification naval architecture review or sea-service evaluation of a converted Ro-Con/container vessel showing diminished righting stiffness.
- **WHY:** A tender vessel whose center of gravity sits too high lacks adequate righting energy per degree of heel; operational workarounds cannot substitute for physically lowering the vessel's center of gravity, leaving the hull vulnerable to non-recovery when dynamic wave or wind loads exceed its compressed margin.
- **PROOF:** SS El Faro investigation record and Master testimony noting the ship shifted from stiff to tender and required stability to be "corrected by lowering the vessel's centre of gravity." ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-066` — vessel_stability_operations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER keep a cargo vessel on unrestricted open-ocean liner service once bridge officers observe noticeable listing from rudder commands alone and sluggish roll return in swells.
- **WHEN:** Underway navigation and maneuvering of a converted or heavily loaded ship in open water, even before encountering extreme storm seas.
- **WHY:** Noticeable heel from a rudder turn alone coupled with a slow righting return demonstrates severely weakened metacentric stiffness; as SS El Faro's master warned, a vessel struggling to right itself under mild helm or swell forces risks failing to recover altogether under heavier sea conditions.
- **PROOF:** SS El Faro Master testimony: "What I observed with the ship was a very slow return. You could feel the ship list... even as she rolled from a rudder command alone... there's always a concern that she's not going to right herself adequately for other conditions." ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-069` — collision_damage_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume a minor post-collision list (e.g., 5 degrees) and dry interior compartments guarantee stable equilibrium or ample time for routine damage assessment after colliding with a much larger ship.
- **WHEN:** Immediately after a violent collision between a smaller vessel/cutter and a vastly larger commercial ship (such as a tankship), while crew conduct initial compartment checks and radio shore authorities.
- **WHY:** Even when both ships initially stay afloat with little or no compartment flooding and the struck vessel holds an apparently benign 5-degree list, unresolved external collision forces or mechanical entanglement can suddenly pull the hull over and capsize it faster than onboard personnel believe possible.
- **PROOF:** Loss of USCGC Blackthorn (WAGL-391) after colliding with Tankship Capricorn on January 28, 1980 in Tampa Bay: held only a 5-degree port list with minimal initial flooding before instantaneously rolling over and sinking. ([source](https://www.youtube.com/watch?v=II7jld-SS84))

### `SHIP-090` — ulcv_light_ship_handling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT underestimate wind drift and violent rolling on an empty ultra-large container ship riding high enough to expose its red lower-hull paint and rudder bearing gap.
- **WHEN:** Transiting open sea passages or preparing to enter confined waterways like the Suez Canal with zero container cargo onboard (light-ship condition).
- **WHY:** With no cargo weight immersing the hull, almost the entire bow and red waterline sit above the water and a white gap shows between the rudder feather and thrust bearing, leaving the vessel in a very unstable position where it rocks very strongly and can be blown away by the wind.
- **PROOF:** What's Going on With Shipping? ('EVER GIVEN is Heading Into The Suez Canal...AGAIN!') analyzing footage of the empty Ever Given leaving Felixstowe toward the Suez Canal, pointing out the exposed bow, red waterline, and white line between rudder feather and rudder thrust bearing as signs of an unstable position where the ship rocks very strongly and can be blown away by the wind. ([source](https://www.youtube.com/watch?v=vun59YvPjkg))

### `SHIP-167` — diving_umbilical_management_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT calculate diver excursion umbilical length limits using flat 2D horizontal clearances without modeling 3D vertical bell height, vessel watch-circle excursion, and subsea snag geometry.
- **WHEN:** When planning bell-run or surface-supplied dives from a DP vessel working near drilling templates, manifolds, or submerged thrusters.
- **WHY:** Simplistic 2D distance checks leave excess slack or misjudge slant range between the bell clump/basket and subsea protrusions, allowing a diver's umbilical to reach rotating thrusters or snag on transponder buckets/template corners if the vessel excursions only tens of meters during a DP yellow/red alert.
- **PROOF:** IMCA D 010 Rev. 4 & IMCA D 078 (Guidance on Diving Umbilical Management) were issued after DP drift-off snag incidents like Bibby Topaz (27 m umbilical snagged on a drilling template transponder bucket 18 m from bell staging during 240 m drift), introducing full 3D umbilical length calculation formulae. ([source](https://www.imca-int.com/news-events/press-releases/guidelines-for-dp-diving-operations-and-diving-umbilical-management/))

### `SHIP-089` — vessel_damage_port_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a vessel with hull or grounding damage that passes canal transit inspection will be granted entry at every scheduled destination port.
- **WHEN:** Routing a damaged ultra-large container ship to scheduled discharge ports after initial refloating, anchorage release, and canal inspection clearance.
- **WHY:** Destination port authorities can unilaterally refuse entry over vessel damage—as Hamburg barred the Ever Given—forcing emergency schedule changes and cargo transshipment onto smaller feeder ships like the Ever Utile at an earlier hub such as Rotterdam.
- **PROOF:** What's Going on With Shipping? ('EVER GIVEN is Heading Into The Suez Canal...AGAIN!') noting that after passing northern Suez inspection and unloading at Rotterdam, Ever Given was refused entry by Hamburg due to her damage and had to transship Hamburg-bound cargo onto the smaller Ever Utile. ([source](https://www.youtube.com/watch?v=vun59YvPjkg))

### `SHIP-095` — major_conversion_regulatory_waiver (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT petition regulators to waive a 'Major Conversion' determination after structural modifications that increase draft and reduce freeboard.
- **WHEN:** When converting an older ship for heavier upper-deck container stacks, increasing maximum allowable draft by over 2 feet, and lowering the load line.
- **WHY:** Avoiding the 'Major Conversion' classification exempts the modified ship from being brought into compliance with current safety and stability standards, leaving an altered hull operating with lower hull openings and reduced freeboard.
- **PROOF:** Brick Immortar on SS El Faro (citing USCG Marine Safety Center): TOTE's VP of Marine Operations urged MSC to drop its 2006 Major Conversion determination despite >2 ft draft increase, reduced freeboard, and major stability changes. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-098` — fleet_transition_oversight_drain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT strip dedicated onshore safety and engineering personnel from aging legacy vessels to staff new flagship fleet launches.
- **WHEN:** When running older steamships on weekly commercial schedules during a corporate reorganization or rollout of new flagship vessels.
- **WHY:** Reassigning directors of safety and engineering staff off legacy ships creates critical shortages in onshore operational oversight, leaving aging vessels with unattended maintenance, training, and compliance decay.
- **PROOF:** Brick Immortar on SS El Faro / TOTE Maritime: TOTE reassigned the Ponce fleet's Director of Safety and Services and office/engineering staff to the new LNG Marlin class, leaving critical onshore shortages for Ponce operations. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-102` — underway_riding_crew_conversions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT perform multi-trade deck, electrical, and piping conversion work with riding crews aboard a loaded liner vessel underway.
- **WHEN:** When preparing an active cargo ship for a future route conversion while continuing routine commercial voyages with a near-full load.
- **WHY:** Embedding a separate contractor riding crew (e.g., 5 technicians plus an engineering rep) to modify deck, electrical, and piping systems underway complicates shipboard operations and increases non-watchstanding personnel aboard during hurricane season.
- **PROOF:** Brick Immortar on SS El Faro's Sept 28, 2015 Jacksonville departure, carrying a near-full cargo load and 27 crew plus a 5-person Polish riding crew and TOTE engineer performing Alaska-conversion prep underway. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-105` — vessel_conversion_ice_class_certification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a converted vessel is ice-classed or certified for ice operations based solely on thick sheer-strake waterline plating without formal ice-class verification.
- **WHEN:** When operating or converting a non-ice-classed vessel (such as a supply vessel converted into a factory trawler) for remote icy waters like the Bering Sea.
- **WHY:** A thick sheer-strake plate extending 4 feet below the factory deck at the waterline does not mean the rest of the hull is reinforced or ice-certified; presuming ice-class leads operators to push through sea ice in remote waters far from search and rescue support.
- **PROOF:** Brick Immortar ('DEADLY DISREPAIR: The Loss of FV Alaska Ranger', part 3), citing NTSB/USCG findings that owners FCA presumed the converted Supply Vessel Ranger was ice-classed solely due to a thick sheer-strake plate extending 4 feet below the factory deck. ([source](https://www.youtube.com/watch?v=ZK6fs-F--pk))

### `SHIP-120` — vacuum_bagged_cored_lamination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on uncontrolled manual hand lamination without vacuum bagging on cored offshore hulls, because worker-to-worker layup variance leaves air voids and inconsistent resin-to-glass ratios.
- **WHEN:** When assessing cored fiberglass laminate quality on offshore running surfaces during boat selection or builder audits.
- **WHY:** Manual hand layup over core materials frequently traps air pockets and creates resin-rich brittle zones or resin-starved dry spots as shop labor varies, producing weak interlaminar shear bonds that delaminate under repeated offshore wave impacts.
- **PROOF:** Open Tides review of Yellowfin's Bradenton build process notes that Yellowfin uses vacuum bagging with Corecell/Baltek coring specifically to pull resin under negative pressure and eliminate the air voids and erratic resin-to-glass ratios common in manual hand lamination. ([source](https://www.youtube.com/watch?v=2eUqMhSjve4))

### `SHIP-121` — hatch_and_interior_moisture_barriers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave raw, un-gelcoated fiberglass edges on hatches or install wood backing behind marine upholstery in saltwater hulls, as both wick ambient moisture into joint points.
- **WHEN:** When inspecting or specifying deck hatches, bilge lids, and exterior marine seating on saltwater center consoles.
- **WHY:** Exposed raw fiberglass hatch undersides and wooden seat backings absorb washdown spray, condensation, and trapped humidity, swelling at hinge and fastener joints, staining gelcoat, and rotting out upholstery frames within a few saltwater seasons.
- **PROOF:** Open Tides highlights that Grady-White Canyon 271 uses resin-transfer-molded hatches gelcoated on both surfaces so no raw fiberglass edges absorb moisture, and Everglades uses high-density plastic upholstery backing with zero wood behind any interior surface. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-127` — wood_core_transition_cutoff_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a legacy fiberglass boat is wood-free without verifying model-year cutoffs such as Grady-White's 2015 transom and 2016 stringer composite transitions.
- **WHEN:** When surveying or pricing used saltwater production hulls from legacy builders that later eliminated wood cores.
- **WHY:** Top-tier saltwater brands transitioned out of structural plywood gradually across specific model years; assuming an older hull shares the builder's modern all-composite spec causes surveyors to overlook wood-core moisture and rot checks.
- **PROOF:** Open Tides documents that Grady-White only completed its transition to all-composite transoms in 2015 and all-composite stringers in 2016, meaning earlier hulls from the same respected builder still contain structural wood. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-129` — fish_box_bilge_drain_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route fish box drains into the bilge instead of plumbing them directly overboard.
- **WHEN:** When designing, rigging, or inspecting cockpit fish-box drainage plumbing on offshore saltwater fishing boats.
- **WHY:** Draining saltwater washdown and organic fish-box meltwater into the bilge keeps internal compartments chronically damp, accelerates hidden corrosion and electrical decay, and compounds every moisture-driven structural failure mode simultaneously.
- **PROOF:** Open Tides explicitly cites fish box drains routed into the bilge as a slow, silent failure multiplier in production boats, contrasting it with Grady-White's 30-year build standard of routing fish box drains overboard. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-133` — post_layup_ad_hoc_hull_penetrations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drill ad-hoc aftermarket penetrations into a composite hull without engineering each penetration point into the laminate and core schedule.
- **WHEN:** When specifying custom builds or retrofitting thru-hulls, transducers, and deck gear on cored or exotic-fiber composite yachts.
- **WHY:** Unplanned post-layup drilling breaches protective inner/outer skins across cored or aramid/carbon laminates without engineered solid-glass reinforcement pads, creating stress risers and hidden pathways for seawater intrusion.
- **PROOF:** Open Tides highlights that Hinckley builds strictly to order with zero stock hulls so every penetration point and hardware installation is engineered into the Dual Guard aramid/carbon build before construction begins. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-137` — acquisition_driven_builder_cost_cutting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a heritage yacht brand maintains its original 30-year construction standards after debt-leveraged corporate acquisitions.
- **WHEN:** When assessing long-term structural durability across different ownership eras of a boat manufacturer.
- **WHY:** Corporate buyouts and debt service pressures frequently push builders to outsource fabrication, downgrade materials, or cut labor-intensive encapsulation steps, eroding the structural quality that defined earlier hulls under the same nameplate.
- **PROOF:** Open Tides emphasizes that Viking Yachts' family-owned, debt-free status and >90% in-house component manufacturing prevented its construction standards from being compromised by an acquisition, noting buyers underestimate this risk. ([source](https://www.youtube.com/watch?v=AOlMDvVR_1U))

### `SHIP-138` — maritime_scrapping_supply_ratchet (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume historical vessel-scrapping rates will absorb incoming newbuild deliveries during a freight market transition
- **WHEN:** Post-boom container shipping transition where residual charter tightness keeps secondhand values above scrap steel prices
- **WHY:** Resilient charter earnings drive demolition near zero, preserving fleets of 20+ year old vessels alongside incoming newbuildings; supply exits only after freight rates have already crashed hard enough to push aging vessels below cash operating breakeven, amplifying the depth and duration of the trough.
- **PROOF:** The Loadstar (Dec 17, 2025) citing Braemar: only 11 container ships were recycled in 2025 (slowest non-2022 pace since 2005, vs 660,000 TEU scrapped in 2016 and 3,000 TEU in 2022), leaving ~1,200 ships <4,000 TEU and >400 panamax/post-panamax ships aged 20+ years entering a projected 10.8% net fleet growth peak in 2028. ([source](https://theloadstar.com/record-newbuild-orderbook-sets-the-stage-for-box-shipping-correction/))

### `SHIP-165` — submersible_transport_and_environmental_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT subject a delaminated or porosity-prone composite pressure hull to freezing outdoor storage or long-distance open-ocean towing atop a launch-and-recovery platform without structural re-qualification.
- **WHEN:** When modifying submersible logistics between dive seasons from deck-mounted transport and heated storage to open-air winter storage and surface towing.
- **WHY:** Moisture wicked into composite porosity or interlaminar voids expands upon freezing to wedge existing delaminations wider, while thousands of miles of wave-induced towing on a submersible frame imparts cyclic bending, lateral impacts, and shock loads that propagate sub-critical cracks to local buckling failure.
- **PROOF:** NTSB MIR-25-36 (2025) found Titan v2—already delaminated after Dive 80—was stored outdoors in freezing conditions over winter 2022-2023 and towed ~2,900 miles on its LARS behind Polar Prince before imploding at 3,363 m on Dive 88. ([source](https://www.ntsb.gov/investigations/Pages/DCA23FM036.aspx))

### `SHIP-112` — bilge_debris_and_pump_reliability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept or rig a production fiberglass boat without removing bilge panels to inspect for and clear factory construction debris such as loose zip ties, stray hardware, and cut wiring offcuts.
- **WHEN:** When taking delivery of a new production boat or performing a pre-purchase bilge survey on a late-model hull.
- **WHY:** Stray hardware, cut wire insulation, and loose zip ties left in hidden bilge cavities wash into sump pockets under underway motion, jamming bilge pump impellers and float switches while stray steel fasteners initiate localized rust staining and galvanic pitting.
- **PROOF:** Open Tides inspection of a 47-hour 2021 Robalo R242 uncovered wire ties, stray hardware, and cut wiring left inside the bilge since factory assembly—a recurring issue also documented across Robalo owner forums. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-118` — outboard_prepurchase_mechanical_survey (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a 3-to-4-year-old low-hour Yamaha or Mercury outboard without documented service records as a bargain—NEVER skip a per-cylinder compression test or fail to budget for an impeller replacement regardless of seller claims.
- **WHEN:** When evaluating used outboard-powered boats—especially 3-to-4-year-old low-hour vessels lacking verifiable dealer maintenance logs.
- **WHY:** Low-hour outboards that sat idle in saltwater slips suffer internal cooling passage corrosion, dry-rotted or set water-pump impellers, and cylinder wear from neglected oil/flush intervals; unverified seller claims leave buyers facing blown powerheads or overheat damage immediately after closing.
- **PROOF:** Open Tides pre-purchase protocol explicitly warns that a 3-to-4-year-old Yamaha or Mercury outboard with no documented service history is a liability rather than a bargain, requiring compression testing on every engine and mandatory impeller budgeting. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))

### `SHIP-143` — scrubber_chemical_hazards (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pack soda-lime CO2 absorbent canisters loosely or operate closed-circuit scrubbers without moisture-trap protection against water ingress
- **WHEN:** Preparing closed-circuit or semi-closed hyperbaric/rebreather CO2 scrubbers where loop condensation or water intrusion can reach the canister
- **WHY:** Gas takes the lowest-resistance bypass channel rather than diffusing uniformly, while liquid water turns alkaline hydroxides into corrosive slurry aspirated directly into the diver's lungs.
- **PROOF:** Diving and Hyperbaric Medicine medical reports document that water flooding soda-lime scrubbers generates a pH 12-14 alkaline caustic cocktail causing severe airway chemical burns, while loose packing lets gas channel past active bed media and induce silent hypercapnia. ([source](https://www.dhmjournal.com/images/IndividArticles/52June/Buzzcott_AlkalinePoison_2022-10(885).pdf))

### `SHIP-189` — submarine_bottomed_escape_hazards (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay trunked escape from a bottomed submarine when enemy depth charges are jarring flooded or compromised forward lead-acid battery compartments
- **WHEN:** When a bottomed submarine's crew musters in the forward torpedo room for trunked ascent while depth charges detonate overhead near forward battery wells.
- **WHY:** Depth-charge shock fractures battery casings and shorts high-amperage DC buses, sparking intense electrical fires that superheat compartment bulkheads, melt paint, and asphyxiate queued personnel inside the forward escape compartment before they can cycle through the trunk.
- **PROOF:** After USS Tang (SS-306) bottomed at 180 ft on October 25, 1944 with three after compartments flooded, Japanese patrol depth charges delayed escape and ignited an electrical fire in the forward battery so intense that bulkhead paint scorched, melted, and ran down; only 13 men exited the forward room, 8 reached the surface, and 5 survived to swim until rescue. ([source](https://www.oneternalpatrol.com/uss-tang-306-loss.htm))

### `SHIP-191` — submarine_depth_envelope_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep a crippled diesel-electric submarine submerged across a steep 3,000 m continental-shelf drop-off after a mid-life hull-cut refit and battery short circuit
- **WHEN:** When a submarine operating on a single isolated backup battery after snorkel flooding transits across an ocean shelf edge exceeding 400 m collapse depth.
- **WHY:** Operating submerged over 3,000 m water on a degraded electrical train—especially after multi-manufacturer mid-life hull-cut refits—eliminates shallow-bottom arrest if propulsion fails or an internal blast occurs, allowing rapid descent past >400 m crush depth and instantaneous structural implosion.
- **PROOF:** On November 15, 2017, German-built ARA San Juan (commissioned 1985, cut in half during a 2014 US$16M refit integrating multi-vendor engines/batteries) continued submerged on a backup battery 430 km offshore where seabed depth plunges to 3,000 m versus >400 m crush depth; CTBTO detected an acoustic explosion at 10:31 AM, three hours after 07:30 AM contact loss. ([source](https://www.straitstimes.com/world/americas/possible-argentina-submarine-explosion-7-questions-about-the-tragedy))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `SHIP-100` — officer_churn_watchstanding_signals (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss sudden Master resignations or bridge-watch sleeping incidents as isolated drama without auditing fleet safety culture.
- **WHEN:** When alternating Masters abruptly resign citing onboard drama, officers are suddenly terminated, or chief mates are caught sleeping on watch.
- **WHY:** Sudden senior-officer churn and sleeping watchstanders are lagging indicators of systemic crew breakdown, lax evaluation, and collapsing drill and maintenance discipline across the entire vessel class.
- **PROOF:** Brick Immortar on SS El Faro (part 4): in summer 2015 two Ponce masters suddenly resigned (one citing 'all the drama' on El Faro) alongside El Morro officer terminations and chief mates caught sleeping on the bridge. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-103` — schedule_pressure_storm_diversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip a 160-nautical-mile sheltered storm diversion out of assumed schedule pressure from an 'On time, Every time' motto.
- **WHEN:** When a tropical storm develops along the normal offshore route and a sheltered alternate passage like the Old Bahama Channel is available.
- **WHY:** Prioritizing perceived schedule expectations over storm avoidance drives the vessel directly toward severe tropical weather, whereas proactively requesting a safer diversion secures management backing despite delivery delays.
- **PROOF:** Brick Immortar on SS El Faro (part 4): during Tropical Storm Erika in Aug 2015, Captain Davidson took the 160-nm-longer Old Bahama Channel route and TOTE management immediately approved the delay despite 'On time, Every time'. ([source](https://www.youtube.com/watch?v=-BNDub3h2_I))

### `SHIP-108` — used_boat_walkaround_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate low engine hours (under 60–100 hours) or pristine exterior gelcoat with sound hull and systems integrity on pandemic-era (2020–2021) or wet-slipped saltwater boats.
- **WHEN:** When evaluating late-model, low-hour used saltwater vessels during a pre-purchase walk-around or listing review.
- **WHY:** First-time pandemic buyers frequently wet-slipped low-hour boats with zero rinse, bilge, or anode maintenance, creating severe internal corrosion, moisture intrusion, and electrical oxidation behind shiny gelcoat that fools buyers who anchor on hour-meter readings.
- **PROOF:** Open Tides cut open five 2020–2021 saltwater center consoles under 100 hours (including a 47-hour Robalo R242 and <60-hour Sea Hunt Ultra 254) and found four out of five had severe hidden structural, plumbing, electrical, or corrosion defects invisible on a standard walk-around. ([source](https://www.youtube.com/watch?v=0zn8Wjn5z9Q))
