# Automotive Mechanics & NHTSA Recalls (`142` distilled walls · `18` Diamond S3)

> Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (105)

### `AUTO-081` — seatbelt_nonuse_evidentiary_bar (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on a state mandatory seatbelt-use gag statute to exclude evidence of occupant seatbelt use or nonuse in a crashworthiness products liability suit alleging a defective restraint system.
- **WHEN:** When litigating rollover and occupant-ejection crashworthiness claims over an allegedly defective seatbelt restraint system under state mandatory seatbelt laws such as Oklahoma 47 O.S. 1991 § 12-420.
- **WHY:** Although 47 O.S. 1991 § 12-420 bars penalizing a person in a civil suit for choosing not to wear a seatbelt, the Oklahoma Supreme Court held it does not prohibit admitting seatbelt use or nonuse evidence in a manufacturer's products liability action centered on whether the seatbelt restraint itself was defective.
- **PROOF:** Bishop v. Takata Corp., 12 P.3d 459, 2000 OK 71 (Okla. Sept. 26, 2000), arising from a fatal March 4, 1997 rollover and driver ejection in a 1991 Geo Metro, holding 47 O.S. 1991 § 12-420 does not bar seatbelt use/nonuse evidence in defective-seatbelt products liability claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-158` — toyota_phev_battery_refrigerant_cooling (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT open the cooling ports on a Toyota RAV4 Prime or 2nd-gen Prius Prime HV battery expecting liquid glycol coolant instead of pressurized A/C refrigerant.
- **WHEN:** Disconnecting thermal lines to drop, open, or rebuild the 18.115 kWh underbody HV battery on a 2021+ Toyota RAV4 Prime/PHEV or 2nd-gen Prius Prime.
- **WHY:** Toyota circulates air-conditioning refrigerant directly through aluminum cooler sheets beneath the four cell stacks rather than glycol coolant; cracking the refrigerant inlet/outlet ports without recovering the A/C system vents pressurized refrigerant and introduces moisture contamination into the A/C circuit.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" explains that the RAV4 Prime and 2nd-gen Prius Prime HV batteries use A/C refrigerant flowing through dual cooler sheets inside the pack to remove cell heat. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-176` — motorcycle_airbag_impact_mitigation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a CRITT-certified airbag chest or back bladder alone without a passive hard protector installed.
- **WHEN:** Riding with CRITT-certified airbag systems whose bladders lack internal filaments or segmentation to prevent gas displacement.
- **WHY:** On narrow curbstone-like impacts without a rigid load-spreading protector over or under the bladder, gas inside the bladder displaces sideways on contact, letting the striker bottom out and clang directly onto the body.
- **PROOF:** Bennetts BikeSocial 50 J curbstone-striker test where a Furygan In&motion chest bladder alone transmitted 37.3 kN (dropping to 7.2 kN with a passive protector) and a Helite Turtle 2 transmitted 32 kN at the unprotected chest versus 2.5 kN under its rear passive protector. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-177` — motorcycle_airbag_lab_artifacts (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT trust single-point 90-degree chest impact lab test results where a hard inflator or gas canister sits directly under the striker zone.
- **WHEN:** Evaluating third-party lab chest-deflection impact scores on mechanically triggered airbags with chest-mounted hardware.
- **WHY:** A rigid canister or inflator centered under a strict 90-degree lab drop test acts as an accidental load-spreading plate; in a real crash slightly off-angle, only the soft bladder covers the chest and lacks that rigid protection.
- **PROOF:** Bennetts BikeSocial critique of Motorrad magazine's Autoliv Lab test, where lab technicians noted the Helite's right-chest hard inflator and canister artificially aided the perpendicular chest impact result. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-190` — fleet_depreciation_accounting (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT shorten planned fleet holding periods mid-downturn without modeling the mechanical spike in Depreciation Per Unit and impairment write-downs
- **WHEN:** Adjusting vehicle rotation cycles or designating fleet disposal groups held for sale during used-vehicle price declines
- **WHY:** Compressing the holding period shrinks the denominator of months over which cap cost minus residual is amortized, mechanically doubling monthly DPU while forcing immediate lower-of-cost-or-fair-value-less-costs-to-sell write-downs into an illiquid exit market.
- **PROOF:** Hertz 2024 Form 10-K (Q3 2024 $1.0B non-cash impairment charge and $245M/$195M EV disposal write-downs): management explicitly attributed the 77% depreciation surge to shorter holding periods during accelerated rotation combined with lower disposal residuals. ([source](https://www.sec.gov/Archives/edgar/data/47129/000165785324000138/q32024earningsrelease.htm))

### `AUTO-198` — rental_recall_grounding (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rent, loan, or sell a fleet vehicle subject to an open safety recall once your total fleet reaches 35 or more vehicles.
- **WHEN:** When scaling a commercial rental or peer-to-peer fleet across the 35-vehicle statutory threshold or concentrating fleet mix in few OEM models.
- **WHY:** Crossing 35 vehicles triggers a strict federal grounding mandate under 49 U.S.C. § 30120 for every open safety recall. If an OEM lacks remedy parts for months, affected vehicles generate zero rental revenue and cannot even be liquidated at auction while ABS interest, storage, and depreciation keep running.
- **PROOF:** Raechel and Jacqueline Houck Safe Rental Car Act (FAST Act, effective June 1, 2016; 49 U.S.C. § 30120): federal statute barring rental firms with fleets of >=35 vehicles from renting, loaning, or selling open-recall vehicles until repaired, enacted after the 2004 fatal PT Cruiser crash. ([source](https://www.schumer.senate.gov/newsroom/press-releases/schumer-boxer-mccaskill-re-introduce-safe-rental-car-act-to-keep-rental-cars-under-recall-off-the-roads-and-ban-rental-car-companies-from-renting-or-selling-recalled-vehicles))

### `AUTO-203` — can_bus_off_faults (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume CAN error confinement isolates only faulty hardware or that bus-off recovery protects critical ECUs on shared unauthenticated CAN/CAN-FD buses.
- **WHEN:** Architecting safety-critical CAN 2.0 or CAN-FD automotive networks and bus intrusion detection systems across shared transceivers.
- **WHY:** Dominant 0 bits physically overwrite recessive 1 bits, enabling any compromised node to inject synchronized bit collisions during a victim's frame transmission and drive its TEC past 255 into persistent bus-off silence without spoofing keys.
- **PROOF:** Cho & Shin (ACM CCS 2016) and WeepingCAN (NDSS AutoSec) proved that selective dominant overwrites of victim recessive bits drive Transmit Error Counters past 127 (error-passive) and 255 (bus-off) while evading rate-based IDS. ([source](https://www.ndss-symposium.org/wp-content/uploads/autosec2021_23002_paper.pdf))

### `AUTO-206` — av_perception_tracking (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER discard an object's accumulated spatial tracking history when its semantic perception class changes across frames.
- **WHEN:** Implementing multi-class object tracking and trajectory prediction in an autonomous vehicle perception pipeline.
- **WHY:** Semantic classification of boundary objects (such as a person pushing a bicycle) oscillates frame-to-frame; wiping track history on every label transition resets estimated velocity to zero, forcing the predictor to classify a fast-crossing hazard as static until it enters the minimum braking envelope.
- **PROOF:** NTSB/HAR-19/03 (Sec. 1.5.5-1.5.6): Uber ATG ADS detected Elaine Herzberg 5.6s before impact at 44.3 mph, but LiDAR classification flickered between vehicle, other, and bicycle (-5.2s to -1.2s), discarding tracking history at each change and resetting path prediction to static. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/har1903.pdf))

### `AUTO-210` — av_post_crash_mrc (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER execute an autonomous post-collision "minimal risk condition" pullover maneuver before human remote assistance or under-chassis verification clears entrapment.
- **WHEN:** Designing post-impact state machines, fault classification, and remote-assistance escalation for uncrewed autonomous vehicles.
- **WHY:** Impact-localization heuristics can misclassify a frontal pedestrian run-over as a minor side swipe; coupled with perception trained only on upright pedestrians, an unconfirmed pullover drives over or drags an entrapped victim until secondary wheel-slip faults halt the vehicle.
- **PROOF:** Quinn Emanuel Report (Jan 2024, p. 1-10) & Koopman (arXiv:2406.05281): 0.05s after stopping (1.78s post-impact), the Cruise AV misclassified a frontal run-over as a side impact, initiated an MRC pullover up to 7.7 mph without awaiting CRAC confirmation, and dragged the pedestrian 20 ft until excessive wheel slip stopped it—despite legs visible in a side camera. ([source](https://assets.ctfassets.net/95kuvdv8zn1v/1mb55pLYkkXVn0nXxEXz7w/9fb0e4938a89dc5cc09bf39e86ce5b9c/2024.01.24_Quinn_Emanuel_Report_re_Cruise.pdf))

### `AUTO-213` — sensor_fusion_security (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Camera-LiDAR semantic or feature-level sensor fusion—or free-space ray defenses—to reject spoofed LiDAR clusters aligned inside a real camera frustum.
- **WHEN:** Designing multi-modal Camera-LiDAR 3D object detection fusion and cross-sensor spoofing defenses (CARLO, SVF, ShadowCatcher).
- **WHY:** Fusion pipelines enforce geometric consistency within the 2D camera bounding-box frustum rather than physical depth exclusivity; placing spoofed LiDAR returns inside an existing vehicle's frustum preserves camera-LiDAR semantic agreement and leaves insufficient pass-through rays for CARLO or front-view SVF rejection.
- **PROOF:** Hallyburton et al. (USENIX Security '22): Across >75M KITTI attack traces, frustum attacks compromised all 8 tested LiDAR-only and Camera-LiDAR fusion stacks (FPN, FCN, AVOD, EPNet, Baidu Apollo) at near-100% FP attackability in 15-60 m range, remaining 57.8%-90.5% stealthy to CARLO/SVF and triggering false emergency braking in Apollo+LGSVL. ([source](https://files.usenix.org/s3fs-public/cdn/sec22fall_hallyburton.pdf))

### `AUTO-214` — av_tracking_integrity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat a Kalman filter's per-frame chi-squared innovation gate as sufficient protection against multi-frame false-track injection or velocity-drift hijacking.
- **WHEN:** Designing multi-frame object trackers and Adaptive Cruise Control (ACC) longitudinal target-selection monitors.
- **WHY:** High perception frame rates let an adversary step spoofed point clusters incrementally across 5-10 consecutive frames within the chi-squared innovation ellipsoid, either spawning a high-certainty phantom collision track or dragging an established lead-vehicle track forward so ACC accelerates into the real car.
- **PROOF:** Hallyburton et al. (USENIX Security '22, Sec. 6.1): Injecting 10 sequential 65-point spoofs over 2 s passed 8/10 updates through the chi-squared gate to create an adversarial crash track (TTI ~1 s); 5 sequential 60-point spoofs over 1 s shifted a high-confidence highway lead-car track away, inducing dangerous ACC acceleration. ([source](https://files.usenix.org/s3fs-public/cdn/sec22fall_hallyburton.pdf))

### `AUTO-106` — pcm_misfire_strategy_diagnostics (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER trust a live misfire counter that stops incrementing after a few seconds of rough running, or assume the sudden steady miss is permanent mechanical failure without an ignition reset.
- **WHEN:** When monitoring live cylinder misfire PIDs after startup and noticing the engine tone abruptly change before misfire counts stop climbing.
- **WHY:** Once misfires exceed a threshold, the PCM enters self-preservation mode, disables fuel injectors to the affected cylinders, and halts the misfire counter—making active misfires disappear from live counters while the engine runs on fewer cylinders.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') observing on a 2015 Honda Pilot 3.5L that after brief misfiring the engine abruptly changed tone, shut off fuel injectors, and froze the live misfire counter until reset. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-108` — oil_control_solenoid_diagnostics (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER declare an oil-control or cylinder-deactivation solenoid good just because it clicks and snaps during a scan-tool bi-directional actuation test.
- **WHEN:** When testing a Honda Valve Pause System (VPS) or similar oil-actuated solenoid while live oil pressure switch PIDs show unintended activation at startup.
- **WHY:** An electrical click only confirms coil continuity and armature travel, not hydraulic sealing; a distorted, loose, or ridged pintle still bleeds pressurized oil past the tiny port and falsely actuates the valvetrain circuit.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') commanding a new aftermarket VPS solenoid on a 2015 Honda Pilot 3.5L—it clicked loudly on bi-directional test yet leaked oil pressure because its loose pintle had a chewed ridge that failed to seal. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-022` — exhaust_aftertreatment (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER install a three-way catalytic converter expecting NOx reduction on a lean-burn or diesel engine operating lean of stoichiometry.
- **WHEN:** Lean-burn gasoline or diesel internal combustion engines operating with excess oxygen (lean combustion) rather than stoichiometric or fuel-rich air-fuel mixtures.
- **WHY:** Three-way catalytic converters require fuel-rich or stoichiometric exhaust gas to chemically reduce NOx; excess oxygen in lean-burn/diesel exhaust prevents NOx reduction, limiting effective catalysis to two-way oxidation of particulate matter, CO, and hydrocarbons.
- **PROOF:** Emissions-control chemistry constraint driving 1975/1981 US gasoline three-way converter adoption versus continued use of two-way oxidation-only converters on lean-burn and diesel engines. ([source](https://en.wikipedia.org/wiki/Catalytic_converter))

### `AUTO-056` — steering_stability_dynamics (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT operate a single-steering-pivot vehicle at high speed—or susceptible tricycle-gear light aircraft below 80 km/h (50 mph)—without sufficient steering damping against wheel-shimmy resonance.
- **WHEN:** Vehicles with a single steering pivot point and free-steerable wheel exposed to an initial road/runway disturbance at speed (including <80 km/h / 50 mph on some tricycle-gear light aircraft).
- **WHY:** Insufficient steering damping allows the initial disturbance to excite a 4–10 Hz steerable-wheel oscillation resonance that amplifies and couples into growing vehicle yaw oscillation, culminating in loss of control.
- **PROOF:** Empirical 4–10 Hz speed-wobble (tank-slapper / death wobble) instability across motorcycles, bicycles, skateboards, and tricycle-gear light aircraft landing gear. ([source](https://en.wikipedia.org/wiki/Speed_wobble))

### `AUTO-064` — vehicle_cornering_dynamics (`DIAMOND-S3` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER abruptly close the throttle (lift off the accelerator) while cornering at high speed.
- **WHEN:** High-speed cornering near tire grip limits when longitudinal deceleration shifts vertical load forward.
- **WHY:** Closing the throttle triggers sudden deceleration and forward weight/load transfer off the rear axle; reduced vertical load drops rear tire lateral force capacity, tightening turn-in until the rear breaks traction and swings tailfirst off the road.
- **PROOF:** Well-established vehicle dynamics failure mode of lift-off / trailing-throttle oversteer causing tailfirst spinouts on fast turns. ([source](https://en.wikipedia.org/wiki/Lift-off_oversteer))

### `AUTO-002` — adas_longitudinal_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow automated speed-control software to under-react to posted speed-limit transitions or ignore driver speed adjustments that exceed posted limits.
- **WHEN:** Automated driving software traverses speed-zone transitions or accepts driver set-speed offsets above posted road limits.
- **WHY:** Insufficient response to posted speed-limit drops or unmitigated driver overspeed adjustments leaves the vehicle traveling faster than road geometry and traffic expectations allow, increasing crash risk.
- **PROOF:** NHTSA Recall 23V085000 (Tesla SB-23-00-001) covering 2016-2023 Model S/X, 2017-2023 Model 3, and 2020-2023 Model Y vehicles equipped with FSD Beta. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V085000))

### `AUTO-004` — automatic_transmission_park_mechanism (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow an automatic transmission assembly to leave fasteners un-torqued where a loose bolt can block park-gear engagement independently of shifter-position indication.
- **WHEN:** Automatic transmissions where the driver-facing shifter selector can indicate "PARK" separately from positive mechanical engagement of the internal park gear.
- **WHY:** A loose internal bolt physically blocks the transmission from engaging the park gear while the shifter still reads "PARK," giving the driver false confirmation and allowing unintended vehicle rollaway.
- **PROOF:** NHTSA Recall 23V070000 (Ford 23S06) on 2022-2023 F-150, Mustang, Explorer, Bronco, and 2023 Lincoln Aviator vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V070000))

### `AUTO-007` — chassis_wiring_packaging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT route an electric parking brake wiring harness within contact clearance of the rear axle housing without abrasion protection and positive tie-down retention.
- **WHEN:** Underbody harness routing near moving rear-axle housings on single-exhaust pickup chassis configurations.
- **WHY:** Physical contact between the axle housing and the unshielded harness damages the wiring insulation and conductors, triggering unintended activation of the electric parking brake while driving.
- **PROOF:** NHTSA Recall 23V509000 (Ford 23S35) on 2021-2023 Ford F-150 vehicles equipped with a single exhaust system. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V509000))

### `AUTO-035` — instrument_cluster_fmvss_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not display Brake, Park, or Antilock Brake System (ABS) warning lights on a vehicle instrument panel using a smaller font size than required by FMVSS 105 and FMVSS 135.
- **WHEN:** When designing or updating instrument panel telltale typography across software-defined EV/automotive fleets (e.g., 2012-2024 Tesla Model S/X/3/Y and 2024 Cybertruck) subject to FMVSS 105 and FMVSS 135.
- **WHY:** Reducing the font size below regulatory thresholds renders critical Brake, Park, and ABS safety warnings difficult for the driver to read on the instrument panel, directly failing FMVSS 105/135 compliance and increasing crash risk.
- **PROOF:** NHTSA Recall 24V051000 (Tesla recall SB-24-00-003) recalled 2012-2023 Model S, 2016-2024 Model X, 2017-2023 Model 3, 2019-2024 Model Y, and 2024 Cybertruck vehicles for undersized Brake, Park, and ABS warning light fonts violating FMVSS 105 and 135, remediated via an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V051000))

### `AUTO-043` — ota_recall_supersession_governance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Never exempt vehicles previously patched under an initial software recall from a superseding recall when the safety-critical defect persists in the field.
- **WHEN:** Managing fleet compliance after Volvo R10320 (NHTSA 25V282000) was superseded by Volvo R10333 (NHTSA 25V908000) for the FMVSS 111 rearview camera failure.
- **WHY:** The initial OTA/dealer software patch (R10320) failed to fully prevent rearview camera blanking in reverse, so treating 25V282000-repaired VINs as closed leaves those vehicles non-compliant with FMVSS 111 and exposed to backing crashes.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): Explicitly replaces NHTSA 25V282 (Volvo R10320) and mandates that vehicles previously repaired under 25V282 must have the new R10333 software remedy performed. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `AUTO-044` — ota_software_safety_controls (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy an over-the-air (OTA) vehicle software update without regression-verifying that windshield defroster and defogger controls remain active.
- **WHEN:** OTA software releases affecting HVAC/body control modules on software-defined vehicles (2022–2023 Rivian R1T and R1S).
- **WHY:** A software regression can deactivate windshield defroster and defogger controls, preventing the driver from clearing windshield fog or frost and degrading forward visibility.
- **PROOF:** NHTSA Recall 23V783000 (Rivian FSAM-1331): 2022–2023 Rivian R1T and R1S OTA update deactivating defroster/defogger controls. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V783000))

### `AUTO-045` — payload_labeling_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER under-report the total weight of port- or dealer-installed accessories (such as spray-on bed liners) on the load-carrying capacity modification label.
- **WHEN:** Vehicles modified with non-skid spray-on bed liners or accessories prior to delivery under FMVSS 110 payload labeling rules.
- **WHY:** Listing less accessory weight than actually installed overstates available payload on the placard, misleading operators into unintentionally overloading the vehicle and tires.
- **PROOF:** NHTSA Recall 22V854000 (Gulf States Toyota 22R2) on 2023 Toyota Tundra pickup trucks failing FMVSS 110 (Tire Selection and Rims). ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V854000))

### `AUTO-046` — pedal_trim_clearance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not design interior trim boundaries around the accelerator pedal travel envelope where a dislodged pedal pad can become trapped and hold the pedal down.
- **WHEN:** When packaging accelerator pedal assemblies adjacent to floor or console interior trim in the footwell (as in the 2024 Tesla Cybertruck).
- **WHY:** Insufficient clearance or snagging geometry between the pedal stroke path and surrounding interior trim allows a shifted pedal pad to catch on the trim, trapping the accelerator in an open position and causing unintended acceleration.
- **PROOF:** NHTSA Recall 24V276000 (Tesla recall SB-24-33-003) documented that on 2024 Tesla Cybertruck vehicles, a dislodged accelerator pedal pad could cause the pedal to become trapped by adjacent interior trim, creating unintended acceleration risk. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V276000))

### `AUTO-047` — pyrotechnic_restraint_packaging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT terminate a pyrotechnic seat belt pretensioner exhaust path adjacent to unprotected B-pillar carpet fibers without a shielding metal foil barrier and pretensioner cover.
- **WHEN:** Crash events triggering pyrotechnic seat belt pretensioner deployment near B-pillar interior trim (2017–2023 Chevrolet Bolt EV).
- **WHY:** Upon pretensioner firing, hot exhaust gases vent directly onto exposed carpet fibers near the B-pillar, igniting the fibers and starting a post-crash vehicle fire.
- **PROOF:** NHTSA Recall 22V930000 (GM N222383790): 2017–2023 Chevrolet Bolt EV B-pillar pretensioner exhaust carpet fire. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V930000))

### `AUTO-048` — rear_suspension_corrosion_retention (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not deploy external-reservoir rear shock absorbers without corrosion protection sufficient to prevent structural body/mount degradation over multi-year service life.
- **WHEN:** Across multi-year environmental exposure on 2021-2024 Ford Bronco vehicles equipped with external-reservoir rear shock absorbers.
- **WHY:** Corrosion weakens the rear shock absorber housing or reservoir attachment until structural failure occurs, causing the external reservoir to detach onto the roadway as a crash hazard.
- **PROOF:** NHTSA Recall 25V025000 (Ford Recall 25S01) recalling 2021-2024 Ford Bronco vehicles whose rear shock absorbers corrode and fail, detaching the external reservoir. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V025000))

### `AUTO-061` — tpms_fmvss138_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not clear or fail to maintain Tire Pressure Monitoring System (TPMS) warning light illumination across drive cycles while low tire pressure persists.
- **WHEN:** Across vehicle power-off and restart drive cycles in TPMS-equipped vehicles regulated under FMVSS 138 (e.g., 2024 Tesla Cybertruck, 2017-2025 Model 3, 2020-2025 Model Y).
- **WHY:** Failing to persist the TPMS low-pressure warning indicator between drive cycles causes the telltale to go dark on subsequent drives despite underinflated tires, violating FMVSS 138 and increasing crash risk from improperly inflated tires.
- **PROOF:** NHTSA Recall 24V935000 (Tesla recall SB-24-00-018) recalled 2024 Cybertruck, 2017-2025 Model 3, and 2020-2025 Model Y vehicles whose TPMS warning light might not remain illuminated between drive cycles, failing FMVSS 138 and requiring an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V935000))

### `AUTO-079` — ignition_switch_detent_torque (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release or leave in service a steering-column ignition switch whose rotational torque performance falls below OEM detent specifications, nor assume a predecessor OEM bankruptcy shields post-bankruptcy conduct from punitive damages.
- **WHEN:** When specifying, validating, or managing recall risk for mechanical ignition switches (e.g., 2003 Saturn Ion) across a corporate OEM bankruptcy restructuring.
- **WHY:** Below-spec ignition switch torque allows the switch to unintentionally move out of position during operation, creating a potentially deadly crashworthiness defect, while claims grounded solely in the post-bankruptcy entity's own conduct expose the successor OEM to punitive damages and survive Rule 56 summary judgment.
- **PROOF:** Fleck v. General Motors LLC (S.D.N.Y. Dec. 30, 2015), involving a May 28, 2014 crash in a 2003 Saturn Ion, New GM's Feb. 25, 2014 NHTSA safety recall notice on out-of-spec ignition switch torque performance, and Judge Furman almost entirely denying New GM's Rule 56 summary judgment motion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-083` — seatbelt_buckle_testing_disclosure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to salvage a challenged seatbelt-buckle unlatching opinion by running new physical tests or disclosing a new defect theory during or after the Daubert exclusion hearing.
- **WHEN:** When litigating alleged design or manufacturing defects in pickup truck seatbelt buckles (e.g., inertial or crash-sequence unlatching during icy embankment, ditch, and turnover impacts) in federal court.
- **WHY:** Courts will grant a motion to strike the belatedly disclosed opinion and supporting physical testing, exclude the original unsupported expert opinions under Rule 702, and enter summary judgment for the automaker due to lack of admissible defect causation evidence.
- **PROOF:** Easterling v. Ford Motor Co. (N.D. Ala. Mar. 29, 2018), involving a Dec. 30, 2012 rollover of a 2003 Ford F-250 pickup, where the court granted Ford's motions to exclude expert Donald R. Phillips, P.E., strike his newly disclosed opinion and testing after the Jan. 30, 2018 hearing, and enter summary judgment for Ford. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-085` — rollover_glazing_retention_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER design passenger-van window glazing retention systems that allow windows to pop out under single-vehicle rollover chassis torsion and lateral impact loads.
- **WHEN:** When engineering perimeter window frames, seals, and glass retention systems for vans or minibuses susceptible to rollover during highway shoulder-recovery maneuvers.
- **WHY:** Pop-out windows create catastrophic occupant ejection portals during a rollover: occupants who remain inside the cabin sustain only slight injuries, whereas occupants ejected through popped-out windows suffer fatal or severe trauma, establishing negligent-design crashworthiness liability for enhanced injuries.
- **PROOF:** Seese v. Volkswagenwerk A.G. (3d Cir. Apr. 27, 1981), involving a July 18, 1975 rollover of a 1974 Volkswagen Type II Micro-bus in North Carolina where windows popped out, killing one ejected occupant and severely injuring three while the sole non-ejected occupant had slight injuries, affirming the negligent-design crashworthiness verdict. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-086` — crashworthiness_negligent_design_pleading (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT plead or rely solely on strict products liability when prosecuting an enhanced-injury automotive crashworthiness claim in a jurisdiction that does not recognize strict liability in tort.
- **WHEN:** When litigating secondary-impact crashworthiness claims (e.g., defective component manufacture paired with negligent occupant-retention design) governed by North Carolina substantive law.
- **WHY:** Because North Carolina law does not recognize a strict-liability cause of action, a jury finding of non-negligent manufacturing defect cannot sustain the judgment on appeal; the verdict survives only if negligent design causing significantly enhanced injury is independently proved.
- **PROOF:** Seese v. Volkswagenwerk A.G. (3d Cir. Apr. 27, 1981), where the Third Circuit rejected strict liability under North Carolina law (despite a jury finding of a defectively, non-negligently manufactured ball cage) and affirmed the verdict solely on the negligent-design crashworthiness theory. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-088` — motorcycle_crashworthiness_duty (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT exempt motorcycles from crashworthiness design and secondary-impact passenger leg-protection duties on the premise that two-wheeled open vehicles lie outside automotive crashworthiness law.
- **WHEN:** When designing motorcycle passenger ergonomics and impact-protection hardware, or seeking dismissal of crashworthiness claims in negligence, implied warranty, or strict liability.
- **WHY:** Appellate precedent holds that the Larsen/Evancho crashworthiness doctrine applies equally to motorcycles and permits recovery under strict liability and breach of implied warranty as well as negligence when a lack of safety devices enhances collision injuries such as passenger leg loss.
- **PROOF:** Nicolodi v. Harley-Davidson Motor Co., 370 So. 2d 68 (Fla. Dist. Ct. App. 1979), reversing dismissal of negligence, implied warranty, and strict liability counts where a motorcycle passenger lost a leg in a truck collision and alleged failure to provide passenger leg-protection safety devices. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-092` — oem_regulatory_compliance_ceiling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit a known manual-transmission safety interlock solely because no statute or regulation mandates it at manufacture or no prior injury complaints exist.
- **WHEN:** When engineering or selling manual-transmission passenger vehicles exposed to strict-liability and negligence design-defect claims over unintended forward lurch.
- **WHY:** Absence of statutory or regulatory mandates for starter interlocks and absence of prior complaint logs do not establish non-defectiveness as a matter of law; once a plaintiff's expert raises a triable defect issue, the manufacturer remains exposed to design-defect liability.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Despite no statutes or regulations requiring starter interlocks from manufacture through the 2002 accident and no prior complaints, Volvo and Ford failed to obtain dismissal of design-defect claims on the 1987 Volvo. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-093` — crashworthiness_summary_judgment_proof (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER move for summary judgment dismissing an automotive design-defect claim without submitting an engineer or automotive expert affidavit attesting to the vehicle's safety.
- **WHEN:** When an automaker or distributor seeks pretrial summary judgment on strict-liability or negligence design-defect counts contested by a plaintiff's technical expert.
- **WHY:** Relying solely on an absence of prior incident complaints and an absence of statutory safety mandates constitutes sparse evidentiary support that cannot overcome a plaintiff expert's opposing affidavit, leaving a triable issue of fact that defeats summary judgment.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Appellate Division affirmed denial of summary judgment on design-defect claims because Volvo and Ford failed to submit an affidavit from an engineer or automotive expert attesting to the 1987 Volvo's safety. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-096` — sudden_emergency_comparative_fault (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the Sudden Emergency Doctrine shields a trailing motorist from comparative fault after rear-ending a lead vehicle involved in a cross-traffic collision.
- **WHEN:** When a following vehicle collides with the rear of a lead vehicle (such as a school bus) immediately after the lead vehicle strikes an unexpected crossing car.
- **WHY:** Even where an unsignalized crossing driver creates a sudden roadway hazard with little or no reaction time, appellate review can reject 100% Sudden Emergency exoneration and assign substantial comparative fault (25%) to the trailing driver who failed to avoid rear-ending the bus.
- **PROOF:** Harbin v. Ward (La. Ct. App. 2014-05-29): Although the trial court applied the Sudden Emergency Doctrine to assign 100% fault to the crossing driver, the Louisiana Court of Appeal amended the judgment to allocate 25% fault to trailing driver Leah Harbin. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-097` — cab_forward_frontal_crush_zone (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER mount elevated foot controls directly behind the front bumper on a cab-forward truck chassis where the operator's feet sit roughly 11 inches from the leading edge.
- **WHEN:** When designing or manufacturing a low-entry cab-and-chassis vocational truck (such as a garbage truck) with the occupant cab positioned forward of the front wheels.
- **WHY:** Locating elevated brake and accelerator pedals on the cab floor directly behind the front bumper leaves only ~11 inches between the driver's feet and the front exterior of the truck, leaving virtually no structural crush distance to protect lower extremities in frontal impacts.
- **PROOF:** Jackson v. Warrum, 535 N.E.2d 1207 (Ind. Ct. App. 1989): Crane Carrier Co.'s low-entry garbage truck cab sat forward of the front wheels with elevated foot controls directly behind the front bumper, placing the driver's feet approximately 11 inches from the front of the truck. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-098` — vocational_chassis_ergonomic_tradeoff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER drop a cab-forward truck floor to 16 inches for step-free entry ahead of the front axle while mid-mounting the engine if it pushes foot controls into the bumper plane.
- **WHEN:** When packaging a low-entry refuse truck cab-and-chassis with a rear garbage packer box behind a mid-cab engine placed between and behind the driver and passenger seats.
- **WHY:** Removing the outside entry step via a 16-inch cab floor forward of the front wheels and placing the engine behind/between the seats compresses operator legroom toward the nose, forcing elevated foot pedals directly behind the front bumper and exposing the feet at 11 inches from impact.
- **PROOF:** Jackson v. Warrum, 535 N.E.2d 1207 (Ind. Ct. App. 1989): Crane Carrier Co.'s 1978/1981 low-entry refuse chassis achieved step-free 16-inch entry ahead of the front wheels with the engine between/behind seats, resulting in elevated pedals 11 inches behind the truck's front face. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-154` — tesla_charge_port_dual_mode_assumptions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume the two orange HV cables between a Tesla Model S charge receptacle and onboard charger carry only AC power or fixed polarity.
- **WHEN:** Probing, diagnosing, or tracing faults on the 7-foot orange HV cables running from the left-rear charge port to the under-seat onboard charger module on a Model S.
- **WHY:** Those same two conductors multiplex 120V AC, 240V AC (48A / 11.52 kW max), and ~400V+ DC fast-charge power (where internal positive and negative contactors bypass the AC-to-DC boards completely); assuming AC-only or fixed line polarity causes misdiagnosis and dangerous meter setups.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" traces both 7-foot charge-port cables to the onboard charger inlets and shows they carry L1/Neutral on Level 1 AC, L1/L2 on Level 2 AC, and DC Positive (left) / DC Negative (right) during DC Supercharging. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-156` — tesla_hvil_reed_switch_cover_trap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT lift protective covers or leave HV cable plugs unseated on Tesla power electronics while expecting the main HV battery contactors to close.
- **WHEN:** Testing high-voltage operation or diagnosing a contactor-open fault after removing the "warranty void if removed" onboard charger lid or servicing HV plugs on a Model S.
- **WHY:** Every high-voltage component ties into the series High Voltage Interlock Loop (HVIL); lifting the charger cover separates its magnet from the internal reed switch, and any unseated HV plug opens its socket micro-switch, immediately forcing the main battery contactors open across the vehicle.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" demonstrates both a cover-mounted magnet/reed switch on the onboard charger lid and micro-switches on the HV cable sockets that open the HVIL interlock circuit and drop out battery contactors. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-160` — toyota_prismatic_cell_capacity_mixing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT mix 25 Ah prismatic cells from a 1st-gen Prius Prime into a Toyota RAV4 Prime or 2nd-gen Prius Prime 51 Ah pack even though their box dimensions are identical.
- **WHEN:** Sourcing individual prismatic 3.7V cells or replacement stacks to repair a 96-cell (355.2V, 18.115 kWh) RAV4 Prime or 2nd-gen Prius Prime HV battery.
- **WHY:** Because the 25 Ah and 51 Ah prismatic cells have identical external dimensions, installing a 25 Ah cell in series with 51 Ah cells causes severe state-of-charge divergence, forcing the lower-capacity cell into premature over-discharge and overcharge and triggering pack failure.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" shows a 1st-gen Prius Prime 25 Ah prismatic cell alongside the RAV4 Prime pack and notes both share exact outer dimensions while differing in amp-hour capacity (25 Ah vs 51 Ah). ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-161` — toyota_rav4_prime_non_sequential_stack_layout (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume the four cell stacks in a Toyota RAV4 Prime HV battery sit or wire in sequential 1-2-3-4 physical order across the tray.
- **WHEN:** Installing cell stacks, routing HV series jumpers, or probing stack terminals inside an opened 355.2V Toyota RAV4 Prime / PHEV battery pack.
- **WHY:** Stack #3 sits physically beside stack #1 instead of stack #2, while the series HV path jumps from #1 to #2 before returning through the junction box to #3 and through the MSD to #4; assuming adjacent stacks are sequential steps in the 355.2V chain causes misrouted voltage/temp harnesses and dead-short arc hazards.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" demonstrates installing stack #1 on the far left, then stack #3 immediately next to it (physical layout 1-3-2-4), while series HV wiring routes from #1 to #2 via cable, #2 to #3 via junction box, and #3 to #4 via the MSD connector. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-162` — toyota_msd_partial_pack_voltage_hazard (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat the internal cell stacks of a Toyota RAV4 Prime HV battery as voltage-free after pulling only the Manual Service Disconnect (MSD) lever.
- **WHEN:** Servicing, clamping, or probing inside an opened Toyota RAV4 Prime / PHEV or 2nd-gen Prius Prime HV battery pack after removing the MSD lever from the rear cover.
- **WHY:** Removing the MSD lever only opens the series link between stack #3 and stack #4, leaving each 24-cell stack live at 88.8V nominal and stacks #1–#3 linked across the jumper cable and junction box up to 266.4V nominal—well above lethal DC voltage thresholds if contacted without HV PPE.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" shows each 24-cell stack is 88.8V nominal and the MSD lever only breaks the series connection between cell stack #3 and cell stack #4. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-173` — motorcycle_airbag_certification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that two motorcycle airbags offer equivalent impact protection just because both carry CE certification.
- **WHEN:** Evaluating or purchasing CE-approved motorcycle airbag vests and jackets across European and French brands.
- **WHY:** CE certification only requires passing a chosen standard rather than the same standard; EN1621-4 uses a narrow curbstone striker and hemispherical anvil (2.5 kN Level 2 cap), whereas CRITT uses a wide 130 mm flat striker on a 300 mm flat anvil, masking severe narrow-impact deficits.
- **PROOF:** Bennetts BikeSocial airbag review comparing CE-certified EN1621-4 airbags (0.7–2.0 kN transmitted) against CRITT-certified bladders without hard protectors (32–37.3 kN transmitted under the curbstone striker). ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-174` — motorcycle_armor_impact_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT fixate on the 9 kN transmitted force limit from 50 J lab tests as a literal predictor of real-world crash survival.
- **WHEN:** Comparing EN1621 Level 2 passive armor specifications against real-world highway crash impact energies.
- **WHY:** Lab certifications drop only 50 J onto rigid anvils for repeatability, which is tiny compared to 7,667.2 J at 30 mph; armor mitigates injury alongside human body flex and displacement rather than absorbing total crash energy on its own.
- **PROOF:** Bennetts BikeSocial breakdown of EN1621 lab methodology contrasting the 50 J striker test and 9 kN Level 2 back-protector limit against the 7,667.2 J kinetic energy of an 85.4 kg UK rider at 30 mph. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-175` — motorcycle_airbag_certification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER compare EN1621-4 transmitted force figures (<=2.5 kN) directly against CRITT SRA star rankings or legacy 14 kN limits.
- **WHEN:** Cross-shopping EN1621-4 certified airbags against French CRITT-certified airbag vests or jackets.
- **WHY:** CRITT spreads 50 J over a 130 mm diameter flat striker and 300 mm square flat anvil (and newer versions measure acceleration in G without publishing point weights), whereas EN1621-4 concentrates impact through a narrow curbstone striker on a curved anvil.
- **PROOF:** Bennetts BikeSocial investigation of EN1621-4 versus French CRITT SRA rankings, noting CRITT hides its point distribution across coverage, trigger times, and force, and shifted from 14 kN to G-acceleration metrics. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-179` — motorcycle_spinal_protection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat motorcycle airbags as solely chest-and-back impact pads while ignoring head and neck stabilization.
- **WHEN:** Choosing between passive chest/back armor and an airbag system for crashes involving violent deceleration or tumbling.
- **WHY:** Rider neck muscles tense instinctively during a crash but fail under severe forces; hyperflexion (most dangerous) and hyperextension snap the cervical spine unless an inflated airbag collar physically limits head travel.
- **PROOF:** Bennetts BikeSocial consultation with spinal surgeon Mr. Ivan Vidakovich detailing how violent head hyperflexion and hyperextension cause severe spinal injuries beyond what tensed neck muscles can prevent. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-189` — fleet_residual_risk (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER concentrate a rental or leasing fleet in unhedged "non-program" vehicles without OEM repurchase price guarantees
- **WHEN:** Underwriting fleet acquisition mix (program vs. risk vehicles) for rental car, commercial fleet, or vehicle subscription lessors
- **WHY:** Program vehicles cap downside via manufacturer buyback formulas, whereas non-program ("risk") units expose 100% of the lessor's equity to wholesale market repricing, turning minor resale declines into multi-billion-dollar GAAP depreciation spikes and cash disposal losses.
- **PROOF:** Hertz Global Holdings 2024 Form 10-K: vehicle depreciation and lease charges surged 77% YoY to $3.611B (from ~$2.04B in 2023) alongside a $1.0B Q3 2024 impairment after its non-program EV fleet lost resale value, forcing a 30,000-EV liquidation and pivot back to OEM-backed program vehicles. ([source](https://www.sec.gov/Archives/edgar/data/47129/000165785325000015/htz-20241231.htm))

### `AUTO-192` — ancillary_add_on_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT finance ancillary GAP waivers without automated unearned-premium refund crediting upon early payoff, refinancing, or repossession
- **WHEN:** Servicing auto loans and retail installment contracts that bundle financed GAP, service contracts, or add-on products
- **WHY:** Retaining unearned GAP premiums after early loan termination or inflating deficiency balances with uncredited add-on refunds triggers CFPB UDAAP enforcement, forced restitution across entire historical vintages, and state AG penalties.
- **PROOF:** CFPB enforcement action against Santander Consumer USA over deceptive S-GUARD GAP add-on sales, loan extensions, and failure to properly credit refunds and disclosures upon early termination. ([source](https://www.consumerfinance.gov/enforcement/actions/santander-consumer-usa-inc/))

### `AUTO-193` — repo_remarketing_ucc_9_610 (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT dump repossessed collateral into unadvertised, low-realization wholesale channels without documenting UCC § 9-610 commercial reasonableness
- **WHEN:** Managing remarketing, reconditioning, and wholesale auction disposition for repossessed vehicles or returned equipment
- **WHY:** Liquidating collateral carelessly at fire-sale wholesale prices without market-comparables proof shifts the statutory burden under § 9-626 onto the lender, collapsing post-sale recovery models and exposing portfolios to class-action counterclaims.
- **PROOF:** UCC § 9-610 and § 9-626 case law: once a borrower challenges auction realization below wholesale benchmarks or lack of preparation/advertising, the creditor bears the burden of proving commercial reasonableness or loses the deficiency claim. ([source](https://texascollections.com/ucc-article-9-commercial-reasonableness/))

### `AUTO-194` — railcar_regulatory_obsolescence (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite multi-decade railcar leases without explicit regulatory-retrofit cost pass-throughs and early-termination protections
- **WHEN:** Modeling 30-to-40-year useful lives, residual curves, and net-lease maintenance covenants for railcar and specialty rolling stock lessors
- **WHY:** Physical asset longevity does not protect against statutory obsolescence; when PHMSA/FRA safety rules ban legacy tank cars without costly structural retrofits, lessors absorb massive capex or premature scrap-value write-offs.
- **PROOF:** PHMSA/FRA FAST Act tank-car mandates: legacy DOT-111 and CPC-1232 flammable-liquid cars faced mandatory retirement or costly conversion to DOT-117R / DOT-117J specs, stranding unretrofitted lessor fleets mid-useful-life. ([source](https://www.federalregister.gov/documents/2015/05/08/2015-10670/hazardous-materials-enhanced-tank-car-standards-and-operational-controls-for-high-hazard-flammable))

### `AUTO-195` — floorplan_inventory_financing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite used-car floorplan liquidity on acquisition cost alone without modeling 90-day 10% principal curtailments against floating SOFR spikes and wholesale Manheim index declines.
- **WHEN:** When scaling leveraged retail used-vehicle inventory funded by revolving floorplan lines during tightening-rate or post-peak wholesale cycles.
- **WHY:** Floorplan lines pair floating SOFR interest with aging curtailments (typically 10% principal paydown at 90 days and every 30 days after). When wholesale prices deflate rapidly while SOFR exceeds 5%, aging units go underwater on LTV, forcing out-of-pocket cash curtailments into depreciating metal just as retail margins compress.
- **PROOF:** Manheim Used Vehicle Value Index (Cox Automotive) fell 7.0% YoY in 2023 (~21% below its late-2021 peak) while SOFR climbed from near 0% to >5%, triggering 10% principal curtailments at 90 days across dealer floorplan lines. ([source](https://www.coxautoinc.com/insights/december-2023-muvvi/))

### `AUTO-196` — title_transfer_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale interstate online used-car sales using out-of-state temporary tag chaining to mask DMV title-transfer and inspection backlogs.
- **WHEN:** When scaling centralized digital auto retailing across multiple state DMV titling, inspection, and registration regimes.
- **WHY:** Centralized fulfillment decouples vehicle delivery from prior-lien payoff and physical title perfection, blowing past mandatory state transfer deadlines (such as 20-day Illinois windows). Repeatedly issuing out-of-state temporary permits leaves buyers ticketed for unregistered cars and triggers bond forfeitures and immediate dealer-license suspensions.
- **PROOF:** Carvana multi-state enforcement actions: North Carolina DMV imposed a 180-day Raleigh license suspension (Aug 2021) over late titles, missing inspections, and improper out-of-state temp tags; Illinois Secretary of State suspended Carvana's license twice (May & July 2022) before an early-2023 settlement forfeiting a $250,000 bond. ([source](https://www.carwhere.com/guides/is-carvana-legit))

### `AUTO-197` — ev_fleet_depreciation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite unhedged rental EV fleets using ICE collision-repair turnaround and depreciation curves when OEMs can unilaterally slash new-EV prices.
- **WHEN:** When procuring electric vehicles as unhedged "risk cars" without OEM repurchase guarantees for commercial rental fleets.
- **WHY:** Manufacturer MSRP cuts on new EVs immediately reset used-EV wholesale floors, wiping out fleet residual assumptions overnight while EV-specific collision repair costs and parts delays spike out-of-service downtime. The combined shock drives massive fair-value impairment write-downs on held-for-sale fleets.
- **PROOF:** Hertz Global Holdings Jan 2024 Form 8-K / FY 2023 reporting: Hertz recorded a $245M incremental non-cash net depreciation expense to mark ~20,000 EVs (roughly one-third of its global EV fleet) down to fair value amid falling used-EV residuals and elevated rental EV collision and repair costs. ([source](https://www.sec.gov/Archives/edgar/data/47129/000165785324000010/htz-20240111.htm))

### `AUTO-201` — ev_fleet_residual_risk (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER finance high-concentration EV fleets without manufacturer guaranteed buyback or program-car depreciation floors protecting against OEM MSRP cuts.
- **WHEN:** When procuring EVs for rental, car-sharing, or robotaxi fleets funded with debt or ABS structures.
- **WHY:** Unlike ICE vehicles with stable used-market curves, non-program EVs ("risk cars") suffer instant balance-sheet impairment whenever OEMs slash new-car MSRP; combined with elevated EV collision-repair costs, depreciation spikes force distressed fire-sales.
- **PROOF:** Following OEM price cuts (notably Tesla) and high repair costs, Hertz recorded a $245M incremental net depreciation write-down in Q4 2023 to offload ~20,000 U.S. EVs, followed by another $195M EV held-for-sale depreciation hit in early 2024 in SEC disclosures. ([source](https://www.sec.gov/Archives/edgar/data/47129/000165785324000010/htz-20240111.htm))

### `AUTO-202` — non_ecc_ram_corruption (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER store safety-critical control state or fail-safe flags as unmirrored single-copy globals in non-ECC microcontroller SRAM.
- **WHEN:** Selecting microcontrollers and laying out safety-critical state variables in automotive ECMs or unshielded embedded controllers.
- **WHY:** Cosmic-ray or EMI single-event upsets flip bits in non-ECC SRAM without raising any hardware exception; without dual-inverted storage and majority voting, a single-bit flip silently alters throttle targets or disables fail-safe checks.
- **PROOF:** Bookout v. Toyota (2013) forensic inspection of Toyota ETCS-i NEC V850 firmware documented non-ECC internal SRAM alongside over 10,000 global variables lacking mirrored inverted redundancy or EDAC protection. ([source](https://www.usna.edu/AcResearch/_files/documents/NASEC/2016/CYBER%20-%20Toyota%20Unintended%20Acceleration.pdf))

### `AUTO-204` — flash_ecc_lockup (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER place flash ECC BusFault/NMI trap handlers in the same unguarded flash bank or omit clearing ECC fault status before trap return on ASIL-D MCUs.
- **WHEN:** Handling uncorrectable double-bit ECC flash faults from interrupted erases or cell wear on ASIL-D microcontrollers such as Infineon Aurix.
- **WHY:** Reading a double-bit corrupted flash word raises an immediate hardware BusFault or NMI trap; if the trap vector fetches from the faulted bank or fails to clear sticky ECC error status flags, re-triggering causes an infinite trap lockup.
- **PROOF:** Infineon Aurix TC2xx/TC3xx ASIL-D safety architecture manuals document that uncorrectable double-bit flash ECC faults raise Operand Read Error / NMI traps that cause unrecoverable CPU lockup unless handlers are isolated and flags cleared. ([source](https://documentation.infineon.com/aurixtc3xx/docs/qbu1702561828906))

### `AUTO-205` — ev_erg_deenergization_gap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume HV cut-loops or manual service disconnects eliminate EV post-crash fire risk in Emergency Response Guides
- **WHEN:** Authoring ISO 17840 or SAE J2990 Emergency Response Guides and responder SOPs for high-voltage vehicles
- **WHY:** Cut-loops and service disconnects only break external pack buses for shock safety; they leave chemical and electrical energy trapped inside damaged sub-modules, providing zero protection against post-crash thermal runaway propagation.
- **PROOF:** NTSB review of Emergency Response Guides across 36 vehicle manufacturers in Report SR-20/01 found most addressed HV shock isolation (cut-loops/disconnects), yet NONE adequately addressed how to manage, mitigate, or de-energize stranded energy to prevent delayed reignition (ntsb.gov). ([source](https://www.ntsb.gov/safety/safety-studies/Pages/HWY19SP002.aspx))

### `AUTO-207` — av_hazard_avoidance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT institute a silent braking-suppression delay or treat unclassified ("other") objects outside crosswalks as static non-hazards.
- **WHEN:** Designing false-positive filtering, goal-assignment priors, and emergency braking triggers for automated driving motion planners.
- **WHY:** Gating emergency deceleration behind a multi-frame verification delay without alerting the safety operator consumes decisive stopping distance at road speed, while assuming unclassified or mid-block objects are stationary hides lateral-crossing hazards from collision checking.
- **PROOF:** NTSB/HAR-19/03 (Sec. 1.5.5.2-1.5.5.3, 1.5.6): Uber ATG ADS assigned no motion goal to "other" objects or jaywalking pedestrians and imposed a 1-second silent "action suppression" braking delay upon hazard detection; by -1.2s at 43.2 mph the maneuver exceeded the 0.71 g / ±5 m/s^3 envelope. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/har1903.pdf))

### `AUTO-208` — av_collision_mitigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER disable the base vehicle's factory Automatic Emergency Braking (AEB) in autonomous mode while precluding ADS braking for impact mitigation.
- **WHEN:** Integrating a developmental Automated Driving System (ADS) onto a production vehicle platform equipped with factory ADAS.
- **WHY:** If the ADS refuses to command emergency braking once full collision avoidance becomes kinematically impossible and relies solely on a human operator—while factory AEB is suppressed to avoid actuation conflicts—the vehicle loses its last-resort kinetic-energy reduction layer.
- **PROOF:** NTSB/HAR-19/03 (Sec. 1.5.6, 1.6.3): Volvo XC90 factory ADAS/AEB was automatically deactivated during ATG ADS mode, and ATG software precluded emergency braking for crash mitigation alone once collision could no longer be avoided (-1.2s), resulting in impact without emergency deceleration. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/har1903.pdf))

### `AUTO-209` — av_multi_agent_prediction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume tracked road users maintain independent kinematics when two nearby agents' predicted trajectories intersect in an adjacent lane.
- **WHEN:** Building multi-agent trajectory prediction and dynamic occupancy modules for urban autonomous driving.
- **WHY:** A kinematic predictor that ignores agent-to-agent collision physics fails to anticipate sudden ballistic trajectory transfers (such as an adjacent car knocking a pedestrian into the ego lane), causing the tracker to drop the target during impact and delay braking until late occupied-space detection.
- **PROOF:** Koopman (IEEE Reliability Magazine / arXiv:2406.05281): On Oct 2, 2023, Cruise AV tracked both a Nissan and pedestrian in an adjacent lane, but its predictor did not model inter-agent collisions; it lost track during the 1.73s Nissan strike (21.7 mph), delayed hard braking ~0.5s after lane entry (-0.78s), and hit her at 18.6 mph. ([source](https://arxiv.org/pdf/2406.05281))

### `AUTO-211` — av_remote_assistance_telemetry (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT terminate automated post-crash video and telemetry offloads to remote assistance at initial impact standstill.
- **WHEN:** Architecting event-triggered telemetry offload pipelines between autonomous fleets and Remote Assistance Centers.
- **WHY:** Cutting off the incident buffer at first stop hides post-impact secondary movements, MRC pullovers, and entrapment states from remote operators and first responders, delaying immobilization commands and causing incomplete regulatory reporting.
- **PROOF:** Quinn Emanuel Report (p. 10) & NHTSA Consent Order: Cruise AV transmitted a 3s low-res "Offload 1" and 14s medium-res "Offload 2" covering initial collision but omitting the 20 ft pullover dragging; NHTSA levied a $1.5M civil penalty and DOJ a $500k DPA criminal fine over omitted dragging disclosures. ([source](https://www.nhtsa.gov/press-releases/consent-order-cruise-crash-reporting))

### `AUTO-212` — lidar_specular_physics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume missing obstacles or dense point clusters in LiDAR occupancy grids represent true line-of-sight geometry without checking for specular multipath.
- **WHEN:** Validating LiDAR point-cloud segmentation, occupancy-grid mapping, and simulator physics for autonomous driving.
- **WHY:** Smooth specular surfaces obey v_ref = v_in - 2(v_in·n)n and d_measured = d_LM + d_MS: a tilted mirror either bounces beams onto the ground so ground segmentation erases a real obstacle as drivable road, or reflects distant surfaces back to hallucinate a phantom vehicle at virtual depth.
- **PROOF:** Yahia et al. (USENIX VehicleSec '26): Against Autoware with commercial LiDAR, a 60x40 cm mirror at 0-45 deg tilt erased a 50 cm cone at 4 m across ~100 frames via valid ground-plane returns, while six 30x30 cm mirror tiles (0.54 m^2, ~$60) triggered 74% confidence phantom "CAR" classifications and emergency braking. ([source](https://www.usenix.org/system/files/vehiclesec26-yahia.pdf))

### `AUTO-215` — msf_localization_dynamics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER benchmark or threshold IMU+LiDAR+GPS Error-State Kalman Filter (ESKF) spoofing resilience solely under stationary or low-speed steady-state driving.
- **WHEN:** Tuning covariance matrices, innovation thresholds, and spoofing monitors in Multi-Sensor Fusion (MSF) vehicle localization.
- **WHY:** Vehicle acceleration and high-speed cruising degrade system-matrix condition number and alter state observability, driving up the ESKF Kalman gain on GPS position measurements so brief GPS spoofing during transients pulls fused localization off-road despite intact LiDAR and IMU.
- **PROOF:** Zhang et al. ("The Ghost Navigator", USENIX Security '25): Dynamics-aware MSAF GPS spoofing against Apollo_MSF and Shenlan_MSF achieved 98%-100% off-road (0.895 m) and 92.7%-100% wrong-way (2.405 m) attack success during acceleration, and ~4.6-5.2 m lateral deviation during 0.5-4.5 m/s cruising. ([source](https://www.usenix.org/conference/usenixsecurity25/presentation/zhang-junqi))

### `AUTO-006` — body_glazing_water_ingress (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT leave an improperly bonded windshield perimeter seal in service or attempt spot sealing instead of removing and reinstalling the windshield with a new seal.
- **WHEN:** Windshield glazing installation and wet-weather exposure on 2023 BMW X5 and X7 vehicles.
- **WHY:** An incomplete or compromised windshield bond lets exterior water leak into the cabin and reach electrical components, creating a short-circuit path that increases the risk of a fire.
- **PROOF:** NHTSA Recall 22V820000: 2023 BMW X5 (sDrive40i, xDrive40i, xDrive45e) and X7 xDrive40i windshield bonding water-ingress recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V820000))

### `AUTO-010` — door_latch_remediation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not treat a malfunctioning rear-door child safety lock that permits interior opening as a minor linkage or switch-lever adjustment when the latch safety mechanism fails; inspect the locks and replace the rear door latch assembly as necessary.
- **WHEN:** When servicing 2023-2024 Ford Bronco 4-door vehicles exhibiting interior rear-door opening with the child safety lock engaged.
- **WHY:** Because the failure resides in the malfunctioning rear door latch child-lock mechanism itself, leaving the defective latch in place preserves the risk of unintentional interior door opening.
- **PROOF:** NHTSA Recall 24V189000 (Ford Recall 24S15) remedy specifying dealer inspection of child safety locks and replacement of the rear door latch on 2023-2024 Ford Bronco 4-door vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V189000))

### `AUTO-016` — ev_iccu_coupled_hw_sw_remedy (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not remediate an EV ICCU 12-volt charging failure with a software update alone while omitting physical inspection and replacement of the ICCU and its fuse, nor swap hardware without updating ICCU software.
- **WHEN:** When servicing 2022-2024 Kia EV6 vehicles affected by ICCU damage and loss of 12-volt battery charging.
- **WHY:** If the ICCU or its fuse is already damaged, a firmware update cannot restore 12V charging; conversely, replacing the hardware without updating the ICCU software leaves the replacement unit exposed to the same damage mechanism.
- **PROOF:** NHTSA Recall 24V200000 (Kia Recall SC302) requiring dealers to inspect and replace the ICCU and its fuse as necessary in addition to updating the ICCU software on 2022-2024 Kia EV6 vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V200000))

### `AUTO-019` — ev_traction_battery (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER charge unremediated defective high-voltage traction battery modules above a 90% Target Charge Level or deplete them below 70 miles of remaining range.
- **WHEN:** Interim operation of 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV vehicles awaiting defective battery module replacement.
- **WHY:** Charging compromised traction battery modules to full or near-full capacity (>90% SoC) or deep-discharging below 70 miles remaining range drives affected cells into a high-stress regime capable of igniting a high-voltage battery fire.
- **PROOF:** NHTSA Recall 21V650000 (GM N212345940, expanding 21V-560): 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV traction battery fire recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V650000))

### `AUTO-033` — hv_battery_leak_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Never skip internal leakage testing or rely solely on external re-sealing when servicing an EV traction battery suspected of sealant insufficiency.
- **WHEN:** Remediating 2023 Porsche Taycan high-voltage traction batteries flagged under recall APB2.
- **WHY:** If liquid has already bypassed the insufficient sealant and accumulated internally, external patching traps moisture inside the pack where it continues to cause electrical arcing and fire risk; leakage testing and full pack replacement are required.
- **PROOF:** NHTSA Recall 23V615000 (Porsche recall APB2): Remedy requires dealers to test the high-voltage battery for leakage and replace the entire battery as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V615000))

### `AUTO-036` — occupant_restraint_airbags (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER secure a roof-rail side curtain airbag with any twist or improper alignment along its mounting path.
- **WHEN:** Installing or servicing left/right side curtain airbag modules on roof rails subject to FMVSS 214 (Side Impact Protection) and FMVSS 226 (Ejection Mitigation).
- **WHY:** An improperly secured or twisted curtain airbag deploys off-axis during inflation instead of unrolling cleanly across the side window aperture, increasing occupant injury and ejection risk in a crash.
- **PROOF:** NHTSA Recall 21V834000 (Tesla SB-21-20-006) affecting 2020-2021 and 2023 Model 3 vehicles for FMVSS 214 and FMVSS 226 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V834000))

### `AUTO-039` — occupant_restraint_airbags (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER install a passenger-side instrument panel cover without verifying the underside deployment perforation seam over the frontal air bag module.
- **WHEN:** Manufacturing and installation of hidden-seam instrument panel covers over passenger frontal air bags (2022–2023 Chevrolet Bolt EV).
- **WHY:** Without the scored underside perforation seam, the inflating passenger frontal air bag cannot cleanly rupture the instrument panel substrate along its designed tear path, obstructing or misdirecting deployment in a crash.
- **PROOF:** NHTSA Recall 23V567000 (GM N232414710): 2022–2023 Chevrolet Bolt EV instrument panel missing passenger air bag perforation. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V567000))

### `AUTO-055` — steering_gearbox_tribology (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assemble a steering gearbox with mis-specified worm-gear spring preload or insufficient/unevenly distributed internal grease.
- **WHEN:** Worm-gear steering gearbox assemblies requiring controlled spring preload and boundary lubrication.
- **WHY:** Incorrect worm-gear spring manufacturing or inadequate grease distribution generates excessive internal sliding friction in the gearbox, causing heavy or sticky steering effort and increasing crash risk.
- **PROOF:** NHTSA Recall 24V744000 (Honda SJS, MJU, QJT, VJV) on 2022-2025 Honda Civic, CR-V, HR-V, and Acura Integra models. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V744000))

### `AUTO-057` — suspension_joint_service_remediation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not merely install or re-torque a front upper control arm ball joint nut onto existing components if the fastener is found loose or missing during inspection; replace the ball joint and knuckle assembly as necessary.
- **WHEN:** During service inspection of 2024 Ford Ranger and 2024-2025 Ford Bronco front suspension assemblies where the upper ball joint nut is loose or missing.
- **WHY:** Operating the front suspension with a loose or missing nut compromises the mating joint between the upper ball joint and the steering knuckle, so nut-only tightening cannot guarantee retention against control arm detachment.
- **PROOF:** NHTSA Recall 24V770000 (Ford Recall 24S64) dealer remedy mandating replacement of the ball joint and knuckle assembly as necessary whenever the ball joint fastener is found loose or missing. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V770000))

### `AUTO-066` — wiper_system_service_remediation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Never remediate a loosened windshield wiper arm nut by merely re-torquing the nut without inspecting and replacing damaged mating wiper components.
- **WHEN:** Servicing 2022-2023 Lucid Air vehicles after wiper arm nuts have loosened in operation.
- **WHY:** Relative motion after nut loosening can damage mating wiper arm/drive parts; re-tightening a nut over damaged interfaces fails to restore reliable clamp load and allows repeat wiper failure.
- **PROOF:** NHTSA Recall 23V521000 (Lucid recall SR-23-02-0): Remedy explicitly instructs Lucid Service Centers to inspect, tighten the wiper arm nuts, and replace damaged parts as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V521000))

### `AUTO-099` — automotive_voltage_drop_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER attempt to diagnose high-resistance starting or charging cables with a voltmeter on an unloaded static circuit without energizing a load such as the high-beam headlights.
- **WHEN:** When testing power or ground path integrity between under-hood jump studs and a hidden battery (such as inside a fender liner) on a slow-crank complaint.
- **WHY:** An unloaded conductor or corroded connection shows near-zero potential difference on a voltmeter because no current is flowing; only under electrical load does circuit resistance produce a measurable voltage drop across the fault.
- **PROOF:** South Main Auto LLC ('Another Lesson In Voltage Drop - Don't Skip The Basics!') on a 2008 Dodge Avenger 3.5L with intermittent slow crank, turning on the high beams to load the circuit while measuring voltage across the under-hood jump studs. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-103` — automotive_electrical_resistance_testing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pass or condemn an automotive electrical component from a raw ohmmeter resistance reading without matching the component's temperature to the repair manual's test specification.
- **WHEN:** When measuring component resistance in ohms across automotive coils, solenoids, actuators, or sensors during electrical diagnostics.
- **WHY:** Electrical resistance changes substantially as components heat up or cool down, so testing outside the repair manual's specified temperature yields deceptive ohm readings that cause false passes or false replacements.
- **PROOF:** The Car Care Nut ('Learn How to Diagnose and Fix Car Electrical Problems Series | Part 1') explaining from Toyota and Lexus repair experience that resistance checks confuse mechanics because manuals specify ohms at a specific temperature. ([source](https://www.youtube.com/watch?v=CGEd3SMsoLE))

### `AUTO-105` — engine_compression_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely on an audible by-ear cranking cadence check to clear engine compression on a V-engine; disable all fuel injectors and run a scan-tool cranking speed variation (relative compression) test.
- **WHEN:** When diagnosing multi-cylinder or whole-bank misfires on a V-configuration engine (such as a Honda 3.5L V6 or Ford Ranger V6) that cranks evenly without an obvious lope.
- **WHY:** If an entire cylinder bank loses compression simultaneously on an alternating-bank firing order (every other cylinder, e.g., 4-5-6 in 1-4-2-5-3-6), the engine spins uniformly fast with no individual low-cylinder hitch, deceiving the human ear.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') recounting getting burned by ear on a dead-bank Ford Ranger and showing on a 2015 Honda Pilot 3.5L that disabling injectors and running cranking speed variation exposes bank-wide compression issues. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-110` — variable_cylinder_management_triage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT condemn the PCM, wiring harness, or mechanical valvetrain when a rocker-arm oil pressure switch reads active at startup without unplugging the switch connector first.
- **WHEN:** When scan-tool live data shows a front or rear rocker-arm oil pressure switch turning on the instant oil pressure builds at startup while VPS should be off.
- **WHY:** Leaving the switch plugged in blurs electrical shorts with hydraulic leaks; unplugging it immediately proves whether the switch/wiring is shorted or whether a leaking spool solenoid is actually sending oil pressure to the switch.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') unplugging the front and rear rocker-arm oil pressure switches on a 2015 Honda Pilot 3.5L while watching live PIDs to prove the switch was seeing real unintended oil pressure rather than an electrical short. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-111` — interference_engine_road_testing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER aggressively rev a high-mileage interference engine past VTEC engagement during post-repair verification without confirming whether the ~100,000-mile timing belt service has been performed.
- **WHEN:** When performing high-RPM verification on a customer interference engine past its ~100,000-mile belt interval (such as a 127k-mile Honda 3.5L V6) with unverified service records.
- **WHY:** High-RPM snap revs stress an overdue, aged timing belt; if the belt snaps or jumps teeth on an interference engine, pistons strike open valves and destroy the cylinder heads during a routine check.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') backing off the throttle immediately upon hearing VTEC on a 127k-mile 2015 Honda Pilot 3.5L because the 100K timing belt replacement history was unknown. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-119` — fuel_pump_circuit_isolation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER replace an engine control module for a dead fuel pump before jumpering the relay load side and testing the control circuit with a wiring diagram and scan tool.
- **WHEN:** A vehicle cranks without priming the fuel pump and previous parts-swappers suspect a bad ECM.
- **WHY:** Bypassing the fuel pump relay immediately proves whether the pump, load wiring, and engine run systems work; skipping this load-vs-control isolation with a wiring diagram and bidirectional scan tool leads to condemning healthy ECMs over a missing power-side or ground-side relay command.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L where prior mechanics tried multiple brain boxes: used a rocker-switch relay bypass to start and run the engine on the original ECM, proving the load side worked and isolating the fault to the relay control circuit. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-121` — battery_terminal_electrical_triage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT perform ECM or fuel-pump control diagnostics on a dead battery with a stripped, spinning side-post negative terminal without stabilizing voltage first.
- **WHEN:** A no-start vehicle arrives with discharged batteries and a stripped negative cable terminal that spins without tightening.
- **WHY:** Low battery state of charge combined with an unseated spinning negative terminal causes erratic voltage drops and poor ground reference under load, triggering misleading ECM and relay behavior that masks the primary circuit fault.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L: connected a battery maintainer and jump pack after finding dead batteries and a right-side negative terminal spinning freely in circles before plugging in his scan tool. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-122` — catalytic_converter_o2_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pronounce a catalytic converter healthy solely because the downstream O2 sensor holds steady at 600-800 mV while idling or revving with no load in the bay.
- **WHEN:** Evaluating P0420 or P0430 catalyst efficiency codes using live scan-tool oxygen sensor waveforms while parked in the service bay.
- **WHY:** A borderline catalyst can retain enough residual oxygen storage to smooth out light, unloaded bay exhaust pulses and hold a flat downstream trace, only to be overwhelmed by extra fuel and airflow under road load and re-trigger P0420/P0430.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander with P0430: warned viewers not to be tricked by a steady downstream O2 trace sitting in the bay with no load, noting converters frequently fail once driven down the road under extra fuel and air. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-123` — catalytic_converter_poisoning (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume a catalytic converter is intact just because exhaust flow is unrestricted and the converter is not physically plugged or overheated.
- **WHEN:** Checking P0420/P0430 codes on an engine with a history of burning antifreeze or engine oil, such as after cylinder head repairs.
- **WHY:** Coolant and oil contamination chemically poison the catalyst washcoat without melting or clogging the substrate; the exhaust flows freely with no plugging symptoms while oxygen-storage capacity drops to zero and triggers catalyst efficiency codes.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander after cylinder head replacement: showed the Bank 2 converter never plugged up at all yet was chemically trashed by prior antifreeze and oil consumption, causing downstream O2 to mirror upstream switching. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-125` — starting_charging_voltage_drop (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER replace a starter or battery—or stop at a 20 mA parasitic draw check—for an intermittent slow crank without performing a loaded voltage-drop test.
- **WHEN:** A vehicle complains of intermittent slow cranking needing occasional jump packs despite a new battery, new starter, and low (~20 mA) parasitic draw.
- **WHY:** Resistance in cables, fuses, relays, terminals, or grounds only produces a voltage drop when current flows; swapping healthy starters and batteries or hunting tiny overnight draws leaves the high-resistance path untouched and the slow crank unresolved.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L slow crank: after another shop replaced the starter and battery and cleaned a top ground wire, he confirmed only ~20 mA parasitic draw and diagnosed the true fault via loaded voltage-drop testing. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-126` — electrical_circuit_testing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT test for voltage drop across a battery cable, ground, or starter feed circuit with all electrical loads switched off.
- **WHEN:** Measuring potential difference between two same-polarity points (such as negative jump post to negative battery post) to isolate hidden circuit resistance.
- **WHY:** A voltmeter reads zero volts across even a badly corroded wire, loose terminal, or failing connection when zero current flows; an active electrical load such as high-beam headlights is mandatory to force current through the resistance and make the voltage drop measurable.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L: connected voltmeter leads across the remote battery studs and deliberately turned on the high-beam headlights as an initial load to expose the voltage loss in the circuit. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-127` — remote_battery_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a healthy 12.48 V reading across remote under-hood jump studs means full cranking voltage is available on a fender-liner battery vehicle.
- **WHEN:** Checking battery voltage at accessible under-hood jump posts on vehicles with hidden battery locations such as a 2008 Dodge Avenger.
- **WHY:** Open-circuit voltage at remote studs only measures static potential without current flow; it completely masks resistance along the buried positive and negative cables, connections, and terminals that collapses voltage the moment cranking load hits.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L with the battery buried in the fender liner: measured 12.48 V across the remote under-hood studs and demonstrated that hidden cables and connections between the battery and studs still drop voltage as soon as high beams draw current. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-133` — ev_hv_glove_recertification (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT use Class 0 (1,000V AC) insulating gloves more than 6 months after opening the box or if unopened over 1 year past test date.
- **WHEN:** Selecting Class 0 linesman rubber gloves for hybrid or EV high-voltage testing and service.
- **WHY:** Once unsealed and exposed to atmospheric air, rubber insulating gloves lose guaranteed dielectric integrity within 6 months (and 12 months on the shelf), risking silent current leakage through aged rubber at 400V-1,000V.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', comparing Salisbury Class 0 glove box shelf dates (9/16 and 6/17) against the 6-month opened-use recertification clock. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-138` — ev_hv_leather_glove_contamination (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT keep wearing dirty, grease-contaminated leather outer protector gloves over Class 0 rubber gloves without cleaning them.
- **WHEN:** Reusing leather over-gloves across multiple hybrid and EV high-voltage service procedures.
- **WHY:** As leather protector gloves absorb shop dirt, oil, and moisture, the outer surface becomes electrically conductive, creating a surface tracking path across the glove that compromises the electrical isolation barrier.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', pointing to used classroom leather outer gloves and warning that accumulated dirt turns the outer leather itself conductive. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-143` — tesla_ancillary_bay_contactors (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume terminals inside an opened Tesla Model 3/Y ancillary bay are de-energized just because the main contactors are open.
- **WHEN:** Measuring voltage or servicing components inside the Model 3/Y ancillary bay with the HV system shut down.
- **WHY:** Because the positive and negative contactors are normally open, probing across the downstream contactor side reads 0 volts, lulling technicians into complacency while the upstream battery studs under the terminal covers remain live at ~400V DC.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', showing 0V on the switched side of the normally-open contactors vs. live ~400V DC between the battery module positive and negative studs under their covers. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-148` — tesla_hv_deenergization_sequence (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT remove the ancillary bay cover or service the VC front connectors on a Tesla Model 3 or Model Y before disconnecting the 12V/16V low-voltage battery as part of the HV disabling procedure.
- **WHEN:** Preparing to remove the front ancillary bay cover or unplug any of the six connectors under the VC front protective shield on a Tesla Model 3 or Model Y.
- **WHY:** Low-voltage battery disconnection is a required step of the HV disabling procedure before exposing VC front; leaving the 12V or 16V battery live keeps contactor logic and high-current DC-to-DC power distribution energized while unshielding the six VC front harnesses.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" notes on both the 2022 Model Y (16V battery) and Model 3 (12V lead-acid battery) that the low-voltage battery is disconnected as part of the high-voltage disabling procedure to remove the ancillary bay cover and access VC front. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-152` — hv_cable_emi_shield_handling (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT treat orange Tesla high-voltage cables as single-conductor insulated wires when stripping jackets, inspecting chaffing, or repairing cable ends.
- **WHEN:** Inspecting outer jacket abrasion or repairing terminations along the 74 feet (22.56 m) of orange HV cabling on a Tesla Model S.
- **WHY:** Directly beneath the outer orange jacket lies a metallic EMI shield bonded to chassis/12V ground at the cable ends; nicking through into the inner insulation or bridging the shield to the HV core creates a direct HV-to-chassis isolation fault and arc hazard.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" cuts open a Model S orange HV cable to reveal an inner 50 mm² copper core, inner insulation, an outer conductive EMI shield layer terminated to chassis/12V ground, and an outer jacket. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-165` — hv_battery_junction_block_assembly (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER handle the junction block bus terminals or main positive/negative output leads as de-energized once the high-voltage junction block is installed on the cell stacks.
- **WHEN:** During battery pack reassembly as soon as the high-voltage junction block is installed and stack 2 is bridged to stack 3 before the ECUs or cover are fitted.
- **WHY:** Even with the internal low-voltage harness, voltage sensing computer, and battery ECU still uninstalled, seating the junction block completes the full 96-cell series string across all four stacks, immediately energizing the positive and negative terminals to ~355V DC nominal (and higher when charged).
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 4) demonstrating that seating the junction block finishes connecting all four cell stacks in series (stack 2 through the junction block to stack 3), putting ~355V nominal (up to ~4.05V per cell when fully charged) across the overall positive and negative terminals. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-167` — hv_multimeter_cat_rating (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use a digital multimeter marked only with a 1,000V rating and a lightning symbol that lacks an explicit CAT III (Category III) rating on hybrid or EV high-voltage systems.
- **WHEN:** When probing voltage or verifying high-voltage system disablement on a hybrid or electric vehicle carrying 300V DC at rest up to 500V DC with the engine running.
- **WHY:** A meter displaying only a 1,000V terminal rating without Category III certification lacks the internal insulation required to endure an extended connection to a high-energy automotive HV bus, creating an internal breakdown and arc hazard in the technician's hand.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) contrasting a 1,000V meter showing only a lightning bolt against a CAT III 1,000V meter required for safe extended connections to 300V–500V DC hybrid/EV systems. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-180` — motorcycle_countersteering_dynamics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER turn the handlebars toward the inside of a turn once above low walking or parking speed (e.g., around 40 km/h versus 15 km/h).
- **WHEN:** Initiating a corner, lane change, or emergency swerve on an inline two-wheeled motorcycle at road speeds.
- **WHY:** Direct steering at speed pulls the tires inward beneath the bike's mass, tipping the motorcycle into a lean in the opposite direction while centripetal force throws the chassis outward, driving you off-line or into a highside.
- **PROOF:** Chaos Causes on-bike countersteering test comparing 15 km/h left bar turn (bike goes left) against 40 km/h left bar turn (bike immediately leans and turns right). ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-182` — motorcycle_vehicle_dynamics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER attempt to countersteer a trike, sidecar rig, or three-wheeled Can-Am vehicle at speed as if it were an inline two-wheeler.
- **WHEN:** Transitioning from a two-wheeled motorcycle to operating a trike, sidecar outfit, or reverse-trike on public roads.
- **WHY:** Countersteering only works on inline two-wheeled machines that must lean to balance centripetal force; non-leaning three-wheelers steer directly like cars, so pushing opposite the turn drives the vehicle straight into the wrong direction.
- **PROOF:** Chaos Causes countersteering physics breakdown explicitly excluding trikes, sidecar motorcycles, and Can-Am three-wheelers from two-wheel countersteering behavior. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-186` — motorcycle_traction_recovery (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER lean further inward or stay neutral when the tires lose lateral grip and start sliding mid-corner.
- **WHEN:** Experiencing sudden front or rear tire traction loss while leaned over in a corner.
- **WHY:** Once lateral friction disappears, inward lean leaves gravity unopposed and accelerates the bike straight into the ground; shifting mass outward (counterleaning or extending the outside leg) is required to arrest the fall and save the slide.
- **PROOF:** FortNine slide-recovery physics explanation citing MotoGP riders extending their outside leg to shift center of mass outward when grip vanishes, because leaning inward slams the rider down faster. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-188` — motorcycle_lean_angle_limits (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT keep forcing the motorcycle itself to lean further over once you are approaching the edge of the tire's contact patch at high corner speed.
- **WHEN:** Carving fast U-shaped corners near maximum tire grip where higher centripetal force is required.
- **WHY:** Leaning only the chassis past the tire's shoulder profile runs out of contact patch and triggers an immediate lowside; hanging your body inward shifts the combined center of mass inward for more leverage without exceeding the tire's lean limit.
- **PROOF:** FortNine cornering dynamics breakdown explaining why MotoGP riders hang their bodies inward on U-shaped corners—to move center of gravity inward without running out of tire edge. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-200` — used_car_disclosure_law (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER display an inaccurate, missing, or English-only (for Spanish-negotiated deals) Buyers Guide window sticker on any used vehicle once selling 5+ used cars per year.
- **WHEN:** When merchandising used vehicles on retail lots, consignment floors, or bilingual digital/in-person F&I desks.
- **WHY:** Dealers assume boilerplate "As Is" clauses in the final bill of sale control warranty liability. Under 16 CFR Part 455, the window Buyers Guide is incorporated into the contract and legally overrides any conflicting contract terms; failing to match state warranty bans or provide Spanish guides triggers FTC penalties and strict repair liability.
- **PROOF:** FTC Used Car Rule (16 CFR Part 455): applies to dealers selling >=5 used vehicles in 12 months (including consignment and public consumer auctions), mandates Spanish Buyers Guides for Spanish-conducted sales, and makes Buyers Guide terms override contrary sales-contract language. ([source](https://www.ftc.gov/legal-library/browse/rules/used-car-rule))

### `AUTO-028` — friction_braking_hardware (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT equip primary high-energy front axles with enclosed drum brakes where vented disc brakes are required to reject braking heat.
- **WHEN:** Front-axle vehicle braking systems subjected to repeated high-speed deceleration or sustained steep-hill braking loads.
- **WHY:** Drum brake enclosures trap heat around the shoes and drum surface, whereas disc rotors and pads vent heat directly to airflow; trapped heat drives earlier thermal fade and loss of braking torque.
- **PROOF:** Industry-wide replacement of front drum brakes with front disc brakes on modern vehicles due to drum brakes' higher susceptibility to brake fade. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-051` — reciprocating_engine_mechanics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow a volume of liquid exceeding the minimum cylinder clearance volume at top dead center to enter a reciprocating internal combustion engine cylinder.
- **WHEN:** Reciprocating internal combustion engines (or any gas-compressing piston device) during the compression stroke when liquid enters the combustion chamber above end-of-stroke clearance volume.
- **WHY:** Because liquids are incompressible, the rising piston physically hits a solid fluid barrier before completing its stroke, stalling rotation and inducing catastrophic mechanical failure.
- **PROOF:** Physical hydrolock (hydrostatic/hydraulic lock) failure mechanism in reciprocating gas-compression internal combustion engines. ([source](https://en.wikipedia.org/wiki/Hydrolock))

### `AUTO-054` — spark_ignition_combustion (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT allow pockets of air/fuel mixture in a spark-ignition cylinder to explode outside the normal spark-plug flame front or shift peak combustion away from optimal stroke timing.
- **WHEN:** Four-stroke spark-ignition internal combustion engines operating under cylinder pressure/thermal conditions where unburned end-gas auto-ignites before flame-front arrival.
- **WHY:** Off-schedule detonation creates supersonic shock waves (audible metallic pinging) and extreme cylinder pressure spikes outside the optimal piston-stroke window, hammering and destroying internal engine components.
- **PROOF:** Investigated by Lodge Brothers (November 1914) in motorcycles and Harry Ricardo (1916–1919) in aircraft engine failure studies on spark knock/detonation. ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-058` — thermal_electrical_feedback (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT permit temperature rise to outpace heat rejection in exothermic chemical systems or electrical circuits where heating increases current flow and power dissipation.
- **WHEN:** Chemical or electrical systems where elevated temperature accelerates reaction rates or increases current flow and I²R/power dissipation beyond cooling capacity.
- **WHY:** Each temperature increment drives greater exothermic energy release or electrical power dissipation, locking the system into uncontrolled positive feedback that escalates to destructive failure.
- **PROOF:** Universal positive-feedback thermal runaway mechanism governing chemical exothermic reactions and electrical current/power-dissipation failures. ([source](https://en.wikipedia.org/wiki/Thermal_runaway))

### `AUTO-065` — vehicle_electrical_safety (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER design an ignition switch assembly that can slip out of the run position while the vehicle is in motion and cut power to airbag deployment circuits.
- **WHEN:** Vehicles in motion where mechanical vibration, key-ring torque, or switch detent weakness rotates the ignition switch out of the run state.
- **WHY:** Turning off the ignition switch shuts down the engine mid-drive and simultaneously de-energizes or disables the airbag deployment system, leaving occupants unshielded during the resulting crash.
- **PROOF:** 2014 General Motors ignition switch recalls (~800,000 small cars initially, expanding to ~30 million vehicles worldwide and compensation for 124 deaths). ([source](https://en.wikipedia.org/wiki/General_Motors_ignition_switch_recalls))

### `AUTO-024` — exhaust_toxicology (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT allow CO exposure to exceed 25 mL/m³ (8-hour TWA) or blood COHb to exceed 15%, and NEVER terminate 100% oxygen therapy before symptoms resolve and HbCO falls below 3% (nonsmokers) or 10% (smokers).
- **WHEN:** Occupational exposure monitoring and clinical management of suspected or confirmed carbon monoxide poisoning.
- **WHY:** Above 15% COHb toxicity is consistently observed (30% is severe; arrhythmias, seizures, loss of consciousness, or death occur), and premature cessation of 100% oxygen leaves persistent carboxyhemoglobin impairing cellular respiration.
- **PROOF:** Clinical and occupational toxicology limits (TLV-TWA 25 mL/m³, FDA 14% COHb clinical cap, 15% toxicity threshold, 30% severe poisoning, and 3%/10% HbCO discharge criteria). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning))

### `AUTO-029` — friction_braking_thermodynamics (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER sustain continuous or repeated friction braking down long, steep descents or across consecutive high-speed stops without cooling margin.
- **WHEN:** High-load, high-speed, or prolonged steep-grade descents using friction braking systems.
- **WHY:** Cumulative thermal energy cannot dissipate quickly enough, overheating braking surfaces and inducing friction fade, mechanical distortion/fade, or brake fluid fade, sharply reducing stopping power.
- **PROOF:** Documented across automobiles, trucks, motorcycles, airplanes, and bicycles experiencing friction fade, mechanical fade, or fluid fade under sustained downhill or high-speed braking. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-030` — fuel_delivery_thermodynamics (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER continue using winter-blend gasoline during hot summer weather.
- **WHEN:** Warm ambient summer temperatures in gasoline-fueled vehicles loaded with winter-grade fuel formulated with lower viscosity and a lower boiling threshold for cold starts.
- **WHY:** Lower-boiling-point winter fuel flashes from liquid to vapor inside fuel lines or the fuel pump, disrupting pump suction/feed pressure to the carburetor or fuel injection system and causing power loss, stalling, and hard hot-restarts.
- **PROOF:** Empirical vapor-lock stalling failures in gasoline internal combustion engines operated in summer on winter-formulated low-boiling-threshold fuel. ([source](https://en.wikipedia.org/wiki/Vapor_lock))

## Tier A — Empirical Failure Modes & Postmortems (37)

### `AUTO-185` — motorcycle_body_position_counterlean (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER hang your body off to the inside of a turn during tight low-speed maneuvers or rapid side-to-side pivots.
- **WHEN:** Performing tight low-speed turns, rapid chicanes, or late-braking V-shaped corner pivots on street, dirt, or supermoto bikes.
- **WHY:** Moving a rider's heavy torso from one extreme side to the other is slow and destabilizing, slowing direction changes and upsetting slow-speed balance compared to keeping the torso upright while leaning the bike underneath.
- **PROOF:** FortNine analysis of supermoto/dirt pivots and retired police instructor/crash investigator demonstration showing counterbalance keeps the torso stationary for rapid V-shaped direction changes and tight low-speed equilibrium. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-067` — combustion_diagnostics (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER conflate engine knocking (detonation) with pre-ignition during combustion diagnostics, while still guarding against pre-ignition triggering detonation.
- **WHEN:** Troubleshooting abnormal combustion in spark-ignition internal combustion engines.
- **WHY:** Pre-ignition (ignition before the spark event) and knocking (uncontrolled end-gas explosion outside the flame front) are distinct phenomena; misidentifying one misses the root cause, though early pre-ignition can escalate cylinder heat/pressure and trigger subsequent knocking.
- **PROOF:** Combustion physics separation established in spark-ignition engine diagnostics (Lodge Brothers 1914; Harry Ricardo 1916–1919 aircraft engine investigations). ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-072` — compressed_air_rail_induction_limit (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to replace a four-stroke engine intake manifold and throttle butterfly with a high-pressure compressed-air common-rail injector system.
- **WHEN:** When designing or modifying an internal combustion engine operating near a 14.7:1 stoichiometric air-fuel ratio up to high-RPM redline.
- **WHY:** Because stoichiometric combustion requires 14.7x more air than fuel, a 2.0L engine at 80% volumetric efficiency consumes 480 L/min at 600 RPM idle and 4,800 L/min (~170 CFM) at 6,000 RPM, requiring a 3,000-5,000 psi pressure tank and massive onboard air compressor that destroys packaging, weight, and simplicity.
- **PROOF:** Stoichiometric air-flow sizing calculation in Mechanics.SE #35659 (2.0L 4-stroke at 80% VE requiring 0.8L/rev and 4,800 L/min or ~170 CFM at 6,000 RPM) ([source](https://mechanics.stackexchange.com/questions/35659/we-have-fuel-injection-why-not-air-injection))

### `AUTO-073` — turbo_effective_compression_octane_knock (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT run lower-octane fuel in a turbocharged engine based on static compression ratio or effective compression ratio rules of thumb.
- **WHEN:** When tuning or fueling a forced-induction (turbocharged) engine where boost pressure and intake air temperature elevate cylinder charge heat.
- **WHY:** Detonation (premature ignition) is governed by end-of-compression gas temperature rather than geometric volume alone; under roughly constant-entropy compression (PV = nRT, heat capacity ratio ~1.3), compression multiplies Kelvin temperature (~2x at 10:1) on top of elevated boosted intake air temperatures, making effective compression ratios misleading and causing knock.
- **PROOF:** Ideal-gas and constant-entropy compression temperature analysis in Mechanics.SE #498 (explaining why boosted setups cannot safely rely on effective-compression approximations to use low-octane gas) ([source](https://mechanics.stackexchange.com/questions/498/static-vs-effective-compression-why-does-higher-effective-compression-not-requ))

### `AUTO-145` — tesla_pcs_vs_dcfc_routing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT diagnose Tesla DC Supercharger fast-charging failures by inspecting the Power Conversion System (PCS) AC-to-DC circuit.
- **WHEN:** Troubleshooting a Tesla Model 3 or Model Y that charges on AC Level 1/2 but fails DC fast charging, or vice versa.
- **WHY:** The PCS only rectifies AC Level 1/2 wall power into DC for the HV battery; DC fast charging bypasses the PCS completely and routes external DC directly through two dedicated DC fast-charge contactors in the ancillary bay.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', distinguishing the PCS (AC Level 1/2 to DC conversion) from the two dedicated DC fast-charge contactors that route Supercharger DC directly to the pack. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-146` — tesla_lv_architecture_variants (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect a uniform 14V DC-DC output or identical ground bar hardware across Tesla Model 3 and Model Y low-voltage systems.
- **WHEN:** Measuring low-voltage charging output and inspecting the ground stud at the passenger-side ancillary bay on Model 3 vs. Model Y.
- **WHY:** Lead-acid Model 3 systems output 13V to nearly 15V depending on battery state of charge through a solid chassis ground bar, whereas 16V lithium Model Y systems (e.g., 2022 Performance) hold a nearly constant 15.5V output via a braided ground strap and heavy aluminum cable.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', contrasting the Model 3 lead-acid 13-15V output and solid ground bar against the 2022 Model Y 16V system's constant 15.5V output, braided ground strap, and aluminum positive cable. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-147` — tesla_low_voltage_dc_dc_diagnostics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the DC-to-DC converter output wire connects directly to the 12V or 16V low-voltage battery posts on a Tesla Model 3 or Model Y.
- **WHEN:** Diagnosing low-voltage charging faults, voltage drops, or power distribution losses between the rear Power Conversion System (PCS) and the frunk battery on Model 3/Y.
- **WHY:** The DC-to-DC converter output from the PCS routes into the Front Vehicle Controller (VC front) behind the frunk battery, which distributes low-voltage power to downstream controllers and loads; probing only at the low-voltage battery for a direct converter feed misleads technicians away from VC front connector or internal distribution faults.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" demonstrates on Model 3/Y that the PCS DC-to-DC converter output feeds directly into the Front Vehicle Controller (VC front) rather than connecting to the low-voltage battery. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-150` — tesla_e_fuse_controller_diagnostics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT waste diagnostic time hunting for replaceable blade fuses when an HVAC, dashboard, seat, or door circuit loses power on a Tesla Model 3 or Model Y.
- **WHEN:** Troubleshooting a dead 12V/16V power feed to right-side cabin loads, HVAC, front seat, or body harnesses on a Tesla Model 3 or Model Y.
- **WHY:** Power protection is implemented via solid-state electronic fuses (e-fuses) on internal zone-controller circuit boards like VC right (fed by VC front with its own frunk chassis ground), so there are no removable physical fuses to inspect or replace.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" opens the right-front kick-panel Vehicle Controller Right (VC right) and shows soldered electronic fuses (e-fuses) on the PCB for HVAC, dashboard, front seat, front door, and body connectors. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-178` — motorcycle_airbag_certification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume an electronic airbag cannot be evaluated on EN1621-4 impact attenuation before EN1621-5 takes effect.
- **WHEN:** Assessing electronic motorcycle airbags sold under PPE rules when vendors claim EN1621-4 applies only to mechanical deployment.
- **WHY:** While EN1621-4 formally covers mechanical triggering until EN1621-5 arrives, top manufacturers still test electronic bladders to EN1621-4 impact requirements; dismissing those numbers leaves buyers blind to actual bladder attenuation.
- **PROOF:** Bennetts BikeSocial review noting Alpinestars Tech-Air 3 and Dainese electronic airbags use EN1621-4 impact attenuation protocols to meet PPE legislation and enable buyer comparison ahead of EN1621-5. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-191` — subprime_auto_powerbooking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite dealer-submitted subprime auto collateral values from unverified trim/option sheets susceptible to dealer powerbooking
- **WHEN:** Ingesting dealer-originated indirect auto loan applications and setting advance-rate caps against book collateral values
- **WHY:** Automated LOS engines price LTV against dealer-entered trim options rather than VIN-decoded factory build sheets; every phantom option inflates Day-1 advance rates above wholesale value and structurally compounds repo loss severity upon default.
- **PROOF:** AFSA / CFPB powerbooking analyses: dealers falsely add leather seats, navigation, or premium packages to inflate valuation inputs, driving higher LTV advance rates and approvals on stripped vehicles whose true auction recovery collapses on repo. ([source](https://afsaonline.org/2023/10/26/afsa-corrects-cfpbs-misconceptions-on-powerbooking/))

### `AUTO-199` — fi_chargeback_mechanics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER subsidize front-end vehicle pricing with F&I rate-markup reserves or aftermarket product commissions without reserving for 90-day refinance chargebacks.
- **WHEN:** When modeling blended front-end and back-end gross profit per unit (GPPU) for retail auto sales.
- **WHY:** Dealers often accept zero or negative front-end metal margin assuming F&I interest markups and GAP/warranty attach will recover profit. Because consumer auto loans lack prepayment penalties, rate-shocked buyers immediately refinance at credit unions within 90 days, triggering 100% reserve clawbacks that retroactively turn closed deals into cash losses.
- **PROOF:** Dealership F&I lender participation structures (Dealership FI Bootcamp): when borrowers pay off or refinance a retail installment loan within the typical 90-day / 3-payment window, lenders claw back 100% of the dealer finance reserve and trigger pro-rata GAP/service-contract commission chargebacks. ([source](https://dealershipfibootcamp.com/fi-chargebacks/))

### `AUTO-070` — new_engine_break_in_oil_debris (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT skip early break-in oil changes or hold steady highway cruising speeds continuously under the belief that modern engines need zero break-in.
- **WHEN:** During the first 1,500 to 3,000 miles of a brand-new car or freshly rebuilt engine before transitioning to normal service intervals.
- **WHY:** A new engine sheds metallic wear particles during initial operation, so leaving the initial oil fill until a standard interval keeps metal debris circulating through bearings and bores; additionally, failing to vary RPMs and follow manufacturer break-in instructions risks voiding factory warranty coverage if engine issues develop.
- **PROOF:** Engine-builder break-in schedule in Mechanics.SE #1856 (dyno break-in followed by progressive oil changes at 500, 1,000, and 1,500 miles due to initial metal shedding) ([source](https://mechanics.stackexchange.com/questions/1856/is-it-necessary-to-burn-in-or-break-in-a-new-car))

### `AUTO-076` — in_tank_fuel_pump_low_fuel_overheat (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER allow a vehicle with an in-tank fuel pump to operate or idle unattended down to near-empty fuel levels.
- **WHEN:** When operating or forgetting a running/idling vehicle with a submerged in-tank electric fuel pump until fuel level becomes very low.
- **WHY:** Many in-tank fuel pumps rely on surrounding liquid fuel in the tank as their cooling medium; running the tank very low deprives the pump of cooling, causing the pump to overheat and lose output capacity, which produces insufficient fuel pressure especially under high-RPM demand.
- **PROOF:** 2008 Ford Focus 14-hour accidental idling assessment in Mechanics.SE #79516 (in-tank fuel pump overheating on low fuel causing high-RPM fuel pressure drop) ([source](https://mechanics.stackexchange.com/questions/79516/accidentally-left-car-idling-for-14-hours-what-are-possible-consequences-from-t))

### `AUTO-078` — stored_car_stationary_idling_maintenance (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on periodic stationary idling in a parking lot as a substitute for actually driving a seldom-used vehicle.
- **WHEN:** When maintaining a stored or infrequently driven vehicle by starting it only to idle for ~30 minutes every few weeks.
- **WHY:** Stationary idling leaves the tires resting on a single contact patch without rolling—failing to keep the tires circular—and fails to exercise vehicle systems and charge the battery as effectively as taking the car for a roughly 20-minute drive once per week.
- **PROOF:** 2008 Ford Focus periodic-idling maintenance critique in Mechanics.SE #79516 (stationary idling failing to keep tires circular or substitute for a 20-minute weekly drive) ([source](https://mechanics.stackexchange.com/questions/79516/accidentally-left-car-idling-for-14-hours-what-are-possible-consequences-from-t))

### `AUTO-100` — starting_system_triage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER condemn a starter, replace a battery, or chase an overnight parasitic draw on an intermittent slow-crank complaint before checking voltage drop across the power and ground paths.
- **WHEN:** When a vehicle exhibits intermittent slow cranking requiring occasional jump-starts and resting parasitic draw tests normal around 20 mA.
- **WHY:** A ~20 mA quiescent draw will not drain a battery overnight, so swapping starters or batteries and cleaning one visible ground wastes money while leaving high resistance in cables, connections, relays, or switches unresolved.
- **PROOF:** South Main Auto LLC ('Another Lesson In Voltage Drop - Don't Skip The Basics!') where another shop replaced the starter and battery and cleaned a ground on a 2008 Dodge Avenger 3.5L, yet slow cranking persisted with only ~20 mA draw. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-102` — obd2_scan_tool_interpretation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER treat three displayed OBD-II trouble codes as three separate vehicle failures without checking whether they are merely Pending, Current, and History entries of the exact same code.
- **WHEN:** When pulling OBD-II diagnostic trouble codes on a rough-running vehicle with an illuminated check engine light.
- **WHY:** Scan tools often display Pending, Current, and History statuses as separate line items for one single DTC (such as a single-cylinder misfire), misleading inexperienced technicians into hunting multiple non-existent faults.
- **PROOF:** Car Wizard ('Advanced Diagnostic Tips from the CAR WIZARD: Tips 1-5') scanning a shaking 2005 Toyota RAV4 with an Autel MS-908S and pointing out that three listed codes were all the same cylinder 1 misfire across pending, current, and history. ([source](https://www.youtube.com/watch?v=a8N9nLQYqSM))

### `AUTO-107` — engine_firing_order_verification (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER guess a V-engine's firing order or bank layout from memory (such as assuming 1-2-3-4-5-6) before interpreting cranking sound or bank-level misfire patterns.
- **WHEN:** When analyzing bank-wide misfires or compression cadence on a V6 engine such as the Honda 3.5L.
- **WHY:** Assuming sequential numbering hides alternating-bank firing symmetry (1-4-2-5-3-6), which causes technicians to misinterpret a dead front bank (4-5-6) as uniform compression or mislocate affected cylinders.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') initially guessing 1-2-3-4-5-6 on a 2015 Honda Pilot 3.5L before checking service data, finding 1-4-2-5-3-6, and recognizing cylinders 4-5-6 fire on every other stroke. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-109` — aftermarket_vs_oem_parts_selection (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER install cheap aftermarket spool valves, solenoids, or rocker-arm oil pressure switches on Honda Valve Pause (VPS) or VTEC oil-control assemblies; install genuine Honda OEM parts only.
- **WHEN:** When replacing VPS/VCM or VTEC oil-control solenoids and pressure switches on Honda V6 engines experiencing intermittent check-engine lights or bank deactivation misfires.
- **WHY:** Low-cost aftermarket solenoids suffer from loose pintle wobble, bad machining ridges, and short plunger travel, causing immediate oil bypass on startup that disables an entire cylinder bank and mimics blown engine compression.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') tracing a $6,000 engine-replacement misdiagnosis on a 2015 Honda Pilot 3.5L to a brand-new generic aftermarket VPS solenoid whose ridged pintle leaked oil pressure until smoothed with 320-grit sandpaper and flagged for OEM replacement. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-112` — body_control_lighting_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT condemn bulbs, harnesses, or a European body/footwell lighting module solely from stored 'lamp faulty' trouble codes or dead exterior switch response before running bi-directional active tests.
- **WHEN:** When multiple lights in one tail-light assembly fail together after customer bulb swaps and the footwell/lighting module logs multiple lamp fault codes.
- **WHY:** Data-bus lighting modules like a BMW/Mini Footwell Module log lamp faults and disable normal switched outputs while the bulbs, shared ground (proven by one working lamp in the housing), and module drivers still operate under direct scan-tool actuation.
- **PROOF:** South Main Auto LLC ('Eric O. Makes A Pretty Embarrassing Mistake [part 1]') scanning a Mini Cooper Footwell Module that stored 'right reversing lamp faulty' and 'left side marker lamp faulty' codes yet illuminated the reverse and marker lamps when commanded via active test. ([source](https://www.youtube.com/watch?v=pi0vh2uJEsE))

### `AUTO-113` — second_opinion_engine_condemnation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER quote a used engine replacement—or throw ignition coils first—on a Honda V6 with bank misfires and VPS codes before running relative compression, checking live VPS PIDs, and checking OEM service bulletins.
- **WHEN:** When a vehicle presents with P0300/multi-cylinder misfires alongside Valve Pause System codes and a prior history of intermittent check-engine lights that cleared on key restarts.
- **WHY:** Failing oil pressure switches (addressed by OEM color-coded switch and O-ring bulletins) and stuck VPS solenoids erratically drop cylinders and reset on key cycles until failing permanently, causing shops that skip basic tests to prescribe unnecessary $6,000 engine swaps.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') overturning a $6,000 engine quote on a 2015 Honda Pilot 3.5L where another shop threw ignition coils and blamed low compression instead of tracing the VPS solenoid and color-coded oil pressure switch/O-ring TSB. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-114` — intermittent_nostart_triage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER unload an intermittent crank-no-start vehicle from a tow truck before trying to start it right on the flatbed.
- **WHEN:** A towed vehicle with an intermittent stall or crank-no-start history arrives at the shop for diagnosis.
- **WHY:** Moving, tilting, and unloading or pushing a dead vehicle off a tow truck frequently restores a flaky connection or resets the fault temporarily, causing the car to fire up in the bay and erasing the active broken state needed for diagnosis.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2009 Dodge Challenger intermittent stall: insisted on cranking it before unloading the tow truck because cars routinely come back to life as soon as they come off the truck. ([source](https://www.youtube.com/watch?v=bh2SVH1xmVs))

### `AUTO-115` — crank_nostart_fuel_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT lock onto the fuel pump circuit just because you fail to hear the pump run when immediately re-cranking a car that stalled at idle.
- **WHEN:** An engine shuts off abruptly at idle as if the key were turned off and fails to restart on immediate cranking.
- **WHY:** Assuming an absent fuel-pump prime sound after an unexpected stall proves a fuel-pump circuit defect can send your diagnostics way off into the weeds, because upstream power, module command, or shutdown faults can inhibit the pump simultaneously.
- **PROOF:** South Main Auto LLC (Eric O.) reflecting on his initial 2009 Dodge Challenger stall diagnosis six months earlier: admitted going off into the weeds chasing the fuel pump circuit simply because he did not hear the pump when cranking right after it shut off on the lift. ([source](https://www.youtube.com/watch?v=bh2SVH1xmVs))

### `AUTO-118` — automotive_relay_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a recently replaced relay or electrical component is known-good simply because it is brand new.
- **WHEN:** Diagnosing a persistent no-start after another technician has already installed a visibly new replacement relay or electrical part.
- **WHY:** A defective-out-of-the-box replacement part leaves the original symptom intact, causing technicians to abandon a valid diagnosis and waste hours swapping expensive control modules.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L fuel-pump no-start: spotted a lone black aftermarket relay among factory gray relays and noted that getting a new bad part throws most technicians for a loop and makes them doubt a correct diagnosis. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-124` — emissions_repair_verification (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER replace a catalytic converter for P0420/P0430 without confirming active 0-1 V upstream O2 switching first and re-verifying steady downstream voltage afterward.
- **WHEN:** Diagnosing a P0420 or P0430 catalyst efficiency code on a warmed-up engine and verifying completion of a converter replacement.
- **WHY:** Skipping pre- and post-repair live O2 sensor waveform verification risks replacing a functional converter for a dead sensor or returning the vehicle with an ineffective replacement converter that still fails to flatten the downstream signal.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander P0430 repair: verified Bank 1 upstream switching vs. steady 600-800 mV downstream and Bank 2 upstream/downstream switching at the same rate before swapping parts, then checked post-install data to verify the new converter worked. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-129` — vvt_cam_timing_diagnostics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT overlook a stored P000A code or mistake an intermittent "big-cam" loping chug on a VVT engine for a routine ignition or fuel misfire.
- **WHEN:** Diagnosing an intermittent heavy loping idle on cold start, in a drive-thru, or after decelerating off an exit ramp on a variable-cam-timing engine without a separate EGR valve.
- **WHY:** Because VVT engines control internal EGR-like scavenging via intake/exhaust valve underlap and overlap, a bank 1 intake cam timing correlation fault (P000A) creates excessive overlap that mimics a stuck-open EGR valve or aggressive aftermarket cam while the other three camshafts operate normally.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2025 Hyundai Palisade 3.8L: heard the customer's phone video of a "big cammed up LS-swapped" chugging idle on cold start and exit ramps, linked it to unintended cam overlap / EGR-like effect, and confirmed a stored P000A bank 1 intake cam correlation code. ([source](https://www.youtube.com/watch?v=xa7wvnEQq4Q))

### `AUTO-135` — ev_hv_glove_storage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT store Class 0 rubber HV gloves folded, wadded up, or exposed to open shop air and sunlight.
- **WHEN:** Putting away high-voltage insulating gloves between EV repair jobs or overnight in the shop.
- **WHY:** Atmospheric ozone and solar UV light rapidly degrade insulating rubber, while folding or wadding creates permanent creases and stress cracks; gloves must stay flat and straight with opposite openings inside their plastic bag and box.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', demonstrating storing Salisbury gloves laid flat and straight with opposite openings inside their plastic bag and box. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-141` — ev_hv_glove_sizing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT buy your exact bare-palm circumference size in Class 0 gloves if you intend to wear cotton inner liner gloves.
- **WHEN:** Measuring your palm circumference (e.g., 10 inches for size 10) to order Class 0 HV gloves for EV work.
- **WHY:** Layering a cotton inner liner and leather outer protector over an exact-fit Class 0 glove makes the fingers too tight to manipulate small bolts, nuts, and sockets; sizing up a half or full size restores usable dexterity.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', advising ordering a half or full size larger than measured palm circumference (e.g., 10 inches for size 10) to fit cotton liners. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-144` — tesla_ancillary_bay_year_variants (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume Tesla Model 3 and Model Y ancillary bays have identical HVC wiring, bolt counts, or PTC heater fuse hardware across model years.
- **WHEN:** Disassembling or diagnosing the HV battery ancillary bay across different Model 3/Y production years.
- **WHY:** Covers vary between 3, 4, or 5 HVC bolts and use different driver-side HVC connectors by year/model, and builds from roughly November 2021 onward switch from a PTC cabin heater to a heat pump, eliminating the PTC HV fuse position entirely.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', comparing a 2018 Model 3 Performance, 2019 Model 3 SR, and 2022 Model Y Performance (3-5 HVC bolts, different driver-side connectors, and Nov 2021+ heat pump removing the PTC fuse). ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-151` — ev_charge_port_adapter_protocol (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT plug a J1772 charging coupler into a Tesla-to-J1772 adapter before inserting the adapter into the Tesla vehicle's charge receptacle first.
- **WHEN:** Connecting a Tesla Model S or compatible Tesla vehicle to a public Level 1 or Level 2 J1772 AC charging station.
- **WHY:** Reversing the plug-in order violates the adapter's stated procedure and disrupts the sequence in which the proximity detection and control pilot pins engage between the J1772 handle, the passive adapter, and the vehicle's onboard charger logic.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" cites the printed instructions on the Tesla J1772 adapter requiring the adapter to be plugged into the car first before connecting the J1772 coupler. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-159` — toyota_phev_battery_tray_stackup_order (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT install the aluminum refrigerant cooler sheets into an empty Toyota RAV4 Prime HV battery tray before laying down both 12V resistive stack heaters underneath them.
- **WHEN:** Reassembling internal thermal components inside an empty resin battery housing for a Toyota RAV4 Prime/PHEV or 2nd-gen Prius Prime.
- **WHY:** Both left and right 12V resistive wire stack heaters sit beneath the aluminum refrigerant cooler sheets at the bottom of the tray; omitting them or reversing the layer stack traps you into tearing back down all four clamped cell stacks and refrigerant sheets to restore battery heating.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" demonstrates rebuilding from an empty tray: the left and right 12V-powered resistive battery stack heaters (each with its own relay) must be installed first before either cooler sheet goes in. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-163` — phev_battery_refrigerant_plumbing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT disassemble the battery pack's internal refrigerant inlet manifold or magnet/expansion valves without first sourcing exact-size replacement O-rings from the OEM parts manual.
- **WHEN:** When tearing down or servicing the internal A/C refrigerant cooling lines, on/off magnet valve, or dual stepper electronic expansion valves inside a Toyota RAV4 Prime PHEV battery pack.
- **WHY:** The inlet manifold uses multiple non-obvious O-ring sizes that are not standard grab-bag fittings and require looking up in the OEM parts manual; opening the assembly without replacements stalls the rebuild or forces reusing flattened O-rings that leak refrigerant.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 3) noting that the refrigerant inlet pipe with its three magnet/electronic expansion valves and two temperature sensors uses numerous O-rings whose exact sizes must be hunted down in the parts manual before disassembly. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-164` — phev_battery_refrigerant_plumbing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT attempt to install the battery pack's refrigerant inlet pipe assembly and outlet pipe assembly sequentially one after the other.
- **WHEN:** When reinstalling the left and right coolant-plate refrigerant lines and front aluminum housing pass-throughs inside a multi-stack PHEV battery pack.
- **WHY:** The inlet pipe (with its magnet and stepper expansion valves) and the dual-side outlet pipes physically intertwine and sit side-by-side through the front aluminum housing; seating one pipe independently blocks clearance for the other and risks kinking aluminum lines or forcing teardown.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 3) showing that the refrigerant inlet and outlet pipes intertwine and must sit next to each other as one combined assembly during reinstallation. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-166` — ev_hv_harness_routing_sequence (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT install the top computer mounting bracket, battery voltage sensing computer, or battery ECU before routing and connecting the internal low-voltage harness and charge cables.
- **WHEN:** When reassembling the upper electronics stack on top of the high-voltage junction block inside a Toyota RAV4 Prime PHEV battery pack.
- **WHY:** The computer bracket bolts directly over the junction block and internal harness routing path; installing the bracket, voltage sensing computer, or battery ECU early blocks access to the sensor, magnet valve, and charge-cable connectors and risks pinched wires or unlatched plugs.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 4) detailing the assembly order where the internal low-voltage harness, charge cable plugs, temperature sensors, pressure sensor, and magnet valves must be connected around/above the junction block before mounting the computer bracket and ECUs. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-181` — motorcycle_steering_input (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely exclusively on shifting body weight to turn a motorcycle at speed instead of deliberate handlebar countersteering input.
- **WHEN:** Executing rapid corner turn-in, mid-corner line tightening, or sudden obstacle avoidance on a motorcycle at speed.
- **WHY:** Leaning torso weight alone without pushing the inside handlebar yields sluggish, delayed lateral drift, leaving the rider fighting the bike and unable to initiate sufficient lean fast enough in an emergency.
- **PROOF:** Chaos Causes side-by-side road demonstration showing pure body-weight lean drifts slowly across the road whereas pushing the inside bar produces an immediate, crisp direction change. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-183` — motorcycle_corner_exit (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT leave the bars neutral or keep pushing the inside bar when you need to stand the motorcycle upright exiting a turn.
- **WHEN:** Recovering from lean angle at corner exit or straightening the motorcycle after an avoidance swerve.
- **WHY:** The tires remain tucked toward the outside of the turn relative to the chassis until reverse countersteering (pushing the outside bar) drives the wheels back underneath the center of mass to stand the bike upright.
- **PROOF:** Chaos Causes countersteering tutorial demonstrating that standing the motorcycle back up after a corner requires pushing the opposite side of the handlebars from turn-in. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-187` — motorcycle_street_visibility_positioning (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER tuck down low to the inside of a blind street corner when you are not actually near maximum tire edge grip.
- **WHEN:** Cornering on public street roads or in urban traffic where unseen hazards or braking demands can arise mid-turn.
- **WHY:** Tucking inside drops rider eye height and blocks forward sightlines while slowing emergency inputs, whereas staying upright in a counterlean maximizes view across the corner and improves braking and chassis stability.
- **PROOF:** FortNine street-riding comparison with retired police instructor and major crash investigator contrasting tucked inside blind spots against upright counterleaning for full corner vision and braking stability. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-068` — fuel_delivery_thermodynamics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT expose liquid gasoline delivery lines or pumps to excessive engine heat or high-altitude low-boiling-point conditions without vapor-pressure margin.
- **WHEN:** Gasoline fuel delivery systems operating under elevated under-hood/ambient heat or reduced atmospheric pressure at high altitude.
- **WHY:** Reduced boiling margin vaporizes liquid fuel before it reaches metering components, breaking hydraulic pump feed pressure and starving the engine of fuel.
- **PROOF:** Vapor lock fuel-starvation stalls in carburetor and fuel-injected gasoline engines operating under high engine heat, hot climate, or high altitude. ([source](https://en.wikipedia.org/wiki/Vapor_lock))
