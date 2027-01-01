# Piloting, IFR/IMC & ATC (`265` walls · `33` code-provable [12.5%] · `232` informal-only · `50` Diamond S3)

> Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (232)

### `AVIA-327` — stabilizer_trim_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on unassisted manual trim wheels to recover a mistrimmed all-moving horizontal stabilizer at high dynamic pressure when opposing elevator deflection is simultaneously required to arrest a dive.
- **WHEN:** Sizing manual reversion jackscrew gearing and writing runaway-stabilizer recovery procedures for aircraft with trimmable horizontal stabilizers.
- **WHY:** Pulling aft on the control column to arrest a nose-down dive deflects the elevators upward, superimposing massive aerodynamic hinge moments across the stabilizer pivot directly onto the jackscrew threads; friction torque can exceed human one-handed cranking strength while the other hand holds the yoke, trapping the crew unless airloads are relieved by pitching down.
- **PROOF:** FAA JATR and NTSB Boeing 737 MAX flight-control reviews documenting that severely nose-down stabilizer mistrim creates aerodynamic hinge moments and jackscrew thread friction impossible to overcome manually with one hand while pulling the control column without first unloading airloads. ([source](https://www.faa.gov/sites/faa.gov/files/2021-08/Final_JATR_Submittal_to_FAA_Oct_2019.pdf))

### `AVIA-329` — stall_protection_logic (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT gate aural stall warnings on computed airspeed exceeding a low-speed validity cutoff without latching or flagging unreliable-airspeed deep-stall regimes.
- **WHEN:** Defining stall-warning validity predicates across degraded fly-by-wire control laws (e.g., Alternate Law) after pitot icing or air-data loss.
- **WHY:** When airspeed decays or iced probes report below the cutoff (60 kt CAS), invalidating AoA silences the stall warning precisely as the aircraft enters a deep stall; pushing the nose down raises CAS above 60 kt and re-triggers the alarm while pulling up silences it, inverting crew feedback and reinforcing the stall.
- **PROOF:** BEA Final Report on Air France Flight 447 and Safety Recommendation FRAN-2012-051: ADR logic invalidated AoA and silenced the stall warning whenever CAS fell below 60 knots, causing nose-down recovery inputs to sound the alarm and nose-up stall inputs to silence it. ([source](https://bea.aero/fileadmin/documents/docspa/2009/f-cp090601/pdf/f-cp090601.pdf))

### `AVIA-330` — sensor_voting_filtering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER treat agreement between two static or slowly drifting triplex sensors as proof that the third diverging sensor is faulty without physical rate-of-change and cross-kinematic consistency checks.
- **WHEN:** Implementing 2-out-of-3 majority voting on external aerodynamic probes exposed to common environmental freezing or clogging hazards.
- **WHY:** If two probes freeze simultaneously at an identical cruise value, they remain in tight mutual agreement while the single healthy probe tracks real pitch and speed changes; naive 2-of-3 voting isolates the sole working sensor, leaves the flight computer in Normal Law with frozen AoA, and suppresses alpha-floor protection until aerodynamic stall.
- **PROOF:** BEA Final Report on XL Airways Germany Flight 888T (A320-232, Nov 27, 2008): wash water froze two of three AoA vanes at a fixed cruise angle, causing triplex voting to reject the sole operating third vane and disable alpha-floor and stall protections in Normal Law. ([source](https://bea.aero/fileadmin/documents/docspa/2008/d-la081127e.en/pdf/d-la081127e.en.pdf))

### `AVIA-371` — fatigue_testing_and_fracture_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER apply periodic overpressure proof loads during full-scale fuselage fatigue qualification testing
- **WHEN:** When writing full-scale pressure-vessel or fuselage fatigue test spectra that insert periodic static proof-pressure spikes between load cycles
- **WHY:** Periodic overpressure proof loads induce local tensile plastic yielding at high-Kt notches like square window corners, which leaves a compressive residual stress field upon unloading that artificially lowers effective mean stress and retards fatigue crack growth by 6x to 14x compared with un-proofed service airframes.
- **PROOF:** de Havilland Comet 1 G-ALYP (Jan 10, 1954, 35 killed, 1,290 cycles / 3,600 hr) and G-ALYY (Apr 8, 1954, 21 killed, 900 cycles) vs ground fatigue rig with 1.12 atm proof every 1,000 cycles (double 0.56 atm ΔP) lasting 18,000 cycles, and post-crash test airframe failing in 1,830 cycles after 1,230 flights + 0.75 atm proof (3,060 total) per JST Failure Knowledge Database. ([source](https://www.shippai.org/fkd/en/cfen/CB1071012.html))

### `AVIA-387` — ground_effect_aerodynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER calibrate takeoff stall-warning stick shakers or V2 target speeds using free-air maximum lift coefficient and stall AoA without ground-effect testing
- **WHEN:** When modeling and testing one-engine-inoperative (OEI) takeoff rotation and V2 performance inside wing-span proximity to the runway
- **WHY:** Ground effect alters wingtip vortex downwash—raising lift at low AoA while lowering actual stall angle of attack and CLmax below free-air values—so stall-warning shakers calibrated to higher free-air AoA remain silent until a wing drops into an uncommanded roll.
- **PROOF:** NTSB AAR-12-02 / DCA11MA076 (2012) & Oct 10, 2012 Board report on Gulfstream G650 N652GD crash (April 2, 2011, Roswell, NM, 4 killed): overestimated in-ground-effect stall AoA kept stick shaker and pitch-limit indicators silent during an OEI V2 stall and fatal right wingtip strike. ([source](https://www.ntsb.gov/investigations/Pages/DCA11MA076.aspx))

### `AVIA-300` — helicopter_ground_resonance_recovery (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT stay on the ground or hesitate to pick up into a hover if ground resonance starts while sufficient rotor RPM is available.
- **WHEN:** During startup, liftoff, touchdown, or immediately after setting a three-or-more-bladed articulated-rotor helicopter down when unusual rocking and vibration begins and hover RPM is available.
- **WHY:** On the ground, rotor vibrations bounce through the airframe and landing gear at matching natural frequencies, amplifying in a positive-feedback ping-pong loop that destroys the airframe in seconds; breaking ground contact removes the landing gear bounce path and immediately stops the resonance.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance, citing the 2012 Para, Brazil Eurocopter AS350 medevac helicopter destruction and recovery procedure. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-301` — helicopter_ground_resonance_recovery (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT attempt to pick up off the ground if ground resonance begins when rotor RPM is too low to sustain a hover; instead shut off the engine and apply the rotor brake immediately.
- **WHEN:** During engine startup or shutdown on a helicopter with three or more articulated blades when ground resonance develops below hover-capable rotor RPM.
- **WHY:** Without sufficient rotor RPM the aircraft cannot break ground contact to interrupt the coupled rotor-to-landing-gear oscillation loop, leaving the fuselage rocking violently on the ground until the rotor and airframe shake apart; only cutting engine power and braking the rotor arrests the energy buildup.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance recovery when insufficient RPM is available to hover. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-305` — helicopter_vortex_ring_state_recovery (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT raise the collective to stop an unexpected descent when the helicopter starts shuddering abnormally, controls go sloppy, and uncommanded yawing begins at low airspeed.
- **WHEN:** During a slow approach or out-of-ground-effect hover below effective translational lift (under ~30 knots in a Robinson) with a sink rate above 300 ft/min and over 20% power.
- **WHY:** Because blade roots sit at the highest angle of incidence due to washout twist, upward airflow through the inner rotor disc during Vortex Ring State stalls the blade root; pulling up collective increases pitch and angle of attack further, deepening the root stall and accelerating the fall.
- **PROOF:** Fly High with Caro The Pilot on Vortex Ring State, detailing the steep tree-lined garden approach scenario and rotor blade root washout stall physics. ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-308` — helicopter_vuichard_recovery_technique (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT apply a fixed Robinson-style right-cyclic and left-pedal Vuichard recovery input blindly across different helicopter models without accounting for main-rotor rotation direction.
- **WHEN:** Executing a lateral Vuichard VRS escape maneuver across helicopters with opposite main-rotor rotation and power-pedal polarity (e.g., Robinson vs. Lama).
- **WHY:** The Vuichard technique uses tail-rotor thrust combined with matching cyclic to slide sideways out of the vortex ring; because a Lama's power pedal is opposite to a Robinson's, applying the wrong pedal and cyclic direction fights tail-rotor thrust instead of accelerating laterally into clean air.
- **PROOF:** Fly High with Caro The Pilot demonstrating the Vuichard Recovery Aviation Safety Foundation technique (up collective + left pedal + right cyclic in a Robinson vs. exiting left in a Lama). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-313` — helicopter_dynamic_rollover_recovery (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT continue pulling collective or hesitate to lower it if you feel or see one skid rising while the opposite skid remains anchored to the ground.
- **WHEN:** At the moment of liftoff when asymmetric skid release or uncommanded rolling begins around a grounded skid.
- **WHY:** Continuing to add collective increases the rolling moment around the pinned skid pivot, rapidly driving the center of mass toward and past the critical rollover angle in a fraction of a second instead of letting the aircraft settle squarely back down.
- **PROOF:** Pilot Yellow in-cockpit demonstration deliberately holding the right skid down while lifting the left skid to show how continuing to pull collective rotates the helicopter around the pinned skid. ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-383` — runaway_trim_recovery (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT flip stabilizer trim cutout switches to CUTOUT before electrically re-trimming a severe nose-down out-of-trim horizontal stabilizer back toward neutral
- **WHEN:** When executing runaway-stabilizer memory items at high airspeed after repeated uncommanded nose-down trim pulses
- **WHY:** High airspeed loads the horizontal stabilizer jackscrew so heavily that manual trim-wheel crank forces become physically immovable, trapping crews between exhausting elevator pull forces and re-enabling electric trim—which immediately rearms the runaway system.
- **PROOF:** NTSB ASR-19/01 (2019) and FAA JATR F3.10-A (2019): on Ethiopian Airlines 302 (Mar 10, 2019), the crew moved STAB TRIM CUTOUT to CUTOUT while still nose-down out-of-trim; unable to turn the manual trim wheel against aerodynamic loads, they re-enabled electric trim 32 s before impact, triggering another AND input 5 s later. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/asr1901.pdf))

### `AVIA-070` — asrs_part107_part61_currency_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue exercising Part 107 remote pilot privileges using a Part 61 recurrent certificate after your manned-aircraft flight review expires.
- **WHEN:** When an ASEL or rotorcraft pilot renews Part 107 currency via the 'Part 61 Pilots Recurrent' course and subsequently allows Part 61 flight currency to lapse.
- **WHY:** The Part 61 recurrent path remains valid only while maintaining a current Part 61 flight review; once manned currency expires, flying UAS without completing the 'Non-Part 61 Pilot Recurrent' course constitutes unauthorized Part 107 flight operations.
- **PROOF:** NASA ASRS Report ACN 28 (ASEL/rotorcraft pilot and Part 107 instructor flew UAS for months after Part 61 currency expired before taking Non-Part 61 Pilot Recurrent course) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-177` — atc_loa_vs_airspace_design_mismatch (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume published STAR floor altitudes guarantee procedural separation from neighboring departures unless the matching departure cap is codified in the active LOA.
- **WHEN:** Opening or working enroute sectors beneath newly redesigned arrival STARs where departures climb out from an adjacent ATC facility.
- **WHY:** If airspace offices omit the designed departure route and altitude ceiling (e.g., over GRD at 16,000 ft) from the inter-facility Letter of Agreement, the adjacent center climbs departures straight into the STAR's "at or above 17,000 ft" stream, forcing tactical stop-offs and vectors.
- **PROOF:** NASA ASRS ACN 20030: ZTL Center had to cap a KCAE departure at 16,000 ft and vector it clear of KCLT BANKR STAR arrivals because ZTL's Airspace office omitted the GRD/16,000 ft procedural separation rule from the ZTL-ZJX Letter of Agreement. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-199` — nmac_radio_reporting_phraseology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER report an airborne drone or traffic conflict to ATC using informal descriptions without explicitly stating the words "near miss" on the initial radio transmission if formal ATC NMAC logging is required.
- **WHEN:** Immediately after experiencing a close airborne traffic or UAV conflict during approach or terminal operations when reporting to Tower.
- **WHY:** ATC facility reporting criteria can hinge on explicit keyword triggers in the pilot's initial radio transmission; omitting the literal phrase "near miss" allows Tower to decline filing an official near-miss report even when a drone passes within 100 ft below the nose on final approach, forcing flight crew and dispatch to file separately.
- **PROOF:** NASA ASRS ACN 35025: An Airbus Captain on visual approach to SAN Runway 27 at 1,200 ft MSL passed less than 100 ft above a drone after REEBO and immediately reported it to Tower; the SAN Tower Controller later stated she would not file a near-miss report because the initial radio call did not include the exact phrase "near miss". ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-216` — balloon_common_carrier_assumption_of_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a commercial sightseeing hot air balloon operator is legally classified as a common carrier owed a heightened duty of care under California law.
- **WHEN:** Negligence and injury litigation arising from crash landings of recreational sightseeing hot air balloon rides in California.
- **WHY:** California courts hold that a balloon tour operator is not a common carrier subject to a heightened duty of care under Cal. Civ. Code § 2100 and that primary assumption of risk bars ordinary landing-impact claims, eliminating heightened-duty recovery.
- **PROOF:** Grotheer v. Escape Adventures, Inc. (Cal. Ct. App. 5th Dist. 2017): Appellate court held a balloon tour company is not a common carrier under Cal. Civ. Code § 2100 and affirmed summary judgment for defendants based on primary assumption of risk. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-219` — atc_comparative_negligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume under Florida tort law in FTCA suits that a pilot's fatal error at decision height supersedes prior ATC negligence as the sole proximate cause.
- **WHEN:** Litigating or assessing government air traffic controller liability under the FTCA (28 U.S.C. §§ 1346(b), 2671-2680) following an IFR decision-height crash in Florida.
- **WHY:** The Eleventh Circuit reversed a bench-trial defense judgment holding the pilot solely liable, ruling that under Florida negligence principles the pilot's intervening actions at decision height did not automatically supersede ATC negligence to absolve the United States.
- **PROOF:** Worthington v. United States, 21 F.3d 399 (11th Cir. 1994), reversing 807 F.Supp. 1545 (S.D.Ga. 1992) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-221` — ftca_multistate_atc_choice_of_law (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume the law of the state where an approach control facility is located governs substantive liability or wrongful death damages in a cross-border crash.
- **WHEN:** Handling an FTCA claim where alleged ATC negligence occurred at facilities in one or more jurisdictions (e.g., Dulles Approach in Virginia) and the crash occurred in another state (Maryland).
- **WHY:** Under FTCA lex loci delicti, the crash state's substantive law governs liability and the measure of wrongful-death damages (barring parents from recovering nonpecuniary losses for adult children), whereas lex fori governs only procedural remedies.
- **PROOF:** Spring v. United States, 833 F. Supp. 575 (E.D. Va. 1993) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-222` — faa_chart_tort_choice_of_law (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume issue-by-issue depecage will let plaintiffs apply District of Columbia substantive law to an FAA-chart claim when the crash occurred elsewhere.
- **WHEN:** Litigating multi-state aviation wrongful-death claims against the United States over an FAA chart published in Washington, D.C. in a forum whose conflict rules follow Indiana law.
- **WHY:** The Indiana Supreme Court held that Indiana rejects depecage and the Restatement (Second) policy-analysis component, creating a true conflict with D.C. choice-of-law rules and preventing fragmented issue-by-issue application of D.C. law.
- **PROOF:** Simon v. United States, 805 N.E.2d 798 (Ind. 2004) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-225` — multi_engine_takeoff_loss_of_control (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blindly hold standard V2 climb pitch after a violent takeoff jolt if asymmetric wing hydraulic loss could retract the leading-edge slats.
- **WHEN:** After takeoff rotation (145 knots) on a multi-engine jet when thrust loss and yaw follow a loud metallic crack and dead flight displays.
- **WHY:** Bled hydraulic pressure allows the damaged wing's slats to retract, raising its stall speed from 124 knots to 159 knots—6 knots above V2 (153 knots)—causing an immediate unrecoverable roll into a 90-degree bank and ground impact.
- **PROOF:** Pilot Debrief (Hoover) breakdown of American Airlines Flight 191, where FO James Dillard pitched to hold V2 (153 knots) per standard engine-out training after No. 1 engine separation severed left-wing hydraulics, stalling the slatless left wing at 325 ft AGL and crashing 31 seconds after liftoff. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-237` — air_ground_interlock_operations (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow the main landing gear to lift off the runway before verifying thrust reverser bucket doors are fully stowed and locked.
- **WHEN:** Transitioning from thrust-reverser deployment back toward flight on aircraft equipped with weight-on-wheels hydraulic cutoffs.
- **WHY:** As soon as main-gear weight-on-wheels switches sense the aircraft is airborne, the air/ground interlock cuts hydraulic power to the reverser door actuators to prevent in-flight deployment—leaving any un-stowed reverser buckets hydraulically trapped open in flight.
- **PROOF:** Mentour Pilot on PWA Flight 314 (737-200): Boeing issued a 1977 FCOM caution that weight-on-wheels switches cut hydraulic door-actuating power upon liftoff, stranding open reversers in flight. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-251` — flight_control_hydraulic_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design or operate leading-edge wing slats that retract automatically upon hydraulic pressure loss without positive mechanical retention.
- **WHEN:** During takeoff rotation at V2 speed if an engine or pylon separation severs wing hydraulic lines and bleeds pressure out.
- **WHY:** Uncommanded retraction of one wing's slats spikes its stall speed above V2 (from 124 kt to 159 kt versus a 153 kt V2 on the DC-10), stalling that wing while the opposite slatted wing keeps lifting and rolls the aircraft.
- **PROOF:** Pilot Debrief analysis of American Airlines Flight 191 (DC-10): pylon separation severed wing hydraulic lines, bleeding pressure so left slats retracted and raised left-wing stall speed from 124 kt to 159 kt—6 kt above the 153 kt V2. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-316` — processor_debt_maturity_cross_trigger (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow credit-card processing agreements to embed springing early-maturity dates tied to bond or note refinancing deadlines
- **WHEN:** Leveraged carrier extending merchant-acquiring contracts ahead of near-term senior secured note maturities
- **WHY:** Processors insert springing maturity clauses that snap a multi-year acquiring contract back to immediate expiration if secured notes miss a refinancing deadline; this creates an unbridgeable synchronization deadlock where bondholders refuse to refinance without intact card processing and the processor refuses to extend without refinanced debt.
- **PROOF:** Spirit Airlines 2024 Form 10-K (R17.htm): a July 2, 2024 processing amendment extended the term to Dec 31, 2025 but reverted to an Early Maturity Date of Dec 31, 2024 if senior secured notes due 2025 were not extended/refinanced by Sept 20, 2024 (extended twice to Oct 21 and Dec 23, 2024 before the Nov 18, 2024 bankruptcy). ([source](https://www.sec.gov/Archives/edgar/data/1498710/000149871025000008/R17.htm))

### `AVIA-320` — fleet_detention_cross_aircraft_liens (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite aircraft lease recovery assuming each repossessed airframe is encumbered only by its own airport or maintenance debts
- **WHEN:** Operating lessor leasing commercial jets to foreign carriers operating through jurisdictions with statutory fleet-wide detention liens
- **WHY:** Multiple foreign airport authorities, air-navigation agencies, and MROs hold statutory detention or fleet-lien rights allowing them to seize a lessor's specific jet until the defaulting airline's unpaid charges across its entire fleet—including aircraft owned by unrelated third parties—are paid in full.
- **PROOF:** Air Lease Corporation 2024 Form 10-K (p. 8): discloses that upon aircraft repossession, "we may be required to pay outstanding mechanics' liens, airport charges, navigation fees and other amounts secured by liens on the repossessed aircraft. These charges could relate to other aircraft that we do not own but were operated by the lessee." ([source](https://www.airleasecorp.com/storage/annual_reports/46f604e4-2540-4230-b246-b84049e42a1f.pdf))

### `AVIA-324` — slv_unenforceable_penalty_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ROI-targeted Stipulated Loss Value (SLV) schedules as default liquidated damages in New York-governed aircraft leases
- **WHEN:** Aircraft lessor asserting lease-rejection default damages based on fixed SLV schedules in U.S. Chapter 11 proceedings
- **WHY:** Standard SLV tables are calibrated to preserve lessor target equity IRR and tax-depreciation benefits rather than market residual loss; bankruptcy courts strike down SLV-based default claims as unenforceable penalties under UCC Article 2A and New York law, wiping out both the inflated claim and any parent guarantee tied to it.
- **PROOF:** In re Republic Airways Holdings Inc., 598 B.R. 118 (Bankr. S.D.N.Y. 2019), cited in Chapman & Cutler (p. 29): court held SLV liquidated-damages provisions engineered to guarantee a 4% lessor ROI (rather than approximate actual damages) violated NY public policy as unenforceable penalties, also voiding related guarantees. ([source](https://www.chapman.com/media/publication/1011_Chapman_Bankruptcy_and_Aircraft_Finance_0420.pdf))

### `AVIA-325` — section_1110_rejection_headfake (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a debtor airline's Bankruptcy Code § 1110(a) election to cure and perform as a permanent § 365 lease assumption
- **WHEN:** Aircraft lessor or EETC creditor navigating the 60-day automatic-stay window in a U.S. carrier's Chapter 11 reorganization
- **WHY:** A § 1110(a) election only temporarily lifts repossession risk while requiring current performance; the debtor can still reject the aircraft months later under § 365 after flying off engine green-time, forcing the lessor to litigate whether redelivery shortfalls are priority administrative claims or unsecured rejection damages.
- **PROOF:** Chapman & Cutler (Apr 2020, pp. 4, 12): stresses that § 1110(a) elections "do not qualify as an assumption of the lease under § 365," leaving the airline free to reject later; only post-petition breach of the § 1110(a) maintenance covenant (as in In re TWA) elevated return-condition damages to administrative-expense priority. ([source](https://www.chapman.com/media/publication/1011_Chapman_Bankruptcy_and_Aircraft_Finance_0420.pdf))

### `AVIA-340` — cabin_pressurization_hypoxia (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assign an identical auditory warning tone to two distinct failure modes separated only by ground-versus-air logic
- **WHEN:** When designing flight-deck aural alerting systems for takeoff configuration faults and cabin pressurization or altitude warnings
- **WHY:** Pilots conditioned to associate a specific horn signature with ground takeoff-configuration faults suffer expectation bias when it triggers during climb, misinterpreting an acute cabin-altitude emergency as a nuisance configuration or equipment-cooling issue until hypoxia incapacitates them.
- **PROOF:** AAIASB investigation of Helios Airways Flight 522 (Boeing 737-300, Grammatiko crash): an identical warning horn served both ground Takeoff Configuration Warning and in-flight High Cabin Altitude Warning (>10,000 ft, triggered at 12,040 ft), causing fatal misdiagnosis. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/HCY522))

### `AVIA-352` — structural_retention_kinematics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume missing vertical arrestor bolts on a pressure-seated door plug will cause immediate failure on flight one or be visible on walkarounds.
- **WHEN:** Designing or analyzing pressure-seated fuselage plugs whose load-bearing stop pads rely on vertical position maintained by shear/arrestor bolts.
- **WHY:** Under cabin differential pressure, friction at the 12 stop pads holds the plug in place during cruise, while brief low-g inertial unloading and depressurization transients allow the plug to ratchet upward incrementally over dozens of cycles until the stop pins clear the stop pads by ~0.5 inches and blow outward mid-climb.
- **PROOF:** NTSB Aviation Investigation Report AIR-25-04 (June 24, 2025, Sec. 1.10.1.3 & Findings 3-4, 11): Alaska Airlines Boeing 737-9 N704AL flew 510 hours / 154 cycles after delivery (Oct 31, 2023) with all 4 vertical arrestor and upper guide track bolts missing; QAR data showed 0.40-0.45 g excursions reducing effective plug weight from 63 lbs to 25 lbs as it ratcheted upward invisibly until separating at 14,830 ft on Jan 5, 2024. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/air2504.pdf))

### `AVIA-358` — cargo_containment_chemistry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an airtight cargo compartment without smoke detection or active suppression will self-extinguish fires by starving them of ambient oxygen.
- **WHEN:** When certifying cargo hold fire protection standards or auditing contract maintenance chains that move hazardous aircraft components.
- **WHY:** Passive Class D containment assumes combustion depends on external cabin air; self-oxidizing materials like chemical oxygen generators supply their own oxygen while burning at extreme temperatures, turning an unmonitored sealed hold into a blast furnace that destroys flight controls before pilots get any warning.
- **PROOF:** NTSB/AAR-97/06 (ValuJet 592, May 11, 1996; 110 killed): the NTSB faulted the FAA for not requiring smoke detection and suppression in Class D cargo holds and faulted ValuJet for poor oversight of contractor SabreTech after oxygen generators fed a catastrophic hold fire. ([source](https://www.ntsb.gov/safety/safety-recs/recletters/a97_56_77.pdf))

### `AVIA-370` — stall_recovery_human_factors (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT teach generic icing tailplane-stall recovery procedures (pull aft, raise flaps) on airframes that are aerodynamically immune to tailplane stall.
- **WHEN:** Monitoring pilot hears a stick shaker immediately after lowering flaps in icing conditions (within 1 second of selecting flaps 10°) on a turboprop regional aircraft.
- **WHY:** Exposing crews to tailplane-stall videos on non-susceptible aircraft creates negative training that primes aft column pull and uncommanded flap retraction (reinforced by single-pilot trainer habits), dumping wing lift right at stall onset and accelerating stall entry.
- **PROOF:** NTSB/AAR-10/01 (Colgan Air Flight 3407, 2010): Findings 14 and 38 confirmed the Q400 is not susceptible to tailplane stall, yet NASA icing video exposure and solo PA-28 CFI habits coincided with the FO retracting flaps from 10° to 0° 7 seconds after stick shaker onset. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1001.pdf))

### `AVIA-373` — fuselage_lap_joint_fatigue (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude minimum-gage pressurized skin from damage-tolerance inspection programs on the assumption of benign flapping decompression
- **WHEN:** When classifying pressurized fuselage skins or bonded tear-strap bays during damage-tolerance audits as self-evident fail-safe structure
- **WHY:** Tear straps that disbond from corrosion (reported on 737s starting 1974) cannot bridge the crack-tip load path, while co-linear Multi-Site Damage (MSD) cracks at adjacent rivet holes link up instantaneously into a supercritical fracture that unzips the crown before controlled flapping can occur.
- **PROOF:** 1978 14 CFR 25.571 Supplemental Structural Inspection Program (SSIP, effective Nov 1985) excluded 737 minimum-gage skin as "damage obvious or malfunction evident," disproven by Aloha Airlines Flight 243 N73711 on Apr 28, 1988 (NTSB/AAR-89/03) when 18 ft of upper fuselage crown separated at 24,000 ft. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `AVIA-380` — human_factors_alerting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate AC 25.1329-1C's 4-second test-pilot delay guideline into a certification design bound for line pilots facing cascading cockpit alerts
- **WHEN:** When performing Functional Hazard Assessments (FHA) to classify uncommanded flight-control or trim failures as Major rather than Catastrophic
- **WHY:** The 1-second recognition plus 3-second reaction rule was written to force test pilots to pause during clean, expected test runs; line crews hit simultaneously by stick shaker and disagree alerts experience cognitive overload and take far longer than 4 seconds to isolate the root fault.
- **PROOF:** FAA JATR (Oct 2019, O2.8-A–E) and NTSB ASR-19/01 (Sep 2019) found Boeing relied on an unsubstantiated 4-second rule (assuming ~1 deg trim at 0.27 deg/s) and simulated MCAS runaway in isolation without the simultaneous AoA-driven stick shaker, Master Caution, IAS DISAGREE, and ALT DISAGREE alerts. ([source](https://www.faa.gov/sites/faa.gov/files/2021-08/Final_JATR_Submittal_to_FAA_Oct_2019.pdf))

### `AVIA-394` — flight_envelope_mode_ux (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave dual pilot flight controls mechanically uncoupled without unambiguous dual-input prioritization cues, nor omit a clear cockpit display when flight computers detect inconsistent airspeed data.
- **WHEN:** When transient airdata sensor faults trigger silent or abrupt flight-control law degradation and force manual takeover across two pilot stations.
- **WHY:** Without an explicit cockpit diagnostic linking autopilot disconnect to computer-detected speed inconsistency, startled crews misread the casualty; meanwhile, uncoupled sidesticks provide no tactile cross-cockpit feedback, preventing the monitoring pilot from feeling sustained nose-up inputs holding the aircraft in a deep stall.
- **PROOF:** BEA Final Report Presentation, Air France Flight AF 447 (June 1, 2009, Airbus A330-203, 228 fatalities; report July 5, 2012): ice-crystal pitot obstruction triggered autopilot disconnection and reconfiguration to alternate law; BEA cited the "lack of a clear display in the cockpit of the airspeed inconsistencies identified by the computers" alongside startle-weakened task-sharing and unrecognized stall inputs. ([source](https://bea.aero/fileadmin/uploads/tx_elyextendttnews/presentation.rapport.final.05juillet2012.en_04.pdf))

### `AVIA-163` — autothrottle_lvl_chg_alt_hold_trap (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manually retard autothrottles to idle in LVL CHG and then snap into ALT HOLD without immediately verifying thrust recovery and airspeed trend.
- **WHEN:** Intercepting an approach early in a B737NG with Flaps 5, open speed window, and autothrottles engaged, then arresting a LVL CHG descent into ALT HOLD to honor an airspace floor.
- **WHY:** Pulling thrust to idle during LVL CHG and abruptly switching to ALT HOLD while heads-down reprogramming VNAV path leaves high-drag flaps out at idle/low thrust, bleeding airspeed rapidly (180 to 155 kts) as pitch holds altitude.
- **PROOF:** NASA ASRS ACN 20013: B737NG FO on HYDRR1 arrival to PHX 25L retarded throttles to idle in LVL CHG at Flaps 5/180 kts, leveled at 3,900 ft in ALT HOLD for Class B, and bled down to ~155 kts while setting up VNAV until pushing throttles to stops. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-205` — hydraulic_leak_synoptic_false_recovery (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stop troubleshooting at a benign Level 1 hydraulic QRH message without checking reservoir synoptics for active depletion, nor trust a post-shutoff quantity jump as system recovery.
- **WHEN:** In cruise when a minor hydraulic annunciation appears whose QRH lists no immediate actions, and pumps are subsequently turned off after observing falling reservoir quantity.
- **WHY:** A Level 1 annunciation can precede any low-quantity warning while a hydraulic leak rapidly drains the reservoir (e.g., 4.5 to 0.1 gal); shutting off the pumps can cause an unpressurized quantity rebound (e.g., jumping to 12.0 gal) that mimics fluid restoration, yet re-engaging pumps for approach still triggers system failure and leaves the aircraft without nose-wheel steering after landing.
- **PROOF:** NASA ASRS ACN 35033: At FL380 after a Level 1 #3 Hydraulic Elev annunciation whose QRH had no steps, a crew checked the Hydraulic Synoptic, saw #3 reservoir drop from 4.5 to 0.1 gal, and shut off #3 pumps—whereupon quantity displayed 12.0 gal within 2 minutes; re-engaging pumps at 5,000 ft triggered Hyd 3 Fail and lost nose-wheel steering after landing, requiring a tow. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-254` — flight_control_rigging_verification (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an EICAS "Flight Controls No Dispatch" alert after cable replacement using only computer module tests without checking surface movement from the yoke.
- **WHEN:** During post-maintenance power-up and troubleshooting after a C2 check or service bulletin that replaced primary aileron control cables.
- **WHY:** Flight-control computer diagnostics and static physical continuity checks cannot detect reversed roll polarity; only watching aileron deflection against cockpit yoke input catches crossed mechanical rigging.
- **PROOF:** Mentour Pilot on Air Astana Flight 1388 (Embraer 190-100LR maintained at OGMA in Portugal): after aileron cable replacement triggered "Flight Controls No Dispatch", technicians tested flight control modules and physical connections without checking how the ailerons moved when the yoke was moved. ([source](https://www.youtube.com/watch?v=5ywaMkMTwWk))

### `AVIA-282` — under_cowl_walkaround_blindspot (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count on a pilot or pushback tug walk-around to catch unfastened under-cowl latches on low-slung jet engines.
- **WHEN:** When evaluating the safety risk of leaving low-clearance under-wing engine fan cowl doors unlatched prior to morning departure.
- **WHY:** Under-wing engine nacelles sit so close to the tarmac that mechanics must lie down to fasten the bottom latches; from standing walk-around height, protruding handles and panel gaps go unnoticed until takeoff aerodynamic loads rip the doors off.
- **PROOF:** Overdue Work Order / AAIB finding on Heathrow A319 (G-EUOE): both the co-pilot and tug driver walked around the jet and missed protruding latch handles and a panel gap visible in training photos. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-295` — fastener_torque_and_thread_fit (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a bolt is the right diameter just because it threads smoothly into the nut and causes your torque-limiting screwdriver to slip or click.
- **WHEN:** Driving countersunk windshield or structural fasteners with a torque-limiting driver when an undersized diameter shares the target thread pitch.
- **WHY:** Matching thread pitch lets an undersized bolt engage and then slip inside the nut before reaching design clamping load, mimicking the feel of a calibrated driver slipping at target torque and leaving the panel unable to resist flight loads.
- **PROOF:** Small Mistakes, Big Disasters technical breakdown of BA 5390, showing 8C bolts shared the same thread spacing as 8D bolts, allowing them to screw in and slip inside the nut while feeling identical to the screwdriver's torque clutch. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-339` — sld_icing_aerodynamics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT alter flap configuration or execute rapid angle-of-attack transitions while holding or descending with suspected SLD runback icing aft of boots
- **WHEN:** When exiting a holding pattern or configuring for descent and approach after exposure to freezing drizzle or freezing rain
- **WHY:** Changing flap deflection or angle of attack shifts the chordwise pressure gradient across an aft-boot spanwise ice ridge, abruptly reversing aileron hinge moments from centering to hard-over deflection that overpowers both autopilot servos and flight-crew control forces.
- **PROOF:** NTSB/AAR-96/01 (ATR 72-212, Roselawn, 1994; 68 fatalities): the violent, unrecoverable roll upset from aileron hinge moment reversal occurred specifically as the aircraft changed configuration and angle of attack during descent from holding in SLD. ([source](https://forensicspot.com/cases/american-eagle-flight-4184))

### `AVIA-342` — microburst_windshear_gpws (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reduce engine thrust to recapture a glidepath when experiencing a sudden uncommanded airspeed surge and nose-up ballooning near convective weather
- **WHEN:** When flying final approach or departure beneath convective storms or virga where indicated airspeed abruptly spikes above target
- **WHY:** A microburst outflow ring begins with a strong headwind that transiently inflates indicated airspeed and lifts the aircraft above glidepath; pulling power back strips critical total energy seconds before entering the central downdraft and severe tailwind shear.
- **PROOF:** NTSB investigation of Delta Air Lines Flight 191 (L-1011 TriStar, DFW Runway 17L, Aug 2, 1985; 137 fatalities): initial microburst headwind caused an airspeed increase and ballooning that prompted throttle reduction immediately before a severe downdraft and >50 kt tailwind loss. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR8605.pdf))

### `AVIA-343` — microburst_windshear_gpws (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT follow standard flight-director pitch-down cues or sacrifice altitude to maintain normal target airspeed during reactive windshear escape
- **WHEN:** When a reactive GPWS windshear warning ("Windshear! Windshear! Windshear!") activates or sudden low-altitude airspeed loss occurs
- **WHY:** Normal flight-director pitch bars and airspeed-seeking recovery profiles pitch the nose down to regain indicated airspeed, accelerating descent into the ground inside a downdraft; survival requires trading kinetic energy for lift by pitching cleanly to the target attitude or alpha/stick-shaker limit.
- **PROOF:** FAA/NASA Windshear Training Aid & NTSB Delta 191 (1985; 137 fatalities): standard smooth instrument recovery failed against microburst energy loss, prompting mandatory TOGA maximum thrust and priority pitch attitude (e.g., 15° or stick-shaker/alpha-margin limit) overriding conflicting flight-director bars. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N726DA))

### `AVIA-347` — autoflight_mode_confusion (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume autothrottle airspeed protection remains active after disconnecting autopilot or selecting vertical modes that silently transition autothrottle to HOLD
- **WHEN:** When flying coupled or semi-manual approaches with autothrottle engaged while changing autopilot pitch or vertical-speed modes
- **WHY:** In automated flight decks where specific vertical-mode selections transition the autothrottle into HOLD, thrust levers remain idled without active speed-floor protection; a crew with an inaccurate mental model suffers automation surprise as energy decays silently below glidepath.
- **PROOF:** NTSB investigation of Asiana Airlines Flight 214 (Boeing 777, San Francisco, 2013): flight crew believed autothrottle protected target airspeed with autopilot off, unaware mode transitions placed autothrottle into HOLD and idled thrust levers, allowing fatal airspeed decay on visual approach. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1401.pdf))

### `AVIA-362` — autoflight_mode_logic (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER override autothrottles to idle during a Flight Level Change (FLCH) descent expecting low-speed wake-up protection to catch an airspeed decay.
- **WHEN:** Descending below the MCP target altitude on a Boeing 777 when FLCH SPD is selected and thrust levers are pulled aft to idle, annunciating HOLD on the FMA.
- **WHY:** Selecting FLCH SPD below the MCP altitude initiates a climb, prompting pilots to pull thrust to idle and triggering HOLD mode; unlike an armed/disconnected state, Boeing 777 A/T wake-up protection is explicitly inhibited in FLCH SPD and HOLD, leaving speed control completely dead.
- **PROOF:** NTSB/AAR-14/01 (Asiana Airlines Flight 214, 2013): at 1,550 ft with MCP altitude 3,000 ft, FLCH SPD plus manual idle thrust forced A/T into HOLD, disabling the 124-kt low-speed wake-up; speed decayed to 103 kt (Vref 132 kt) before seawall impact. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1401.pdf))

### `AVIA-364` — fly_by_wire_envelope_protection (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat the silencing of an Airbus stall warning during a high-pitch deceleration as evidence that the aircraft has recovered from an aerodynamic stall.
- **WHEN:** Operating in Alternate Law after unreliable airspeed reversion when measured airspeed drops below 60 knots during sustained nose-up pitch and heavy airframe buffet.
- **WHY:** Below 60 knots measured airspeed, the flight control computer classifies Angle-of-Attack data as invalid and mutes the stall warning; pitching nose-down accelerates speed back above 60 knots and re-triggers the alarm, conditioning startled pilots to pull back up to silence it.
- **PROOF:** BEA AF447 Investigation Update (May 27, 2011): during the 3 min 30 sec stall, speeds fell below 60 kt and silenced the stall warning as AoA exceeded 40° at -10,000 fpm; when the PF pitched down at 02:12:17, valid speed returned and the stall warning immediately reactivated. ([source](https://bea.aero/fileadmin/documents/enquetes/vol.af.447/point.enquete.af447.27mai2011.en.pdf))

### `AVIA-367` — sensor_voting_and_autothrottle (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume engaging the right-hand autopilot (CMD B) isolates the autothrottle from an unflagged erroneous left-hand radio altimeter.
- **WHEN:** Intercepting an ILS glideslope from above (e.g., 2,000 ft at 5.5 NM) on CMD B when the left radio altimeter intermittently sends a negative height (-8 ft) marked as normal data.
- **WHY:** On the Boeing 737-800, the autothrottle defaults exclusively to the left radio altimeter unless flagged unserviceable; triggering RETARD FLARE at 1,950 ft initially mimics the expected descent deceleration from above glideslope, masking idle thrust until the right A/P pitches into a stall.
- **PROOF:** Dutch Safety Board Report M2009LV0225_01 (Turkish Airlines Flight 1951, May 2010): left RA transmitted -8 ft classified as 'normal' while right PFD/CMD B read true height; A/T entered RETARD FLARE at 1,950 ft (5.5 NM vs 6.2 NM norm), stalling the 737-800 at 460 ft (9 fatalities). ([source](https://catsr.vse.gmu.edu/SYST460/TA1951_AccidentReport.pdf))

### `AVIA-303` — helicopter_rotor_and_gear_airworthiness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT operate a three-or-more-bladed articulated helicopter with defective lead-lag dampers, poorly serviced landing-gear shock absorbers, uneven tire pressures, or uncorrected blade ice, moisture, or track-and-balance anomalies.
- **WHEN:** During preflight inspection and maintenance release before ground runs or landings, especially in frost, snow, moisture, or gusty conditions.
- **WHY:** Faulty drag dampers let blades space unevenly off symmetry while uneven mass from frost, moisture, or debris throws the rotor out of track and balance; combined with degraded gear damping or uneven tire pressure, the landing gear and rotor couple at the same frequency and escalate into destructive ground resonance.
- **PROOF:** Fly High with Caro The Pilot breakdown of rotor drag-hinge dampers, 120-degree blade spacing, track-and-balance ice/moisture asymmetry, shock absorber maintenance, and tire pressure factors in ground resonance. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-306` — helicopter_approach_profile_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT decelerate below effective translational lift (around 30 knots in a Robinson) while maintaining a descent rate greater than 300 feet per minute with more than 20% power applied.
- **WHEN:** Flying steep approaches over obstacles like trees, tailwind approaches, or descending under power toward a confined landing zone.
- **WHY:** Entering the simultaneous regime of airspeed below effective translational lift, sink rate exceeding 300 ft/min, and power above 20% traps the helicopter inside its own downwash, forming a self-reinforcing turbulent vortex ring around the rotor that destroys lift and causes uncontrollable yaw and rapid descent.
- **PROOF:** Fly High with Caro The Pilot Golden Rule for avoiding Vortex Ring State (reduce descent rate below 300 ft/min before reducing airspeed below 30 knots) and 3-condition threshold. ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-310` — helicopter_dynamic_rollover_mechanics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely on lowering the collective or applying counter-cyclic to save a helicopter once the center of gravity has crossed over the hooked skid's pivot point.
- **WHEN:** During a takeoff or slope/snag liftoff where one skid is caught on the ground and roll angle progresses past the critical balance point into static rollover.
- **WHY:** While counter-cyclic and lowering collective arrest dynamic rollover before the center of mass crosses the fulcrum, once the center of gravity passes over the pivot point gravity itself pulls the airframe over so neither dropping collective nor full opposite cyclic can flatten the helicopter back onto its skids.
- **PROOF:** Pilot Yellow explaining the boundary between dynamic rollover (recoverable with counter-cyclic and lower collective) and static rollover (CG past pivot point). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-326` — flight_control_law_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER grant an automated pitch-trim stability augmentation loop multi-cycle stabilizer authority from a single unvoted Angle-of-Attack vane or allow manual electric trim to pause rather than latch-reset the loop.
- **WHEN:** Designing or certifying derivative Speed Trim System or envelope-protection sub-functions with authority over high-rate horizontal stabilizer actuators.
- **WHY:** A single failed or jammed AoA vane injects persistent false high-AoA commands; if manual thumb-switch trim merely pauses the function for a fixed timer (e.g., 5 seconds) without requiring true dual-sensor AoA transition below threshold, the automation repeatedly re-triggers nose-down stabilizer steps until hitting full nose-down travel.
- **PROOF:** FAA Joint Authorities Technical Review (JATR) and U.S. Senate Commerce findings on Boeing 737 MAX MCAS: authority escalated from 0.6 deg to 2.5 deg per 9.26-second nose-down stabilizer activation on a single FCC AoA input, with manual electric trim only imposing a 5-second pause before re-firing. ([source](https://www.faa.gov/sites/faa.gov/files/2022-08/737_RTS_Summary.pdf))

### `AVIA-328` — sensor_voting_filtering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER rely on a fixed-window transient spike filter atop triplex mid-value sensor voting without cross-parameter plausibility bounds and per-source fault latching.
- **WHEN:** Implementing median/mid-value selection and spike-rejection logic across triplex ADIRUs feeding primary fly-by-wire computers.
- **WHY:** An internal bus or label-corruption fault inside one ADIRU can emit periodic high-amplitude spikes whose inter-arrival spacing matches the spike-filter window (1.2 s on QF72), aliasing past transient rejection and tricking the flight control primary computer into commanding violent pitch-down maneuvers.
- **PROOF:** ATSB Investigation Report AO-2008-070 (Qantas Flight 72, Airbus A330-303 VH-QPA): Northrop Grumman LTN-101 ADIRU 1 mislabeled altitude data as +50.625 deg AoA spikes; two spikes arriving 1.2 seconds apart bypassed the FCPC PRIM spike filter and commanded an uncommanded -8.4 deg nose-down upset injuring 119 occupants. ([source](https://www.atsb.gov.au/investigations/ao-2008-070))

### `AVIA-332` — autoflight_sensor_authority (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER allow a single unvoted radio altimeter channel to command autothrottle idle RETARD without cross-channel comparison and barometric or glideslope plausibility gating.
- **WHEN:** Designing automatic flare, thrust-retard, and approach-mode authority transitions in commercial autothrottle computers.
- **WHY:** A single failed radio altimeter outputting below-ground altitude (-8 ft) convinces the autothrottle that the aircraft is flaring for touchdown hundreds of feet in the air, pulling thrust levers to idle while flight directors pitch up to hold glideslope until aerodynamic stall.
- **PROOF:** Dutch Safety Board (OVV) / NTSB investigation of Turkish Airlines Flight 1951 (B737-800 TC-JGE, Feb 25, 2009): an erroneous -8 ft reading from the sole polled left radio altimeter triggered autothrottle RETARD to idle without cross-checking the right altimeter, causing an approach stall. ([source](https://catsr.vse.gmu.edu/SYST460/TA1951_AccidentReport.pdf))

### `AVIA-333` — autoflight_mode_confusion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER transition an active autothrottle silently into a servo-disengaged HOLD state with inhibited low-speed wake-up protection when a pilot overrides thrust during non-autoland approach modes.
- **WHEN:** Specifying autothrottle mode state machines across Flight Level Change (FLCH), manual lever overrides, and minimum-speed protection.
- **WHY:** Pilots see the autothrottle switch still armed and expect automatic speed protection, whereas manual idle placement during FLCH enters THR HOLD with servos disengaged and automatic wake-up suppressed in specific autopilot/flight-director states, letting airspeed decay silently to impact.
- **PROOF:** NTSB Final Report on Asiana Airlines Flight 214 (B777, SFO, July 6, 2013) and FAA flight-test item RI-12: selecting FLCH while below MCP altitude then manually retarding throttles placed the autothrottle in THR HOLD with low-speed wake-up inhibited, allowing speed decay into a stall. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1401.pdf))

### `AVIA-334` — air_ground_interlock_logic (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER gate ground-spoiler and thrust-reverser deployment on simultaneous compression of BOTH main-gear oleo struts or symmetric high wheel spin-up without single-gear fallback logic.
- **WHEN:** Designing Weight-on-Wheels (WOW) air-to-ground safety interlocks for lift-dumping spoilers and engine thrust reversers.
- **WHY:** During a banked crosswind landing on a flooded runway, one main gear touches down softly below the strut-compression threshold (6,300 kg) while standing water causes hydroplaning below the wheel-speed threshold (72 kt); the conjunctive interlock blocks spoilers and reversers for critical seconds, preserving wing lift and preventing braking.
- **PROOF:** Lufthansa Flight 2904 (Warsaw, Sep 14, 1993, A320 D-AIPN) investigation: conjunctive dual-strut 6,300 kg compression and >72 kt wheel-speed conditions locked out spoilers and thrust reversers for 9 seconds (1,525 m down a 2,800 m wet runway), causing a 72-knot overrun. ([source](https://www.baaa-acro.com/sites/default/files/2020-10/D-AIPN.pdf))

### `AVIA-335` — control_law_gain_scheduling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER allow unvoted or unheated air-data probe inputs to directly schedule high-authority thrust-vectoring or control-law gain blending without cross-checking inertial-derived velocity.
- **WHEN:** Scheduling nonlinear fly-by-wire gain blending on dynamic pressure/airspeed or substituting flight-test air-data probes.
- **WHY:** Ice inside an unheated probe starves pitot pressure and outputs falsely low airspeed; the control law assumes near-stall flight and scales up aerodynamic and thrust-vectoring gains, turning small commands at actual high dynamic pressure into divergent structural oscillations.
- **PROOF:** NASA X-31 Mishap Investigation (Ship #1 BuNo 164584, Jan 19, 1995): ~0.5 cm of ice in an unheated replacement Kiel probe fed erroneously low airspeed to FBW control laws, boosting thrust-vectoring gains at high true airspeed and causing violent departure. ([source](https://aircrafticing.grc.nasa.gov/1_2_4_2.html))

### `AVIA-302` — helicopter_ground_resonance_prevention (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT apply abrupt or uneven cyclic or collective inputs while on the ground, or perform hard or bumpy running landings in an articulated-rotor helicopter.
- **WHEN:** During ground operations, running landings on rough terrain, or touchdowns in a helicopter with three or more blades and lead-lag drag hinges.
- **WHY:** An abrupt control input or landing impact bump displaces the articulated blades unevenly around their lead-lag hinges, shifting the rotor center of gravity off the rotational axis so unbalanced centrifugal forces feed directly into the landing gear and ignite ground resonance.
- **PROOF:** Fly High with Caro The Pilot on Helicopter Ground Resonance triggers (unintended rotor inputs, hard landings, and running landings on bumpy terrain). ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-309` — helicopter_vortex_ring_state_recovery (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT pull up on the collective immediately after lowering it and pitching forward during a standard VRS recovery before forward airspeed builds and shuddering clears.
- **WHEN:** Recovering from Vortex Ring State using the standard lower-collective and forward-cyclic dive maneuver when sufficient altitude exists.
- **WHY:** Raising collective before forward cyclic accelerates the rotor disc out of the turbulent downwash ring re-stalls the inner blades and traps the helicopter back inside the vortex, whereas holding the forward attitude briefly lets airspeed build and clears the disc into clean airflow before climbing out.
- **PROOF:** Fly High with Caro The Pilot citing the helicoptertrainingvideos.com 6,000 ft VRS training demo ("lower collective, hold that attitude for a second, wait for it, airspeed's building, keep the trim, right pedal, now up collective"). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-311` — helicopter_takeoff_and_hover_check (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT yank into a maximum-power takeoff or push forward cyclic immediately after lifting into a low hover without first rising slowly to a ~3-foot hover and confirming both skids are completely free.
- **WHEN:** Taking off from logs, brush, snow, ice, mud, wet freezing concrete, or unimproved pads after setting down or unloading passengers.
- **WHY:** A flexible branch, log snag, mud suction, or frozen surface can hook over or hold one skid and flex upward invisibly during a low hover; applying max power and forward cyclic while tethered pivots the helicopter violently around the hooked skid toward the ground.
- **PROOF:** Pilot Yellow lakeside log-landing story at 150-200 flight hours where a long flexible branch hooked over his skid flexed into the hover and pitched him nose-down/left on max-power takeoff until the branch broke. ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-384` — tiltrotor_stability_control (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT allow forward airspeed to decay below 40 knots while descending steeper than 800 fpm in a tiltrotor attempting to bleed off excess altitude
- **WHEN:** When a tiltrotor arrives high on approach in helicopter or conversion mode and the crew steepens descent while decelerating
- **WHY:** The proprotors descend directly into their own turbulent downwash (vortex ring state / power settling); slight lateral asymmetry stalls one proprotor before the other, causing sudden asymmetric lift loss and an uncommanded, unrecoverable roll toward the stalled rotor.
- **PROOF:** CRS Report IB86103 (2002) and USMC JAG Summary (July 27, 2000) on the April 8, 2000 Marana, AZ MV-22 Osprey crash (19 Marines killed): arriving 2,000 ft high at night, the crew slowed under 40 kt and descended >1,000 fpm (over 2,000 fpm vs. 800 fpm limit), entering vortex ring state and fatal roll. ([source](https://www.everycrsreport.com/reports/IB86103.html))

### `AVIA-009` — airline_spare_parts_dispatch_readiness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT send an airline fleet's sole spare safety-critical avionics processor (FQIS) away to external test programs without retaining an inspected, serviceable spare on hand.
- **WHEN:** When introducing and operating a new commercial aircraft fleet (e.g., initial Boeing 767 deliveries) with minimal component spare depth.
- **WHY:** If the sole fleet spare is unavailable or returns defective from external testing, a single component failure forces prolonged operations on Minimum Equipment List workarounds with degraded system redundancy across the fleet.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' on the July 1983 Air Canada Boeing 767 C-GAUN incident, Air Canada's only spare FQIS processor was overseas in a manufacturer test program and arrived defective when recalled, leaving the entire fleet with zero replacement backup. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-012` — avionics_redundancy_failover_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT design dual-channel safety-critical avionics processors (such as a Fuel Quantity Indicator System) such that a single-channel fault locks the system onto the failed channel instead of automatically transferring to the healthy channel.
- **WHEN:** When a fault occurs in one processing channel of a dual-redundant cockpit instrumentation computer.
- **WHY:** Failure to complete automatic fault isolation and channel transfer leaves the system frozen on the broken channel, causing total loss of cockpit instrument indication despite an intact redundant channel.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' detailing the July 1983 Air Canada Boeing 767 C-GAUN incident, a design flaw in the FQIS processor prevented automatic failover from defective channel 2 to healthy channel 1, causing all cockpit fuel gauges to go dark until a technician manually pulled both breakers and reset channel 1 only. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-021` — flight_management_automation_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on a two-pilot glass-cockpit Flight Management System (FMS) to detect, sanity-check, or reject erroneous pilot-entered fuel or performance data.
- **WHEN:** When entering fuel and flight-planning parameters into an automated glass-cockpit FMS on a two-crew wide-body aircraft lacking an onboard flight engineer.
- **WHY:** Without a third crewmember providing an independent human backup, the automated system propagates garbage-in-garbage-out inputs without warning, silently corrupting all downstream range and fuel burn outputs.
- **PROOF:** As recounted in 'The WORST Pilot Mistakes In Aviation!' on the 1983 Air Canada Boeing 767 (registration C-GAUN, Ottawa to Edmonton), removing the flight engineer left two pilots whose FMS blindly computed fuel burn, range, climb, and descent profiles under garbage-in-garbage-out behavior without flagging bad entered data. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-052` — asrs_pitot_loss_ahrs_cascade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an iced-over pitot tube and lost airspeed indication as an isolated minor failure compensable with GPS groundspeed on integrated glass-panel avionics.
- **WHEN:** When descending through icing conditions and pitot heat fails, causing loss of pitot airspeed input on an AHRS-equipped glass cockpit.
- **WHY:** Loss of pitot input alone can corrupt AHRS air-data aiding, cascading within moments into intermittent heading dropouts, false dangerous-attitude flags in standard-rate turns, and total glass-panel faults across attitude, HSI, glideslope, and altimeter down to minimums.
- **PROOF:** NASA ASRS Report ACN 3: BE58 lost pitot heat below 8,000 ft in minimal icing; within moments AHRS flagged false attitudes in holding turns and the entire glass panel faulted repeatedly, forcing backup-instrument ILS flight to 300 ft / 1/2-mile minimums. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-056` — asrs_nonstandard_climb_for_go_around (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue a bare altitude climb instruction instead of standard go-around or missed-approach phraseology to cancel a landing clearance on final.
- **WHEN:** When cancelling an active landing clearance on short final, especially in environments bounded by international borders, adjacent parallel traffic, or high terrain.
- **WHY:** Ambiguous or garbled climb clearances mixed with similar company callsigns delay pilot recognition that landing clearance is cancelled and omit lateral escape instructions, pushing an unplanned go-around toward border airspace, conflicting parallel runway traffic, or nearby 7,900-ft terrain.
- **PROOF:** NASA ASRS Report ACN 9: On visual approach to ELP Runway 22, Tower issued climb-to-7,000 instructions to another company callsign and then to the crew without standard 'go around' phraseology, forcing a late 1,500-AGL go-around boxed in by Ciudad Juarez, parallel traffic, and 7,900-ft terrain. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-062` — asrs_cabin_crew_jumpseat_shortfall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER staff or dispatch an aircraft cabin zone with more working flight attendants than there are belted, shoulder-harnessed jumpseats available in that zone.
- **WHEN:** When scheduling or operating narrowbody flights (e.g., A321) where three main-cabin flight attendants work the aft galley area.
- **WHY:** During sudden severe turbulence, crew members cannot safely transit the aisle to remote door jumpseats (such as 3L) while fighting negative-G lift, leaving the excess flight attendant unrestrained and exposed to severe ceiling impact injury.
- **PROOF:** NASA ASRS Report ACN 16: On an A321 staffed with three flight attendants in the main cabin, sudden turbulence hit while only two single belted/harnessed jumpseats existed in the aft, leaving the third flight attendant unable to reach 3L and completely unrestrained. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-068` — asrs_non_radar_random_direct_handoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hand off an aircraft on a random direct route outside radar coverage instead of an approved non-radar route.
- **WHEN:** When transferring an IFR aircraft (e.g., Cessna Caravan at 11,000 ft) into a sector where it is below radar coverage across high terrain and active military airspace.
- **WHY:** The receiving controller's scope cannot display waypoints along an unapproved random direct track without radar returns, violating FAAH 7110.65 and stripping terrain and military-airspace separation assurance until rerouted to a VOR within NAVAID service limits.
- **PROOF:** NASA ASRS Report ACN 25 (ZLC ARTCC controller received non-radar Cessna Caravan at 11,000 ft on random direct route to KSGU across high terrain and military airspace) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-073` — asrs_apu_generator_intermittent_load_dispatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT release an aircraft requiring continuous APU electrical backup into flight after an unaddressed APU generator load-drop repeats across engine shutdowns.
- **WHEN:** When operating an unverified-ETOPS or maintenance ferry flight (e.g., B767) whose APU generator previously dropped the electrical bus on engine shutdown, even if one ground test passes.
- **WHY:** A single successful ground load-transfer test masks an intermittent APU generator/bus fault; relying on that APU in flight risks cascading loss of navigation and communication systems during repositioning, forcing an air turnback.
- **PROOF:** NASA ASRS Report ACN 31 (B767 APU generator failed repeatedly to pick up load on engine shutdown at ZZZ and ZZZ2, culminating in inflight loss of nav/comm systems) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-082` — asrs_polar_satlink_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Iridium SATLINK data messaging for time-critical operational coordination on polar routes under the assumption of near-real-time delivery.
- **WHEN:** After switching aircraft data communications from SATCOM to Iridium SATLINK while operating on high-latitude polar routes (e.g., over ABERI intersection).
- **WHY:** Polar SATLINK data routing can introduce severe asymmetric delivery latencies—50 minutes aircraft-to-dispatch and 20 minutes dispatch-to-aircraft—breaking timely operational or contingency coordination if treated as interactive datalink.
- **PROOF:** NASA ASRS Report ACN 510 (Polar route over ABERI: XA:25 crew message took 50 minutes to reach dispatch at XB:15; XB:16 reply took 20 minutes to arrive at XB:36) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-083` — asrs_star_via_vs_descend_via (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER descend to an 'expect' or published STAR crossing altitude when cleared 'via' an RNAV arrival unless ATC explicitly issues a 'descend via' clearance.
- **WHEN:** During late-stage arrival amendments (<30 NM from fix) involving hurried FMC reprogramming after prior 'expect' crossing-altitude advisories.
- **WHY:** Rapid FMC reprogramming pressure causes crews to misread a lateral 'via [STAR]' clearance as a vertical 'descend via' clearance and descend to an unpublished/unassigned 'expect' altitude, producing an immediate altitude excursion and airborne conflict.
- **PROOF:** NASA ASRS Report ACN 511 (B737 crew initiated descent toward 12,000 ft 'expect' crossing at ESSPO after ATC cleared them 'via the ESSPO 1 RNAV arrival', causing an altitude excursion) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-086` — asrs_tower_uncoordinated_tracon_turn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER turn an IFR aircraft on a visual approach off its final heading for VFR pattern traffic while it remains inside TRACON airspace without prior TRACON coordination.
- **WHEN:** After TRACON transfers radio communications for a straight-in visual approach (4-5 mile final) before the aircraft enters delegated tower airspace.
- **WHY:** Communications transfer does not confer lateral vectoring authority outside tower airspace limits; turning an IFR arrival out of final inside TRACON airspace injects it directly into adjacent-airport arrival flows under TRACON separation.
- **PROOF:** NASA ASRS Report ACN 517 (Tower turned IFR visual-approach aircraft from 240 to 200 heading outside its airspace in TRACON airspace, conflicting with south-landing traffic at an adjacent airport) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-089` — cabin_crew_rest_minimums (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict an enclosed crew rest facility to a single flight attendant while displacing remaining relief crew to rest in an active passenger cabin.
- **WHEN:** During long-haul air carrier cruise operations enforcing distancing or single-occupancy limits on dedicated crew rest facilities.
- **WHY:** Isolating one flight attendant inside the rest facility removes immediate backup if that crew member suffers a sudden medical emergency and leaves fewer than the required minimum flight attendants to fight an inflight fire, gather equipment, and communicate with the flight deck, while cabin break seats expose resting crew to PA announcements, open window-shade light, foot traffic, and passenger noise.
- **PROOF:** NASA ASRS ACN 522: An air carrier flight attendant reported that limiting the crew rest facility to one FA forced other FAs into passenger-zone break seats near families with infants/toddlers and a malfunctioning video system, causing fatigue and leaving insufficient rest-facility personnel for medical emergencies or minimum-crew fire response. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-091` — star_expect_altitude_fms_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT descend to a charted "expect" altitude pre-loaded in the FMS when cleared direct to resume a STAR at an assigned altitude without an explicit "descend via" clearance.
- **WHEN:** When ATC vectors an aircraft off a STAR, assigns a hard altitude, and then clears it direct to a fix to resume the arrival where downstream fixes carry charted "expect" altitudes.
- **WHY:** Pre-briefing and loading informational "expect" altitudes into the FMS creates a false constraint cue on the flight deck; after re-joining the arrival on a "direct" clearance, crews mistake the FMS-displayed "expect" altitude for a mandatory hard restriction under a "descend via" clearance and vacate their assigned altitude prematurely.
- **PROOF:** NASA ASRS ACN 524: Cleared to maintain 6,000 ft and direct BOJID to resume the BOJID2 Arrival into KPHL, the crew followed the pre-loaded "expect 4,000" altitude at FERUS in the FMS and descended through 5,300 ft between BOJID and HIFAL—the second identical pilot deviation at that exact location and altitude in two months. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-098` — wildfire_tfr_vertical_clearance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an IFR preferred route cleared above the vertical ceiling of a wildfire TFR is clear of hazardous smoke or convective turbulence.
- **WHEN:** When ATC clears or refuses to reroute an IFR flight on a preferred route passing directly over an active wildfire TFR above its published altitude limit (e.g., >9,000 ft).
- **WHY:** A wildfire TFR's vertical ceiling only separates traffic from aerial firefighting operations and does not contain smoke plumes or pyro-convective energy; overflying the fire above the TFR exposes the cockpit to dense smoke causing eye irritation and reduced visibility, plus towering cumulus and convective cells.
- **PROOF:** NASA ASRS ACN 1500: Center refused to reroute an IFR pilot around a wildfire TFR because the preferred route placed the aircraft above the TFR's 9,000 ft ceiling; flying over the fire exposed the pilot to burning-eye smoke and forced a diversion away from a towering cumulus and green ADS-B radar returns 20 nm ahead. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-104` — asrs_engine_out_volcanic_ash_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select a default company Engine-Out missed approach procedure without plotting its lateral path against active volcanic ash SIGMETs
- **WHEN:** When departing or shooting approaches near active volcanoes with ash plumes and SIGMET areas extending from the surface through missed-approach altitudes
- **WHY:** Company Engine-Out special procedures optimize obstacle/climb gradients around terrain and can route directly between volcanoes (e.g., Pacaya and Agua at MGGT) straight through active volcanic ash clouds where the published VOR missed approach remains clear
- **PROOF:** NASA ASRS ACN 1506: Air carrier Captain arriving MGGT Runway 20 discovered the company Engine-Out procedure split the gap between Pacaya and Agua directly through active volcanic ash SIGMETs (surface to 14,000 ft), unlike the VOR Z Runway 20 missed approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-105` — asrs_recat_wake_turbulence_tailwind (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply tight RECAT wake-turbulence spacing and minimum runway-occupancy compression when a tailwind is present on final approach
- **WHEN:** During heavy-jet arrivals (such as MD-11) on close-in final approach in tailwind conditions with Tower expediting runway clearance
- **WHY:** A tailwind on final approach holds the preceding aircraft's wake vortices directly along the glide path rather than blowing them clear, causing trailing aircraft to fly through persistent vortices while slow and close to the ground
- **PROOF:** NASA ASRS ACN 1509: MD-11 Captain on MEM arrival reported RECAT spacing combined with tight close-in approaches and tailwinds held preceding aircraft vortices directly on the glide path, causing avoidable wake vortex encounters ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-108` — asrs_vfr_tower_ifr_separation_handoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hand off an IFR arrival on a visual approach to a VFR Tower lacking IFR-separation authority when another IFR arrival is circling to the same runway without visual acquisition
- **WHEN:** When sequencing an IFR visual approach and an IFR ILS-to-circle approach to the same active runway at an airport whose Tower operates under a VFR LOA
- **WHY:** A VFR Tower is not authorized under its LOA to provide IFR separation; if the visual-approach pilot repeatedly fails to spot the circling traffic and Approach imposed no altitude restrictions, the two IFR aircraft converge opposite-direction within 1 mile
- **PROOF:** NASA ASRS ACN 1512: Chino VFR Tower controller reported SCT Approach switched an IFR MU2 on a visual approach while an IFR BE33 was circling from ILS 26R to Runway 3; MU2 never acquired BE33 and passed opposite-direction under 1 mile apart ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-115` — asrs_premature_tower_handoff_parallel_runways (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER switch an arrival to Tower frequency before the aircraft is established on final course and clear of parallel-runway traffic
- **WHEN:** When vectoring arrivals to closely spaced parallel runways (such as JFK Runway 4L and 4R) controlled by separate Local Tower frequencies
- **WHY:** If an unestablished aircraft is switched prematurely and tunes the wrong Local frequency while overshooting final, neither Approach nor the target Local controller has radio contact while the aircraft conflicts with parallel-runway arrivals
- **PROOF:** NASA ASRS ACN 1521: JFK Local 2 Tower controller reported a Runway 4L arrival switched prematurely before establishing on course checked in on Local 2 instead of Local 1, then overshot final into conflict with a Runway 4R arrival while off both Local 1 and Approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-117` — asrs_speed_tape_logbook_placarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply speed tape as a Temporary Repair (TR) to flight-surface structure without creating a dedicated logbook placard, discrepancy entry, and mandatory re-inspection interval.
- **WHEN:** When executing or releasing a Temporary Repair using speed tape on aerodynamic surfaces such as a B737-800 horizontal stabilizer leading edge.
- **WHY:** Recording the application only in aircraft damage history without a logbook placard or follow-on inspection schedule hides the open airworthiness limitation from subsequent flight crews and line maintenance, allowing the aircraft to operate indefinitely on an uninspected temporary repair.
- **PROOF:** NASA ASRS ACN 1523: A B737-800 flew for over 16 months after speed tape was applied to a damaged right horizontal stabilizer leading edge in January 2011 because no logbook placard form or follow-on inspection requirement was entered (only a right wheel well vapor barrier placard existed). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-128` — asrs_atc_fusion_radar_false_targets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue working terminal arrivals in multi-sensor FUSION radar mode once a contributing radar site fails or phantom discrete-code targets appear.
- **WHEN:** In TRACON approach control whenever a contributing radar sensor fails or phantom targets track outbound/converging near active ILS localizers.
- **WHY:** A degraded sensor input causes FUSION to reflect and synthesize false discrete-code targets on converging paths with live arrivals, forcing controllers to issue spurious traffic alerts and eroding pilot confidence in genuine ATC conflict advisories.
- **PROOF:** NASA ASRS ACN 3502: At SCT TRACON, after one San Diego radar failed, FUSION generated multiple false discrete-code targets converging within 1–2 miles of B737 arrivals on the 25L ILS; switching immediately to single-sensor mode eliminated all false targets. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-140` — asrs_visual_sep_active_departure_corridor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Tower visual separation or management accommodation to route low-altitude crossing aircraft across an active jet departure corridor.
- **WHEN:** Authorizing or sequencing slow/loitering VFR or photo-mission flights at ~1,000-2,000 ft across the initial climb path of departing turbine aircraft.
- **WHY:** High climb rates of departing jets close horizontal and vertical separation inside 0.5 NM within seconds of liftoff, outpacing visual-separation reaction times and causing radar tag merges and terminal conflict alerts directly in the initial climb segment.
- **PROOF:** NASA ASRS ACN 3518: Management forced TRACON/Tower to accommodate an eastbound photo-mission aircraft at 1,900 ft across the departure path using Tower visual separation; a departing passenger jet climbing through 1,000 ft converged within 0.5 NM with merging radar tags and a Conflict Alert on TRACON scope. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-142` — asrs_mel_no_penalty_cross_check (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept an MEL item's "no landing penalties" note on a flight-control computer without cross-checking the Flight Manual for dependent surface penalties.
- **WHEN:** Evaluating MEL dispatch release for any multi-system flight-control computer (e.g., A320 SEC/ELAC) that drives spoilers, elevators, or transducers.
- **WHY:** Top-level computer MEL entries can omit landing-distance or hydraulic-check penalties that reside under the resulting secondary surface-inoperative Flight Manual procedure (such as GND SPLR 5 INOP), leading crews to dispatch with uncalculated landing-distance margins or incomplete Maintenance verification across all hydraulic systems.
- **PROOF:** NASA ASRS ACN 3520: An A320 MEL for 'SEC 2 indication INOP F/CTL page' stated no landing penalties under flight crew notes, contradicting the Flight Manual 'F/CTL GND SPLR 5 INOP' requirement (Spoiler 5 loss from SEC 2) that imposed a landing-distance procedure, plus ambiguous hydraulic/sidestick-transducer check wording Maintenance could not clarify; the Captain refused the aircraft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-144` — asrs_fmc_step_climb_fuel_burn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a minimum-fuel release with no alternate based on VMC weather without verifying FMC step-climb feasibility against aircraft weight.
- **WHEN:** Dispatching or accepting a flight release near takeoff fuel minimums with step-planned altitudes (e.g., FL370/FL390) and no alternate.
- **WHY:** Computer flight plans can schedule unrealistic step climbs (even near top-of-descent) that aircraft weight and FMC performance limits forbid; being trapped below planned altitude (e.g., FL350 instead of FL370/FL390) burns ~1,500 lbs extra fuel and erodes holding/landing reserves even in perfect weather.
- **PROOF:** NASA ASRS ACN 3526 (A321 dispatched with Contingency Fuel + 300 lb taxi + 35 min hold, no alternate; flight plan assumed FL370/FL390 including FL390 59 NM from destination, whereas FMC capped cruise at FL350, delayed FL370 by 1:25, never allowed FL390, and left the aircraft at 15,500 ft at 59 NM, landing with 5,900 lbs vs 7,400 lbs planned). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-145` — asrs_lnav_offset_atc_clearance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engage an FMS/LNAV lateral route offset for wake turbulence avoidance prior to obtaining explicit ATC clearance unless declaring an emergency deviation.
- **WHEN:** Cruising in trail (~10-11 NM) at the same altitude when headwinds align wake turbulence with the trailing track and non-emergency LNAV offset is contemplated.
- **WHY:** Activating an LNAV offset commands an aggressive autopilot intercept cut (45 degrees or more) rather than a gentle drift; executing that sudden lateral vector before ATC coordination produces an unannounced track excursion on radar and triggers a pilot deviation even without loss of separation.
- **PROOF:** NASA ASRS ACN 3527 (B767 cruising 11 NM in trail of preceding aircraft entered 1 NM left LNAV offset when 100 mph headwinds blew wake straight back, before requesting ABQ ATC approval; autopilot executed an aggressive >=45-degree intercept cut, triggering a pilot deviation inquiry despite >10 NM separation). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-151` — asrs_lsa_nose_gear_cycle_limit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat light-sport aircraft nose landing gear assemblies as indefinite on-condition parts solely because prior landings lacked hard or side-loaded touchdowns.
- **WHEN:** Operating or maintaining high-utilization training light-sport aircraft (e.g., Flight Design CTLS) performing repeated touch-and-go landings without cycle-based nose-gear replacement.
- **WHY:** Cumulative fatigue from repeated touch-and-go ground rollouts degrades the nose-gear strut assembly even when every individual touchdown is gentle and aligned; failure manifests suddenly under routine takeoff-roll loads without any preceding hard-landing exceedance.
- **PROOF:** NASA ASRS ACN 3533 (Flight Design CTLS nose gear collapsed during normal touch-and-go rollout after an on-centerline, main-gear-first landing with no significant side loading, forcing an emergency shutdown and evacuation). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-158` — low_visibility_prm_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wait until inside the 1-mile Transfer Control Point to intervene on erratic localizer tracking during a low-visibility ILS PRM approach.
- **WHEN:** Monitoring or flying an ILS PRM approach in 1 SM / 300 ft ceiling weather when an aircraft oscillates north and south of the localizer outside the 1-mile TCP.
- **WHY:** Failure of the final monitor to transmit before the 1-mile TCP allows lateral drift inside 1 mile (e.g., 1,400 ft) where an aircraft can align with a parallel taxiway and miss the first tower go-around call, leaving only ASDE-X AMASS alerts.
- **PROOF:** NASA ASRS ACN 20007: ATL ILS PRM Runway 9R arrival with silent A80 monitor drifted south inside 1 mile aligned for Taxiway R and missed the initial tower go-around call until ASDE-X AMASS alerted. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-164` — convective_missed_approach_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate an approach inside the FAF when severe convective cells sit on the departure end of the runway, eliminating a safe windshear go-around corridor.
- **WHEN:** Approaching an airport with active windshear alerts on final while radar paints severe thunderstorm/microburst cells along the missed-approach path.
- **WHY:** Encountering windshear inside the FAF (+20/-10 kt surge, flap overspeed, and GPWS pull-up) traps the crew between an unsafe go-around directly into microbursts and forcing an unstabilized, flap-overspeeded landing.
- **PROOF:** NASA ASRS ACN 20014: air carrier crew on IAH approach inside FAF hit EGPWS windshear (+20/-10 kts, flap overspeed, GPWS pull-up) and continued an unstabilized landing because severe weather sat off the opposite side of the airport. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-168` — emergency_diversion_mel_pressurization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the nearest airport on an FMS alternate divert page is open, staffed, or reachable via ACARS during an enroute MEL-degraded depressurization.
- **WHEN:** Cruising with one air conditioning pack deferred under MEL when the remaining pack fails, forcing an emergency descent to 10,000 ft without SATCOM.
- **WHY:** FMS divert pages surface physical proximity rather than real-time tower/airport staffing hours, while low-altitude terrain or sparse datalink coverage blocks ACARS dispatch coordination, costing critical time and fuel before re-routing to a staffed field.
- **PROOF:** NASA ASRS ACN 20018: Boeing 757 with a MEL-deferred right A/C pack lost its left pack valve at FL300, descended to 10,000 ft without SATCOM or ACARS coverage, and had to abandon its initial FMS nearest-divert choice (ZZZZ) when ATC advised it was unstaffed and closed until later. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-169` — radar_departure_release_expectation_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an initial climbing Mode C hit or standard LOA climb ceiling as proof a hustled departure is climbing above Minimum IFR Altitude.
- **WHEN:** Receiving radar handoff of a departure released by a busy tower under visual separation where an LOA requires climbing to 14,000 ft across high-MIA terrain.
- **WHY:** Tower time pressure to launch ahead of an arrival induces a pilot-tower altitude readback error (e.g., 4,000 ft instead of 14,000 ft), while an intermediate Mode C readout (4,100 ft) confirms the controller's expectation bias of a continuing climb and masks a level-off below the 6,000 ft MIA.
- **PROOF:** NASA ASRS ACN 20019: Center controller missed a departure checking in level at 4,000 ft—below the 6,000 ft Minimum IFR Altitude—after Tower rushed its release and a 4,100 ft Mode C hit reinforced expectations of the LOA-mandated 14,000 ft climb. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-174` — flight_duty_period_dispatch_coercion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a dispatcher's optimistic half-time ground-turn estimate or verbal takeoff-time legality claim when block time exceeds your remaining FDP limit.
- **WHEN:** Operating a late multi-segment airline rotation with single-digit minutes remaining before Max Wheels Up Time against a hard Flight Duty Period cutoff.
- **WHY:** Dispatch compresses planned load/unload durations to half normal to mask impending duty-time overruns and misrepresents wheels-up cutoffs (claiming takeoff at XJ:00 is legal when a 49-minute leg ends past XJ:30), coercing crews into illegal FAR duty extensions under threat of stranding.
- **PROOF:** NASA ASRS ACN 20027: With 6 minutes before Max Wheels Up Time for a 49-minute block leg ending past the XJ:30 FDP limit, Dispatch assumed half-time loading and falsely told the crew an XJ:00 takeoff was legal, resulting in an involuntary FDP extension. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-181` — atc_runway_status_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an aircraft for approach based on an absent web NOTAM and an unverified after-hours phone confirmation when AWOS and the pilot report the airport closed.
- **WHEN:** When an inbound flight reports an active AWOS closure broadcast or ambiguous-time NOTAM (missing Local vs. Zulu designator) that conflicts with ATC's online NOTAM display.
- **WHY:** Web NOTAM portals can lag or omit local closures, and generic after-hours telephone transfers (answering "Oakland airport" instead of confirming Oakland Troy/VLL) fail to reach active airfield operations, sending landing traffic onto a closed runway occupied by men and equipment.
- **PROOF:** NASA ASRS ACN 35001 (D21 TRACON / VLL Oakland Troy Airport): TRACON supervisor saw no FAA website NOTAM and got a "Yes" from an after-hours phone transfer answering "Oakland airport", clearing the aircraft despite AWOS closure broadcast and forcing a go-around on UNICOM due to men and equipment on the runway. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-182` — flight_dispatch_diversion_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit an amended dispatch release, fuel recalculation, or weather and NOTAM packet solely because a close-proximity diversion flight has already touched down.
- **WHEN:** When an air carrier flight (such as a CRJ-700) diverts to a nearby alternate for an abnormal condition like an uncorrectable fuel imbalance and lands before dispatch paperwork finishes.
- **WHY:** Updating only the computer flight record and notifying the diversion station leaves the legal dispatch release unamended for the actual destination and bypasses required fuel-burn, weather, and NOTAM verification under operational control procedures.
- **PROOF:** NASA ASRS ACN 35003 (CRJ-700 uncorrectable fuel imbalance diversion): Dispatcher updated the computer and notified the diversion station, then skipped amending the release, computing fuel, and sending weather/NOTAMs upon seeing the aircraft had already landed, later recognizing all three remained mandatory. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-183` — cabin_security_deplanement_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a passenger who has already deplaned up the jetway to step back onto the aircraft to retrieve a forgotten bag, even when cabin crew want to avoid passenger conflict.
- **WHEN:** During post-flight deplanement at the gate after passengers have exited the cabin and entered the jetway, regardless of prior crew briefings.
- **WHY:** Once a passenger exits the sterile aircraft boundary into the jetway, unverified re-entry violates company security policy and FAR compliance; flight attendants yielding to "just left a bag" requests to avoid confrontation silently defeat explicit flight-deck briefings.
- **PROOF:** NASA ASRS ACN 35005 (A319 parked post-flight): Captain explicitly briefed the 1st Flight Attendant that deplaned passengers could not re-board, yet the FA admitted a female passenger who had gone up the jetway to retrieve a bag without challenging her until the Captain intervened. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-185` — avionics_power_cycle_dispatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept an aircraft for takeoff after critical PFD or ND flags (such as red MAG and FD annunciations) merely because a maintenance-advised shutdown and power reset cleared the warning on the ground.
- **WHEN:** During taxi or pre-departure troubleshooting when primary flight/navigation display or heading/attitude flags appear and disappear following a full aircraft electrical shutdown and restart.
- **WHY:** A cold shutdown and restart clears latched fault annunciations without fixing underlying Status Display Unit (SDU) or sensor degradation, allowing dual-side intermittent blackouts of both Captain and First Officer PFDs/NDs to recur during climbout and force an abnormal air return.
- **PROOF:** NASA ASRS ACN 35008 (BE-400 PFD/ND & SDU failure): Red MAG and FD flags appeared on Captain's PFD/ND during taxi and cleared after a maintenance-advised complete shutdown and restart, only for both Captain and First Officer SDUs to fail intermittently during climbout and force a return to departure. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-187` — maintenance_ots_work_package_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT return a disabled aircraft from an unscheduled Out-of-Service (OTS) maintenance event to service without generating and releasing an OTS Bill of Work (BOW) work-package when no scheduled check covers it.
- **WHEN:** When a revenue aircraft becomes disabled between scheduled checks (such as a hydraulic leak the day after Periodic Service release) and cannot be assigned a trip until repaired.
- **WHY:** Treating an unscheduled disabling defect as an informal repair outside both a scheduled check BOW and an OTS BOW bypasses mandatory maintenance work-package tracking and formal OTS Release controls specified in the carrier Procedures Manual.
- **PROOF:** NASA ASRS ACN 35012 (B767-300 hydraulic leak OTS): Aircraft placed OTS one day after Periodic Service release and returned to service the next morning with no OTS Bill of Work generated, violating Procedures Manual chapters requiring a BOW/OTS work-package and release for disabled aircraft lacking a scheduled check. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-192` — flight_control_fod_recurrence_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT close out or defer repeated flight-control deflection discrepancies after autopilot disconnect without opening and inspecting internal control-run access panels for trapped tools or FOD.
- **WHEN:** Whenever a pilot reports abnormal control-surface deflection upon autopilot disconnect—especially when prior logbook entries document the same unresolved discrepancy.
- **WHY:** Left-behind tools inside control-run panels (such as a flashlight) can physically jam or sever against moving linkages without disabling autopilot servos on the ground check, allowing an uncommanded aileron deflection hazard to persist across multiple revenue flights.
- **PROOF:** NASA ASRS ACN 35017 (B757 aileron FOD jam): Crew experienced an aileron deflection upon autopilot disconnect at 1,500 ft AGL; maintenance duplicated the fault at the gate and extracted a severed flashlight from an access panel after two earlier logbook entries had already reported the same discrepancy. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-198` — circling_missed_approach_atc_separation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an IFR clearance over an adjacent VOR assuming a preceding aircraft on a circling VOR approach is diverging straight-in until confirming it has landed or its missed approach track is clear.
- **WHEN:** When holding VFR-to-IFR departure or approach traffic over a VOR while another IFR aircraft executes a circling approach and potential missed approach at a nearby underlying airport.
- **WHY:** An aircraft cleared for a VOR circling approach (e.g., VOR-A to KOKB circling to Runway 24) can appear to descend away from the VOR initially, only to reverse course onto short final for the opposite runway and execute the published missed approach back toward the VOR—placing it head-on or in conflict with newly cleared IFR traffic departing the same VOR.
- **PROOF:** NASA ASRS ACN 35023: SoCal TRACON held Aircraft Y VFR over OCN VOR above Aircraft X on the KOKB VOR-A approach; as ATC cleared Y IFR into CRQ once X descended SE out of 2,500 ft, X circled under 1,800 ft overcast to Runway 24 and flew the published missed approach east-to-west back toward OCN VOR into Y. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-201` — ramp_pushback_no_headset_ops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate or assume normal ramp pushback coordination when lightning is near the airport without confirming whether "No Headset" ramp procedures are active and establishing positive stop-signal authority.
- **WHEN:** During gate pushback into an active ramp alley or taxiway environment when local lightning has prompted unannounced ground-crew safety protocols.
- **WHY:** When ground operations switch to "No Headset" procedures due to lightning without advising the flight deck, ramp crews can abruptly push the aircraft into the alley without cockpit or Ground Control clearance; with no headset comms, the Captain cannot halt the tug, while Ground frequency congestion delays warning inbound taxiing aircraft forced to yield.
- **PROOF:** NASA ASRS ACN 35029: A B737 ramp crew abruptly initiated an unauthorized pushback into the alley without communicating with the Captain because ZZZ Ramp had switched to unannounced "No Headset" operations for lightning; frequency congestion prevented warning Ground Control while an inbound aircraft on Taxiway Y had to yield. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-209` — runway_closure_notam_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat simply logging an airport FBO's runway-closure NOTAM request as fulfilling FAA warning duties while runway surface construction remains active.
- **WHEN:** FAA air traffic and flight-service personnel handling FBO-requested runway-closure NOTAMs during ongoing airport construction.
- **WHY:** Merely receiving and filing a closure NOTAM requested by the airport FBO does not immunize the government if operational warning or NOTAM handling fails; the United States was apportioned 75% of the $214,528 causal negligence for the resulting nose-wheel collapse.
- **PROOF:** Brooks v. United States, 695 F.2d 984 (5th Cir. 1983): Calhoun County Airport FBO requested and filed a runway-closure NOTAM on Jan. 10, 1977, yet the United States was apportioned 75% causal negligence for the Jan. 14 landing accident on torn-up pavement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-211` — air_carrier_split_entity_revocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on splitting aircraft ownership and medical staffing into a separate company while consolidating management and chief-pilot roles to shield an air carrier certificate.
- **WHEN:** Commercial air-ambulance operations where a separate entity owns the helicopter and employs medical crew while contracting pilots under one person's air carrier certificate.
- **WHY:** Holding president, director of operations, director of maintenance, and chief pilot roles in one person while splitting aircraft ownership (Airmed) and pilot supply (Echo) fails to shield the air carrier certificate; after a fatal fuel-exhaustion crash, FAA emergency revocation was upheld by the NTSB and First Circuit.
- **PROOF:** Echo, Inc. v. Hinson, 48 F.3d 8 (1st Cir. 1995): Airmed owned the helicopter and medical staff while Echo supplied pilots under its certificate (with one person serving as president, DO, DOM, and chief pilot); after a fatal fuel-exhaustion crash, FAA emergency certificate revocation was upheld by the NTSB and First Circuit. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-212` — dual_control_bfr_pic_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conduct a Biennial Flight Review in a side-by-side dual-control airplane without contemporaneous proof establishing which pilot is manipulating the controls.
- **WHEN:** Dual-instruction or Biennial Flight Review flights in side-by-side dual-control trainers (e.g., Piper PA-38 Tomahawk) with two certificated pilots aboard.
- **WHY:** Because side-by-side dual flight controls permit either the CFI/owner or the private pilot to fly the airplane, a fatal crash leaves no admissible evidence of who held the controls at impact, defeating negligence claims against the other pilot's estate on summary judgment.
- **PROOF:** Friesen-Hall v. Colle, 270 Kan. 611, 17 P.3d 349 (Kan. 2001): Piper PA-38 Tomahawk crashed during Kimbrough's BFR with CFI/owner Hall; summary judgment for defendant estate was upheld because dual controls prevented proving which occupant was piloting at the time of the crash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-226` — cockpit_instrumentation_stall_warning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the absence of a stick shaker means your wing is safely above stall speed after major structural or electrical-bus damage.
- **WHEN:** Climbing after an airframe or pylon separation event in a cockpit where only one pilot position has a stick shaker installed.
- **WHY:** Severed wing wiring can simultaneously kill the stall warning system and blank the captain's displays while the first officer's side lacks any stick shaker, leaving the flying pilot with zero tactile warning before stall.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191, explaining that severed electrical wiring from the detached pylon disabled the stall warning system and blanked the captain's displays while no stick shaker was installed on the first officer's side. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-231` — aircraft_structural_decompression_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a survived in-flight cargo-door blowout as acceptable proof that floor-routed flight controls can survive rapid decompression.
- **WHEN:** Evaluating fleet airworthiness after a rear cargo door opens in flight, causing rapid cabin decompression and cable damage.
- **WHY:** Rapid decompression collapses the cabin floor onto control cables and can knock out the tail engine; surviving one close call (AA96) without eliminating the failure mode leaves the fleet exposed to a fatal repeat (THY981).
- **PROOF:** Pilot Debrief (Hoover) citing the 1972 American Airlines Flight 96 DC-10 cargo-door blowout near Detroit (damaged flight control cables and lost No. 2 engine, safely landed) followed two years later by the fatal 1974 Turkish Airlines Flight 981 Paris crash from the same door failure. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-233` — high_altitude_jet_climb_aerodynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply large, aggressive pitch inputs during climbout toward maximum operating altitude in a CRJ-200.
- **WHEN:** Climbing an empty, lightly loaded regional jet late at night toward its maximum certified ceiling.
- **WHY:** Large pitch excursions at high altitude bleed airspeed into a thin stall margin, driving the aircraft into a fully developed stall, over 80-degree bank angle, and dual-engine failure with healthy systems.
- **PROOF:** Mentour Pilot breakdown of Pinnacle Airlines Flight 3701 (Bombardier CRJ-200), explaining that several large pitch inputs during climbout drove the aircraft to its maximum altitude in a fully developed stall on an over-80-degree left bank with both engines failed despite healthy aircraft systems. ([source](https://www.youtube.com/watch?v=DCMmCekKO_c))

### `AVIA-235` — jet_thrust_reverser_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate a go-around after deploying thrust reversers on landing rollout.
- **WHEN:** During landing rollout on a transport-category jet once reverser levers have been actuated to deploy the thrust reversers.
- **WHY:** Reverser mechanisms take significant time to move from deployed back to idle, stow, and lock before engines can spool up to takeoff thrust, risking runway overrun; lifting off while buckets are still open also cuts hydraulic stow power via the air/ground interlock.
- **PROOF:** Mentour Pilot on Pacific Western Airlines Flight 314 (Boeing 737-200): Boeing's 1977 FCOM warning and industry-wide prohibition after reverser deployment because lifting off leaves reversers stuck open with high overrun risk. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-236` — thrust_reverser_lockout_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a rotating mechanical cam rather than a binary electrical solenoid to lock out forward thrust while reverser doors are open.
- **WHEN:** Designing or operating mechanical forward-thrust interlocks on bucket-style jet thrust reversers.
- **WHY:** Unlike a binary solenoid that strictly blocks forward thrust until doors are closed, a rotating cam creates continuous intermediate positions that progressively release the throttle lockout as doors approach stowage, permitting forward thrust before the buckets are locked shut.
- **PROOF:** Mentour Pilot analysis of the Boeing 737-200 bucket reverser lockout flaw in PWA Flight 314, where a mechanical cam allowed proportional forward thrust as doors approached stowage. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-238` — uncontrolled_airport_ground_separation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use en-route ATC-estimated Initial Approach Fix arrival times to separate snowplows or ground vehicles from landing aircraft at uncontrolled airports.
- **WHEN:** Coordinating runway snow removal or vehicle clearing between en-route ATC and an airport advisory station during continuous snowfall.
- **WHY:** Without standardized ETA rules or carrier-specific profile knowledge, ATC can overpredict arrival times by 10+ minutes; because those ETAs were never built for vehicle separation, pulling a snowplow 5 minutes before ATC's inflated ETA puts the plow on the runway at touchdown.
- **PROOF:** Mentour Pilot on PWA Flight 314 (1978): Calgary ATC predicted a 13:05 arrival instead of the actual 25-minute 12:55 arrival, causing Cranbrook Air Radio to keep a snowplow on the runway until 13:00. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-244` — pressurized_airframe_control_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route primary flight-control cables or critical engine controls through fuselage floors vulnerable to rapid decompression from cargo-door failure.
- **WHEN:** Designing pressurized multi-engine airliner cargo-door latches and under-floor control-cable pathways.
- **WHY:** When a lower cargo door blows open in flight, explosive cabin decompression collapses the cabin floor above it, simultaneously severing or jamming primary flight-control cables and disabling adjacent engine systems.
- **PROOF:** Pilot Debrief (Hoover) citing DC-10 precursors to AA 191: American Airlines Flight 96 (1972) and Turkish Airlines Flight 981 (1974), where rear cargo doors blew open, damaging flight-control cables and knocking out engine two. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-245` — rotation_structural_anomaly_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume two remaining healthy engines guarantee controlled climb at V2 after a loud metallic crack and airframe jolt at takeoff rotation.
- **WHEN:** Experiencing an unexplained impact sound and violent jolt at takeoff rotation in a multi-engine jet where wing engines sit outside cockpit view.
- **WHY:** Pilots cannot visually verify underwing pylon separation and may lose CVR/electrical clues instantly; relying purely on normal engine-out V2 climb assumptions can mask severe wing configuration or aerodynamic damage that overwhelms full opposite aileron and rudder within 325 feet AGL.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191 (DC-10): left engine and pylon tore off unseen over the wing at rotation while CVR went silent; despite two normal engines at 153-kt V2, the jet rolled 90 degrees left at 325 ft AGL despite full right aileron and rudder. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-252` — cockpit_stall_warning_redundancy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit a stall-warning stick shaker on the first officer's side or route all stall-warning and captain-instrument power through one pylon area.
- **WHEN:** When certifying or flying commercial jets whose takeoff V2 climb profile has no margin if wing damage forces a slat retraction.
- **WHY:** Severed wing wiring simultaneously blanks the captain's instruments and disables the sole stick shaker, leaving pilots pitching to V2 with zero tactile stall warning and no cue to lower the nose before rolling inverted.
- **PROOF:** Pilot Debrief on American Airlines Flight 191: torn wiring from engine/pylon separation killed the captain's displays and stall warning while no stick shaker was installed on the first officer's side, leaving the crew flying 153 kt V2 into a 159 kt stall unwarned. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-261` — avionics_automation_training (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit dedicated crew training for an automated flight-control system or bury it in manuals on the assumption that its failure matches generic runaway-stabilizer drills.
- **WHEN:** Certifying or qualifying flight crews on new aircraft variants (such as the 737 MAX 8 with MCAS) whose automation only activates in narrow regimes like manual flight, flaps up, and high angle of attack.
- **WHY:** When a system activates unexpectedly outside crew mental models due to sensor faults, pilots unaware of its existence and trigger conditions cannot diagnose why generic runaway-stabilizer checklists fail to resolve repeated trim inputs, leading to loss of control.
- **PROOF:** HN Veteran janoc analyzing MCAS documentation and runaway-stabilizer training assumptions in 'Ethiopian Max Crash Simulator Scenario Stuns Pilots'. ([source](https://news.ycombinator.com/item?id=19902068))

### `AVIA-262` — fly_by_wire_reversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a fly-by-wire airliner gives pilots full manual reversion control authority if the primary flight computers fail.
- **WHEN:** Operating or designing contingency procedures for fly-by-wire commercial aircraft (such as Airbus platforms) experiencing multi-computer or flight-law failures.
- **WHY:** Unlike mechanically linked aircraft, fly-by-wire platforms only provide minimal manual reversion when computers drop offline, making it extremely difficult for pilots to insert themselves directly back into the control loop during severe upsets.
- **PROOF:** HN Veteran janoc on minimal Airbus manual reversion and computer failure recovery in 'Ethiopian Max Crash Simulator Scenario Stuns Pilots'. ([source](https://news.ycombinator.com/item?id=19902068))

### `AVIA-272` — shift_handover_disposition_override (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cross out another shift's component replacement order based on a lower repeat measurement without resolving the discrepancy and notifying the originating lead.
- **WHEN:** When picking up an open heavy-check write-up on a borderline wear item across a shift change under parts delays or schedule pressure.
- **WHY:** Drawing a line through a replacement card (such as a $60,000 jackscrew assembly) and re-measuring it within limits masks active wear progression and leaves the originating lead believing the part was changed, culminating in in-flight structural failure.
- **PROOF:** Shiftworth account of Oakland lead mechanic John Liotine's September 27, 1997 order to replace the MD-83 jackscrew nut, which a graveyard-shift lead lined out after repeat measurements without informing Liotine. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-285` — flight_control_jackscrew_lubrication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stretch inspection and greasing intervals on non-redundant flight-control jackscrews from 500-700 hours to 2,000-2,500 hours while doubling daily fleet utilization.
- **WHEN:** Setting lubrication and inspection intervals for single-point-of-failure stabilizer jackscrews with no backup mechanism on high-utilization fleets.
- **WHY:** Extending greasing cycles to 2,000-2,500 hours strips away protective lubrication barriers, allowing metal-to-metal contact and catastrophic wear on a non-redundant control component with no mechanical backup.
- **PROOF:** Mayday: Science of Disaster ("The Consequences Of Overlooking Aviation Maintenance And Repair") postmortem on Alaska Airlines MD-80/MD-83 jackscrew failures, where six of 34 MD-80s failed inspection after intervals were stretched from 500-700 hours to 2,500 hours. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-289` — pressurization_cycle_fatigue_tracking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER estimate the fatigue life of a structural fuselage repair by calendar years alone on aircraft flying short-haul domestic routes.
- **WHEN:** Evaluating structural repair durability or inspection frequency on widebody jets operated on high-frequency domestic legs rather than long-haul routes.
- **WHY:** Short domestic hops rack up multiple takeoffs, landings, and cabin pressurization cycles per day, pushing marginal structural repairs past their cycle fatigue limit years earlier than long-range fleet averages suggest.
- **PROOF:** Mayday: Science of Disaster postmortem on JAL Flight 123, noting the repaired 747 accumulated over 12,000 pressurization cycles in 7 years of short domestic flights, exceeding the splice's ~10,000-cycle limit. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-290` — ndt_structural_bulkhead_inspection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely exclusively on visual inspection—even after stripping cabin wall insulation—to rule out fatigue inside a repaired pressure bulkhead seam.
- **WHEN:** Conducting heavy-check inspections of previously spliced pressure bulkheads and overlapping structural seams.
- **WHY:** A missing inner rivet row and subsurface metal fatigue cracks hidden between spliced bulkhead layers produce no obvious external cue during visual checks until explosive structural failure occurs.
- **PROOF:** Mayday: Science of Disaster analysis of JAL Flight 123, explaining how detailed visual inspections during seven years of heavy maintenance checks with insulation removed failed to spot the missing rivet row and growing bulkhead fatigue. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-292` — propeller_blade_fatigue_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overlook concentric beach marks radiating from a flat fracture origin or dismiss prior identical propeller failures in the fleet as isolated events.
- **WHEN:** Inspecting turboprop propeller assemblies or investigating blade failures when the same blade model has already fractured on earlier flights.
- **WHY:** A flat fracture face with concentric beach marks signals progressive fatigue cracking rather than sudden overload; treating earlier fleet fractures as one-offs allows identical fatigue cracks to sever a blade in flight and cripple aircraft control.
- **PROOF:** Mayday: Science of Disaster interview with NTSB propeller maintenance group lead Jim Hookey on Atlantic Southeast Airlines Flight 529 (Embraer Brasilia), where an identical propeller blade had failed 17 months earlier in Canada and Brazil. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-298` — required_inspection_items_pressurization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow one mechanic to self-inspect and release an externally bolted, non-plug pressurized windshield without a second-person check or ground pressure test.
- **WHEN:** Replacing outward-mounted cockpit windshields or pressure-vessel panels where cabin differential pressure pushes directly against the fasteners.
- **WHY:** Unlike inward-seating plug windows tightened by cabin pressure, outward-mounted panels load every bolt in tension as altitude increases; without independent verification or ground pressure testing, installation defects blow the window out on first climb.
- **PROOF:** Small Mistakes, Big Disasters postmortem of BA 5390, noting the 60-lb BAC One-Eleven windshield was bolted from the outside rather than seated like a plug, had no duplicate inspection requirement, and received no ground pressure test before blowing out at 17,300 ft under >5,000 lbs of force. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-315` — credit_card_holdback_liquidity_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat advance ticket sales processed via merchant acquirers as unencumbered operating liquidity without capped reserve limits
- **WHEN:** Scheduled airline selling future travel via credit cards while approaching minimum liquidity or debt-refinancing covenants
- **WHY:** Under the Fair Credit Billing Act and card-network rules, merchant acquirers bear refund liability if a carrier ceases flying before departure; processing contracts let acquirers unilaterally ratchet cash holdbacks up to 100% of advance ticket sales upon covenant breaches or adverse financial changes, choking daily cash inflows overnight and forcing Chapter 11 to invoke the automatic stay.
- **PROOF:** Spirit Airlines 2024 Form 10-K (Note: Credit Card Processing Arrangements, R17.htm) disclosed $469.2M max holdback exposure as of Dec 31, 2024 and $250M cash lockups ($200M compensating balance + $50M restricted) before its Nov 18, 2024 Chapter 11; Frontier Airlines 8-K Ex. 99.2 (Apr 10, 2008) filed Chapter 11 after First Data moved to raise collateral and withhold ticket receipts. ([source](https://www.sec.gov/Archives/edgar/data/1498710/000149871025000008/R17.htm))

### `AVIA-321` — hell_or_high_water_grounding_burn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign triple-net "hell-or-high-water" operating leases without OEM grounding-compensation backstops or fleet-type diversification
- **WHEN:** Airline operating a single-type or single-engine-family fleet leased under standard USD triple-net operating leases
- **WHY:** Standard aircraft leases obligate the lessee to pay full monthly USD rent unconditionally regardless of airworthiness directives, OEM engine recalls, or regulatory groundings; when a fleet type is grounded, flight revenue drops to zero while fixed lease rent, hull insurance, and maintenance accruals continue unabated.
- **PROOF:** Air Lease Corporation 2024 Form 10-K (p. 8): states that all leases are "triple net leases" containing clauses that "require payment whether or not the aircraft is operated, irrespective of the circumstances... including periods during which the aircraft is not in operation due to maintenance or grounding." ([source](https://www.airleasecorp.com/storage/annual_reports/46f604e4-2540-4230-b246-b84049e42a1f.pdf))

### `AVIA-322` — hull_war_seven_day_cancellation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat 30-day all-risk hull insurance notice covenants as protection against geopolitical seizure or sanctions-driven fleet expropriation
- **WHEN:** Aircraft lessor or financier placing mobile transport assets into jurisdictions exposed to sanctions, conflict, or sovereign export bans
- **WHY:** While standard all-risk hull policies require 30 days' cancellation notice, hull-war and confiscation endorsements carry customary 7-day (or shorter) unilateral cancellation notices; insurers cancel war-risk coverage immediately as sanctions escalate, leaving lessors with uninsurable, un-repatriable assets before aircraft can be exported.
- **PROOF:** Air Lease Corporation 2024 Form 10-K (pp. 4, 9): warns hull-war and liability-war policies "customarily only provide seven days' advance written notice for cancellation and may be subject to shorter notice," and discloses a $771.5M net asset write-off in 2022 for owned and managed aircraft detained in Russia. ([source](https://www.airleasecorp.com/storage/annual_reports/46f604e4-2540-4230-b246-b84049e42a1f.pdf))

### `AVIA-336` — flight_control_law_reversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow in-flight computer resets during elevator-computer pitch fault alerts or omit cross-validation of stabilizer Override Mechanism switches across rapid ground-to-air transitions.
- **WHEN:** Designing Trimmable Horizontal Stabilizer Actuator (THSA) monitors, ELAC-to-SEC pitch handoffs, and QRH in-flight reset procedures.
- **WHY:** Over-viscous OVM oil prevents clean micro-switch actuation when a pilot arrests the post-touchdown stabilizer reset to 0 deg, tripping ELAC PITCH FAULT; in-flight resets transfer pitch authority to SEC 1, where a rapid ground-air landing-gear signal race locks both elevators at neutral.
- **PROOF:** BEA / Estonian Safety Investigation Bureau report on SmartLynx Estonia Flight 9001 (A320 ES-SAN, Feb 28, 2018): double-viscosity THSA OVM oil + manual touch-and-go trim arrest + in-flight ELAC resets triggered simultaneous Left/Right elevator lock at 0 deg, leading Airbus to forbid in-flight ELAC PITCH FAULT resets. ([source](https://bea.aero/en/investigation-reports/notified-events/detail/accident-to-the-airbus-a320-registered-es-san-and-operated-by-smartlynx-estonia-on-28-02-2018-at-tallinn-investigation-led-by-esib---estonia/))

### `AVIA-338` — sld_icing_aerodynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify or operate pneumatic de-icing boots assuming ice only accretes within the boot-protected leading-edge chord during SLD encounters
- **WHEN:** When designing wing ice-protection envelopes or flying turboprops in freezing drizzle or freezing rain (supercooled large droplets)
- **WHY:** SLD droplets do not freeze immediately on leading-edge impact; they run back behind the inflatable boot boundary and freeze into a spanwise ridge on the upper wing surface, altering airflow separation and flipping aileron aerodynamic hinge moments into uncommanded full deflection.
- **PROOF:** NTSB/AAR-96/01 (American Eagle Flight 4184, ATR 72-212, Roselawn, IN, Oct 31, 1994; 68 fatalities): supercooled large droplets flowed aft of the pneumatic deicing boots and froze into a spanwise upper-surface ridge, causing abrupt aileron hinge moment reversal. ([source](https://www.aopa.org/news-and-media/all-news/2012/november/pilot/wx-watch-deadly-droplets))

### `AVIA-345` — microburst_windshear_gpws (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on reactive airspeed/inertial GPWS windshear detection without forward-looking predictive Doppler radar on transport aircraft
- **WHEN:** When specifying flight-deck windshear alerting systems for transport-category aircraft operating in convective terminal airspace
- **WHY:** Reactive GPWS only alarms after the aircraft has penetrated the microburst core and already suffered severe energy loss, whereas severe downbursts can exceed the physical climb performance of even maximum-thrust escape maneuvers if not avoided preemptively.
- **PROOF:** FAA/NTSB post-Delta 191 avionics evolution: alongside synthesized reactive GPWS alerts ("Windshear! Windshear! Windshear!"), forward-looking predictive Doppler radar was integrated into commercial flight decks to detect microbursts ahead of entry. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N726DA))

### `AVIA-346` — atc_runway_incursion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design ATC runway-conflict resolution protocols assuming a warning transmission will be heard if two stations key the VHF frequency simultaneously
- **WHEN:** When engineering single-channel VHF AM voice procedures or emergency runway-abort interventions on shared tower frequencies
- **WHY:** Half-duplex VHF AM transmissions from two simultaneous speakers beat against each other via heterodyning, producing a shrill squeal or garbled interference that obliterates both the controller's hold order and an encroaching crew's urgent conflict alert.
- **PROOF:** Tenerife airport disaster investigation (March 27, 1977; KLM & Pan Am 747s, 583 fatalities): tower's "stand by for take-off" overlapped Pan Am Clipper 1736's "And we are still taxiing down the runway", generating heterodyning that blocked Pan Am's warning from reaching KLM. ([source](https://www.researchgate.net/publication/240777979_Zagreb_and_Tenerife_Airline_accidents_involving_linguistic_factors))

### `AVIA-348` — autoflight_mode_confusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design high-altitude fly-by-wire hand-off logic so simultaneous autopilot/autothrust disconnect and protection-law degradation occur without direct AoA feedback
- **WHEN:** When engineering fly-by-wire flight-control law transitions and air-data failure hand-offs for high-altitude transport aircraft
- **WHY:** Simultaneous dropout of autopilot, autothrust, and normal envelope protections during airspeed disagreement triggers acute startle and cognitive overload; without direct angle-of-attack indication, pilots cannot separate spurious airspeed warnings from actual wing stall.
- **PROOF:** BEA final report on Air France Flight 447 (Airbus A330, Atlantic Ocean, 2009): ice-crystal pitot blockage caused airspeed anomalies that disconnected autopilot and autothrust into degraded law; lacking direct AoA cockpit indication, the crew sustained an unrecognized aerodynamic stall to impact. ([source](https://bea.aero/fileadmin/uploads/tx_elyextendttnews/presentation.rapport.final.05juillet2012.en_04.pdf))

### `AVIA-351` — manufacturing_traceability_qa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate quality-assurance re-inspection solely on voluntary removal records when disturbing a previously signed-off safety-critical assembly.
- **WHEN:** Managing multi-stage aircraft assembly and out-of-sequence rework where subsystems arrive pre-installed from a supplier prior to local structural repairs.
- **WHY:** Once an upstream supplier or prior station signs off an installation, QA assumes closure unless a removal record or nonconformance tag is generated; if technicians bypass complex removal-record procedures during adjacent rework and close interior blankets over the area, no downstream gate has a trigger to inspect missing retention bolts.
- **PROOF:** NTSB Aviation Investigation Report AIR-25-04 (June 24, 2025, Findings 12, 14, 18, 22): Spirit AeroSystems installed the left MED plug and its 4 bolts before delivery, but Boeing Renton personnel opened the plug on Sept 1, 2023 to rework 5 damaged rivets without generating a removal record under BPI "Perform Part or Assembly Removal" and without properly short-stamping IP "OK to Install Blankets," leaving the plug unbolted and uninspected. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/air2504.pdf))

### `AVIA-353` — human_factors_quality_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design manufacturing quality-escape mitigations around component defects alone while omitting action-centric interlocks for nonroutine human work.
- **WHEN:** Building quality management systems (QMS/SMS) and corrective-action workflows for assembly lines experiencing high workforce turnover and reduced experience.
- **WHY:** Part-centric controls verify incoming hardware tolerances but fail when inexperienced personnel perform rare, undocumented removals under unstructured on-the-job training; without physical or process interlocks on disturbing critical fasteners, decades-old procedural compliance gaps repeat despite paper corrective actions.
- **PROOF:** NTSB Aviation Investigation Report AIR-25-04 (June 24, 2025, Findings 13, 15-16, 20-21, 24): Boeing's BPI "Perform Part or Assembly Removal" had documented compliance failures for at least 10 years before the Jan 5, 2024 accident; none of the on-duty door team had experience opening an MED plug, and Boeing's quality-escape guidance focused on components rather than human actions. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/air2504.pdf))

### `AVIA-354` — flight_recorder_retention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on 2-hour looping Cockpit Voice Recorders and manual circuit-breaker pulls after survivable landings to preserve flight-deck audio.
- **WHEN:** Specifying cockpit voice recorder retention durations and crew post-incident securing checklists for survivable in-flight emergencies.
- **WHY:** After a survivable emergency landing, aircraft electrical buses often remain powered on the ramp during passenger deplaning, crew debriefs, and maintenance handoffs; a 120-minute circular buffer overwrites the entire accident sequence before maintenance reaches the circuit breaker.
- **PROOF:** NTSB Aviation Investigation Report AIR-25-04 (June 24, 2025, Sec. 1.8.1, pp. 23-24): Alaska 1282's L3Harris FA2100 120-minute CVR remained powered after landing in Portland until maintenance pulled the breaker; recovered audio began at 1831:29—1 hour 20 minutes after the 1712:33 depressurization—completely overwriting the accident flight audio. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/air2504.pdf))

### `AVIA-356` — cycle_vs_hour_fatigue_accounting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate structural fatigue inspection thresholds solely on cumulative flight hours when operating short-haul sectors in corrosive environments.
- **WHEN:** When an operator's route profile generates pressurization cycles much faster per flight hour than the manufacturer's baseline assumptions.
- **WHY:** Short-haul island or regional hops accumulate fuselage pressurization-depressurization cycles at double the assumed rate while staying within nominal flight-hour D-check intervals; combined with humid salt-air disbonding of lap joints, an aircraft can appear inspection-compliant on paper long past its structural design life.
- **PROOF:** NTSB/AAR-89/03 on Aloha Airlines Flight 243 (Boeing 737-200, April 28, 1988, Maui, Hawaii): relying on a 15,000-flight-hour D-check threshold while flying short coastal hops let the jet reach 89,680 flights—over twice its original design life—before multiple-site fatigue at stringer S-10L tore off the upper fuselage. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR8903.pdf))

### `AVIA-359` — tcas_vs_atc_precedence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave operational precedence ambiguous when an automated collision-avoidance advisory and a human air traffic controller issue opposing vertical commands.
- **WHEN:** When cockpit TCAS Resolution Advisories trigger simultaneously with late verbal ATC vectoring or altitude clearances.
- **WHY:** TCAS coordinates complementary escape maneuvers between both conflicting aircraft; if one crew obeys a conflicting human ATC instruction instead of their TCAS Resolution Advisory, they nullify the automated separation logic and steer directly into the other aircraft's TCAS escape path.
- **PROOF:** BFU investigation cited by ICAO/FAA on the Überlingen mid-air collision (July 1, 2002; Bashkirian Airlines 2937 Tu-154 & DHL 611 Boeing 757; 71 fatalities): TCAS commanded the Tu-154 to climb and DHL to descend, but the Tu-154 obeyed a Skyguide controller's descent command, resulting in collision and global mandates that TCAS RAs always override ATC. ([source](https://www.icao.int/sites/default/files/safety/airnavigation/AIG/Documents/Safety-Recommendations-to-ICAO/Synopsis/02001351_Synopsis.pdf))

### `AVIA-360` — regulatory_interval_creep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat regulatory approval to extend lubrication or wear-check intervals as proof that mechanical wear physics will tolerate the longer interval.
- **WHEN:** When airlines or operators petition regulators to stretch maintenance intervals to cut turnaround time and operating costs.
- **WHY:** Economic pressure drives incremental interval extensions that regulators may approve without independent wear-rate validation; once lubrication intervals exceed grease retention limits on high-load threads, accelerated metal-on-metal galling destroys load-bearing margins between scheduled checks.
- **PROOF:** NTSB investigation of Alaska Airlines Flight 261 (MD-83, Jan 31, 2000, Pacific Ocean; 88 fatalities): Alaska Airlines sought and received FAA approval to extend horizontal stabilizer jackscrew lubrication and end-play check intervals, leading to severe insufficient-lubrication wear and complete acme nut thread failure. ([source](https://www.ntsb.gov/safety/safety-recs/recletters/A02_36_51.pdf))

### `AVIA-374` — aging_aircraft_maintenance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER schedule heavy pressurized-airframe structural D-checks by flight-hours alone or fragment them into overnight B-check work packages
- **WHEN:** When a short-haul operator exceeds ~1.5 flight-cycles per flight-hour or breaks multi-week depot D-checks into overnight line-maintenance segments
- **WHY:** Pressurization fatigue crack initiation and growth scale with pressurization cycles rather than flight hours, and overnight work packages bias inspectors to treat skin pillowing, popped rivets, and paint blistering as routine so the jet makes morning dispatch.
- **PROOF:** Aloha Airlines Flight 243 (Apr 28, 1988, NTSB/AAR-89/03): Aloha used a 15,000-flight-hour D-check interval (vs Boeing's 20,000 hr baseline) split into 52 overnight packages, accumulating 89,680 flight-cycles in only 35,496 hours (~2x Boeing's cycle rate), normalizing bulging, dished-rivet lap joints across the fleet. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `AVIA-377` — fatigue_testing_and_fracture_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER certify fracture-critical rotating engine disks using only a defect-free crack-initiation safe-life divisor without damage-tolerance propagation limits
- **WHEN:** When setting retirement cycle limits for high-energy rotating disks on the assumption that manufacturing NDT guarantees zero surface defects
- **WHY:** A single undetected melt inclusion eliminates the entire crack-initiation budget (~90% of safe-life) on flight cycle 1, leaving only crack-propagation life that can end well below the 1/3 safe-life retirement threshold.
- **PROOF:** NTSB AAR-90/06 (UA232, 1989): GEAE computed 54,000 defect-free LCF cycles for the CF6-6 Stage 1 fan disk and FAA applied a 1/3 multiplier for an 18,000-cycle retirement limit (and GEAE sought 20,000-cycle extension), yet disk MPO 00385 ruptured at 15,503 cycles (41,009 hr). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar-90-06.pdf))

### `AVIA-378` — hydraulic_rotor_burst_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route all independent hydraulic flight-control lines through an unarmored zone aligned with a turbine or fan rotor burst plane
- **WHEN:** When laying out redundant flight-control hydraulic or fly-by-wire conduits near high-energy turbine or fan stages whose containment ring only arrests single blades
- **WHY:** Disk-sector liberation carries orders of magnitude more kinetic energy than a single blade, easily perforating fan cases and severing co-located "independent" triple-redundant lines in a single impact sweep.
- **PROOF:** NTSB DCA89MA063 / AAR-90/06 (United Airlines Flight 232, DC-10-10 N1819U, July 19, 1989, 111 killed): fragments from the No. 2 tail engine Stage 1 fan disk breached the 86-in containment ring (designed for one blade release) and severed all three hydraulic systems simultaneously. ([source](https://www.ntsb.gov/investigations/Pages/DCA89MA063.aspx))

### `AVIA-379` — fly_by_wire_control_laws (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER feed an automatic flight-control trim law capable of repeating full-authority commands from a single unvoted Angle-of-Attack sensor
- **WHEN:** When designing pitch-augmentation or stall-identification systems that command horizontal stabilizer trim without pilot stick input
- **WHY:** A single jammed, damaged, or miscalibrated vane injects a sustained false AoA bias that triggers automatic nose-down trim 5 seconds after each pilot counter-input until cumulative nose-down stabilizer authority overwhelms full aft elevator column pull.
- **PROOF:** NTSB ASR-19/01 (2019) and FAA 737 RTS Summary (2022): left AoA vane offset (~20 deg on Lion Air 610, Oct 29, 2018, 189 dead; 59.2 deg/74.5 deg on Ethiopian 302, Mar 10, 2019, 157 dead) drove repeated 9–10 s MCAS nose-down trim pulses (>20 cycles on Lion Air 610). ([source](https://www.ntsb.gov/investigations/accidentreports/reports/asr1901.pdf))

### `AVIA-381` — certification_hazard_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse a system safety assessment after expanding an augmentation function's lookup table into low-speed flight or increasing its trim authority
- **WHEN:** When modifying stability-augmentation software revisions during flight test from high-Mach cruise only into 1-g low-Mach flaps-up stall regimes
- **WHY:** Takeoff and climb phases offer drastically less altitude recovery margin and higher cockpit workload than high-altitude cruise; skipping S&MF re-analysis leaves high-authority 2.5-degree nose-down trim pulses near the ground classified under stale high-speed severity assumptions.
- **PROOF:** FAA JATR (Oct 2019, O6.9-B–G) revealed Boeing modeled MCAS Safety & Misbehavior Function (S&MF) analysis on Revision C (high-speed lookup table adapted from the B767 military tanker) and conducted zero documented safety re-analyses for Revisions D and E when low-speed 1-g flight and 2.5 deg authority were added. ([source](https://www.faa.gov/sites/faa.gov/files/2021-08/Final_JATR_Submittal_to_FAA_Oct_2019.pdf))

### `AVIA-382` — certification_hazard_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER demonstrate 14 CFR 25.255 out-of-trim handling compliance using a slower nominal trim rate than the fastest automatic trim system installed
- **WHEN:** When flight-testing out-of-trim recovery characteristics on aircraft equipped with dual-rate speed trim or augmentation trim actuators
- **WHY:** Testing only 3 seconds at a slower 0.2 deg/s trim rate understates pitch transients and column forces generated by a 0.27 deg/s automatic trim runaway and conceals cumulative out-of-trim divergence when cycles reset every 5 seconds.
- **PROOF:** FAA JATR (Oct 2019, O3.8-A–B & F3.8-A) documented that 737 MAX 14 CFR 25.255 out-of-trim compliance used 0.6 units (3 s at the 0.2 deg/s flaps-up main electric trim rate) rather than MCAS's faster 0.27 deg/s rate and ignored repeated activations. ([source](https://www.faa.gov/sites/faa.gov/files/2021-08/Final_JATR_Submittal_to_FAA_Oct_2019.pdf))

### `AVIA-006` — aircraft_turnaround_maintenance_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT re-engage a tagged-out circuit breaker on a faulted dual-channel FQIS processor during an aircraft turnaround to verify an earlier diagnosis without restoring single-channel isolation (or grounding the aircraft if gauges remain blank).
- **WHEN:** During a line turnaround when channel 2 of a dual-channel FQIS processor with a failover-lockup bug has been collared/tagged out under an MEL to keep healthy channel 1 online.
- **WHY:** Powering both channels up simultaneously re-triggers the processor's fault-transfer flaw, locking the system onto the defective channel and wiping out cockpit fuel indications right before the next crew arrives.
- **PROOF:** At Dorval Airport on July 23, 1983 ('The WORST Pilot Mistakes In Aviation!'), an avionics technician alone in the Air Canada Boeing 767 C-GAUN cockpit re-engaged the yellow-tagged channel 2 FQIS breaker to power both channels and verify the Edmonton diagnosis, causing all cockpit fuel gauges to immediately go blank again. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-019` — crew_maintenance_handover_communication (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on ambiguous verbal maintenance briefings ('worked on this problem before') that let incoming flight crews assume a fault has been continuously present on prior flights, rather than explicitly clarifying exact defect history against the technical logbook.
- **WHEN:** During pre-flight crew handovers involving recurring avionics defects temporarily cleared via circuit-breaker reset and MEL deferral.
- **WHY:** Ambiguous verbal phrasing induces pilots to misread fault recency and continuity, corrupting their mental model of system health and MEL applicability ahead of flight.
- **PROOF:** On July 23, 1983 in Edmonton on Air Canada Boeing 767 C-GAUN ('The WORST Pilot Mistakes In Aviation!'), when the technician told the outgoing crew he had worked on the FQIS issue before, the captain mistakenly assumed the aircraft had already been flying with that fault the previous day, which was false. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-025` — minimum_equipment_list_compliance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT dispatch an aircraft under a single-channel FQIS Minimum Equipment List (MEL) deferral if cockpit fuel gauges are blank or without performing a manual dripstick check of the fuel load.
- **WHEN:** When dispatching a commercial aircraft with one Fuel Quantity Indicator System channel tagged inoperative under MEL provisions.
- **WHY:** The MEL permits single-channel operation solely because active cockpit display on the healthy channel plus manual dripstick verification preserves fuel-monitoring redundancy; departing with blank gauges leaves pilots with zero in-flight fuel indication.
- **PROOF:** As documented in 'The WORST Pilot Mistakes In Aviation!' regarding Air Canada Boeing 767 C-GAUN in July 1983, the MEL strictly forbade total loss of cockpit fuel indication (requiring grounding if blank) and allowed single-channel flight only when channel 1 gauges displayed fuel and a manual dripstick check replaced lost redundancy. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-050` — asrs_vnav_stepdown_capture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely passively on LNAV/VNAV PATH automation to initiate step-down descents after setting zeros in the altitude alerter at an initial approach fix.
- **WHEN:** When flying an RNP approach with closely spaced waypoints and mandatory descending crossing restrictions (e.g., 5,000 ft at IAF to 4,400 ft at the next fix).
- **WHY:** Even with the FMC programmed and MCP in LNAV/VNAV PATH, setting zeros in the altitude alerter does not guarantee automatic descent initiation, leaving the aircraft level above profile until manual Vertical Speed intervention or an ATC deviation query.
- **PROOF:** NASA ASRS Report ACN 0: Crew on SNA RNP-Z Runway 20R stayed level at 5,000 ft past KLEVR IAF despite LNAV/VNAV PATH and zeros set, missing the mandatory 4,400 ft MNNIE descent until intervening with Vertical Speed and requesting a visual approach. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-053` — asrs_silent_pressurization_warning_failure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT depend on the master warning or cabin altitude warning light as the primary detector of cabin depressurization at high cruise altitudes.
- **WHEN:** When cruising above 10,000 ft MSL (such as FL240) in a pressurized turboprop or transport-category aircraft.
- **WHY:** Pressurization warning annunciators can fail to illuminate even when differential pressure drops (5.5 PSI) and cabin altitude climbs past 10,000 ft, allowing silent hypoxia progression unless crews physically scan cabin altitude and differential pressure gauges on cruise checklists.
- **PROOF:** NASA ASRS Report ACN 5: DHC8-100 First Officer discovered 5.5 PSI differential pressure and cabin altitude climbing past 10,000 ft at FL240 during the cruise checklist with zero master warning or cabin altitude warning light illuminated, requiring descent to FL200. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-054` — asrs_tower_unconfirmed_go_around_and_exits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pass an inter-position go-around recommendation without verifying Local Controller receipt when terminal-side runway exits are blocked.
- **WHEN:** When a landing aircraft rolls past open terminal-side exits toward occupied taxiways (e.g., G1/G2) while trailing traffic approaches the landing threshold.
- **WHY:** Leaving the landed aircraft on the runway instead of turning it off onto an open opposite-side taxiway, combined with an unconfirmed go-around suggestion between Handoff and Local controllers, allows trailing traffic to cross the threshold over an occupied runway and causes an Operator Error.
- **PROOF:** NASA ASRS Report ACN 6: A320 rolled past G3 while G2/G1 were occupied and was not turned left onto Taxiway Hotel; Handoff's go-around advice was not confirmed by Local, and the trailing MD80 crossed the Runway XXL threshold before self-initiating a go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-059` — asrs_nontowered_sun_glare_opposite_traffic (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cross a non-towered runway hold-short line solely on a silent CTAF frequency and a quick upwind/final visual scan when sun glare obscures the opposite end.
- **WHEN:** When departing into light winds at a non-towered airport where opposite-direction traffic could land silently into or out of sun glare.
- **WHY:** No-radio aircraft using the opposite runway do not appear on CTAF, and low-angle sun glare completely masks an aircraft in the landing flare against the sky or runway surface, putting a departing aircraft directly onto an active head-on collision course.
- **PROOF:** NASA ASRS Report ACN 13: At non-towered CEW holding short of Runway 35 with 6-7 minutes of CTAF silence and winds favoring 35, an FBO vehicle alerted the pilot just before takeoff to a silent light aircraft flaring opposite-direction on Runway 17 hidden by sun glare. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-060` — asrs_nontowered_holdshort_blindspot_and_abort (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT initiate takeoff at a non-towered airport immediately after switching back from an ATC clearance frequency without checking the opposite-runway final, and NEVER continue the roll if opposing traffic appears.
- **WHEN:** When hold-short line geometry faces only the approach end of your departure runway and you were off CTAF copying an IFR clearance in hazy sky conditions.
- **WHY:** Being off CTAF misses position calls from arriving traffic, hold-short orientation physically hides the departure end until entering the runway, and white aircraft blend into haze—so failing to visually clear the opposite final or failing to abort upon sighting causes a runway NMAC.
- **PROOF:** NASA ASRS Report ACN 14: Crew copied an IFR release off CTAF at a hold-short line blind to the Runway 23 final, entered Runway 5 into a hazy sky, encountered a silent white aircraft on short final for Runway 23, and failed to abort takeoff, creating an NMAC. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-063` — asrs_rotor_blade_verbal_sn_handoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign off rotor-blade swap logbooks or ship unserviceable blades on a Repair Order using verbal mechanic reports without physically reading the part and serial numbers off each blade.
- **WHEN:** When performing multi-blade track-and-balance swaps or replacements and later packaging removed unserviceable rotor blades for repair shipment under time pressure or poor lighting.
- **WHY:** Verbal handoffs of swapped or replaced serial numbers during fast-paced track-and-balance work frequently scramble component identities, corrupting aircraft airworthiness logbooks and causing mismatched or wrong physical blades to be boxed and shipped under inaccurate Repair Orders.
- **PROOF:** NASA ASRS Report ACN 17: During helicopter main-rotor track-and-balance blade swaps and replacements, a technician trusted verbal mechanic S/N reports for logbook sign-offs and later shipped unserviceable rotor blades under Repair Orders without physically checking P/Ns or S/Ns on the blades. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-064` — asrs_sid_speed_restriction_ambiguity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT guess between conflicting SID speed restriction entries upon reaching 10,000 feet without ATC clarification.
- **WHEN:** When flying a published RNAV SID whose speed restriction box lists both a 280 KIAS post-10,000-ft speed and an airport-specific 250 KIAS limit.
- **WHY:** Ambiguous phrasing between 'Upon reaching 10,000 feet' and airport-only speed notes can cause crews to maintain 250 KIAS when ATC expects 280 KIAS (or vice versa), creating procedural deviation and climb separation conflicts.
- **PROOF:** NASA ASRS Report ACN 18 (Falcon 900 on KCLT KRITR 1 RNAV SID clarified 280 vs 250 KIAS requirement with Charlotte Departure prior to 10,000 ft) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-069` — asrs_suas_military_airspace_activation_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on scheduled GI/SAMS activation times or single unverified TMU callbacks when military airspace suddenly illuminates early on radar scopes.
- **WHEN:** When special-use military airspace (e.g., WIANG A/B/C) activates ahead of published schedule while TMU positions are combined under low staffing.
- **WHY:** Combined-position TMU overload delays phone verification and produces contradictory status reports (confusing accidental activation with adjacent VOK airspace activation), exposing high-altitude or overflying traffic to active military airspace incursions.
- **PROOF:** NASA ASRS Report ACN 26 (Northeast Area FLM received conflicting TMU status after WIANG A/B/C activated 15 minutes before SAMS/GI XX00Z schedule) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-071` — asrs_etops_maintenance_signoff_complacency (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an outstation Pre-Departure Check sign-off guarantees hydraulic quantity limits or engine fan-blade FOD clearance before an ETOPS flight.
- **WHEN:** When accepting an aircraft (e.g., B737-800) at a remote or island station prior to ETOPS departure after maintenance signs off Pre-Departure Checks.
- **WHY:** Outstation mechanics can sign off PDCs while overlooking overserviced hydraulic reservoirs (106% on System A) and ingested FOD (paper lodged in fan blades leaving spinner and blade streaks), compounding flight-crew hesitation to report ambiguous walkaround observations.
- **PROOF:** NASA ASRS Report ACN 29 (B737-800 Captain discovered 106% 'A' hydraulic quantity and paper lodged in #1 engine fan blades after island PDC sign-off) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-074` — asrs_closed_runway_turnoff_night_lighting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ease off deceleration on a night rollout expecting to use a closed intersecting runway as a high-speed turnoff without verifying its lighting status.
- **WHEN:** When landing at night on an active runway (e.g., KORD RWY 27L) and planning to exit onto a closed runway (e.g., RWY 4L) not visited since closure.
- **WHY:** Closed runways authorized for exit often have lead-off lines, taxiway centerline lights, and taxiway edge lights permanently removed, turning the exit into an unlit dark gap between runway edge lights while the aircraft still carries excessive rollout speed.
- **PROOF:** NASA ASRS Report ACN 32 (Air carrier Captain lost orientation at night on KORD RWY 27L rollout after easing brakes for unlit closed RWY 4L) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-075` — asrs_fmc_arrival_clearance_bypassed_iaf (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a full STAR/arrival insertion in the FMC without deleting bypassed upstream fixes when previously cleared direct to an intermediate fix.
- **WHEN:** When ATC clears an aircraft direct to a downstream fix on an arrival (e.g., second fix on ZSPD SAS12I) and subsequently issues 'cleared for the arrival' starting at an earlier IAF.
- **WHY:** Loading the full arrival re-inserts the upstream IAF (SASAN) as the active waypoint behind the aircraft; if the LEGS page is not cleaned up to sequence direct to the cleared second fix, engaging LNAV immediately commands a sharp reversal turn toward the bypassed IAF.
- **PROOF:** NASA ASRS Report ACN 33 (B747-400 turned 30 degrees left toward bypassed IAF SASAN after loading SAS12I arrival following prior direct-to-second-fix clearance) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-078` — asrs_wake_vortex_visual_spacing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept a tight visual-approach turn behind a heavier aircraft without requesting reduced airspeed or wider longitudinal spacing from ATC before intercepting final.
- **WHEN:** When sequenced on a close-in visual approach intercept (e.g., 180 kt turn to final) behind a larger category or heavier preceding jet.
- **WHY:** Turning into tight trail behind a heavier jet places the trailing aircraft directly into the preceding wake vortex core, inducing an uncommanded 50-60 degree roll, autopilot disconnect, repeated wake encounters, and forced early deceleration below ATC speed clearances to preserve stall margin.
- **PROOF:** NASA ASRS Report ACN 503 (CRJ900 trailing A320 on ATL Runway 27L visual approach; Pilot Monitoring failed to request slower speed before wake encounter) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-080` — asrs_bleed_air_fume_event (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue normal flight or dismiss a cockpit 'dirty sock' odor after an initial negative cabin check when prior fume-event write-ups exist in the aircraft logbook.
- **WHEN:** During cruise or descent on bleed-air-pressurized aircraft when cockpit crew detect a dirty-sock odor and logbook history shows unresolved fume events.
- **WHY:** Contaminated bleed-air fumes can appear transiently across cabin zones and re-intensify during descent and landing thrust changes, exposing crew and cabin staff to toxic fumes that cause metallic/acid taste, headaches, raw throat, burning eyes, coughing, and voice loss.
- **PROOF:** NASA ASRS Report ACN 506 (A321 with prior logbook fume-event write-ups; recurring dirty-sock odor caused headache, metallic/acid taste, burning eyes, and voice loss in flight attendants) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-081` — asrs_silent_flap_elec_failure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume flaps have extended during approach deceleration solely from the absence of an EICAS warning; verify flap position indicators and check status messages.
- **WHEN:** During initial approach deceleration (e.g., slowing 210 to 190 kt while selecting flaps 1 and 5) on EICAS-equipped aircraft such as the B757-200.
- **WHY:** A `SLAT/FLAP ELEC` electrical failure can prevent flap actuation completely while posting only a lower-priority status message and no EICAS warning, leaving the aircraft clean and forcing a high-speed (167 kt), heavy-weight zero-flap landing with severe brake thermal loading.
- **PROOF:** NASA ASRS Report ACN 509 (B757-200 flaps stayed up with zero EICAS warning and only a `SLAT/FLAP ELEC` status message, forcing a 167 kt flaps-up landing at 163,000 lbs) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-087` — asrs_expectation_bias_wrong_runway (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fly a pre-briefed habitual runway approach setup under heavy deceleration workload without verifying the cleared and read-back runway against the loaded approach course.
- **WHEN:** On descent into a high-familiarity airport while simultaneously managing steep speed reduction (e.g., 250 to 180 kt) and vertical-path tracking.
- **WHY:** High deceleration and vertical-path workload suppresses error detection on verbal readbacks, allowing expectation bias from flying a familiar runway 99% of the time to keep the crew tracking and aligning on the wrong parallel or alternate runway.
- **PROOF:** NASA ASRS Report ACN 518 (B757 crew read back ILS RWY XX while busy slowing 250 to 180 kt on path, yet lined up for habitual RWY XY until ATC halted descent at 7,000 ft) ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-088` — touch_and_go_directional_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply full takeoff power during a touch-and-go rollout before confirming flaps are retracted and centerline directional control is stabilized.
- **WHEN:** During the landing-to-takeoff transition of a touch-and-go, especially with student or low-time solo pilots.
- **WHY:** Rushing to full power while the aircraft is still unsettled from touchdown and before flap reconfiguration amplifies yaw asymmetry; accidental over-application of left rudder accelerates the aircraft off the runway side faster than pulling power and applying opposite rudder can arrest it.
- **PROOF:** NASA ASRS ACN 521: A C172 student pilot on his second solo rushed into full power during a touch-and-go after a centerline touchdown without verifying flaps were up, over-applied left rudder, and veered 5 feet off the left side of the runway before power reduction and right rudder regained control. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-092` — runway_incursion_abrupt_exit (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT execute a sharp or 180-degree off-runway turn prior to a designated taxiway exit to vacate an active runway under traffic go-around pressure.
- **WHEN:** When a solo or low-time pilot realizes they have entered an active runway ahead of arriving traffic calling go-arounds and tries to clear the runway quickly.
- **WHY:** Perceived urgency and fear of being in trouble cause the pilot to hold constant rudder and force an abrupt 180-degree turn off the paved runway before reaching an actual exit taxiway, resulting in loss of ground directional control, a runway excursion, and aircraft damage.
- **PROOF:** NASA ASRS ACN 525: On his first solo, a student pilot taxied onto the runway, heard two downwind aircraft call go-around, panicked while holding position as planes overflew, then taxied and turned hard left 180 degrees before the runway exit with constant left rudder, causing a runway excursion and aircraft damage. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-095` — dual_instruction_rollout_transfer (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep foot pressure on rudder pedals or toe brakes after the flight instructor calls for flight controls during an unstable landing rollout, and DO NOT apply opposing rudder and brakes simultaneously.
- **WHEN:** During dual-instruction landing rollouts, particularly at night into unfamiliar airports when directional stability begins to deteriorate.
- **WHY:** Simultaneously applying left and right rudder alongside toe brakes induces lateral instability on rollout; if the student keeps foot pressure on the pedals after the instructor calls for flight controls, the trapped inputs override the instructor's recovery control and drive the aircraft off the runway into terrain.
- **PROOF:** NASA ASRS ACN 528: On a night cross-country into an unfamiliar airport, a student applied both left and right rudder and brakes after touchdown, destabilizing the rollout; despite the CFI calling for flight controls, the student's foot stayed on the rudder and brakes, causing a sharp left runway excursion into dirt that damaged the prop, wingtip, and nosewheel. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-097` — flap_lock_overspeed_pitch_down (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abruptly push the nose down to level off beneath cloud bases before reducing thrust when a flap-lock ECAM/fault occurs near the current flap configuration's maximum speed.
- **WHEN:** During third-segment climb acceleration (e.g., flaps at 1+F) close to the configuration's maximum placard speed while attempting to stay VMC below clouds.
- **WHY:** When flaps lock at an intermediate setting while the aircraft is already accelerating toward clean speed near the configuration limit, abruptly pitching the nose down to avoid IMC converts potential energy into airspeed faster than pulling thrust levers to idle can arrest acceleration, driving the locked flaps into overspeed.
- **PROOF:** NASA ASRS ACN 534: On an A319 third-segment climb, ECAM "F/CTL Flaps Lock" appeared at 1+F while accelerating near max configuration speed; the captain immediately pushed the nose over to level off before entering a cloud base, causing the aircraft to accelerate into flap overspeed even as thrust levers were pulled to idle. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-101` — disguised_hazmat_checked_baggage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume liquid containers labeled as benign household goods (e.g., laundry detergent bottles) in checked baggage are non-hazardous during security screening or cargo-leak response.
- **WHEN:** During passenger checked-baggage security screening and when investigating liquid spills inside aircraft cargo compartments.
- **WHY:** Hazardous liquids repackaged inside ordinary consumer containers such as laundry detergent bottles can defeat routine TSA checked-baggage screening; once loaded into the forward cargo pit, container leakage spills hazardous chemicals in flight or on the ramp, triggering hazmat violations, work refusal, and maintenance grounding.
- **PROOF:** NASA ASRS ACN 1503: A B737 First Officer reported a hazardous liquid spill in the forward cargo compartment caused by a checked passenger bag containing hazardous liquid concealed inside laundry detergent containers that TSA screening missed, resulting in work refusal and maintenance action. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-102` — asrs_cockpit_efb_mount_ergonomics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fly or taxi an aircraft with a cockpit iPad or EFB mount that drops below the clipboard or window line
- **WHEN:** During ground taxi and crosswind landings requiring large lateral arm and elbow control deflections in B-737 flight decks
- **WHY:** A mount hanging several inches below the window/clipboard line physically blocks arm travel during taxi and strikes the pilot's elbow and forearm during crosswind landing control inputs
- **PROOF:** NASA ASRS ACN 1504: B-737 Captain reported newly upgraded cockpit iPad holders dropped below the clipboard/window line, impeding taxi arm movement and bumping elbow/forearm during multiple crosswind landings ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-103` — asrs_visual_approach_handoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue a Tower frequency change to an aircraft on a visual-approach base-leg vector before issuing the visual approach clearance
- **WHEN:** During congested approach radio traffic when an aircraft has reported the airport in sight near the extended runway centerline
- **WHY:** Transferring frequency without an explicit approach clearance or confirmed callsign/position leaves the crew un-cleared to descend or turn onto final, causing them to fly through the final approach course and force a go-around
- **PROOF:** NASA ASRS ACN 1505: Pilot on a base-leg visual-approach vector reported airport in sight during radio congestion; Approach lost track of callsign/position and switched crew to Tower without approach clearance, causing overshoot of final and missed approach ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-106` — asrs_throttle_friction_lock_takeoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rotate for takeoff in a multi-engine turboprop without verifying the throttle friction lock is set
- **WHEN:** During pre-takeoff checklist execution and initial climb immediately after rotation when releasing power levers to retract landing gear, especially in unfamiliar or newly delivered airframes
- **WHY:** Without friction lock tension holding the levers in position, removing a hand from the throttles to raise the landing gear allows a power lever to vibrate or slip back to idle, causing sudden asymmetric thrust loss and auto-feather activation right after liftoff
- **PROOF:** NASA ASRS ACN 1510: BE90 First Officer flying a newly received aircraft lost left-engine power upon releasing throttles after rotation to raise gear because the throttle friction lock was unset and the left power lever slipped to idle ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-107` — asrs_post_paint_window_gasket (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER release an aircraft into normal cruise operations directly out of a paint shop without verifying proper seating of reinstalled window gaskets
- **WHEN:** On the first flight following exterior aircraft painting or cabin door window reassembly in pressurized or unpressurized rotorcraft
- **WHY:** Improperly installed door window gaskets fail to retain the transparency under cruise aerodynamic loads and vibration, causing the window to pop out and depart the airframe in flight
- **PROOF:** NASA ASRS ACN 1511: AS350 helicopter just out of paint lost a cabin door window in cruise flight due to an improperly installed gasket, forcing a deceleration to 50-60 KTS and precautionary landing ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-109` — asrs_rnav_star_fix_nomenclature (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue or reprogram a late terminal RNAV arrival containing same-initial-letter fixes or overlaid transition labels without verifying exact fix spelling and runway-transition notes
- **WHEN:** When a crew is cleared to join an RNAV arrival (such as MHT ROZZE.ROZZE2) or change transitions while already approaching the high-workload terminal environment
- **WHY:** Multiple fixes starting with the same letter combined with graphically overlaid fixes (e.g., PNARD and NUUKM) obscure which transition applies to north versus south runways, inviting wrong-fix FMS entry under time pressure
- **PROOF:** NASA ASRS ACN 1513: Small Transport pilot flying ROZZE.ROZZE2 RNAV arrival into MHT documented multiple same-first-letter fixes and overlaid fixes (PNARD/NUUKM) creating high-workload FMS selection ambiguity across Runways 17/24/6/35 ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-110` — asrs_rnav_arrival_class_b_speed (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely unmonitored on FMC-commanded VNAV speeds during RNAV arrivals that pass beneath Class B airspace shelves
- **WHEN:** When flying new or modified RNAV STARs (such as into OAK) whose lateral and vertical profile transitions under Class B airspace
- **WHY:** FMC arrival speed schedules can command airspeeds exceeding the 200-knot regulatory limit beneath Class B airspace, causing an automatic FAR speed violation unless the crew intervenes manually
- **PROOF:** NASA ASRS ACN 1514: B737 Captain flying relatively new RNAV arrivals into OAK reported FMC-commanded speeds exceeded the 200-knot below-Class-B speed limit on multiple flights without manual pilot intervention ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-111` — asrs_eicas_troubleshooting_altitude_bust (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dive into troubleshooting EICAS miscompare checklists at low altitude before engaging the autopilot or stabilizing vertical flight path, nor dismiss visually normal white static-port deposits
- **WHEN:** During initial climb (e.g., 900 ft AGL) when repeating EICAS chimes and air-data miscompare alerts fire, and during preflight inspection of static ports
- **WHY:** Mud dauber nests made of white material in static ports look normal on preflight but corrupt air-data sensors after liftoff; hand-flying while distracted by scrolling EICAS checklists causes immediate overshoot of low assigned altitudes
- **PROOF:** NASA ASRS ACN 1515: Cirrus Vision SJ50 pilot experienced SFD ALT and two other EICAS miscompare alerts at 900 ft from white mud dauber nests in all 4 static ports, busting 1,500 ft assigned altitude to 1,750 ft while checklist troubleshooting before engaging autopilot ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-113` — asrs_night_approach_unlit_obstacle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fly a standard or low night glidepath to a runway with known unlit approach obstacles without holding an above-glideslope margin
- **WHEN:** During night visual approaches (such as ICL Runway 20) where red obstacle warning lights on structures in the approach path are reported burned out
- **WHY:** Without an active red warning light, unlit structures like grain bins are invisible against dark terrain at night, so any wind-shift drift or student tracking error places the aircraft on a near-CFIT trajectory
- **PROOF:** NASA ASRS ACN 1518: Flight instructor on a night landing flight to ICL Runway 20 had to take immediate evasive action when wind drift pushed the student close to unlit grain bins whose red obstacle light had been burned out for weeks ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-118` — asrs_autopilot_fight_hand_flying (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hand-fly turns or pitch corrections without first disconnecting the autopilot while troubleshooting uncommanded roll or fluctuating airspeed.
- **WHEN:** During climb or pre-cloud transition when the autopilot is engaged in HDG mode and the crew encounters roll anomalies or fluctuating airspeed.
- **WHY:** Manually commanding a turn or climb arrest while the autopilot remains engaged forces the pilot to fight the autopilot servos, masking genuine control or wake-turbulence cues, increasing cockpit workload, and delaying the decision to abort the climb and return.
- **PROOF:** NASA ASRS ACN 1525: A pilot receiving training engaged the autopilot in HDG mode after small left rolls and fluctuating airspeed, then began turning to a right downwind while discontinuing the climb until the instructor alerted him that the autopilot was ON and he was fighting it. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-121` — asrs_turbulence_cabin_confirmation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER descend into clouds or forecasted moderate turbulence on the assumption that a PA announcement seated the cabin crew without explicit seated confirmation.
- **WHEN:** During descent (e.g., approaching FL290) within minutes of cloud entry where moderate turbulence is expected and flight attendants have not called back to confirm they are belted.
- **WHY:** Without closed-loop confirmation from the cabin, flight attendants may still be securing galleys or standing when turbulence begins; issuing last-minute PA commands 1 minute prior to cloud entry denies sufficient time to sit and belt in, leading to crew injuries.
- **PROOF:** NASA ASRS ACN 1528: A B737 Captain told FAs 5 minutes prior to clean up and call when seated, gave two PA reminders 1 minute before cloud entry despite receiving no confirmation, and descended through FL290 into moderate turbulence while the third FA was still standing in the aft galley, causing injury and passenger sickness. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-126` — asrs_tailwheel_linkage_slop (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conduct tailwheel landing or stop-and-go training in an aircraft exhibiting excessive side-to-side free play in the tailwheel steering linkage.
- **WHEN:** During ground inspection or rollout/power transitions on stop-and-go landings in conventional-gear (tailwheel) aircraft.
- **WHY:** Lateral deadband between rudder deflection and tailwheel steering (such as 5 inches of sloppy travel) delays or eliminates positive ground directional authority during rollout and power-up, triggering sudden yaw divergence and runway excursion into edge signage.
- **PROOF:** NASA ASRS ACN 1534: During tailwheel stop-and-go training, directional control was lost and the aircraft ended up facing ~230 degrees after striking a runway electrical hold-short sign; post-incident inspection found ~5 inches of side-to-side sloppy tailwheel travel with the rudder held stationary. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-127` — asrs_deice_apu_intake_rotation_smoke (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow Type I/IV de-ice fluid near the APU or aft-fuselage area or rely solely on a 3-minute post-deice pack-off ground timer to prevent takeoff bleed smoke.
- **WHEN:** On rear-APU/pack regional jets (e.g., CRJ200) after Type I and Type IV de-icing application prior to takeoff.
- **WHY:** De-ice fluid sprayed into the APU/aft-fuselage area remains pooled while the aircraft sits or taxis flat, outlasting a timed ground delay; at takeoff rotation, nose-up pitch shifts the pooled fluid directly into the packs, flooding cockpit and cabin vents with smoke at 200–300 ft AGL.
- **PROOF:** NASA ASRS ACN 3501: A CRJ200 crew waited longer than the SOP 3-minute post-deice delay using the nav clock before turning packs on, yet at 200–300 ft AGL after rotation white smoke from de-ice fluid sprayed into the APU area flooded the cockpit and cabin, forcing an emergency return and evacuation. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-129` — asrs_step_climb_datablock_interim_conflict (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER overwrite an active cleared interim altitude in the ATC datablock with a higher requested altitude for handoff pre-staging while traffic remains directly above.
- **WHEN:** When step-climbing departing traffic in IMC to level 1,000 ft beneath an overhead aircraft (e.g., FL300 below FL310) prior to sector handoff.
- **WHY:** Pre-entering the higher requested altitude (FL330) into the handoff datablock while withholding traffic calls until aircraft are side-by-side obscures the active altitude cap and allows high vertical closure rates toward FL310 in IMC, triggering an avoidable TCAS Resolution Advisory before level-off.
- **PROOF:** NASA ASRS ACN 3504: While a jet climbed to FL300 beneath a transport at FL310, the D-side changed the datablock interim altitude to FL330 for handoff and ATC did not call traffic until the aircraft were side-by-side, leading to an IMC TCAS RA that arrested the climb at FL296. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-130` — asrs_ils_faf_glideslope_altitude_discrepancy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore a repeatable discrepancy between the charted ILS Final Approach Fix glideslope crossing altitude and your actual barometric altitude on the electronic glideslope.
- **WHEN:** When crossing a DME/GPS-defined Final Approach Fix while tracking an ILS electronic glideslope (e.g., CEKRA at 9.9 DME on RUT ILS Z RWY 19).
- **WHY:** A consistent 400-ft mismatch across multiple airframes and weather regimes signals either an erroneous approach-plate crossing altitude or a misaligned electronic glideslope beam, creating a systematic vertical-profile hazard if left unreported or unverified against raw DME/GPS altitudes.
- **PROOF:** NASA ASRS ACN 3506: On three consecutive days across different aircraft and weather conditions on the RUT ILS Z RWY 19 approach, aircraft centered on the glideslope crossed FAF CEKRA (9.9 DME / GPS) at 4,300 ft instead of the charted 3,900 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-131` — asrs_compressor_stall_no_egt_warning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for EGT overtemp or vibration exceedances before reducing thrust and executing the compressor-stall QRH during initial climb.
- **WHEN:** Initial climb or high-power phase when multiple bangs, airframe shudder, momentary yaw, or N1 surges appear without EGT or vibration warnings.
- **WHY:** Compressor stalls produce violent airflow disruption, thrust asymmetry, and visible smoke well before thermal limits or vibration sensors trip; holding climb power risks uncontained stall progression or structural engine damage.
- **PROOF:** NASA ASRS ACN 3507: During initial climb at ~1,000 ft MSL, the #3 engine suffered 5-7 loud bangs, airframe shudder, yawing, N1 gauge surges, and black smoke reported by tower, with zero overtemp or excessive vibration indications until thrust was manually reduced to ~2/3 power. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-132` — asrs_digital_atis_trailing_timestamp (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept a digital ATIS altimeter setting from the header time alone without verifying the observation timestamp following the ATIS body.
- **WHEN:** Obtaining digital ATIS during descent (especially through FL180) when observed winds diverge from the forecast or pressure is changing rapidly.
- **WHY:** Digital ATIS formats can display the message retrieval time above the text while placing the stale weather-observation timestamp at the bottom; applying an outdated altimeter setting shifts indicated altitude linearly (~1,000 ft per 1.00 inHg), causing uncommanded altitude busts below assigned ATC clearances.
- **PROOF:** NASA ASRS ACN 3508: A CRJ900 crew descending through FL180 into MSP saw XL:44Z above the digital ATIS body, missed the trailing XA:53Z observation timestamp, set stale altimeter 30.11 instead of 29.52, and descended to 8,600 ft mode-C when cleared to 9,000 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-133` — asrs_tailwind_glideslope_gpws_trigger (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT carry high approach speeds (e.g., 170 KIAS at partial flaps) down an ILS glideslope when a strong tailwind aloft is present.
- **WHEN:** Flying a coupled or manual glideslope approach around 2,000 ft AGL or lower with high indicated airspeed and a ~30 kt or greater tailwind aloft.
- **WHY:** A tailwind increases groundspeed above indicated airspeed, forcing a proportionally higher vertical descent rate (VVI) to stay on a fixed glideslope angle; that elevated sink rate can exceed GPWS terrain-closure thresholds and force a mandatory terrain-avoidance go-around even when on LOC/GS.
- **PROOF:** NASA ASRS ACN 3509: A B737 coupled on ILS 34L into RNO at Flaps 5 and ~170 KIAS encountered a ~30 kt tailwind at altitude, increasing descent VVI enough to trigger a GPWS terrain warning at ~2,000 ft AGL despite being visually aligned on LOC/GS. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-134` — asrs_bleed_duct_uncontrollable_temp (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue climbing into high flight levels when cockpit temperature becomes uncontrollable after an unexplained takeoff thud, even if engine gauges read normal.
- **WHEN:** Climbing past 10,000 ft after an unattributed structural or mechanical thud during takeoff power application followed by loss of cabin/cockpit temperature control.
- **WHY:** A partially cracked bleed or air-conditioning pack duct can leave engine parameters normal and hold marginal cabin pressure at low differential pressure, then rupture catastrophically under higher differential pressure at altitude—triggering rapid decompression, loud cabin noise masking interphone chimes, and an emergency descent/overweight landing.
- **PROOF:** NASA ASRS ACN 3510: After a dull thud at takeoff power with normal engine indications, cockpit temperature became uncontrollable through 10,000 ft; at FL280 a left AC pack stainless steel duct peeled open completely at a weld joint, causing cabin altitude >10,000 ft at 1,000 fpm, acoustic masking of call chimes, and failure of passenger O2 masks to deploy. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-135` — asrs_intact_breaker_alternator_failure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an un-tripped alternator circuit breaker means charging is intact or continue enroute after simultaneous RF/avionics anomalies.
- **WHEN:** Experiencing uncommanded radio static, a stuck transmit key, or unexpected ELT activation in flight even when no electrical circuit breakers have popped.
- **WHY:** Alternator or voltage-regulator failures frequently occur without tripping the alternator circuit breaker, while a stuck transmitter and active ELT rapidly deplete battery capacity and sever ATC/tower communications if the flight continues past the nearest suitable airport.
- **PROOF:** NASA ASRS ACN 3511: Enroute in a BE-35, persistent static progressed to a stuck mic and spurious ELT activation before the pilot checked the panel and found the alternator not charging despite an un-tripped circuit breaker; cycling the field switch and breaker failed to restore power, requiring immediate diversion. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-137` — asrs_vnav_missing_perf_pitchover (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remain in VNAV pitch mode or rely on pre-takeoff FMA verification if the aircraft pitches over around 400 ft RA with VNAV ALT annunciated below MCP altitude.
- **WHEN:** Initial climb around 400 ft RA on an LNAV/VNAV departure when unexpected pitch-over, deceleration, or VNAV ALT appears despite a higher cleared MCP altitude.
- **WHY:** Missing or dropped CDU performance/legs data causes VNAV to command premature level-off and deceleration right after takeoff regardless of MCP altitude and pre-takeoff FMA checks; staying in VNAV risks low-altitude stall/flap-speed exceedance unless overridden immediately with FLCH and manual speed selection.
- **PROOF:** NASA ASRS ACN 3513: During an 820,000 lb LNAV/VNAV takeoff from VHHH with proper takeoff FMAs, the aircraft decelerated and pitched over at ~400 ft RA displaying VNAV ALT instead of VNAV SPD despite 5,000 ft in the MCP window because all CDU legs/performance data was missing, requiring manual switch to FLCH and manual speed setting. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-138` — asrs_high_sink_rate_visual_trail (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sustain steep autopilot descent rates (e.g., 2,400 fpm) when sequenced closely in trail behind traffic on a visual approach.
- **WHEN:** Following preceding arrival traffic within ~6 NM on a visual approach where the lead aircraft may maneuver, slow, or execute a 360 to lose altitude.
- **WHY:** High vertical momentum (~2,400 fpm) on autopilot consumes hundreds of feet of altitude during arrest and turn initiation; if the lead aircraft maneuvers unexpectedly and ATC issues an immediate level-off and vector, disconnecting the autopilot still produces high G-loads and 200-300 ft altitude excursions.
- **PROOF:** NASA ASRS ACN 3514: A corporate jet descending at 2,400 fpm and 210 kts 6 NM behind an airliner on visual approach 07R at LAS could not arrest its sink rate before overshooting an emergency 8,000 ft level-off down to 7,700-7,800 ft while turning aggressively after the lead airliner executed an unplanned right 360. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-139` — asrs_notam_taxiway_closure_runway_exits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat taxiway-closure NOTAMs as leaving runway turnoffs open or rely on unlabeled A/FD diagrams to plan runway exits.
- **WHEN:** Planning landing or departure at an airport with active taxiway construction NOTAMs and airport diagrams lacking explicit taxiway labels.
- **WHY:** Taxiway closures frequently sever every mid- and end-runway turnoff (leaving zero asphalt) without an explicit runway-exit NOTAM; without verified exit availability, a non-STOL landing forces an unplanned back-taxi on the active runway into the path of trailing final-approach traffic.
- **PROOF:** NASA ASRS ACN 3515: At GAI, NOTAMs closed Taxiways F, E, D, the parallel taxiway, and self-fuel ramp taxiway without stating runway exits had zero asphalt, and the A/FD omitted taxiway labels; an RV12 landing Rwy 32 found no exits past the first STOL turnoff, had to back-taxi ahead of short-final traffic, and exited onto grass. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-141` — asrs_ctaf_reciprocal_runway_takeoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat CTAF radio silence and a pre-lineup visual scan as confirmation that the reciprocal runway is clear of short-final traffic.
- **WHEN:** Departing a non-towered airport with intersecting or bidirectional runway operations after zero CTAF replies.
- **WHY:** NORDO aircraft or pilots on the wrong frequency routinely fly straight-in or short-final approaches to the opposite runway without transmitting; a single scan before entering the runway can miss low-profile traffic aligned head-on, forcing a high-speed rejected takeoff after power is set.
- **PROOF:** NASA ASRS ACN 3519: A Beechjet 400A crew broadcast taxi and Rwy 10 departure calls on CTAF 123.075 at Statesville Regional, heard no traffic, and scanned visually before lineup, yet 5 seconds into takeoff roll encountered unannounced traffic on short final for opposite-direction Rwy 28, forcing an aborted takeoff. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-143` — asrs_lineup_flicker_warning_suppression (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold or dismiss a momentary Master Warning blink observed during runway lineup just because engine gauges appear normal afterward.
- **WHEN:** Lining up on the runway or completing before-takeoff flows when any transient Master Warning or caution flicker occurs prior to setting takeoff power.
- **WHY:** Intermittent electrical/cannon-plug faults or borderline fluid pressures frequently manifest as brief blinks at idle/taxi power and convert into hard warnings under takeoff vibration and acceleration near V1, turning a benign zero-speed gate return into a high-energy rejected takeoff.
- **PROOF:** NASA ASRS ACN 3523: A DHC-8-100 FO saw the Master Warning faintly blink during before-takeoff flow lining up on Rwy 34 and stayed silent because indications looked normal; just before V1 (~85-90 kts) Master Warning and #1 Engine Low Oil Pressure lit continuously, forcing a high-speed RTO (cannon plug cleaned and oil added at gate). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-147` — asrs_ground_headset_relay_stop_signal (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on headset voice commands or resume headset explanations without visual hold confirmation when a non-tug ground walker fails to stop pushback.
- **WHEN:** Executing pushback with a headset operator walking off the tug, especially under potential language barriers when ATC/Ramp issues an urgent hold or stop order.
- **WHY:** When the headset person is not driving the tug and has partial comprehension of urgent commands like 'stop', verbal headset relays fail to halt the tug and continued headset chatter after a pause can be misread by the tug driver as a signal to resume pushing into conflicting traffic.
- **PROOF:** NASA ASRS ACN 3528 (During A320 pushback after Ramp ordered hold for traffic behind, non-tug headset handler did not comprehend 'stop', kept pushing until Captain yelled and waved out the window, then resumed pushing again while Captain explained the hold on headset). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-148` — asrs_cpdlc_aircraft_swap_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an ATC route clearance was verified or matches the filed route merely because the CPDLC display shows no pending acknowledgment message.
- **WHEN:** Splitting preflight duties under time pressure or after an unscheduled aircraft swap where one pilot leaves the flight deck before joint briefing.
- **WHY:** Once a CPDLC message is acknowledged or cleared from the pending queue, no visual alert remains on the display; a returning pilot checking panel state misinterprets the quiet queue as clearance confirmation, leaving unbriefed ATC route revisions undetected in the FMC.
- **PROOF:** NASA ASRS ACN 3530 (Following a 55-minute late arrival and unscheduled aircraft swap at MCO, FO checked cockpit setup, saw no CPDLC message needing acknowledgment, and assumed Captain had accepted the clearance, masking a route revision until radar vector departure to JCT). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-149` — asrs_post_distraction_route_reverify (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT verbally brief an IFR departure route 'as filed' from memory or skip post-distraction FMC/CPDLC re-verification after pushback cautions or ramp moves.
- **WHEN:** Conducting rushed Pilot Flying briefings followed by Master Caution QRH actions or unplanned ramp repositioning between pushback and takeoff.
- **WHY:** Expectation bias during a verbal 'as filed' briefing suppresses visual verification of revised clearances, and subsequent abnormal-checklist and ramp-maneuvering interruptions consume working memory so the FMC discrepancy remains unchallenged until departure radar vectors.
- **PROOF:** NASA ASRS ACN 3530 (Captain briefed route 'as filed' without re-reading CPDLC, then handled an Equipment Cooling Exhaust OFF Master Caution QRH and moved to a different ramp spot for a company aircraft, discovering an ATC-to-FMC route mismatch when vectored to JCT on initial climb). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-150` — asrs_arts_radar_cst_xxx_imc_upset (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss radar data-tag 'XXX' altitude dropouts and 'CST' coast status as routine equipment glitches when an IFR aircraft is maneuvering in low IMC.
- **WHEN:** Controlling IFR aircraft on legacy terminal radar (e.g., ARTS IIE) during climbs or heading vectors inside low-ceiling IMC (e.g., 600 ft OVC).
- **WHY:** Legacy radar trackers display 'XXX' and switch to 'CST' specifically when rapid altitude excursions or abrupt speed/heading changes exceed tracking filter limits; treating the dropout as benign radar lag delays ATC intervention during spatial disorientation and loss of control.
- **PROOF:** NASA ASRS ACN 3531 (TRACON controller on ARTS IIE turned IFR C172 right heading 250 in 600 ft OVC; tag dropped from 1,700 ft to 'XXX' and 'CST' off primary target, then re-acquired northbound at 1,100 ft as pilot reported a problem requiring emergency declaration). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-152` — asrs_aerotow_steep_turn_slack_release (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a glider on aerotow to drift outside a steep turn or cycle yaw and airbrakes to pull out slack near the runway without expecting tow release.
- **WHEN:** Performing an aerotow climb in a steep continuous turn close to the runway pattern where lateral drift induces tow-line slack.
- **WHY:** Drifting to the outside of a steep tow turn creates slack and abrupt line-tension surges when yaw and airbrakes are applied and retracted; this instability triggers an unplanned low-altitude tow release while poorly positioned, leaving minimal altitude (~350 ft AGL) and alignment margin to reach the runway.
- **PROOF:** NASA ASRS ACN 3534 (Second-solo student glider drifted right/outside during tow plane's steep continuous left turn, used yaw and airbrakes to remove slack, and had the tow line release 1-2 seconds after airbrake retraction at ~350 ft AGL, 1/4 mile from threshold and 30 degrees off centerline). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-153` — asrs_aerotow_post_release_collision (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT level wings straight ahead after an unexpected aerotow release without continuously tracking the tow plane's breakaway turn, nor turn across the glider's path.
- **WHEN:** Immediately following an intentional or unexpected aerotow rope release during a steep turning climb.
- **WHY:** A glider leveling wings straight ahead out of a left-turning tow becomes co-altitude and convergent if the tow pilot reverses into a right breakaway turn after release; losing continuous visual separation on breakaway creates an immediate head-on or crossing Near Mid-Air Collision vector.
- **PROOF:** NASA ASRS ACN 3534 (Immediately after tow release in a steep left turn, student glider pilot leveled wings straight ahead while the tow plane turned right onto a collision course, forcing an evasive pitch-up as the tow plane passed underneath in a Near Mid-Air Collision). ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-154` — tailwheel_ground_handling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply heavy or aggressive wheel brakes while turning in a tailwheel aircraft—use only feather-light brake pressure until rolling straight.
- **WHEN:** Exiting a runway onto a taxiway at excess taxi speed in a conventional-gear (tailwheel) aircraft while initiating or holding a turn.
- **WHY:** Because main wheels sit forward of the center of gravity, strong braking creates a nose-down pitching moment around the main axle; combined with lateral turning inertia, the tail lifts violently, causing a propeller strike and flipping the aircraft inverted.
- **PROOF:** NASA ASRS ACN 20001: solo tailwheel pilot exited onto Taxiway XX in a left turn, braked too hard to slow down, lifted the tail, struck the prop, and flipped the airplane upside down. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-155` — cockpit_smoke_oxygen_crm (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mix cockpit speaker audio with headset audio between pilots after donning quick-donning oxygen masks during a smoke or fumes emergency.
- **WHEN:** At low altitude shortly after takeoff (e.g., 500 ft AGL) when smoke or burning odors trigger oxygen mask use and an immediate emergency return.
- **WHY:** Oxygen mask regulator noise and speaker/headset channel mismatch degrade intra-cockpit voice clarity right when pilots must rapidly coordinate ATC priority handling, cabin checks, and FMGC direct-to diversion inputs.
- **PROOF:** NASA ASRS ACN 20003: A319 Captain on oxygen and cockpit speaker struggled to communicate with the First Officer on oxygen and headset after smelling smoke at 500 ft on takeoff, compounding FMGC diversion workload. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-159` — tis_evasive_maneuver_lag (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select a blind evasive turn direction based solely on a TIS traffic dot when fast-maneuvering aerobatic traffic is behind your aircraft.
- **WHEN:** Flying VFR holds near civil airports where military or aerobatic aircraft are maneuvering unannounced on UNICOM and TIS shows a co-altitude target behind you.
- **WHY:** TIS update latency lags behind rapid aerobatic bank and altitude reversals, collapsing the displayed target into an ambiguous co-altitude dot over your ownship with zero reliable cue on whether to climb, descend, or turn left or right.
- **PROOF:** NASA ASRS ACN 20008: VFR instructor in a practice hold south of CPK saw TIS jump from 1,000 ft high behind them to a co-altitude blob hovering over ownship from silent military T-6 aerobatics, unable to tell which way to evade until spotting the T-6 banking away 10 seconds later. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-161` — night_visual_mountain_glideslope_capture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set the Final Approach Fix minimum altitude and arm early glideslope capture on a night visual base turn in mountainous terrain without verifying intermediate ridge elevations.
- **WHEN:** Turning base 4 to 5 miles outside the FAF at night into an unfamiliar high-terrain airport (e.g., RNO Runway 16R) on a visual approach backed by an ILS.
- **WHY:** Misinterpreting glideslope intercept geometry while descending to the FAF minimum (6,400 ft at DICEY) before reaching the FAF lets early glideslope capture descend the aircraft toward un-briefed intermediate terrain (a 6,219 ft hill between TAKLE and DICEY).
- **PROOF:** NASA ASRS ACN 20010: crew flying night visual to RNO 16R dialed 6,400 ft and armed approach 4-5 miles outside DICEY, capturing glideslope through 7,000 ft and triggering EGPWS Terrain and Tower low-altitude alerts over a 6,219 ft hill. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-166` — vfr_flight_following_handoff_vector (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute an ATC collision-avoidance turn while descending on VFR flight following across a sector handoff without visually confirming the traffic's actual position and altitude.
- **WHEN:** Immediately after an enroute radar handoff while initiating a VFR descent and receiving a Mode C traffic call and small heading vector from the new controller.
- **WHY:** Controller handoff miscorrelation or stale/misread Mode C data can report traffic at the wrong clock bearing and altitude (e.g., 9,500 ft at 12 o'clock when actually ~8,600 ft at 10 o'clock), causing an avoidance turn to vector you directly into an NMAC.
- **PROOF:** NASA ASRS ACN 20016: BE36 handed off between OAK Center controllers descending below 9,000 ft was told traffic was 12 o'clock at 9,500 Mode C and given a 15-degree left turn, passing within 100 ft laterally and 200 ft above a Cessna at 10 o'clock. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-167` — frozen_gps_moving_map_airspace (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER climb above an overlying Class B airspace floor relying solely on an EFB or glide-computer moving map without verifying live map rotation during circling turns.
- **WHEN:** Thermalling or circling in a glider near or beneath a Class B airspace shelf (e.g., 3,500 ft MSL) while depending on GPS moving-map boundaries and audible airspace alerts.
- **WHY:** Silent GPS signal loss freezes the moving map at the last valid fix outside the Class B lateral boundary and disables audible airspace warnings, letting a climb above the floor penetrate Class B undetected until the pilot notices the map no longer rotates.
- **PROOF:** NASA ASRS ACN 20017: Mini-LAK glider pilot thermalling near ZZZ1 3,500 ft Class B shelf climbed to 4,000-4,100 ft because the glide computer map froze outside lateral boundaries after GPS signal loss. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-170` — unstabilized_approach_fms_resequencing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disconnect the autopilot to force a tailwind inbound turn at idle thrust to capture glideslope after an FMS mis-sequences abeam the runway.
- **WHEN:** Cleared for an ILS approach while passing abeam the airport with a tailwind, high groundspeed, and an FMS that prematurely sequences to the runway.
- **WHY:** Stopping the turn with HDG mode and fighting to resequence the FMS delays course alignment, while turning inbound manually at idle thrust without a procedure turn bleeds airspeed rapidly during descent in an attempt to meet the 1,000 ft AGL stabilization gate, triggering a stick shaker.
- **PROOF:** NASA ASRS ACN 20021: ERJ crew cleared for an ILS abeam the airport encountered premature FMS runway sequencing, skipped a procedure turn, and turned inbound manually at idle thrust with a tailwind to force glideslope capture, resulting in a speed deviation, stick shaker, and go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-171` — oceanic_datalink_cpdlc_ui_error (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER step away from an oceanic datalink sector after issuing a flight-level clearance without confirming SEND executed rather than VHF selection.
- **WHEN:** Transmitting an oceanic boundary altitude change on an Ocean21/ATOP workstation shortly before a controller relief break.
- **WHY:** Pressing VHF instead of SEND on the ATOP interface fails to transmit the CPDLC clearance to the aircraft while leaving the controller convinced the descent was issued, causing the flight to cross the oceanic FIR boundary at the wrong flight level.
- **PROOF:** NASA ASRS ACN 20022: ZNY Ocean21/ATOP controller hit VHF instead of SEND on a B767 FL340-to-FL310 descent clearance before taking a break, causing an airspace boundary altitude error into Santa Maria (LPAZ); multiple CPCs reported making the identical ATOP VHF-vs-SEND mistake. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-176` — parallel_runway_hold_short_incursion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an aircraft exiting a parallel runway onto a crossing runway will hold short of your active runway during your landing flare and rollout.
- **WHEN:** Landing on a parallel runway intersected by a crossing runway/exit (e.g., BOS 4L/33R) while preceding traffic exits the adjacent parallel runway.
- **WHY:** Pilots focused on runway exit and after-landing flow routinely overshoot intermediate hold-short bars on intersecting runways, entering the active parallel runway at touchdown speed and forcing emergency maximum braking to stop before downstream runway intersections.
- **PROOF:** NASA ASRS ACN 20029: ERJ-170 landing BOS 4L had to apply heavy braking to stop near Taxiway Quebec short of 33L when a Gulfstream exiting 4R onto 33R crossed onto 4L despite Tower hold-short and STOP instructions. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-179` — combined_frequency_hearback_readback_gap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate an adjacent-facility landline coordination call immediately after issuing a descent clearance on combined frequencies without verifying full readback.
- **WHEN:** Working combined radar/TRACON frequencies with multiple aircraft checked in and an adjacent-sector handoff coordination pending.
- **WHY:** Diverting attention to the landline masks a partial or wrong-aircraft readback on the combined frequency, allowing a different inbound aircraft to execute the lower altitude clearance (3,000 ft) and descend below the Minimum Vectoring Altitude (3,400 ft MVA).
- **PROOF:** NASA ASRS ACN 20033: PIT TRACON controller on combined frequencies cleared departing Aircraft Y to 3,000 ft, immediately picked up the landline to YNG Approach, and missed inbound Aircraft X taking the clearance and descending to 3,300 ft inside JST's 3,400 ft MVA. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-186` — fms_runway_change_takeoff_abort (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance thrust levers from FLEX to TOGA and continue a takeoff roll after a Master Caution "ding" at thrust application by assuming only a flex temperature dropped out.
- **WHEN:** During a takeoff roll initiated shortly after a late runway-change entry in the FMS/MCDU (such as switching from SFO 28L to 28R while holding short or lining up).
- **WHY:** An incomplete or unexecuted runway-change input in the FMS can wipe all takeoff V-speeds from the PFD upon thrust engagement and trigger the Master Caution; pushing to TOGA without diagnosing the alert leaves the crew accelerating past V1/V2 with blank V-speed bugs and invalid performance cues.
- **PROOF:** NASA ASRS ACN 35011 (A320 SFO Runway 28L to 28R): First Officer did not fully complete the FMS runway-change entry; setting MAN/FLEX triggered a Master Caution "ding" and purged PFD V-speeds, while the Captain assumed only flex dropped out, selected TOGA, and passed ~160 kt before V-speed loss was announced. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-188` — vfr_traffic_pattern_sequencing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the first landing traffic you sight ahead in a mixed left- and right-traffic pattern is the aircraft immediately preceding your sequence number.
- **WHEN:** When flying as #3 (or later) to land on a runway simultaneously fed by opposing left and right VFR traffic patterns where preceding aircraft may extend downwind for spacing.
- **WHY:** An aircraft cleared #2 in the opposite pattern that extends downwind creates a spatial gap behind #1, causing #3 to lock onto #1 visually, misidentify it as #2, and overtake the unseen #2 aircraft from above directly over the runway threshold.
- **PROOF:** NASA ASRS ACN 35013 (Cessna 172 critical ground conflict): #2 C172 in left traffic extended downwind behind a #1 Cherokee in right traffic; #3 Cessna apparently mistook the Cherokee for #2 and overtook the C172 from above 15-20 ft over the runway numbers until Tower ordered a go-around. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-189` — fms_nav_database_cycle_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT depart or accept a "descend via" STAR clearance without verifying the active FMS navigation database effective dates match the current cycle, even if the procedure name matches.
- **WHEN:** During preflight FMS setup and STAR/arrival transitions around navigation database cycle changeover dates when both current and next cycles reside in the FMS.
- **WHY:** An inadvertently selected future database cycle can preserve the exact STAR identifier while relocating key waypoints to completely different coordinates, silently steering the aircraft off the published arrival while preventing in-flight database reversion until landing.
- **PROOF:** NASA ASRS ACN 35014 (STAR lateral deviation): Crew cleared on [STAR 1] displayed the correct STAR name in the FMS yet tracked southeast off course because the next database cycle was active (which moved [waypoint ZZZ1] southeast for [STAR 2]), and the FMS barred switching databases back until on the ground. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-191` — atc_automated_handoff_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an accepted automated radar handoff in an aircraft's data block was taken by the intended downstream sector without verifying the receiving sector's identifier.
- **WHEN:** During high-workload enroute climb, descent, and crossing-traffic vectoring as an aircraft with an interim altitude approaches a complex multi-sector boundary.
- **WHY:** Automated handoff logic can initiate and complete a handoff to an adjacent unintended sector (e.g., WRN instead of DKK); under split attention, mistaking the accepted status for the expected sector leaves the aircraft crossing boundaries uncoordinated and causes an airspace incursion.
- **PROOF:** NASA ASRS ACN 35016 (ZOB Center airspace incursion): Managing crossing DTW/BUF climbs and descents, the controller saw an automated handoff accepted on Air Carrier X at interim FL270, presumed DKK Sector had taken it, and missed that it auto-handed off to WRN Sector, causing an airspace incursion. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-194` — visual_approach_obstacle_clearance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept an ATC direct-to-FAF vector and descent clearance for a visual approach without cross-checking Safety Alert obstacle pages along the off-airway direct track.
- **WHEN:** When vectored from off-course toward an instrument final approach fix (FAF) for a visual approach near high terrain or tall man-made towers.
- **WHY:** Clearing an aircraft direct to the FAF (e.g., MCDEN at 3,000 ft MSL) from an oblique sector routes it straight over obstacles (such as a 2,049 ft MSL tower SE of MCDEN); maintaining obstacle clearance forces an excessively high approach, while descending early after receiving visual clearance risks an EGPWS warning or obstacle conflict if the crew is task-saturated.
- **PROOF:** NASA ASRS ACN 35019: Air carrier crew vectored from the southeast for BHM Runway 6 visual approach was cleared direct MCDEN at 3,000 ft, routing directly over a 2,049 ft MSL tower; crew caught it via the Safety Alert Page and requested direct CEMPO instead. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-196` — visual_approach_clearance_phraseology (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT engage Heading mode and turn toward the final approach course after reporting the airfield in sight unless ATC explicitly issues an unambiguous visual approach clearance with join terms.
- **WHEN:** During an initial approach descent off a STAR when Approach Control queries airfield sight and the crew anticipates an imminent turn onto final.
- **WHY:** Ambiguous ATC phrasing following a field-in-sight report can cause both pilots to misinterpret a traffic or position call as a visual approach clearance even without an assigned join heading; turning autonomously to intercept final creates a lateral track and altitude deviation that conflicts with ATC's intended southerly intercept vector and 5,000 ft restriction.
- **PROOF:** NASA ASRS ACN 35021: On the EAGUL 6 Arrival into Sky Harbor passing DERVL (~5,300 ft), a B737 crew reported the field in sight, believed they were cleared for the Runway 26 visual, and turned in Heading mode to 230; ATC queried their heading, stated they were not cleared for the visual, and issued a southerly vector at 5,000 ft. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-197` — parallel_runway_hold_short_markings (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the first hold-short line encountered after crossing a parallel runway is the trailing clear-of-runway marking without verifying whether a shared mid-field pad has a relocated hold line.
- **WHEN:** When taxiing across one parallel runway into a closely spaced intermediate run-up pad toward a second parallel runway, especially in reduced visibility or at diagram hot spots.
- **WHY:** Airport surface markings can be repositioned—such as moving the second runway's hold-short line into the middle of the run-up pad—before the published airport diagram reflects the change; when hold-short lines sit at equal spacing on opposite sides in low visibility, exiting crews mistake the entry hold-short line for the second runway as the exit line of the runway just crossed, causing a runway incursion.
- **PROOF:** NASA ASRS ACN 35022: At SFF, a crew cleared to Runway 22R via D-B-A crossed Runway 22L intending to hold in the run-up pad, but crossed past the Runway 22R hold-short line that had been moved into the middle of the pad (unmarked on the chart) and had to make an immediate U-turn. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-202` — bleed_air_odor_diagnosis (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss a strong cockpit odor detected at takeoff powerup as external exhaust simply because it dissipates during climbout, nor rely on APU bleed as a permanent fix.
- **WHEN:** When an acrid or oil-like cabin or cockpit odor appears during high-thrust takeoff powerup, fades in climb, and the aircraft continues toward cruise and idle descent.
- **WHY:** Internal engine-oil bleed contamination can clear or thin out at sustained climb thrust and airflow and then resurface during low-thrust idle descent (e.g., below 23,000 ft) and spread into the passenger cabin; switching bleed source to the APU may suppress the smell for only a few minutes before contamination returns.
- **PROOF:** NASA ASRS ACN 35030: A B737 crew noted a strong cockpit odor during takeoff powerup that dissipated in climbout, continued flight, and experienced the odor returning during idle descent below 23,000 ft and entering the cabin; starting APU bleed below 17,000 ft helped only for a few minutes, and maintenance later serviced engine oil and washed the engines. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-204` — uncontrolled_airport_helicopter_conflicts (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a silent CTAF frequency and a clear hold-short visual scan as proof that the runway corridor is free of low-level crossing rotorcraft during takeoff roll.
- **WHEN:** When departing a non-towered airport where helicopters operate from ramps or pads across the active runway.
- **WHY:** Helicopters air-taxiing laterally across an airfield at ~50 ft AGL without transmitting on CTAF can remain unseen from the hold-short line and enter the runway centerline right as fixed-wing traffic reaches rotation speed, leaving minimal margin for a high-speed rejected takeoff.
- **PROOF:** NASA ASRS ACN 35032: After repeated CTAF calls and confirming a silent frequency and clear visual check at hold-short of Runway 1, a crew accelerated to rotation speed when a non-communicating R44 helicopter air-taxied across the runway at 50 ft AGL toward east parking, forcing an immediate rejected takeoff. ([source](https://huggingface.co/datasets/elihoole/asrs-aviation-reports))

### `AVIA-214` — published_approach_obstacle_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fly a published runway approach without independently verifying the target runway is in service and checking the approach corridor for guy-wired communications towers.
- **WHEN:** Executing a published landing approach into an unfamiliar regional airport surrounded by tall obstacles such as microwave communications towers.
- **WHY:** Relying on a published approach listing when the target runway is actually out of service puts the aircraft on a low-altitude trajectory where thin microwave-tower guy wires intersect the descent path, causing catastrophic impact loss.
- **PROOF:** Schalliol v. Fare, 206 F. Supp. 2d 689 (E.D. Pa. 2002): Airplane landing at an airport near Somerset, KY struck a guy wire on a microwave communications tower and crashed while flying an approach listed in published materials to a runway that was not in service. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AVIA-246` — engine_out_v2_climb_profile (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lower the nose to accelerate or reconfigure high-lift devices below engine-out acceleration altitude (800 feet AGL) while climbing at V2.
- **WHEN:** Climbing immediately after takeoff following an engine-loss or severe thrust-anomaly event at rotation.
- **WHY:** V2 (e.g., 153 knots) is the minimum engine-out safety climb speed; pitching down prematurely to accelerate or clean up flaps/slats below 800 feet AGL bleeds altitude and aerodynamic stall margin close to the ground.
- **PROOF:** Pilot Debrief (Hoover) on AA Flight 191: First Officer James Dillard pitched to hold the 153-knot V2 engine-out safety speed, intending to climb to at least 800 feet AGL before lowering the nose to accelerate and reconfigure. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-248` — heavy_maintenance_engine_pylon (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER remove an aircraft engine and wing pylon together as one unit with a forklift when the manufacturer manual requires detaching the engine first.
- **WHEN:** During a C-check or pylon bearing repair when disconnecting hundreds of engine-to-pylon lines tempts technicians to unbolt only three wing bolts.
- **WHY:** Supporting the combined engine-and-pylon weight on a forklift induces unapproved stresses into the wing flange assembly, creating a hidden crack that propagates over flight cycles until the pylon breaks off on takeoff.
- **PROOF:** Pilot Debrief breakdown of American Airlines Flight 191 (DC-10): mechanics used an unapproved forklift workaround during a C check two months prior to save ~200 man-hours, cracking the wing flange so the left engine and pylon tore off at takeoff. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-260` — propeller_windmill_restart (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pull the mixture back and slow down on a fixed-pitch piston single like a Cessna 150 Aerobat unless you intend to stop the propeller.
- **WHEN:** Troubleshooting an engine issue or practicing simulated engine-out procedures in flight on a Cessna 150 Aerobat or similar light piston aircraft.
- **WHY:** Pulling mixture while bleeding airspeed arrests windmilling completely; once the propeller stops rotating, airflow at normal glide speed cannot restart it and you must dive steeply—sacrificing critical altitude—just to get it spinning again.
- **PROOF:** HN Veteran mannykannot reporting supervised training experience on a Cessna 150 Aerobat in 'FAA investigating controversial crash video'. ([source](https://news.ycombinator.com/item?id=29729307))

### `AVIA-270` — blind_lubrication_purge_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER consider a blind grease-fitting lubrication complete merely because the grease gun clicked onto the nipple and you squeezed the handle.
- **WHEN:** When lubricating recessed tail or flight-control fittings through small access holes where you cannot directly see your hand or the joint.
- **WHY:** Feeling the gun click only tells you what your hand did, not whether new grease displaced old grease inside the bearing; dry spots let load-bearing threads wear down to 90% loss until catastrophic failure, so you must verify clean grease purging from every joint using a mirror and flashlight.
- **PROOF:** Shiftworth account of lead mechanic Bev sending the mechanic back up in sleet with a mirror and flashlight until clean grease visibly pushed out of every tail joint, contrasted with Alaska Flight 261. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-271` — critical_wear_measurement_tooling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on shop-fabricated measuring fixtures instead of the manufacturer's specified tooling for critical wear limits.
- **WHEN:** When measuring end-play or thread wear on flight-critical assemblies such as a horizontal stabilizer jackscrew nut during a heavy check.
- **WHY:** Non-OEM fixtures yield inconsistent readings across technicians and shifts (reading right on the 0.040-inch limit on one check and safely inside it on a repeat check), allowing fatally degraded hardware to be certified airworthy.
- **PROOF:** Shiftworth breakdown of the September 1997 Oakland heavy check on the Alaska Airlines MD-83 jackscrew nut (0.040-inch wear limit), where investigators found the hangar used a self-made fixture that did not match the OEM's. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-277` — fan_cowl_unattended_securing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave engine fan cowl doors resting slightly apart on small props instead of securing them fully open on stays or latching them closed.
- **WHEN:** When pausing mid-task on under-wing engine servicing (such as checking IDG oil) to go fetch missing tools or fluids from stores.
- **WHY:** Partially propped fan cowl doors look nearly closed from a distance while all four bottom latches hang unfastened; pre-flight walk-arounds miss the gap, and takeoff airflow rips both doors off, severing fuel lines and sparking an in-flight fire.
- **PROOF:** Overdue Work Order / AAIB investigation of the May 24, 2013 London Heathrow British Airways A319 (G-EUOE) emergency, where unlatched cowls tore off at takeoff and damaged a fuel pipe, causing an engine fire. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-279` — aircraft_registration_stand_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT begin or resume maintenance on an aircraft at a parking stand without physically verifying its tail registration against your work order.
- **WHEN:** When returning from a break or equipment run to service one of multiple similar airliners parked on adjacent ramp stands (e.g., A319 and A321 at Terminal 5).
- **WHY:** Familiarity with previously serviced aircraft and overnight fatigue cause crews to stop at the wrong stand, leading them to verify and close up an already-serviced jet while certifying paperwork for the jet still sitting unlatched.
- **PROOF:** Overdue Work Order / AAIB investigation of Heathrow May 2013: two technicians drove past A319 Oscar Echo at stand 513, stopped at A321 X-ray India at stand 517 they had worked earlier, and latched the wrong jet. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-283` — crew_room_logbook_signoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign off completed maintenance task cards in the crew room without confirming the physical technical log on the correct aircraft.
- **WHEN:** When closing out line maintenance or fluid-servicing paperwork after leaving the ramp and returning to the maintenance office.
- **WHY:** Completing paperwork remotely in the crew room severs the physical check between tail registration, unused consumables, and the tech log—allowing mechanics to legally release an unlatched aircraft while thinking they finished it on the ramp.
- **PROOF:** Overdue Work Order / AAIB Heathrow A319 case: A321 X-ray India's tech log had already gone to the office, so the crew returned unused oil and signed off Oscar Echo's weekly check back in the crew room. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-291` — turbine_borescope_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear a turbine engine on external checks alone without borescoping internal rotor blades for missing material, hot-spot burn-through, and radial or axial cracks.
- **WHEN:** Performing scheduled or unscheduled internal gas-path inspections on commercial turbofan engines in the hangar.
- **WHY:** Thermal hot-spot wear, chipped blade material, and radial or axial fatigue cracks develop deep inside the rotor stages invisible from outside, and any missed blade crack can cause catastrophic in-flight failure.
- **PROOF:** Mayday: Science of Disaster hangar walkthrough with Southwest Airlines maintenance inspectors using flexible borescope cameras on jet engine rotor blades. ([source](https://www.youtube.com/watch?v=9kxxd3bDS7c))

### `AVIA-293` — aircraft_fastener_parts_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pick replacement airframe fasteners by matching the old bolts removed from the aircraft instead of verifying the official parts catalog.
- **WHEN:** Sourcing replacement bolts after removing damaged hardware during an unscheduled or overnight structural installation.
- **WHY:** Previously installed hardware may already be out of spec (the old 7D windshield bolts were 0.1 inch short yet held for four years), so matching the removed sample propagates prior errors or leads to substituting an even weaker fastener when stock runs low.
- **PROOF:** Small Mistakes, Big Disasters ("84 Wrong Bolts Sucked a Pilot Out of His Plane") postmortem of British Airways Flight 5390 (BAC One-Eleven), where the maintenance manager matched removed 7D bolts that were already 0.1 inch too short. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-323` — engine_pooling_records_orphaning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance or lease an aircraft without real-time serial-number tracking of pooled engines and custody of birth-to-death maintenance records
- **WHEN:** Lessor or secured lender recovering an aircraft from an airline running fleet-wide engine pooling or entering financial distress
- **WHY:** Distressed carriers swap high-time-remaining engines onto other airframes and leave depleted green-time engines on leased hulls, or withhold original signed maintenance work cards; without complete birth-to-death traceability, aviation authorities refuse airworthiness clearance and remarketing value collapses.
- **PROOF:** Chapman & Cutler Aircraft Finance & Bankruptcy Guide (Apr 2020, pp. 12, 31): warns creditors to "determine the location of the collateral engines, as they are often affixed to other aircraft" and notes failure to recover inspection reports and maintenance records under § 1110 impairs re-leasing or resale. ([source](https://www.chapman.com/media/publication/1011_Chapman_Bankruptcy_and_Aircraft_Finance_0420.pdf))

### `AVIA-337` — flight_control_law_reversion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cycle Flight Augmentation Computer (FAC) circuit breakers in flight to clear recurrent rudder-travel-limiter warnings while relying on Normal Law envelope protections.
- **WHEN:** Troubleshooting repeated non-critical RTLU or flight-augmentation faults during cruise in fly-by-wire transport aircraft.
- **WHY:** Cutting power to the FACs via circuit breakers disengages autopilot and autothrust and forces immediate degradation from Normal Law to Alternate Law, stripping bank-angle and high-AoA protections while potentially injecting an uncommanded rudder offset and roll upset.
- **PROOF:** KNKT Final Report on Indonesia AirAsia Flight 8501 (A320-216 PK-AXC, Dec 28, 2014): crew pulled/reset the FAC circuit breaker on the 4th cracked-solder RTLU fault, disconnecting autopilot/autothrust and forcing Alternate Law with a sudden rudder deflection and fatal stall. ([source](https://kemenhub.go.id/post/read/knkt-sampaikan-hasil-investigasi-kecelakaan-air-asia-qz8501))

### `AVIA-341` — cabin_pressurization_hypoxia (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delay donning quick-donning oxygen masks to diagnose electrical or equipment cooling alerts when an intermittent horn sounds in climb
- **WHEN:** When any cabin-altitude-compatible warning horn or unexplained pressurization or cooling anomaly triggers during climb above 10,000 feet
- **WHY:** Insidious hypobaric hypoxia degrades executive judgment and symptom recognition before causing overt distress, locking crews into fixated troubleshooting of overhead cooling panels until they lose the motor and cognitive capacity to put on masks.
- **PROOF:** AAIASB & ATSB synthesis on Helios 522: after the warning horn sounded at 12,040 ft, neither pilot donned oxygen masks while troubleshooting cooling panels, leading to gradual hypoxic incapacitation while autopilot leveled at FL340 until fuel exhaustion. ([source](https://www.atsb.gov.au/investigations/ao-2018-054))

### `AVIA-344` — microburst_windshear_gpws (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT retract flaps or landing gear while actively traversing a microburst windshear escape maneuver
- **WHEN:** When executing a maximum-thrust, pitch-to-alpha-margin windshear recovery close to terrain before positive climb is established
- **WHY:** Retracting flaps mid-escape instantaneously reduces wing camber and low-speed lift coefficient while flying right at the stall/alpha margin, and cycling gear doors transiently adds drag and trim changes that can eliminate remaining terrain clearance.
- **PROOF:** FAA Windshear Escape Maneuver doctrine established post-Delta Air Lines Flight 191 (Aug 2, 1985): mandates preserving existing flap and landing gear configuration until clear of the microburst because premature retraction causes catastrophic lift loss. ([source](https://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR86-05.pdf))

### `AVIA-349` — autoflight_mode_confusion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT react to airspeed-unreliable pitch/altitude anomalies at cruise altitude by pulling back to climb without verifying pitch attitude and thrust setting
- **WHEN:** When encountering sudden autopilot disconnection, turbulence, or unreliable airspeed indications near high-altitude cruise ceiling (FL350+)
- **WHY:** At high altitude, the "coffin corner" margin between aerodynamic stall and Mach buffet is razor-thin; nose-up aft stick inputs bleed energy past critical angle of attack, locking the wing into a deep stall where stall buffet and warning behavior confuse pilots lacking verified pitch/thrust references.
- **PROOF:** BEA Air France Flight 447 analysis (A330, FL350, 2009): after autopilot dropped offline in turbulence at 35,000 ft, the pilot flying pulled back into a steep climb inside the narrow coffin-corner envelope, entering a continuous aerodynamic stall that went undiagnosed. ([source](https://aviationrisklab.com/af-447/))

### `AVIA-350` — spatial_disorientation_imc (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust vestibular pitch sensations during high-thrust takeoffs, go-arounds, or rapid accelerations into dark night or IMC without external horizon cues
- **WHEN:** When accelerating rapidly into IMC or over unlit terrain/dark water without a visible natural horizon
- **WHY:** Inner-ear otolith organs sense the resultant vector of gravity plus forward linear acceleration as backward tilt, creating a compelling false perception of excessive nose-up pitch that drives pilots to push forward directly into terrain or water.
- **PROOF:** Aerospace vestibular human-factors evidence (somatogravic illusion): otolith organs cannot distinguish linear acceleration from gravitational head/body tilt, causing rapid forward acceleration during night-water takeoffs or IMC climbs to feel like steep pitch-up and induce fatal nose-down pushes. ([source](https://www.psychologytoday.com/us/blog/extreme-fear/201112/what-passengers-experienced-during-af447s-final-moments))

### `AVIA-355` — parts_matching_error_propagation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select replacement fasteners or structural hardware by visually matching them against the old parts just removed from the airframe.
- **WHEN:** When replacing safety-critical pressurized or load-bearing components in a parts store or hangar.
- **WHY:** The removed hardware may itself be the product of an earlier undocumented installation error that survived only by narrow safety margins; matching by eye against a flawed baseline copies and compounds the defect until cabin pressurization or flight loads exceed structural yield.
- **PROOF:** AAIB Report 1/92 on British Airways Flight 5390 (BAC One-Eleven G-BJRT, June 10, 1990): a shift manager visually matched replacement windscreen bolts against removed bolts that were already too short (A211-7D), fitting 84 A211-8C bolts 0.026 inches (0.66 mm) too thin (#8-32 vs #10-32) and 6 too short, which pulled through countersunk holes in climb. ([source](https://assets.publishing.service.gov.uk/media/5422faa7e5274a131400078d/1-1992_G-BJRT.pdf))

### `AVIA-357` — visual_inspection_perceptual_limits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on human visual walkaround or overnight hangar eye inspections to detect multiple-site fatigue cracks inside bonded lap joints.
- **WHEN:** When inspecting aging pressurized metallic airframes where epoxy cold-bonding and paint conceal sub-surface corrosion and rivet-hole cracks.
- **WHY:** Microscopic cracks around rivet holes propagate beneath overlapping skins, paint, and sealant where the human eye cannot see them—especially for mechanics working overnight in cramped postures and dim lighting—rendering manual visual checks physically incapable of catching failure until skin rupture.
- **PROOF:** NTSB/AAR-89/03 (Aloha 243, 1988): external visual checks failed to detect hidden corrosion-induced epoxy disbonding and multiple-site fatigue cracking at lap joint stringer S-10L; the report drove mandatory Non-Destructive Testing (eddy current and ultrasonic) under the FAA Aging Aircraft Project. ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `AVIA-363` — autoflight_mode_logic (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT turn off only one pilot's Flight Director switch after autopilot disconnect during a visual approach while leaving the other Flight Director active.
- **WHEN:** Transitioning from coupled automation to a visual approach in HOLD mode when informal crew practice cycles one Flight Director off without clearing both simultaneously.
- **WHY:** In Boeing 777 AFCS architecture, A/T HOLD mode persists after autopilot disconnect unless both left and right F/D switches are simultaneously OFF; leaving the monitoring pilot's F/D ON traps the autothrottle in HOLD instead of reverting to SPD mode.
- **PROOF:** NTSB/AAR-14/01 (Asiana Airlines Flight 214, 2013): Section 1.6.3.4 and Board conclusions established that the PF and PM F/D switches were never simultaneously OFF, preventing automatic A/T reversion from HOLD to SPD to hold the 137-kt target approach speed. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1401.pdf))

### `AVIA-365` — fly_by_wire_envelope_protection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold sustained aft sidestick pressure during an Alternate Law upset, even intermittently, after pitot icing strips high-AoA protections.
- **WHEN:** Flying an Airbus fly-by-wire aircraft after Normal Law degrades to Alternate Law upon triple pitot blockage and high-altitude turbulence induces pitch oscillations.
- **WHY:** Without Normal Law alpha-floor and high-AoA protections, the Trimmable Horizontal Stabilizer auto-trim still follows aft sidestick inputs to its full nose-up stop, trimming the airframe into a locked deep stall that overwhelms brief nose-down corrections.
- **PROOF:** BEA AF447 Investigation Update (May 27, 2011): sustained nose-up sidestick inputs drove the A330 THS from 3° to 13° nose-up in ~1 minute, locking AoA above 35° (reaching >40°) at -10,912 fpm vertical speed until ocean impact. ([source](https://bea.aero/fileadmin/documents/enquetes/vol.af.447/point.enquete.af447.27mai2011.en.pdf))

### `AVIA-368` — sensor_voting_and_autothrottle (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT advance thrust levers manually during a stick-shaker stall recovery before explicitly disconnecting the autothrottle or pressing TO/GA.
- **WHEN:** Recovering from an unexpected low-altitude approach stall while the autothrottle remains engaged in RETARD FLARE due to a faulty radio altimeter reading below 27 feet.
- **WHY:** Unless A/T disconnect or TO/GA is pressed, an autothrottle latched in RETARD FLARE servo-drives the thrust levers straight back to flight idle the instant pilot hand force relaxes or transfers during a control handover.
- **PROOF:** Dutch Safety Board Report M2009LV0225_01 (Turkish Airlines Flight 1951, 2010): at 460 ft stick shaker onset, the FO pushed throttles forward, but when the Captain interrupted to take over without disconnecting A/T, the autothrottle immediately pulled thrust back to idle, costing 9 seconds before recovery power at ~350 ft. ([source](https://catsr.vse.gmu.edu/SYST460/TA1951_AccidentReport.pdf))

### `AVIA-369` — stall_protection_and_icing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pull aft against an active stick pusher or set an icing REF SPEEDS switch to INCR without matching airspeed bugs up by 15 to 25 knots.
- **WHEN:** Flying an approach in icing conditions with REF SPEEDS set to INCR (advancing stick-shaker activation from 12° to 7.6° AoA) while ACARS landing speeds remain at clean values.
- **WHY:** Setting REF SPEEDS to INCR lowers the stick-shaker AoA threshold without alerting on unadjusted airspeed bugs, triggering a sudden shaker that startles fatigued pilots into pulling aft with >80 lb breakout force to overpower the stick pusher into a deep stall.
- **PROOF:** NTSB/AAR-10/01 (Colgan Air Flight 3407, 2010): crew omitted 'icing' in AeroData (receiving 118 kt Vref instead of 138 kt) while REF SPEEDS=INCR triggered shaker at 7.6° AoA; Captain pulled aft overriding the 80-lb breakout / 66-lb sustained stick pusher three times up to 22° AoA. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar1001.pdf))

### `AVIA-376` — nondestructive_testing_ndt (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on manual fluorescent penetrant inspection (FPI) without ergonomic bore fixtures and eddy-current backup on critical rotor bores
- **WHEN:** When an overhaul shop inspects vertical inner-diameter turbine or fan disk bores by manual handheld UV lamp FPI under production time pressure
- **WHY:** Over-aggressive rinsing, poor bore viewing angles, lighting glare, and inspector fatigue cause technicians to miss glowing capillary indications even when penetrant successfully enters half-inch surface cracks.
- **PROOF:** NTSB AAR-90/06 (UA232, 1989, 111 fatalities): disk MPO 00385 passed six FPI checks (last at UAL San Francisco in Feb 1988, 760 cycles before the July 19, 1989 crash), yet SIMS and GC/MS detected ZL-30A FPI fluid (Santicizer 2024) 0.56 × 0.180 in deep on the fracture surface, proving a ~0.5-in detectable crack was missed. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/aar-90-06.pdf))

### `AVIA-388` — envelope_expansion_discipline (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT repeat aggressive V2-reduction takeoff attempts after unexplained uncommanded roll events without first isolating whether the wing reached ground-effect stall
- **WHEN:** When flight-test crews encounter uncommanded lateral rolls during minimum-speed rotation tests under certification schedule pressure
- **WHY:** Explaining away prior liftoff roll events leaves the flawed ground-effect stall model intact; increasingly aggressive rotation rates to achieve artificially low V2 speeds drive the wing deeper past its true ground-effect stall boundary.
- **PROOF:** NTSB DCA11MA076 (2012) and Oct 10, 2012 AOPA Board coverage: Gulfstream experienced uncommanded liftoff rolls on two prior G650 test flights, misattributed them to non-stall causes, and pushed lower V2 targets under certification schedule pressure before the fatal April 2, 2011 crash. ([source](https://www.aopa.org/news-and-media/all-news/2012/october/10/ntsb-faults-gulfstream-for-g650-test-crash))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `AVIA-331` — pilot_induced_oscillation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER validate fly-by-wire closed-loop handling qualities solely with linear frequency-domain phase margins without computing Open-Loop Onset Point (OLOP) lag under actuator rate saturation.
- **WHEN:** Tuning high-gain pitch/roll flight control laws and sizing control-surface actuator rate limits for fly-by-wire aircraft.
- **WHY:** When pilot or outer-loop commands exceed the actuator rate limit, the surface triangle-waves behind the command, injecting severe nonlinear phase lag and effective gain attenuation; pilots instinctively increase stick gain to compensate for sluggish response, crossing -180 deg phase into divergent Category II Pilot-Induced Oscillation.
- **PROOF:** ICAS/Saab Gripen and YF-22 rate-limiter phase-compensation studies (Rundqwist; Feb 1989 JAS-39 Gripen and Apr 1992 YF-22 crashes) showing hydraulic/actuator rate saturation caused violent Category II PIOs until phase-compensated rate limiters were added. ([source](https://www.icas.org/icas_archive/icas2024/data/papers/icas2024_0805_paper.pdf))

### `AVIA-372` — fatigue_testing_and_fracture_mechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER qualify pressurized cutout fatigue life using a partial fuselage barrel bolted to a rigid steel reaction wall
- **WHEN:** When a structural test engineer proposes cutting costs by testing a truncated pressurized fuselage panel anchored to a rigid fixture wall
- **WHY:** Rigid end-wall clamping suppresses hoop expansion, longitudinal bending, and membrane redistribution around ADF and cabin window cutouts, systematically under-predicting peak corner strains by an order of magnitude relative to a free-flying fuselage.
- **PROOF:** de Havilland Comet 1 pre-service fuselage fatigue test (1950–1952) fixed a partial cylindrical section to a rigid steel wall and predicted >10,000 cycles (18,000 to first crack), whereas unrestrained service hulls G-ALYP and G-ALYY suffered explosive mid-air breakup at 1,290 and 900 cycles in 1954 (JST Failure Knowledge Database). ([source](https://www.shippai.org/fkd/en/cfen/CB1071012.html))

### `AVIA-389` — rotorcraft_aeromechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit biomechanical notch or low-pass filtering on fly-by-wire helicopter collective and cyclic axes when off-nominal rotor RPM modes exist
- **WHEN:** When testing fly-by-wire rotorcraft near Vne redline airspeed with simulated one-engine-inoperative low rotor RPM (91–92% NR)
- **WHY:** High forward speed at slow rotor RPM excites a 6 Hz airframe-bending "scissors mode" (±3 g at the seat) that oscillates the pilot's arm into feeding matching 6 Hz collective commands while AHRS sensors mistake structural flex for attitude motion and amplify it until tail-boom strike.
- **PROOF:** NTSB investigation of Bell 525 Relentless prototype crash (July 6, 2016, Arlington, TX, 2 test pilots killed): at 213 mph redline and 91–92% rotor RPM, a 6 Hz scissors-mode vibration hit ±3 g (~40x normal), coupling via pilot arm and AHRS into collective until main rotor severed the tail boom at 21 s. ([source](https://www.aerospacetestinginternational.com/news/structural-testing/the-debrief-how-a-6hz-rotor-vibration-destroyed-the-bell-525-relentless.html))

### `AVIA-361` — automation_startle_stall_feedback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design stall-warning logic that silences below ultra-low airspeed thresholds or rely on high automation without preserving raw manual attitude-recovery skill.
- **WHEN:** When Pitot-tube icing or sensor disagreement disconnects autopilot at high altitude and triggers cockpit startle.
- **WHY:** Startled pilots with eroded manual flying proficiency instinctively pull nose-up into a deep stall; if angle-of-attack sensor limits silence the stall warning at extreme low speed and re-trigger it when pitching down to recover, the perverse negative feedback tricks the crew into pulling back up.
- **PROOF:** BEA/Human Factors analysis of Air France Flight 447 (Airbus A330, June 1, 2009, Atlantic Ocean; 228 fatalities): ice crystals blocked Pitot tubes, autopilot disconnected, and the Junior First Officer held continuous nose-up inputs while ambiguous stall warnings cycled on and off as angle-of-attack thresholds fluctuated. ([source](https://humanfactors101.com/incidents/air-france-flight-447/))

### `AVIA-395` — engine_display_diagnostics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on low-salience or historically mistrust-prone engine vibration monitors to override pilots' legacy mental models of cabin bleed-air routing during twin-engine emergencies.
- **WHEN:** When crews experience severe vibration and cabin smoke shortly after takeoff on a newly upgraded aircraft variant with redesigned engine instrumentation.
- **WHY:** Prior false-alarm unreliability destroys operator trust in the vibration indicator, causing pilots to ignore accurate peak readings; coupled with coincidentally reduced smoke and vibration when autothrottle is disconnected, legacy air-conditioning mental models lead crews to shut down the intact engine.
- **PROOF:** AAIB / University of Glasgow Human Factors Analysis of the Kegworth Accident (January 8, 1989, British Midland Boeing 737-400 G-OBME, 47 killed, 74 injured): after a port fan blade detached, the crew ignored their airborne vibration monitors (perceived as "notoriously unreliable"), mistakenly shut down the healthy right engine due to cabin smoke assumptions, and crashed on the M1 embankment when the damaged left engine failed on approach. ([source](https://www.dcs.gla.ac.uk/~johnson/SYS_SCS_2013/Tutorials/4.%20Day%20Four%20Exercise%20Human%20Factors%20of%20the%20Kegworth%20Accident.pdf))

### `AVIA-280` — state_mismatch_sanity_check (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rationalize away an unexpected aircraft condition—like doors you left open now appearing fastened—before checking the tail registration.
- **WHEN:** When returning from the parts room or tool crib and finding that the panel, latch, or fluid reading you left open is suddenly secured or normal.
- **WHY:** Inventing explanations ('someone else must have closed it') conceals the immediate clue that you are standing beside the wrong aircraft, causing you to skip re-opening/servicing the actual aircraft assigned to your work order.
- **PROOF:** Overdue Work Order analysis of Heathrow May 2013: upon reaching A321 X-ray India and finding the fan cowls closed and oil normal, technicians tried to explain it away instead of matching the tail number to the work order. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-307` — helicopter_confined_area_approach (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT execute steep downwind/tailwind approaches or vertical out-of-ground-effect descents when operating hot, high, or heavy with minimal power margin.
- **WHEN:** Approaching confined landing areas surrounded by obstacles or hovering out of ground effect without confirmed upwind alignment and power reserve.
- **WHY:** A tailwind erodes translational airspeed relative to the airmass while steep or vertical descents under high power push the rotor into its own recirculating downwash, and limited power reserves eliminate the margin needed to escape an incipient Vortex Ring State.
- **PROOF:** Fly High with Caro The Pilot on Vortex Ring State risk factors (tailwind approaches, high-angled approaches, OGE vertical descents, and hot/high/heavy low power margin). ([source](https://www.youtube.com/watch?v=LrNf2ZzjfHo))

### `AVIA-318` — fuel_hedge_margin_call_squeeze (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT hedge forward jet-fuel exposure using linear swaps or zero-cost collars without credit lines sized for full mark-to-market collateral calls
- **WHEN:** Airline locking in >12 months of fuel via fixed-price swaps or short-put collars prior to a sharp macro oil crash
- **WHY:** When oil crashes—typically alongside a macro downturn that depresses passenger yields—fixed-price swaps and sold put floors swing deeply underwater; counterparty banks demand immediate cash variation margin on fuel not yet burned, draining unrestricted cash faster than cheaper spot fuel refills can offset.
- **PROOF:** Cathay Pacific 2016 Annual Report (cited in MiGFlug): booked HK$8,456M in fuel hedging losses in 2016 on top of HK$8,474M in 2015 after oil collapsed; Southwest Airlines discontinued its multi-decade hedging program in Q2 2025 (2025 10-K quoted in MiGFlug), leaving zero derivatives outstanding as of June 30, 2025. ([source](https://migflug.com/afterburner/airline-fuel-hedging-explained-swaps-options-crack-spread-ryanair-southwest/))

### `AVIA-390` — tiltrotor_stability_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on unvalidated wind-tunnel or simulator aerodynamic databases to tune cross-axis roll-to-yaw control laws after modifying tail-fin geometry
- **WHEN:** When flight-testing high-speed dives on a tiltrotor after streamlining the rear fuselage or reducing vertical stabilizer area
- **WHY:** Lateral-stick-to-differential-collective mixing and torque-balancing limiters calibrated on stale SIMRX/wind-tunnel aero data can oppose turn coordination in high-sideslip divergence, causing standard pilot roll-tracking inputs to amplify yaw until proprotors strike the wings.
- **PROOF:** Italy ANSV final report (May 2017) on Leonardo AW609 prototype 2 crash (Oct 30, 2015, Tronzano Vercellese, 2 pilots killed): in a 293–306 kt dive with a newly tapered tail and reduced fin, sideslip reached 10.5 deg (vs. 4 deg limit) as roll-tracking and FCS differential-collective coupling drove proprotor-wing strikes. ([source](https://verticalmag.com/news/aw609-crash-final-report-points-oscillations-flight-control-laws/))

### `AVIA-304` — helicopter_landing_site_selection (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT set down routinely on slopes, bumpy ground, or hard slick non-absorbent surfaces in strong gusty winds without treating the touchdown as a high-risk ground resonance event.
- **WHEN:** Landing an articulated-rotor helicopter on sloped, uneven, slick, or rigid ground during strong and gusty wind conditions.
- **WHY:** Hard, slick, or sloped surfaces fail to absorb airframe vibrations and cause uneven gear contact on touchdown, reflecting rotor-induced oscillations back up through the landing gear in phase with blade lead-lag motion and triggering rapid destructive rocking.
- **PROOF:** Fly High with Caro The Pilot warning on slopes, hard slick non-absorbent terrains, bumpy ground, and strong gusty winds triggering ground resonance. ([source](https://www.youtube.com/watch?v=CyM2RplP6CU))

### `AVIA-312` — helicopter_confined_area_takeoff (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT pull collective rapidly during liftoff without testing gently with subtle cyclic and pedal inputs to feel whether both skids are rising cleanly and evenly.
- **WHEN:** Initiating liftoff from snow, wet or icy concrete, soft mud or swamp, rocks, or timber where one skid may freeze, sink, or wedge beneath an obstacle.
- **WHY:** Rapid collective application turns a caught skid into an instant fulcrum with high upward thrust, accelerating roll rate past the critical angle before the pilot can react, whereas a slow collective lift with light cyclic/pedal feel reveals binding early enough to lower collective safely.
- **PROOF:** Pilot Yellow demonstration and prevention briefing with Simon on slow collective lift, pedal/cyclic feel test, and skid-snag surfaces (snow, freezing wet concrete, mud, logs, rocks). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))

### `AVIA-386` — propulsion_energy_margins (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT conduct low-altitude, high-drag passes with high-bypass turbofans at flight idle expecting instantaneous go-around climb response
- **WHEN:** When operating transport aircraft in landing flap/gear configuration near the ground with thrust levers at or near flight idle
- **WHY:** High-bypass turbofans require 2 to 3 seconds of physical spool-up acceleration from idle to full go-around thrust regardless of fly-by-wire automation; during that thrust-lag window in ground effect, climb rate stays flat while obstacles close.
- **PROOF:** Air France Flight 296 (June 26, 1988, Mulhouse-Habsheim): CFM56 engines operating at flight idle in Configuration 3 required ~2–3 seconds to spool up to go-around thrust after throttle advance at ~30 ft AGL, yielding a shallow initial climb trajectory into the forest. ([source](https://aviationrisklab.com/af-296/))

### `AVIA-227` — abnormal_procedures_situational_awareness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose sudden takeoff yaw, thrust loss, and blanked instruments as a routine engine failure just because no fire is visible.
- **WHEN:** During initial climbout on an airliner whose wing-mounted engines cannot be seen directly from the flight deck.
- **WHY:** Because pilots cannot visually inspect underwing nacelles, physical pylon separation presents like an ordinary engine flameout while secretly severing flight-control hydraulics, slat actuators, and stall warning wires.
- **PROOF:** Pilot Debrief (Hoover) on American Airlines Flight 191, noting the crew could not see the missing No. 1 engine from the cockpit and likely treated the yaw, lost thrust, and blanked captain's displays as a standard engine failure while left-wing hydraulics bled out. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-239` — airline_dispatch_eta_coordination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restrict accurate company-internal arrival ETAs to passenger-handling ground staff when flying into non-towered airports with active runway maintenance.
- **WHEN:** Operating predictable short-haul sectors (such as 25-minute scheduled hops) into uncontrolled airports undergoing snow clearing.
- **WHY:** Airline ops often know arrival times within 1 minute based on routine flight times, whereas external ATC may transmit estimates off by 10 minutes; keeping the accurate ETA siloed inside passenger handling deprives runway vehicle controllers of critical conflict timing.
- **PROOF:** Mentour Pilot on PWA Flight 314: PWA Calgary ground staff passed Cranbrook counterparts an ETA accurate within 1 minute for passenger handling, while Cranbrook Air Radio only received Calgary ATC's 10-minute-late 13:05 estimate. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-241` — winter_runway_clearing_procedures (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce a narrow 5-minute snowplow recall buffer from an unstandardized advisory manual without verifying upstream ATC ETA error bounds.
- **WHEN:** Setting ground-vehicle exit margins during continuous snowfall at airports governed by advisory stations rather than regulated ATC towers.
- **WHY:** Tight 5-minute recall windows intended to minimize snow accumulation between plow exit and touchdown collapse whenever upstream ATC calculates ETAs with informal methods that routinely drift by 10 minutes or more.
- **PROOF:** Mentour Pilot on Cranbrook Air Radio procedures (1978): an advisory manual outside official Canadian aviation rules called for snowplow recall 5 minutes before ETA, proving incompatible with ad-hoc Calgary ATC ETA methods. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-242` — non_towered_ils_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an airport with a 6,000-foot runway, full approach lighting, and an ILS has a regulated control tower or positive runway separation.
- **WHEN:** Planning or flying scheduled jet instrument approaches into regional mountain airports during low-visibility winter weather.
- **WHY:** Full ILS and lighting amenities create the impression of a towered airport, masking the reality that an advisory air radio station lacks ATC authority and may manage ground vehicles under informal, non-regulatory manuals.
- **PROOF:** Mentour Pilot on Cranbrook Airport (PWA Flight 314): despite a 6,000-ft runway, ILS, and full lighting in 3/4-mile snowfall visibility, Cranbrook had only an advisory air radio station with no tower authority. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-243` — jet_landing_deceleration_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat jet thrust reversers as the primary stopping mechanism rather than a braking-assistance and brake-cooling aid.
- **WHEN:** Evaluating landing braking performance, turnaround brake temperatures, and abnormal rollout decisions on transport-category jets.
- **WHY:** Wheel brakes deliver the vast majority of aircraft deceleration; over-attributing stopping power to reversers or mismanaging reverser deployment versus wheel-brake stopping distance skews landing and rejected-landing risk decisions.
- **PROOF:** Mentour Pilot debrief on 737-200 bucket reversers in PWA Flight 314: explaining that regular wheel brakes supply most real deceleration while reversers assist on slippery runways and cut brake heat for quick turnarounds. ([source](https://www.youtube.com/watch?v=h9D8iVRJn74))

### `AVIA-250` — accident_investigation_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publicly identify a sheared fastener found in runway crash debris as the initiating failure before lab metallurgy tests confirm it.
- **WHEN:** During the first 24-72 hours of an on-scene crash investigation when a prominent broken bolt is recovered thousands of feet downrange.
- **WHY:** Violent ground impact shears bolts that remained intact in flight; speculating in early media briefings misattributes the failure mode and delays identifying the true fatigue crack in the wing structure.
- **PROOF:** Pilot Debrief on the American Airlines Flight 191 investigation: two days post-crash, the NTSB vice chairman held up a sheared titanium pylon bolt at a press conference as a possible initiator before Washington DC lab analysis proved it snapped on ground impact. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-253` — takeoff_emergency_mental_models (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat standard V2 engine-out pitch training as sufficient guarantee of lift margin when thrust loss coincides with total captain-display blackout.
- **WHEN:** At takeoff rotation on aircraft where wing-mounted engines are invisible from the cockpit and a sudden yaw accompanies instrument loss.
- **WHY:** Because pilots cannot visually confirm whether an engine simply flamed out or physically tore away, severed wing hydraulics and wiring can raise clean-wing stall speed above V2 while disabling stall cues.
- **PROOF:** Pilot Debrief on American Airlines Flight 191: pilots could not see the missing #1 engine from the cockpit and pitched to 153 kt V2 as trained for engine failure while severed hydraulics caused an unwarned 159 kt stall. ([source](https://www.youtube.com/watch?v=vKY4bPcIMko))

### `AVIA-267` — pilot_currency_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take on heavy flight-training debt (such as $100,000 for a 737 license) without factoring in monthly type-currency flight hours and aircraft rental costs.
- **WHEN:** Planning commercial airline career financing and type-rating progression while trying to keep a jet license current.
- **WHY:** Because pilots must log minimum monthly hours in the specific aircraft type to keep their license valid—and renting a 737 out-of-pocket is prohibitively expensive—indebted pilots get trapped into accepting $0/hour or sub-living-wage jobs just to retain currency.
- **PROOF:** HN Veteran Someone detailing the 737 currency-hour and $100,000 training-debt trap in 'The Colgan Air disaster was a milestone in aviation safety'. ([source](https://news.ycombinator.com/item?id=19144957))

### `AVIA-273` — work_order_follow_through (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that writing a replacement order on a paper work card and moving on guarantees the part will actually be replaced.
- **WHEN:** When ordering replacement of an expensive or long-lead flight-critical component that sits right at the wear limit during a multi-shift heavy check.
- **WHY:** Subsequent shifts facing parts shortages or impending return-to-service deadlines can legally re-measure the part, cancel the order on paper, and release the aircraft without ever notifying the mechanic who flagged it.
- **PROOF:** Shiftworth analysis of Oakland lead mechanic John Liotine, who wrote up the Alaska MD-83 jackscrew nut replacement with an inspector's co-signature yet trusted the paperwork to carry it through and never learned it was overridden. ([source](https://www.youtube.com/watch?v=-LHX81YYqlQ))

### `AVIA-317` — acquirer_reserve_formula_feedback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore discretionary Material Adverse Change or chargeback-ratio multipliers inside airline merchant-acquiring reserve formulas
- **WHEN:** Low-margin passenger carrier reliant on forward ticket cash floats during credit tightening or rising fuel costs
- **WHY:** Acquirer reserve formulas combine unearned-ticket duration with discretionary credit and chargeback triggers; when an airline posts quarterly losses or distress rumors trigger customer cancellations, rising chargebacks mechanically feed the reserve formula and demand tens of millions in cash collateral within days just as capital markets close.
- **PROOF:** Green Sheet (Apr 15, 2008) quoting Frontier VP Finance Edward M. Christie III: on Apr 8, 2008, First Data gave 3 days' notice (effective Apr 11) to jump required collateral from $54.5M to $130.0M and retain 50% of bankcard proceeds (scaling to 100% in May 2008) on top of a prior 45% uncompleted-travel holdback after Frontier posted a Q4 2007 net loss of $32.51M. ([source](https://greensheet.com/breakingnews&article_id=95))

### `AVIA-319` — jet_fuel_crack_spread_basis_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Brent or WTI crude derivatives as a complete hedge for physical kerosene jet-fuel price spikes
- **WHEN:** Carrier hedging jet-fuel cost exposure in liquid crude futures rather than illiquid regional jet-fuel swaps
- **WHY:** Refining capacity bottlenecks decouple the jet-fuel-to-crude refining margin (the crack spread) from underlying crude benchmarks; an airline hedged solely on Brent suffers surging kerosene pump prices while its crude hedge pays nothing—or loses money if crude stays flat while refining spreads spike.
- **PROOF:** MiGFlug citing IATA Dec 2026 Fuel Fact Sheet: global conventional jet fuel rose 98% Jan–Nov 2026 (adding ~$120B to airline fuel bills) while the jet-fuel crack spread surged above $90/barrel due to refinery shortages, leaving crude-only hedgers exposed; Delta bought the Trainer refinery in 2012 specifically to hedge the physical crack spread. ([source](https://migflug.com/afterburner/airline-fuel-hedging-explained-swaps-options-crack-spread-ryanair-southwest/))

### `AVIA-375` — aging_aircraft_maintenance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER narrow an Airworthiness Directive inspection mandate to a subset of lap-splice stringers when service bulletins show cracking across multiple stringers
- **WHEN:** When drafting regulatory AD mandates from OEM alert service bulletins covering symmetric or neighboring pressurized fuselage lap splices
- **WHY:** Selective mandating leaves adjacent cold-bonded lap splices exposed to identical pressurization hoop stresses and corrosion wicking uninspected by eddy-current NDT until Multi-Site Damage reaches critical link-up length.
- **PROOF:** FAA AD 87-21-08 (1987) mandated eddy-current inspections only on stringers S-4L and S-4R despite Boeing Alert Service Bulletin 737-53A1039 R3 documenting cracks at S-4L, S-4R, S-10R, and S-14R; Aloha Flight 243 (N73711) unzipped at unmandated stringer S-10L on Apr 28, 1988 (FAA Lessons Learned / NTSB/AAR-89/03). ([source](https://www.faa.gov/lessons_learned/transport_airplane/accidents/N73711))

### `AVIA-391` — envelope_expansion_discipline (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an amber cockpit parameter monitor as an adequate risk control after a prototype experiences inflight rotor-to-wing contact
- **WHEN:** When envelope-expansion flights resume after an accelerated stall or sideslip excursion already produced light proprotor-to-wing contact
- **WHY:** An amber indicator requiring no crew action until red-line exceedance leaves zero reaction margin once unmodeled latero-directional divergence more than doubles the sideslip envelope in seconds.
- **PROOF:** ANSV final report (May 2017) on AW609: after a July 17, 2014 flight test where accelerated stall and sideslip caused light right proprotor-wing contact, Leonardo added amber (0.7–1.0) / red (>1.0) QBALTH limits without fixing control-law coupling or reproducing it in SIMRX before the fatal Oct 30, 2015 dive. ([source](https://verticalmag.com/news/aw609-crash-final-report-points-oscillations-flight-control-laws/))

### `AVIA-392` — cockpit_ergonomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place identical, tactilely indistinguishable toggle switches or levers side by side when one operates landing gear and the other operates wing flaps.
- **WHEN:** When designing cockpit, crane, or heavy-equipment switch panels operated during high-workload landing, rollout, or fatigued transition phases.
- **WHY:** After long combat or commercial flights, fatigued pilots reach blindly by spatial habit while keeping eyes outside on the runway; identical co-located toggle levers trigger accidental landing-gear retraction instead of flap retraction, collapsing the airframe onto its belly despite zero mechanical failure.
- **PROOF:** Alphonse Chapanis WWII Aero Medical Laboratory investigation (1942, Wright Field) & Paul Fitts/Richard Jones 1947 study of 460 pilot errors (The Mobility Forum / AFRL): identical adjacent flap and landing-gear toggles operated in sequence caused widespread B-17, B-25, and P-47 gear-up landing crashes until shape-coding (a rubber-tired wheel tip for gear, a wedge tip for flaps) virtually eliminated the accidents. ([source](https://themobilityforum.net/2022/09/01/how-psychologists-helped-make-todays-planes-safer/))

### `AVIA-393` — cockpit_ergonomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT vary primary flight-instrument spatial arrangements or multi-pointer display conventions across aircraft variants flown by cross-qualified crews.
- **WHEN:** When introducing upgraded airframe variants, glass-cockpit retrofits, or multi-model operator workstations where personnel transition across equipment types.
- **WHY:** Experienced operators revert to deeply overlearned scan and motor habits under emergency stress; inconsistent instrument placement or ambiguous multi-needle pointers cause negative transfer errors that additional crew training fails to prevent.
- **PROOF:** Paul Fitts & Richard Jones (1947 study of 460 control errors, Textbook of Usability): confusing three-pointer altimeters and inconsistent instrument/control layouts across aircraft types caused experienced pilots to misread altitudes and actuate wrong levers when transitioning aircraft, driving global FAA/ICAO standardization of the basic "T" instrument layout and shape-coded power levers. ([source](https://www.textbookofusability.com/chapter/design-laws-from-aviation-and-engineering.html))

### `AVIA-281` — independent_verification_work_order_check (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT perform a mutual or second-person verification of another technician's latches without holding and checking the active work order yourself.
- **WHEN:** When driving in convoy or acting as the second pair of eyes to inspect engine cowl latches or panels fastened by a partner.
- **WHY:** Following a partner's lead vehicle without independently matching the work order to the airframe's tail number causes both inspectors to doubly certify the wrong aircraft while leaving the target aircraft unlatched.
- **PROOF:** Overdue Work Order breakdown of Heathrow May 2013: both technicians followed the same van route to stand 517 and meticulously cross-checked each other's front and rear cowl latches on the wrong airplane. ([source](https://www.youtube.com/watch?v=38_RXRQTOWw))

### `AVIA-366` — cockpit_hmi_and_crew_coordination (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave Flight Directors engaged during an unreliable airspeed event or assume the silent non-flying pilot perceives your sidestick deflection.
- **WHEN:** Airspeed indications diverge sharply across PFDs and ISIS (e.g., 275 kt to 60 kt) inside high-altitude convective ice-crystal clouds with no visible airframe ice accretion.
- **WHY:** Uncoupled Airbus sidesticks lack mechanical back-drive feedback so the PM cannot feel continuous full-aft inputs, while retained Flight Directors compute spurious pitch-up commands from corrupted air data and reinforce startle-induced climbs out of the envelope.
- **PROOF:** Flight Safety Foundation AeroSafety World (Aug 2012, summarizing BEA AF447 Final Report): ice crystals blocked pitot tubes without external frost; crew kept F/Ds active, followed erroneous pitch-up cues to 38,000 ft (16° AoA), and PF silently retook sidestick priority at 02:11:38. ([source](https://flightsafety.org/wp-content/uploads/2012/08/asw_aug12_p14-18.pdf))

### `AVIA-385` — fly_by_wire_control_laws (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat fly-by-wire Alpha-Protection and Alpha-Floor laws as altitude or terrain-clearance guarantees during low-energy flight near the ground
- **WHEN:** When flying low-altitude passes or stabilized approaches in Normal Law at high angle of attack and minimal thrust energy
- **WHY:** Alpha-Protection and Alpha-Floor prevent aerodynamic stall and structural overstress, but software cannot create missing altitude or kinetic energy; below minimum go-around height, normal-law protection guides a non-stalled aircraft smoothly into terrain.
- **PROOF:** Air France Flight 296 Mulhouse-Habsheim crash (June 26, 1988, Airbus A320-111 F-GFKC, 3 fatalities): flying a planned 100 ft, 160 kt airshow pass at ~30 ft and high AoA near idle thrust, envelope protections prevented aerodynamic stall yet could not arrest impact with trees at the runway end. ([source](https://aviationrisklab.com/af-296/))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `AVIA-296` — maintenance_parts_authority_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER override a parts-store clerk's catalog-backed callout for a specified fastener just because the wrong bolts you removed held the assembly in service before.
- **WHEN:** Receiving conflicting part-number guidance from a stores specialist while trying to finish an overnight job quickly.
- **WHY:** Trusting "it held for 4 years" over specialist parts knowledge discards an active safety barrier, driving the mechanic to hunt for scarce wrong-spec stock and ultimately substitute even thinner 8C bolts.
- **PROOF:** Small Mistakes, Big Disasters account of BA 5390, where the first parts-store clerk explicitly told the maintenance manager the BAC One-Eleven windshield required 8D bolts, not the 7D bolt he brought in. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-299` — post_repair_discrepancy_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rationalize a fastener mismatch spotted on a sister aircraft of the same type as "built differently" without immediately re-inspecting the earlier job before it flies.
- **WHEN:** Discovering different hardware specifications while performing the exact same repair on a second aircraft of the same fleet type while the first aircraft is still grounded.
- **WHY:** Explaining away conflicting fastener sizes across identical airframes as minor fleet variation suppresses a critical last-chance warning, allowing an airframe with 84 undersized bolts to launch into pressurized flight.
- **PROOF:** Small Mistakes, Big Disasters account of BA 5390, where the manager changed another BAC One-Eleven windshield the next night, saw it used 8D bolts, assumed the two planes were built differently, and let the first jet depart hours later to suffer an in-flight blowout. ([source](https://www.youtube.com/watch?v=QpV98LHY3QY))

### `AVIA-314` — helicopter_preflight_hazard_mindset (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume your skids are clear on takeoff simply because the landing spot looks flat or benign—even in an open grassy field, expect a skid to be snagged on every liftoff.
- **WHEN:** Before every takeoff after landing on natural terrain, wet concrete in freezing weather, logs, grass, or unimproved pads.
- **WHY:** Dynamic rollover catches pilots off guard precisely when they stop expecting a snag (such as after a seemingly solid log landing or on innocent-looking grass or wet pavement that freezes a skid down), leading to an aggressive takeoff input instead of a guarded slow pickup.
- **PROOF:** Pilot Yellow concluding takeaway from his near-rollover accident ("expect that that skid stuck to the ground even if you're in a nice grassy field area... it's in those instances where you don't expect it that's when dynamic rollover will get you"). ([source](https://www.youtube.com/watch?v=kVO7AsihmvE))
