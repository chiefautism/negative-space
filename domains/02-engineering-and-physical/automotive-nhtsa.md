# Automotive Mechanics & NHTSA Recalls (`188` constraints)

> Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (142)

### `AUTO-001` — accelerator_pedal_retention (`PRIMARY`)
- **DON'T:** Do not attach an accelerator pedal pad in a manner that allows the pad to dislodge from the pedal under driver actuation forces.
- **WHEN:** During normal or high-force foot actuation on accelerator pedal assemblies with separately attached pedal pads (such as the 2024 Tesla Cybertruck).
- **WHY:** Once the accelerator pedal pad dislodges from the underlying pedal structure, the loose pad shifts out of alignment and can wedge the pedal mechanically against nearby cabin surfaces, causing unintended vehicle acceleration.
- **PROOF:** NHTSA Recall 24V276000 (Tesla recall SB-24-33-003) recalled 2024 Tesla Cybertruck vehicles because the accelerator pedal pad could dislodge and trap the pedal against interior trim, requiring pedal assembly repair or replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V276000))

### `AUTO-002` — adas_longitudinal_control (`PRIMARY`)
- **DON'T:** DO NOT allow automated speed-control software to under-react to posted speed-limit transitions or ignore driver speed adjustments that exceed posted limits.
- **WHEN:** Automated driving software traverses speed-zone transitions or accepts driver set-speed offsets above posted road limits.
- **WHY:** Insufficient response to posted speed-limit drops or unmitigated driver overspeed adjustments leaves the vehicle traveling faster than road geometry and traffic expectations allow, increasing crash risk.
- **PROOF:** NHTSA Recall 23V085000 (Tesla SB-23-00-001) covering 2016-2023 Model S/X, 2017-2023 Model 3, and 2020-2023 Model Y vehicles equipped with FSD Beta. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V085000))

### `AUTO-003` — adas_motion_planning (`PRIMARY`)
- **DON'T:** DO NOT permit automated steering/planning software to proceed straight from turn-only lanes, enter stop-sign intersections without a full stop, or enter steady yellow signals without caution.
- **WHEN:** Automated or adaptive steering/navigation software (such as FSD Beta) executes intersection traversal across turn-only markings, stop signs, or steady yellow traffic signals.
- **WHY:** Violating lane-use arrows, rolling past stop lines without a complete stop, or clearing late yellow phases generates unlawful, unpredictable vehicle trajectories into conflicting traffic, increasing crash risk.
- **PROOF:** NHTSA Recall 23V085000 (Tesla SB-23-00-001) covering 2016-2023 Model S/X, 2017-2023 Model 3, and 2020-2023 Model Y vehicles equipped with FSD Beta. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V085000))

### `AUTO-004` — automatic_transmission_park_mechanism (`PRIMARY`)
- **DON'T:** NEVER allow an automatic transmission assembly to leave fasteners un-torqued where a loose bolt can block park-gear engagement independently of shifter-position indication.
- **WHEN:** Automatic transmissions where the driver-facing shifter selector can indicate "PARK" separately from positive mechanical engagement of the internal park gear.
- **WHY:** A loose internal bolt physically blocks the transmission from engaging the park gear while the shifter still reads "PARK," giving the driver false confirmation and allowing unintended vehicle rollaway.
- **PROOF:** NHTSA Recall 23V070000 (Ford 23S06) on 2022-2023 F-150, Mustang, Explorer, Bronco, and 2023 Lincoln Aviator vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V070000))

### `AUTO-006` — body_glazing_water_ingress (`PRIMARY`)
- **DON'T:** DO NOT leave an improperly bonded windshield perimeter seal in service or attempt spot sealing instead of removing and reinstalling the windshield with a new seal.
- **WHEN:** Windshield glazing installation and wet-weather exposure on 2023 BMW X5 and X7 vehicles.
- **WHY:** An incomplete or compromised windshield bond lets exterior water leak into the cabin and reach electrical components, creating a short-circuit path that increases the risk of a fire.
- **PROOF:** NHTSA Recall 22V820000: 2023 BMW X5 (sDrive40i, xDrive40i, xDrive45e) and X7 xDrive40i windshield bonding water-ingress recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V820000))

### `AUTO-007` — chassis_wiring_packaging (`PRIMARY`)
- **DON'T:** DO NOT route an electric parking brake wiring harness within contact clearance of the rear axle housing without abrasion protection and positive tie-down retention.
- **WHEN:** Underbody harness routing near moving rear-axle housings on single-exhaust pickup chassis configurations.
- **WHY:** Physical contact between the axle housing and the unshielded harness damages the wiring insulation and conductors, triggering unintended activation of the electric parking brake while driving.
- **PROOF:** NHTSA Recall 23V509000 (Ford 23S35) on 2021-2023 Ford F-150 vehicles equipped with a single exhaust system. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V509000))

### `AUTO-009` — door_latch_child_safety_locks (`PRIMARY`)
- **DON'T:** Do not assume a rear door is secure against interior opening solely because the child safety lock is set to the ON position without functionally verifying inside-handle disengagement on each rear door independently.
- **WHEN:** During end-of-line inspection or field validation of rear door child safety locks on 2023-2024 Ford Bronco 4-door vehicles (specifically the left-side rear door).
- **WHY:** A malfunctioning child safety lock mechanism in the left-side rear door latch fails to disengage the interior release when set to ON, allowing the door to be opened unintentionally from inside the cabin.
- **PROOF:** NHTSA Recall 24V189000 (Ford Recall 24S15) on 2023-2024 Ford Bronco 4-door vehicles, where the left-side rear door could be opened from inside despite the child safety lock being ON. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V189000))

### `AUTO-010` — door_latch_remediation (`PRIMARY`)
- **DON'T:** Do not treat a malfunctioning rear-door child safety lock that permits interior opening as a minor linkage or switch-lever adjustment when the latch safety mechanism fails; inspect the locks and replace the rear door latch assembly as necessary.
- **WHEN:** When servicing 2023-2024 Ford Bronco 4-door vehicles exhibiting interior rear-door opening with the child safety lock engaged.
- **WHY:** Because the failure resides in the malfunctioning rear door latch child-lock mechanism itself, leaving the defective latch in place preserves the risk of unintentional interior door opening.
- **PROOF:** NHTSA Recall 24V189000 (Ford Recall 24S15) remedy specifying dealer inspection of child safety locks and replacement of the rear door latch on 2023-2024 Ford Bronco 4-door vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V189000))

### `AUTO-011` — drivetrain_metallurgy (`PRIMARY`)
- **DON'T:** NEVER install or release a front axle pinion gear set into service without completing its specified heat treatment.
- **WHEN:** Front-drive axle pinion gears transmitting 4-wheel-drive powertrain torque.
- **WHY:** An un-heat-treated pinion lacks surface hardness and core strength, causing it to fracture under drivetrain torque, destroying 4-wheel drive and potentially locking up the front wheels mid-drive.
- **PROOF:** NHTSA Recall 23V128000 (Ford 23S07) on 2023 Ford F-150, Expedition, and Lincoln Navigator vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V128000))

### `AUTO-013` — ev_charging_interim_mitigation (`PRIMARY`)
- **DON'T:** Never charge affected Porsche vehicles at home with the pre-APB6 220V/240V compact/portable charging cable before receiving the temperature-sensor replacement cord.
- **WHEN:** Home charging of Porsche vehicles covered by recall APB6 prior to installation of the temperature-sensor-equipped 220V/240V cable.
- **WHY:** Continued 220V/240V home use with the un-sensored compact cable can exceed outlet current capability and overheat the outlet or cord; only 110V home charging or public stations avoid that thermal failure mode.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Porsche explicitly instructs owners not to use the 220V/240V compact/portable charging cable and to use only the 110V home charging cable or public charging stations until replacement parts arrive. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `AUTO-014` — ev_driveline_metallurgy (`PRIMARY`)
- **DON'T:** NEVER install or retain rear inner driveshafts with improper heat treatment in high-torque electric vehicle drivelines.
- **WHEN:** Propulsive torque loading on rear inner driveshafts of 2023 Hyundai IONIQ 5, IONIQ 6, and Genesis GV60 vehicles.
- **WHY:** Improper heat treatment leaves the rear inner driveshaft below required load-bearing strength, allowing the shaft to fracture under driving load and causing an abrupt loss of drive power.
- **PROOF:** NHTSA Recall 24V065000 (Hyundai 253(H) / Genesis 017G(G)): 2023 IONIQ 5, IONIQ 6, and GV60 rear inner driveshaft fracture. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V065000))

### `AUTO-015` — ev_high_voltage_isolation (`PRIMARY`)
- **DON'T:** NEVER ship or leave in service an EV traction battery pack with an unverified or defective pyrotechnic battery disconnect.
- **WHEN:** High-voltage traction battery propulsion architecture relies on a pyrotechnic disconnect triggered by crash or fault detection.
- **WHY:** A defective pyrotechnic disconnect fails to physically sever and isolate the high-voltage traction battery after a crash or fault, leaving live high-voltage conductors energized and creating a severe electrical shock hazard.
- **PROOF:** NHTSA Recall 23V434000 (Tesla SB-23-16-005) on 2023 Tesla Model 3 and Model Y vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V434000))

### `AUTO-016` — ev_iccu_coupled_hw_sw_remedy (`PRIMARY`)
- **DON'T:** Do not remediate an EV ICCU 12-volt charging failure with a software update alone while omitting physical inspection and replacement of the ICCU and its fuse, nor swap hardware without updating ICCU software.
- **WHEN:** When servicing 2022-2024 Kia EV6 vehicles affected by ICCU damage and loss of 12-volt battery charging.
- **WHY:** If the ICCU or its fuse is already damaged, a firmware update cannot restore 12V charging; conversely, replacing the hardware without updating the ICCU software leaves the replacement unit exposed to the same damage mechanism.
- **PROOF:** NHTSA Recall 24V200000 (Kia Recall SC302) requiring dealers to inspect and replace the ICCU and its fuse as necessary in addition to updating the ICCU software on 2022-2024 Kia EV6 vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V200000))

### `AUTO-017` — ev_low_voltage_power_architecture (`PRIMARY`)
- **DON'T:** DO NOT operate E-GMP electric vehicles with an uninspected Integrated Charging Control Unit (ICCU) and fuse or unpatched ICCU firmware supporting the 12-volt bus.
- **WHEN:** Continuous 12V auxiliary battery charging on 2022–2024 Hyundai IONIQ 5, 2023–2025 IONIQ 6, and electrified Genesis GV60/GV70/G80 models.
- **WHY:** Damage to the ICCU or its fuse halts DC-DC charging of the 12-volt battery; once the 12V bus discharges, vehicle control systems lose low-voltage power and cause a sudden loss of drive power.
- **PROOF:** NHTSA Recall 24V868000 (Hyundai 272 / Genesis 025G): E-GMP ICCU damage and 12-volt battery charging loss. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V868000))

### `AUTO-018` — ev_ota_fleet_compliance (`PRIMARY`)
- **DON'T:** Never keep 2022-2023 Lucid Air vehicles in road service on software version 2.0.64 or older without applying the SR-23-04-0 OTA update.
- **WHEN:** Operating 2022-2023 Lucid Air vehicles prior to verifying OTA installation past software version 2.0.64.
- **WHY:** Unpatched vehicles remain exposed to an unhandled inverter power module fault path that drops propulsion torque instantaneously without warning the driver.
- **PROOF:** NHTSA Recall 23V523000 (Lucid recall SR-23-04-0): Lucid issued a mandatory free over-the-air (OTA) update for 2022-2023 Air vehicles running software 2.0.64 and older to prevent unwarned drive-power loss. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V523000))

### `AUTO-019` — ev_traction_battery (`PRIMARY`)
- **DON'T:** NEVER charge unremediated defective high-voltage traction battery modules above a 90% Target Charge Level or deplete them below 70 miles of remaining range.
- **WHEN:** Interim operation of 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV vehicles awaiting defective battery module replacement.
- **WHY:** Charging compromised traction battery modules to full or near-full capacity (>90% SoC) or deep-discharging below 70 miles remaining range drives affected cells into a high-stress regime capable of igniting a high-voltage battery fire.
- **PROOF:** NHTSA Recall 21V650000 (GM N212345940, expanding 21V-560): 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV traction battery fire recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V650000))

### `AUTO-020` — ev_traction_battery (`PRIMARY`)
- **DON'T:** DO NOT charge unremediated high-voltage traction battery vehicles indoors overnight or leave them parked inside structures immediately after charging.
- **WHEN:** Post-charge storage and unattended overnight charging of unremediated 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV vehicles.
- **WHY:** Because defective modules can ignite at or near full state of charge, unattended indoor overnight charging or indoor parking post-charge allows a traction battery fire to spread directly into enclosed garages or adjacent structures.
- **PROOF:** NHTSA Recall 21V650000 (GM N212345940): GM interim owner directive requiring outdoor post-charge parking and prohibiting overnight indoor charging. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V650000))

### `AUTO-021` — ev_traction_battery (`PRIMARY`)
- **DON'T:** DO NOT charge high-voltage battery packs with suspected misaligned cell electrodes above 80% maximum state of charge or park them indoors near structures.
- **WHEN:** Interim operation and parking of 2023–2024 Hyundai Ioniq 5 vehicles prior to full high-voltage battery system assembly replacement.
- **WHY:** Misaligned electrodes within the high-voltage cells can trigger an internal cell failure and fire either while driving or while parked, threatening surrounding structures if charged above 80% or parked indoors.
- **PROOF:** NHTSA Recall 26V432000 (Hyundai 305): 2023–2024 Hyundai Ioniq 5 misaligned cell electrodes traction battery recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V432000))

### `AUTO-025` — exterior_body_accessories (`PRIMARY`)
- **DON'T:** DO NOT fasten an exterior accessory tonneau cover without positive anti-loosening hardware (spacers, washers, rubber washers, nuts, and cotter pins), or reuse covers with torn or split mounting holes.
- **WHEN:** Pickup truck bed accessory tonneau cover attachment joints exposed to highway aerodynamic lift and road vibration.
- **WHY:** Attachment joints lacking pinned/damped hardware work loose or tear and split the mounting holes, allowing the tonneau cover to detach mid-drive and become a flying road hazard.
- **PROOF:** NHTSA Recall 23V142000 (Toyota 23TB03/23TA03) on 2022-2023 Toyota Tundra and Tundra Hybrid vehicles with genuine accessory tonneau covers. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V142000))

### `AUTO-026` — exterior_lighting_fmvss108 (`PRIMARY`)
- **DON'T:** NEVER ship rear reverse-lamp assemblies whose projected beam visibility falls outside required FMVSS 108 viewing angles.
- **WHEN:** Photometric angular visibility testing under FMVSS 108 ('Lamps, Reflective Devices, and Associated Equipment') on 2022–2023 Rivian R1S vehicles.
- **WHY:** If the reverse light beam is obscured or non-visible from specified off-axis angles, the vehicle violates FMVSS 108 and reduces backing visibility to nearby drivers and pedestrians.
- **PROOF:** NHTSA Recall 23V233000 (Rivian FSAM-1216): 2022–2023 Rivian R1S reverse light beam FMVSS 108 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V233000))

### `AUTO-027` — exterior_lighting_fmvss108 (`PRIMARY`)
- **DON'T:** DO NOT deliver vehicles with uncalibrated headlight aim outside FMVSS 108 road-illumination alignment tolerances.
- **WHEN:** End-of-line headlamp alignment inspection under FMVSS 108 on 2023–2024 Rivian EDV, R1S, and R1T vehicles.
- **WHY:** Improperly aimed headlamps violate FMVSS 108 and fail to deliver sufficient down-road illumination, reducing driver nighttime visibility and increasing crash risk.
- **PROOF:** NHTSA Recall 24V367000 (Rivian FSAM-1445): 2023–2024 Rivian EDV, R1S, and R1T headlight aim FMVSS 108 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V367000))

### `AUTO-031` — hardtop_glazing_retention (`PRIMARY`)
- **DON'T:** Do not release hard-top vehicles with unverified rear quarter glass panel installation (including removable quarter glass panels) where retention to the hard top is incomplete.
- **WHEN:** During assembly or service installation of fixed or removable rear quarter glass panels onto modular vehicle hard tops (2023-2024 Ford Bronco and Bronco Heritage).
- **WHY:** Improperly seated or secured quarter glass panels fail to stay retained in the hard top under vehicle vibration and aerodynamic loads, allowing the glass panel to detach onto the roadway and create a crash hazard.
- **PROOF:** NHTSA Recall 24V142000 (Ford recall 24S10) recalled 2023-2024 Ford Bronco and Bronco Heritage vehicles because rear quarter glass panels could be improperly installed to the hard top and detach, requiring Bronco panel reinstallation and Bronco Heritage rear left-hand removable quarter glass panel replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V142000))

### `AUTO-032` — hood_latch_state_detection (`PRIMARY`)
- **DON'T:** Do not ship hood-latch detection logic or assembly calibration that can fail to detect an unlatched hood condition after the hood has been opened.
- **WHEN:** Following any hood-open event on front-trunk vehicles (2021-2024 Tesla Model 3/S/X and 2020-2024 Model Y) where software and latch-switch logic determine whether the hood is latched.
- **WHY:** If the hood latch assembly fails to register the unlatched state after the hood is opened, the vehicle omits the open-hood alert and the unlatched hood can swing fully open during driving, obstructing the driver's view and increasing crash risk.
- **PROOF:** NHTSA Recall 24V554000 (Tesla recall SB-24-00-012) recalled 2021-2024 Model 3, Model S, Model X, and 2020-2024 Model Y vehicles where the hood latch assembly failed to detect an unlatched hood after opening, remediated via an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V554000))

### `AUTO-033` — hv_battery_leak_diagnostics (`PRIMARY`)
- **DON'T:** Never skip internal leakage testing or rely solely on external re-sealing when servicing an EV traction battery suspected of sealant insufficiency.
- **WHEN:** Remediating 2023 Porsche Taycan high-voltage traction batteries flagged under recall APB2.
- **WHY:** If liquid has already bypassed the insufficient sealant and accumulated internally, external patching traps moisture inside the pack where it continues to cause electrical arcing and fire risk; leakage testing and full pack replacement are required.
- **PROOF:** NHTSA Recall 23V615000 (Porsche recall APB2): Remedy requires dealers to test the high-voltage battery for leakage and replace the entire battery as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V615000))

### `AUTO-034` — instrument_cluster_ecu (`PRIMARY`)
- **DON'T:** DO NOT allow unhandled combination-meter ECU software errors to blank the instrument panel LCD display during vehicle operation.
- **WHEN:** Fully digital LCD instrument clusters driven by a combination meter electronic control unit under FMVSS 101.
- **WHY:** A combination meter ECU software fault that blanks the LCD extinguishes the speedometer and critical warning lights simultaneously while driving, depriving the operator of speed and fault visibility.
- **PROOF:** NHTSA Recall 23V111000 (Toyota 23TA02) on 2022-2023 Toyota Tundra and Tundra Hybrid vehicles failing FMVSS 101 (Control and Displays). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V111000))

### `AUTO-035` — instrument_cluster_fmvss_compliance (`PRIMARY`)
- **DON'T:** Do not display Brake, Park, or Antilock Brake System (ABS) warning lights on a vehicle instrument panel using a smaller font size than required by FMVSS 105 and FMVSS 135.
- **WHEN:** When designing or updating instrument panel telltale typography across software-defined EV/automotive fleets (e.g., 2012-2024 Tesla Model S/X/3/Y and 2024 Cybertruck) subject to FMVSS 105 and FMVSS 135.
- **WHY:** Reducing the font size below regulatory thresholds renders critical Brake, Park, and ABS safety warnings difficult for the driver to read on the instrument panel, directly failing FMVSS 105/135 compliance and increasing crash risk.
- **PROOF:** NHTSA Recall 24V051000 (Tesla recall SB-24-00-003) recalled 2012-2023 Model S, 2016-2024 Model X, 2017-2023 Model 3, 2019-2024 Model Y, and 2024 Cybertruck vehicles for undersized Brake, Park, and ABS warning light fonts violating FMVSS 105 and 135, remediated via an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V051000))

### `AUTO-036` — occupant_restraint_airbags (`PRIMARY`)
- **DON'T:** NEVER secure a roof-rail side curtain airbag with any twist or improper alignment along its mounting path.
- **WHEN:** Installing or servicing left/right side curtain airbag modules on roof rails subject to FMVSS 214 (Side Impact Protection) and FMVSS 226 (Ejection Mitigation).
- **WHY:** An improperly secured or twisted curtain airbag deploys off-axis during inflation instead of unrolling cleanly across the side window aperture, increasing occupant injury and ejection risk in a crash.
- **PROOF:** NHTSA Recall 21V834000 (Tesla SB-21-20-006) affecting 2020-2021 and 2023 Model 3 vehicles for FMVSS 214 and FMVSS 226 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V834000))

### `AUTO-037` — occupant_restraint_airbags (`PRIMARY`)
- **DON'T:** DO NOT design or install a passenger-side instrument panel top cover that mechanically obstructs the frontal airbag deployment envelope.
- **WHEN:** Instrument panel trim and top-cover packaging sits over a concealed passenger-side frontal airbag module subject to FMVSS 208.
- **WHY:** An interfering top cover prevents the passenger frontal airbag from breaking through and inflating as intended during a crash, degrading occupant restraint and increasing injury risk.
- **PROOF:** NHTSA Recall 23V072000 (Ford 23C01) on 2023 Ford F-150 vehicles failing FMVSS 208 (Occupant Crash Protection). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V072000))

### `AUTO-038` — occupant_restraint_airbags (`PRIMARY`)
- **DON'T:** DO NOT leave a driver frontal air bag module installed with a missing or improperly torqued steering-wheel retention fastener, or reuse an assembly whose fastener seats cannot hold torque.
- **WHEN:** Assembly or service inspection of dual-fastener driver frontal air bag modules mounted to the steering wheel (2022 Chevrolet Bolt EV/EUV).
- **WHY:** Only two fasteners anchor the driver frontal air bag module against deployment reaction loads; if either fastener is missing or loose, deployment forces destabilize the module housing and prevent proper cushion deployment in a crash.
- **PROOF:** NHTSA Recall 21V517000 (GM N212340860): 2022 Chevrolet Bolt EV and Bolt EUV driver frontal air bag fastener defect. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V517000))

### `AUTO-039` — occupant_restraint_airbags (`PRIMARY`)
- **DON'T:** NEVER install a passenger-side instrument panel cover without verifying the underside deployment perforation seam over the frontal air bag module.
- **WHEN:** Manufacturing and installation of hidden-seam instrument panel covers over passenger frontal air bags (2022–2023 Chevrolet Bolt EV).
- **WHY:** Without the scored underside perforation seam, the inflating passenger frontal air bag cannot cleanly rupture the instrument panel substrate along its designed tear path, obstructing or misdirecting deployment in a crash.
- **PROOF:** NHTSA Recall 23V567000 (GM N232414710): 2022–2023 Chevrolet Bolt EV instrument panel missing passenger air bag perforation. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V567000))

### `AUTO-040` — occupant_restraint_fmvss202 (`PRIMARY`)
- **DON'T:** NEVER install second-row outboard seat head-restraint guide sleeves manufactured without internal locking tabs.
- **WHEN:** Head restraint assembly and FMVSS 202 ('Head Restraints') compliance on 2023 BMW X5 second-row outboard seats.
- **WHY:** Without locking tabs inside the guide sleeves to retain the restraint posts at height, the head restraint fails FMVSS 202 and cannot properly restrain an occupant's head during a crash.
- **PROOF:** NHTSA Recall 23V253000: 2023 BMW X5 second-row outboard head restraint guide sleeve FMVSS 202 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V253000))

### `AUTO-041` — occupant_restraint_hmi_compliance (`PRIMARY`)
- **DON'T:** Never ship instrument cluster software that fails to trigger both the visual seat belt warning light and audible chime for an unbelted occupant.
- **WHEN:** An unbelted passenger occupies a seat in affected 2020-2023 Porsche Taycan models (Taycan, 4S, GTS, Turbo, Turbo S, Cross Turismo) running pre-APA2 cluster software.
- **WHY:** A defect in the instrument cluster software suppresses both visual and audible alerts for unbelted passengers, causing FMVSS 208 non-compliance and leaving passengers unalerted to fasten belts before a crash.
- **PROOF:** NHTSA Recall 23V176000 (Porsche recall APA2): 2020-2023 Porsche Taycan variants fail FMVSS 208 ('Occupant Crash Protection') because instrument cluster software fails to activate the warning light and audible chime for an unbelted passenger. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V176000))

### `AUTO-043` — ota_recall_supersession_governance (`PRIMARY`)
- **DON'T:** Never exempt vehicles previously patched under an initial software recall from a superseding recall when the safety-critical defect persists in the field.
- **WHEN:** Managing fleet compliance after Volvo R10320 (NHTSA 25V282000) was superseded by Volvo R10333 (NHTSA 25V908000) for the FMVSS 111 rearview camera failure.
- **WHY:** The initial OTA/dealer software patch (R10320) failed to fully prevent rearview camera blanking in reverse, so treating 25V282000-repaired VINs as closed leaves those vehicles non-compliant with FMVSS 111 and exposed to backing crashes.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): Explicitly replaces NHTSA 25V282 (Volvo R10320) and mandates that vehicles previously repaired under 25V282 must have the new R10333 software remedy performed. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `AUTO-044` — ota_software_safety_controls (`PRIMARY`)
- **DON'T:** NEVER deploy an over-the-air (OTA) vehicle software update without regression-verifying that windshield defroster and defogger controls remain active.
- **WHEN:** OTA software releases affecting HVAC/body control modules on software-defined vehicles (2022–2023 Rivian R1T and R1S).
- **WHY:** A software regression can deactivate windshield defroster and defogger controls, preventing the driver from clearing windshield fog or frost and degrading forward visibility.
- **PROOF:** NHTSA Recall 23V783000 (Rivian FSAM-1331): 2022–2023 Rivian R1T and R1S OTA update deactivating defroster/defogger controls. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V783000))

### `AUTO-045` — payload_labeling_compliance (`PRIMARY`)
- **DON'T:** NEVER under-report the total weight of port- or dealer-installed accessories (such as spray-on bed liners) on the load-carrying capacity modification label.
- **WHEN:** Vehicles modified with non-skid spray-on bed liners or accessories prior to delivery under FMVSS 110 payload labeling rules.
- **WHY:** Listing less accessory weight than actually installed overstates available payload on the placard, misleading operators into unintentionally overloading the vehicle and tires.
- **PROOF:** NHTSA Recall 22V854000 (Gulf States Toyota 22R2) on 2023 Toyota Tundra pickup trucks failing FMVSS 110 (Tire Selection and Rims). ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V854000))

### `AUTO-046` — pedal_trim_clearance (`PRIMARY`)
- **DON'T:** Do not design interior trim boundaries around the accelerator pedal travel envelope where a dislodged pedal pad can become trapped and hold the pedal down.
- **WHEN:** When packaging accelerator pedal assemblies adjacent to floor or console interior trim in the footwell (as in the 2024 Tesla Cybertruck).
- **WHY:** Insufficient clearance or snagging geometry between the pedal stroke path and surrounding interior trim allows a shifted pedal pad to catch on the trim, trapping the accelerator in an open position and causing unintended acceleration.
- **PROOF:** NHTSA Recall 24V276000 (Tesla recall SB-24-33-003) documented that on 2024 Tesla Cybertruck vehicles, a dislodged accelerator pedal pad could cause the pedal to become trapped by adjacent interior trim, creating unintended acceleration risk. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V276000))

### `AUTO-047` — pyrotechnic_restraint_packaging (`PRIMARY`)
- **DON'T:** DO NOT terminate a pyrotechnic seat belt pretensioner exhaust path adjacent to unprotected B-pillar carpet fibers without a shielding metal foil barrier and pretensioner cover.
- **WHEN:** Crash events triggering pyrotechnic seat belt pretensioner deployment near B-pillar interior trim (2017–2023 Chevrolet Bolt EV).
- **WHY:** Upon pretensioner firing, hot exhaust gases vent directly onto exposed carpet fibers near the B-pillar, igniting the fibers and starting a post-crash vehicle fire.
- **PROOF:** NHTSA Recall 22V930000 (GM N222383790): 2017–2023 Chevrolet Bolt EV B-pillar pretensioner exhaust carpet fire. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V930000))

### `AUTO-048` — rear_suspension_corrosion_retention (`PRIMARY`)
- **DON'T:** Do not deploy external-reservoir rear shock absorbers without corrosion protection sufficient to prevent structural body/mount degradation over multi-year service life.
- **WHEN:** Across multi-year environmental exposure on 2021-2024 Ford Bronco vehicles equipped with external-reservoir rear shock absorbers.
- **WHY:** Corrosion weakens the rear shock absorber housing or reservoir attachment until structural failure occurs, causing the external reservoir to detach onto the roadway as a crash hazard.
- **PROOF:** NHTSA Recall 25V025000 (Ford Recall 25S01) recalling 2021-2024 Ford Bronco vehicles whose rear shock absorbers corrode and fail, detaching the external reservoir. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V025000))

### `AUTO-049` — recall_remediation_lifecycle (`PRIMARY`)
- **DON'T:** NEVER treat an earlier completed recall repair (NHTSA 24V-204) as final clearance once an expanded replacement campaign (NHTSA 24V-868) is issued.
- **WHEN:** Recall compliance verification on E-GMP vehicles previously repaired under Hyundai recall 257/021G (24V-204).
- **WHY:** Because 24V-868 superseded and expanded 24V-204 with updated ICCU/fuse inspection and software requirements, vehicles carrying only the earlier 24V-204 repair remain vulnerable to ICCU failure, 12V depletion, and loss of drive power.
- **PROOF:** NHTSA Recall 24V204000 (Hyundai 257/021G), explicitly replaced and expanded by NHTSA Recall 24V868000. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V204000))

### `AUTO-050` — recall_supersession_fleet_tracking (`PRIMARY`)
- **DON'T:** Do not treat vehicles that completed an earlier recall repair as permanently cleared when a superseding recall expands and replaces the campaign with an updated remedy.
- **WHEN:** When managing recall completion for 2022-2024 Kia EV6 VINs previously repaired under NHTSA Recall 24V200000 (Kia SC302) after issuance of NHTSA Recall 24V867000 (Kia SC327).
- **WHY:** Vehicles repaired solely under the superseded 24V200000 remedy can still suffer ICCU damage, 12-volt charging failure, and loss of drive power unless brought back in for the expanded SC327 repair.
- **PROOF:** NHTSA Recall 24V867000 (Kia Recall SC327) on 2022-2024 Kia EV6 vehicles, which expands and replaces NHTSA Recall 24V200000 and explicitly requires vehicles previously repaired under 24V-200 to complete the new remedy. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V867000))

### `AUTO-052` — seat_structural_fasteners (`PRIMARY`)
- **DON'T:** DO NOT operate a driver seat assembly when any one of its four backrest-to-seat-frame attachment bolts is missing or improperly installed.
- **WHEN:** Structural retention of the driver seat backrest to the seat frame under crash loads on 2023 BMW X5 vehicles.
- **WHY:** With one of the four structural backrest-to-frame bolts missing or improperly seated, the driver seat backrest loosens and cannot properly restrain the occupant during a crash.
- **PROOF:** NHTSA Recall 22V942000: 2023 BMW X5 (sDrive40i, M50i, xDrive45e) driver seat backrest bolt defect. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V942000))

### `AUTO-053` — seat_structure_welding (`PRIMARY`)
- **DON'T:** NEVER compromise weld integrity on a front passenger seat-back frame or recliner structure.
- **WHEN:** Front passenger seat-back frames carrying occupant inertial loads during collisions under FMVSS 207 and 201.
- **WHY:** Improper seat-back frame welds yield under crash deceleration, causing the seat-back position to collapse and failing to restrain the occupant.
- **PROOF:** NHTSA Recall 23V092000 (Honda 6PK) on 2023 Honda CR-V vehicles failing FMVSS 207 (Seating Systems) and FMVSS 201 (Occupant Protection in Interior Impact). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V092000))

### `AUTO-055` — steering_gearbox_tribology (`PRIMARY`)
- **DON'T:** DO NOT assemble a steering gearbox with mis-specified worm-gear spring preload or insufficient/unevenly distributed internal grease.
- **WHEN:** Worm-gear steering gearbox assemblies requiring controlled spring preload and boundary lubrication.
- **WHY:** Incorrect worm-gear spring manufacturing or inadequate grease distribution generates excessive internal sliding friction in the gearbox, causing heavy or sticky steering effort and increasing crash risk.
- **PROOF:** NHTSA Recall 24V744000 (Honda SJS, MJU, QJT, VJV) on 2022-2025 Honda Civic, CR-V, HR-V, and Acura Integra models. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V744000))

### `AUTO-057` — suspension_joint_service_remediation (`PRIMARY`)
- **DON'T:** Do not merely install or re-torque a front upper control arm ball joint nut onto existing components if the fastener is found loose or missing during inspection; replace the ball joint and knuckle assembly as necessary.
- **WHEN:** During service inspection of 2024 Ford Ranger and 2024-2025 Ford Bronco front suspension assemblies where the upper ball joint nut is loose or missing.
- **WHY:** Operating the front suspension with a loose or missing nut compromises the mating joint between the upper ball joint and the steering knuckle, so nut-only tightening cannot guarantee retention against control arm detachment.
- **PROOF:** NHTSA Recall 24V770000 (Ford Recall 24S64) dealer remedy mandating replacement of the ball joint and knuckle assembly as necessary whenever the ball joint fastener is found loose or missing. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V770000))

### `AUTO-061` — tpms_fmvss138_compliance (`PRIMARY`)
- **DON'T:** Do not clear or fail to maintain Tire Pressure Monitoring System (TPMS) warning light illumination across drive cycles while low tire pressure persists.
- **WHEN:** Across vehicle power-off and restart drive cycles in TPMS-equipped vehicles regulated under FMVSS 138 (e.g., 2024 Tesla Cybertruck, 2017-2025 Model 3, 2020-2025 Model Y).
- **WHY:** Failing to persist the TPMS low-pressure warning indicator between drive cycles causes the telltale to go dark on subsequent drives despite underinflated tires, violating FMVSS 138 and increasing crash risk from improperly inflated tires.
- **PROOF:** NHTSA Recall 24V935000 (Tesla recall SB-24-00-018) recalled 2024 Cybertruck, 2017-2025 Model 3, and 2020-2025 Model Y vehicles whose TPMS warning light might not remain illuminated between drive cycles, failing FMVSS 138 and requiring an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V935000))

### `AUTO-062` — transmission_mechatronics_sealing (`PRIMARY`)
- **DON'T:** DO NOT deploy an integrated automatic transmission control unit (TCU) whose cover weld seam is compromised against automatic transmission fluid ingress.
- **WHEN:** Pressurized automatic transmission oil operation surrounding the integrated mechatronics TCU cover seam (2023 BMW platforms and Toyota GR Supra).
- **WHY:** Defects in the TCU cover weld seam allow automatic transmission fluid to leak into the control unit electronics, leading to transmission gear seizure and a sudden loss of drive power.
- **PROOF:** NHTSA Recall 23V821000: 2023 BMW (3/4/5/8 Series, X3/X4/X5/X6, Z4) and Toyota GR Supra integrated TCU cover weld seam leak. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V821000))

### `AUTO-063` — underbody_spare_retention (`PRIMARY`)
- **DON'T:** NEVER suspend an underbody spare tire carrier from a steel retention chain whose links have unverified or insufficient weld penetration.
- **WHEN:** Underbody spare tire carrier assemblies using welded steel chains to hold spare wheel mass against road shock.
- **WHY:** Insufficiently welded chain links fracture under sustained tire weight and dynamic vibration, dropping the spare tire onto the roadway while driving.
- **PROOF:** NHTSA Recall 23V468000 (Toyota 23TB06/23TA06) on 2023 Toyota Tundra, Tundra Hybrid, and Sequoia Hybrid vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V468000))

### `AUTO-066` — wiper_system_service_remediation (`PRIMARY`)
- **DON'T:** Never remediate a loosened windshield wiper arm nut by merely re-torquing the nut without inspecting and replacing damaged mating wiper components.
- **WHEN:** Servicing 2022-2023 Lucid Air vehicles after wiper arm nuts have loosened in operation.
- **WHY:** Relative motion after nut loosening can damage mating wiper arm/drive parts; re-tightening a nut over damaged interfaces fails to restore reliable clamp load and allows repeat wiper failure.
- **PROOF:** NHTSA Recall 23V521000 (Lucid recall SR-23-02-0): Remedy explicitly instructs Lucid Service Centers to inspect, tighten the wiper arm nuts, and replace damaged parts as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V521000))

### `AUTO-079` — ignition_switch_detent_torque (`PRIMARY`)
- **DON'T:** NEVER release or leave in service a steering-column ignition switch whose rotational torque performance falls below OEM detent specifications, nor assume a predecessor OEM bankruptcy shields post-bankruptcy conduct from punitive damages.
- **WHEN:** When specifying, validating, or managing recall risk for mechanical ignition switches (e.g., 2003 Saturn Ion) across a corporate OEM bankruptcy restructuring.
- **WHY:** Below-spec ignition switch torque allows the switch to unintentionally move out of position during operation, creating a potentially deadly crashworthiness defect, while claims grounded solely in the post-bankruptcy entity's own conduct expose the successor OEM to punitive damages and survive Rule 56 summary judgment.
- **PROOF:** Fleck v. General Motors LLC (S.D.N.Y. Dec. 30, 2015), involving a May 28, 2014 crash in a 2003 Saturn Ion, New GM's Feb. 25, 2014 NHTSA safety recall notice on out-of-spec ignition switch torque performance, and Judge Furman almost entirely denying New GM's Rule 56 summary judgment motion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-080` — srs_airbag_remarketing_inspection (`PRIMARY`)
- **DON'T:** NEVER clear, auction, or resell a repossessed or previously wrecked vehicle based on intact exterior dash/wheel covers while an airbag warning light is illuminated without physically verifying active, connected airbag modules.
- **WHEN:** When finance companies, OEMs, or auction channels intake and remarket repossessed or used passenger vehicles (such as a 1996 Ford Taurus) with prior collision history.
- **WHY:** Prior owners can conceal prior deployments by stuffing a deployed driver airbag back into the steering wheel with duct tape and clamping the passenger cover onto the dash—leaving the driver airbag missing and passenger airbag electronically detached—so the airbags fail to deploy in a subsequent fatal tree impact despite years of an illuminated warning light.
- **PROOF:** Russell v. Ford Motor Co., 960 So. 2d 495 (Miss. Ct. App. 2006), where a 1996 Ford Taurus deployed both airbags in a 1997 rear-end crash, had its airbags stuffed/taped and clamped by the prior owner who drove 4 years with the warning light on before FMCC repossessed and turned it over to Ford for auction, and then failed to deploy in a fatal Feb. 24, 2002 tree crash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-081` — seatbelt_nonuse_evidentiary_bar (`PRIMARY`)
- **DON'T:** DO NOT rely on a state mandatory seatbelt-use gag statute to exclude evidence of occupant seatbelt use or nonuse in a crashworthiness products liability suit alleging a defective restraint system.
- **WHEN:** When litigating rollover and occupant-ejection crashworthiness claims over an allegedly defective seatbelt restraint system under state mandatory seatbelt laws such as Oklahoma 47 O.S. 1991 § 12-420.
- **WHY:** Although 47 O.S. 1991 § 12-420 bars penalizing a person in a civil suit for choosing not to wear a seatbelt, the Oklahoma Supreme Court held it does not prohibit admitting seatbelt use or nonuse evidence in a manufacturer's products liability action centered on whether the seatbelt restraint itself was defective.
- **PROOF:** Bishop v. Takata Corp., 12 P.3d 459, 2000 OK 71 (Okla. Sept. 26, 2000), arising from a fatal March 4, 1997 rollover and driver ejection in a 1991 Geo Metro, holding 47 O.S. 1991 § 12-420 does not bar seatbelt use/nonuse evidence in defective-seatbelt products liability claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-082` — crashworthiness_expert_voir_dire (`PRIMARY`)
- **DON'T:** DO NOT enter a vehicle crashworthiness trial with a sole structural-defect expert whose qualifications cannot withstand rigorous opposing voir dire on a motion in limine.
- **WHEN:** When proving vehicle structural collapse or rollover injury causation (such as front-end collapse and rollover leg fractures in a forward-control 1961 Volkswagen Type II van) at jury trial.
- **WHY:** If opposing counsel conducts voir dire and persuades the trial court to grant a motion in limine barring the plaintiff's designated expert from testifying, lay testimony alone cannot establish a manufacturing or design crashworthiness defect, causing the claim to collapse immediately on a defense motion for a directed verdict.
- **PROOF:** Kitchens v. McKay (Ohio Ct. App. Dec. 31, 1987), arising from a June 26, 1981 collision and rollover of a 1961 Volkswagen Type II Transporter van causing broken left tibia and femur, where barring expert witness Nicholas Miller after voir dire left plaintiff unable to survive Volkswagen's directed verdict motion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-083` — seatbelt_buckle_testing_disclosure (`PRIMARY`)
- **DON'T:** NEVER attempt to salvage a challenged seatbelt-buckle unlatching opinion by running new physical tests or disclosing a new defect theory during or after the Daubert exclusion hearing.
- **WHEN:** When litigating alleged design or manufacturing defects in pickup truck seatbelt buckles (e.g., inertial or crash-sequence unlatching during icy embankment, ditch, and turnover impacts) in federal court.
- **WHY:** Courts will grant a motion to strike the belatedly disclosed opinion and supporting physical testing, exclude the original unsupported expert opinions under Rule 702, and enter summary judgment for the automaker due to lack of admissible defect causation evidence.
- **PROOF:** Easterling v. Ford Motor Co. (N.D. Ala. Mar. 29, 2018), involving a Dec. 30, 2012 rollover of a 2003 Ford F-250 pickup, where the court granted Ford's motions to exclude expert Donald R. Phillips, P.E., strike his newly disclosed opinion and testing after the Jan. 30, 2018 hearing, and enter summary judgment for Ford. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-084` — uncommanded_airbag_spoliation (`PRIMARY`)
- **DON'T:** NEVER lose, alter, or fail to preserve the vehicle and SRS hardware after an uncommanded, non-collision dual-airbag deployment during normal driving.
- **WHEN:** When defending or investigating spontaneous front driver and passenger airbag deployments occurring without impact or prior visible damage (such as a 2000 Ford Ranger on public roads).
- **WHY:** Failing to preserve the physical vehicle or restraint components after an unprovoked airbag deployment triggers a judicial grant of an adverse inference of spoliation in favor of the injured occupants and results in denial of the manufacturer's and dealer's motion for summary judgment.
- **PROOF:** Tutein v. Ford Motor Co. (V.I. Super. Ct. Mar. 18, 2016), involving an unprovoked Nov. 2, 2008 dual-airbag deployment in a 2000 Ford Ranger on Highway 62, where the court denied Ford and Metro Motors' summary judgment motion and granted plaintiff's motion for an adverse inference of spoliation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-085` — rollover_glazing_retention_design (`PRIMARY`)
- **DON'T:** NEVER design passenger-van window glazing retention systems that allow windows to pop out under single-vehicle rollover chassis torsion and lateral impact loads.
- **WHEN:** When engineering perimeter window frames, seals, and glass retention systems for vans or minibuses susceptible to rollover during highway shoulder-recovery maneuvers.
- **WHY:** Pop-out windows create catastrophic occupant ejection portals during a rollover: occupants who remain inside the cabin sustain only slight injuries, whereas occupants ejected through popped-out windows suffer fatal or severe trauma, establishing negligent-design crashworthiness liability for enhanced injuries.
- **PROOF:** Seese v. Volkswagenwerk A.G. (3d Cir. Apr. 27, 1981), involving a July 18, 1975 rollover of a 1974 Volkswagen Type II Micro-bus in North Carolina where windows popped out, killing one ejected occupant and severely injuring three while the sole non-ejected occupant had slight injuries, affirming the negligent-design crashworthiness verdict. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-086` — crashworthiness_negligent_design_pleading (`PRIMARY`)
- **DON'T:** DO NOT plead or rely solely on strict products liability when prosecuting an enhanced-injury automotive crashworthiness claim in a jurisdiction that does not recognize strict liability in tort.
- **WHEN:** When litigating secondary-impact crashworthiness claims (e.g., defective component manufacture paired with negligent occupant-retention design) governed by North Carolina substantive law.
- **WHY:** Because North Carolina law does not recognize a strict-liability cause of action, a jury finding of non-negligent manufacturing defect cannot sustain the judgment on appeal; the verdict survives only if negligent design causing significantly enhanced injury is independently proved.
- **PROOF:** Seese v. Volkswagenwerk A.G. (3d Cir. Apr. 27, 1981), where the Third Circuit rejected strict liability under North Carolina law (despite a jury finding of a defectively, non-negligently manufactured ball cage) and affirmed the verdict solely on the negligent-design crashworthiness theory. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-087` — brake_failure_salvage_spoliation (`PRIMARY`)
- **DON'T:** NEVER allow an insurer to sell a crash-involved vehicle for salvage before opposing inspection when alleging hydraulic brake master-cylinder failure, relying only on prior mechanic inspections and pedal photos.
- **WHEN:** When prosecuting an automotive brake-failure defect claim (e.g., under AEMLD) against manufacturers, dealers, or oil-change/service providers after post-crash mechanic examination.
- **WHY:** Even when two mechanics inspect the car eight days post-accident and counsel photographs the brake pedal depressed to the floorboard, allowing the insurer to salvage the vehicle destroys the master cylinder and car before defense inspection, leading the trial court to enter summary judgment for all defendants.
- **PROOF:** Verchot v. General Motors Corp., 812 So. 2d 296 (Ala. 2001), involving a Feb. 22, 1997 crash of a 1991 Buick Park Avenue where two mechanics inspected the car 8 days later and counsel photographed the floor-depressed brake pedal, yet the trial court entered summary judgment for GM, dealers, and Quick Oil Change after plaintiff's insurer sold the car for salvage. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-088` — motorcycle_crashworthiness_duty (`PRIMARY`)
- **DON'T:** DO NOT exempt motorcycles from crashworthiness design and secondary-impact passenger leg-protection duties on the premise that two-wheeled open vehicles lie outside automotive crashworthiness law.
- **WHEN:** When designing motorcycle passenger ergonomics and impact-protection hardware, or seeking dismissal of crashworthiness claims in negligence, implied warranty, or strict liability.
- **WHY:** Appellate precedent holds that the Larsen/Evancho crashworthiness doctrine applies equally to motorcycles and permits recovery under strict liability and breach of implied warranty as well as negligence when a lack of safety devices enhances collision injuries such as passenger leg loss.
- **PROOF:** Nicolodi v. Harley-Davidson Motor Co., 370 So. 2d 68 (Fla. Dist. Ct. App. 1979), reversing dismissal of negligence, implied warranty, and strict liability counts where a motorcycle passenger lost a leg in a truck collision and alleged failure to provide passenger leg-protection safety devices. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-089` — manual_transmission_ignition_interlock (`PRIMARY`)
- **DON'T:** NEVER rely on an engaged parking brake alone to hold a manual-transmission vehicle stationary while cranking the engine in first gear without a clutch starter interlock.
- **WHEN:** When starting a manual-transmission automobile (such as a 1987 Volvo station wagon) not equipped with a clutch-depress starter interlock while the gearbox remains in first gear.
- **WHY:** Without a starter interlock blocking ignition unless the clutch pedal is depressed, turning the key transmits cranking and engine torque through first gear with enough force to overcome the engaged parking brake, causing the vehicle to lurch forward unexpectedly.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Americo Silva turned the ignition key of a 1987 Volvo station wagon left in first gear with the parking brake 'on' and no clutch pedal depressed; the car lurched forward and crushed Manuel Reis's left leg. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-090` — outside_cabin_ignition_cranking (`PRIMARY`)
- **DON'T:** NEVER crank a manual-transmission vehicle by reaching through an open side window from outside the cabin without depressing the clutch pedal or verifying neutral.
- **WHEN:** When demonstrating or checking a running engine on an older manual-transmission vehicle that lacks a clutch-pedal starter interlock.
- **WHY:** Actuating the ignition from beside the vehicle bypasses the seated driver posture that naturally enforces clutch depression and gear verification; if left in first gear, cranking immediately drives the vehicle forward before anyone outside can disengage the key or apply the brake.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Standing beside a 1987 Volvo station wagon, Silva reached through the open driver's window to turn the ignition key without applying the clutch while the car was in first gear, causing it to lurch forward. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-091` — open_hood_bystander_positioning (`PRIMARY`)
- **DON'T:** NEVER stand directly in front of a vehicle's front bumper with the hood open while another person turns the ignition key to start the engine.
- **WHEN:** When inspecting or observing an engine startup on a manual-transmission automobile without a verified neutral state or clutch starter interlock.
- **WHY:** If the transmission is inadvertently in first gear and no starter interlock prevents cranking with the clutch released, engine startup lurches the car straight forward into the open-hood zone, pinning or crushing the observer's lower extremities before any evasive reaction is possible.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Manuel Reis stood in front of a 1987 Volvo station wagon with the hood open to watch the engine run; when Silva cranked the ignition in first gear without a starter interlock, the car lurched forward and crushed Reis's left leg. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-092` — oem_regulatory_compliance_ceiling (`PRIMARY`)
- **DON'T:** NEVER omit a known manual-transmission safety interlock solely because no statute or regulation mandates it at manufacture or no prior injury complaints exist.
- **WHEN:** When engineering or selling manual-transmission passenger vehicles exposed to strict-liability and negligence design-defect claims over unintended forward lurch.
- **WHY:** Absence of statutory or regulatory mandates for starter interlocks and absence of prior complaint logs do not establish non-defectiveness as a matter of law; once a plaintiff's expert raises a triable defect issue, the manufacturer remains exposed to design-defect liability.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Despite no statutes or regulations requiring starter interlocks from manufacture through the 2002 accident and no prior complaints, Volvo and Ford failed to obtain dismissal of design-defect claims on the 1987 Volvo. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-093` — crashworthiness_summary_judgment_proof (`PRIMARY`)
- **DON'T:** NEVER move for summary judgment dismissing an automotive design-defect claim without submitting an engineer or automotive expert affidavit attesting to the vehicle's safety.
- **WHEN:** When an automaker or distributor seeks pretrial summary judgment on strict-liability or negligence design-defect counts contested by a plaintiff's technical expert.
- **WHY:** Relying solely on an absence of prior incident complaints and an absence of statutory safety mandates constitutes sparse evidentiary support that cannot overcome a plaintiff expert's opposing affidavit, leaving a triable issue of fact that defeats summary judgment.
- **PROOF:** Reis v. Volvo Cars of North America, Inc. (N.Y. App. Div. 2010-05-04): Appellate Division affirmed denial of summary judgment on design-defect claims because Volvo and Ford failed to submit an affidavit from an engineer or automotive expert attesting to the 1987 Volvo's safety. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-094` — heavy_vehicle_rear_underride_spacing (`PRIMARY`)
- **DON'T:** NEVER follow closely behind a school bus in a low-slung passenger car without leaving stopping distance for abrupt cross-traffic collision deceleration.
- **WHEN:** When driving a compact passenger vehicle (such as a 2009 Kia Rio) directly behind a school bus in an outer traffic lane adjacent to unsignalized driveways.
- **WHY:** When the lead school bus strikes a crossing vehicle, it decelerates violently while its elevated rear chassis allows a closely trailing passenger car to run into and partially underneath the bus, causing airbag and seatbelt burns plus shoulder, neck, and back injuries.
- **PROOF:** Harbin v. Ward (La. Ct. App. 2014-05-29): After a Livingston Parish school bus collided with a crossing vehicle on South Range Avenue, Leah Harbin's trailing 2009 Kia Rio ran into and partially underneath the school bus, causing airbag/seatbelt burns and shoulder, back, and neck trauma. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-095` — unsignalized_multilane_left_turn (`PRIMARY`)
- **DON'T:** NEVER enter the third lane of an unsignalized three-lane oncoming roadway during a driveway left turn without confirming the far lane is clear of heavy transit vehicles.
- **WHEN:** When exiting a roadside commercial driveway (such as a gas station) across three lanes of opposing traffic with no traffic control lights or signs.
- **WHY:** Clearing the first two oncoming lanes creates false progression confidence while masking or delaying observation of the third lane; entering the third lane without seeing an oncoming school bus triggers a broadside collision and secondary rear-end underride pileup.
- **PROOF:** Harbin v. Ward (La. Ct. App. 2014-05-29): Gertrude Ward exited a gas station to turn left across three southbound lanes without lights or signs, traversed two lanes, entered the third lane without seeing a school bus, was struck on the side, and was assessed 75% fault. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-096` — sudden_emergency_comparative_fault (`PRIMARY`)
- **DON'T:** NEVER assume the Sudden Emergency Doctrine shields a trailing motorist from comparative fault after rear-ending a lead vehicle involved in a cross-traffic collision.
- **WHEN:** When a following vehicle collides with the rear of a lead vehicle (such as a school bus) immediately after the lead vehicle strikes an unexpected crossing car.
- **WHY:** Even where an unsignalized crossing driver creates a sudden roadway hazard with little or no reaction time, appellate review can reject 100% Sudden Emergency exoneration and assign substantial comparative fault (25%) to the trailing driver who failed to avoid rear-ending the bus.
- **PROOF:** Harbin v. Ward (La. Ct. App. 2014-05-29): Although the trial court applied the Sudden Emergency Doctrine to assign 100% fault to the crossing driver, the Louisiana Court of Appeal amended the judgment to allocate 25% fault to trailing driver Leah Harbin. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-097` — cab_forward_frontal_crush_zone (`PRIMARY`)
- **DON'T:** NEVER mount elevated foot controls directly behind the front bumper on a cab-forward truck chassis where the operator's feet sit roughly 11 inches from the leading edge.
- **WHEN:** When designing or manufacturing a low-entry cab-and-chassis vocational truck (such as a garbage truck) with the occupant cab positioned forward of the front wheels.
- **WHY:** Locating elevated brake and accelerator pedals on the cab floor directly behind the front bumper leaves only ~11 inches between the driver's feet and the front exterior of the truck, leaving virtually no structural crush distance to protect lower extremities in frontal impacts.
- **PROOF:** Jackson v. Warrum, 535 N.E.2d 1207 (Ind. Ct. App. 1989): Crane Carrier Co.'s low-entry garbage truck cab sat forward of the front wheels with elevated foot controls directly behind the front bumper, placing the driver's feet approximately 11 inches from the front of the truck. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-098` — vocational_chassis_ergonomic_tradeoff (`PRIMARY`)
- **DON'T:** NEVER drop a cab-forward truck floor to 16 inches for step-free entry ahead of the front axle while mid-mounting the engine if it pushes foot controls into the bumper plane.
- **WHEN:** When packaging a low-entry refuse truck cab-and-chassis with a rear garbage packer box behind a mid-cab engine placed between and behind the driver and passenger seats.
- **WHY:** Removing the outside entry step via a 16-inch cab floor forward of the front wheels and placing the engine behind/between the seats compresses operator legroom toward the nose, forcing elevated foot pedals directly behind the front bumper and exposing the feet at 11 inches from impact.
- **PROOF:** Jackson v. Warrum, 535 N.E.2d 1207 (Ind. Ct. App. 1989): Crane Carrier Co.'s 1978/1981 low-entry refuse chassis achieved step-free 16-inch entry ahead of the front wheels with the engine between/behind seats, resulting in elevated pedals 11 inches behind the truck's front face. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUTO-099` — automotive_voltage_drop_diagnostics (`PRIMARY`)
- **DON'T:** NEVER attempt to diagnose high-resistance starting or charging cables with a voltmeter on an unloaded static circuit without energizing a load such as the high-beam headlights.
- **WHEN:** When testing power or ground path integrity between under-hood jump studs and a hidden battery (such as inside a fender liner) on a slow-crank complaint.
- **WHY:** An unloaded conductor or corroded connection shows near-zero potential difference on a voltmeter because no current is flowing; only under electrical load does circuit resistance produce a measurable voltage drop across the fault.
- **PROOF:** South Main Auto LLC ('Another Lesson In Voltage Drop - Don't Skip The Basics!') on a 2008 Dodge Avenger 3.5L with intermittent slow crank, turning on the high beams to load the circuit while measuring voltage across the under-hood jump studs. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-101` — ignition_coil_spark_testing (`PRIMARY`)
- **DON'T:** NEVER hold an ignition coil boot or test lead with bare hands or metal pliers during a live cranking spark test; use plastic pliers and a grounded silicone test lead inserted into the boot.
- **WHEN:** When verifying ignition coil output on a misfiring cylinder during engine cranking by checking for a bright blue ~0.5-inch spark jump.
- **WHY:** Secondary ignition coils fire high-voltage sparks continuously while cranking; fingers or conductive pliers near the coil boot provide a path to ground and deliver a severe electrical shock instead of cleanly testing the ~0.5-inch air gap.
- **PROOF:** Car Wizard ('Advanced Diagnostic Tips from the CAR WIZARD: Tips 1-5') demonstrating coil-on-plug spark testing on a 2005 Toyota RAV4 cylinder 1 misfire using plastic pliers, grounded silicone leads, and a 0.5-inch bright blue spark check. ([source](https://www.youtube.com/watch?v=a8N9nLQYqSM))

### `AUTO-103` — automotive_electrical_resistance_testing (`PRIMARY`)
- **DON'T:** NEVER pass or condemn an automotive electrical component from a raw ohmmeter resistance reading without matching the component's temperature to the repair manual's test specification.
- **WHEN:** When measuring component resistance in ohms across automotive coils, solenoids, actuators, or sensors during electrical diagnostics.
- **WHY:** Electrical resistance changes substantially as components heat up or cool down, so testing outside the repair manual's specified temperature yields deceptive ohm readings that cause false passes or false replacements.
- **PROOF:** The Car Care Nut ('Learn How to Diagnose and Fix Car Electrical Problems Series | Part 1') explaining from Toyota and Lexus repair experience that resistance checks confuse mechanics because manuals specify ohms at a specific temperature. ([source](https://www.youtube.com/watch?v=CGEd3SMsoLE))

### `AUTO-104` — automotive_electrical_system_architecture (`PRIMARY`)
- **DON'T:** DO NOT assume every automotive circuit operates at a 12-to-14V battery/charging level when probing vehicle wiring, as subsystems and reference buses also run on 5V, 24V, and 48V.
- **WHEN:** When probing reference wires, diagnosing control-module inputs, or evaluating operating voltage across unfamiliar vehicle subsystems.
- **WHY:** Treating a 5V sensor reference as a dead 12V feed—or feeding 12V into a 5V bus—causes misdiagnosis or fries low-voltage control electronics, while 24V/48V architectures violate 12V diagnostic thresholds.
- **PROOF:** The Car Care Nut ('Learn How to Diagnose and Fix Car Electrical Problems Series | Part 1') noting that while standard automotive circuits run at 12V (14V charging), specific vehicle systems operate at 5V, 24V, or 48V. ([source](https://www.youtube.com/watch?v=CGEd3SMsoLE))

### `AUTO-105` — engine_compression_diagnostics (`PRIMARY`)
- **DON'T:** NEVER rely on an audible by-ear cranking cadence check to clear engine compression on a V-engine; disable all fuel injectors and run a scan-tool cranking speed variation (relative compression) test.
- **WHEN:** When diagnosing multi-cylinder or whole-bank misfires on a V-configuration engine (such as a Honda 3.5L V6 or Ford Ranger V6) that cranks evenly without an obvious lope.
- **WHY:** If an entire cylinder bank loses compression simultaneously on an alternating-bank firing order (every other cylinder, e.g., 4-5-6 in 1-4-2-5-3-6), the engine spins uniformly fast with no individual low-cylinder hitch, deceiving the human ear.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') recounting getting burned by ear on a dead-bank Ford Ranger and showing on a 2015 Honda Pilot 3.5L that disabling injectors and running cranking speed variation exposes bank-wide compression issues. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-106` — pcm_misfire_strategy_diagnostics (`PRIMARY`)
- **DON'T:** NEVER trust a live misfire counter that stops incrementing after a few seconds of rough running, or assume the sudden steady miss is permanent mechanical failure without an ignition reset.
- **WHEN:** When monitoring live cylinder misfire PIDs after startup and noticing the engine tone abruptly change before misfire counts stop climbing.
- **WHY:** Once misfires exceed a threshold, the PCM enters self-preservation mode, disables fuel injectors to the affected cylinders, and halts the misfire counter—making active misfires disappear from live counters while the engine runs on fewer cylinders.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') observing on a 2015 Honda Pilot 3.5L that after brief misfiring the engine abruptly changed tone, shut off fuel injectors, and froze the live misfire counter until reset. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-108` — oil_control_solenoid_diagnostics (`PRIMARY`)
- **DON'T:** NEVER declare an oil-control or cylinder-deactivation solenoid good just because it clicks and snaps during a scan-tool bi-directional actuation test.
- **WHEN:** When testing a Honda Valve Pause System (VPS) or similar oil-actuated solenoid while live oil pressure switch PIDs show unintended activation at startup.
- **WHY:** An electrical click only confirms coil continuity and armature travel, not hydraulic sealing; a distorted, loose, or ridged pintle still bleeds pressurized oil past the tiny port and falsely actuates the valvetrain circuit.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') commanding a new aftermarket VPS solenoid on a 2015 Honda Pilot 3.5L—it clicked loudly on bi-directional test yet leaked oil pressure because its loose pintle had a chewed ridge that failed to seal. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-110` — variable_cylinder_management_triage (`PRIMARY`)
- **DON'T:** DO NOT condemn the PCM, wiring harness, or mechanical valvetrain when a rocker-arm oil pressure switch reads active at startup without unplugging the switch connector first.
- **WHEN:** When scan-tool live data shows a front or rear rocker-arm oil pressure switch turning on the instant oil pressure builds at startup while VPS should be off.
- **WHY:** Leaving the switch plugged in blurs electrical shorts with hydraulic leaks; unplugging it immediately proves whether the switch/wiring is shorted or whether a leaking spool solenoid is actually sending oil pressure to the switch.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') unplugging the front and rear rocker-arm oil pressure switches on a 2015 Honda Pilot 3.5L while watching live PIDs to prove the switch was seeing real unintended oil pressure rather than an electrical short. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-111` — interference_engine_road_testing (`PRIMARY`)
- **DON'T:** NEVER aggressively rev a high-mileage interference engine past VTEC engagement during post-repair verification without confirming whether the ~100,000-mile timing belt service has been performed.
- **WHEN:** When performing high-RPM verification on a customer interference engine past its ~100,000-mile belt interval (such as a 127k-mile Honda 3.5L V6) with unverified service records.
- **WHY:** High-RPM snap revs stress an overdue, aged timing belt; if the belt snaps or jumps teeth on an interference engine, pistons strike open valves and destroy the cylinder heads during a routine check.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') backing off the throttle immediately upon hearing VTEC on a 127k-mile 2015 Honda Pilot 3.5L because the 100K timing belt replacement history was unknown. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-119` — fuel_pump_circuit_isolation (`PRIMARY`)
- **DON'T:** NEVER replace an engine control module for a dead fuel pump before jumpering the relay load side and testing the control circuit with a wiring diagram and scan tool.
- **WHEN:** A vehicle cranks without priming the fuel pump and previous parts-swappers suspect a bad ECM.
- **WHY:** Bypassing the fuel pump relay immediately proves whether the pump, load wiring, and engine run systems work; skipping this load-vs-control isolation with a wiring diagram and bidirectional scan tool leads to condemning healthy ECMs over a missing power-side or ground-side relay command.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L where prior mechanics tried multiple brain boxes: used a rocker-switch relay bypass to start and run the engine on the original ECM, proving the load side worked and isolating the fault to the relay control circuit. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-120` — fuel_system_shop_safety (`PRIMARY`)
- **DON'T:** NEVER run a jumpered fuel pump or start the engine inside a closed shop bay when gasoline is spraying from an unsealed fuel filter or line leak.
- **WHEN:** Energizing a fuel pump relay bypass switch on a vehicle with a known or newly exposed undercarriage fuel leak.
- **WHY:** A relay jumper drives the fuel pump continuously at full pressure regardless of engine rotation, spraying raw gasoline onto the shop floor; closed bay doors or cranking/starting sparks risk igniting pooling fuel and vapors.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L: after jumpering the relay revealed gas spraying under the vehicle from a prior fuel filter job, he placed a catch pan underneath, opened the shop doors, and refused to start the engine. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-121` — battery_terminal_electrical_triage (`PRIMARY`)
- **DON'T:** DO NOT perform ECM or fuel-pump control diagnostics on a dead battery with a stripped, spinning side-post negative terminal without stabilizing voltage first.
- **WHEN:** A no-start vehicle arrives with discharged batteries and a stripped negative cable terminal that spins without tightening.
- **WHY:** Low battery state of charge combined with an unseated spinning negative terminal causes erratic voltage drops and poor ground reference under load, triggering misleading ECM and relay behavior that masks the primary circuit fault.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L: connected a battery maintainer and jump pack after finding dead batteries and a right-side negative terminal spinning freely in circles before plugging in his scan tool. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-122` — catalytic_converter_o2_diagnostics (`PRIMARY`)
- **DON'T:** NEVER pronounce a catalytic converter healthy solely because the downstream O2 sensor holds steady at 600-800 mV while idling or revving with no load in the bay.
- **WHEN:** Evaluating P0420 or P0430 catalyst efficiency codes using live scan-tool oxygen sensor waveforms while parked in the service bay.
- **WHY:** A borderline catalyst can retain enough residual oxygen storage to smooth out light, unloaded bay exhaust pulses and hold a flat downstream trace, only to be overwhelmed by extra fuel and airflow under road load and re-trigger P0420/P0430.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander with P0430: warned viewers not to be tricked by a steady downstream O2 trace sitting in the bay with no load, noting converters frequently fail once driven down the road under extra fuel and air. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-123` — catalytic_converter_poisoning (`PRIMARY`)
- **DON'T:** DO NOT assume a catalytic converter is intact just because exhaust flow is unrestricted and the converter is not physically plugged or overheated.
- **WHEN:** Checking P0420/P0430 codes on an engine with a history of burning antifreeze or engine oil, such as after cylinder head repairs.
- **WHY:** Coolant and oil contamination chemically poison the catalyst washcoat without melting or clogging the substrate; the exhaust flows freely with no plugging symptoms while oxygen-storage capacity drops to zero and triggers catalyst efficiency codes.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander after cylinder head replacement: showed the Bank 2 converter never plugged up at all yet was chemically trashed by prior antifreeze and oil consumption, causing downstream O2 to mirror upstream switching. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-125` — starting_charging_voltage_drop (`PRIMARY`)
- **DON'T:** NEVER replace a starter or battery—or stop at a 20 mA parasitic draw check—for an intermittent slow crank without performing a loaded voltage-drop test.
- **WHEN:** A vehicle complains of intermittent slow cranking needing occasional jump packs despite a new battery, new starter, and low (~20 mA) parasitic draw.
- **WHY:** Resistance in cables, fuses, relays, terminals, or grounds only produces a voltage drop when current flows; swapping healthy starters and batteries or hunting tiny overnight draws leaves the high-resistance path untouched and the slow crank unresolved.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L slow crank: after another shop replaced the starter and battery and cleaned a top ground wire, he confirmed only ~20 mA parasitic draw and diagnosed the true fault via loaded voltage-drop testing. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-126` — electrical_circuit_testing (`PRIMARY`)
- **DON'T:** DO NOT test for voltage drop across a battery cable, ground, or starter feed circuit with all electrical loads switched off.
- **WHEN:** Measuring potential difference between two same-polarity points (such as negative jump post to negative battery post) to isolate hidden circuit resistance.
- **WHY:** A voltmeter reads zero volts across even a badly corroded wire, loose terminal, or failing connection when zero current flows; an active electrical load such as high-beam headlights is mandatory to force current through the resistance and make the voltage drop measurable.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L: connected voltmeter leads across the remote battery studs and deliberately turned on the high-beam headlights as an initial load to expose the voltage loss in the circuit. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-127` — remote_battery_diagnostics (`PRIMARY`)
- **DON'T:** NEVER assume a healthy 12.48 V reading across remote under-hood jump studs means full cranking voltage is available on a fender-liner battery vehicle.
- **WHEN:** Checking battery voltage at accessible under-hood jump posts on vehicles with hidden battery locations such as a 2008 Dodge Avenger.
- **WHY:** Open-circuit voltage at remote studs only measures static potential without current flow; it completely masks resistance along the buried positive and negative cables, connections, and terminals that collapses voltage the moment cranking load hits.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2008 Dodge Avenger 3.5L with the battery buried in the fender liner: measured 12.48 V across the remote under-hood studs and demonstrated that hidden cables and connections between the battery and studs still drop voltage as soon as high beams draw current. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-130` — ev_hv_eye_protection (`PRIMARY`)
- **DON'T:** DO NOT wear standard prescription glasses or unshielded eyewear without ANSI Z87+ and side shields near HV systems.
- **WHEN:** Inspecting, testing, or disassembling hybrid and EV high-voltage systems operating up to 700+ volts.
- **WHY:** Regular glasses lack ANSI Z87+ high-impact resistance, side shields against lateral debris, and the 2 mm minimum lens thickness of Z87-2+ prescription safety glasses, exposing eyes to arc-flash fragments unless covered by Z87+ over-glasses or a face shield.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', demonstrating Z87+ safety glasses with side shields and Z87-2+ 2mm-thick prescription safety lenses vs. requiring a face shield or over-glasses. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-131` — ev_hv_arc_clothing (`PRIMARY`)
- **DON'T:** DO NOT wear synthetic or easily combustible outer clothing when working around hybrid and electric vehicle HV circuits.
- **WHEN:** Performing hands-on diagnostics or repairs on hybrid or electric vehicles with energized high-voltage components.
- **WHY:** Synthetic and easily combustible fabrics ignite rapidly and melt onto skin during an electrical arc or short circuit, whereas cotton clothing resists ignition and burns slowly enough to reduce severe burn injury.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', specifying cotton work clothing for its slow-burning resistance around HV systems. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-132` — ev_hv_footwear_dielectric (`PRIMARY`)
- **DON'T:** DO NOT rely on Electrical Hazard (EH) rated work boots to insulate against high voltage when the boots are wet.
- **WHEN:** Working on 400V-700V+ hybrid or electric vehicle systems on damp shop floors or in wet weather.
- **WHY:** An EH rating only guarantees withstanding 18,000 volts at 60 Hz for 1 minute with <=1 mA leakage current under dry conditions; water bridges the sole and upper, creating a conductive path to ground through your body.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', reading the ASTM EH boot tag spec of 18,000V at 60 Hz for 1 minute with <=1 mA leakage strictly in dry conditions. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-133` — ev_hv_glove_recertification (`PRIMARY`)
- **DON'T:** DO NOT use Class 0 (1,000V AC) insulating gloves more than 6 months after opening the box or if unopened over 1 year past test date.
- **WHEN:** Selecting Class 0 linesman rubber gloves for hybrid or EV high-voltage testing and service.
- **WHY:** Once unsealed and exposed to atmospheric air, rubber insulating gloves lose guaranteed dielectric integrity within 6 months (and 12 months on the shelf), risking silent current leakage through aged rubber at 400V-1,000V.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', comparing Salisbury Class 0 glove box shelf dates (9/16 and 6/17) against the 6-month opened-use recertification clock. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-134` — ev_hv_glove_disposal (`PRIMARY`)
- **DON'T:** DO NOT discard expired or failed Class 0 high-voltage gloves intact; cut them up before throwing them away.
- **WHEN:** Decommissioning Class 0 insulating gloves that have passed their 6-month in-service window or failed leak testing.
- **WHY:** An intact expired glove left in a shop bin or toolbox can be mistaken for a certified pair and worn by another technician on a live 400V-700V circuit, resulting in electrocution from compromised dielectric rubber.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', warning that gloves past 6 months out of the box must be recertified or physically cut up before disposal. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-136` — ev_hv_glove_preuse_leak_test (`PRIMARY`)
- **DON'T:** DO NOT put on Class 0 high-voltage gloves without first performing a visual check and air-inflation leak test every single time.
- **WHEN:** Immediately before donning rubber HV gloves to touch any hybrid or electric vehicle high-voltage circuit.
- **WHY:** Sharp underhood sheet metal and fasteners create invisible pinholes, cuts, or scrapes in rubber, and surface contamination can conduct past the cuff; rolling the cuff or pumping with a bellows glove inflator catches leaks before live voltage reaches your skin.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', demonstrating rolling-cuff air trapping and a $300 Salisbury bellows glove inflator to inspect wrists and palms for pinholes. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-137` — ev_hv_leather_protectors (`PRIMARY`)
- **DON'T:** DO NOT work on sharp vehicle hardware wearing bare Class 0 rubber gloves without leather outer protector gloves.
- **WHEN:** Removing covers, turning wrenches, or reaching around sharp brackets near live EV/HV components.
- **WHY:** Automotive brackets, threads, and stamped edges will puncture or slice unprotected Class 0 rubber on the first contact, destroying the 1,000V insulation barrier while your hand is inches from energized terminals.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', explaining why a 3-glove stack with cinched leather outer gloves is needed to stop sharp automotive parts from ruining rubber HV gloves. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-138` — ev_hv_leather_glove_contamination (`PRIMARY`)
- **DON'T:** DO NOT keep wearing dirty, grease-contaminated leather outer protector gloves over Class 0 rubber gloves without cleaning them.
- **WHEN:** Reusing leather over-gloves across multiple hybrid and EV high-voltage service procedures.
- **WHY:** As leather protector gloves absorb shop dirt, oil, and moisture, the outer surface becomes electrically conductive, creating a surface tracking path across the glove that compromises the electrical isolation barrier.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', pointing to used classroom leather outer gloves and warning that accumulated dirt turns the outer leather itself conductive. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-139` — ev_hv_two_glove_rule (`PRIMARY`)
- **DON'T:** DO NOT wear a Class 0 high-voltage insulating glove on only one hand while leaving the other hand bare.
- **WHEN:** Probing, disconnecting, or working anywhere inside a hybrid or electric vehicle high-voltage bay.
- **WHY:** During complex tasks you will either forget which hand is uninsulated and grab a live component, or slip and instinctively brace yourself with your bare hand on an energized terminal, completing a lethal hand-to-hand circuit across your heart.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', stating the strict two-glove rule so a technician never forgets or instinctively braces with an unprotected hand. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-142` — tesla_ancillary_bay_live_hv (`PRIMARY`)
- **DON'T:** DO NOT remove the aluminum ancillary bay ('penthouse') cover on a Tesla Model 3 or Model Y without HV disable training, completing the disable procedure, and wearing Class 0 gloves.
- **WHEN:** Opening the rear under-seat ancillary bay on a Tesla Model 3/Y HV pack to access the PCS, HVC, or DC-DC converter.
- **WHY:** Even after disabling the vehicle's external high-voltage system and performing a live-dead-live check, removing the ancillary bay cover exposes internal battery module positive and negative studs carrying 400V+ DC that cannot be disabled.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', issuing an explicit warning while wearing Class 0 gloves before unbolting the 2019 Model 3 Standard Range ancillary bay cover. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-143` — tesla_ancillary_bay_contactors (`PRIMARY`)
- **DON'T:** DO NOT assume terminals inside an opened Tesla Model 3/Y ancillary bay are de-energized just because the main contactors are open.
- **WHEN:** Measuring voltage or servicing components inside the Model 3/Y ancillary bay with the HV system shut down.
- **WHY:** Because the positive and negative contactors are normally open, probing across the downstream contactor side reads 0 volts, lulling technicians into complacency while the upstream battery studs under the terminal covers remain live at ~400V DC.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', showing 0V on the switched side of the normally-open contactors vs. live ~400V DC between the battery module positive and negative studs under their covers. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-148` — tesla_hv_deenergization_sequence (`PRIMARY`)
- **DON'T:** DO NOT remove the ancillary bay cover or service the VC front connectors on a Tesla Model 3 or Model Y before disconnecting the 12V/16V low-voltage battery as part of the HV disabling procedure.
- **WHEN:** Preparing to remove the front ancillary bay cover or unplug any of the six connectors under the VC front protective shield on a Tesla Model 3 or Model Y.
- **WHY:** Low-voltage battery disconnection is a required step of the HV disabling procedure before exposing VC front; leaving the 12V or 16V battery live keeps contactor logic and high-current DC-to-DC power distribution energized while unshielding the six VC front harnesses.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" notes on both the 2022 Model Y (16V battery) and Model 3 (12V lead-acid battery) that the low-voltage battery is disconnected as part of the high-voltage disabling procedure to remove the ancillary bay cover and access VC front. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-152` — hv_cable_emi_shield_handling (`PRIMARY`)
- **DON'T:** DO NOT treat orange Tesla high-voltage cables as single-conductor insulated wires when stripping jackets, inspecting chaffing, or repairing cable ends.
- **WHEN:** Inspecting outer jacket abrasion or repairing terminations along the 74 feet (22.56 m) of orange HV cabling on a Tesla Model S.
- **WHY:** Directly beneath the outer orange jacket lies a metallic EMI shield bonded to chassis/12V ground at the cable ends; nicking through into the inner insulation or bridging the shield to the HV core creates a direct HV-to-chassis isolation fault and arc hazard.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" cuts open a Model S orange HV cable to reveal an inner 50 mm² copper core, inner insulation, an outer conductive EMI shield layer terminated to chassis/12V ground, and an outer jacket. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-153` — tesla_hv_cable_ampacity_substitution (`PRIMARY`)
- **DON'T:** DO NOT substitute 50 mm² Tesla Model S charge-port HV cables into higher-current charging circuits engineered for 95 mm² conductors like the Model 3.
- **WHEN:** Sourcing replacement orange high-voltage charge cables or adapting charging harnesses across different Tesla vehicle platforms.
- **WHY:** Halving the copper cross-section from 95 mm² down to 50 mm² in a high-rate charging circuit creates excessive I²R heating, melting cable insulation and overheating terminal lugs during sustained fast-charge current.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" measures the Model S charge-receptacle cable inner core at ~8 mm diameter (50 mm²) and contrasts it with the Model 3's 95 mm² cable required for its higher charging rate. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-154` — tesla_charge_port_dual_mode_assumptions (`PRIMARY`)
- **DON'T:** DO NOT assume the two orange HV cables between a Tesla Model S charge receptacle and onboard charger carry only AC power or fixed polarity.
- **WHEN:** Probing, diagnosing, or tracing faults on the 7-foot orange HV cables running from the left-rear charge port to the under-seat onboard charger module on a Model S.
- **WHY:** Those same two conductors multiplex 120V AC, 240V AC (48A / 11.52 kW max), and ~400V+ DC fast-charge power (where internal positive and negative contactors bypass the AC-to-DC boards completely); assuming AC-only or fixed line polarity causes misdiagnosis and dangerous meter setups.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" traces both 7-foot charge-port cables to the onboard charger inlets and shows they carry L1/Neutral on Level 1 AC, L1/L2 on Level 2 AC, and DC Positive (left) / DC Negative (right) during DC Supercharging. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-156` — tesla_hvil_reed_switch_cover_trap (`PRIMARY`)
- **DON'T:** DO NOT lift protective covers or leave HV cable plugs unseated on Tesla power electronics while expecting the main HV battery contactors to close.
- **WHEN:** Testing high-voltage operation or diagnosing a contactor-open fault after removing the "warranty void if removed" onboard charger lid or servicing HV plugs on a Model S.
- **WHY:** Every high-voltage component ties into the series High Voltage Interlock Loop (HVIL); lifting the charger cover separates its magnet from the internal reed switch, and any unseated HV plug opens its socket micro-switch, immediately forcing the main battery contactors open across the vehicle.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" demonstrates both a cover-mounted magnet/reed switch on the onboard charger lid and micro-switches on the HV cable sockets that open the HVIL interlock circuit and drop out battery contactors. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-157` — tesla_hv_terminal_torque_and_ppe (`PRIMARY`)
- **DON'T:** DO NOT unbolt or re-tighten internal HV busbar nuts inside the Tesla onboard charger or rapid splitter without HV PPE, insulated tools, and calibrated torque specs.
- **WHEN:** Securing or removing the two bolted HV input lugs inside the Model S onboard charger module or servicing the rapid splitter output cables.
- **WHY:** Because the rapid splitter connects straight to HV battery positive and negative and carries up to 48A AC / Supercharger DC, working without HV PPE/insulated tools risks fatal shock, while improper lug torque creates high-resistance joints that overheat, arc, or damage the busbars.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" warns that live vehicle service requires HV gloves, PPE, insulated tools, and service procedures, and notes the charger busbar nuts/bolts have specific torque specs while the rapid splitter connects directly to HV battery positive and negative. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-158` — toyota_phev_battery_refrigerant_cooling (`PRIMARY`)
- **DON'T:** DO NOT open the cooling ports on a Toyota RAV4 Prime or 2nd-gen Prius Prime HV battery expecting liquid glycol coolant instead of pressurized A/C refrigerant.
- **WHEN:** Disconnecting thermal lines to drop, open, or rebuild the 18.115 kWh underbody HV battery on a 2021+ Toyota RAV4 Prime/PHEV or 2nd-gen Prius Prime.
- **WHY:** Toyota circulates air-conditioning refrigerant directly through aluminum cooler sheets beneath the four cell stacks rather than glycol coolant; cracking the refrigerant inlet/outlet ports without recovering the A/C system vents pressurized refrigerant and introduces moisture contamination into the A/C circuit.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" explains that the RAV4 Prime and 2nd-gen Prius Prime HV batteries use A/C refrigerant flowing through dual cooler sheets inside the pack to remove cell heat. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-160` — toyota_prismatic_cell_capacity_mixing (`PRIMARY`)
- **DON'T:** DO NOT mix 25 Ah prismatic cells from a 1st-gen Prius Prime into a Toyota RAV4 Prime or 2nd-gen Prius Prime 51 Ah pack even though their box dimensions are identical.
- **WHEN:** Sourcing individual prismatic 3.7V cells or replacement stacks to repair a 96-cell (355.2V, 18.115 kWh) RAV4 Prime or 2nd-gen Prius Prime HV battery.
- **WHY:** Because the 25 Ah and 51 Ah prismatic cells have identical external dimensions, installing a 25 Ah cell in series with 51 Ah cells causes severe state-of-charge divergence, forcing the lower-capacity cell into premature over-discharge and overcharge and triggering pack failure.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" shows a 1st-gen Prius Prime 25 Ah prismatic cell alongside the RAV4 Prime pack and notes both share exact outer dimensions while differing in amp-hour capacity (25 Ah vs 51 Ah). ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-161` — toyota_rav4_prime_non_sequential_stack_layout (`PRIMARY`)
- **DON'T:** DO NOT assume the four cell stacks in a Toyota RAV4 Prime HV battery sit or wire in sequential 1-2-3-4 physical order across the tray.
- **WHEN:** Installing cell stacks, routing HV series jumpers, or probing stack terminals inside an opened 355.2V Toyota RAV4 Prime / PHEV battery pack.
- **WHY:** Stack #3 sits physically beside stack #1 instead of stack #2, while the series HV path jumps from #1 to #2 before returning through the junction box to #3 and through the MSD to #4; assuming adjacent stacks are sequential steps in the 355.2V chain causes misrouted voltage/temp harnesses and dead-short arc hazards.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" demonstrates installing stack #1 on the far left, then stack #3 immediately next to it (physical layout 1-3-2-4), while series HV wiring routes from #1 to #2 via cable, #2 to #3 via junction box, and #3 to #4 via the MSD connector. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-162` — toyota_msd_partial_pack_voltage_hazard (`PRIMARY`)
- **DON'T:** DO NOT treat the internal cell stacks of a Toyota RAV4 Prime HV battery as voltage-free after pulling only the Manual Service Disconnect (MSD) lever.
- **WHEN:** Servicing, clamping, or probing inside an opened Toyota RAV4 Prime / PHEV or 2nd-gen Prius Prime HV battery pack after removing the MSD lever from the rear cover.
- **WHY:** Removing the MSD lever only opens the series link between stack #3 and stack #4, leaving each 24-cell stack live at 88.8V nominal and stacks #1–#3 linked across the jumper cable and junction box up to 266.4V nominal—well above lethal DC voltage thresholds if contacted without HV PPE.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" shows each 24-cell stack is 88.8V nominal and the MSD lever only breaks the series connection between cell stack #3 and cell stack #4. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-165` — hv_battery_junction_block_assembly (`PRIMARY`)
- **DON'T:** NEVER handle the junction block bus terminals or main positive/negative output leads as de-energized once the high-voltage junction block is installed on the cell stacks.
- **WHEN:** During battery pack reassembly as soon as the high-voltage junction block is installed and stack 2 is bridged to stack 3 before the ECUs or cover are fitted.
- **WHY:** Even with the internal low-voltage harness, voltage sensing computer, and battery ECU still uninstalled, seating the junction block completes the full 96-cell series string across all four stacks, immediately energizing the positive and negative terminals to ~355V DC nominal (and higher when charged).
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 4) demonstrating that seating the junction block finishes connecting all four cell stacks in series (stack 2 through the junction block to stack 3), putting ~355V nominal (up to ~4.05V per cell when fully charged) across the overall positive and negative terminals. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-167` — hv_multimeter_cat_rating (`PRIMARY`)
- **DON'T:** NEVER use a digital multimeter marked only with a 1,000V rating and a lightning symbol that lacks an explicit CAT III (Category III) rating on hybrid or EV high-voltage systems.
- **WHEN:** When probing voltage or verifying high-voltage system disablement on a hybrid or electric vehicle carrying 300V DC at rest up to 500V DC with the engine running.
- **WHY:** A meter displaying only a 1,000V terminal rating without Category III certification lacks the internal insulation required to endure an extended connection to a high-energy automotive HV bus, creating an internal breakdown and arc hazard in the technician's hand.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) contrasting a 1,000V meter showing only a lightning bolt against a CAT III 1,000V meter required for safe extended connections to 300V–500V DC hybrid/EV systems. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-168` — hv_insulating_glove_inspection (`PRIMARY`)
- **DON'T:** NEVER put on high-voltage rubber insulating gloves without shaking air into them and rolling the cuff tightly to verify they hold air immediately before every use.
- **WHEN:** Immediately prior to every high-voltage disable procedure or service task around exposed 300V–500V DC hybrid or electric vehicle components.
- **WHY:** Even a microscopic puncture invisible to visual inspection behaves like a breach in a running engine's spark plug boot, allowing 300V–500V DC to jump directly through the hole into the technician's skin and seek ground.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) demonstrating the pre-use air-retention roll test and warning that a pinhole in a rubber glove acts like a hole in a spark plug boot where high voltage jumps to skin. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-169` — hv_insulating_glove_compliance (`PRIMARY`)
- **DON'T:** NEVER use high-voltage rubber insulating gloves without checking the wrist-stamped date code against OSHA testing and replacement intervals.
- **WHEN:** Before equipping primary rubber insulating gloves to disable or service a 300V–500V DC hybrid or full-electric vehicle system.
- **WHY:** Insulating rubber degrades over time even without visible tears; gloves used beyond their OSHA-mandated retest or replacement window can suffer dielectric breakdown under 300V–500V DC load.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) instructing technicians to read the date code stamped on the glove wrist and verify it against OSHA requirements for retesting or replacement before relying on the gloves. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-170` — hv_ppe_mechanical_protection (`PRIMARY`)
- **DON'T:** NEVER work on high-voltage vehicle systems wearing the rubber insulating gloves alone without putting their matched leather outer protector gloves over them.
- **WHEN:** Whenever handling tools, fasteners, brackets, or service disconnects inside a hybrid or EV high-voltage work zone while wearing rubber insulating gloves.
- **WHY:** The primary rubber insulating gloves tear and puncture easily against sharp vehicle edges or tools; omitting the matched leather outer gloves exposes the rubber to pinholes that defeat dielectric protection against 300V–500V DC.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) stressing that matched leather protector gloves must be worn over the rubber gloves—despite feeling awkward—specifically to keep the technician from poking a hole in the rubber while working on the car. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-171` — hv_ppe_ground_isolation (`PRIMARY`)
- **DON'T:** NEVER perform hybrid or electric vehicle high-voltage service wearing conductive or non-rubber-soled footwear instead of rubber-soled boots.
- **WHEN:** Whenever standing on the shop floor while executing a high-voltage disable or servicing 300V–500V DC hybrid/EV components.
- **WHY:** Footwear lacking insulating rubber soles compromises secondary electrical isolation to the shop floor, allowing an accidental HV contact to complete a potentially lethal circuit through the body to ground.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) specifying rubber-soled boots as required personal protective equipment alongside CAT III meters and tested insulating gloves for 300V–500V DC vehicle service. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-172` — ev_hybrid_hv_disable_protocol (`PRIMARY`)
- **DON'T:** NEVER skip or improvise the OEM service-information high-voltage disable procedure when repair instructions call for disabling the HV system.
- **WHEN:** Before performing any mechanical or electrical service procedure on a hybrid or full-electric vehicle where OEM service information specifies HV disablement.
- **WHY:** Hybrid and EV battery packs hold at least 300V DC statically and climb up to 500V DC when the engine runs; bypassing or guessing the vehicle-specific OEM disable sequence leaves lethal high voltage active on downstream cabling and components.
- **PROOF:** Garage Gurus (Working On High Voltage Vehicles, Part 1) warning that hybrid/EV packs carry lethal 300V+ DC (up to 500V DC with the engine running) and technicians must follow service information on if, when, and how to disable the system. ([source](https://www.youtube.com/watch?v=t_jDdsC5UBc))

### `AUTO-173` — motorcycle_airbag_certification (`PRIMARY`)
- **DON'T:** NEVER assume that two motorcycle airbags offer equivalent impact protection just because both carry CE certification.
- **WHEN:** Evaluating or purchasing CE-approved motorcycle airbag vests and jackets across European and French brands.
- **WHY:** CE certification only requires passing a chosen standard rather than the same standard; EN1621-4 uses a narrow curbstone striker and hemispherical anvil (2.5 kN Level 2 cap), whereas CRITT uses a wide 130 mm flat striker on a 300 mm flat anvil, masking severe narrow-impact deficits.
- **PROOF:** Bennetts BikeSocial airbag review comparing CE-certified EN1621-4 airbags (0.7–2.0 kN transmitted) against CRITT-certified bladders without hard protectors (32–37.3 kN transmitted under the curbstone striker). ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-174` — motorcycle_armor_impact_testing (`PRIMARY`)
- **DON'T:** DO NOT fixate on the 9 kN transmitted force limit from 50 J lab tests as a literal predictor of real-world crash survival.
- **WHEN:** Comparing EN1621 Level 2 passive armor specifications against real-world highway crash impact energies.
- **WHY:** Lab certifications drop only 50 J onto rigid anvils for repeatability, which is tiny compared to 7,667.2 J at 30 mph; armor mitigates injury alongside human body flex and displacement rather than absorbing total crash energy on its own.
- **PROOF:** Bennetts BikeSocial breakdown of EN1621 lab methodology contrasting the 50 J striker test and 9 kN Level 2 back-protector limit against the 7,667.2 J kinetic energy of an 85.4 kg UK rider at 30 mph. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-175` — motorcycle_airbag_certification (`PRIMARY`)
- **DON'T:** NEVER compare EN1621-4 transmitted force figures (<=2.5 kN) directly against CRITT SRA star rankings or legacy 14 kN limits.
- **WHEN:** Cross-shopping EN1621-4 certified airbags against French CRITT-certified airbag vests or jackets.
- **WHY:** CRITT spreads 50 J over a 130 mm diameter flat striker and 300 mm square flat anvil (and newer versions measure acceleration in G without publishing point weights), whereas EN1621-4 concentrates impact through a narrow curbstone striker on a curved anvil.
- **PROOF:** Bennetts BikeSocial investigation of EN1621-4 versus French CRITT SRA rankings, noting CRITT hides its point distribution across coverage, trigger times, and force, and shifted from 14 kN to G-acceleration metrics. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-176` — motorcycle_airbag_impact_mitigation (`PRIMARY`)
- **DON'T:** NEVER rely on a CRITT-certified airbag chest or back bladder alone without a passive hard protector installed.
- **WHEN:** Riding with CRITT-certified airbag systems whose bladders lack internal filaments or segmentation to prevent gas displacement.
- **WHY:** On narrow curbstone-like impacts without a rigid load-spreading protector over or under the bladder, gas inside the bladder displaces sideways on contact, letting the striker bottom out and clang directly onto the body.
- **PROOF:** Bennetts BikeSocial 50 J curbstone-striker test where a Furygan In&motion chest bladder alone transmitted 37.3 kN (dropping to 7.2 kN with a passive protector) and a Helite Turtle 2 transmitted 32 kN at the unprotected chest versus 2.5 kN under its rear passive protector. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-177` — motorcycle_airbag_lab_artifacts (`PRIMARY`)
- **DON'T:** DO NOT trust single-point 90-degree chest impact lab test results where a hard inflator or gas canister sits directly under the striker zone.
- **WHEN:** Evaluating third-party lab chest-deflection impact scores on mechanically triggered airbags with chest-mounted hardware.
- **WHY:** A rigid canister or inflator centered under a strict 90-degree lab drop test acts as an accidental load-spreading plate; in a real crash slightly off-angle, only the soft bladder covers the chest and lacks that rigid protection.
- **PROOF:** Bennetts BikeSocial critique of Motorrad magazine's Autoliv Lab test, where lab technicians noted the Helite's right-chest hard inflator and canister artificially aided the perpendicular chest impact result. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-179` — motorcycle_spinal_protection (`PRIMARY`)
- **DON'T:** DO NOT treat motorcycle airbags as solely chest-and-back impact pads while ignoring head and neck stabilization.
- **WHEN:** Choosing between passive chest/back armor and an airbag system for crashes involving violent deceleration or tumbling.
- **WHY:** Rider neck muscles tense instinctively during a crash but fail under severe forces; hyperflexion (most dangerous) and hyperextension snap the cervical spine unless an inflated airbag collar physically limits head travel.
- **PROOF:** Bennetts BikeSocial consultation with spinal surgeon Mr. Ivan Vidakovich detailing how violent head hyperflexion and hyperextension cause severe spinal injuries beyond what tensed neck muscles can prevent. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-180` — motorcycle_countersteering_dynamics (`PRIMARY`)
- **DON'T:** NEVER turn the handlebars toward the inside of a turn once above low walking or parking speed (e.g., around 40 km/h versus 15 km/h).
- **WHEN:** Initiating a corner, lane change, or emergency swerve on an inline two-wheeled motorcycle at road speeds.
- **WHY:** Direct steering at speed pulls the tires inward beneath the bike's mass, tipping the motorcycle into a lean in the opposite direction while centripetal force throws the chassis outward, driving you off-line or into a highside.
- **PROOF:** Chaos Causes on-bike countersteering test comparing 15 km/h left bar turn (bike goes left) against 40 km/h left bar turn (bike immediately leans and turns right). ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-182` — motorcycle_vehicle_dynamics (`PRIMARY`)
- **DON'T:** NEVER attempt to countersteer a trike, sidecar rig, or three-wheeled Can-Am vehicle at speed as if it were an inline two-wheeler.
- **WHEN:** Transitioning from a two-wheeled motorcycle to operating a trike, sidecar outfit, or reverse-trike on public roads.
- **WHY:** Countersteering only works on inline two-wheeled machines that must lean to balance centripetal force; non-leaning three-wheelers steer directly like cars, so pushing opposite the turn drives the vehicle straight into the wrong direction.
- **PROOF:** Chaos Causes countersteering physics breakdown explicitly excluding trikes, sidecar motorcycles, and Can-Am three-wheelers from two-wheel countersteering behavior. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-184` — motorcycle_cornering_physics (`PRIMARY`)
- **DON'T:** NEVER keep a two-wheeled motorcycle upright while forcing a fast turn instead of leaning the center of mass inward.
- **WHEN:** Taking any curve at speed where tire contact-patch friction must generate centripetal acceleration.
- **WHY:** On an upright bike, vertical gravity and ground normal forces align and cancel, leaving lateral tire friction at the bottom and outward centrifugal force at the center of mass to form an unopposed torque that flips the bike over away from the turn.
- **PROOF:** FortNine cornering equilibrium breakdown showing that when upright, gravity and normal force cancel out, leaving lateral friction and centrifugal force to flip the bike outward. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-186` — motorcycle_traction_recovery (`PRIMARY`)
- **DON'T:** NEVER lean further inward or stay neutral when the tires lose lateral grip and start sliding mid-corner.
- **WHEN:** Experiencing sudden front or rear tire traction loss while leaned over in a corner.
- **WHY:** Once lateral friction disappears, inward lean leaves gravity unopposed and accelerates the bike straight into the ground; shifting mass outward (counterleaning or extending the outside leg) is required to arrest the fall and save the slide.
- **PROOF:** FortNine slide-recovery physics explanation citing MotoGP riders extending their outside leg to shift center of mass outward when grip vanishes, because leaning inward slams the rider down faster. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-188` — motorcycle_lean_angle_limits (`PRIMARY`)
- **DON'T:** DO NOT keep forcing the motorcycle itself to lean further over once you are approaching the edge of the tire's contact patch at high corner speed.
- **WHEN:** Carving fast U-shaped corners near maximum tire grip where higher centripetal force is required.
- **WHY:** Leaning only the chassis past the tire's shoulder profile runs out of contact patch and triggers an immediate lowside; hanging your body inward shifts the combined center of mass inward for more leverage without exceeding the tire's lean limit.
- **PROOF:** FortNine cornering dynamics breakdown explaining why MotoGP riders hang their bodies inward on U-shaped corners—to move center of gravity inward without running out of tire edge. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-005` — automotive_recall_governance (`ENCYC`)
- **DON'T:** NEVER withhold or delay a safety recall once engineering or internal records reveal a motion-critical defect such as inadvertent engine shutoff and airbag disablement.
- **WHEN:** Automaker post-production defect discovery involving vehicle control, propulsion, or occupant restraint systems.
- **WHY:** Continuing fleet operation with a known latent switch/restraint failure multiplies fatal crash exposure across millions of vehicles and triggers criminal deferred-prosecution penalties.
- **PROOF:** General Motors delayed recalling faulty ignition switches for at least a decade prior to February 6, 2014, resulting in 124 compensated deaths and a $900 million US deferred prosecution forfeiture. ([source](https://en.wikipedia.org/wiki/General_Motors_ignition_switch_recalls))

### `AUTO-008` — crashworthiness_fuel_systems (`ENCYC`)
- **DON'T:** DO NOT mount a passenger vehicle fuel tank in a rear crush path where rear-end collision deformation can rupture the tank.
- **WHEN:** Subcompact and passenger automobiles (such as the 1970–1980 Ford Pinto) subjected to rear-end impact loads.
- **WHY:** Rear-end structural collapse punctures or tears the exposed fuel tank, releasing liquid fuel and vapor that ignite into deadly post-collision fires.
- **PROOF:** 1970–1980 Ford Pinto fuel tank rupture fires following rear-end collisions, which became a landmark safety and tort-reform case study. ([source](https://en.wikipedia.org/wiki/Ford_Pinto))

### `AUTO-012` — emissions_control_software (`ENCYC`)
- **DON'T:** NEVER program engine control unit (ECU) software to activate emissions controls only during laboratory test cycles while disabling them in real-world driving.
- **WHEN:** Turbocharged direct-injection (TDI) diesel ECUs calibrated to detect laboratory certification cycles and alter NOx aftertreatment/control outside test conditions.
- **WHY:** Suppressing emissions controls during normal road operation produces up to 40x higher real-world NOx emissions than laboratory benchmarks and constitutes illegal Clean Air Act defeat-device fraud.
- **PROOF:** 2015 Volkswagen emissions scandal (Dieselgate): EPA Clean Air Act Notice of Violation covering ~11 million MY 2009–2015 TDI diesel cars (~500,000 US) emitting up to 40x legal NOx on the road. ([source](https://en.wikipedia.org/wiki/Volkswagen_emissions_scandal))

### `AUTO-022` — exhaust_aftertreatment (`ENCYC`)
- **DON'T:** NEVER install a three-way catalytic converter expecting NOx reduction on a lean-burn or diesel engine operating lean of stoichiometry.
- **WHEN:** Lean-burn gasoline or diesel internal combustion engines operating with excess oxygen (lean combustion) rather than stoichiometric or fuel-rich air-fuel mixtures.
- **WHY:** Three-way catalytic converters require fuel-rich or stoichiometric exhaust gas to chemically reduce NOx; excess oxygen in lean-burn/diesel exhaust prevents NOx reduction, limiting effective catalysis to two-way oxidation of particulate matter, CO, and hydrocarbons.
- **PROOF:** Emissions-control chemistry constraint driving 1975/1981 US gasoline three-way converter adoption versus continued use of two-way oxidation-only converters on lean-burn and diesel engines. ([source](https://en.wikipedia.org/wiki/Catalytic_converter))

### `AUTO-023` — exhaust_toxicology (`ENCYC`)
- **DON'T:** NEVER operate internal combustion vehicles or carbon-fuel heaters in unvented enclosures or with leaky exhaust systems, and NEVER rely on odor or airway irritation to detect carbon monoxide.
- **WHEN:** Spaces exposed to incomplete carbon-fuel combustion exhaust from motor vehicles or heaters.
- **WHY:** CO is colorless, odorless, and initially non-irritating, giving zero sensory warning while binding hemoglobin into carboxyhemoglobin (COHb), blocking oxygen transport and carbon dioxide expulsion and inhibiting myoglobin, Cytochrome P450, and mitochondrial cytochrome oxidase.
- **PROOF:** Carbon monoxide poisoning mechanism and prevention standards requiring CO detectors, venting, and intact vehicle exhaust systems. ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning))

### `AUTO-024` — exhaust_toxicology (`ENCYC`)
- **DON'T:** DO NOT allow CO exposure to exceed 25 mL/m³ (8-hour TWA) or blood COHb to exceed 15%, and NEVER terminate 100% oxygen therapy before symptoms resolve and HbCO falls below 3% (nonsmokers) or 10% (smokers).
- **WHEN:** Occupational exposure monitoring and clinical management of suspected or confirmed carbon monoxide poisoning.
- **WHY:** Above 15% COHb toxicity is consistently observed (30% is severe; arrhythmias, seizures, loss of consciousness, or death occur), and premature cessation of 100% oxygen leaves persistent carboxyhemoglobin impairing cellular respiration.
- **PROOF:** Clinical and occupational toxicology limits (TLV-TWA 25 mL/m³, FDA 14% COHb clinical cap, 15% toxicity threshold, 30% severe poisoning, and 3%/10% HbCO discharge criteria). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning))

### `AUTO-028` — friction_braking_hardware (`ENCYC`)
- **DON'T:** DO NOT equip primary high-energy front axles with enclosed drum brakes where vented disc brakes are required to reject braking heat.
- **WHEN:** Front-axle vehicle braking systems subjected to repeated high-speed deceleration or sustained steep-hill braking loads.
- **WHY:** Drum brake enclosures trap heat around the shoes and drum surface, whereas disc rotors and pads vent heat directly to airflow; trapped heat drives earlier thermal fade and loss of braking torque.
- **PROOF:** Industry-wide replacement of front drum brakes with front disc brakes on modern vehicles due to drum brakes' higher susceptibility to brake fade. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-029` — friction_braking_thermodynamics (`ENCYC`)
- **DON'T:** NEVER sustain continuous or repeated friction braking down long, steep descents or across consecutive high-speed stops without cooling margin.
- **WHEN:** High-load, high-speed, or prolonged steep-grade descents using friction braking systems.
- **WHY:** Cumulative thermal energy cannot dissipate quickly enough, overheating braking surfaces and inducing friction fade, mechanical distortion/fade, or brake fluid fade, sharply reducing stopping power.
- **PROOF:** Documented across automobiles, trucks, motorcycles, airplanes, and bicycles experiencing friction fade, mechanical fade, or fluid fade under sustained downhill or high-speed braking. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-030` — fuel_delivery_thermodynamics (`ENCYC`)
- **DON'T:** NEVER continue using winter-blend gasoline during hot summer weather.
- **WHEN:** Warm ambient summer temperatures in gasoline-fueled vehicles loaded with winter-grade fuel formulated with lower viscosity and a lower boiling threshold for cold starts.
- **WHY:** Lower-boiling-point winter fuel flashes from liquid to vapor inside fuel lines or the fuel pump, disrupting pump suction/feed pressure to the carburetor or fuel injection system and causing power loss, stalling, and hard hot-restarts.
- **PROOF:** Empirical vapor-lock stalling failures in gasoline internal combustion engines operated in summer on winter-formulated low-boiling-threshold fuel. ([source](https://en.wikipedia.org/wiki/Vapor_lock))

### `AUTO-042` — occupant_restraint_systems (`ENCYC`)
- **DON'T:** NEVER rely on pyrotechnic airbags as a standalone substitute for seat belts or leave a deployed single-use airbag module unreplaced.
- **WHEN:** Vehicle collisions where crash ECU sensors fire pyrotechnic airbag modules designed as single-use supplements to seat belts.
- **WHY:** Airbags inflate and immediately deflate within milliseconds strictly as a supplemental cushion; without seat belts occupants flail out of position, and a spent single-use pyrotechnic module provides zero protection in subsequent impacts.
- **PROOF:** Modern supplemental inflatable restraint (SRS) architecture requiring primary seat-belt restraint and single-use pyrotechnic module replacement after crash deployment. ([source](https://en.wikipedia.org/wiki/Airbag))

### `AUTO-051` — reciprocating_engine_mechanics (`ENCYC`)
- **DON'T:** NEVER allow a volume of liquid exceeding the minimum cylinder clearance volume at top dead center to enter a reciprocating internal combustion engine cylinder.
- **WHEN:** Reciprocating internal combustion engines (or any gas-compressing piston device) during the compression stroke when liquid enters the combustion chamber above end-of-stroke clearance volume.
- **WHY:** Because liquids are incompressible, the rising piston physically hits a solid fluid barrier before completing its stroke, stalling rotation and inducing catastrophic mechanical failure.
- **PROOF:** Physical hydrolock (hydrostatic/hydraulic lock) failure mechanism in reciprocating gas-compression internal combustion engines. ([source](https://en.wikipedia.org/wiki/Hydrolock))

### `AUTO-054` — spark_ignition_combustion (`ENCYC`)
- **DON'T:** DO NOT allow pockets of air/fuel mixture in a spark-ignition cylinder to explode outside the normal spark-plug flame front or shift peak combustion away from optimal stroke timing.
- **WHEN:** Four-stroke spark-ignition internal combustion engines operating under cylinder pressure/thermal conditions where unburned end-gas auto-ignites before flame-front arrival.
- **WHY:** Off-schedule detonation creates supersonic shock waves (audible metallic pinging) and extreme cylinder pressure spikes outside the optimal piston-stroke window, hammering and destroying internal engine components.
- **PROOF:** Investigated by Lodge Brothers (November 1914) in motorcycles and Harry Ricardo (1916–1919) in aircraft engine failure studies on spark knock/detonation. ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-056` — steering_stability_dynamics (`ENCYC`)
- **DON'T:** DO NOT operate a single-steering-pivot vehicle at high speed—or susceptible tricycle-gear light aircraft below 80 km/h (50 mph)—without sufficient steering damping against wheel-shimmy resonance.
- **WHEN:** Vehicles with a single steering pivot point and free-steerable wheel exposed to an initial road/runway disturbance at speed (including <80 km/h / 50 mph on some tricycle-gear light aircraft).
- **WHY:** Insufficient steering damping allows the initial disturbance to excite a 4–10 Hz steerable-wheel oscillation resonance that amplifies and couples into growing vehicle yaw oscillation, culminating in loss of control.
- **PROOF:** Empirical 4–10 Hz speed-wobble (tank-slapper / death wobble) instability across motorcycles, bicycles, skateboards, and tricycle-gear light aircraft landing gear. ([source](https://en.wikipedia.org/wiki/Speed_wobble))

### `AUTO-058` — thermal_electrical_feedback (`ENCYC`)
- **DON'T:** DO NOT permit temperature rise to outpace heat rejection in exothermic chemical systems or electrical circuits where heating increases current flow and power dissipation.
- **WHEN:** Chemical or electrical systems where elevated temperature accelerates reaction rates or increases current flow and I²R/power dissipation beyond cooling capacity.
- **WHY:** Each temperature increment drives greater exothermic energy release or electrical power dissipation, locking the system into uncontrolled positive feedback that escalates to destructive failure.
- **PROOF:** Universal positive-feedback thermal runaway mechanism governing chemical exothermic reactions and electrical current/power-dissipation failures. ([source](https://en.wikipedia.org/wiki/Thermal_runaway))

### `AUTO-059` — throttle_pedal_mechanics (`ENCYC`)
- **DON'T:** DO NOT permit floor-mat geometry that can physically trap the accelerator pedal or pedal-assembly friction tolerances that cause the pedal to stick depressed.
- **WHEN:** Passenger vehicles with removable driver-side floor mats or mechanical/electronic accelerator pedal assemblies under repeated actuation and wear.
- **WHY:** Floor-mat interference physically pins the pedal down or internal pedal-assembly friction prevents spring return, holding throttle open and producing sudden unintended acceleration.
- **PROOF:** 2009–2011 Toyota Motor Corporation global vehicle recalls (~9 million vehicles affected by sudden unintended acceleration linked to floor-mat pedal entrapment and sticking accelerator pedals). ([source](https://en.wikipedia.org/wiki/2009%E2%80%932011_Toyota_vehicle_recalls))

### `AUTO-060` — tire_hydrodynamics (`ENCYC`)
- **DON'T:** DO NOT expect steering or braking control inputs to alter vehicle trajectory once a continuous water layer separates tire treads from the road surface across all wheels.
- **WHEN:** Wheeled vehicles traversing standing surface water where a hydrodynamic water film builds between the tire contact patch and pavement.
- **WHY:** The water film breaks solid-to-solid tire-pavement friction; when all wheels lose contact simultaneously, lateral cornering and longitudinal braking forces collapse and the vehicle behaves as an uncontrolled sled.
- **PROOF:** Observed across wheeled road vehicles and aircraft during wet-runway/wet-road aquaplaning (hydroplaning) incidents, distinct from lower-severity wet-pavement lubrication traction loss. ([source](https://en.wikipedia.org/wiki/Aquaplaning))

### `AUTO-064` — vehicle_cornering_dynamics (`ENCYC`)
- **DON'T:** NEVER abruptly close the throttle (lift off the accelerator) while cornering at high speed.
- **WHEN:** High-speed cornering near tire grip limits when longitudinal deceleration shifts vertical load forward.
- **WHY:** Closing the throttle triggers sudden deceleration and forward weight/load transfer off the rear axle; reduced vertical load drops rear tire lateral force capacity, tightening turn-in until the rear breaks traction and swings tailfirst off the road.
- **PROOF:** Well-established vehicle dynamics failure mode of lift-off / trailing-throttle oversteer causing tailfirst spinouts on fast turns. ([source](https://en.wikipedia.org/wiki/Lift-off_oversteer))

### `AUTO-065` — vehicle_electrical_safety (`ENCYC`)
- **DON'T:** NEVER design an ignition switch assembly that can slip out of the run position while the vehicle is in motion and cut power to airbag deployment circuits.
- **WHEN:** Vehicles in motion where mechanical vibration, key-ring torque, or switch detent weakness rotates the ignition switch out of the run state.
- **WHY:** Turning off the ignition switch shuts down the engine mid-drive and simultaneously de-energizes or disables the airbag deployment system, leaving occupants unshielded during the resulting crash.
- **PROOF:** 2014 General Motors ignition switch recalls (~800,000 small cars initially, expanding to ~30 million vehicles worldwide and compensation for 124 deaths). ([source](https://en.wikipedia.org/wiki/General_Motors_ignition_switch_recalls))

## Tier A — Empirical Failure Modes & Postmortems (44)

### `AUTO-069` — engine_oil_starvation_thermal_breakdown (`PRIMARY`)
- **DON'T:** NEVER keep running an engine with low oil or an illuminated oil warning light on the assumption that full coolant or synthetic oil will prevent damage.
- **WHEN:** When engine oil level drops significantly below the dipstick minimum or the low oil pressure warning light illuminates under operation.
- **WHY:** Reduced oil volume circulates faster without sufficient cooling dwell time, overheating and accelerating oxidation, thermal degradation, and compressive heating even in full synthetic oil; this breaks carbon-based oil into tar, sludge, varnish, and soot that deposit as hard or sticky carbon on rings, bearings, and cylinder walls, creating a runaway friction and wear spiral.
- **PROOF:** Oil-starvation thermal-oxidative breakdown chain in Mechanics.SE #24555 (full coolant failing to stop oil overheating and carbon deposit formation) ([source](https://mechanics.stackexchange.com/questions/24555/what-actually-happens-when-there-is-not-enough-oil-in-a-car-engine))

### `AUTO-070` — new_engine_break_in_oil_debris (`PRIMARY`)
- **DON'T:** DO NOT skip early break-in oil changes or hold steady highway cruising speeds continuously under the belief that modern engines need zero break-in.
- **WHEN:** During the first 1,500 to 3,000 miles of a brand-new car or freshly rebuilt engine before transitioning to normal service intervals.
- **WHY:** A new engine sheds metallic wear particles during initial operation, so leaving the initial oil fill until a standard interval keeps metal debris circulating through bearings and bores; additionally, failing to vary RPMs and follow manufacturer break-in instructions risks voiding factory warranty coverage if engine issues develop.
- **PROOF:** Engine-builder break-in schedule in Mechanics.SE #1856 (dyno break-in followed by progressive oil changes at 500, 1,000, and 1,500 miles due to initial metal shedding) ([source](https://mechanics.stackexchange.com/questions/1856/is-it-necessary-to-burn-in-or-break-in-a-new-car))

### `AUTO-071` — broken_spark_plug_cylinder_debris (`PRIMARY`)
- **DON'T:** NEVER drive or crank an engine after a spark plug breaks and drops ceramic insulator or metal electrode pieces into a cylinder.
- **WHEN:** When changing spark plugs and any ceramic below the threads or metal electrode finger fractures and falls past the plug port or valves.
- **WHY:** Spark plug internals are engineered to survive combustion chamber heat and pressure and will not melt away; instead, hard fragments become trapped between the piston crown, cylinder head, and valves, bending or destroying them, and in turbocharged engines any pieces escaping the cylinder pass directly through and damage the turbocharger turbine.
- **PROOF:** 2004 Volvo XC90 T6 2.9L twin-turbo broken spark plug failure analysis in Mechanics.SE #33048 (requiring tow, compressed-air/vacuum extraction, fiber-optic borescope inspection, and compression test) ([source](https://mechanics.stackexchange.com/questions/33048/spark-plug-broke-off-in-engine-can-i-drive-the-car))

### `AUTO-072` — compressed_air_rail_induction_limit (`PRIMARY`)
- **DON'T:** NEVER attempt to replace a four-stroke engine intake manifold and throttle butterfly with a high-pressure compressed-air common-rail injector system.
- **WHEN:** When designing or modifying an internal combustion engine operating near a 14.7:1 stoichiometric air-fuel ratio up to high-RPM redline.
- **WHY:** Because stoichiometric combustion requires 14.7x more air than fuel, a 2.0L engine at 80% volumetric efficiency consumes 480 L/min at 600 RPM idle and 4,800 L/min (~170 CFM) at 6,000 RPM, requiring a 3,000-5,000 psi pressure tank and massive onboard air compressor that destroys packaging, weight, and simplicity.
- **PROOF:** Stoichiometric air-flow sizing calculation in Mechanics.SE #35659 (2.0L 4-stroke at 80% VE requiring 0.8L/rev and 4,800 L/min or ~170 CFM at 6,000 RPM) ([source](https://mechanics.stackexchange.com/questions/35659/we-have-fuel-injection-why-not-air-injection))

### `AUTO-073` — turbo_effective_compression_octane_knock (`PRIMARY`)
- **DON'T:** DO NOT run lower-octane fuel in a turbocharged engine based on static compression ratio or effective compression ratio rules of thumb.
- **WHEN:** When tuning or fueling a forced-induction (turbocharged) engine where boost pressure and intake air temperature elevate cylinder charge heat.
- **WHY:** Detonation (premature ignition) is governed by end-of-compression gas temperature rather than geometric volume alone; under roughly constant-entropy compression (PV = nRT, heat capacity ratio ~1.3), compression multiplies Kelvin temperature (~2x at 10:1) on top of elevated boosted intake air temperatures, making effective compression ratios misleading and causing knock.
- **PROOF:** Ideal-gas and constant-entropy compression temperature analysis in Mechanics.SE #498 (explaining why boosted setups cannot safely rely on effective-compression approximations to use low-octane gas) ([source](https://mechanics.stackexchange.com/questions/498/static-vs-effective-compression-why-does-higher-effective-compression-not-requ))

### `AUTO-074` — oil_starved_seized_engine_restart (`PRIMARY`)
- **DON'T:** NEVER try to un-seize or restart an engine that locked up while driving from oil starvation by simply adding fresh oil, freeing fluid, or cranking the starter.
- **WHEN:** When an engine seizes suddenly under load while running low on oil (as opposed to seizing from long-term storage inactivity).
- **WHY:** Unlike storage seizures where piston rings lightly stick in the bores, running dry until seizure subjects crankshaft, main, and camshaft bearings to metal-on-metal friction that severely damages or welds bearing surfaces together; adding oil or draining the battery cranking by the roadside cannot undo welded bearings, which require a full engine rebuild.
- **PROOF:** 2008 Toyota Yaris 1.0L roadside oil-starvation seizure postmortem in Mechanics.SE #57143 (distinguishing in-use bearing welding from inactivity piston-ring sticking) ([source](https://mechanics.stackexchange.com/questions/57143/is-it-really-impossible-to-fix-a-seized-engine))

### `AUTO-075` — engine_oil_overfill_crankshaft_aeration (`PRIMARY`)
- **DON'T:** NEVER run an engine after grossly overfilling the crankcase with oil, such as accidentally pouring a second oil-change fill without draining the first.
- **WHEN:** When crankcase oil level sits high enough for the spinning crankshaft lobes to contact the oil surface in the sump.
- **WHY:** High-speed crankshaft lobes slap the raised oil surface and drag air behind them into the sump, whipping the oil into frothy bubbles; because engine oil pumps are designed for incompressible liquid rather than compressible gas, the pump sucks air/foam instead of liquid oil, starving bearings of lubrication and killing the engine by the exact same mechanism as oil underfilling.
- **PROOF:** Crankshaft-aeration oil-pump failure mechanism in Mechanics.SE #24679 (double-fill oil overfill causing frothy cavitation and oil starvation) ([source](https://mechanics.stackexchange.com/questions/24679/what-actually-happens-when-there-is-way-too-much-oil-in-a-car-engine))

### `AUTO-076` — in_tank_fuel_pump_low_fuel_overheat (`PRIMARY`)
- **DON'T:** NEVER allow a vehicle with an in-tank fuel pump to operate or idle unattended down to near-empty fuel levels.
- **WHEN:** When operating or forgetting a running/idling vehicle with a submerged in-tank electric fuel pump until fuel level becomes very low.
- **WHY:** Many in-tank fuel pumps rely on surrounding liquid fuel in the tank as their cooling medium; running the tank very low deprives the pump of cooling, causing the pump to overheat and lose output capacity, which produces insufficient fuel pressure especially under high-RPM demand.
- **PROOF:** 2008 Ford Focus 14-hour accidental idling assessment in Mechanics.SE #79516 (in-tank fuel pump overheating on low fuel causing high-RPM fuel pressure drop) ([source](https://mechanics.stackexchange.com/questions/79516/accidentally-left-car-idling-for-14-hours-what-are-possible-consequences-from-t))

### `AUTO-077` — fuel_tank_dry_sediment_filter_clog (`PRIMARY`)
- **DON'T:** DO NOT let a running vehicle run completely out of fuel, particularly during extended unattended idling.
- **WHEN:** When a fuel tank is drawn down to exhaustion while the engine and fuel pump continue running.
- **WHY:** Draining the tank to the bottom causes the fuel pickup to draw accumulated sediment from the floor of the fuel tank into the fuel line and fuel filter, clogging the filter and starving the engine so the car exhibits throttle/power lag afterward.
- **PROOF:** 2008 Ford Focus 14-hour idling failure analysis in Mechanics.SE #79516 (tank-bottom sediment drawn into and clogging fuel filter upon fuel exhaustion) ([source](https://mechanics.stackexchange.com/questions/79516/accidentally-left-car-idling-for-14-hours-what-are-possible-consequences-from-t))

### `AUTO-078` — stored_car_stationary_idling_maintenance (`PRIMARY`)
- **DON'T:** DO NOT rely on periodic stationary idling in a parking lot as a substitute for actually driving a seldom-used vehicle.
- **WHEN:** When maintaining a stored or infrequently driven vehicle by starting it only to idle for ~30 minutes every few weeks.
- **WHY:** Stationary idling leaves the tires resting on a single contact patch without rolling—failing to keep the tires circular—and fails to exercise vehicle systems and charge the battery as effectively as taking the car for a roughly 20-minute drive once per week.
- **PROOF:** 2008 Ford Focus periodic-idling maintenance critique in Mechanics.SE #79516 (stationary idling failing to keep tires circular or substitute for a 20-minute weekly drive) ([source](https://mechanics.stackexchange.com/questions/79516/accidentally-left-car-idling-for-14-hours-what-are-possible-consequences-from-t))

### `AUTO-100` — starting_system_triage (`PRIMARY`)
- **DON'T:** NEVER condemn a starter, replace a battery, or chase an overnight parasitic draw on an intermittent slow-crank complaint before checking voltage drop across the power and ground paths.
- **WHEN:** When a vehicle exhibits intermittent slow cranking requiring occasional jump-starts and resting parasitic draw tests normal around 20 mA.
- **WHY:** A ~20 mA quiescent draw will not drain a battery overnight, so swapping starters or batteries and cleaning one visible ground wastes money while leaving high resistance in cables, connections, relays, or switches unresolved.
- **PROOF:** South Main Auto LLC ('Another Lesson In Voltage Drop - Don't Skip The Basics!') where another shop replaced the starter and battery and cleaned a ground on a 2008 Dodge Avenger 3.5L, yet slow cranking persisted with only ~20 mA draw. ([source](https://www.youtube.com/watch?v=7u5KNNB5Zjc))

### `AUTO-102` — obd2_scan_tool_interpretation (`PRIMARY`)
- **DON'T:** NEVER treat three displayed OBD-II trouble codes as three separate vehicle failures without checking whether they are merely Pending, Current, and History entries of the exact same code.
- **WHEN:** When pulling OBD-II diagnostic trouble codes on a rough-running vehicle with an illuminated check engine light.
- **WHY:** Scan tools often display Pending, Current, and History statuses as separate line items for one single DTC (such as a single-cylinder misfire), misleading inexperienced technicians into hunting multiple non-existent faults.
- **PROOF:** Car Wizard ('Advanced Diagnostic Tips from the CAR WIZARD: Tips 1-5') scanning a shaking 2005 Toyota RAV4 with an Autel MS-908S and pointing out that three listed codes were all the same cylinder 1 misfire across pending, current, and history. ([source](https://www.youtube.com/watch?v=a8N9nLQYqSM))

### `AUTO-107` — engine_firing_order_verification (`PRIMARY`)
- **DON'T:** NEVER guess a V-engine's firing order or bank layout from memory (such as assuming 1-2-3-4-5-6) before interpreting cranking sound or bank-level misfire patterns.
- **WHEN:** When analyzing bank-wide misfires or compression cadence on a V6 engine such as the Honda 3.5L.
- **WHY:** Assuming sequential numbering hides alternating-bank firing symmetry (1-4-2-5-3-6), which causes technicians to misinterpret a dead front bank (4-5-6) as uniform compression or mislocate affected cylinders.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') initially guessing 1-2-3-4-5-6 on a 2015 Honda Pilot 3.5L before checking service data, finding 1-4-2-5-3-6, and recognizing cylinders 4-5-6 fire on every other stroke. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-109` — aftermarket_vs_oem_parts_selection (`PRIMARY`)
- **DON'T:** NEVER install cheap aftermarket spool valves, solenoids, or rocker-arm oil pressure switches on Honda Valve Pause (VPS) or VTEC oil-control assemblies; install genuine Honda OEM parts only.
- **WHEN:** When replacing VPS/VCM or VTEC oil-control solenoids and pressure switches on Honda V6 engines experiencing intermittent check-engine lights or bank deactivation misfires.
- **WHY:** Low-cost aftermarket solenoids suffer from loose pintle wobble, bad machining ridges, and short plunger travel, causing immediate oil bypass on startup that disables an entire cylinder bank and mimics blown engine compression.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') tracing a $6,000 engine-replacement misdiagnosis on a 2015 Honda Pilot 3.5L to a brand-new generic aftermarket VPS solenoid whose ridged pintle leaked oil pressure until smoothed with 320-grit sandpaper and flagged for OEM replacement. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-112` — body_control_lighting_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT condemn bulbs, harnesses, or a European body/footwell lighting module solely from stored 'lamp faulty' trouble codes or dead exterior switch response before running bi-directional active tests.
- **WHEN:** When multiple lights in one tail-light assembly fail together after customer bulb swaps and the footwell/lighting module logs multiple lamp fault codes.
- **WHY:** Data-bus lighting modules like a BMW/Mini Footwell Module log lamp faults and disable normal switched outputs while the bulbs, shared ground (proven by one working lamp in the housing), and module drivers still operate under direct scan-tool actuation.
- **PROOF:** South Main Auto LLC ('Eric O. Makes A Pretty Embarrassing Mistake [part 1]') scanning a Mini Cooper Footwell Module that stored 'right reversing lamp faulty' and 'left side marker lamp faulty' codes yet illuminated the reverse and marker lamps when commanded via active test. ([source](https://www.youtube.com/watch?v=pi0vh2uJEsE))

### `AUTO-113` — second_opinion_engine_condemnation (`PRIMARY`)
- **DON'T:** NEVER quote a used engine replacement—or throw ignition coils first—on a Honda V6 with bank misfires and VPS codes before running relative compression, checking live VPS PIDs, and checking OEM service bulletins.
- **WHEN:** When a vehicle presents with P0300/multi-cylinder misfires alongside Valve Pause System codes and a prior history of intermittent check-engine lights that cleared on key restarts.
- **WHY:** Failing oil pressure switches (addressed by OEM color-coded switch and O-ring bulletins) and stuck VPS solenoids erratically drop cylinders and reset on key cycles until failing permanently, causing shops that skip basic tests to prescribe unnecessary $6,000 engine swaps.
- **PROOF:** South Main Auto LLC ('Other Shop Claims It Needs An Engine!') overturning a $6,000 engine quote on a 2015 Honda Pilot 3.5L where another shop threw ignition coils and blamed low compression instead of tracing the VPS solenoid and color-coded oil pressure switch/O-ring TSB. ([source](https://www.youtube.com/watch?v=gpl3IRmlMW4))

### `AUTO-114` — intermittent_nostart_triage (`PRIMARY`)
- **DON'T:** NEVER unload an intermittent crank-no-start vehicle from a tow truck before trying to start it right on the flatbed.
- **WHEN:** A towed vehicle with an intermittent stall or crank-no-start history arrives at the shop for diagnosis.
- **WHY:** Moving, tilting, and unloading or pushing a dead vehicle off a tow truck frequently restores a flaky connection or resets the fault temporarily, causing the car to fire up in the bay and erasing the active broken state needed for diagnosis.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2009 Dodge Challenger intermittent stall: insisted on cranking it before unloading the tow truck because cars routinely come back to life as soon as they come off the truck. ([source](https://www.youtube.com/watch?v=bh2SVH1xmVs))

### `AUTO-115` — crank_nostart_fuel_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT lock onto the fuel pump circuit just because you fail to hear the pump run when immediately re-cranking a car that stalled at idle.
- **WHEN:** An engine shuts off abruptly at idle as if the key were turned off and fails to restart on immediate cranking.
- **WHY:** Assuming an absent fuel-pump prime sound after an unexpected stall proves a fuel-pump circuit defect can send your diagnostics way off into the weeds, because upstream power, module command, or shutdown faults can inhibit the pump simultaneously.
- **PROOF:** South Main Auto LLC (Eric O.) reflecting on his initial 2009 Dodge Challenger stall diagnosis six months earlier: admitted going off into the weeds chasing the fuel pump circuit simply because he did not hear the pump when cranking right after it shut off on the lift. ([source](https://www.youtube.com/watch?v=bh2SVH1xmVs))

### `AUTO-117` — aftermarket_ecm_sourcing (`PRIMARY`)
- **DON'T:** NEVER trust or install a Flagship One replacement ECM to diagnose or cure a suspected GM no-start or fuel-pump control issue.
- **WHEN:** Troubleshooting a no-start or fuel-pump actuation failure on a GM truck or SUV such as a 1999 Chevrolet Suburban 5.7L.
- **WHY:** Defective remanufactured ECMs arrive unable to run the vehicle at all, stacking a brand-new total no-run condition on top of the original control-circuit defect and convincing technicians the factory brain box was bad when it still starts and runs the engine.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L no-start: warned that Flagship One is "the largest scam on the internet" for electrical components after their replacement ECM prevented the truck from running at all while the original ECM on the floor started the engine. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-118` — automotive_relay_diagnostics (`PRIMARY`)
- **DON'T:** NEVER assume a recently replaced relay or electrical component is known-good simply because it is brand new.
- **WHEN:** Diagnosing a persistent no-start after another technician has already installed a visibly new replacement relay or electrical part.
- **WHY:** A defective-out-of-the-box replacement part leaves the original symptom intact, causing technicians to abandon a valid diagnosis and waste hours swapping expensive control modules.
- **PROOF:** South Main Auto LLC (Eric O.) on a 1999 Chevy Suburban 5.7L fuel-pump no-start: spotted a lone black aftermarket relay among factory gray relays and noted that getting a new bad part throws most technicians for a loop and makes them doubt a correct diagnosis. ([source](https://www.youtube.com/watch?v=geuuO1Wkfcc))

### `AUTO-124` — emissions_repair_verification (`PRIMARY`)
- **DON'T:** NEVER replace a catalytic converter for P0420/P0430 without confirming active 0-1 V upstream O2 switching first and re-verifying steady downstream voltage afterward.
- **WHEN:** Diagnosing a P0420 or P0430 catalyst efficiency code on a warmed-up engine and verifying completion of a converter replacement.
- **WHY:** Skipping pre- and post-repair live O2 sensor waveform verification risks replacing a functional converter for a dead sensor or returning the vehicle with an ineffective replacement converter that still fails to flatten the downstream signal.
- **PROOF:** South Main Auto LLC (Eric O.) on a 5.7L Hemi Jeep Commander P0430 repair: verified Bank 1 upstream switching vs. steady 600-800 mV downstream and Bank 2 upstream/downstream switching at the same rate before swapping parts, then checked post-install data to verify the new converter worked. ([source](https://www.youtube.com/watch?v=CflIvd5VOoA))

### `AUTO-129` — vvt_cam_timing_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT overlook a stored P000A code or mistake an intermittent "big-cam" loping chug on a VVT engine for a routine ignition or fuel misfire.
- **WHEN:** Diagnosing an intermittent heavy loping idle on cold start, in a drive-thru, or after decelerating off an exit ramp on a variable-cam-timing engine without a separate EGR valve.
- **WHY:** Because VVT engines control internal EGR-like scavenging via intake/exhaust valve underlap and overlap, a bank 1 intake cam timing correlation fault (P000A) creates excessive overlap that mimics a stuck-open EGR valve or aggressive aftermarket cam while the other three camshafts operate normally.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2025 Hyundai Palisade 3.8L: heard the customer's phone video of a "big cammed up LS-swapped" chugging idle on cold start and exit ramps, linked it to unintended cam overlap / EGR-like effect, and confirmed a stored P000A bank 1 intake cam correlation code. ([source](https://www.youtube.com/watch?v=xa7wvnEQq4Q))

### `AUTO-135` — ev_hv_glove_storage (`PRIMARY`)
- **DON'T:** DO NOT store Class 0 rubber HV gloves folded, wadded up, or exposed to open shop air and sunlight.
- **WHEN:** Putting away high-voltage insulating gloves between EV repair jobs or overnight in the shop.
- **WHY:** Atmospheric ozone and solar UV light rapidly degrade insulating rubber, while folding or wadding creates permanent creases and stress cracks; gloves must stay flat and straight with opposite openings inside their plastic bag and box.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', demonstrating storing Salisbury gloves laid flat and straight with opposite openings inside their plastic bag and box. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-140` — ev_hv_glove_sweat_liners (`PRIMARY`)
- **DON'T:** DO NOT wear Class 0 rubber gloves directly on bare skin for tasks lasting more than a few minutes without cotton liners or glove dust.
- **WHEN:** Performing multi-minute EV high-voltage disassembly or diagnostic procedures up to an hour long.
- **WHY:** Without an inner cotton liner (or Salisbury glove dust) creating a breathable air gap, hands drench in sweat within roughly 5 minutes, causing severe discomfort and loss of dexterity that tempts technicians to remove PPE prematurely.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', contrasting comfortable 1-hour work in cotton liners vs. hands soaking in sweat within 5 minutes without liners or Salisbury glove dust. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-141` — ev_hv_glove_sizing (`PRIMARY`)
- **DON'T:** DO NOT buy your exact bare-palm circumference size in Class 0 gloves if you intend to wear cotton inner liner gloves.
- **WHEN:** Measuring your palm circumference (e.g., 10 inches for size 10) to order Class 0 HV gloves for EV work.
- **WHY:** Layering a cotton inner liner and leather outer protector over an exact-fit Class 0 glove makes the fingers too tight to manipulate small bolts, nuts, and sockets; sizing up a half or full size restores usable dexterity.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Hybrid and Electric Vehicle Personal Protective Equipment (PPE) and Tools', advising ordering a half or full size larger than measured palm circumference (e.g., 10 inches for size 10) to fit cotton liners. ([source](https://www.youtube.com/watch?v=Fgs46PsTon4))

### `AUTO-144` — tesla_ancillary_bay_year_variants (`PRIMARY`)
- **DON'T:** DO NOT assume Tesla Model 3 and Model Y ancillary bays have identical HVC wiring, bolt counts, or PTC heater fuse hardware across model years.
- **WHEN:** Disassembling or diagnosing the HV battery ancillary bay across different Model 3/Y production years.
- **WHY:** Covers vary between 3, 4, or 5 HVC bolts and use different driver-side HVC connectors by year/model, and builds from roughly November 2021 onward switch from a PTC cabin heater to a heat pump, eliminating the PTC HV fuse position entirely.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', comparing a 2018 Model 3 Performance, 2019 Model 3 SR, and 2022 Model Y Performance (3-5 HVC bolts, different driver-side connectors, and Nov 2021+ heat pump removing the PTC fuse). ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-145` — tesla_pcs_vs_dcfc_routing (`PRIMARY`)
- **DON'T:** DO NOT diagnose Tesla DC Supercharger fast-charging failures by inspecting the Power Conversion System (PCS) AC-to-DC circuit.
- **WHEN:** Troubleshooting a Tesla Model 3 or Model Y that charges on AC Level 1/2 but fails DC fast charging, or vice versa.
- **WHY:** The PCS only rectifies AC Level 1/2 wall power into DC for the HV battery; DC fast charging bypasses the PCS completely and routes external DC directly through two dedicated DC fast-charge contactors in the ancillary bay.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', distinguishing the PCS (AC Level 1/2 to DC conversion) from the two dedicated DC fast-charge contactors that route Supercharger DC directly to the pack. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-146` — tesla_lv_architecture_variants (`PRIMARY`)
- **DON'T:** DO NOT expect a uniform 14V DC-DC output or identical ground bar hardware across Tesla Model 3 and Model Y low-voltage systems.
- **WHEN:** Measuring low-voltage charging output and inspecting the ground stud at the passenger-side ancillary bay on Model 3 vs. Model Y.
- **WHY:** Lead-acid Model 3 systems output 13V to nearly 15V depending on battery state of charge through a solid chassis ground bar, whereas 16V lithium Model Y systems (e.g., 2022 Performance) hold a nearly constant 15.5V output via a braided ground strap and heavy aluminum cable.
- **PROOF:** Professor John Kelly (WeberAuto) in 'Tesla Low Voltage Charging System', contrasting the Model 3 lead-acid 13-15V output and solid ground bar against the 2022 Model Y 16V system's constant 15.5V output, braided ground strap, and aluminum positive cable. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-147` — tesla_low_voltage_dc_dc_diagnostics (`PRIMARY`)
- **DON'T:** NEVER assume the DC-to-DC converter output wire connects directly to the 12V or 16V low-voltage battery posts on a Tesla Model 3 or Model Y.
- **WHEN:** Diagnosing low-voltage charging faults, voltage drops, or power distribution losses between the rear Power Conversion System (PCS) and the frunk battery on Model 3/Y.
- **WHY:** The DC-to-DC converter output from the PCS routes into the Front Vehicle Controller (VC front) behind the frunk battery, which distributes low-voltage power to downstream controllers and loads; probing only at the low-voltage battery for a direct converter feed misleads technicians away from VC front connector or internal distribution faults.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" demonstrates on Model 3/Y that the PCS DC-to-DC converter output feeds directly into the Front Vehicle Controller (VC front) rather than connecting to the low-voltage battery. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-149` — hv_low_voltage_connector_retention (`PRIMARY`)
- **DON'T:** DO NOT leave the Connector Position Assurance (CPA) clip unlatched when reconnecting the DC-to-DC converter feed plug to the Tesla VC front module.
- **WHEN:** Reinstalling the high-current DC-to-DC converter supply connector into the Front Vehicle Controller (VC front) on a Tesla Model 3 or Model Y.
- **WHY:** Without locking the CPA clip, thermal cycling and road vibration can allow the primary power feed connector from the PCS DC-to-DC converter to back out, cutting power to VC front, VC right, and vehicle low-voltage systems.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" explicitly closes the Connector Position Assurance (CPA) clip after plugging the main DC-to-DC converter power feed into VC front under its protective shield. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-150` — tesla_e_fuse_controller_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT waste diagnostic time hunting for replaceable blade fuses when an HVAC, dashboard, seat, or door circuit loses power on a Tesla Model 3 or Model Y.
- **WHEN:** Troubleshooting a dead 12V/16V power feed to right-side cabin loads, HVAC, front seat, or body harnesses on a Tesla Model 3 or Model Y.
- **WHY:** Power protection is implemented via solid-state electronic fuses (e-fuses) on internal zone-controller circuit boards like VC right (fed by VC front with its own frunk chassis ground), so there are no removable physical fuses to inspect or replace.
- **PROOF:** WeberAuto (Professor John Kelly) in "Tesla Low Voltage Charging System" opens the right-front kick-panel Vehicle Controller Right (VC right) and shows soldered electronic fuses (e-fuses) on the PCB for HVAC, dashboard, front seat, front door, and body connectors. ([source](https://www.youtube.com/watch?v=M1ZEorMeuDo))

### `AUTO-151` — ev_charge_port_adapter_protocol (`PRIMARY`)
- **DON'T:** DO NOT plug a J1772 charging coupler into a Tesla-to-J1772 adapter before inserting the adapter into the Tesla vehicle's charge receptacle first.
- **WHEN:** Connecting a Tesla Model S or compatible Tesla vehicle to a public Level 1 or Level 2 J1772 AC charging station.
- **WHY:** Reversing the plug-in order violates the adapter's stated procedure and disrupts the sequence in which the proximity detection and control pilot pins engage between the J1772 handle, the passive adapter, and the vehicle's onboard charger logic.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" cites the printed instructions on the Tesla J1772 adapter requiring the adapter to be plugged into the car first before connecting the J1772 coupler. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-155` — tesla_model_s_charger_coolant_loop (`PRIMARY`)
- **DON'T:** DO NOT unbolt and pull the under-seat onboard charger module on a Tesla Model S without isolating or draining its liquid coolant loop first.
- **WHEN:** Removing or replacing the under-seat 48A onboard charger module inside the passenger compartment of a Tesla Model S.
- **WHY:** The onboard charger heatsink shares the active liquid cooling circuit with the drive-unit inverter beneath the car; disconnecting the passenger-side inlet or driver-side outlet hoses unisolated dumps coolant inside the cabin interior and traps air in the drive-unit inverter loop.
- **PROOF:** WeberAuto (Professor John Kelly) in "Understanding the Tesla Model S Power Electronic Components" shows the 48A onboard charger module sits under the passenger seat with a coolant inlet fed from the drive-unit inverter underneath the vehicle and a coolant outlet running forward. ([source](https://www.youtube.com/watch?v=OSL_935l568))

### `AUTO-159` — toyota_phev_battery_tray_stackup_order (`PRIMARY`)
- **DON'T:** DO NOT install the aluminum refrigerant cooler sheets into an empty Toyota RAV4 Prime HV battery tray before laying down both 12V resistive stack heaters underneath them.
- **WHEN:** Reassembling internal thermal components inside an empty resin battery housing for a Toyota RAV4 Prime/PHEV or 2nd-gen Prius Prime.
- **WHY:** Both left and right 12V resistive wire stack heaters sit beneath the aluminum refrigerant cooler sheets at the bottom of the tray; omitting them or reversing the layer stack traps you into tearing back down all four clamped cell stacks and refrigerant sheets to restore battery heating.
- **PROOF:** WeberAuto (Professor John Kelly) in "Toyota RAV4 Prime/PHEV High-Voltage Battery" demonstrates rebuilding from an empty tray: the left and right 12V-powered resistive battery stack heaters (each with its own relay) must be installed first before either cooler sheet goes in. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-163` — phev_battery_refrigerant_plumbing (`PRIMARY`)
- **DON'T:** DO NOT disassemble the battery pack's internal refrigerant inlet manifold or magnet/expansion valves without first sourcing exact-size replacement O-rings from the OEM parts manual.
- **WHEN:** When tearing down or servicing the internal A/C refrigerant cooling lines, on/off magnet valve, or dual stepper electronic expansion valves inside a Toyota RAV4 Prime PHEV battery pack.
- **WHY:** The inlet manifold uses multiple non-obvious O-ring sizes that are not standard grab-bag fittings and require looking up in the OEM parts manual; opening the assembly without replacements stalls the rebuild or forces reusing flattened O-rings that leak refrigerant.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 3) noting that the refrigerant inlet pipe with its three magnet/electronic expansion valves and two temperature sensors uses numerous O-rings whose exact sizes must be hunted down in the parts manual before disassembly. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-164` — phev_battery_refrigerant_plumbing (`PRIMARY`)
- **DON'T:** DO NOT attempt to install the battery pack's refrigerant inlet pipe assembly and outlet pipe assembly sequentially one after the other.
- **WHEN:** When reinstalling the left and right coolant-plate refrigerant lines and front aluminum housing pass-throughs inside a multi-stack PHEV battery pack.
- **WHY:** The inlet pipe (with its magnet and stepper expansion valves) and the dual-side outlet pipes physically intertwine and sit side-by-side through the front aluminum housing; seating one pipe independently blocks clearance for the other and risks kinking aluminum lines or forcing teardown.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 3) showing that the refrigerant inlet and outlet pipes intertwine and must sit next to each other as one combined assembly during reinstallation. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-166` — ev_hv_harness_routing_sequence (`PRIMARY`)
- **DON'T:** DO NOT install the top computer mounting bracket, battery voltage sensing computer, or battery ECU before routing and connecting the internal low-voltage harness and charge cables.
- **WHEN:** When reassembling the upper electronics stack on top of the high-voltage junction block inside a Toyota RAV4 Prime PHEV battery pack.
- **WHY:** The computer bracket bolts directly over the junction block and internal harness routing path; installing the bracket, voltage sensing computer, or battery ECU early blocks access to the sensor, magnet valve, and charge-cable connectors and risks pinched wires or unlatched plugs.
- **PROOF:** WeberAuto (Toyota RAV4 Prime/PHEV High-Voltage Battery, Part 4) detailing the assembly order where the internal low-voltage harness, charge cable plugs, temperature sensors, pressure sensor, and magnet valves must be connected around/above the junction block before mounting the computer bracket and ECUs. ([source](https://www.youtube.com/watch?v=XZtNHiJxPuo))

### `AUTO-178` — motorcycle_airbag_certification (`PRIMARY`)
- **DON'T:** NEVER assume an electronic airbag cannot be evaluated on EN1621-4 impact attenuation before EN1621-5 takes effect.
- **WHEN:** Assessing electronic motorcycle airbags sold under PPE rules when vendors claim EN1621-4 applies only to mechanical deployment.
- **WHY:** While EN1621-4 formally covers mechanical triggering until EN1621-5 arrives, top manufacturers still test electronic bladders to EN1621-4 impact requirements; dismissing those numbers leaves buyers blind to actual bladder attenuation.
- **PROOF:** Bennetts BikeSocial review noting Alpinestars Tech-Air 3 and Dainese electronic airbags use EN1621-4 impact attenuation protocols to meet PPE legislation and enable buyer comparison ahead of EN1621-5. ([source](https://www.youtube.com/watch?v=C0219r4QPLs))

### `AUTO-181` — motorcycle_steering_input (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on shifting body weight to turn a motorcycle at speed instead of deliberate handlebar countersteering input.
- **WHEN:** Executing rapid corner turn-in, mid-corner line tightening, or sudden obstacle avoidance on a motorcycle at speed.
- **WHY:** Leaning torso weight alone without pushing the inside handlebar yields sluggish, delayed lateral drift, leaving the rider fighting the bike and unable to initiate sufficient lean fast enough in an emergency.
- **PROOF:** Chaos Causes side-by-side road demonstration showing pure body-weight lean drifts slowly across the road whereas pushing the inside bar produces an immediate, crisp direction change. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-183` — motorcycle_corner_exit (`PRIMARY`)
- **DON'T:** DO NOT leave the bars neutral or keep pushing the inside bar when you need to stand the motorcycle upright exiting a turn.
- **WHEN:** Recovering from lean angle at corner exit or straightening the motorcycle after an avoidance swerve.
- **WHY:** The tires remain tucked toward the outside of the turn relative to the chassis until reverse countersteering (pushing the outside bar) drives the wheels back underneath the center of mass to stand the bike upright.
- **PROOF:** Chaos Causes countersteering tutorial demonstrating that standing the motorcycle back up after a corner requires pushing the opposite side of the handlebars from turn-in. ([source](https://www.youtube.com/watch?v=Ckf47afEFpQ))

### `AUTO-185` — motorcycle_body_position_counterlean (`PRIMARY`)
- **DON'T:** NEVER hang your body off to the inside of a turn during tight low-speed maneuvers or rapid side-to-side pivots.
- **WHEN:** Performing tight low-speed turns, rapid chicanes, or late-braking V-shaped corner pivots on street, dirt, or supermoto bikes.
- **WHY:** Moving a rider's heavy torso from one extreme side to the other is slow and destabilizing, slowing direction changes and upsetting slow-speed balance compared to keeping the torso upright while leaning the bike underneath.
- **PROOF:** FortNine analysis of supermoto/dirt pivots and retired police instructor/crash investigator demonstration showing counterbalance keeps the torso stationary for rapid V-shaped direction changes and tight low-speed equilibrium. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-187` — motorcycle_street_visibility_positioning (`PRIMARY`)
- **DON'T:** NEVER tuck down low to the inside of a blind street corner when you are not actually near maximum tire edge grip.
- **WHEN:** Cornering on public street roads or in urban traffic where unseen hazards or braking demands can arise mid-turn.
- **WHY:** Tucking inside drops rider eye height and blocks forward sightlines while slowing emergency inputs, whereas staying upright in a counterlean maximizes view across the corner and improves braking and chassis stability.
- **PROOF:** FortNine street-riding comparison with retired police instructor and major crash investigator contrasting tucked inside blind spots against upright counterleaning for full corner vision and braking stability. ([source](https://www.youtube.com/watch?v=U1mSavQ_DXs))

### `AUTO-067` — combustion_diagnostics (`ENCYC`)
- **DON'T:** NEVER conflate engine knocking (detonation) with pre-ignition during combustion diagnostics, while still guarding against pre-ignition triggering detonation.
- **WHEN:** Troubleshooting abnormal combustion in spark-ignition internal combustion engines.
- **WHY:** Pre-ignition (ignition before the spark event) and knocking (uncontrolled end-gas explosion outside the flame front) are distinct phenomena; misidentifying one misses the root cause, though early pre-ignition can escalate cylinder heat/pressure and trigger subsequent knocking.
- **PROOF:** Combustion physics separation established in spark-ignition engine diagnostics (Lodge Brothers 1914; Harry Ricardo 1916–1919 aircraft engine investigations). ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-068` — fuel_delivery_thermodynamics (`ENCYC`)
- **DON'T:** DO NOT expose liquid gasoline delivery lines or pumps to excessive engine heat or high-altitude low-boiling-point conditions without vapor-pressure margin.
- **WHEN:** Gasoline fuel delivery systems operating under elevated under-hood/ambient heat or reduced atmospheric pressure at high altitude.
- **WHY:** Reduced boiling margin vaporizes liquid fuel before it reaches metering components, breaking hydraulic pump feed pressure and starving the engine of fuel.
- **PROOF:** Vapor lock fuel-starvation stalls in carburetor and fuel-injected gasoline engines operating under high engine heat, hot climate, or high altitude. ([source](https://en.wikipedia.org/wiki/Vapor_lock))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `AUTO-116` — customer_blame_bias_triage (`PRIMARY`)
- **DON'T:** DO NOT let a customer's "ever since you worked on it" framing push you into blaming an unrelated bolt-on mechanical job for an electrical or engine stall.
- **WHEN:** An abrupt stall or drivability issue surfaces right after non-invasive mechanical work such as bolting on a cat-back exhaust without welding or torching.
- **WHY:** Conflating timing with causation wastes diagnostic hours re-checking unrelated exhaust hardware instead of isolating the engine management, ignition, or fuel fault actually killing the engine.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2009 Dodge Challenger with under 10,000 miles: recognized that simply unbolting and bolting a cat-back exhaust with no welding or cutting torch could not cause a key-off idle stall despite the customer saying it never happened prior. ([source](https://www.youtube.com/watch?v=bh2SVH1xmVs))

### `AUTO-128` — intermittent_drivability_triage (`PRIMARY`)
- **DON'T:** NEVER dismiss an intermittent rough-running and check-engine-light complaint as unfixable just because the car runs smoothly when dropped off.
- **WHEN:** An under-warranty vehicle presents with an intermittent rough-idle or MIL event occurring a few times a month alongside customer phone video or stored codes.
- **WHY:** Intermittent cam-timing faults frequently clear by the time the vehicle reaches the service bay; ignoring customer video evidence and failing to scan stored DTCs leaves a legitimate warranty fault undiagnosed until component failure or breakdown.
- **PROOF:** South Main Auto LLC (Eric O.) on a 2025 Hyundai Palisade 3.8L at 30k miles: called out the dealer for telling the original owner to "kick rocks" because it wasn't acting up on arrival, even though she had phone video of the chugging and a stored P000A code. ([source](https://www.youtube.com/watch?v=xa7wvnEQq4Q))
