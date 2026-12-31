# Automotive Mechanics, EVs & NHTSA Recalls — Negative-Space Constraints (`68` verified)

> Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer, ignition & tire defects  
> **Compressed constraints:** `68` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (66)

### `AUTO-001` — accelerator_pedal_retention
- **DON'T:** Do not attach an accelerator pedal pad in a manner that allows the pad to dislodge from the pedal under driver actuation forces.
- **WHEN (Context/Regime):** During normal or high-force foot actuation on accelerator pedal assemblies with separately attached pedal pads (such as the 2024 Tesla Cybertruck).
- **WHY IT BREAKS:** Once the accelerator pedal pad dislodges from the underlying pedal structure, the loose pad shifts out of alignment and can wedge the pedal mechanically against nearby cabin surfaces, causing unintended vehicle acceleration.
- **PROOF:** NHTSA Recall 24V276000 (Tesla recall SB-24-33-003) recalled 2024 Tesla Cybertruck vehicles because the accelerator pedal pad could dislodge and trap the pedal against interior trim, requiring pedal assembly repair or replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V276000))

### `AUTO-002` — adas_longitudinal_control
- **DON'T:** DO NOT allow automated speed-control software to under-react to posted speed-limit transitions or ignore driver speed adjustments that exceed posted limits.
- **WHEN (Context/Regime):** Automated driving software traverses speed-zone transitions or accepts driver set-speed offsets above posted road limits.
- **WHY IT BREAKS:** Insufficient response to posted speed-limit drops or unmitigated driver overspeed adjustments leaves the vehicle traveling faster than road geometry and traffic expectations allow, increasing crash risk.
- **PROOF:** NHTSA Recall 23V085000 (Tesla SB-23-00-001) covering 2016-2023 Model S/X, 2017-2023 Model 3, and 2020-2023 Model Y vehicles equipped with FSD Beta. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V085000))

### `AUTO-003` — adas_motion_planning
- **DON'T:** DO NOT permit automated steering/planning software to proceed straight from turn-only lanes, enter stop-sign intersections without a full stop, or enter steady yellow signals without caution.
- **WHEN (Context/Regime):** Automated or adaptive steering/navigation software (such as FSD Beta) executes intersection traversal across turn-only markings, stop signs, or steady yellow traffic signals.
- **WHY IT BREAKS:** Violating lane-use arrows, rolling past stop lines without a complete stop, or clearing late yellow phases generates unlawful, unpredictable vehicle trajectories into conflicting traffic, increasing crash risk.
- **PROOF:** NHTSA Recall 23V085000 (Tesla SB-23-00-001) covering 2016-2023 Model S/X, 2017-2023 Model 3, and 2020-2023 Model Y vehicles equipped with FSD Beta. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V085000))

### `AUTO-004` — automatic_transmission_park_mechanism
- **DON'T:** NEVER allow an automatic transmission assembly to leave fasteners un-torqued where a loose bolt can block park-gear engagement independently of shifter-position indication.
- **WHEN (Context/Regime):** Automatic transmissions where the driver-facing shifter selector can indicate "PARK" separately from positive mechanical engagement of the internal park gear.
- **WHY IT BREAKS:** A loose internal bolt physically blocks the transmission from engaging the park gear while the shifter still reads "PARK," giving the driver false confirmation and allowing unintended vehicle rollaway.
- **PROOF:** NHTSA Recall 23V070000 (Ford 23S06) on 2022-2023 F-150, Mustang, Explorer, Bronco, and 2023 Lincoln Aviator vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V070000))

### `AUTO-005` — automotive_recall_governance
- **DON'T:** NEVER withhold or delay a safety recall once engineering or internal records reveal a motion-critical defect such as inadvertent engine shutoff and airbag disablement.
- **WHEN (Context/Regime):** Automaker post-production defect discovery involving vehicle control, propulsion, or occupant restraint systems.
- **WHY IT BREAKS:** Continuing fleet operation with a known latent switch/restraint failure multiplies fatal crash exposure across millions of vehicles and triggers criminal deferred-prosecution penalties.
- **PROOF:** General Motors delayed recalling faulty ignition switches for at least a decade prior to February 6, 2014, resulting in 124 compensated deaths and a $900 million US deferred prosecution forfeiture. ([source](https://en.wikipedia.org/wiki/General_Motors_ignition_switch_recalls))

### `AUTO-006` — body_glazing_water_ingress
- **DON'T:** DO NOT leave an improperly bonded windshield perimeter seal in service or attempt spot sealing instead of removing and reinstalling the windshield with a new seal.
- **WHEN (Context/Regime):** Windshield glazing installation and wet-weather exposure on 2023 BMW X5 and X7 vehicles.
- **WHY IT BREAKS:** An incomplete or compromised windshield bond lets exterior water leak into the cabin and reach electrical components, creating a short-circuit path that increases the risk of a fire.
- **PROOF:** NHTSA Recall 22V820000: 2023 BMW X5 (sDrive40i, xDrive40i, xDrive45e) and X7 xDrive40i windshield bonding water-ingress recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V820000))

### `AUTO-007` — chassis_wiring_packaging
- **DON'T:** DO NOT route an electric parking brake wiring harness within contact clearance of the rear axle housing without abrasion protection and positive tie-down retention.
- **WHEN (Context/Regime):** Underbody harness routing near moving rear-axle housings on single-exhaust pickup chassis configurations.
- **WHY IT BREAKS:** Physical contact between the axle housing and the unshielded harness damages the wiring insulation and conductors, triggering unintended activation of the electric parking brake while driving.
- **PROOF:** NHTSA Recall 23V509000 (Ford 23S35) on 2021-2023 Ford F-150 vehicles equipped with a single exhaust system. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V509000))

### `AUTO-008` — crashworthiness_fuel_systems
- **DON'T:** DO NOT mount a passenger vehicle fuel tank in a rear crush path where rear-end collision deformation can rupture the tank.
- **WHEN (Context/Regime):** Subcompact and passenger automobiles (such as the 1970–1980 Ford Pinto) subjected to rear-end impact loads.
- **WHY IT BREAKS:** Rear-end structural collapse punctures or tears the exposed fuel tank, releasing liquid fuel and vapor that ignite into deadly post-collision fires.
- **PROOF:** 1970–1980 Ford Pinto fuel tank rupture fires following rear-end collisions, which became a landmark safety and tort-reform case study. ([source](https://en.wikipedia.org/wiki/Ford_Pinto))

### `AUTO-009` — door_latch_child_safety_locks
- **DON'T:** Do not assume a rear door is secure against interior opening solely because the child safety lock is set to the ON position without functionally verifying inside-handle disengagement on each rear door independently.
- **WHEN (Context/Regime):** During end-of-line inspection or field validation of rear door child safety locks on 2023-2024 Ford Bronco 4-door vehicles (specifically the left-side rear door).
- **WHY IT BREAKS:** A malfunctioning child safety lock mechanism in the left-side rear door latch fails to disengage the interior release when set to ON, allowing the door to be opened unintentionally from inside the cabin.
- **PROOF:** NHTSA Recall 24V189000 (Ford Recall 24S15) on 2023-2024 Ford Bronco 4-door vehicles, where the left-side rear door could be opened from inside despite the child safety lock being ON. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V189000))

### `AUTO-010` — door_latch_remediation
- **DON'T:** Do not treat a malfunctioning rear-door child safety lock that permits interior opening as a minor linkage or switch-lever adjustment when the latch safety mechanism fails; inspect the locks and replace the rear door latch assembly as necessary.
- **WHEN (Context/Regime):** When servicing 2023-2024 Ford Bronco 4-door vehicles exhibiting interior rear-door opening with the child safety lock engaged.
- **WHY IT BREAKS:** Because the failure resides in the malfunctioning rear door latch child-lock mechanism itself, leaving the defective latch in place preserves the risk of unintentional interior door opening.
- **PROOF:** NHTSA Recall 24V189000 (Ford Recall 24S15) remedy specifying dealer inspection of child safety locks and replacement of the rear door latch on 2023-2024 Ford Bronco 4-door vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V189000))

### `AUTO-011` — drivetrain_metallurgy
- **DON'T:** NEVER install or release a front axle pinion gear set into service without completing its specified heat treatment.
- **WHEN (Context/Regime):** Front-drive axle pinion gears transmitting 4-wheel-drive powertrain torque.
- **WHY IT BREAKS:** An un-heat-treated pinion lacks surface hardness and core strength, causing it to fracture under drivetrain torque, destroying 4-wheel drive and potentially locking up the front wheels mid-drive.
- **PROOF:** NHTSA Recall 23V128000 (Ford 23S07) on 2023 Ford F-150, Expedition, and Lincoln Navigator vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V128000))

### `AUTO-012` — emissions_control_software
- **DON'T:** NEVER program engine control unit (ECU) software to activate emissions controls only during laboratory test cycles while disabling them in real-world driving.
- **WHEN (Context/Regime):** Turbocharged direct-injection (TDI) diesel ECUs calibrated to detect laboratory certification cycles and alter NOx aftertreatment/control outside test conditions.
- **WHY IT BREAKS:** Suppressing emissions controls during normal road operation produces up to 40x higher real-world NOx emissions than laboratory benchmarks and constitutes illegal Clean Air Act defeat-device fraud.
- **PROOF:** 2015 Volkswagen emissions scandal (Dieselgate): EPA Clean Air Act Notice of Violation covering ~11 million MY 2009–2015 TDI diesel cars (~500,000 US) emitting up to 40x legal NOx on the road. ([source](https://en.wikipedia.org/wiki/Volkswagen_emissions_scandal))

### `AUTO-013` — ev_charging_interim_mitigation
- **DON'T:** Never charge affected Porsche vehicles at home with the pre-APB6 220V/240V compact/portable charging cable before receiving the temperature-sensor replacement cord.
- **WHEN (Context/Regime):** Home charging of Porsche vehicles covered by recall APB6 prior to installation of the temperature-sensor-equipped 220V/240V cable.
- **WHY IT BREAKS:** Continued 220V/240V home use with the un-sensored compact cable can exceed outlet current capability and overheat the outlet or cord; only 110V home charging or public stations avoid that thermal failure mode.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Porsche explicitly instructs owners not to use the 220V/240V compact/portable charging cable and to use only the 110V home charging cable or public charging stations until replacement parts arrive. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `AUTO-014` — ev_driveline_metallurgy
- **DON'T:** NEVER install or retain rear inner driveshafts with improper heat treatment in high-torque electric vehicle drivelines.
- **WHEN (Context/Regime):** Propulsive torque loading on rear inner driveshafts of 2023 Hyundai IONIQ 5, IONIQ 6, and Genesis GV60 vehicles.
- **WHY IT BREAKS:** Improper heat treatment leaves the rear inner driveshaft below required load-bearing strength, allowing the shaft to fracture under driving load and causing an abrupt loss of drive power.
- **PROOF:** NHTSA Recall 24V065000 (Hyundai 253(H) / Genesis 017G(G)): 2023 IONIQ 5, IONIQ 6, and GV60 rear inner driveshaft fracture. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V065000))

### `AUTO-015` — ev_high_voltage_isolation
- **DON'T:** NEVER ship or leave in service an EV traction battery pack with an unverified or defective pyrotechnic battery disconnect.
- **WHEN (Context/Regime):** High-voltage traction battery propulsion architecture relies on a pyrotechnic disconnect triggered by crash or fault detection.
- **WHY IT BREAKS:** A defective pyrotechnic disconnect fails to physically sever and isolate the high-voltage traction battery after a crash or fault, leaving live high-voltage conductors energized and creating a severe electrical shock hazard.
- **PROOF:** NHTSA Recall 23V434000 (Tesla SB-23-16-005) on 2023 Tesla Model 3 and Model Y vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V434000))

### `AUTO-016` — ev_iccu_coupled_hw_sw_remedy
- **DON'T:** Do not remediate an EV ICCU 12-volt charging failure with a software update alone while omitting physical inspection and replacement of the ICCU and its fuse, nor swap hardware without updating ICCU software.
- **WHEN (Context/Regime):** When servicing 2022-2024 Kia EV6 vehicles affected by ICCU damage and loss of 12-volt battery charging.
- **WHY IT BREAKS:** If the ICCU or its fuse is already damaged, a firmware update cannot restore 12V charging; conversely, replacing the hardware without updating the ICCU software leaves the replacement unit exposed to the same damage mechanism.
- **PROOF:** NHTSA Recall 24V200000 (Kia Recall SC302) requiring dealers to inspect and replace the ICCU and its fuse as necessary in addition to updating the ICCU software on 2022-2024 Kia EV6 vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V200000))

### `AUTO-017` — ev_low_voltage_power_architecture
- **DON'T:** DO NOT operate E-GMP electric vehicles with an uninspected Integrated Charging Control Unit (ICCU) and fuse or unpatched ICCU firmware supporting the 12-volt bus.
- **WHEN (Context/Regime):** Continuous 12V auxiliary battery charging on 2022–2024 Hyundai IONIQ 5, 2023–2025 IONIQ 6, and electrified Genesis GV60/GV70/G80 models.
- **WHY IT BREAKS:** Damage to the ICCU or its fuse halts DC-DC charging of the 12-volt battery; once the 12V bus discharges, vehicle control systems lose low-voltage power and cause a sudden loss of drive power.
- **PROOF:** NHTSA Recall 24V868000 (Hyundai 272 / Genesis 025G): E-GMP ICCU damage and 12-volt battery charging loss. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V868000))

### `AUTO-018` — ev_ota_fleet_compliance
- **DON'T:** Never keep 2022-2023 Lucid Air vehicles in road service on software version 2.0.64 or older without applying the SR-23-04-0 OTA update.
- **WHEN (Context/Regime):** Operating 2022-2023 Lucid Air vehicles prior to verifying OTA installation past software version 2.0.64.
- **WHY IT BREAKS:** Unpatched vehicles remain exposed to an unhandled inverter power module fault path that drops propulsion torque instantaneously without warning the driver.
- **PROOF:** NHTSA Recall 23V523000 (Lucid recall SR-23-04-0): Lucid issued a mandatory free over-the-air (OTA) update for 2022-2023 Air vehicles running software 2.0.64 and older to prevent unwarned drive-power loss. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V523000))

### `AUTO-019` — ev_traction_battery
- **DON'T:** NEVER charge unremediated defective high-voltage traction battery modules above a 90% Target Charge Level or deplete them below 70 miles of remaining range.
- **WHEN (Context/Regime):** Interim operation of 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV vehicles awaiting defective battery module replacement.
- **WHY IT BREAKS:** Charging compromised traction battery modules to full or near-full capacity (>90% SoC) or deep-discharging below 70 miles remaining range drives affected cells into a high-stress regime capable of igniting a high-voltage battery fire.
- **PROOF:** NHTSA Recall 21V650000 (GM N212345940, expanding 21V-560): 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV traction battery fire recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V650000))

### `AUTO-020` — ev_traction_battery
- **DON'T:** DO NOT charge unremediated high-voltage traction battery vehicles indoors overnight or leave them parked inside structures immediately after charging.
- **WHEN (Context/Regime):** Post-charge storage and unattended overnight charging of unremediated 2020–2022 Chevrolet Bolt EV and 2022 Bolt EUV vehicles.
- **WHY IT BREAKS:** Because defective modules can ignite at or near full state of charge, unattended indoor overnight charging or indoor parking post-charge allows a traction battery fire to spread directly into enclosed garages or adjacent structures.
- **PROOF:** NHTSA Recall 21V650000 (GM N212345940): GM interim owner directive requiring outdoor post-charge parking and prohibiting overnight indoor charging. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V650000))

### `AUTO-021` — ev_traction_battery
- **DON'T:** DO NOT charge high-voltage battery packs with suspected misaligned cell electrodes above 80% maximum state of charge or park them indoors near structures.
- **WHEN (Context/Regime):** Interim operation and parking of 2023–2024 Hyundai Ioniq 5 vehicles prior to full high-voltage battery system assembly replacement.
- **WHY IT BREAKS:** Misaligned electrodes within the high-voltage cells can trigger an internal cell failure and fire either while driving or while parked, threatening surrounding structures if charged above 80% or parked indoors.
- **PROOF:** NHTSA Recall 26V432000 (Hyundai 305): 2023–2024 Hyundai Ioniq 5 misaligned cell electrodes traction battery recall. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V432000))

### `AUTO-022` — exhaust_aftertreatment
- **DON'T:** NEVER install a three-way catalytic converter expecting NOx reduction on a lean-burn or diesel engine operating lean of stoichiometry.
- **WHEN (Context/Regime):** Lean-burn gasoline or diesel internal combustion engines operating with excess oxygen (lean combustion) rather than stoichiometric or fuel-rich air-fuel mixtures.
- **WHY IT BREAKS:** Three-way catalytic converters require fuel-rich or stoichiometric exhaust gas to chemically reduce NOx; excess oxygen in lean-burn/diesel exhaust prevents NOx reduction, limiting effective catalysis to two-way oxidation of particulate matter, CO, and hydrocarbons.
- **PROOF:** Emissions-control chemistry constraint driving 1975/1981 US gasoline three-way converter adoption versus continued use of two-way oxidation-only converters on lean-burn and diesel engines. ([source](https://en.wikipedia.org/wiki/Catalytic_converter))

### `AUTO-023` — exhaust_toxicology
- **DON'T:** NEVER operate internal combustion vehicles or carbon-fuel heaters in unvented enclosures or with leaky exhaust systems, and NEVER rely on odor or airway irritation to detect carbon monoxide.
- **WHEN (Context/Regime):** Spaces exposed to incomplete carbon-fuel combustion exhaust from motor vehicles or heaters.
- **WHY IT BREAKS:** CO is colorless, odorless, and initially non-irritating, giving zero sensory warning while binding hemoglobin into carboxyhemoglobin (COHb), blocking oxygen transport and carbon dioxide expulsion and inhibiting myoglobin, Cytochrome P450, and mitochondrial cytochrome oxidase.
- **PROOF:** Carbon monoxide poisoning mechanism and prevention standards requiring CO detectors, venting, and intact vehicle exhaust systems. ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning))

### `AUTO-024` — exhaust_toxicology
- **DON'T:** DO NOT allow CO exposure to exceed 25 mL/m³ (8-hour TWA) or blood COHb to exceed 15%, and NEVER terminate 100% oxygen therapy before symptoms resolve and HbCO falls below 3% (nonsmokers) or 10% (smokers).
- **WHEN (Context/Regime):** Occupational exposure monitoring and clinical management of suspected or confirmed carbon monoxide poisoning.
- **WHY IT BREAKS:** Above 15% COHb toxicity is consistently observed (30% is severe; arrhythmias, seizures, loss of consciousness, or death occur), and premature cessation of 100% oxygen leaves persistent carboxyhemoglobin impairing cellular respiration.
- **PROOF:** Clinical and occupational toxicology limits (TLV-TWA 25 mL/m³, FDA 14% COHb clinical cap, 15% toxicity threshold, 30% severe poisoning, and 3%/10% HbCO discharge criteria). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_poisoning))

### `AUTO-025` — exterior_body_accessories
- **DON'T:** DO NOT fasten an exterior accessory tonneau cover without positive anti-loosening hardware (spacers, washers, rubber washers, nuts, and cotter pins), or reuse covers with torn or split mounting holes.
- **WHEN (Context/Regime):** Pickup truck bed accessory tonneau cover attachment joints exposed to highway aerodynamic lift and road vibration.
- **WHY IT BREAKS:** Attachment joints lacking pinned/damped hardware work loose or tear and split the mounting holes, allowing the tonneau cover to detach mid-drive and become a flying road hazard.
- **PROOF:** NHTSA Recall 23V142000 (Toyota 23TB03/23TA03) on 2022-2023 Toyota Tundra and Tundra Hybrid vehicles with genuine accessory tonneau covers. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V142000))

### `AUTO-026` — exterior_lighting_fmvss108
- **DON'T:** NEVER ship rear reverse-lamp assemblies whose projected beam visibility falls outside required FMVSS 108 viewing angles.
- **WHEN (Context/Regime):** Photometric angular visibility testing under FMVSS 108 ('Lamps, Reflective Devices, and Associated Equipment') on 2022–2023 Rivian R1S vehicles.
- **WHY IT BREAKS:** If the reverse light beam is obscured or non-visible from specified off-axis angles, the vehicle violates FMVSS 108 and reduces backing visibility to nearby drivers and pedestrians.
- **PROOF:** NHTSA Recall 23V233000 (Rivian FSAM-1216): 2022–2023 Rivian R1S reverse light beam FMVSS 108 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V233000))

### `AUTO-027` — exterior_lighting_fmvss108
- **DON'T:** DO NOT deliver vehicles with uncalibrated headlight aim outside FMVSS 108 road-illumination alignment tolerances.
- **WHEN (Context/Regime):** End-of-line headlamp alignment inspection under FMVSS 108 on 2023–2024 Rivian EDV, R1S, and R1T vehicles.
- **WHY IT BREAKS:** Improperly aimed headlamps violate FMVSS 108 and fail to deliver sufficient down-road illumination, reducing driver nighttime visibility and increasing crash risk.
- **PROOF:** NHTSA Recall 24V367000 (Rivian FSAM-1445): 2023–2024 Rivian EDV, R1S, and R1T headlight aim FMVSS 108 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V367000))

### `AUTO-028` — friction_braking_hardware
- **DON'T:** DO NOT equip primary high-energy front axles with enclosed drum brakes where vented disc brakes are required to reject braking heat.
- **WHEN (Context/Regime):** Front-axle vehicle braking systems subjected to repeated high-speed deceleration or sustained steep-hill braking loads.
- **WHY IT BREAKS:** Drum brake enclosures trap heat around the shoes and drum surface, whereas disc rotors and pads vent heat directly to airflow; trapped heat drives earlier thermal fade and loss of braking torque.
- **PROOF:** Industry-wide replacement of front drum brakes with front disc brakes on modern vehicles due to drum brakes' higher susceptibility to brake fade. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-029` — friction_braking_thermodynamics
- **DON'T:** NEVER sustain continuous or repeated friction braking down long, steep descents or across consecutive high-speed stops without cooling margin.
- **WHEN (Context/Regime):** High-load, high-speed, or prolonged steep-grade descents using friction braking systems.
- **WHY IT BREAKS:** Cumulative thermal energy cannot dissipate quickly enough, overheating braking surfaces and inducing friction fade, mechanical distortion/fade, or brake fluid fade, sharply reducing stopping power.
- **PROOF:** Documented across automobiles, trucks, motorcycles, airplanes, and bicycles experiencing friction fade, mechanical fade, or fluid fade under sustained downhill or high-speed braking. ([source](https://en.wikipedia.org/wiki/Brake_fade))

### `AUTO-030` — fuel_delivery_thermodynamics
- **DON'T:** NEVER continue using winter-blend gasoline during hot summer weather.
- **WHEN (Context/Regime):** Warm ambient summer temperatures in gasoline-fueled vehicles loaded with winter-grade fuel formulated with lower viscosity and a lower boiling threshold for cold starts.
- **WHY IT BREAKS:** Lower-boiling-point winter fuel flashes from liquid to vapor inside fuel lines or the fuel pump, disrupting pump suction/feed pressure to the carburetor or fuel injection system and causing power loss, stalling, and hard hot-restarts.
- **PROOF:** Empirical vapor-lock stalling failures in gasoline internal combustion engines operated in summer on winter-formulated low-boiling-threshold fuel. ([source](https://en.wikipedia.org/wiki/Vapor_lock))

### `AUTO-031` — hardtop_glazing_retention
- **DON'T:** Do not release hard-top vehicles with unverified rear quarter glass panel installation (including removable quarter glass panels) where retention to the hard top is incomplete.
- **WHEN (Context/Regime):** During assembly or service installation of fixed or removable rear quarter glass panels onto modular vehicle hard tops (2023-2024 Ford Bronco and Bronco Heritage).
- **WHY IT BREAKS:** Improperly seated or secured quarter glass panels fail to stay retained in the hard top under vehicle vibration and aerodynamic loads, allowing the glass panel to detach onto the roadway and create a crash hazard.
- **PROOF:** NHTSA Recall 24V142000 (Ford recall 24S10) recalled 2023-2024 Ford Bronco and Bronco Heritage vehicles because rear quarter glass panels could be improperly installed to the hard top and detach, requiring Bronco panel reinstallation and Bronco Heritage rear left-hand removable quarter glass panel replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V142000))

### `AUTO-032` — hood_latch_state_detection
- **DON'T:** Do not ship hood-latch detection logic or assembly calibration that can fail to detect an unlatched hood condition after the hood has been opened.
- **WHEN (Context/Regime):** Following any hood-open event on front-trunk vehicles (2021-2024 Tesla Model 3/S/X and 2020-2024 Model Y) where software and latch-switch logic determine whether the hood is latched.
- **WHY IT BREAKS:** If the hood latch assembly fails to register the unlatched state after the hood is opened, the vehicle omits the open-hood alert and the unlatched hood can swing fully open during driving, obstructing the driver's view and increasing crash risk.
- **PROOF:** NHTSA Recall 24V554000 (Tesla recall SB-24-00-012) recalled 2021-2024 Model 3, Model S, Model X, and 2020-2024 Model Y vehicles where the hood latch assembly failed to detect an unlatched hood after opening, remediated via an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V554000))

### `AUTO-033` — hv_battery_leak_diagnostics
- **DON'T:** Never skip internal leakage testing or rely solely on external re-sealing when servicing an EV traction battery suspected of sealant insufficiency.
- **WHEN (Context/Regime):** Remediating 2023 Porsche Taycan high-voltage traction batteries flagged under recall APB2.
- **WHY IT BREAKS:** If liquid has already bypassed the insufficient sealant and accumulated internally, external patching traps moisture inside the pack where it continues to cause electrical arcing and fire risk; leakage testing and full pack replacement are required.
- **PROOF:** NHTSA Recall 23V615000 (Porsche recall APB2): Remedy requires dealers to test the high-voltage battery for leakage and replace the entire battery as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V615000))

### `AUTO-034` — instrument_cluster_ecu
- **DON'T:** DO NOT allow unhandled combination-meter ECU software errors to blank the instrument panel LCD display during vehicle operation.
- **WHEN (Context/Regime):** Fully digital LCD instrument clusters driven by a combination meter electronic control unit under FMVSS 101.
- **WHY IT BREAKS:** A combination meter ECU software fault that blanks the LCD extinguishes the speedometer and critical warning lights simultaneously while driving, depriving the operator of speed and fault visibility.
- **PROOF:** NHTSA Recall 23V111000 (Toyota 23TA02) on 2022-2023 Toyota Tundra and Tundra Hybrid vehicles failing FMVSS 101 (Control and Displays). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V111000))

### `AUTO-035` — instrument_cluster_fmvss_compliance
- **DON'T:** Do not display Brake, Park, or Antilock Brake System (ABS) warning lights on a vehicle instrument panel using a smaller font size than required by FMVSS 105 and FMVSS 135.
- **WHEN (Context/Regime):** When designing or updating instrument panel telltale typography across software-defined EV/automotive fleets (e.g., 2012-2024 Tesla Model S/X/3/Y and 2024 Cybertruck) subject to FMVSS 105 and FMVSS 135.
- **WHY IT BREAKS:** Reducing the font size below regulatory thresholds renders critical Brake, Park, and ABS safety warnings difficult for the driver to read on the instrument panel, directly failing FMVSS 105/135 compliance and increasing crash risk.
- **PROOF:** NHTSA Recall 24V051000 (Tesla recall SB-24-00-003) recalled 2012-2023 Model S, 2016-2024 Model X, 2017-2023 Model 3, 2019-2024 Model Y, and 2024 Cybertruck vehicles for undersized Brake, Park, and ABS warning light fonts violating FMVSS 105 and 135, remediated via an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V051000))

### `AUTO-036` — occupant_restraint_airbags
- **DON'T:** NEVER secure a roof-rail side curtain airbag with any twist or improper alignment along its mounting path.
- **WHEN (Context/Regime):** Installing or servicing left/right side curtain airbag modules on roof rails subject to FMVSS 214 (Side Impact Protection) and FMVSS 226 (Ejection Mitigation).
- **WHY IT BREAKS:** An improperly secured or twisted curtain airbag deploys off-axis during inflation instead of unrolling cleanly across the side window aperture, increasing occupant injury and ejection risk in a crash.
- **PROOF:** NHTSA Recall 21V834000 (Tesla SB-21-20-006) affecting 2020-2021 and 2023 Model 3 vehicles for FMVSS 214 and FMVSS 226 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V834000))

### `AUTO-037` — occupant_restraint_airbags
- **DON'T:** DO NOT design or install a passenger-side instrument panel top cover that mechanically obstructs the frontal airbag deployment envelope.
- **WHEN (Context/Regime):** Instrument panel trim and top-cover packaging sits over a concealed passenger-side frontal airbag module subject to FMVSS 208.
- **WHY IT BREAKS:** An interfering top cover prevents the passenger frontal airbag from breaking through and inflating as intended during a crash, degrading occupant restraint and increasing injury risk.
- **PROOF:** NHTSA Recall 23V072000 (Ford 23C01) on 2023 Ford F-150 vehicles failing FMVSS 208 (Occupant Crash Protection). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V072000))

### `AUTO-038` — occupant_restraint_airbags
- **DON'T:** DO NOT leave a driver frontal air bag module installed with a missing or improperly torqued steering-wheel retention fastener, or reuse an assembly whose fastener seats cannot hold torque.
- **WHEN (Context/Regime):** Assembly or service inspection of dual-fastener driver frontal air bag modules mounted to the steering wheel (2022 Chevrolet Bolt EV/EUV).
- **WHY IT BREAKS:** Only two fasteners anchor the driver frontal air bag module against deployment reaction loads; if either fastener is missing or loose, deployment forces destabilize the module housing and prevent proper cushion deployment in a crash.
- **PROOF:** NHTSA Recall 21V517000 (GM N212340860): 2022 Chevrolet Bolt EV and Bolt EUV driver frontal air bag fastener defect. ([source](https://www.nhtsa.gov/recalls?nhtsaId=21V517000))

### `AUTO-039` — occupant_restraint_airbags
- **DON'T:** NEVER install a passenger-side instrument panel cover without verifying the underside deployment perforation seam over the frontal air bag module.
- **WHEN (Context/Regime):** Manufacturing and installation of hidden-seam instrument panel covers over passenger frontal air bags (2022–2023 Chevrolet Bolt EV).
- **WHY IT BREAKS:** Without the scored underside perforation seam, the inflating passenger frontal air bag cannot cleanly rupture the instrument panel substrate along its designed tear path, obstructing or misdirecting deployment in a crash.
- **PROOF:** NHTSA Recall 23V567000 (GM N232414710): 2022–2023 Chevrolet Bolt EV instrument panel missing passenger air bag perforation. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V567000))

### `AUTO-040` — occupant_restraint_fmvss202
- **DON'T:** NEVER install second-row outboard seat head-restraint guide sleeves manufactured without internal locking tabs.
- **WHEN (Context/Regime):** Head restraint assembly and FMVSS 202 ('Head Restraints') compliance on 2023 BMW X5 second-row outboard seats.
- **WHY IT BREAKS:** Without locking tabs inside the guide sleeves to retain the restraint posts at height, the head restraint fails FMVSS 202 and cannot properly restrain an occupant's head during a crash.
- **PROOF:** NHTSA Recall 23V253000: 2023 BMW X5 second-row outboard head restraint guide sleeve FMVSS 202 noncompliance. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V253000))

### `AUTO-041` — occupant_restraint_hmi_compliance
- **DON'T:** Never ship instrument cluster software that fails to trigger both the visual seat belt warning light and audible chime for an unbelted occupant.
- **WHEN (Context/Regime):** An unbelted passenger occupies a seat in affected 2020-2023 Porsche Taycan models (Taycan, 4S, GTS, Turbo, Turbo S, Cross Turismo) running pre-APA2 cluster software.
- **WHY IT BREAKS:** A defect in the instrument cluster software suppresses both visual and audible alerts for unbelted passengers, causing FMVSS 208 non-compliance and leaving passengers unalerted to fasten belts before a crash.
- **PROOF:** NHTSA Recall 23V176000 (Porsche recall APA2): 2020-2023 Porsche Taycan variants fail FMVSS 208 ('Occupant Crash Protection') because instrument cluster software fails to activate the warning light and audible chime for an unbelted passenger. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V176000))

### `AUTO-042` — occupant_restraint_systems
- **DON'T:** NEVER rely on pyrotechnic airbags as a standalone substitute for seat belts or leave a deployed single-use airbag module unreplaced.
- **WHEN (Context/Regime):** Vehicle collisions where crash ECU sensors fire pyrotechnic airbag modules designed as single-use supplements to seat belts.
- **WHY IT BREAKS:** Airbags inflate and immediately deflate within milliseconds strictly as a supplemental cushion; without seat belts occupants flail out of position, and a spent single-use pyrotechnic module provides zero protection in subsequent impacts.
- **PROOF:** Modern supplemental inflatable restraint (SRS) architecture requiring primary seat-belt restraint and single-use pyrotechnic module replacement after crash deployment. ([source](https://en.wikipedia.org/wiki/Airbag))

### `AUTO-043` — ota_recall_supersession_governance
- **DON'T:** Never exempt vehicles previously patched under an initial software recall from a superseding recall when the safety-critical defect persists in the field.
- **WHEN (Context/Regime):** Managing fleet compliance after Volvo R10320 (NHTSA 25V282000) was superseded by Volvo R10333 (NHTSA 25V908000) for the FMVSS 111 rearview camera failure.
- **WHY IT BREAKS:** The initial OTA/dealer software patch (R10320) failed to fully prevent rearview camera blanking in reverse, so treating 25V282000-repaired VINs as closed leaves those vehicles non-compliant with FMVSS 111 and exposed to backing crashes.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): Explicitly replaces NHTSA 25V282 (Volvo R10320) and mandates that vehicles previously repaired under 25V282 must have the new R10333 software remedy performed. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `AUTO-044` — ota_software_safety_controls
- **DON'T:** NEVER deploy an over-the-air (OTA) vehicle software update without regression-verifying that windshield defroster and defogger controls remain active.
- **WHEN (Context/Regime):** OTA software releases affecting HVAC/body control modules on software-defined vehicles (2022–2023 Rivian R1T and R1S).
- **WHY IT BREAKS:** A software regression can deactivate windshield defroster and defogger controls, preventing the driver from clearing windshield fog or frost and degrading forward visibility.
- **PROOF:** NHTSA Recall 23V783000 (Rivian FSAM-1331): 2022–2023 Rivian R1T and R1S OTA update deactivating defroster/defogger controls. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V783000))

### `AUTO-045` — payload_labeling_compliance
- **DON'T:** NEVER under-report the total weight of port- or dealer-installed accessories (such as spray-on bed liners) on the load-carrying capacity modification label.
- **WHEN (Context/Regime):** Vehicles modified with non-skid spray-on bed liners or accessories prior to delivery under FMVSS 110 payload labeling rules.
- **WHY IT BREAKS:** Listing less accessory weight than actually installed overstates available payload on the placard, misleading operators into unintentionally overloading the vehicle and tires.
- **PROOF:** NHTSA Recall 22V854000 (Gulf States Toyota 22R2) on 2023 Toyota Tundra pickup trucks failing FMVSS 110 (Tire Selection and Rims). ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V854000))

### `AUTO-046` — pedal_trim_clearance
- **DON'T:** Do not design interior trim boundaries around the accelerator pedal travel envelope where a dislodged pedal pad can become trapped and hold the pedal down.
- **WHEN (Context/Regime):** When packaging accelerator pedal assemblies adjacent to floor or console interior trim in the footwell (as in the 2024 Tesla Cybertruck).
- **WHY IT BREAKS:** Insufficient clearance or snagging geometry between the pedal stroke path and surrounding interior trim allows a shifted pedal pad to catch on the trim, trapping the accelerator in an open position and causing unintended acceleration.
- **PROOF:** NHTSA Recall 24V276000 (Tesla recall SB-24-33-003) documented that on 2024 Tesla Cybertruck vehicles, a dislodged accelerator pedal pad could cause the pedal to become trapped by adjacent interior trim, creating unintended acceleration risk. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V276000))

### `AUTO-047` — pyrotechnic_restraint_packaging
- **DON'T:** DO NOT terminate a pyrotechnic seat belt pretensioner exhaust path adjacent to unprotected B-pillar carpet fibers without a shielding metal foil barrier and pretensioner cover.
- **WHEN (Context/Regime):** Crash events triggering pyrotechnic seat belt pretensioner deployment near B-pillar interior trim (2017–2023 Chevrolet Bolt EV).
- **WHY IT BREAKS:** Upon pretensioner firing, hot exhaust gases vent directly onto exposed carpet fibers near the B-pillar, igniting the fibers and starting a post-crash vehicle fire.
- **PROOF:** NHTSA Recall 22V930000 (GM N222383790): 2017–2023 Chevrolet Bolt EV B-pillar pretensioner exhaust carpet fire. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V930000))

### `AUTO-048` — rear_suspension_corrosion_retention
- **DON'T:** Do not deploy external-reservoir rear shock absorbers without corrosion protection sufficient to prevent structural body/mount degradation over multi-year service life.
- **WHEN (Context/Regime):** Across multi-year environmental exposure on 2021-2024 Ford Bronco vehicles equipped with external-reservoir rear shock absorbers.
- **WHY IT BREAKS:** Corrosion weakens the rear shock absorber housing or reservoir attachment until structural failure occurs, causing the external reservoir to detach onto the roadway as a crash hazard.
- **PROOF:** NHTSA Recall 25V025000 (Ford Recall 25S01) recalling 2021-2024 Ford Bronco vehicles whose rear shock absorbers corrode and fail, detaching the external reservoir. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V025000))

### `AUTO-049` — recall_remediation_lifecycle
- **DON'T:** NEVER treat an earlier completed recall repair (NHTSA 24V-204) as final clearance once an expanded replacement campaign (NHTSA 24V-868) is issued.
- **WHEN (Context/Regime):** Recall compliance verification on E-GMP vehicles previously repaired under Hyundai recall 257/021G (24V-204).
- **WHY IT BREAKS:** Because 24V-868 superseded and expanded 24V-204 with updated ICCU/fuse inspection and software requirements, vehicles carrying only the earlier 24V-204 repair remain vulnerable to ICCU failure, 12V depletion, and loss of drive power.
- **PROOF:** NHTSA Recall 24V204000 (Hyundai 257/021G), explicitly replaced and expanded by NHTSA Recall 24V868000. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V204000))

### `AUTO-050` — recall_supersession_fleet_tracking
- **DON'T:** Do not treat vehicles that completed an earlier recall repair as permanently cleared when a superseding recall expands and replaces the campaign with an updated remedy.
- **WHEN (Context/Regime):** When managing recall completion for 2022-2024 Kia EV6 VINs previously repaired under NHTSA Recall 24V200000 (Kia SC302) after issuance of NHTSA Recall 24V867000 (Kia SC327).
- **WHY IT BREAKS:** Vehicles repaired solely under the superseded 24V200000 remedy can still suffer ICCU damage, 12-volt charging failure, and loss of drive power unless brought back in for the expanded SC327 repair.
- **PROOF:** NHTSA Recall 24V867000 (Kia Recall SC327) on 2022-2024 Kia EV6 vehicles, which expands and replaces NHTSA Recall 24V200000 and explicitly requires vehicles previously repaired under 24V-200 to complete the new remedy. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V867000))

### `AUTO-051` — reciprocating_engine_mechanics
- **DON'T:** NEVER allow a volume of liquid exceeding the minimum cylinder clearance volume at top dead center to enter a reciprocating internal combustion engine cylinder.
- **WHEN (Context/Regime):** Reciprocating internal combustion engines (or any gas-compressing piston device) during the compression stroke when liquid enters the combustion chamber above end-of-stroke clearance volume.
- **WHY IT BREAKS:** Because liquids are incompressible, the rising piston physically hits a solid fluid barrier before completing its stroke, stalling rotation and inducing catastrophic mechanical failure.
- **PROOF:** Physical hydrolock (hydrostatic/hydraulic lock) failure mechanism in reciprocating gas-compression internal combustion engines. ([source](https://en.wikipedia.org/wiki/Hydrolock))

### `AUTO-052` — seat_structural_fasteners
- **DON'T:** DO NOT operate a driver seat assembly when any one of its four backrest-to-seat-frame attachment bolts is missing or improperly installed.
- **WHEN (Context/Regime):** Structural retention of the driver seat backrest to the seat frame under crash loads on 2023 BMW X5 vehicles.
- **WHY IT BREAKS:** With one of the four structural backrest-to-frame bolts missing or improperly seated, the driver seat backrest loosens and cannot properly restrain the occupant during a crash.
- **PROOF:** NHTSA Recall 22V942000: 2023 BMW X5 (sDrive40i, M50i, xDrive45e) driver seat backrest bolt defect. ([source](https://www.nhtsa.gov/recalls?nhtsaId=22V942000))

### `AUTO-053` — seat_structure_welding
- **DON'T:** NEVER compromise weld integrity on a front passenger seat-back frame or recliner structure.
- **WHEN (Context/Regime):** Front passenger seat-back frames carrying occupant inertial loads during collisions under FMVSS 207 and 201.
- **WHY IT BREAKS:** Improper seat-back frame welds yield under crash deceleration, causing the seat-back position to collapse and failing to restrain the occupant.
- **PROOF:** NHTSA Recall 23V092000 (Honda 6PK) on 2023 Honda CR-V vehicles failing FMVSS 207 (Seating Systems) and FMVSS 201 (Occupant Protection in Interior Impact). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V092000))

### `AUTO-054` — spark_ignition_combustion
- **DON'T:** DO NOT allow pockets of air/fuel mixture in a spark-ignition cylinder to explode outside the normal spark-plug flame front or shift peak combustion away from optimal stroke timing.
- **WHEN (Context/Regime):** Four-stroke spark-ignition internal combustion engines operating under cylinder pressure/thermal conditions where unburned end-gas auto-ignites before flame-front arrival.
- **WHY IT BREAKS:** Off-schedule detonation creates supersonic shock waves (audible metallic pinging) and extreme cylinder pressure spikes outside the optimal piston-stroke window, hammering and destroying internal engine components.
- **PROOF:** Investigated by Lodge Brothers (November 1914) in motorcycles and Harry Ricardo (1916–1919) in aircraft engine failure studies on spark knock/detonation. ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-055` — steering_gearbox_tribology
- **DON'T:** DO NOT assemble a steering gearbox with mis-specified worm-gear spring preload or insufficient/unevenly distributed internal grease.
- **WHEN (Context/Regime):** Worm-gear steering gearbox assemblies requiring controlled spring preload and boundary lubrication.
- **WHY IT BREAKS:** Incorrect worm-gear spring manufacturing or inadequate grease distribution generates excessive internal sliding friction in the gearbox, causing heavy or sticky steering effort and increasing crash risk.
- **PROOF:** NHTSA Recall 24V744000 (Honda SJS, MJU, QJT, VJV) on 2022-2025 Honda Civic, CR-V, HR-V, and Acura Integra models. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V744000))

### `AUTO-056` — steering_stability_dynamics
- **DON'T:** DO NOT operate a single-steering-pivot vehicle at high speed—or susceptible tricycle-gear light aircraft below 80 km/h (50 mph)—without sufficient steering damping against wheel-shimmy resonance.
- **WHEN (Context/Regime):** Vehicles with a single steering pivot point and free-steerable wheel exposed to an initial road/runway disturbance at speed (including <80 km/h / 50 mph on some tricycle-gear light aircraft).
- **WHY IT BREAKS:** Insufficient steering damping allows the initial disturbance to excite a 4–10 Hz steerable-wheel oscillation resonance that amplifies and couples into growing vehicle yaw oscillation, culminating in loss of control.
- **PROOF:** Empirical 4–10 Hz speed-wobble (tank-slapper / death wobble) instability across motorcycles, bicycles, skateboards, and tricycle-gear light aircraft landing gear. ([source](https://en.wikipedia.org/wiki/Speed_wobble))

### `AUTO-057` — suspension_joint_service_remediation
- **DON'T:** Do not merely install or re-torque a front upper control arm ball joint nut onto existing components if the fastener is found loose or missing during inspection; replace the ball joint and knuckle assembly as necessary.
- **WHEN (Context/Regime):** During service inspection of 2024 Ford Ranger and 2024-2025 Ford Bronco front suspension assemblies where the upper ball joint nut is loose or missing.
- **WHY IT BREAKS:** Operating the front suspension with a loose or missing nut compromises the mating joint between the upper ball joint and the steering knuckle, so nut-only tightening cannot guarantee retention against control arm detachment.
- **PROOF:** NHTSA Recall 24V770000 (Ford Recall 24S64) dealer remedy mandating replacement of the ball joint and knuckle assembly as necessary whenever the ball joint fastener is found loose or missing. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V770000))

### `AUTO-058` — thermal_electrical_feedback
- **DON'T:** DO NOT permit temperature rise to outpace heat rejection in exothermic chemical systems or electrical circuits where heating increases current flow and power dissipation.
- **WHEN (Context/Regime):** Chemical or electrical systems where elevated temperature accelerates reaction rates or increases current flow and I²R/power dissipation beyond cooling capacity.
- **WHY IT BREAKS:** Each temperature increment drives greater exothermic energy release or electrical power dissipation, locking the system into uncontrolled positive feedback that escalates to destructive failure.
- **PROOF:** Universal positive-feedback thermal runaway mechanism governing chemical exothermic reactions and electrical current/power-dissipation failures. ([source](https://en.wikipedia.org/wiki/Thermal_runaway))

### `AUTO-059` — throttle_pedal_mechanics
- **DON'T:** DO NOT permit floor-mat geometry that can physically trap the accelerator pedal or pedal-assembly friction tolerances that cause the pedal to stick depressed.
- **WHEN (Context/Regime):** Passenger vehicles with removable driver-side floor mats or mechanical/electronic accelerator pedal assemblies under repeated actuation and wear.
- **WHY IT BREAKS:** Floor-mat interference physically pins the pedal down or internal pedal-assembly friction prevents spring return, holding throttle open and producing sudden unintended acceleration.
- **PROOF:** 2009–2011 Toyota Motor Corporation global vehicle recalls (~9 million vehicles affected by sudden unintended acceleration linked to floor-mat pedal entrapment and sticking accelerator pedals). ([source](https://en.wikipedia.org/wiki/2009%E2%80%932011_Toyota_vehicle_recalls))

### `AUTO-060` — tire_hydrodynamics
- **DON'T:** DO NOT expect steering or braking control inputs to alter vehicle trajectory once a continuous water layer separates tire treads from the road surface across all wheels.
- **WHEN (Context/Regime):** Wheeled vehicles traversing standing surface water where a hydrodynamic water film builds between the tire contact patch and pavement.
- **WHY IT BREAKS:** The water film breaks solid-to-solid tire-pavement friction; when all wheels lose contact simultaneously, lateral cornering and longitudinal braking forces collapse and the vehicle behaves as an uncontrolled sled.
- **PROOF:** Observed across wheeled road vehicles and aircraft during wet-runway/wet-road aquaplaning (hydroplaning) incidents, distinct from lower-severity wet-pavement lubrication traction loss. ([source](https://en.wikipedia.org/wiki/Aquaplaning))

### `AUTO-061` — tpms_fmvss138_compliance
- **DON'T:** Do not clear or fail to maintain Tire Pressure Monitoring System (TPMS) warning light illumination across drive cycles while low tire pressure persists.
- **WHEN (Context/Regime):** Across vehicle power-off and restart drive cycles in TPMS-equipped vehicles regulated under FMVSS 138 (e.g., 2024 Tesla Cybertruck, 2017-2025 Model 3, 2020-2025 Model Y).
- **WHY IT BREAKS:** Failing to persist the TPMS low-pressure warning indicator between drive cycles causes the telltale to go dark on subsequent drives despite underinflated tires, violating FMVSS 138 and increasing crash risk from improperly inflated tires.
- **PROOF:** NHTSA Recall 24V935000 (Tesla recall SB-24-00-018) recalled 2024 Cybertruck, 2017-2025 Model 3, and 2020-2025 Model Y vehicles whose TPMS warning light might not remain illuminated between drive cycles, failing FMVSS 138 and requiring an OTA software update. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V935000))

### `AUTO-062` — transmission_mechatronics_sealing
- **DON'T:** DO NOT deploy an integrated automatic transmission control unit (TCU) whose cover weld seam is compromised against automatic transmission fluid ingress.
- **WHEN (Context/Regime):** Pressurized automatic transmission oil operation surrounding the integrated mechatronics TCU cover seam (2023 BMW platforms and Toyota GR Supra).
- **WHY IT BREAKS:** Defects in the TCU cover weld seam allow automatic transmission fluid to leak into the control unit electronics, leading to transmission gear seizure and a sudden loss of drive power.
- **PROOF:** NHTSA Recall 23V821000: 2023 BMW (3/4/5/8 Series, X3/X4/X5/X6, Z4) and Toyota GR Supra integrated TCU cover weld seam leak. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V821000))

### `AUTO-063` — underbody_spare_retention
- **DON'T:** NEVER suspend an underbody spare tire carrier from a steel retention chain whose links have unverified or insufficient weld penetration.
- **WHEN (Context/Regime):** Underbody spare tire carrier assemblies using welded steel chains to hold spare wheel mass against road shock.
- **WHY IT BREAKS:** Insufficiently welded chain links fracture under sustained tire weight and dynamic vibration, dropping the spare tire onto the roadway while driving.
- **PROOF:** NHTSA Recall 23V468000 (Toyota 23TB06/23TA06) on 2023 Toyota Tundra, Tundra Hybrid, and Sequoia Hybrid vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V468000))

### `AUTO-064` — vehicle_cornering_dynamics
- **DON'T:** NEVER abruptly close the throttle (lift off the accelerator) while cornering at high speed.
- **WHEN (Context/Regime):** High-speed cornering near tire grip limits when longitudinal deceleration shifts vertical load forward.
- **WHY IT BREAKS:** Closing the throttle triggers sudden deceleration and forward weight/load transfer off the rear axle; reduced vertical load drops rear tire lateral force capacity, tightening turn-in until the rear breaks traction and swings tailfirst off the road.
- **PROOF:** Well-established vehicle dynamics failure mode of lift-off / trailing-throttle oversteer causing tailfirst spinouts on fast turns. ([source](https://en.wikipedia.org/wiki/Lift-off_oversteer))

### `AUTO-065` — vehicle_electrical_safety
- **DON'T:** NEVER design an ignition switch assembly that can slip out of the run position while the vehicle is in motion and cut power to airbag deployment circuits.
- **WHEN (Context/Regime):** Vehicles in motion where mechanical vibration, key-ring torque, or switch detent weakness rotates the ignition switch out of the run state.
- **WHY IT BREAKS:** Turning off the ignition switch shuts down the engine mid-drive and simultaneously de-energizes or disables the airbag deployment system, leaving occupants unshielded during the resulting crash.
- **PROOF:** 2014 General Motors ignition switch recalls (~800,000 small cars initially, expanding to ~30 million vehicles worldwide and compensation for 124 deaths). ([source](https://en.wikipedia.org/wiki/General_Motors_ignition_switch_recalls))

### `AUTO-066` — wiper_system_service_remediation
- **DON'T:** Never remediate a loosened windshield wiper arm nut by merely re-torquing the nut without inspecting and replacing damaged mating wiper components.
- **WHEN (Context/Regime):** Servicing 2022-2023 Lucid Air vehicles after wiper arm nuts have loosened in operation.
- **WHY IT BREAKS:** Relative motion after nut loosening can damage mating wiper arm/drive parts; re-tightening a nut over damaged interfaces fails to restore reliable clamp load and allows repeat wiper failure.
- **PROOF:** NHTSA Recall 23V521000 (Lucid recall SR-23-02-0): Remedy explicitly instructs Lucid Service Centers to inspect, tighten the wiper arm nuts, and replace damaged parts as necessary. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V521000))

## Tier A — Repeated Empirical Failure Modes & Postmortems (2)

### `AUTO-067` — combustion_diagnostics
- **DON'T:** NEVER conflate engine knocking (detonation) with pre-ignition during combustion diagnostics, while still guarding against pre-ignition triggering detonation.
- **WHEN (Context/Regime):** Troubleshooting abnormal combustion in spark-ignition internal combustion engines.
- **WHY IT BREAKS:** Pre-ignition (ignition before the spark event) and knocking (uncontrolled end-gas explosion outside the flame front) are distinct phenomena; misidentifying one misses the root cause, though early pre-ignition can escalate cylinder heat/pressure and trigger subsequent knocking.
- **PROOF:** Combustion physics separation established in spark-ignition engine diagnostics (Lodge Brothers 1914; Harry Ricardo 1916–1919 aircraft engine investigations). ([source](https://en.wikipedia.org/wiki/Engine_knocking))

### `AUTO-068` — fuel_delivery_thermodynamics
- **DON'T:** DO NOT expose liquid gasoline delivery lines or pumps to excessive engine heat or high-altitude low-boiling-point conditions without vapor-pressure margin.
- **WHEN (Context/Regime):** Gasoline fuel delivery systems operating under elevated under-hood/ambient heat or reduced atmospheric pressure at high altitude.
- **WHY IT BREAKS:** Reduced boiling margin vaporizes liquid fuel before it reaches metering components, breaking hydraulic pump feed pressure and starving the engine of fuel.
- **PROOF:** Vapor lock fuel-starvation stalls in carburetor and fuel-injected gasoline engines operating under high engine heat, hot climate, or high altitude. ([source](https://en.wikipedia.org/wiki/Vapor_lock))
