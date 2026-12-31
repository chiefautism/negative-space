# Building Physics, Acoustics & HVAC (`152` constraints)

> Thermal bridging, dew-point condensation, Legionella, room modes & fire codes  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (65)

### `ARCH-075` — hvac_commissioning_charging (`PRIMARY`)
- **DON'T:** NEVER add or adjust refrigerant charge on an HVAC system before verifying ductwork and confirming proper airflow.
- **WHEN:** Commissioning a new split system or charging an air handler before blower speed and duct airflow have been verified.
- **WHY:** Insufficient airflow depresses suction pressure much like an undercharge, causing technicians to overcharge the system while masking duct or blower faults.
- **PROOF:** HVAC School ('Airflow Before Charging', part 1 & 3): Speaker warns that low airflow is one of several causes of low suction pressure, so technicians must validate blower airflow and ductwork before adding gas rather than charging blindly off suction readings. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-077` — hvac_24v_blower_wiring (`PRIMARY`)
- **DON'T:** DO NOT wire a 24V thermostat to a variable-speed air handler without verifying the Y and DH dehumidification terminal connections.
- **WHEN:** Installing a non-communicating 24V thermostat such as an Ecobee or Nest on a variable-speed air handler equipped with a DH terminal.
- **WHY:** Landing the Y wire on the wrong terminal or misconfiguring the DH input locks the system in dehumidification mode, cutting blower airflow to half speed continuously.
- **PROOF:** HVAC School ('Airflow Before Charging', part 1): Speaker highlights a common field mistake on 24V variable-speed air handlers wired to Nest or Ecobee thermostats where landing the Y wire on the wrong terminal or miswiring DH locks the blower at half speed. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-078` — hvac_static_pressure_testing (`PRIMARY`)
- **DON'T:** NEVER accept a low static pressure reading as proof of healthy ductwork without first confirming the blower is delivering target airflow.
- **WHEN:** Measuring total external static pressure on an air handler or furnace whose blower tap, airflow setting, or thermostat wiring has not been verified.
- **WHY:** Static pressure scales with airflow volume, so a blower stuck at half speed or wrong tonnage tap yields deceptively low static readings even on severely restricted ducts.
- **PROOF:** HVAC School ('Airflow Before Charging', part 2): Speaker explains that if a system is producing only half its intended airflow, static pressure will look great or low, making static readings meaningless unless target airflow is confirmed first. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-079` — hvac_communicating_controls (`PRIMARY`)
- **DON'T:** DO NOT treat the 'total external static' readout on a Carrier or Bryant Evolution controller as true external static pressure.
- **WHEN:** Diagnosing airflow restrictions or reviewing duct static on a communicating Carrier or Bryant Evolution system via the wall controller.
- **WHY:** The Evolution control measures static pressure at the blower rather than across return and supply external to the cabinet, so dirty evaporator coils inflate the reading as total static.
- **PROOF:** HVAC School ('Airflow Before Charging', part 2): Speaker notes that although a Bryant/Carrier Evolution wall display labels its readout 'total external static', it actually measures static pressure at the blower, which includes internal evaporator coil restriction. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-081` — hvac_blower_commissioning (`PRIMARY`)
- **DON'T:** NEVER leave an upsized furnace or fan coil at its factory default blower speed when pairing it with a smaller-tonnage condenser.
- **WHEN:** Pairing a higher-tonnage furnace or air handler (such as a 5-ton cabinet) with a smaller outdoor condenser (such as 4 tons) in a cooling-dominated market.
- **WHY:** Out-of-the-box blower settings push excessive CFM per ton across the coil, raising saturated suction temperature and preventing the system from dehumidifying the space.
- **PROOF:** HVAC School ('Airflow Before Charging', part 3 & 4): Technician and speaker note that putting a 4-ton condenser on a 5-ton furnace or oversized fan coil leaves airflow way too high out of the box unless manually reconfigured, ruining dehumidification in humid climates. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-082` — hvac_latent_airflow_attic (`PRIMARY`)
- **DON'T:** DO NOT run 325 to 350 CFM per ton airflow on a vented-attic air handler without checking whether the cabinet, ducts, and vents will sweat.
- **WHEN:** Lowering cooling airflow to 325-350 CFM per ton for better indoor humidity control when the air handler is located inside a hot vented attic.
- **WHY:** Dropping airflow lowers coil and supply temperatures, which drives unconditioned-attic air handler cabinets, ductwork, and registers below ambient dew point and causes heavy sweating.
- **PROOF:** HVAC School ('Airflow Before Charging', part 4): Speaker shares past field mistakes where dropping airflow to 325-350 CFM/ton improved indoor humidity but made vented-attic air handlers, ducts, and vents 'sweat like a pig', sometimes requiring higher airflow plus supplemental dehumidification. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-084` — hvac_compressor_short_diagnosis (`PRIMARY`)
- **DON'T:** NEVER condemn a compressor for a tripped breaker or blown fuse without disconnecting the compressor leads and powering up the rest of the unit.
- **WHEN:** Diagnosing an HVAC system with a tripped breaker or blown fuse where symptoms appear to indicate a shorted compressor.
- **WHY:** Shorted crankcase heaters, rubbed wiring, failed breakers, or bad contacts trip breakers identically to a grounded compressor, causing false compressor condemnations and repeat trips.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 3 & 4): Speaker mandates isolating the compressor leads as the non-negotiable final diagnostic step on every suspected shorted compressor after noting shorted crankcase heaters, rubbed wires, and bad contacts also trip breakers. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-085` — hvac_electrical_safety (`PRIMARY`)
- **DON'T:** DO NOT tape disconnected compressor leads together into a single bundle when running an electrical isolation test.
- **WHEN:** Isolating compressor power wires from a suspected shorted compressor before resetting the breaker to test the condenser fan and controls.
- **WHY:** Taping bare compressor leads together creates a direct short across phases or to neutral as soon as the contactor pulls in, re-tripping the breaker and faking a bad unit.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 3): Speaker explicitly warns technicians disconnecting compressor leads to tape each lead up independently and 'not to each other' before resetting the breaker. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-087` — hvac_compressor_terminal_inspection (`PRIMARY`)
- **DON'T:** NEVER condemn a compressor as internally shorted without pulling the terminal cover to inspect the pins and testing insertion-rod crankcase heaters.
- **WHEN:** Troubleshooting an apparent compressor short-to-ground, particularly on older Trane compressors equipped with calrod insertion crankcase heaters.
- **WHY:** Fractured insertion-rod heaters inside the bottom compressor well or arced terminal plugs short directly to ground, mimicking a ruined compressor winding when the compressor itself is intact.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 4): Speaker recounts technicians condemning compressors without removing the top terminal cap to spot terminal shorts or checking older Trane calrod insertion crankcase heaters that fracture inside the bottom well and short to ground. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-088` — hvac_megohm_ground_testing (`PRIMARY`)
- **DON'T:** DO NOT test compressor-to-ground resistance on painted shell surfaces or with leads still landed; probe isolated terminals to scratched clean copper.
- **WHEN:** Using an ohmmeter or megohmmeter to check whether a compressor motor winding has shorted to ground.
- **WHY:** Shell paint insulates the meter probe and hides real ground faults, while attached wires introduce parallel paths like shorted crankcase heaters that falsely condemn the compressor.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 4): Speaker demonstrates checking ground shorts from an isolated terminal to a solidly scratched clean spot on the copper discharge line rather than painted metal or connected wiring. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-089` — hvac_compressor_winding_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT rely on terminal-to-terminal ohm readings or the S-R equals C-S plus C-R equation to rule out an internal compressor winding short.
- **WHEN:** Testing a spring-suspended compressor that trips breakers on startup even though all terminals measure open to ground.
- **WHY:** Melted internal windings in a suspended compressor can short to one another without touching the shell, and healthy windings already read very low ohms between terminals, masking winding-to-winding shorts.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 4): Speaker warns that spring-suspended compressors can melt windings together without touching the shell, and standard low terminal-to-terminal ohm checks or S-R=C-S+C-R math fail to catch these shorts reliably. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-095` — compressor_ground_fault_testing (`PRIMARY`)
- **DON'T:** DO NOT clear a compressor of a ground fault solely because an unpowered standard ohmmeter reads open to ground on its terminals.
- **WHEN:** When testing a compressor that tripped a high-voltage breaker but shows no continuity to ground on a standard low-voltage multimeter.
- **WHY:** Inside a compressor, carbon debris and a motor sitting on suspension springs with internal clearance can come to rest a quarter-inch clear of the shell after a short; a low-voltage ohmmeter reads open until the compressor shifts a quarter-inch on startup or receives line voltage and arcs to ground again.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 2 & 3)", explaining why early ohmmeter checks failed to show real compressor shorts that later arced under high voltage or moved a quarter-inch. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-096` — scroll_compressor_megohmmeter_testing (`PRIMARY`)
- **DON'T:** DO NOT condemn an oil-and-refrigerant-immersed scroll compressor using a pass/fail indicator megohmmeter (like the Supco light-up tester) that only outputs "BAD".
- **WHEN:** When performing high-voltage insulation resistance testing on hermetic scroll compressors, especially when the compressor is cold.
- **WHY:** Go/no-go light megohmmeters are built for open-winding motors, not hermetic motors submerged in oil and refrigerant whose windings sit close to the shell coated only in thin lacquer; applying 250V+ across cold oil/refrigerant and imperfect lacquer conducts enough leakage current to light "BAD" on healthy scroll compressors.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 3)", describing how the Supco ("Subco") light-up megohmmeter falsely flagged healthy cold scroll compressors as "BAD" and spiked system sales until he confiscated the tool from his technicians. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-097` — compressor_insulation_resistance_testing (`PRIMARY`)
- **DON'T:** DO NOT condemn a compressor motor winding whose numeric megohmmeter readout is around half a megaohm or higher, instead of reserving condemnation for genuinely low readings like 30 ohms.
- **WHEN:** When evaluating compressor winding insulation resistance to ground using a numeric-readout megohmmeter (such as a Fluke 700-series or numeric tester).
- **WHY:** Thin winding lacquer immersed in refrigerant and oil is not an absolute insulator under 250V+ test voltage, so healthy compressors still show finite leakage resistance; treating acceptable half-megaohm readings the same as dead shorts like 30 ohms causes unnecessary compressor and system replacements.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 3 & 4)", contrasting a failed 30-ohm numeric megohmmeter reading against half a megaohm, which remains in the acceptable range. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-098` — low_voltage_time_delay_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT assume a faulty control board, thermostat, or R/G/O short when a system completes its full time delay, hits a cooling call, and immediately restarts the time delay.
- **WHEN:** When troubleshooting a 24V cooling circuit that counts through its entire time delay and drops back to zero delay the instant cooling engages.
- **WHY:** A short on R prevents the time delay from ever starting, O is energized immediately in cool mode, and G is ruled out when the blower runs in fan-on; resetting specifically at the end of time delay indicates a 24V voltage drop caused by a dead short on the Y cooling circuit.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 4)", breaking down a technician's call where a unit kept restarting time delay on cooling call due to a Y-circuit short causing a low-voltage drop. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-101` — exterior_tankless_freeze_protection (`PRIMARY`)
- **DON'T:** NEVER mount tankless water heaters on the exterior wall of a building without dedicated backup power (such as a natural-gas standby generator) or interior freeze-protected placement.
- **WHEN:** During residential construction or mechanical retrofits in mild climates that still face rare multi-day grid outages and sub-freezing weather.
- **WHY:** Exterior tankless units rely on electricity for internal freeze protection; when grid power fails for days below freezing (as in Austin's 85-hour freeze), the heat exchanger freezes solid and ruptures on thaw, leaving occupants without hot water for 2 to 3 weeks amid supply shortages.
- **PROOF:** Home Performance interview with Austin builder Matt Risinger ("Disasters and Resilience with Matt Risinger"), reporting multiple blown exterior tankless water heaters in his builds during the 2021 Texas freeze while his own exterior unit survived via a natural-gas standby generator. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-103` — freeze_thaw_plumbing_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT assume exterior mechanicals or exposed water lines survived a multi-day hard freeze undamaged just because no leaks appear while temperatures remain below 32°F.
- **WHEN:** During post-outage inspection and recovery immediately following an extended sub-freezing weather event before ambient temperatures rise above freezing.
- **WHY:** Frozen water inside split pipes and cracked tankless heat exchangers acts as a temporary plug while ambient temperatures stay below freezing; once the thaw cycle begins and ice melts, pressurized water bursts through the fractured components and floods the structure.
- **PROOF:** Home Performance ("Disasters and Resilience with Matt Risinger"), where Matt Risinger and the host highlight that blown exterior tankless water heaters and pipe failures manifested during the thaw cycle after the 2021 Austin freeze subsided. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-104` — envelope_membrane_chemical_compatibility (`PRIMARY`)
- **DON'T:** NEVER abut or overlap chemically incompatible waterproofing membranes—such as asphaltic-based below-grade basement waterproofing meeting a water-based above-grade wall barrier—at foundation transitions.
- **WHEN:** When detailing and installing waterproofing and air/water barriers where below-grade foundation walls meet above-grade wall assemblies.
- **WHY:** Incompatible chemical bases react, soften, delaminate, or fail to bond at the seam between below-grade and above-grade trades, creating a permanent breach at the highest-moisture transition on the building and leading to long-term hidden structural water intrusion.
- **PROOF:** Matt Risinger ("Build Science 201: Ep. 1 - Water Management: Protection"), citing repeated field failures where asphaltic below-grade basement waterproofing met water-based above-grade wall products across different trades. ([source](https://www.youtube.com/watch?v=qZHqm_OKVzE))

### `ARCH-106` — exterior_gypsum_sheathing_detailing (`PRIMARY`)
- **DON'T:** NEVER leave even the smallest crack, fastener hole, or unsealed board joint un-detailed when using fire-rated gypsum board as exterior wall sheathing.
- **WHEN:** When installing exterior gypsum sheathing for fire ratings in commercial or high-density residential wall assemblies.
- **WHY:** Exterior gypsum restricts moisture passage and has low durability when wetted; water entering through a tiny unsealed crack or fastener penetration becomes trapped in or behind the sheathing assembly, causing rapid concealed moisture damage and structural failure.
- **PROOF:** Matt Risinger ("Build Science 201: Ep. 1 - Water Management: Protection"), describing exterior fire-rated gypsum sheathing as "inherently dangerous" because restricted drying turns the smallest un-detailed crack or hole into a major moisture failure. ([source](https://www.youtube.com/watch?v=qZHqm_OKVzE))

### `ARCH-108` — high_altitude_snow_envelope_design (`PRIMARY`)
- **DON'T:** NEVER specify fair-weather, gravity-drainage-only exterior wall-base and roof-edge materials for heavy-snow-belt climates subjected to months of standing snowpack.
- **WHEN:** When designing roof drainage, lower wall protection, and exterior material selections in alpine or heavy-snow regions (e.g., Steamboat Springs, Colorado).
- **WHY:** Unlike brief rainfall events, up to 4 feet of standing snow sitting against roof edges and wall bases for ~6 months exposes materials to continuous hydrostatic moisture, ice damming, and freeze-thaw cycling that rapidly degrade standard exterior assemblies.
- **PROOF:** Matt Risinger and architect Steve Basic ("Build Science 201: Ep. 1 - Water Management: Protection"), presenting a Steamboat Springs, Colorado home requiring material choices engineered for 4 feet of standing snow over ~6 months of the year. ([source](https://www.youtube.com/watch?v=qZHqm_OKVzE))

### `ARCH-112` — manometer_zero_calibration (`PRIMARY`)
- **DON'T:** DO NOT zero a single-port manometer before attaching its hose, or zero digital gauges with residual pressure trapped in ball-valve hoses.
- **WHEN:** When preparing a single-port Fieldpiece Job Link probe manometer or digital manifold gauges before taking static or line pressure readings.
- **WHY:** Zeroing before attaching the hose shifts the baseline once connected, and trapped pressure inside ball-valve hoses sets the zero reference above true atmospheric pressure (~14.7 psia), biasing every subsequent pressure reading.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") warns that zeroing single-port probes without the hose attached or zeroing digital gauges with residual pressure inside ball-valve hoses corrupts the atmospheric baseline. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-113` — manometer_scale_selection (`PRIMARY`)
- **DON'T:** DO NOT use PSI gauges for duct static or gas-valve pressure, and DO NOT use standard inches-of-water-column utility manometers for Pascal-range building tests.
- **WHEN:** When measuring duct static pressure, gas-valve pressure, or fine pressure differentials in blower-door, duct-leakage, or room-depressurization diagnostics.
- **WHY:** PSI is far too coarse for duct or gas pressures (which require inches of water column), while standard utility manometers lack the fine Pascal-range resolution needed to separate tiny leakage or room-balance differentials from barometric and wind noise (requiring a precision gauge like a TEC DG-8 or blower-door manometer).
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") contrasts inches-of-water-column service manometers (Fieldpiece, Testo, UEi) with Pascal-range precision manometers like the Energy Conservatory DG-8 needed for blower-door, duct-leakage, and room-balance tests. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-115` — room_return_airflow_balance (`PRIMARY`)
- **DON'T:** DO NOT supply conditioned air into an enclosed room without providing a return or passive transfer pathway to prevent room pressurization.
- **WHEN:** When designing, balancing, or troubleshooting residential rooms with closed doors that receive supply air from the central air handler.
- **WHY:** When the door closes without a return pathway, positive pressure builds up inside the room, creating back pressure against the supply register that reduces delivered airflow and forces conditioned air to leak out into unconditioned spaces.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") describes testing a house with Max using a precision manometer hose under a closed door to catch room pressurization that causes supply vent back pressure and exfiltration losses into unconditioned spaces. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-117` — static_probe_duct_orientation (`PRIMARY`)
- **DON'T:** DO NOT position a static pressure tip sideways perpendicular to the duct airstream; align the closed tip facing against (or with) the airflow.
- **WHEN:** When inserting a 90-degree static pressure probe into a supply or return duct or plenum to measure omnidirectional static pressure.
- **WHY:** A static pressure probe has a closed end and side ports intended to read omnidirectional balloon pressure; turning the probe sideways exposes the side sensing ports to directional velocity pressure, distorting the static pressure reading.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") demonstrates that spinning a static tip with or against airflow barely changes readings, whereas orienting it sideways introduces velocity pressure interference on the side ports. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-121` — cabinet_test_port_drilling (`PRIMARY`)
- **DON'T:** NEVER use a standard straight drill bit to bore a static pressure test port into a furnace or air-handler cabinet; use a stepped Unibit drill bit.
- **WHEN:** When drilling a post-blower static pressure test hole just below the evaporator coil on a residential furnace or air handler lacking a factory port.
- **WHY:** A conventional twist drill bit plunges uncontrollably deep once it breaks through the sheet metal, risking puncturing the heat exchanger or evaporator coil located immediately behind the cabinet wall.
- **PROOF:** Corbett Lunsford of Home Performance / Building Performance Workshop ("Static Pressure Testing and Mapping Demonstration") demonstrates drilling south of the coil with a stepped Unibit and explicitly warns against standard bits punching through into the heat exchanger. ([source](https://www.youtube.com/watch?v=45gX7Jb60JM))

### `ARCH-123` — fan_total_pressure_budget (`PRIMARY`)
- **DON'T:** DO NOT allow excessive static pressure in a duct system to consume the blower's total pressure capacity.
- **WHEN:** When evaluating fan performance and airflow delivery across a furnace or air handler connected to residential ductwork.
- **WHY:** A fan can produce only a finite amount of total pressure (static pressure plus velocity pressure); because static pressure acts "greedy" against fixed restrictions, letting static pressure eat all available total pressure leaves zero velocity pressure to push air through the building.
- **PROOF:** Corbett Lunsford of Home Performance ("Static Pressure Testing and Mapping Demonstration") explains that total pressure equals static plus velocity pressure and warns that when static pressure eats all available fan total pressure, no pressure remains to actually push air. ([source](https://www.youtube.com/watch?v=45gX7Jb60JM))

### `ARCH-127` — water_sewer_trench_separation (`PRIMARY`)
- **DON'T:** NEVER lay a potable water service line directly beside the sewer drain pipe at the bottom of the same trench; bench it at least 12 inches up and 12 inches over.
- **WHEN:** Running the main underground PEX or water service line alongside the building drain in a shared exterior trench.
- **WHY:** Placing the potable water pipe directly adjacent to the sewer line at the trench floor eliminates soil barrier protection against sewage cross-contamination if a joint leaks and exposes the water line to excavation damage during future sewer repairs.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' highlights proper trenching where the PEX water line is benched 12 in up and 12 in over rather than sitting down right next to the drain pipe. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-128` — dwv_shower_venting (`PRIMARY`)
- **DON'T:** DO NOT rough in an underground shower drain branch without connecting a dedicated vent before tying into the main drain line.
- **WHEN:** Roughing in a master bathroom slab with a shower drain, tub drain, and adjacent fixtures before concrete pour.
- **WHY:** An unvented shower branch cannot equalize air pressure when downstream fixtures discharge, allowing siphonage to pull the water seal out of the P-trap, venting sewer gas into the bathroom, and failing rough-in inspection.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' spots a master bath shower drain roughed off the line without a vent on it during his rough-in inspection walkthrough. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-130` — potable_water_lead_prohibition (`PRIMARY`)
- **DON'T:** NEVER use lead or poured lead-and-oakum joints on potable drinking water piping; restrict lead joints strictly to cast-iron sewer lines where permitted.
- **WHEN:** Selecting joining materials for water supply versus cast-iron drain, waste, and sewer piping.
- **WHY:** Lead was banned from drinking water systems by the EPA under the 1986 Safe Drinking Water Act because it leaches neurotoxic lead into potable water, creating severe health hazards and immediate legal and code violations.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' explains that the EPA removed lead from drinking water under the 1986 Safe Drinking Water Act, restricting legal lead-and-oakum use to sewer pipe. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-135` — molten_lead_pot_and_single_pour (`PRIMARY`)
- **DON'T:** DO NOT pour a horizontal cast-iron lead joint from a pot less than halfway full or with an undersized ladle that requires two separate pours.
- **WHEN:** Heating lead in a melting pot and ladling molten lead into a horizontal cast-iron hub.
- **WHY:** A pot less than halfway full prevents dipping the ladle beneath surface dross to draw clean lead, and a two-pour fill allows the first pour to solidify into a cold seam that cracks and leaks when struck with caulking irons.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' teaches keeping the lead pot halfway full to dip the ladle under top dross for clean lead and ordering bigger ladles because a joint should be filled in one pour. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-136` — horizontal_running_rope_seal (`PRIMARY`)
- **DON'T:** NEVER pour molten lead into a horizontal cast-iron joint without tapping the clipped running rope tight against the hub face all around and leaving a clean top pouring triangle.
- **WHEN:** Setting up an asbestos/joint runner (running rope) on a horizontal cast-iron pipe hub before ladling molten lead.
- **WHY:** Any gap between the running rope and the cast-iron face lets molten lead blow straight out of the bottom or sides onto the installer, while an obstructed top triangle starves flow around the underside of the hub.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' taps the running rope all around with an iron and checks the top pouring triangle, warning that any slack lets lead run out instead of flowing down around the hub. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-138` — closed_system_expansion_tank (`PRIMARY`)
- **DON'T:** NEVER replace a water heater on a closed water system without installing a thermal expansion tank.
- **WHEN:** Replacing a storage water heater on a closed residential plumbing system under modern plumbing codes.
- **WHY:** Without an expansion tank in a closed system, heated water expands with nowhere to bleed back into the supply main, causing dangerous pressure spikes ('a water rocket in your garage') and guaranteed plumbing inspection failure.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'The 2026 Plumbing Code Trap Is Here' states that on closed systems you cannot replace a heater without an expansion tank ($300–$400 parts/labor), otherwise it fails inspection and becomes a 'water rocket' in the garage. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-139` — water_heater_legionella_mixing_valve (`PRIMARY`)
- **DON'T:** NEVER run water heater storage at 140°F to kill Legionella without installing a thermostatic mixing valve to temper outlet delivery temperatures.
- **WHEN:** Setting water heater storage temperatures to 140°F for Legionella prevention under 2025–2026 plumbing code updates.
- **WHY:** While 140°F tank storage suppresses Legionella bacteria, unblended 140°F water delivered to faucets and showers scalds human skin—especially children's skin—in just seconds and fails tightening mixing-valve code mandates.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'The 2026 Plumbing Code Trap Is Here' explains that pushing 140°F storage to kill Legionella burns skin—especially a child's skin—in seconds, driving mandatory mixing-valve requirements. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-148` — dwv_slope_measurement_tools (`PRIMARY`)
- **DON'T:** NEVER judge horizontal drain line slope by "breaking the bubble" on a standard spirit level; use a calibrated grade level set to exact fall.
- **WHEN:** When hanging, bedding, or inspecting horizontal sanitary drain piping during top-out, underground, or crawlspace repairs.
- **WHY:** As demonstrated on a live pipe rig, a standard level bubble just past the gradient line ("breaking the bubble") can read as flat as 1/16 inch per foot, while at 1/4 inch per foot the bubble pegs at the end—making it impossible to tell proper grade from chronic under-slope or over-slope.
- **PROOF:** Roger Wakefield Plumbing Education ("How to properly DIY a drain line"): demonstrates live with a standard level and a grade level that "breaking the bubble" on a standard level still only produces 1/16" per foot of fall. ([source](https://www.youtube.com/watch?v=p7ZP2RVUm2Q))

### `ARCH-149` — dwv_drain_pipe_grading (`PRIMARY`)
- **DON'T:** DO NOT install horizontal sanitary drain lines at 1/16 inch per foot of fall; maintain the code-required 1/8 inch to 1/4 inch per foot window.
- **WHEN:** When setting slope on horizontal branch or building drains carrying toilet tissue and solid waste.
- **WHY:** At 1/16 inch per foot, live flow tests show water moves too slowly to scour solids; water flows around toilet paper and solids, stranding them inside clean pipe until accumulation builds into recurring soft stoppages.
- **PROOF:** Roger Wakefield Plumbing Education ("How to properly DIY a drain line"): live pipe-rig test comparing 1/16", 1/8", and 1/4" per foot fall shows 1/16" lacks carrying momentum, leaving solids behind as water bypasses them to form soft stoppages. ([source](https://www.youtube.com/watch?v=p7ZP2RVUm2Q))

### `ARCH-150` — dwv_drain_pipe_grading (`PRIMARY`)
- **DON'T:** NEVER slope horizontal sanitary drain piping at 1/2 inch per foot or steeper on the assumption that steeper fall drains cleaner.
- **WHEN:** When installing or re-hanging horizontal waste piping where extra vertical drop is available under a house or in a trench.
- **WHY:** At 1/2 inch per foot, water accelerates down the pipe and washes right past heavier solids that drag along the pipe invert, stranding solids mid-run without enough water behind them and causing chronic stoppages.
- **PROOF:** Roger Wakefield Plumbing Education ("How to properly DIY a drain line"): live rig test at 1/2" per foot shows water flying down the pipe and washing around dragging solids, leaving waste stranded mid-line to create stoppages. ([source](https://www.youtube.com/watch?v=p7ZP2RVUm2Q))

### `ARCH-001` — acoustics_fire_safety (`ENCYC`)
- **DON'T:** NEVER install non-fire-rated flammable acoustic foam on walls and ceilings surrounding performance stages or occupied rooms.
- **WHEN:** Nightclubs, concert venues, and enclosed stages where lighting, electrical gear, or pyrotechnics operate adjacent to acoustic wall and ceiling treatments.
- **WHY:** Flammable acoustic foam forms a continuous, high-surface-area fuel layer across walls and ceilings; once ignited, flames race across overhead surfaces and engulf the entire building within minutes (six minutes at The Station), outpacing occupant evacuation.
- **PROOF:** 2003 The Station nightclub fire in West Warwick, Rhode Island (100 killed, 230 injured; flammable acoustic foam ignited and engulfed the entire building within six minutes). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `ARCH-002` — acoustics_signal_processing (`ENCYC`)
- **DON'T:** DO NOT sum a direct audio signal with a delayed copy of itself (feedforward or feedback) in any acoustic or signal path requiring flat frequency response.
- **WHEN:** Discrete-time or continuous-time audio processing, microphone mixing, or reflective acoustic paths where a signal is added to a time-delayed replica of itself.
- **WHY:** The time delay creates frequency-dependent phase offsets that alternate between in-phase summation and 180-degree cancellation, carving a periodic series of deep destructive notches between constructive peaks (comb filtering) across the frequency response.
- **PROOF:** Feedforward and feedback comb filtering interference in discrete-time and continuous-time signal processing. ([source](https://en.wikipedia.org/wiki/Comb_filter))

### `ARCH-003` — acoustics_sound_reinforcement (`ENCYC`)
- **DON'T:** NEVER place an unattenuated live microphone inside the acoustic emission path of an amplified PA loudspeaker without directional cardioid rejection, equalization, or feedback suppression.
- **WHEN:** Live PA or sound reinforcement systems for speech or vocals where an open acoustic path couples loudspeaker output back to a microphone input at unity or greater loop gain.
- **WHY:** Loudspeaker output re-enters the microphone, is re-amplified, and returns to the loudspeaker in a positive feedback loop (the Larsen effect), locking into a self-sustaining howl at room and transducer resonance frequencies that degrades intelligibility and can damage speakers, amplifiers, or hearing.
- **PROOF:** Larsen effect / PA howlround acoustic feedback instability documented by Søren Absalon Larsen in sound reinforcement systems. ([source](https://en.wikipedia.org/wiki/Audio_feedback))

### `ARCH-004` — architectural_acoustics (`ENCYC`)
- **DON'T:** DO NOT apply statistical diffuse-field acoustic models below a room's Schroeder transition frequency.
- **WHEN:** Low and low-mid frequencies below the Schroeder frequency (typically low hundreds of hertz, governed by reverberation time T and room volume V), especially 20 Hz to 200 Hz
- **WHY:** Below the Schroeder frequency, discrete room modes do not overlap densely enough for statistical averaging; isolated standing resonances dominate, creating sharp frequency-response errors that invalidate diffuse-field assumptions.
- **PROOF:** Schroeder frequency modal-vs-statistical boundary in enclosed room acoustics (20–200 Hz fundamental resonances) ([source](https://en.wikipedia.org/wiki/Room_modes))

### `ARCH-005` — architectural_acoustics (`ENCYC`)
- **DON'T:** NEVER place acoustic transducers or listeners inside a resonant cavity without accounting for fixed standing-wave nodes and antinodes.
- **WHEN:** Opposite-traveling equal-amplitude waves reflecting back and forth inside a resonator at its resonant frequency
- **WHY:** Counter-propagating waves interfere into a spatially stationary amplitude profile with zero average net energy propagation, locking permanent pressure nulls (nodes) and extreme maxima (antinodes) at fixed room coordinates.
- **PROOF:** Faraday (1831) and Melde (~1860) standing-wave resonance interference mechanics in bounded resonators ([source](https://en.wikipedia.org/wiki/Standing_wave))

### `ARCH-006` — building_aerodynamics_fire (`ENCYC`)
- **DON'T:** NEVER leave vertical shafts, flue paths, or building-envelope openings unsealed in tall structures exposed to indoor-outdoor temperature or moisture differentials.
- **WHEN:** Multi-story buildings with unsealed vertical openings under significant indoor-to-outdoor temperature and moisture density differences
- **WHY:** Air buoyancy force scales with both structure height and indoor-outdoor thermal difference, driving continuous unwanted air infiltration in normal operation and converting vertical shafts into accelerated chimneys during a fire.
- **PROOF:** Building physics stack effect (chimney effect) buoyancy-driven air infiltration and vertical fire-spread hazard ([source](https://en.wikipedia.org/wiki/Stack_effect))

### `ARCH-007` — building_envelope (`ENCYC`)
- **DON'T:** NEVER span high-thermal-conductivity structural members continuously from unconditioned exterior space into conditioned interior space without a continuous thermal break.
- **WHEN:** Building envelope assemblies penetrated by structural elements bridging conditioned and unconditioned zones, especially in cold climates
- **WHY:** The conductive member forms a path of least resistance for heat flow, depressing effective envelope thermal resistance, inflating heating/cooling loads, causing occupant thermal discomfort, and chilling interior surfaces enough to condense moisture inside the envelope.
- **PROOF:** Building envelope thermal-bridge energy-loss and interstitial moisture-condensation failure mechanism ([source](https://en.wikipedia.org/wiki/Thermal_bridge))

### `ARCH-008` — fire_life_safety_egress (`ENCYC`)
- **DON'T:** NEVER lock emergency exit doors from the inside to prevent unauthorized entry in an occupied public assembly building.
- **WHEN:** Nightclubs, theaters, or public assembly venues operating with occupants inside, especially during peak attendance.
- **WHY:** When fire and smoke spread rapidly, fleeing crowds cannot open inside-locked exits, trapping occupants against closed doors until they succumb to smoke inhalation and burns.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; triggered legislation mandating emergency exits remain unlocked from the inside). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-009` — fire_life_safety_egress (`ENCYC`)
- **DON'T:** NEVER use a revolving door as the sole means of egress for a public assembly establishment.
- **WHEN:** Public assembly buildings where dense crowds must evacuate simultaneously under rapid fire or smoke spread.
- **WHY:** Simultaneous crowd surge against revolving door wings stalls rotation and bottlenecks egress flow, preventing rapid escape while fire and toxic smoke fill the compartment.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; prompted laws prohibiting revolving doors from serving as the only exit). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-010` — fire_life_safety_egress (`ENCYC`)
- **DON'T:** DO NOT permit occupant load in a public assembly venue to exceed rated legal capacity (such as >2x rated capacity).
- **WHEN:** High-demand events (e.g., holiday weekends) in nightclubs and enclosed assembly spaces with fixed exit capacity.
- **WHY:** Overcrowding multiplies occupant density against fixed exit width, exhausting evacuation time budgets as rapid fire and smoke spread overwhelm congested corridors and doors.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; club was filled to more than twice its legal capacity on Thanksgiving weekend 1942). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-011` — fire_life_safety_materials (`ENCYC`)
- **DON'T:** NEVER install flammable decorative props or finishes (such as combustible palm-tree decor) inside public assembly venues.
- **WHEN:** Nightclubs and crowded assembly interiors containing potential ignition sources and high occupant density.
- **WHY:** Combustible decorative materials provide continuous exposed fuel around and above occupants, allowing flames and dense smoke to propagate across all rooms faster than crowds can evacuate.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; elaborate flammable palm tree decor fueled rapid fire spread, leading to bans on flammable decorations in public establishments). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-012` — fire_life_safety_venues (`ENCYC`)
- **DON'T:** NEVER discharge stage pyrotechnics inside an enclosed venue containing combustible wall or ceiling finishes.
- **WHEN:** Indoor live music concerts in nightclubs or small stages lacking non-combustible clearance around pyrotechnic discharge paths.
- **WHY:** Pyrotechnic sparks and flame jets directly ignite surrounding combustible acoustic foam or finishes on stage walls and ceilings, triggering full-building engulfment within minutes, mass casualties, and criminal manslaughter liability.
- **PROOF:** 2003 The Station nightclub fire during Great White's concert in West Warwick, Rhode Island (100 dead, 230 injured; tour manager Daniel Biechele pleaded guilty to 100 counts of involuntary manslaughter). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `ARCH-013` — geotechnical_building_physics (`ENCYC`)
- **DON'T:** DO NOT place shallow building foundations or pavements directly on frost-susceptible soil with an active groundwater capillary path into the freezing zone.
- **WHEN:** Freezing conditions where the freezing front penetrates into soil porous enough for capillary action yet fine enough to maintain capillary continuity.
- **WHY:** Capillary suction continuously feeds water upward to the freezing front, growing horizontal ice lenses whose expansion force lifts overlying soil by 0.30 m (1 ft) or more; differential uplift across the footprint cracks pavements (contributing to potholes) and damages building foundations.
- **PROOF:** Differential frost heaving foundation damage and springtime roadway pothole cracking in frost-susceptible soils. ([source](https://en.wikipedia.org/wiki/Frost_heaving))

### `ARCH-014` — geotechnical_structural (`ENCYC`)
- **DON'T:** DO NOT found structures on poorly compacted or moisture-variable soil, nor apply undue additional loads after initial construction without foundation reassessment.
- **WHEN:** Building foundations over poorly compacted soils or soils subject to drying/shrinking and wetting/softening, or existing structures receiving post-construction load additions.
- **WHY:** Unequal soil compression, moisture-driven volume changes, or late uneven loading cause differential (non-uniform) foundation settlement across the footprint, distorting and disrupting structural frames and building fabric.
- **PROOF:** Differential structural settlement failures caused by unequal foundation compression, soil moisture changes, and post-construction overloading. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-015` — hvac_fire_safety (`ENCYC`)
- **DON'T:** NEVER charge a building air conditioning system with a flammable refrigerant gas such as methyl chloride.
- **WHEN:** HVAC and air conditioning installations in occupied buildings, even during supply shortages of nonflammable refrigerants such as Freon.
- **WHY:** If heat or system failure breaches the cooling circuit, pressurized flammable refrigerant vents into the occupied volume and acts as an explosive fire accelerant, driving rapid flame spread across all connected areas.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; fire was accelerated by methyl chloride venting from the air conditioning unit installed during a wartime Freon shortage). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-016` — hvac_microbiology (`ENCYC`)
- **DON'T:** NEVER operate large HVAC cooling towers, hot water tanks, or hot tubs without rigorous water-system maintenance and disinfection against Legionella pneumophila.
- **WHEN:** Warm freshwater HVAC cooling towers, hot water tanks, or whirlpool/hot-tub reservoirs, especially during summer and autumn peak operation
- **WHY:** Legionella proliferates in poorly maintained warm water systems and aerosolizes into respirable mist; inhalation or aspiration causes atypical pneumonia with ~10% fatality in healthy adults and up to 25% in vulnerable patients, with no vaccine available.
- **PROOF:** 1976 American Legion convention outbreak (Philadelphia) & 8,000–18,000 annual US Legionnaires' disease hospitalizations ([source](https://en.wikipedia.org/wiki/Legionnaires%27_disease))

### `ARCH-017` — hvac_refrigeration_geotechnical (`ENCYC`)
- **DON'T:** NEVER construct mechanically refrigerated cold-storage buildings or indoor ice rinks over frost-susceptible, water-bearing soil without isolating the freezing front from the subgrade.
- **WHEN:** Continuously refrigerated buildings (cold-storage facilities, ice rinks) operating below freezing regardless of ambient outdoor climate.
- **WHY:** Continuous mechanical refrigeration drives a sub-zero freezing front into underlying frost-susceptible soil, drawing groundwater upward via capillary action to grow ice lenses that heave slabs and structural elements by up to 0.30 m or more.
- **PROOF:** Sub-slab frost heaving observed in mechanically refrigerated cold-storage buildings and ice rinks. ([source](https://en.wikipedia.org/wiki/Frost_heaving))

### `ARCH-018` — indoor_air_quality (`ENCYC`)
- **DON'T:** NEVER burn biomass fuels (wood, charcoal, dung, or crop residue) indoors without dedicated exhaust ventilation.
- **WHEN:** Indoor cooking or heating via solid biomass combustion in unventilated or poorly ventilated enclosures
- **WHY:** Lack of exhaust ventilation traps combustion particulates, carbon monoxide, and toxic smoke indoors at high concentrations, driving severe acute and chronic respiratory health hazards.
- **PROOF:** World Health Organization (WHO) household air pollution findings affecting ~3 billion people in developing countries ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-019` — moisture_masonry_durability (`ENCYC`)
- **DON'T:** DO NOT allow water ingress or external salt-bearing solutions to migrate through unsealed porous masonry (such as brick) toward an evaporative surface.
- **WHEN:** Porous construction materials containing internal soluble salts (primary efflorescence) or exposed to external dissolved salts (secondary efflorescence) paired with moisture transport and surface evaporation.
- **WHY:** Water dissolves internal or external salts, carries them in solution to the surface, and evaporates, precipitating salt crystals that clog masonry pores; trapped water behind the clogged surface builds internal pressure that fractures and spalls the brick face.
- **PROOF:** Efflorescence-driven pore clogging and brick spalling in porous masonry structures. ([source](https://en.wikipedia.org/wiki/Efflorescence))

### `ARCH-020` — moisture_thermodynamics (`ENCYC`)
- **DON'T:** NEVER allow an interior or building-envelope surface in contact with moist air to cool at or below the air's dew point temperature (or frost point below 0 °C).
- **WHEN:** Air at constant absolute humidity and pressure cools until relative humidity reaches 100% upon contacting a colder surface
- **WHY:** Cooling moist air below its dew point reduces its water-vapor capacity until excess vapor precipitates directly onto the cold surface as liquid water (dew), or deposits directly as ice (frost point) below freezing, saturating envelope materials.
- **PROOF:** Thermodynamic dew point / frost point phase-change condensation law at 100% relative humidity ([source](https://en.wikipedia.org/wiki/Dew_point))

### `ARCH-021` — moisture_thermodynamics (`ENCYC`)
- **DON'T:** DO NOT rely on a fixed surface temperature threshold as permanently condensation-safe when indoor moisture generation varies.
- **WHEN:** Indoor absolute humidity increases while envelope surface temperatures and ambient pressure remain unchanged
- **WHY:** Raising absolute humidity elevates the dew point temperature itself, shifting the 100% relative-humidity condensation threshold upward so previously dry surfaces cross below the new dew point and precipitate liquid water.
- **PROOF:** Thermodynamic dependence of dew point temperature on absolute humidity and pressure ([source](https://en.wikipedia.org/wiki/Dew_point))

### `ARCH-022` — solar_facade_optics (`ENCYC`)
- **DON'T:** NEVER design a concave, sun-facing skyscraper curtain wall clad in reflective glass overlooking occupied outdoor decks or plazas.
- **WHEN:** Concave curved high-rise facade geometry surfaced with reflective glazing exposed to direct sunlight above occupied exterior spaces
- **WHY:** The concave reflective curtain wall acts as a giant parabolic mirror, concentrating reflected solar radiation onto a focal zone on the pool deck below and creating dangerously extreme temperatures.
- **PROOF:** 2008 Vdara Hotel & Spa (57-story tower, CityCenter, Las Vegas Strip, designed by Rafael Viñoly) solar parabolic reflector defect at its pool deck ([source](https://en.wikipedia.org/wiki/Vdara))

### `ARCH-023` — structural_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT design long-span suspension decks whose self-exciting torsional aeroelastic flutter threshold falls below moderate sustained wind speeds (~35 mph / 56 km/h).
- **WHEN:** Long-span flexible suspension bridges exposed to constant sustained winds above ~35 mph (56 km/h), well below extreme storm loads (collapse occurred at 40 mph / 64 km/h).
- **WHY:** Above the critical wind speed, steady airflow drives self-exciting, unbounded torsional aeroelastic flutter (not simple bounded forced mechanical resonance), continuously feeding energy into alternating twisting oscillations until amplitude increases uncontrollably and tears the deck apart.
- **PROOF:** Collapse of the 1940 Tacoma Narrows Bridge ('Galloping Gertie') on November 7, 1940 in 40 mph (64 km/h) winds, four months after opening. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `ARCH-024` — structural_aerodynamics (`ENCYC`)
- **DON'T:** DO NOT rely solely on supplemental mechanical damping measures to stabilize a suspension deck already exhibiting wind-induced oscillation without eliminating its aeroelastic flutter instability.
- **WHEN:** Slender bridge decks exhibiting persistent wind-induced vertical motion from construction onward once sustained winds exceed the torsional flutter threshold (~35 mph / 56 km/h).
- **WHY:** Added damping measures cannot bound a self-exciting aeroelastic flutter loop above the critical wind speed, allowing alternating twisting oscillations to amplify until structural failure.
- **PROOF:** 1940 Tacoma Narrows Bridge, which oscillated vertically from construction onward ('Galloping Gertie') and collapsed on November 7, 1940 despite several installed damping measures. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `ARCH-025` — structural_facade_engineering (`ENCYC`)
- **DON'T:** NEVER deploy high-rise curtain-wall glass panels without validating glass-to-frame retention under facade deflection and wind loading.
- **WHEN:** Tall skyscrapers (e.g., 60 stories / 790 ft / 240 m) clad in large, heavy (500-lb / 230 kg) curtain-wall glazing units
- **WHY:** A glazing assembly design flaw lets structural/wind loads unseat panes from their frames, dropping 500-pound glass sheets up to the full height of the tower onto pedestrian zones below.
- **PROOF:** 1970s John Hancock Tower (200 Clarendon Street, Boston, 1976) 500-lb (230 kg) blue window pane detachment failures ([source](https://en.wikipedia.org/wiki/John_Hancock_Tower))

### `ARCH-026` — structural_facade_engineering (`ENCYC`)
- **DON'T:** NEVER omit full-envelope wind-load overturning stability analysis for slender skyscrapers.
- **WHEN:** High-aspect-ratio skyscrapers (60 stories, 790 ft / 240 m) exposed to critical directional wind-load regimes
- **WHY:** Aerodynamic wind pressure integrated across a tall, broad facade generates global overturning moments that can exceed the structure's stabilizing capacity under specific wind directions.
- **PROOF:** John Hancock Tower (Boston, 1976) structural analysis identifying overturning risk under specific wind loads ([source](https://en.wikipedia.org/wiki/John_Hancock_Tower))

### `ARCH-027` — structural_materials_historic (`ENCYC`)
- **DON'T:** DO NOT use rigid Portland cement mortar instead of elastic lime mortar in green oak-framed or intentionally settling structures.
- **WHEN:** Timber-framed buildings built with unseasoned green oak that shrinks, warps, and settles as its moisture content adjusts over time.
- **WHY:** Green oak frames undergo inevitable differential settlement and warping during seasoning; rigid Portland cement lacks the elasticity of lime mortar to deform with the frame, causing cracking and disruption of infill masonry.
- **PROOF:** Traditional green oak-framed construction requiring elastic lime mortar rather than Portland cement to tolerate seasoning settlement. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-028` — vapor_control_codes (`ENCYC`)
- **DON'T:** NEVER install Class I impermeable (<0.1 US perm / ≤5.7 SI perm) or Class II semi-impermeable (0.1–1 US perm) materials without verifying ASTM E96 Method A permeability and assembly drying paths.
- **WHEN:** Wall, floor, ceiling, or roof assemblies incorporating polyethylene sheet, sheet metal, rubber membrane, vinyl wall coverings, glass (<0.1 US perm), or exterior oil-based paint, OSB, plywood, and unfaced EPS/XPS (0.1–1 US perm)
- **WHY:** Misplaced impermeable (<0.1 perm) or semi-impermeable (0.1–1 perm) layers block water-vapor diffusion, trapping migrating moisture inside the assembly and driving hidden interstitial condensation.
- **PROOF:** 2007 International Residential Code (IRC) Supplement vapor retarder classification & ASTM E96 dry-cup Method A standard ([source](https://en.wikipedia.org/wiki/Vapor_barrier))

### `ARCH-029` — vapor_control_codes (`ENCYC`)
- **DON'T:** DO NOT specify spunbonded polyolefin building wraps, unpainted gypsum board, unpainted stucco, cement sheathings, or unfaced fiberglass/cellulose insulation to stop water vapor diffusion.
- **WHEN:** Building envelope assemblies requiring vapor-diffusion resistance tested under ASTM E96 desiccant dry-cup Method A (1.0 US perm ≈ 57 ng/s·m2·Pa)
- **WHY:** These materials exceed 10 US perms (>570 SI perm) and offer virtually no vapor-diffusion resistance, allowing indoor or outdoor water vapor to pass freely to cold planes and condense interstitially.
- **PROOF:** ASTM E96 Method A / 2007 IRC permeable material classification (>10 US perm / >570 SI perm) ([source](https://en.wikipedia.org/wiki/Vapor_barrier))

## Tier A — Empirical Failure Modes & Postmortems (84)

### `ARCH-038` — hvac_acoustic_zone_coupling (`PRIMARY`)
- **DON'T:** DO NOT mount a prebuilt through-the-wall AC or heat pump in an interior partition to simultaneously heat a hot room and cool an adjacent workspace.
- **WHEN:** When trying to transfer heat between two occupied indoor zones such as a bakery workspace and a 10x10 ft dough proofer room.
- **WHY:** Standard ACs lack a reversing valve and thermostat control for the hot side (so they cannot maintain proofer heat), while prebuilt through-the-wall heat pumps put the noisy compressor on the condenser ('outside') face, dumping continuous mechanical noise directly into the occupied workspace.
- **PROOF:** Bakery case with a 10x10 ft humidified dough proofer room adjacent to the main bakery: prebuilt units lack dual-zone hot-side control (on standard AC) and place the compressor noise on the condenser 'outside' (the occupied bakery). ([source](https://diy.stackexchange.com/questions/186616/can-i-heat-one-room-and-cool-another-with-an-in-wall-ac))

### `ARCH-039` — hvac_compressor_hard_start_sizing (`PRIMARY`)
- **DON'T:** DO NOT install an oversized hard-start capacitor kit to compensate for a mechanically binding AC compressor under the myth that old capacitors 'weaken'.
- **WHEN:** When a single-phase residential AC compressor fails to start on relay energization while supply line voltage is normal.
- **WHY:** Start capacitors either work or fail completely rather than weakening over time; a failing start at normal voltage indicates bearing wear and mechanical friction, and oversizing the capacitor introduces new electrical/motor stresses rather than fixing mechanical binding (hard-start kits only mitigate low line voltage).
- **PROOF:** HVAC practitioner breakdown of single-phase compressor capacitor-start circuits + potential relays: capacitors either work or fail (never 'weaken'), and hard-start kits were designed for low line voltage rather than worn compressor bearings. ([source](https://diy.stackexchange.com/questions/170656/what-is-an-air-conditioner-compressor-hard-start-kit-and-how-does-it-work))

### `ARCH-040` — building_solar_gain_envelope (`PRIMARY`)
- **DON'T:** DO NOT assume cooling demand vanishes when outdoor air is cooler than indoor setpoint or rely on insulation alone to prevent daytime overheating.
- **WHEN:** During sunny daytime periods on sun-exposed buildings even when outdoor ambient air is 2–4°F below the indoor cooling setpoint (e.g., 76–78°F outside vs 80°F inside).
- **WHY:** Direct sunlight deposits roughly 100 W (300 BTU/hr) per sq ft (~1 kW/m²); even with 50% reflection/rejection, a 1,000 sq ft house absorbs ~50,000 W (~150,000 BTU/hr) of solar gain, overwhelming minor conductive cooling because envelope insulation only slows heat transfer rate rather than blocking cumulative heat accumulation.
- **PROOF:** Florida house overheating above an 80°F AC setpoint when outdoor air is 76–78°F due to ~100 W (300 BTU/hr) per sq ft (~1 kW/m²) solar gain delivering ~50,000 W (~150,000 BTU/hr) at 50% absorption on a 1,000 sq ft envelope. ([source](https://diy.stackexchange.com/questions/171580/why-does-my-house-heat-up-even-when-its-cool-outside))

### `ARCH-041` — hvac_refrigerant_line_easement (`PRIMARY`)
- **DON'T:** DO NOT allow a neighbor's split-system AC refrigerant lines to be routed through your garage or enclosed interior building space to bypass setback rules.
- **WHEN:** In attached townhomes or multi-unit dwellings where municipal property-line setback codes prevent mounting a neighbor's condenser on their own lot walls.
- **WHY:** A split system contains a cold suction line that condenses ambient humidity continuously; any imperfection below 100% vapor-tight insulation sweats water directly into your garage structure, while granting ongoing repair-technician entry, bearing accidental line-damage liability, and creating title/resale disputes when ownership changes.
- **PROOF:** Two-unit townhome setback conflict analysis showing cold split-system line sweating if insulation is under 100%, technician access conflicts, damage liability, and resale entanglement compared against a <$200 rooftop AC stand. ([source](https://diy.stackexchange.com/questions/241290/should-my-neighbor-run-their-ac-refrigerant-lines-through-my-garage))

### `ARCH-042` — heat_pump_coil_icing_diagnosis (`PRIMARY`)
- **DON'T:** DO NOT simply top up refrigerant on an icing outdoor heat pump without locating and repairing the leak or checking the TXV and defrost circuit.
- **WHEN:** When an outdoor heat pump accumulates heavy ice across its coils in cold weather (~35°F) and fails to maintain indoor heating setpoint.
- **WHY:** The refrigerant circuit is hermetically sealed, so low charge always proves an unsealed leak that will bleed out any recharge and re-freeze the coil; furthermore, identical icing symptoms occur from a stuck thermostatic expansion valve (TXV) or a failed defrost control board, neither of which a refrigerant top-up cures.
- **PROOF:** Carrier heat pump freezing 2 inches of ice on all four outdoor coil sides at 35°F (2°C) while failing to reach 72°F: hermetically sealed loop physics plus TXV and defrost TEST-pin diagnostics. ([source](https://diy.stackexchange.com/questions/241505/how-can-i-protect-a-frozen-heat-pump-in-cold-weather-while-waiting-for-service))

### `ARCH-043` — hvac_24vac_thermostat_wiring (`PRIMARY`)
- **DON'T:** NEVER connect or jumper the R (or Rh/Rc) and C thermostat terminals together when testing or manually triggering HVAC operation.
- **WHEN:** When manually jumpering low-voltage thermostat conductors (R, G, W, Y, C) to force-run a furnace, blower fan, or air conditioner.
- **WHY:** R (or Rh/Rc) delivers 24VAC hot from the control transformer while C serves as the neutral return path; bridging R directly to C bypasses all relay coil loads and creates a dead short across the 24VAC transformer secondary, immediately blowing the board fuse or destroying the furnace logic board.
- **PROOF:** HVAC 24VAC low-voltage thermostat control wiring fault: R/Rh/Rc carries 24VAC hot and C is the transformer common neutral, so bridging them shorts the secondary and blows the fuse or fries the furnace controller board. ([source](https://diy.stackexchange.com/questions/14314/how-do-you-trigger-the-hvac-with-wiring-only))

### `ARCH-044` — hvac_thermostat_setback_thermal_mass (`PRIMARY`)
- **DON'T:** DO NOT program HVAC thermostat setbacks shorter than 8 hours or cycle setpoints repeatedly throughout the day expecting net savings and comfort.
- **WHEN:** In buildings with irregular or staggered occupancy schedules where programmable thermostat setbacks last less than 8 consecutive hours.
- **WHY:** Setbacks shorter than 8 hours fail to achieve meaningful fuel savings, and when the air thermostat recovers to setpoint, high-thermal-mass room contents (furniture, desks, interior surfaces) remain chilled at the setback temperature, making occupants feel cold from conductive/radiant heat loss despite normal air temperature.
- **PROOF:** Commercial/industrial steam and hot-water boiler engineering rule (setback <8 hr yields negligible savings) paired with cold thermal-mass furnishings leaving rooms uncomfortable after air recovery. ([source](https://diy.stackexchange.com/questions/222531/do-smart-or-programmable-thermostats-actually-save-money))

### `ARCH-045` — hvac_plenum_wiring_fire_code (`PRIMARY`)
- **DON'T:** NEVER pull non-plenum Ethernet cable, CMUC under-carpet cable, or power cables inside stud-bay cold air returns or HVAC air ducts.
- **WHEN:** When routing low-voltage network or electrical wiring through stud-cavity cold air returns or any space used for environmental air.
- **WHY:** NFPA 90A-2009 Section 4.3.4 and NEC 2011 prohibit non-plenum cabling without a metal raceway (and ban power/CMUC cables outright) because standard cable jackets ignite in a fire and release toxic smoke directly into the air-return stream, poisoning occupants along building egress routes.
- **PROOF:** NFPA 90A-2009 Section 4.3.4 (barring duct wiring unless air-distribution-related and <=1.22 m / 4 ft) and NEC 2011 communications cable table (requiring CMP plenum-rated cable or raceway; banning CMUC and power cable). ([source](https://diy.stackexchange.com/questions/8851/is-running-ethernet-cable-through-an-air-return-allowed-under-us-code))

### `ARCH-046` — hvac_thermostat_conductor_gauge (`PRIMARY`)
- **DON'T:** DO NOT substitute #24 AWG Cat6 Ethernet cable for standard color-coded #18 AWG thermostat wire on concealed HVAC control runs.
- **WHEN:** When pulling new multi-conductor control wiring (e.g., a 50-foot run) between a furnace/air handler and a wall thermostat.
- **WHY:** HVAC service expects standard color-coded #18 AWG conductors; substituting non-standard #24 AWG twisted-pair Ethernet misleads future troubleshooters and lacks the conductor ampacity/voltage margin required if upgraded HVAC equipment demands #18 AWG, forcing the entire 50-foot concealed cable to be torn out and re-pulled.
- **PROOF:** 50-foot furnace-to-thermostat wiring evaluation: substituting #24 AWG Ethernet pairs breaks standard #18 AWG gauge capacity and HVAC color conventions, forcing full replacement on future system upgrades. ([source](https://diy.stackexchange.com/questions/11403/ethernet-cable-instead-of-thermostat-wire))

### `ARCH-047` — ac_evaporator_airflow_freezeup (`PRIMARY`)
- **DON'T:** DO NOT treat frozen AC refrigerant lines as the root fault and merely thaw and restart the unit without diagnosing airflow or charge starvation.
- **WHEN:** When exposed AC suction lines ice over and cooling stalls, especially after indoor dust events like drywall sanding or when return suction drops.
- **WHY:** Line freezing is a symptom of failed evaporator heat exchange—caused by clogged filters/ducts, drywall-dust-fouled evaporator coils, closed dampers, blocked registers, or high/low refrigerant levels—so thawing the ice and restarting without clearing the restriction or correcting charge immediately re-freezes the coil and starves airflow.
- **PROOF:** Post-drywall-sanding AC failure where return lacked suction to hold an air filter and suction lines refroze after thawing: dirty coils/ducts, closed dampers, blocked vents, or abnormal refrigerant charge prevent heat exchange. ([source](https://diy.stackexchange.com/questions/8890/whats-the-most-common-cause-of-a-c-refrigerant-lines-freezing))

### `ARCH-048` — hvac_split_phase_leg_backfeed (`PRIMARY`)
- **DON'T:** DO NOT dismiss half-house power outages or rely on running a 240V central AC unit to keep dead household circuits energized.
- **WHEN:** In US 240V split-phase residential panels when half the panel loses power with no tripped breakers and re-energizes whenever the 240V AC runs.
- **WHY:** One incoming 120V split-phase leg (180° out of phase with the other) has opened at the utility feed or panel; energizing the 240V central AC bridges the intact leg through the compressor/motor windings to backfeed power onto the dead leg, creating a hazardous voltage/fire/equipment-damage fault requiring immediate utility or electrician intervention.
- **PROOF:** 13-year-old US home losing half the breaker panel (kitchen, living room, kids' rooms) with no tripped breakers, where turning on the 240V central AC temporarily powers the dead circuits by backfeeding across the two 120V split-phase legs. ([source](https://diy.stackexchange.com/questions/153916/half-my-house-losing-power-hvac-the-key-factor))

### `ARCH-049` — hvac_outdoor_pcb_corrosion_derating (`PRIMARY`)
- **DON'T:** DO NOT deploy outdoor AC condenser PCBs without conformal coating or with under-derated electrolytic capacitors in warm, humid, or coastal air.
- **WHEN:** In exterior AC condenser control boards operating in warm, humid, coastal, or sulfur-contaminated environments—even without direct salt spray.
- **WHY:** Moisture condensing on unvarnished (non-conformally coated) boards drives electrolysis that strips copper traces and combines with atmospheric sulfur to corrode conductors, while thermal cycling cracks solder joints and high ambient heat exponentially shortens electrolytic capacitor life (e.g., ~10 months for an 85°C 1,000-hr cap at 60°C ambient).
- **PROOF:** Coastal (non-salt-spray) 5-year AC PCB failure postmortem: uncoated copper undergoes electrolysis and sulfur corrosion, while a 16V 1,000-hr @ 85°C cap at 12V/60°C fails in ~10 months vs decades for a 25V 10,000-hr @ 105°C cap. ([source](https://diy.stackexchange.com/questions/252678/do-pc-boards-in-ac-units-wear-out))

### `ARCH-050` — hvac_auto_changeover_hysteresis (`PRIMARY`)
- **DON'T:** DO NOT implement naive single-threshold automatic Heat/Cool thermostat changeover without time-averaged hysteresis and an opposing-mode off-time lockout.
- **WHEN:** When designing or configuring automatic Heat/Cool changeover logic in residential or commercial HVAC thermostats.
- **WHY:** Without verifying that average ambient temperature stays beyond a deadband threshold for a sustained duration and that the opposing heating/cooling unit has remained off for a lockout period, cooling slightly below setpoint immediately triggers the furnace, whose heat overshoot triggers the AC, locking the plant into an infinite Heat/Cool oscillation cycle.
- **PROOF:** Thermostat Heat/Cool mode-switching control logic analysis demonstrating immediate furnace-vs-AC overshoot fighting loop without sustained average-temperature threshold and off-time delay. ([source](https://diy.stackexchange.com/questions/9282/why-dont-programmable-thermostats-automatically-switch-between-cool-and-heat))

### `ARCH-052` — hvac_drl_benchmarking (`PRIMARY`)
- **DON'T:** NEVER claim deep reinforcement learning superiority for HVAC supervisory control against an untuned rule baseline without bounding the gap to a near-optimal reference.
- **WHEN:** When evaluating Soft Actor-Critic or other DRL supervisory controllers on Modelica/FMU HVAC plant models without thermal storage or with building pre-cooling.
- **WHY:** Weak rule-based baselines exaggerate DRL performance while concealing tiny headroom: in non-storage chiller/coil loops, well-tuned heuristic rules already sit within 0.18%–1.3% of the dynamic-programming/exhaustive-search optimum, so DRL gains vanish or turn negative against tuned rules.
- **PROOF:** Paper 'When does deep reinforcement learning pay off in HVAC supervisory control? Four small Modelica case studies trained directly on FMUs' (Brisbane office study: SAC beat tuned rules by only 1.3% on condenser water reset and 0.18% on chilled water reset, and lost to a hand-tuned pre-cooling rule -5.6% vs -12.0%). ([source](http://arxiv.org/abs/2611.22144v1))

### `ARCH-053` — hvac_chilled_water_reset (`PRIMARY`)
- **DON'T:** DO NOT deploy heuristic chilled-water supply temperature reset rules on plants serving wet cooling coils without verifying energy use against a fixed setpoint.
- **WHEN:** When automating chilled-water supply temperature reset schedules for HVAC plants connected to wet cooling coils under varying cooling loads.
- **WHY:** Resetting chilled-water supply temperature upward alters wet cooling coil operating points and downstream plant heat-transfer balances such that common rule-based reset schedules consume strictly more energy than maintaining a simple fixed supply temperature setpoint.
- **PROOF:** Paper 'When does deep reinforcement learning pay off in HVAC supervisory control? Four small Modelica case studies trained directly on FMUs' (found that two common chilled-water supply temperature reset rules consumed more energy than a fixed setpoint on a wet cooling coil plant). ([source](http://arxiv.org/abs/2611.22144v1))

### `ARCH-054` — hvac_thermal_storage_control (`PRIMARY`)
- **DON'T:** NEVER rely on standard model-free Soft Actor-Critic DRL trained directly on co-simulation FMUs alone to capture demand-charge peaks in chilled-water storage control.
- **WHEN:** When operating chilled-water thermal storage tanks under combined time-of-use energy tariffs and peak-demand charges using model-free DRL on co-simulation FMUs.
- **WHY:** Even when SAC learns midday solar off-peak charging and outperforms static rules (-7.8% vs -3.9% and -6.3%), model-free RL without foresight or explicit peak-shaving structure leaves over half (~55%) of achievable savings untapped and fails to suppress demand-charge peaks.
- **PROOF:** Paper 'When does deep reinforcement learning pay off in HVAC supervisory control? Four small Modelica case studies trained directly on FMUs' (with chilled-water storage under TOU + demand charge, SAC achieved -7.8% cost savings—only ~45% of perfect-foresight savings—and did little to limit the demand peak). ([source](http://arxiv.org/abs/2611.22144v1))

### `ARCH-055` — multizone_hvac_iaq_control (`PRIMARY`)
- **DON'T:** DO NOT use single-level distributed comfort controllers or standalone demand-controlled ventilation (DCV) across coupled multi-zone HVAC systems when co-optimizing CO2 and energy.
- **WHEN:** When coordinating zone mass flow rates and shared outdoor ventilation rates across multiple spatially and temporally coupled building zones under CO2 and thermal comfort targets.
- **WHY:** Strong spatial and temporal couplings between zone thermal loads and shared ventilation airflows cause existing single-level distributed thermal optimizers to violate CO2 IAQ limits, whereas conventional DCV strategies waste 8–10% extra energy cost compared to decoupled two-level distributed control.
- **PROOF:** Paper 'Distributed Control of Multi-zone HVAC Systems Considering Indoor Air Quality' (existing single-level distributed methods failed to satisfy IAQ constraints, and DCV strategies incurred 8–10% higher energy cost than the two-level distributed method). ([source](http://arxiv.org/abs/2003.08208v2))

### `ARCH-056` — iaq_sensor_calibration (`PRIMARY`)
- **DON'T:** NEVER assume a strict pairwise calibration model trained with a co-located reference sensor transfers unchanged to unmonitored indoor deployment rooms.
- **WHEN:** When deploying low-cost multivariate indoor air quality sensor networks across multiple rooms or buildings where only a subset of locations have co-located reference analyzers.
- **WHY:** Low-cost IAQ transducers exhibit nonlinear distortions and noise that interact with room-specific pollutant mixtures and environmental heterogeneity, breaking static pairwise calibration mappings as soon as a sensor is transferred to a new location without a co-located reference.
- **PROOF:** Paper 'Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model' (6-month multivariate dataset across 5 locations demonstrating failure of conventional strict pairwise calibration under location-transfer and reference-efficient evaluation scenarios). ([source](http://arxiv.org/abs/2610.11236v1))

### `ARCH-057` — iaq_sensor_drift_modeling (`PRIMARY`)
- **DON'T:** DO NOT validate low-cost IAQ sensor calibration pipelines solely on short stationary train/test splits without testing against multi-month drift and abrupt event shifts.
- **WHEN:** When calibrating low-cost indoor air quality sensors intended for continuous multi-month building operation subject to episodic occupant events.
- **WHY:** Low-cost electrochemical and particulate sensors suffer gradual baseline temporal drift alongside abrupt event-conditioned distribution shifts from sudden indoor emission episodes, causing snapshot-trained calibrators without temporal window fusion to lose accuracy over time.
- **PROOF:** Paper 'Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model' (explicitly defines long-term drift and event-conditioned distribution-shift scenarios across 6 months of multi-location measurements where static calibration degrades). ([source](http://arxiv.org/abs/2610.11236v1))

### `ARCH-058` — indoor_air_quality_indexing (`PRIMARY`)
- **DON'T:** NEVER evaluate occupant pollutant exposure in enclosed buildings solely with conventional outdoor-derived Indoor Air Quality Index (IAQI) scores.
- **WHEN:** When auditing indoor environmental health across residential or commercial rooms with heterogeneous floor plans, ventilation configurations, and occupant activities.
- **WHY:** Unlike unconstrained outdoor air, indoor room geometry, floor plans, mechanical/natural ventilation paths, and localized household activities govern pollutant accumulation and spread, causing generic IAQI indices to misrepresent real occupant exposure dynamics.
- **PROOF:** Paper 'Exploring Indoor Health: An In-depth Field Study on the Indoor Air Quality Dynamics' (three-month field study across over 28 indoor spaces using DALTON sensors showed conventional IAQI fails to capture complex indoor air quality dynamics, requiring the context-aware Healthy Home Index). ([source](http://arxiv.org/abs/2310.12241v1))

### `ARCH-059` — iaq_time_series_forecasting (`PRIMARY`)
- **DON'T:** DO NOT default to heavy purely data-driven Transformer architectures for short-horizon indoor pollutant forecasting on noisy commercial building sensor streams.
- **WHEN:** When building ahead-of-time indoor air pollutant predictors from multivariate temperature, humidity, and pollutant streams captured by cost-effective office sensors.
- **WHY:** Low-cost sensor time series are contaminated with measurement noise and governed by underlying physical state-space dynamics; heavy generic Transformers incur high compute overhead and underperform lighter state-space/GRU/decomposition hybrids that encode domain physics.
- **PROOF:** Paper 'Novel Physics-Based Machine-Learning Models for Indoor Air Quality Approximations' (evaluated on 5 offices in a California commercial building: lightweight physics-based state-space + GRU + decomposition models outperformed SOTA transformer-based models in both accuracy and computational efficiency). ([source](http://arxiv.org/abs/2308.01438v1))

### `ARCH-060` — voc_biosensing_hvac (`PRIMARY`)
- **DON'T:** NEVER rely on analytical physics-based sensor response models alone to map commercial VOC sensor readings to specific biogenic terpene traces in occupied rooms.
- **WHEN:** When using readily available commercial VOC sensors rather than laboratory analytical instruments to detect plant-emitted terpenes or biotic/abiotic indoor stressors.
- **WHY:** Real-world indoor environments introduce coupled variations in temperature, light, pathogens, and background VOCs that overwhelm simplified physics-based sensor response equations on commercial non-selective transducers, breaking concentration/species attribution without ML classification and careful placement.
- **PROOF:** Paper 'Detecting Plant VOC Traces Using Indoor Air Quality Sensors' (controlled experiments across 16 terpenes and validation on a living basil plant found physics-based VOC response models lacking for real-world indoor complexity, requiring ML classification and optimal sensor placement). ([source](http://arxiv.org/abs/2504.03785v1))

### `ARCH-061` — hvac_predictive_maintenance (`PRIMARY`)
- **DON'T:** DO NOT perform predictive maintenance on a fleet of homogeneous HVAC units by analyzing each unit's telemetry in isolation without cross-cohort dissimilarity features.
- **WHEN:** When forecasting upcoming mechanical or operational faults across a cohort of multiple identical HVAC appliances operating in the same facility or climate regime.
- **WHY:** Common-mode external disturbances such as outdoor weather swings and hospital/building occupancy cycles dominate individual unit sensor baselines, obscuring incipient faults unless concurrent mutual dissimilarities across peer units in the cohort are compared to cancel shared load effects.
- **PROOF:** Paper 'A dissimilarity-based approach to predictive maintenance with application to HVAC systems' (one year of historical data from 17 homogeneous HVAC systems in an Italian hospital achieved ROC AUC up to 0.96 by exploiting concurrent mutual dissimilarities across the cohort). ([source](http://arxiv.org/abs/1701.03633v1))

### `ARCH-062` — room_acoustics_deep_learning (`PRIMARY`)
- **DON'T:** NEVER port speech- or image-processing deep learning architectures directly to room sound-field reconstruction without embedding geometric or wave-propagation structure.
- **WHEN:** When training deep neural networks for spatial sound-field reconstruction, acoustic wave propagation modeling, or RIR interpolation inside enclosed rooms.
- **WHY:** Generic vision and speech architectures treat acoustic fields as unconstrained pixel or spectrogram arrays and omit the coupled space-time boundary physics of wave propagation, causing poor generalization until geometric or wave-equation priors are incorporated.
- **PROOF:** Paper 'Deep, data-driven modeling of room acoustics: literature review and research perspectives' (literature review establishing that image/speech-inspired DL room-acoustics models lack the intrinsic space-time structure of acoustic wave propagation unless geometric or wave-based information is integrated). ([source](http://arxiv.org/abs/2504.16289v1))

### `ARCH-063` — psychoacoustics_room_evaluation (`PRIMARY`)
- **DON'T:** NEVER reduce subjective room-acoustics assessment to expert long-term memory recall or a single objective reverberation parameter.
- **WHEN:** When linking objective room impulse response measurements to human perceptual impressions for concert halls, performance venues, or binaural auralizations.
- **WHY:** Memory-based expert ratings conflate rooms across long-term recall, and single acoustic metrics collapse orthogonal auditory sensations; human room perception spans five distinct dimensions requiring echo density, fractal correlation dimension, roughness, loudness, and early decay time together.
- **PROOF:** Paper 'Non-verbal Perception of Room Acoustics using Multi Dimensional Scaling Metho' (MDS analysis on music convolved with binaural RIRs showed human perception has 5 distinct dimensions explained by echo density, fractal correlation dimension, roughness, loudness, and early decay time). ([source](http://arxiv.org/abs/2511.09029v1))

### `ARCH-064` — speech_quality_room_acoustics (`PRIMARY`)
- **DON'T:** DO NOT train a non-intrusive Mean Opinion Score (MOS) speech quality predictor on scarce labeled room-audio data without joint room-acoustics auxiliary targets.
- **WHEN:** When building blind, non-intrusive speech quality estimators for video calls, remote presentations, or in-room voice recordings where RIRs are unavailable and MOS labels are limited.
- **WHY:** Because perceptual speech quality depends on multi-dimensional acoustic degradations and labeled MOS datasets are small, regressing MOS alone overfits and lacks explainability; explicitly co-predicting SNR, STI, T60, DRR, and C50 regularizes features and improves generalization.
- **PROOF:** Paper 'MOSRA: Joint Mean Opinion Score and Room Acoustics Speech Quality Assessment' (jointly optimizing MOS alongside SNR, STI, T60, DRR, and C50 extracted more informative features, improved MOS generalization under limited training data, and boosted blind room-acoustics estimation). ([source](http://arxiv.org/abs/2204.01345v2))

### `ARCH-065` — exterior_water_heater_freeze_protection (`PRIMARY`)
- **DON'T:** NEVER mount tankless water heaters on the exterior building envelope without grid-independent freeze protection in regions exposed to multi-day power outages.
- **WHEN:** Residential construction in mild or warm climates (such as central Texas) where exterior-mounted tankless units rely on utility electricity for active freeze protection.
- **WHY:** Exterior tankless units sit outside the conditioned thermal envelope; during simultaneous grid failure and prolonged sub-freezing weather (e.g., 7 days without power and 85 hours below freezing), electric freeze-protection heaters lose power, standing water inside the heat exchanger freezes and expands, and the unit ruptures upon thawing.
- **PROOF:** Matt Risinger reported in Home Diagnosis Season 3 that during the 2021 Austin, Texas freeze (7 days without power and 85 hours below freezing), his homes suffered zero frozen interior pipes yet experienced multiple blown exterior-mounted tankless water heaters upon thawing. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-066` — post_freeze_thaw_plumbing_isolation (`PRIMARY`)
- **DON'T:** DO NOT assume plumbing survived a prolonged freeze-and-blackout event or leave damaged zones pressurized once ambient temperatures rise above freezing.
- **WHEN:** Post-freeze recovery after multi-day sub-freezing temperatures and utility outages in buildings with exposed or marginally insulated piping.
- **WHY:** Frozen water forms solid ice plugs that temporarily seal split pipes and ruptured heat exchangers during the freeze; as ambient air warms above freezing during the thaw cycle, ice plugs melt while supply pressure remains live, causing sudden blowouts and catastrophic water damage.
- **PROOF:** During the 2021 Texas freeze aftermath described by Matt Risinger and Home Performance, ruptured exterior tankless units and pipes held until the thaw cycle began, triggering sudden pipe blowouts and widespread municipal water shutoffs across Texas. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-067` — plumbing_thermal_envelope_routing (`PRIMARY`)
- **DON'T:** NEVER omit freeze-resilient plumbing placement inside the conditioned thermal envelope in warm-climate builds on the assumption that hard freezes are too brief to matter.
- **WHEN:** Residential framing and plumbing layout in warm or temperate US regions (e.g., Texas) where code minimums historically ignore multi-day sub-freezing blackouts.
- **WHY:** Unprotected piping routed outside the conditioned thermal boundary rapidly drops below 32°F when building heat or power fails for days; by contrast, keeping water lines inside a well-insulated, airtight thermal envelope preserves residual interior heat long enough to prevent interior pipe bursts across 85-hour freezes.
- **PROOF:** Matt Risinger contrasted standard Texas builds—where builders neglected pipe freeze protection and suffered widespread failures in 2021—with his high-performance Austin homes that experienced zero frozen interior pipes across 7 days without power and 85 hours below freezing. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-068` — interior_polyethylene_vapor_barrier (`PRIMARY`)
- **DON'T:** NEVER staple 6-mil polyethylene sheeting over unfaced mineral wool (Rockwool) batts on interior above-grade walls using legacy 1990s cold-climate rules of thumb.
- **WHEN:** Insulating above-grade framed walls in mixed or cooling-dominated US climates where builders or inspectors still apply "warm side in winter" polyethylene rules.
- **WHY:** Polyethylene forms a nearly zero-perm vapor barrier that prevents wall cavities from drying inward during warm, air-conditioned months; any exterior moisture entering via bulk leaks or humid air infiltration condenses against the cold inner surface and remains trapped behind the plastic.
- **PROOF:** Matt Risinger documented builders and inspectors mistakenly covering unfaced Rockwool wall batts with 6-mil polyethylene based on 1990s "warm side in winter" training, creating moisture-trapping assemblies in modern US homes. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-069` — air_leakage_vs_vapor_diffusion (`PRIMARY`)
- **DON'T:** DO NOT rely on interior vapor-diffusion retarders to keep wall cavities dry while leaving penetrations, electrical boxes, or drywall joints unsealed against air movement.
- **WHEN:** Wall assemblies separating conditioned ~68°F indoor air (at ~40% RH from cooking, showering, and breathing) from cold winter exterior air.
- **WHY:** Moisture transport via vapor diffusion through intact gypsum drywall is negligible—moving at most ~1/3 quart per 4x8 sheet over an entire heating season—whereas air leakage through a single small hole in that same 4x8 sheet at 40% RH carries up to 30 quarts of water into the cavity (~90x more), overwhelming drying capacity.
- **PROOF:** Matt Risinger cited Allison Bailes's building-science comparison showing a 4x8 drywall sheet diffuses at most ~1/3 quart of water per heating season, while a small air-leakage hole in the same sheet deposits up to 30 quarts at 40% indoor relative humidity. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-070` — hot_humid_inward_condensation (`PRIMARY`)
- **DON'T:** NEVER omit continuous exterior air sealing in hot-humid cooling climates on the false assumption that interstitial wall condensation only occurs in cold winter regions.
- **WHEN:** Air-conditioned buildings in hot-humid climates (such as Texas or the US South) where exterior dew points exceed interior cooled wall temperatures.
- **WHY:** Air conditioning cools the interior gypsum drywall below the outdoor dew point; when warm, humid exterior air leaks inward through unsealed wall cavities, water vapor condenses directly on the cold back side of the sheetrock, wetting framing and paper facings.
- **PROOF:** Matt Risinger (Austin, Texas) and Allison Bailes highlighted inward air-leakage condensation in the hot-humid South, where humid outside air penetrating wall cavities deposits liquid water on the back of cooled interior sheetrock. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-071` — polyethylene_slab_crawlspace_only (`PRIMARY`)
- **DON'T:** NEVER install polyethylene plastic sheeting in above-grade wall or ceiling assemblies anywhere in the US outside of under-slab or crawlspace-floor ground barriers.
- **WHEN:** Specifying moisture-control layers for standard US residential buildings across all foundation and above-grade envelope assemblies.
- **WHY:** Below concrete slabs and across crawlspace floors, polyethylene blocks continuous upward soil-moisture vapor drive; in above-grade walls, however, plastic sheeting creates a drying-lockout trap whenever moisture enters from exterior air leakage or rain intrusion.
- **PROOF:** Martin Holladay ("Do I Need a Vapor Retarder?", Green Building Advisor, quoted by Matt Risinger) concluded that most US buildings do not need polyethylene anywhere except underneath a concrete slab or on a crawlspace floor. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-072` — vapor_retarder_code_compliance_substitution (`PRIMARY`)
- **DON'T:** DO NOT satisfy a building inspector's interior vapor-retarder requirement with sheet polyethylene when vapor-retarding paint or a smart vapor retarder is permitted.
- **WHEN:** Residential projects where local code enforcement or a building inspector insists on an interior vapor retarder on framed walls.
- **WHY:** Sheet polyethylene permanently blocks bi-directional drying even when cavity moisture spikes, whereas vapor-retarding paint on gypsum drywall slows winter diffusion without creating a plastic film trap, and smart vapor retarders increase permeance when cavity humidity rises so trapped moisture can dry inward.
- **PROOF:** Martin Holladay (Green Building Advisor, cited by Matt Risinger) advised builders facing inspector vapor-retarder mandates to use vapor-retarding paint on the room side of gypsum sheetrock or a smart vapor retarder rather than polyethylene sheeting. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-073` — climate_zone_assembly_portability (`PRIMARY`)
- **DON'T:** NEVER copy a wall assembly specification from a cold northern climate directly into a hot-humid southern climate without climate-zone-specific hygrothermal design.
- **WHEN:** Selecting exterior insulation ratios, vapor-control layers, and drying profiles across distinct US climate zones (e.g., IECC cold zones vs. hot-humid zones).
- **WHY:** Vapor pressure gradients and drying directions reverse across climate regimes: an assembly engineered for outward-drying winter performance in Minnesota relies on interior vapor control and exterior permeability that trap inward-driven summer humidity when built identically in Florida.
- **PROOF:** Matt Risinger cited Building Science Corporation's climate-zone guides, explicitly warning that the exact same house wall assembly built for Minnesota will not work if built down in Florida. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-074` — moisture_failure_root_cause_triage (`PRIMARY`)
- **DON'T:** NEVER treat wall moisture accumulation as a vapor-diffusion permeability failure before ruling out cavity air leakage and exterior bulk water intrusion.
- **WHEN:** Investigating wet wall cavities, mold behind drywall, or designing moisture-safe wall retrofits in US residential construction.
- **WHY:** Diffusion failure through standard drywall and permeable sheathing is rare and slow; nearly all real-world wall wetting stems from air leakage carrying indoor or outdoor humidity into cold cavities or from bulk liquid water bypassing exterior flashing and drainage planes—and adding an interior plastic sheet only traps that invading water inside.
- **PROOF:** Matt Risinger's synthesis of Building Science Corp and Green Building Advisor guidance noted that the odds of a pure vapor-diffusion ("perm") failure in US walls are very low, with actual failures caused by cavity air leakage or exterior bulk water intrusion. ([source](https://www.youtube.com/watch?v=q8fOMBlfh3A))

### `ARCH-076` — hvac_equipment_changeout (`PRIMARY`)
- **DON'T:** NEVER connect a brand-new HVAC equipment changeout onto visibly undersized return ductwork without flagging and correcting the duct issue.
- **WHEN:** Installing a replacement air handler or furnace onto existing residential ductwork where the return plenum or trunk looks undersized.
- **WHY:** Connecting new equipment onto starved return ductwork creates chronic high static pressure, poor airflow, and systemic performance callbacks even on brand-new hardware.
- **PROOF:** HVAC School ('Airflow Before Charging', part 1): Speaker advises technicians doing changeouts that if a return duct visually looks too small it almost certainly is, and installing a brand-new system on poor ductwork causes cascading system problems. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-080` — hvac_static_pressure_testing (`PRIMARY`)
- **DON'T:** DO NOT assume a unit's factory data-tag max external static rating (such as 0.5 in. w.c.) leaves headroom for coil, filter, or blower fouling.
- **WHEN:** Evaluating static pressure margins on SEER2 air handlers or comparing in-service readings against factory design limits.
- **WHY:** Manufacturer data-tag ratings apply strictly to a brand-new, perfectly clean cabinet; any buildup on the evaporator coil, filter, or blower wheel adds directly to total static load.
- **PROOF:** HVAC School ('Airflow Before Charging', part 2): Speaker explains that modern SEER2 equipment data-tag limits like 0.5 in. w.c. assume a brand-new install with a perfectly clean box, coil, filter, and blower, and any subsequent fouling adds directly to static load. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-083` — hvac_manual_d_duct_design (`PRIMARY`)
- **DON'T:** DO NOT undersize residential ductwork out of fear of low air velocity when you can oversize the ducts and trim flow with balancing dampers.
- **WHEN:** Designing or sizing residential supply and return duct systems under ACCA Manual D guidelines.
- **WHY:** Manual D explicitly notes that low duct velocity is not a real residential failure mode, whereas undersized ducts permanently lock in high static pressure and airflow starvation.
- **PROOF:** HVAC School ('Airflow Before Charging', part 4): Speaker cites ACCA Manual D's conclusion that having too low velocity is not a real residential problem, recommending making ducts as big as practical and using balancing dampers like commercial systems. ([source](https://www.youtube.com/watch?v=FFYvSwCIYho))

### `ARCH-086` — hvac_compressor_replacement_prep (`PRIMARY`)
- **DON'T:** NEVER leave a jobsite after confirming a failed compressor without recovering and weighing out the refrigerant charge first.
- **WHEN:** Completing diagnosis on a dead compressor before departing to quote or order the replacement compressor.
- **WHY:** An undiscovered evaporator coil or line leak may have caused oil and refrigerant loss that killed the original compressor; discovering the leak only after installing the new compressor ruins startup.
- **PROOF:** HVAC School ('Critical System Diagnosis for Residential HVAC', part 3 & 4): Speaker instructs technicians to weigh out the charge immediately once a compressor is confirmed dead so hidden evaporator or system leaks are caught before installing the replacement compressor. ([source](https://www.youtube.com/watch?v=DlHDaoT_vjY))

### `ARCH-090` — hvac_isolation_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT start randomly probing wires with a multimeter on a faulted unit before checking power state, using your senses on the condenser and suction line, and forming a single-component hypothesis.
- **WHEN:** When walking up to an inoperable or malfunctioning HVAC condenser where multiple conductors and components are exposed.
- **WHY:** Jumping straight into random meter probing without sensory baselines (discharge air over the top of the condenser and suction line temperature) or an isolation hypothesis wastes diagnostic time, causes technicians to freeze or miss obvious physical symptoms, and fails to narrow the fault to one conductor or component.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 1)", emphasizing sensory checks (hand over running condenser, grabbing suction line) and single-component hypothesis testing over random meter probing. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-091` — refrigerant_charging_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT set refrigerant charge or diagnose system superheat by feeling for a "beer can cold" suction line.
- **WHEN:** When charging, commissioning, or verifying refrigerant levels on a running air conditioning system.
- **WHY:** Grabbing the suction line for "beer can cold" is only a crude walk-up sensory sanity check, not a charging metric; technicians who actually taught or set charges by hand-feel—such as technicians working in countries where beer is served warm—severely mischarged systems because subjective feel ignores actual superheat and operating conditions.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 1)", noting that technicians who taught "beer can cold" traveled to countries where beer is drunk warm and set refrigerant charges completely wrong. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-092` — low_voltage_fuse_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT repeatedly install replacement low-voltage fuses on a tripping control circuit without first isolating the shorted conductor or component.
- **WHEN:** When a 24V control fuse or transformer circuit breaker trips immediately upon energizing or calling for a mode.
- **WHY:** Replacing blown fuses under the assumption you grabbed a "bad fuse" just blows fuse after fuse ("Pow! Dang it. I got a bad one") because the dead short remains connected, depleting fuse stock and risking further control damage without narrowing down which branch circuit holds the short.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 2)", calling out new technicians who burn through their entire supply of fuses thinking they got bad ones instead of applying process-of-elimination isolation. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-093` — compressor_electrical_isolation (`PRIMARY`)
- **DON'T:** DO NOT condemn a compressor for tripping a condenser breaker before disconnecting and taping off its leads and re-energizing the rest of the unit.
- **WHEN:** When a condenser breaker is tripped and visual inspection behind the quarter panel and inside the cabinet reveals no obvious burnt wires or faults.
- **WHY:** Without pulling and safely taping or unplugging the compressor leads and restoring power, you cannot verify that the condenser fan, contactor, and remaining wiring operate without tripping the breaker—leaving open the possibility that another component or wiring fault outside the compressor is causing the trip.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 2)", describing the Kalos internal "redneck compressor test" of pulling compressor wires, taping them aside, and restoring power to prove everything else runs. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-094` — compressor_terminal_inspection (`PRIMARY`)
- **DON'T:** DO NOT call a compressor condemned and walk away after isolating its wires clears a breaker trip without removing the condenser top to inspect the compressor terminals.
- **WHEN:** After disconnecting the compressor leads at the contactor or harness allows the rest of the condenser to run without tripping the breaker.
- **WHY:** Disconnecting the compressor harness also removes any dead short or burned connection at the compressor terminal plug or terminal block; condemning the internal compressor without opening the top and visually checking the terminals risks misdiagnosing a repairable terminal fault as a failed compressor.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 2)", warning technicians not to say "compressor's bad and run" after isolating wires—always take the top off and check that it is not just the terminals. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-099` — condenser_low_voltage_isolation (`PRIMARY`)
- **DON'T:** DO NOT tear apart air handler wiring or thermostat connections on a cooling-call 24V short before disconnecting the Y wire at the outdoor condenser.
- **WHEN:** When a 24V short, blown fuse, or time-delay voltage-drop reset occurs specifically upon energizing a cooling call.
- **WHY:** Pulling the Y wire off at the outdoor condenser takes seconds and immediately splits the circuit; if the system completes its time delay and locks in once Y is disconnected outdoors, you instantly rule out the thermostat, air handler connections, and indoor thermostat wire without disassembling indoor equipment.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 4)", explaining how disconnecting the Y wire at the condenser proves the fault is not in the air handler, thermostat, or thermostat wire when the time delay locks in. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-100` — condenser_y_circuit_inspection (`PRIMARY`)
- **DON'T:** DO NOT skip ohming the contactor coil and inspecting low-voltage pressure switch leads for chafing before condemning other parts on a condenser-isolated Y-circuit short.
- **WHEN:** When disconnecting the Y wire at the outdoor condenser clears a cooling-call 24V short or time-delay reset.
- **WHY:** Once the fault is isolated to the outdoor condenser Y circuit, shorted contactor coils (an increasingly common failure mode on modern units) and chafed pressure switch wires inside the cabinet account for the vast majority of shorts, so overlooking them leads to misdiagnosis and wasted parts.
- **PROOF:** HVAC School (Bryan Orr) in "HVAC - Isolate to Diagnose (part 4)", noting that contactor coils have been shorting across recent years and that chafed pressure switch wires inside the condenser are the immediate visual/ohm check once Y is isolated. ([source](https://www.youtube.com/watch?v=5OxnlS_i1ZI))

### `ARCH-102` — residential_plumbing_freeze_protection (`PRIMARY`)
- **DON'T:** DO NOT omit plumbing freeze-protection detailing in southern or mild-climate homes on the assumption that hard freezes are too brief or rare to damage piping.
- **WHEN:** When specifying pipe routing, insulation, and mechanical enclosures for homes in southern markets like Central Texas.
- **WHY:** Standard mild-climate builds leave supply lines and equipment vulnerable to multi-day sub-freezing grid outages; during Austin's 85-hour freeze and 7-day outage, unprotected residential and municipal lines failed en masse, triggering ~100 water main breaks and citywide water loss.
- **PROOF:** Home Performance interview with Matt Risinger ("Disasters and Resilience with Matt Risinger"), contrasting typical Texas builders who skipped pipe freeze protection with his own freeze-hardened homes that had zero frozen pipes across 7 days without power. ([source](https://www.youtube.com/watch?v=adUuZ7py6cQ))

### `ARCH-105` — building_envelope_trade_coordination (`PRIMARY`)
- **DON'T:** DO NOT split critical roof-to-wall and foundation-to-wall envelope transitions across uncoordinated trades using disparate multi-supplier product lines without pre-construction alignment.
- **WHEN:** During pre-construction specification and sequencing of waterproofing, roofing, and wall air/water barrier contractors on residential or commercial builds.
- **WHY:** Most envelope failures occur at roof-wall and foundation-wall junctions where separate subcontractors assume another trade owns the lap or transition; unaligned schedules and mismatched systems leave unsealed gaps and improper shingling that leak behind finished cladding.
- **PROOF:** Matt Risinger ("Build Science 201: Ep. 1 - Water Management: Protection"), warning that most field failures occur at unaligned roof-to-wall and foundation-to-wall transitions and advising an integrated system from a minimal set of suppliers. ([source](https://www.youtube.com/watch?v=qZHqm_OKVzE))

### `ARCH-107` — envelope_material_application_conditions (`PRIMARY`)
- **DON'T:** DO NOT apply exterior waterproofing, flashing, or air-barrier products without verifying manufacturer-specified storage conditions, substrate prep, and ambient temperature windows.
- **WHEN:** Before scheduling or applying liquid membranes, sealants, and exterior envelope coatings on active job sites across varying weather conditions.
- **WHY:** Envelope chemistries stored outside safe temperatures, applied over dusty/damp/unprepped substrates, or installed outside their cure temperature range fail to cross-link or adhere properly, leading to blistering, peeling, and premature loss of the weather barrier.
- **PROOF:** Matt Risinger ("Build Science 201: Ep. 1 - Water Management: Protection"), emphasizing that material performance depends on knowing exact storage requirements, ideal temperature ranges, substrate preparation, and job-site environmental conditions. ([source](https://www.youtube.com/watch?v=qZHqm_OKVzE))

### `ARCH-109` — rough_opening_flashing_continuity (`PRIMARY`)
- **DON'T:** NEVER rely on folded or slit sheet house-wrap "origami" to weatherproof rough openings, trade penetrations, odd geometry, or wall seams instead of integrated liquid flashing and seam filler.
- **WHEN:** When flashing window/door rough openings, MEP penetrations, and irregular exterior sheathing joints on job sites.
- **WHY:** Complex cuts and folded flaps in sheet house wraps inevitably leave micro-channels, reverse laps, and unsealed corners around penetrations and openings, creating chronic weak points for bulk water intrusion, air leakage, energy loss, and sheathing rot.
- **PROOF:** Matt Risinger ("Build Science 401: Passive House Roof Assembly - Episode 10"), contrasting error-prone "ninja level origami" house wraps with a monolithic liquid-flashing (FastFlash), joint/seam filler, and fluid-applied membrane (Cat 5) system. ([source](https://www.youtube.com/watch?v=HW1nknJfi7o))

### `ARCH-110` — passive_house_control_layer_continuity (`PRIMARY`)
- **DON'T:** DO NOT stop at sealing the exterior wall field while leaving interior transition seams, rough openings, and MEP penetrations untreated across the four control layers.
- **WHEN:** When building or renovating tight, high-performance or Passive House building envelopes where trades penetrate walls and roof-wall transitions.
- **WHY:** Water, air, vapor, and thermal control layers fail at discontinuities rather than flat wall fields; leaving interior transitions and trade penetrations unsealed breaks envelope airtightness, drives convective moisture transport into cavities, and degrades thermal performance.
- **PROOF:** Matt Risinger ("Build Science 401: Passive House Roof Assembly - Episode 10"), noting that continuity across wall fields, rough openings, penetrations, and interior/exterior transitions—including targeted interior air sealing—is the real field test. ([source](https://www.youtube.com/watch?v=HW1nknJfi7o))

### `ARCH-111` — passive_house_roof_detailing (`PRIMARY`)
- **DON'T:** DO NOT issue only 2D section drawings to field crews for complex Passive House vented roof-to-wall intersections with ventilation baffles and multi-layer wraps.
- **WHEN:** When detailing and framing coastal or high-exposure Passive House vented roof assemblies with continuous exterior control layers and intake baffles.
- **WHY:** 2D orthographic sections obscure how baffles, rafters, eaves, and air/thermal/water barriers intersect in three dimensions, forcing carpenters to guess layer order in the field and risking air-barrier breaks or blocked roof ventilation paths.
- **PROOF:** Matt Risinger and architect Steve Basic ("Build Science 401: Passive House Roof Assembly - Episode 10"), reviewing a 2010 coastal New England certified Passive House vented roof detail where switching from 2D to 3D drawings immediately clarified buildability for the builder. ([source](https://www.youtube.com/watch?v=HW1nknJfi7o))

### `ARCH-114` — manometer_environmental_drift (`PRIMARY`)
- **DON'T:** NEVER rely on an old single-port manometer zero baseline across changing ambient conditions without re-zeroing regularly.
- **WHEN:** When taking sequential low-pressure or Pascal-range static and room-balance readings with a single-port manometer instead of a live dual-port differential manometer.
- **WHY:** Single-port gauges compare the current reading against a past snapshot rather than live ambient pressure; barometric fluctuations and wind blowing against one side of a home continuously shift room pressures and skew fine measurements.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") explains that single-port probes compare against a historical zero while dual-port manometers reference live space pressure, making frequent re-zeroing critical as wind and barometric pressure shift. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-116` — pitot_tube_airflow_measurement (`PRIMARY`)
- **DON'T:** DO NOT call a static pressure probe a pitot tube or attempt to measure duct velocity airflow using a pitot tube with a standard service-truck manometer.
- **WHEN:** When selecting duct pressure probes and handheld manometers for residential HVAC service diagnostics versus specialized test-and-balance (TAB) work.
- **WHY:** A pitot tube is a tube-within-a-tube with both an end port and side ports to isolate velocity pressure (total minus static), which requires high-precision TAB manometers; standard field truck manometers lack the resolution to read velocity pressure reliably.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") emphasizes that technicians mislabel static tips as pitot tubes and never use real pitot tubes on standard residential service trucks because field utility manometers are not accurate enough to measure airflow velocity pressure. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-118` — static_probe_duct_board_access (`PRIMARY`)
- **DON'T:** DO NOT use an athletic ball-inflation needle to take static pressure measurements through thick fiberglass duct board.
- **WHEN:** When piercing plenums or trunks constructed from fiberglass duct board rather than thin sheet-metal equipment cabinets.
- **WHY:** Although a ball needle lets technicians drill a smaller hole when probing inside sheet-metal cabinets, the needle is too short to pass completely through thick duct board into the open airstream, invalidating the pressure reading.
- **PROOF:** HVAC School ("Static Pressure and Manometer Basics") notes that while ball needles work inside thin cabinets for minimal hole size, they cannot be used in duct board because they are not long enough. ([source](https://www.youtube.com/watch?v=Jp2pZydCp28))

### `ARCH-119` — total_external_static_pressure_commissioning (`PRIMARY`)
- **DON'T:** DO NOT assume a universal probe placement for Total External Static Pressure (TESP) when setting blower speeds without reading the unit's installation manual first.
- **WHEN:** When commissioning a new air handler or furnace and consulting manufacturer blower data charts to select blower speed taps.
- **WHY:** Manufacturers perform their factory TESP lab tests differently and place probes at different points relative to internal components; measuring TESP at a generic video-shown location and reading a mismatched blower table produces wrong CFM values and improper blower speed settings.
- **PROOF:** Jersey Mike HVAC ("Static Pressure: What It Is, Why It Matters, and How to Read It") stresses checking each installation manual's blower data charts before placing TESP probes because manufacturers do not all test TESP the exact same way. ([source](https://www.youtube.com/watch?v=G-QCKfQA530))

### `ARCH-120` — diagnostic_static_pressure_triage (`PRIMARY`)
- **DON'T:** DO NOT diagnose superheat, subcooling, motor amperage, temperature split, or humidity control issues without measuring system static pressure.
- **WHEN:** When troubleshooting comfort complaints, coil performance, blower amp draw, or noisy operation on any forced-air HVAC system.
- **WHY:** Duct bends, spiral flex-duct drag, dirty/restrictive filters, evaporator fins, and grilles all create fixed resistance against airflow; skipping static pressure hides the root airflow restriction that simultaneously distorts refrigerant superheat/subcooling, temperature differential, dehumidification, runtime, and blower power draw.
- **PROOF:** Jersey Mike HVAC ("Static Pressure: What It Is, Why It Matters, and How to Read It") links airflow, delta-T, motor amperage, uneven rooms, superheat, subcooling, humidity, runtime, efficiency, and noise back to static pressure, noting most technicians skip measuring it. ([source](https://www.youtube.com/watch?v=G-QCKfQA530))

### `ARCH-122` — evaporator_coil_access_spacer (`PRIMARY`)
- **DON'T:** DO NOT mount an evaporator coil directly flush onto a furnace cabinet without a spacer if there is no factory static-pressure test access.
- **WHEN:** When installing an A-coil above a residential gas furnace where technicians will later need post-blower static pressure measurements.
- **WHY:** Sitting the A-coil directly atop the furnace without a spacer leaves virtually no safe interstitial clearance to drill a post-blower static port, forcing service techs to risk drilling blindly into the heat exchanger or coil.
- **PROOF:** Corbett Lunsford of Home Performance ("Static Pressure Testing and Mapping Demonstration") notes that top-notch AC installers add a spacer beneath the A-coil so technicians have safe room to drill a static port without damaging internal equipment. ([source](https://www.youtube.com/watch?v=45gX7Jb60JM))

### `ARCH-124` — slab_rough_in_wall_schedule (`PRIMARY`)
- **DON'T:** DO NOT lay out under-slab drain and riser rough-ins solely from floor plan fixture dimensions without checking the wall schedule for 4-inch vs. 6-inch wall thickness and centerlines.
- **WHEN:** Starting a residential slab plumbing rough-in from architectural drawings before trenching and staking risers.
- **WHY:** Floor plans give fixture dimensions off walls without specifying whether walls are 4-inch or 6-inch framing; guessing wall thickness or centerlines puts vertical risers outside the framed cavity or leaves insufficient space inside a 4-inch wall, requiring concrete jackhammering after the slab is poured.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' stresses checking the wall schedule beyond the first floor plan to verify 4-in vs. 6-in wall thickness and centerlines before committing pipe placement. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-125` — sewer_main_routing (`PRIMARY`)
- **DON'T:** DO NOT route a house's main sewer exit under a front entryway or city sidewalk when an unobstructed path to the city tap exists on the side of the lot.
- **WHEN:** Laying out the underground main building sewer from the house foundation to the municipal tap during new construction rough-in.
- **WHY:** Crossing beneath a city sidewalk puts a section of the private sewer lateral under municipal concrete you have no control over; any future blockage, root intrusion, or pipe break there requires municipal permits, sidewalk demolition, and costly public concrete restoration.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' critiques routing the sewer line across a front entryway and likely city sidewalk, warning plumbers have no control over city sidewalks once covered. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-126` — sewer_tap_cleanout_access (`PRIMARY`)
- **DON'T:** DO NOT tie a building sewer into a city tap using directional bends without first bringing a straight cleanout riser up directly from the tap.
- **WHEN:** Connecting the main exterior sewer line to the city sewer tap before installing the combination or wye toward the house.
- **WHY:** Without a straight-shot cleanout directly above the tap connection, future service plumbers cannot push a sewer camera or cable straight down into the tap to inspect tap integrity or clear tree root intrusion at the city junction.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' explains coming up straight at the city tap with a cleanout before putting in the combination/Y to catch the main drain so a camera can inspect tap condition and root penetration. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-129` — exterior_hose_bibb_loops (`PRIMARY`)
- **DON'T:** DO NOT omit underground PEX water-line loops for exterior frost-proof hose bibbs on the front, side, and rear walls during slab rough-in.
- **WHEN:** Routing underground water distribution lines in a new slab-on-grade residential build prior to concrete placement.
- **WHY:** Once the concrete slab is poured and framing is closed, adding missing exterior hose bibbs requires opening finished interior walls or trenching new supply lines around the perimeter, leaving exposed walls without freeze-protected exterior water access.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How to Plumb a House | Rough In' flags missing frost-proof hose bibb loops on the front and back of the house while praising a side-wall loop, noting you want one on every side. ([source](https://www.youtube.com/watch?v=RcFUCDSP0lg))

### `ARCH-131` — cast_iron_oakum_sealing (`PRIMARY`)
- **DON'T:** DO NOT rely on poured molten lead to create the watertight seal in a cast-iron hub joint without first packing oiled oakum into the base of the hub.
- **WHEN:** Assembling a traditional lead-and-oakum cast-iron hub-and-spigot sewer joint.
- **WHY:** Molten lead only locks the joint mechanically; the oiled oakum rope is what swells upon wetting to form the actual watertight seal, so omitting or under-packing oakum guarantees persistent joint seepage once water flows.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' explicitly notes that lead does not seal the joint—packed oakum swells when wet to seal off the joint while lead locks it. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-132` — oakum_unstranding_and_iron_angle (`PRIMARY`)
- **DON'T:** DO NOT cram full-thickness braided oakum into a tight cast-iron hub in one wad or drive the yarning iron flat along the pipe wall.
- **WHEN:** Yarning oakum into a narrow annular space between a cast-iron spigot pipe and fitting hub.
- **WHY:** Unstranded thick oakum binds near the hub mouth before reaching the seat, while holding a yarning iron flat against the pipe or fitting punches holes through the fiber packing instead of wedging it solidly into the gap.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' demonstrates unstranding thick oakum into single strands and angling the yarning iron instead of holding it flat so he does not punch holes along the pipe or fitting. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-133` — cast_iron_hub_centering (`PRIMARY`)
- **DON'T:** NEVER pack oakum heavily on one side of a cast-iron hub before centering the spigot pipe and yarning evenly around the full circumference.
- **WHEN:** Starting the initial rounds of oakum packing in a horizontal or tight cast-iron hub joint.
- **WHY:** Over-driving oakum on one side shoves the cast-iron spigot hard against the opposite hub wall, pinching the annular clearance shut on one side so oakum and molten lead cannot fill uniformly and misaligning the pipe grade.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' warns to watch pipe centering while yarning because pushing too much oakum in on one side shoves the pipe over. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-134` — cast_iron_lead_depth_threshold (`PRIMARY`)
- **DON'T:** DO NOT pack oakum closer than 1 inch below the rim of a cast-iron hub before pouring molten lead.
- **WHEN:** Measuring and finishing the packed oakum depth with a marked yarning iron prior to setting the running rope.
- **WHY:** Leaving less than 1 inch of hub depth produces a lead ring too thin to withstand mechanical caulking; driving the caulking irons punches straight through the shallow lead into the oakum instead of compacting a rigid seal.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' marks his iron at 1 inch to verify oakum depth all around, explaining you need 1 inch of lead so caulking does not punch straight through it. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-137` — lead_joint_three_iron_caulking (`PRIMARY`)
- **DON'T:** DO NOT leave a poured cast-iron lead joint uncaulked after cooling; pack it sequentially with an inside iron, an outside iron, and a broad flat center iron.
- **WHEN:** Removing the running rope and trimming the pour triangle once a freshly poured horizontal lead joint has cooled.
- **WHY:** Molten lead shrinks away from the cast-iron walls as it cools; skipping inside-iron compression against the pipe, outside-iron compression against the hub, and center-iron flattening leaves annular shrinkage gaps that leak.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'How Plumbing USED to be Done' trims the pour triangle and caulks the joint in three passes—inside iron against the pipe, outside iron against the hub, and center flat iron down the middle. ([source](https://www.youtube.com/watch?v=RoRw2AoeluE))

### `ARCH-140` — water_heater_code_and_footprint (`PRIMARY`)
- **DON'T:** DO NOT buy a big-box replacement water heater or quote a straight swap without checking 2025–2026 county code legality and physical clearance in the utility space.
- **WHEN:** Preparing to replace an aging residential water heater located in a tight utility room, laundry room, attic, or garage.
- **WHY:** 2025–2026 code changes are phasing out legacy tank types so retail store units may be illegal to install in your county, and compliant replacement models often have larger footprints requiring structural remodeling of the utility enclosure.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'The 2026 Plumbing Code Trap Is Here' warns DIYers and homeowners that 2025–2026 code phase-outs make certain big-box units illegal in some counties and larger replacements may not fit existing utility rooms, laundry rooms, attics, or garages. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-142` — plumbing_permits_service_lines (`PRIMARY`)
- **DON'T:** NEVER pull a plumbing or kitchen remodel permit in an older neighborhood without first checking the municipal service-line inventory map for unknown or galvanized piping.
- **WHEN:** When quoting or starting a minor valve repair or kitchen remodel on an older home under EPA Lead and Copper Rule inventory mandates.
- **WHY:** Pulling the permit triggers a municipal map check; if the water service line is flagged as unknown or galvanized, the city can refuse to sign off on the remodel until the entire service line is excavated and replaced, turning a $500 valve fix into an unplanned $5,000 excavation job.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): warns that under EPA Lead and Copper Rule service-line inventories, pulling a kitchen remodel permit in an older neighborhood triggers forced full-line replacement when records show unknown or galvanized pipe. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-144` — water_heater_electrification_retrofit (`PRIMARY`)
- **DON'T:** DO NOT schedule a gas-to-heat-pump water heater replacement without pre-verifying 240V electrical capacity, mechanical room clearance, condensate drainage, and electrician scheduling.
- **WHEN:** When replacing a failed or aging atmospheric gas water heater in jurisdictions enforcing Department of Energy efficiency mandates toward heat pump units.
- **WHY:** Heat pump water heaters cost roughly double atmospheric gas units, require larger clearances and a condensate drain, and need a 240V circuit where only gas piping existed—leaving the homeowner taking cold showers for a week waiting on an electrician if uncoordinated.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): details how DOE efficiency standards push homeowners into heat pump water heaters requiring 240V power, extra space, and condensate drains, causing week-long hot-water outages if electrification is not prepped. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-145` — dwv_venting_code_compliance (`PRIMARY`)
- **DON'T:** NEVER enclose or conceal an air admittance valve (AAV) inside a finished wall cavity during a plumbing remodel or house flip.
- **WHEN:** When installing or modifying sink and fixture venting during residential remodels, flips, or pre-sale renovations.
- **WHY:** Inspectors actively target hidden AAVs tucked inside walls; what used to draw a minor fine a decade ago now draws an immediate red tag, causing real estate sales to collapse during inspection and forcing wall demolition to bring venting up to code.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): notes that inspectors in 2026 specifically look for air admittance valves hidden inside walls from recent flips/remodels and issue red tags that kill home sales. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-146` — dwv_trap_code_compliance (`PRIMARY`)
- **DON'T:** NEVER install or leave an S-trap under a sink—especially concealed behind remodel cabinetry—instead of a properly vented P-trap configuration.
- **WHEN:** When roughing in or inspecting under-sink drain piping during a kitchen or bathroom remodel or pre-sale inspection.
- **WHY:** Unvented S-traps left or hidden from prior flips are a primary inspection red-tag trigger in 2026, stalling property closings and forcing buyers or sellers to pay for invasive post-remodel drain and vent rework.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): identifies hidden S-traps under sinks from 2024 flips and remodels as a top code violation causing red tags and failed real estate deals. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-147` — plumbing_contractor_permitting (`PRIMARY`)
- **DON'T:** NEVER hire a contractor or proceed with remodel plumbing work on the pitch that "we don't need a permit" to save time or money.
- **WHEN:** When evaluating plumbing bids or planning a house flip, kitchen/bath remodel, or mechanical room upgrade.
- **WHY:** Unpermitted shortcuts like buried AAVs and S-traps are systematically flagged during resale inspections, turning what used to be minor fines into red tags that kill home sales and force the owner to pay for tear-out and permitted remediation later.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): warns against contractors claiming permits are unnecessary, noting unpermitted remodel violations are the number one reason home sales fall through under red-tag enforcement. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-151` — pier_and_beam_drain_remediation (`PRIMARY`)
- **DON'T:** DO NOT cut and raise a single sagging or flat drain section under a pier-and-beam house without verifying and adjusting the grade of adjacent connected runs.
- **WHEN:** When correcting an under-sloped or back-pitched crawlspace drain pipe section beneath a pier-and-beam home.
- **WHY:** Raising one pipe section changes the elevation transition into the downstream or upstream run, which can rob an adjacent section of fall or push it past 1/2 inch per foot—relocating the soft stoppage rather than fixing it.
- **PROOF:** Roger Wakefield Plumbing Education ("How to properly DIY a drain line"): cautions that fixing a bad grade under a pier-and-beam home often requires raising more than one section so adjusting one run does not create too much or too little fall in the connected section. ([source](https://www.youtube.com/watch?v=p7ZP2RVUm2Q))

### `ARCH-152` — drain_stoppage_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT assume a chronically slow or repeatedly clogging drain is caused by a pipe break or debris snag without checking pipe fall across the run with a grade level.
- **WHEN:** When troubleshooting recurring slow drainage or repeat soft stoppages in an accessible pier-and-beam or crawlspace plumbing system.
- **WHY:** Even completely clean, unbroken pipe with zero obstructions will repeatedly generate soft stoppages if any section sits at 1/16 inch per foot or steeper than 1/2 inch per foot, making snaking alone a temporary patch until the grade error is corrected.
- **PROOF:** Roger Wakefield Plumbing Education ("How to properly DIY a drain line"): explains that chronic slow drains and repeat soft stoppages occur in unbroken, unobstructed pipe whenever sections sit off-grade at 1/16" or 1/2" per foot. ([source](https://www.youtube.com/watch?v=p7ZP2RVUm2Q))

### `ARCH-030` — architectural_acoustics (`ENCYC`)
- **DON'T:** DO NOT leave hard sound-reflective surfaces untreated in speech-critical rooms or automatic-speech-recognition spaces when background noise is present.
- **WHEN:** Enclosed rooms where multiple surface reflections arrive within <50 ms (distinct from >=50–100 ms echoes) at frequency-dependent decay rates exceeding speech-activity targets
- **WHY:** Dense <50 ms reflections persist after each spoken syllable and combine with ambient noise to mask subsequent speech cues, crippling speech intelligibility (especially for hearing-aid users) and inducing ASR transcription failures.
- **PROOF:** Architectural acoustics speech-intelligibility failure for hearing-aid users and automatic speech recognition (ASR) error degradation under reverberation ([source](https://en.wikipedia.org/wiki/Reverberation))

### `ARCH-031` — architectural_acoustics (`ENCYC`)
- **DON'T:** DO NOT design listening rooms or position loudspeakers ignoring room dimensions and their divisors in the 20 Hz to 200 Hz band.
- **WHEN:** Loudspeaker excitation of an enclosed room at wavelengths matching room dimensions or integer divisors thereof between 20 Hz and 200 Hz
- **WHY:** Boundary reflections lock into fundamental dimensional resonances, severely skewing low- and low-mid-frequency response and preventing accurate sound reproduction.
- **PROOF:** Architectural room acoustics discrete modal resonance distortion in the 20–200 Hz band ([source](https://en.wikipedia.org/wiki/Room_modes))

### `ARCH-032` — building_envelope_glazing (`ENCYC`)
- **DON'T:** DO NOT glaze green or moisture-settling timber frames with large monolithic glass panes instead of small leaded lights.
- **WHEN:** Timber-framed structures undergoing differential settlement and frame warping as wood moisture content equilibrates.
- **WHY:** Large rigid glass panes cannot accommodate frame distortion and unequal settlement across their edges, whereas small leaded lights absorb movement across ductile lead joints without fracturing.
- **PROOF:** Traditional green oak-framed building practice employing small leaded lights rather than large panes to accept seasoning settlement. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-033` — hvac_microbiology (`ENCYC`)
- **DON'T:** DO NOT rule out a building's HVAC cooling tower or plumbing system as an outbreak source merely because cases show no person-to-person spread and symptoms lag exposure.
- **WHEN:** Clustered atypical pneumonia cases presenting 2–10 days post-occupancy without direct human-to-human transmission
- **WHY:** Legionella transmits via contaminated water mist rather than person-to-person contagion and has a 2–10 day incubation period, allowing an unmaintained cooling tower or water tank to keep infecting occupants before being traced.
- **PROOF:** 1976 American Legion convention Legionnaires' disease outbreak investigation ([source](https://en.wikipedia.org/wiki/Legionnaires%27_disease))

### `ARCH-034` — indoor_air_quality (`ENCYC`)
- **DON'T:** DO NOT rely solely on increasing outdoor-air dilution ventilation to control indoor air quality when outdoor air is polluted.
- **WHEN:** Outdoor ambient air contains elevated particulates, ozone, or chemical pollutants above indoor targets
- **WHY:** Without source control and dedicated air treatment such as filtration, high ventilation rates pull contaminated outdoor air directly into the occupied zone, deteriorating rather than improving indoor air quality.
- **PROOF:** Indoor Air Quality engineering & WHO pollution-control principles for outdoor-to-indoor contaminant infiltration ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-035` — indoor_air_quality (`ENCYC`)
- **DON'T:** DO NOT omit indoor moisture and mold remediation in residential buildings on the assumption that affluent construction prevents indoor biological contamination.
- **WHEN:** Multi-family residential apartments in humid climates with unaddressed moisture intrusion or inadequate air exchange
- **WHY:** Persistent dampness allows molds and allergens to colonize interior surfaces and aerosolize into indoor air, causing respiratory illness and sick-building complaints even in modern, affluent locales.
- **PROOF:** Riviera Beach, Florida apartment complex indoor mold outbreak causing illness in resident children ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-036` — indoor_air_quality (`ENCYC`)
- **DON'T:** NEVER operate ozone-generating office machines or install VOC-outgassing materials in spaces lacking dedicated local exhaust, adequate fresh-air intake, or sufficient MERV air filtration.
- **WHEN:** Occupied post-war or tightly sealed buildings housing office machines, light industrial chemicals, or outgassing construction materials with deficient ventilation/MERV filtration
- **WHY:** Unexhausted machine-generated ozone, VOCs, and chemical off-gassing accumulate indoors in proportion to poor air change, triggering time-dependent occupant symptoms (headache, eye/nose/throat irritation, fatigue, dizziness, nausea) that ease only when leaving the building.
- **PROOF:** 1984 World Health Organization (WHO) 484-page Indoor Air Quality / Sick Building Syndrome investigation & 1989 OED-documented SBS building outbreaks ([source](https://en.wikipedia.org/wiki/Sick_building_syndrome))

### `ARCH-037` — moisture_masonry_durability (`ENCYC`)
- **DON'T:** DO NOT dismiss recurring surface efflorescence on structural porous masonry as purely cosmetic staining without investigating internal material degradation.
- **WHEN:** Porous building elements exhibiting primary or secondary efflorescence coatings in moisture-exposed envelopes.
- **WHY:** Salt migration to the surface can reflect active dissolution and degradation of internal component materials, weakening structural integrity while progressive pore clogging primes the masonry for pressure-driven spalling.
- **PROOF:** Primary and secondary efflorescence structural weakness and masonry degradation mechanisms. ([source](https://en.wikipedia.org/wiki/Efflorescence))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `ARCH-051` — hvac_utility_benchmark_attribution (`PRIMARY`)
- **DON'T:** NEVER diagnose residential building envelope insulation or HVAC efficiency from an electric-only utility peer comparison graph in a gas-heated home.
- **WHEN:** When evaluating envelope or HVAC performance of a dual-fuel home (natural gas heating plus electric refrigerant-based A/C) using an electric utility's neighborhood kWh comparison across outdoor temperatures.
- **WHY:** Natural gas heating does not register on the electric meter, so below ~50°F the home records minimal kWh against neighbors who heat electrically, fabricating an illusion of superior winter efficiency; once outdoor temperatures exceed ~50°F and the electric A/C compressor runs, full cooling kWh appears on the meter, creating a sharp relative efficiency drop that gets misattributed to A/C failure or asymmetric heat transfer.
- **PROOF:** diy.SE question 242588 (+68 top answer): a homeowner's electric utility comparison graph beat efficient neighbors below ~50°F and looked increasingly inefficient above ~50°F, leading them to suspect one-directional insulation or faulty A/C, because their winter heating was natural gas and absent from the electric meter. ([source](https://diy.stackexchange.com/questions/242588/why-is-my-house-energy-efficient-only-in-winter))

### `ARCH-141` — unlicensed_handyman_water_heater_liability (`PRIMARY`)
- **DON'T:** NEVER hire an unlicensed handyman to skip code-required water heater safety parts like an expansion tank to save $300–$400 on a replacement.
- **WHEN:** Comparing quotes between a licensed plumber and a lower-priced handyman for a residential water heater swap.
- **WHY:** Skipping permitted code items with an unlicensed installer leaves dangerous pressure/scald hazards unmitigated and voids insurance/liability coverage if the water heater fails and causes property damage or injury.
- **PROOF:** Roger Wakefield (Roger Wakefield Plumbing Education) in 'The 2026 Plumbing Code Trap Is Here' warns homeowners not to let a handyman skip expansion tanks to save $300–$400 because if anything goes wrong, coverage is voided for not hiring a licensed plumber. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))

### `ARCH-143` — plumbing_client_expectations (`PRIMARY`)
- **DON'T:** DO NOT submit a repair or remodel permit on an older property before explicitly warning the homeowner about potential city-mandated service-line replacement costs.
- **WHEN:** When taking on permitted plumbing work in older neighborhoods where municipal service-line inventories may show unknown or galvanized pipes.
- **WHY:** If the municipality freezes sign-off and forces an unbudgeted $5,000 service-line excavation over a $500 valve repair, an unbriefed homeowner will blame the plumber when the backhoe arrives, destroying trust and creating payment disputes.
- **PROOF:** Roger Wakefield Plumbing Education ("The 2026 Plumbing Code Trap Is Here"): advises plumbers to educate clients on EPA service-line inventory triggers before pulling the permit so clients do not blame the plumber when excavation becomes mandatory. ([source](https://www.youtube.com/watch?v=lx_RAHKIeKA))
