# Electrical Engineering & Thermal (`141` constraints)

> Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (125)

### `EE-006` — emi_shielding_usb (`PRIMARY`)
- **DON'T:** DO NOT isolate a USB connector shield or couple it to shield/logic ground through a resistor or capacitor simply to block ground loops in standard USB hardware.
- **WHEN:** When terminating a USB connector shield on a PCB near the I/O connector section where shield ground ties to logic ground at a single point (or multiple points in an aperture-free solid metal enclosure).
- **WHY:** Effective cable shielding requires the lowest possible inductance/impedance path to shunt common-mode noise; inserting a resistor or capacitor forces high-frequency common-mode currents to divert through parasitic capacitance and radiate into the environment, nullifying the shield.
- **PROOF:** Top answer (35 upvotes) states there is 'rarely... a reasonable reason' to insert resistors or capacitors at the shield-to-ground connection because 'such tactics will prevent ground loops, but they will also rend your shielding all but ineffective' by forcing noise through parasitic capacitance. ([source](https://electronics.stackexchange.com/a/10778))

### `EE-007` — esd_ground_loops (`PRIMARY`)
- **DON'T:** DO NOT hard-ground a shielded cable (USB, Ethernet) to earth/circuit ground at both ends when one end is floating (e.g., battery laptop) and the other is mains-earth-referenced.
- **WHEN:** When interconnecting two systems via a shielded cable (USB, Ethernet) whose local 0 V or earth references can differ in potential.
- **WHY:** Because cable shields have very low DC resistance (e.g., 0.2 Ω), even a small 1 V potential difference between disagreeing ground references drives multi-ampere fault currents (1 V / 0.2 Ω = 5 A) through the shield and connected interface hardware, causing thermal or electrical damage.
- **PROOF:** Answer (29 upvotes) demonstrates that a 0.2 Ω shield path across a 1 V reference mismatch between a battery-powered laptop and mains-earthed equipment drives 5 A of damaging current where it should not flow. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-009` — ev_hv_propulsion_contactors (`PRIMARY`)
- **DON'T:** Do not deploy electrically activated high-voltage contact switches in an EV drive-motor power path without guarding against uncommanded opening during propulsion.
- **WHEN:** During active drive-motor energy transfer in 2022-2023 Lucid Air vehicles.
- **WHY:** Unexpected opening of the electrically activated contactors immediately interrupts high-voltage energy flow to the drive motors, shutting down the electric motors and causing sudden loss of drive power.
- **PROOF:** NHTSA Recall 23V110000 (Lucid Recall SR-23-01-0) on 2022-2023 Lucid Air vehicles where electrically activated contact switches transferring energy to drive motors may unexpectedly open. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V110000))

### `EE-010` — ev_iccu_12v_charging_architecture (`PRIMARY`)
- **DON'T:** Do not design or operate an EV electrical architecture in which damage to the Integrated Charging Control Unit (ICCU) halts 12-volt battery charging without protecting against sudden loss of propulsion.
- **WHEN:** During driving operation on 2022-2024 Kia EV6 vehicles when the ICCU becomes damaged and stops charging the 12V battery.
- **WHY:** Once the damaged ICCU ceases charging the 12-volt auxiliary battery, 12V bus depletion shuts down critical vehicle control systems and results in loss of drive power.
- **PROOF:** NHTSA Recall 24V200000 (Kia Recall SC302) on 2022-2024 Kia EV6 vehicles where ICCU damage stops 12-volt battery charging and causes loss of drive power. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V200000))

### `EE-011` — evse_thermal_protection (`PRIMARY`)
- **DON'T:** Never ship a portable 220V/240V EV charging cable capable of 100% charge current draw without an incorporated temperature sensor in the cable/plug.
- **WHEN:** Delivering continuous 100% charging current through a portable/compact 220V/240V EVSE cord into unmonitored home receptacles.
- **WHY:** Without an incorporated thermal sensor to throttle or cut off load on temperature rise, high-resistance heating in an under-rated home outlet or cable continues unchecked at 100% current until overheating causes a fire.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Using the industrial 220V/240V plug at 100% charge setting overheated home outlets or charging cables; Porsche's remedy replaces the cord with a 220V/240V cable incorporating a temperature sensor. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-014` — grounding (`PRIMARY`)
- **DON'T:** DO NOT connect CHASSIS_GND and digital SIGNAL_GND together directly on the PCB inside a metal enclosure.
- **WHEN:** PCBs with shielded I/O connectors (e.g., RJ45, RS232, USB) enclosed in a metal chassis where connector shields terminate on a peripheral CHASSIS_GND moat.
- **WHY:** Bonding CHASSIS_GND to SIGNAL_GND on the PCB injects external EMI/RFI and ESD transients from cable shields onto the digital ground plane. Keeping them isolated on the PCB and bonding each separately to the metal chassis (with connector shields touching the chassis or using an adjacent mounting screw) keeps interference and static discharge off the PCB.
- **PROOF:** Answer specifies: "signal GND is connected to the metal case using mounting holes. Chassis GND is connected to the metal case using mounting holes. Chassis GND and Signal GND are NOT connected together on the PCB, but instead use the metal case for that connection" so "any noise or static discharge would stay on the shield/chassis and never make it inside the box or onto the PCB." ([source](https://electronics.stackexchange.com/a/19564))

### `EE-015` — grounding (`PRIMARY`)
- **DON'T:** DO NOT leave AC mains neutral floating (unbonded from earth) in a distributed power system under the belief that it isolates users from electric shock.
- **WHEN:** Distributed AC mains power networks serving buildings and neighboring premises.
- **WHY:** In a real distributed system, unknown alternate paths back to the transformer (such as ground faults in neighboring systems) can still complete a circuit through a person touching active; furthermore, a floating neutral allows ground-path shorts to couple across in-house and neighboring premises unpredictably.
- **PROOF:** Answer states "With a floating system it is possible to have a short between both in-house and neighboring systems via the ground path... Turning a light on in your house can cause a light to go on in your neighbors house too" and "in a distributed power system... you have no way to know if there is some other path back to the transformer via a different route... you may be in danger of being electrocuted just as much as if your neutral was grounded." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-016` — grounding (`PRIMARY`)
- **DON'T:** DO NOT operate AC power distribution switchgear on an ungrounded/floating neutral system.
- **WHEN:** AC power transmission and distribution switchgear systems.
- **WHY:** Without an earth ground reference, static electricity accumulates until breakdown voltage is reached, triggering arcing inside switchgear that causes transmitted power loss, overheating, and fires.
- **PROOF:** Answer states: "Without a ground, static electricity will build up to the point where arcing will occur in the switchgear causing significant loss in transmitted power, overheating, fires etc." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-017` — grounding (`PRIMARY`)
- **DON'T:** DO NOT omit the earth-to-neutral return path on appliances with grounded metal chassis.
- **WHEN:** Mains-powered appliances with earth-grounded enclosures protected by fuses or circuit breakers.
- **WHY:** Fuses and breakers rely on high fault current to trip quickly; without a bonded low-impedance return path from ground back to neutral, an internal live-to-chassis short fails to produce predictable overcurrent tripping, leaving the chassis energized and endangering users.
- **PROOF:** Answer explains: "by giving ground a return path to neutral, a short to the grounded chassis of an appliance causes a predictable outcome in terms of a fuse or breaker response. This provides a great deal of preemptive protection to the user." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-018` — grounding (`PRIMARY`)
- **DON'T:** DO NOT expose standard transformer-isolated Ethernet ports (without a common ground) to common-mode voltage differences exceeding ~1500 V.
- **WHEN:** Interconnecting independently powered devices over standard 8P8C Ethernet links that lack a dedicated signal ground wire.
- **WHY:** Ethernet omits a common ground conductor by isolating both ends with transformers; common-mode potential differences beyond the transformers' ~1500 V isolation rating exceed their dielectric barrier.
- **PROOF:** Answer states: "Ethernet uses transformers on both sides. This way there is no need for common ground as long as the common mode voltage stays below 1500V generally. The isolation specification of the transformers." ([source](https://electronics.stackexchange.com/a/303310))

### `EE-019` — grounding (`PRIMARY`)
- **DON'T:** DO NOT float a benchtop oscilloscope (defeating its earth ground) to probe mains/wall-powered equipment.
- **WHEN:** Measuring waveforms on wall-powered units under test with a benchtop oscilloscope that has exposed BNC ground shells, probe ground clips, or auxiliary cables (such as RS-232 to a PC).
- **WHY:** Floating a large chassis puts hazardous potential on exposed BNC connectors and probe ground clips. Moreover, forgotten peripheral links like RS-232 to an earth-grounded PC silently re-ground the scope; attaching the probe clip to a non-earth DUT node immediately shorts it to earth and blows a fuse (or worse). Isolate the DUT with an isolation transformer or use a battery-powered handheld scope instead.
- **PROOF:** Answer warns floating a large scope "would include exposed ground on the BNC connectors and the probe ground clips" creating danger, and notes "a permanent RS-232 connection to my computer" means "The scope would actually not be floating. At best a fuse would pop when it is first connected to a wall powered unit under test in the wrong place." ([source](https://electronics.stackexchange.com/a/27076))

### `EE-020` — grounding (`PRIMARY`)
- **DON'T:** DO NOT attach an earth-referenced oscilloscope's ground clip to arbitrary nodes of a wall-powered circuit as if it were an isolated multimeter.
- **WHEN:** Probing AC wall-powered equipment using a standard earth-referenced benchtop oscilloscope.
- **WHY:** Unlike an isolated multimeter, the scope's ground clip clamps the probed node directly to earth ground, shorting any non-earth node or elevating other parts of the DUT to dangerous ground-referenced potentials.
- **PROOF:** Answer contrasts a "Grounded" multimeter with bench scopes, explaining "Once the scope is connected, it provides a ground reference to that part of the circuit so other parts could then be at high ground-referenced voltages, which could be dangerous" and warns against "placing the grounding clip incorrectly". ([source](https://electronics.stackexchange.com/a/27076))

### `EE-021` — hv_traction_battery_soc_and_replacement (`PRIMARY`)
- **DON'T:** Do not charge EVs affected by potential HV cell electrode misalignment above 80% state of charge before repair, and do not treat an 80% charge cap as a permanent substitute for replacing the high-voltage battery system assembly.
- **WHEN:** During interim charging and permanent repair of 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles under NHTSA Recall 26V431000.
- **WHY:** Limiting charge to 80% only mitigates interim risk, whereas the physical electrode misalignment inside the cells remains present until the entire high-voltage battery system assembly is replaced.
- **PROOF:** NHTSA Recall 26V431000 (Kia Recall SC375) instructing owners to limit charging to a maximum of 80% until dealers replace the high-voltage battery system assembly on 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V431000))

### `EE-032` — mosfet (`PRIMARY`)
- **DON'T:** NEVER leave a power MOSFET gate floating/unterminated (Rg = infinity) when drain-to-source voltage Vds can be applied or ramped.
- **WHEN:** Power MOSFETs (e.g., N-channel IRF510) during off-state intervals such as startup, when the gate driver is inactive and Vds ramps over milliseconds.
- **WHY:** Internal drain-gate capacitance Cgd and gate-source capacitance Cgs form a capacitive voltage divider; with no finite gate-to-source pulldown resistor Rg to bleed charge, rising Vds couples through Cgd onto the gate and elevates Vgs passively, risking unintended turn-on.
- **PROOF:** Answer models the FET with Cgd, Cgs, and pulldown Rg, noting "A voltage appears on the drain to source while Rg = infinity. This is a condition that should never occur in a real circuit" because the network forms "a simple capacitive divider with resistive pull down" that couples Vds onto Vgs. ([source](https://electronics.stackexchange.com/a/66555))

### `EE-033` — mosfet (`PRIMARY`)
- **DON'T:** NEVER allow a MOSFET's P-type body/substrate (including in 4-terminal MOSFETs) to sit at a higher voltage than its source or drain.
- **WHEN:** Operating or biasing any MOSFET (discrete or 4-terminal) across varying source and drain potentials.
- **WHY:** The P-doped body forms P-N junction diodes with both the source and drain; if body potential exceeds either terminal, that junction forward-biases and conducts unintended substrate current instead of maintaining channel isolation.
- **PROOF:** Answer diagrams the two P-N junctions in the substrate and states "one can see it's pretty important that the body is always at a lower voltage than the source or the drain. Otherwise, you forward-bias the diodes, and that's probably not what you wanted." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-034` — mosfet (`PRIMARY`)
- **DON'T:** NEVER short a MOSFET's body to its source through external package leads instead of directly on the silicon die (or leave the body unshorted under high drain current).
- **WHEN:** High-current MOSFET switching or CMOS operation where non-zero Rds(on) generates substantial channel voltage drop.
- **WHY:** A MOSFET contains a parasitic NPN BJT (and CMOS contains PNPN parasitic thyristors). High drain current across Rds(on) creates enough voltage drop to forward-bias the body-source junction, turning the device into a BJT or triggering CMOS latchup; external shorting leads introduce parasitic inductance and resistance that fail to firmly clamp the parasitic BJT's base-emitter junction.
- **PROOF:** Answer explains "If the drain current is high, then the voltage across the channel... can also be high, because R_DS(on) is non-zero. If it's high enough to forward-bias the body-source diode, you don't have a MOSFET anymore: you have a BJT" (and in CMOS, a "parasitic thyristor" causing "latchup"), adding that external shorting leads add "high parasitic inductance and resistance, making the 'holding off' of the parasitic BJT not so strong. Instead, you short them right at the die." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-035` — mosfet (`PRIMARY`)
- **DON'T:** DO NOT drive high-gate-capacitance power MOSFETs at high switching frequencies without high-current gate drivers or assume gate switching remains low-loss.
- **WHEN:** High-frequency switching of power MOSFETs (e.g., TO-220 packages) where gate capacitance is charged and dumped to GND every cycle.
- **WHY:** Repeatedly charging and discharging large gate capacitances requires momentary currents up to hundreds of mA (often needing +/-500 mA gate drivers). Dumping gate charge to GND dissipates energy as heat every cycle, and resistive power dissipation scales as P = I^2 * R, so doubling switching/drive current quadruples heat generation and erodes steady-state efficiency gains.
- **PROOF:** Answer states "MOSFETs start losing their efficiency gains the faster you switch them" because "discharging that tiny little charge to GND... is just dumping it and converting it into heat", noting "high gate capacitances can involve rather large (up to hundreds of mA, for example, for a TO-220-sized part) momentary... currents" requiring "+/-500mA" gate drivers and power loss scaling as "P = I^2 * R". ([source](https://electronics.stackexchange.com/a/527268))

### `EE-036` — mosfet (`PRIMARY`)
- **DON'T:** DO NOT drive a DC brush motor with a PWM frequency at or below the motor's first-order cutoff frequency fc = 1 / (2*pi*tau).
- **WHEN:** Speed control of a DC brush motor via fixed-voltage PWM (e.g., 24 V H-bridge) expecting linear speed response proportional to duty cycle.
- **WHY:** A DC motor acts as a first-order low-pass filter with cutoff fc = 1/(2*pi*tau). When PWM frequency is not above fc, the motor does not attenuate the square-wave switching harmonics into their DC average, preventing smooth linear speed response to duty cycle.
- **PROOF:** Answer models the motor as a low-pass filter "omega(s)/V(s) = K / (tau*s + 1)" with "f_c = 1 / (2*pi*tau)" and states "as long as your frequency is beyond the cutoff, your motor will only see the DC part or the average of the PWM signal and you will have a speed in concordance with the PWM duty cycle." ([source](https://electronics.stackexchange.com/a/242301))

### `EE-037` — motor_controller_overcurrent_protection (`PRIMARY`)
- **DON'T:** Do not deploy a front windshield wiper motor controller whose power stage lacks margin or protection against excessive electrical current draw.
- **WHEN:** During operation of high-load front windshield wiper drive electronics (such as on the 2024 Tesla Cybertruck) subject to excessive electrical current.
- **WHY:** Excessive electrical current destroys or disables the wiper motor controller, causing total windshield wiper failure that degrades driver visibility in inclement weather and increases crash risk.
- **PROOF:** NHTSA Recall 24V456000 (Tesla recall SB-24-17-006) recalled 2024 Tesla Cybertruck vehicles after excessive electrical current was found to cause front windshield wiper motor controller failure, requiring wiper motor replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V456000))

### `EE-038` — pcb-design (`PRIMARY`)
- **DON'T:** DO NOT place decoupling capacitors far from a digital IC's power and ground pins or route them through long leads/traces.
- **WHEN:** Bypassing digital ICs (such as LQFP100 MCUs) whose current draw changes abruptly over nanoseconds while fed by a main power supply whose regulation loop takes microseconds to tens of microseconds to respond.
- **WHY:** Power supply feeds have inductance and cannot react within nanoseconds. At the high frequencies generated by nanosecond current steps, inductance in long leads between the decoupling capacitor and the IC pins impedes rapid current delivery from the local capacitive reservoir before the main power supply catches up, causing transient rail droop.
- **PROOF:** Answer states a single-board power supply catches up in "a few microseconds (us) or tens of us" whereas digital chips change current draw "in only a few nanoseconds (ns)", so "the decoupling cap has to be close to the digital chip power and ground leads to do its job, else the inductance in those leads gets in the way of it delivering the extra current quickly before the main power feed can catch up." ([source](https://electronics.stackexchange.com/a/15143))

### `EE-039` — pcb_emi_grounding (`PRIMARY`)
- **DON'T:** DO NOT allow high-frequency return currents from a microcontroller and its crystal load capacitors to flow across the main PCB ground plane; tie the micro's ground pins and crystal-cap grounds locally on the top layer and connect to the main ground plane at only a single point.
- **WHEN:** During PCB layout of a clocked microcontroller and crystal oscillator circuit (e.g., 12 MHz) over a main ground plane.
- **WHY:** High-frequency harmonic currents from the microcontroller and crystal capacitors flowing across the main ground plane drive the plane itself as a center-fed patch antenna, radiating EMI across the board.
- **PROOF:** StackExchange top answer (40 upvotes) on 12 MHz crystal layout warns that letting MCU/crystal-cap high-frequency return currents flow across the main ground plane creates a 'center-fed patch antenna', solved by a local top-layer ground net with a single tie point. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-041` — pcb_power_integrity (`PRIMARY`)
- **DON'T:** DO NOT space apart the single-point power and ground feed entries into a high-frequency microcontroller island or omit a local ceramic bypass capacitor (e.g., 10 µF) straddling them on the microcontroller side.
- **WHEN:** When routing power and ground into an isolated local ground/power net feeding a high-frequency microcontroller.
- **WHY:** Separated feed points enlarge the high-frequency current loop and increase the patch-antenna drive level of escaping currents, whereas adjacent feed points shunted by an immediate local ceramic capacitor trap HF power-to-ground currents inside the local island.
- **PROOF:** Answer explicitly notes placing the two single feed points near each other with a ~10 µF ceramic capacitor immediately on the micro side provides a second-level HF shunt and reduces the patch-antenna drive level of escaping currents. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-042` — power_distribution_grids (`PRIMARY`)
- **DON'T:** Do NOT calculate extreme-event outage resilience metrics for power distribution grids from raw linear forced-line-outage counts without taking the logarithm of the outage data.
- **WHEN:** Quantifying electrical power distribution system resilience from utility forced-line-outage records across large extreme hazard events.
- **WHY:** Un-transformed forced line outage counts from large extreme events lack statistical stability across event magnitudes; taking the logarithm of the outage data is required to preserve statistical accuracy in the resulting resilience index (LENORI).
- **PROOF:** In "Measuring outage resilience in a distribution system with the number of outages in large events" (arXiv:2603.16832v2), the LENORI resilience index explicitly ensures statistical accuracy when measuring distribution-grid strength from utility outage data by taking the logarithm of forced line outage counts in large extreme events. ([source](http://arxiv.org/abs/2603.16832v2))

### `EE-043` — power_electronics_gate_drive (`PRIMARY`)
- **DON'T:** DO NOT drive a high-side N-channel MOSFET or low-side P-channel MOSFET with ground-referenced control signals, or let |V_GS| exceed the gate-oxide breakdown limit (±V_gsm).
- **WHEN:** When switching high-voltage DC rails (e.g., 400 V) using MOSFETs in high-side NMOS or low-side PMOS configurations.
- **WHY:** MOSFET conduction and oxide survival depend strictly on gate voltage relative to the source (V_GS between V_th and ±V_gsm); in high-side NMOS or low-side PMOS topologies the source sits near the switched rail, so ground-referenced gate signals either fail to reach V_th or exceed ±V_gsm across the thin gate oxide and destroy the transistor.
- **PROOF:** Answer (26 upvotes) notes gate-oxide thickness fixes a symmetric ±V_gsm destruction limit relative to the source, forcing high-side NMOS (Circuit 1) and low-side PMOS (Circuit 4) gates to ride ~400 V above ground (or 400 V below the 400 V rail), making low-side NMOS and high-side PMOS far safer to drive. ([source](https://electronics.stackexchange.com/a/18894))

### `EE-045` — power_electronics_mosfet (`PRIMARY`)
- **DON'T:** DO NOT equate MOSFET 'saturation' (V_DS > V_GS - V_TH) with a fully closed switch, or expect raising V_GS to increase load current once R_DS drops far below the series load resistance.
- **WHEN:** When switching a series-resistor-limited load (e.g., LED + R1) with an NMOS transistor and sweeping V_GS above V_TH.
- **WHY:** In MOSFET saturation (V_DS > V_GS - V_TH), the channel acts as a constant current source rather than a low-resistance switch; once gate overdrive drives R_DS much smaller than series load R1, the voltage divider R1 / (R1 + R_DS) drops virtually the entire rail across R1 (pulling V_DS near 0 V), so R1 fixes the current and further V_GS increases produce zero additional current.
- **PROOF:** Answer (37 upvotes) clarifies that MOSFET saturation behaves like a V_DS-independent current source, and in an LED + series resistor R1 circuit, once V_GS ≈ 4 V makes R_DS << R1, R1 drops ~10 V of the 12 V supply and caps current regardless of higher V_GS. ([source](https://electronics.stackexchange.com/a/18904))

### `EE-052` — residential_ev_outlet_ampacity (`PRIMARY`)
- **DON'T:** Never assume a residential 220V/240V outlet that physically mates with an industrial 220V/240V EVSE plug can safely sustain 100% EV charger current draw.
- **WHEN:** Plugging a portable 220V/240V EV charging system configured at the 100% charge setting into existing home power outlets.
- **WHY:** Mechanical plug compatibility does not guarantee continuous-duty thermal/ampacity capacity of the home branch circuit or receptacle; sustained 100% EVSE load overheats incapable outlets and cords to ignition risk.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Documents that when using the industrial 220V/240V plug at the 100% charge setting, some home power outlets are incapable of handling the required current, causing outlet or cable overheating. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-057` — traction_battery_module_integrity (`PRIMARY`)
- **DON'T:** Never leave high-voltage traction battery modules uninspected or unreplaced in service once module-level internal short-circuit susceptibility is identified.
- **WHEN:** Operating or servicing 2021-2023 Porsche Taycan vehicles equipped with suspect high-voltage battery modules.
- **WHY:** An internal short circuit inside a battery module bypasses pack-level external isolation and rapidly discharges cell energy at the fault site, creating an acute fire hazard that requires module-level inspection and replacement.
- **PROOF:** NHTSA Recall 23V840000 (Porsche recall APB5): 2021-2023 Porsche Taycan models (4S, GTS, Turbo, Turbo S, Cross Turismo, Sport Turismo) may experience a short circuit within HV battery modules, requiring dealer inspection and module replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V840000))

### `EE-061` — li_ion_low_temp_charge_lockout (`PRIMARY`)
- **DON'T:** NEVER deploy a lithium-ion battery pack or BMS without a hardware/firmware charge lockout below 0°C (32°F).
- **WHEN:** When designing Li-ion powered appliances or equipment used in unheated or freezing environments (RVs, vans, cabins, boats).
- **WHY:** Allowing charging below 0°C (32°F) causes irreversible lithium-ion cell damage, leading to an internal short circuit and a thermal runaway fire event; bypassing the pack with direct 12V power eliminates this risk.
- **PROOF:** CPSC Recall #27142 (CompoCloset S1 Dry Flush Sealing Toilets and S1 Adapter Kits), remediated with a 12V battery-bypass cable and replacement battery. ([source](https://www.cpsc.gov/Recalls/2027/CompoCloset-Recalls-Dry-Flush-Toilets-and-Adapter-Kits-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-Hazard))

### `EE-062` — coin_cell_child_resistant_packaging (`PRIMARY`)
- **DON'T:** NEVER distribute standalone 3V lithium button cell or coin batteries in non-child-resistant packaging or without Reese's Law warning labels.
- **WHEN:** When packaging and labeling replacement 3V lithium coin cells (such as CR1225 or CR1632) for consumer retail sale.
- **WHY:** Non-child-resistant blister or multi-packs and omitted Reese's Law warnings violate federal statute and allow young children to extract and swallow coin cells, which trigger internal chemical burns and death once lodged in tissue.
- **PROOF:** CPSC Recall #27145 (LiCB 3V lithium CR1225 5-pack and CR1632 dual 5-pack coin batteries). ([source](https://www.cpsc.gov/Recalls/2027/LiCB-Expands-Recall-of-Button-Cell-and-Coin-Batteries-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Federal-Statute-for-Child-Resistant-Packaging-of-Button-Cell-and-Coin-Batteries))

### `EE-063` — measurement_tool_button_cell_access (`PRIMARY`)
- **DON'T:** DO NOT exempt scientific, educational, or precision measurement instruments from Reese's Law button-cell compartment security and warnings.
- **WHEN:** When designing consumer-accessible digital timers, digital calipers, or battery-powered measurement tools using button or coin cells.
- **WHY:** Even non-toy instrumentation sold into consumer channels violates mandatory federal button-cell standards and Reese's Law if the battery compartment is easily opened by children and lacks required product/packaging warnings, risking ingestion, internal chemical burns, and death.
- **PROOF:** CPSC Recall #27138 (Arbor Scientific Digital Stopwatch Timers Model 52-3200 and Digital Calipers Model 01-1030). ([source](https://www.cpsc.gov/Recalls/2027/Arbor-Scientific-Recalls-Digital-Timers-and-Calipers-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Consumer-Products-with-Button-Cell-Batteries))

### `EE-064` — led_strip_coin_cell_access (`PRIMARY`)
- **DON'T:** NEVER integrate pre-installed CR2032 LED light strips into decorative consumer goods without secured coin-cell enclosures and Reese's Law warnings.
- **WHEN:** When embedding low-cost button/coin-cell powered LED light strips into novelty, party, or soft-goods consumer products.
- **WHY:** Unsecured coin-cell holders on decorative LED strips allow children to easily extract pre-installed CR2032 batteries, violating mandatory federal coin-battery safety standards and Reese's Law and creating a lethal internal chemical burn ingestion hazard.
- **PROOF:** CPSC Recall #27149 (There For You / OuMuaMua Luau Tiki Bar Banners with LED light strips and two pre-installed CR2032 batteries). ([source](https://www.cpsc.gov/Recalls/2027/There-For-You-Recalls-Light-Up-Party-Banners-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Consumer-Products-with-Coin-Batteries))

### `EE-065` — wet_appliance_cord_length (`PRIMARY`)
- **DON'T:** DO NOT ship corded wet-environment electric appliances such as pressure washers with an undersized power cord shorter than practical operating reach.
- **WHEN:** Designing or certifying corded wet-duty electric appliances (e.g., 1.2 GPM electric pressure washers with 20-foot hoses) intended for outdoor wet-surface operation.
- **WHY:** An inadequate-length integrated power cord encourages users to bridge the distance with an unsealed extension cord across wet work surfaces, creating exposed cord-to-cord junctions that cause electric shock and electrocution.
- **PROOF:** CPSC Recall #27084 (2026-11-12): QIOMALA 1.2 GPM electric pressure washers (model HWT12P) recalled for lacking an adequate-length power cord, encouraging extension cord use and posing shock and electrocution hazards. ([source](https://cpsc.gov/Recalls/2027/QIOMALA-Pressure-Washers-Recalled-Due-to-Serious-Risk-of-Injury-or-Death-from-Shock-and-Electrocution-Hazards))

### `EE-066` — immersion_heater_dry_fire_protection (`PRIMARY`)
- **DON'T:** NEVER deploy high-wattage (1500W) portable metal immersion water heaters without fail-safe liquid-immersion interlocks or dry-run thermal cutoffs.
- **WHEN:** Designing portable electric immersion water heaters (1500W class with plastic endcaps or collapsible buckets) where the element can be energized before full submersion or as water drains.
- **WHY:** Without full liquid immersion to absorb 1500W of thermal output, exposed portions of the metal heating element rapidly overheat and ignite the attached plastic endcap or surrounding collapsible bucket, creating an immediate fire hazard.
- **PROOF:** CPSC Recall #27013 (2026-10-01): Golden Resale / ZAREI Portable Camping Showers with 1500-watt metal immersion water heaters (black plastic endcap, 5-gallon collapsible bucket) recalled because the heaters ignite quickly when partially or completely out of water. ([source](https://www.cpsc.gov/Recalls/2027/Golden-Resale-Recalls-Portable-Camping-Showers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-Hazard))

### `EE-067` — button_cell_child_access_toys (`PRIMARY`)
- **DON'T:** NEVER use child-accessible or tool-free battery compartments for button cell or coin batteries in toy remote controls or light-up play products.
- **WHEN:** Designing children's toys, RC vehicle transmitters, or light-up costume accessories powered by button cell or coin batteries.
- **WHY:** Easily accessed button or coin cells can be extracted and swallowed by children, causing severe internal chemical burns and death upon mucosal contact, while directly violating the mandatory safety standard for toys.
- **PROOF:** CPSC Recall #27085 (2026-11-12): Kakgold 4WD Remote-Controlled Car Toys recalled for violating the mandatory standard for toys due to easily accessible button cell and lithium-ion batteries in the remote control (also CPSC Recall #27038 CIYTI Light-Up Princess Costumes). ([source](https://www.cpsc.gov/Recalls/2027/Kakgold-Recalls-4WD-Remote-Controlled-Car-Toys-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Toys))

### `EE-068` — button_cell_reeses_law_accessories (`PRIMARY`)
- **DON'T:** NEVER ship non-toy consumer hardware accessories containing button or coin cells without child-resistant enclosures and Reese's Law warnings on both product and packaging.
- **WHEN:** Bundling or manufacturing general utility consumer accessories (e.g., LED-light bicycle lock keys) that incorporate button cell or coin batteries.
- **WHY:** Even non-toy utility products are governed by the mandatory button/coin cell standard and Reese's Law; omitting secured compartments and mandatory product/packaging warnings exposes children to fatal internal chemical burns from ingestion and triggers statutory recalls.
- **PROOF:** CPSC Recall #27015 (2026-10-08): Giant Bicycle LED-light bike lock keys included with SureLock sets (manufactured after March 2023) recalled for child-accessible button cells and missing Reese's Law warnings on product and packaging. ([source](https://www.cpsc.gov/Recalls/2027/Giant-Bicycle-Recalls-LED-Light-Keys-Included-with-SureLock-Bike-Lock-Sets-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violates-Mandatory-Standard-for-Consumer-Products-with-Button-Cell-Batteries))

### `EE-069` — recalled_li_ion_disposal_streams (`PRIMARY`)
- **DON'T:** NEVER instruct or allow recalled lithium-ion battery packs or sealed Li-ion devices to be discarded in trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** Managing disposal instructions, reverse logistics, or end-of-life containment for lithium-ion battery packs or built-in Li-ion products recalled for overheating or fire hazards.
- **WHY:** Defective or recalled lithium-ion packs present a substantially higher fire risk than normal spent batteries and can ignite inside municipal waste compactors, general recycling streams, or unmonitored retail collection boxes, requiring pre-confirmed municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #27065 (2026-11-05): Bose S1 Pro / S1 Pro+ Lithium-Ion Battery Packs (7 reports of melting, smoke, or fire; 6 property damage) explicitly prohibit trash, curbside recycling, and retail battery recycling box disposal (also CPSC #27009 Gobi Heat and #27011 Kobayashi). ([source](https://www.cpsc.gov/Recalls/2027/Bose-Recalls-Lithium-Ion-Battery-Packs-for-S1-Pro-and-S1-Pro-Bluetooth-Speaker-Systems-Due-to-Risk-of-Injury-from-Fire-and-Overheating-Hazards-0))

### `EE-070` — luminaire_cord_internal_wiring_fault (`PRIMARY`)
- **DON'T:** NEVER route lamp cords or internal AC wiring in multi-bulb floor luminaires without verified insulation integrity and fault protection at plug-in and switch actuation.
- **WHEN:** Designing tall multi-socket AC floor lamps (63-inch three-globe assemblies) where line-voltage conductors pass through internal frame channels and switches.
- **WHY:** Insulation damage or conductor faults in the lamp cord or internal wiring produce immediate smoking, melting, sparking, and ignition when plugged in or switched on, transferring shock and burn hazards to users.
- **PROOF:** CPSC Recall #27007 (2026-10-01): Designs Direct Cupcakes and Cashmere Three-Light Floor Lamps (models 7927-OZ and 7927-OZ1) recalled after 11 incident reports, including two shock and burn injuries from cords or internal wiring smoking, melting, sparking, overheating, or igniting. ([source](https://cpsc.gov/Recalls/2027/Designs-Direct-Recalls-Cupcakes-and-Cashmere-Brand-Three-Light-Floor-Lamps-Due-to-Risk-of-Serious-Injury-from-Fire-and-Burn-Hazards))

### `EE-071` — etrike_rear_axle_retention (`PRIMARY`)
- **DON'T:** NEVER release 500W/48V electric tricycles using rear wheel axle assemblies lacking positive retention under motorized propulsion loads.
- **WHEN:** Designing rear-axle and wheel-retention hardware for 500-Watt, 48-Volt pedal-assist electric tricycles with 24-inch wheels.
- **WHY:** Inadequate rear axle assembly retention permits rear wheels to loosen and detach from the frame during riding, causing sudden structural loss of support and rider fall injuries.
- **PROOF:** CPSC Recall #27086 (2026-11-12): Huffy Buzz Bicycles Cerana T2 E-Trike (model E4004, 500W motor, 48V battery, 24-inch wheels) recalled after 12 reports of rear wheels loosening or separating from the frame, causing 3 sprain/bruising/abrasion injuries; remedied via replacement rear axle assemblies. ([source](https://www.cpsc.gov/Recalls/2027/Huffy-Recalls-Buzz-Bicycles-Cerana-T2-E-Trikes-Due-to-Risk-of-Serious-Injury-from-Fall-Hazard))

### `EE-072` — button_cell_enclosure_security (`PRIMARY`)
- **DON'T:** NEVER ship children's toys or wearable light-up novelties with button-cell battery compartments that children can easily open or access without a secured enclosure.
- **WHEN:** When designing, sourcing, or packaging battery-powered children's toys and light-up accessories powered by button or coin cells.
- **WHY:** Unsecured or easily opened battery compartments allow children to extract and swallow button-cell batteries, causing rapid internal chemical burns, serious injuries, or death while violating mandatory federal toy safety standards.
- **PROOF:** CPSC Recall #26799 (ABC Trading light-up tie 6502, headbands HD-10, and glasses L-508 recalled for violating the mandatory standard for toys due to easily accessible button cell compartments). ([source](https://cpsc.gov/Recalls/2026/ABC-Trading-Recalls-Light-Up-Childrens-Toys-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Toys))

### `EE-073` — coin_cell_regulatory_labeling (`PRIMARY`)
- **DON'T:** NEVER omit mandatory Reese's Law button-cell ingestion warning labels when embedding coin or button cells into non-toy consumer hardware.
- **WHEN:** When integrating button-cell or coin-cell batteries into non-toy consumer gear such as lit bicycle helmets or wearable accessories.
- **WHY:** Even outside the children's toy category, button-cell powered electronics lacking Reese's Law warning labels fail to alert caregivers to fatal internal chemical burn risks upon ingestion and violate federal safety mandates, triggering recalls.
- **PROOF:** CPSC Recall #26785 (Tongyang Cycling Basecamp bicycle helmet model HT-10 recalled in part because its embedded button cell battery lacked the warning labels required by Reese's Law). ([source](https://cpsc.gov/Recalls/2026/Tongyang-Cycling-Recalls-Basecamp-Bicycle-Helmets-Due-to-Risk-of-Serious-Injury-or-Death-from-Head-Injury-Violate-Mandatory-Standard-for-Bicycle-Helmets))

### `EE-074` — wearable_temple_thermal_throttling (`PRIMARY`)
- **DON'T:** NEVER ship head-worn smart glasses running continuous AI or media streaming workloads without firmware thermal throttling that limits temple skin-contact heat.
- **WHEN:** During extended continuous operation of AI translation, productivity, or media streaming on compact temple-mounted wearable electronics.
- **WHY:** Without active firmware power caps and thermal throttling (such as the V3.16 update remediation), sustained compute and radio power dissipation inside a narrow eyeglass temple sitting directly against the face and ear causes severe localized overheating and burn injuries.
- **PROOF:** CPSC Recall #26797 (INMO Air3 Smart Glasses model AIR3: 10 reports of left temple overheating during extended use, including burning sensations to the face and left ear; fixed via firmware update to V3.16). ([source](https://cpsc.gov/Recalls/2026/INMO-International-Technology-Limited-Recalls-INMO-Air3-Smart-Glasses-Due-to-Risk-of-Serious-Injury-or-Death-from-Burn-Hazard))

### `EE-075` — li_ion_charger_compatibility_protection (`PRIMARY`)
- **DON'T:** NEVER rely on the supplied USB charger alone to protect an internal lithium-ion battery against overheating when paired with an incompatible external power supply.
- **WHEN:** When designing USB-charged consumer devices incorporating internal lithium-ion batteries where users can plug in third-party chargers.
- **WHY:** Consumers routinely substitute arbitrary USB power adapters; if the device lacks onboard charge-controller input protection and compatibility negotiation, an incompatible charger drives the lithium-ion cell into thermal overheating, creating fire and burn hazards.
- **PROOF:** CPSC Recall #26798 (Love To Dream Portable Sleep Machine model LTD-SM23, date code 7W15TN, recalled because its Li-ion battery can overheat if connected to an incompatible charger). ([source](https://cpsc.gov/Recalls/2026/Love-To-Dream-Recalls-Portable-Sleep-Machines-Due-to-Risk-of-Injury-from-Fire-and-Burn-Hazards))

### `EE-076` — recalled_li_ion_disposal_isolation (`PRIMARY`)
- **DON'T:** NEVER instruct consumers or technicians to dispose of recalled, fire-prone lithium-ion power banks in household trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** When decommissioning, quarantining, or issuing end-of-life disposal guidance for recalled or explosion-prone lithium-ion battery packs.
- **WHY:** Recalled lithium-ion packs carry an elevated fire and explosion risk; mechanical compaction in trash/recycling streams or unisolated co-mingling in retail battery boxes can trigger violent cell ignition and catastrophic property fires, requiring pre-verified municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #26792 (NEWDERY power bank ZHX-PB22: 9 reports of exploding and igniting including a $2 million property-damage fire and 1 burn injury; CPSC explicitly prohibits trash, curbside, and retail battery recycling box disposal). ([source](https://cpsc.gov/Recalls/2026/NEWDERY-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Risk-of-Serious-Injury-Sold-on-Amazon))

### `EE-077` — li_ion_thermal_runaway_containment (`PRIMARY`)
- **DON'T:** NEVER leave suspect or recalled lithium-ion electronics connected to charging power or stored near combustible materials once overheating or cell ejection failures appear.
- **WHEN:** When field failures indicate lithium-ion batteries in portable consumer hardware can overheat, vent smoke, or eject cell material.
- **WHY:** Continued charging or proximity to flammable items turns an internal cell thermal event into an uncontained fire, as failing Li-ion packs can erupt with smoke, flame, and violently ejected hot battery material capable of igniting surrounding surfaces.
- **PROOF:** CPSC Recall #26731 (Cambridge Audio Yoyo (M) Portable Bluetooth Speakers: 4 incidents of fire, smoke, and ejection of battery material; remedy mandates immediate power disconnection, stopping charging, and storage away from combustibles). ([source](https://cpsc.gov/Recalls/2026/Audio-Partnership-Recalls-Cambridge-Audio-Yoyo-M-Portable-Bluetooth-Speakers-Due-to-Fire-Hazard))

### `EE-078` — appliance_protective_earth_retention (`PRIMARY`)
- **DON'T:** NEVER secure a heating element's protective grounding wire with a termination that can loosen or disconnect during assembly or thermal operation.
- **WHEN:** When routing and fastening protective earth (ground) conductors to heating elements in mains-powered electric grills or metal-bodied appliances.
- **WHY:** If the heating element's grounding wire disconnects, the appliance loses fault protection; any subsequent insulation fault between the live heater coil and accessible metal surfaces leaves the chassis energized without a low-impedance fault path, creating a severe electric shock hazard.
- **PROOF:** CPSC Recall #26773 (Char-Broil Bistro Pro Electric Grills, date codes 2510–2512: heating element grounding wire can disconnect and lose fault protection, fixed via screw and wrench repair kit). ([source](https://cpsc.gov/Recalls/2026/Char-Broil-Recalls-Bistro-Pro-Electric-Grills-Due-to-Risk-of-Electric-Shock))

### `EE-079` — flexible_resistive_heating_wire_fatigue (`PRIMARY`)
- **DON'T:** NEVER manufacture washable flexible heated textiles with internal resistive heating wires that can overheat into localized smoking, melting, or ignition hotspots.
- **WHEN:** When engineering flexible polyester heated blankets or heating pads with internal resistive heating wires subjected to folding and machine washing.
- **WHY:** Repeated flexing, bunching, and laundering stress internal resistive heating wires in polyester fabric; without fail-safe thermal limiting across the element, localized resistance spikes or wire faults drive extreme overheating, causing fabric melting, smoke, fire, and severe user burns.
- **PROOF:** CPSC Recall #26778 (JKMAX heated blankets and heating pads, models JKMAX-002/7284B/6284B/10090B/8490B: 577 reports of blankets smoking, melting, or burning due to overheating internal wire elements, causing 53 burn injuries). ([source](https://cpsc.gov/Recalls/2026/JKMAX-Recalls-Heated-Blankets-and-Heating-Pads-Due-to-Fire-and-Burn-Hazards))

### `EE-080` — wet_appliance_gfci_cord_length (`PRIMARY`)
- **DON'T:** NEVER ship mains-powered wet-area equipment such as electric pressure washers without an integral GFCI and a full-length power cord.
- **WHEN:** When specifying AC power cord assemblies and fault protection for portable outdoor or wet-environment motorized appliances.
- **WHY:** Providing a short power cord encourages users to attach unsealed extension cords across wet ground, while omitting an integral ground-fault circuit-interrupter (GFCI) removes fast ground-fault trip protection, exposing operators to fatal shock and electrocution hazards.
- **PROOF:** CPSC Recall #26779 (LANCHEZ 3.2 GPM electric pressure washer model KLC-BULL135C recalled for lacking both an integral GFCI and an adequate-length power cord). ([source](https://cpsc.gov/Recalls/2026/LANCHEZ-Pressure-Washers-Recalled-Due-to-Serious-Risk-of-Injury-or-Death-from-Shock-and-Electrocution-Hazards))

### `EE-081` — ir_heating_panel_short_circuit (`PRIMARY`)
- **DON'T:** NEVER install large-area infrared heating panels inside enclosed sauna chambers without fault-isolated electrical design preventing internal short circuits.
- **WHEN:** When designing or integrating infrared heating panels and kits for pre-configured or custom-built high-temperature sauna rooms.
- **WHY:** Internal short circuits in high-power infrared emitter panels operating inside enclosed cabin structures concentrate electrical fault energy into intense localized heating, causing panel melting, wood charring, and structural fire hazards.
- **PROOF:** CPSC Recall #26784 (Sauna360 infrared and hybrid saunas and IR kits, including Saunalogic, Infralogic, Carbonflex, and Tylö systems: 67 reports of overheating, melting, charring, or burning from short-circuiting IR panels). ([source](https://cpsc.gov/Recalls/2026/Sauna360-Recalls-Infrared-Saunas-Hybrid-Infrared-Saunas-and-Infrared-Kits-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards))

### `EE-082` — immersion_protection_alci_omission (`PRIMARY`)
- **DON'T:** NEVER sell or import corded bathroom heating tools such as hair dryer brushes without an integrated immersion protection device and thermal fire safeguards.
- **WHEN:** When designing or sourcing mains-powered handheld personal-care heating appliances (e.g., multi-heat hot air brushes) used near sinks or water.
- **WHY:** Without an integrated immersion protection device, dropping a plugged-in hair dryer brush into water creates an immediate lethal electrocution path regardless of switch state, and inadequate thermal/element protection additionally causes internal smoking and ignition during operation.
- **PROOF:** CPSC Recall #26750 (Junkins DHASUWT hair dryer brushes model XR-8801: violates federal regulations by lacking an integrated immersion protection device, alongside 10 reported incidents of smoking or catching fire). ([source](https://cpsc.gov/Recalls/2026/Junkins-Recalls-DHASUWT-Hair-Dryer-Brushes-Due-to-Risk-of-Serious-Injury-or-Death-from-Electrocution-and-Shock-Hazards-Violate-Federal-Regulations-Smoking-and-Fire-Hazards))

### `EE-083` — tube_amp_metal_base_electrocution (`PRIMARY`)
- **DON'T:** NEVER install or operate aftermarket metal-base vacuum tubes in vacuum-tube headphone amplifiers unless the socket and chassis circuit are engineered and verified to keep the exposed metal base isolated from live voltages.
- **WHEN:** When tube-rolling or servicing vacuum-tube audio amplifiers such as the AudioLineOut Studio Six (model ST6) originally supplied with non-electrified factory tubes.
- **WHY:** Replacing originally supplied vacuum tubes with aftermarket metal-base tubes in an unisolated socket/amplifier design allows the bare exterior metal base of the tube to become electrified, creating an exposed live conductor that poses a risk of serious injury or death from electrocution.
- **PROOF:** CPSC Recall #26720 (2026-08-27): AudioLineOut Studio Six Headphone Amplifiers (model ST6) ([source](https://cpsc.gov/Recalls/2026/AudioLineOut-Recalls-Studio-Six-Headphone-Amplifiers-Due-to-Risk-of-Serious-Injury-or-Death-from-Electrocution-Hazard))

### `EE-084` — wet_appliance_integral_gfci_omission (`PRIMARY`)
- **DON'T:** DO NOT design, sell, or operate corded electric pressure washers without both an integral ground-fault circuit-interrupter (GFCI) and an adequate-length power cord.
- **WHEN:** When engineering, sourcing, or operating mains-powered electric pressure washers (e.g., 2.5 GPM units with hoses and spray nozzles) used around water.
- **WHY:** Omitting an integral GFCI and an adequate-length power cord on corded high-pressure water equipment leaves the user unprotected against ground faults and wet-environment cord hazards during operation, posing a serious risk of injury or death from electric shock and electrocution.
- **PROOF:** CPSC Recall #26725 (YERYORK 2.5 GPM Electric Pressure Washer, Model YE-006) and CPSC Recall #26723 (Steelite Model AZ6041VC) ([source](https://cpsc.gov/Recalls/2026/Pressure-Washers-Recalled-Due-to-Serious-Risk-of-Injury-or-Death-from-Shock-and-Electrocution-Hazards-Sold-on-Amazon-by-YERYORK))

### `EE-085` — recalled_liion_battery_disposal_stream (`PRIMARY`)
- **DON'T:** NEVER discard recalled lithium-ion battery power banks in household trash, curbside/street-level general recycling bins, or standard retail and home-improvement used-battery recycling drop-off boxes.
- **WHEN:** When decommissioning or disposing of lithium-ion battery devices or wireless power banks subject to a thermal/fire safety recall (e.g., XO Poppy Power Trip model PYPBK5M).
- **WHY:** Recalled lithium-ion batteries can overheat and ignite and present a substantially greater fire risk than normal spent batteries; placing them in standard trash, general recycling, or retail battery collection boxes creates an uncontrolled ignition hazard, requiring advance confirmation with a municipal household hazardous waste (HHW) collection center.
- **PROOF:** CPSC Recall #26740 (2026-09-03): Truststone Group XO Poppy Power Trip Magnetic Wireless Power Banks (model PYPBK5M) ([source](https://cpsc.gov/Recalls/2026/Truststone-Group-Recalls-XO-Poppy-Power-Trip-Magnetic-Wireless-Power-Banks-Due-to-Fire-and-Burn-Hazards-Sold-Exclusively-at-TJX-and-Marshalls-Stores))

### `EE-086` — conduit_raceway_fill (`PRIMARY`)
- **DON'T:** NEVER exceed NEC Chapter 9 Table 1 conduit fill limits—53% for 1 conductor, 31% for 2 conductors, and 40% for more than 2 conductors (e.g., max 16 #12 THHN wires in 3/4-inch EMT per Annex C Table C.1).
- **WHEN:** Sizing EMT or other raceways and pulling bundled circuit conductors into a commercial panel or enclosure.
- **WHY:** Overfilling a raceway eliminates the 60% free air space needed to dissipate heat from current-carrying conductors, trapping heat that destroys insulation and damages wires during pulls while failing inspector measurement checks at conduit entries.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) and Electrician U (How to Master Commercial Panel Wiring, part 1) on NEC Chapter 9 Table 1 (53-31-40 rule) and Annex C Table C.1. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-088` — conductor_ampacity_termination (`PRIMARY`)
- **DON'T:** NEVER size THHN circuit conductors using the 90°C ampacity column; use the 60°C column for equipment rated 100A or less (or 14–1 AWG) and the 75°C column above 100A (or >1 AWG) unless terminals are listed and labeled higher.
- **WHEN:** Selecting THHN wire gauges for branch circuits or feeders landing on breakers, disconnects, or equipment terminals.
- **WHY:** Even though THHN insulation is rated 90°C, equipment terminals are limited to 60°C or 75°C per NEC 110.14(C); sizing from the 90°C column (valid for derating calculations only) overheats termination lugs beyond their thermal listing, creating a fire risk and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) detailing NEC 110.14(C) terminal temperature limits versus THHN 90°C insulation ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-089` — equipment_grounding_sizing (`PRIMARY`)
- **DON'T:** NEVER undersize an Equipment Grounding Conductor (EGC) below the minimum gauge required by NEC Table 250.122 for the circuit's overcurrent protective device rating.
- **WHEN:** Selecting and pulling equipment grounding conductors alongside circuit conductors for panels, motors, or metal enclosures.
- **WHY:** An undersized EGC lacks sufficient fault-current capacity to clear a ground fault rapidly; the breaker fails to trip on time, leaving metallic equipment frames dangerously energized and triggering automatic inspection rejection when compared against breaker ratings.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) explaining how undersized EGCs fail NEC Table 250.122 inspections and leave metal enclosures energized. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-090` — voltage_drop_grounding (`PRIMARY`)
- **DON'T:** NEVER upsize ungrounded circuit conductors for voltage drop without proportionally increasing the Equipment Grounding Conductor (EGC) gauge per NEC 250.122(B).
- **WHEN:** Increasing phase conductor wire sizes on long branch-circuit or feeder runs to compensate for voltage drop.
- **WHY:** Keeping the EGC at the original Table 250.122 size while upsizing phase wires creates excessive fault-loop impedance over the run, preventing adequate fault current from tripping the breaker fast enough and causing NEC 250.122(B) inspection failure.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 250.122(B) as a commonly missed field rule that fails inspections. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-091` — enclosure_box_fill (`PRIMARY`)
- **DON'T:** NEVER pack more conductors into a junction, outlet, or device box than permitted by the cubic-inch volume stamped inside the box under NEC 314.16.
- **WHEN:** Making up wire splices, pigtails, and devices inside outlet or junction boxes during rough-in or trim-out.
- **WHY:** Exceeding the box's stamped cubic-inch capacity forces conductors tightly against box walls, clamps, and device yokes, damaging wire insulation, trapping heat, creating an electrical fire hazard, and causing box rejection during inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) noting inspectors count conductors against the stamped cubic-inch volume per NEC 314.16. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-093` — overcurrent_protection_sizing (`PRIMARY`)
- **DON'T:** NEVER install an overcurrent protective device exceeding NEC 240.4(D) hard ceilings (such as the 30-amp maximum ceiling) on small copper conductors regardless of Table 310.16 ampacities.
- **WHEN:** Selecting circuit breaker sizes for small-gauge branch-circuit copper conductors inside a panelboard.
- **WHY:** NEC 240.4(D) sets strict maximum overcurrent ceilings regardless of higher 75°C or 90°C ampacity values in Table 310.16; oversizing the breaker relative to conductor gauge and terminal ratings permits dangerous overheating before tripping and fails panel inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) warning that NEC 240.4(D) imposes hard breaker ceilings (30A max) that override Table 310.16 ampacity ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-094` — cable_physical_protection (`PRIMARY`)
- **DON'T:** NEVER route cables through stud penetrations or parallel to framing within 1-1/4 inches of the framing edge without installing a steel nail plate at least 1/16 inch thick.
- **WHEN:** Boring wood or metal framing members and securing branch-circuit cables near wall faces during rough-in.
- **WHY:** Drywall screws, trim nails, or finish fasteners driven into the framing face easily puncture unprotected cables within 1-1/4 inches of the edge, causing concealed shorts, ground faults, or arcing fires inside finished walls and failing NEC 300.4 inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) highlighting NEC 300.4 missing nail plates at stud penetrations as a consistent inspection failure. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-095` — multiwire_branch_circuits (`PRIMARY`)
- **DON'T:** NEVER land the two hot conductors of a Multiwire Branch Circuit (MWBC) sharing a neutral onto the same phase leg in a panelboard.
- **WHEN:** Terminating two ungrounded conductors that share a common neutral onto breakers in a multi-phase panel.
- **WHY:** On opposite phases, the shared neutral carries only the difference between the two hot currents; when landed on the same phase, the neutral carries the additive combined current of both circuits simultaneously, severely overheating the neutral and creating a fire hazard.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) explaining how landing MWBC hots on the same phase overloads the shared neutral and causes fires. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-096` — multiwire_branch_circuits (`PRIMARY`)
- **DON'T:** NEVER terminate a Multiwire Branch Circuit (MWBC) with a shared neutral on separate single-pole breakers without a two-pole breaker or handle tie providing a common disconnecting means.
- **WHEN:** Installing or servicing shared-neutral multiwire branch circuits inside a distribution panelboard.
- **WHY:** Without a common disconnecting means per NEC 210.4(B), switching off one breaker leaves the companion hot energized and returning current on the shared neutral, creating an unexpected electrocution hazard when opening the neutral downstream and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) noting inspectors check every panel for shared neutrals lacking NEC 210.4(B) handle ties. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-097` — gfci_shock_protection (`PRIMARY`)
- **DON'T:** NEVER omit GFCI protection on dishwashers (NEC 422.5) or receptacles in bathrooms, kitchens, garages, outdoors, crawl spaces, unfinished basements, laundry areas, or within 6 feet of any sink (NEC 210.8).
- **WHEN:** Wiring branch circuits and receptacles in wet, damp, or sink-adjacent residential and commercial spaces under 2023+ NEC.
- **WHY:** Standard breakers do not trip on small leakage currents; without GFCI devices to detect a ~5 mA hot-to-neutral imbalance and shut off power in milliseconds, users face lethal shock hazards near grounded plumbing and wet surfaces, and the circuits fail inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) emphasizing expanded 2023 NEC 210.8 locations and NEC 422.5 dishwasher GFCI requirements. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-099` — underground_direct_burial (`PRIMARY`)
- **DON'T:** NEVER bury a conductor or cable assembly directly in the earth unless it is explicitly listed and rated for direct burial (such as USE underground service entrance conductor).
- **WHEN:** Installing underground branch circuits or feeders directly in a dirt trench without an approved underground conduit.
- **WHY:** Conductors lacking a direct-burial listing are not engineered to resist soil moisture, chemicals, and ground abrasion; burying non-rated wire degrades insulation over time, causing underground ground faults, energized soil hazards, and mandatory excavation upon inspection failure.
- **PROOF:** Electrician U (Underground Conduit Mistakes Every Electrician Should Avoid, part 1) explaining that every conductor and raceway has an environmental listing and only direct-burial-rated wire like USE can go straight into earth. ([source](https://www.youtube.com/watch?v=AGkeZOXJIQw))

### `EE-103` — dc_overcurrent_protection_sizing (`PRIMARY`)
- **DON'T:** DO NOT size your main DC battery fuse based on the battery's amp-hour capacity (e.g., putting a 200A fuse on a 200Ah battery).
- **WHEN:** Selecting the main overcurrent protection fuse for an off-grid solar LiFePO4 battery bank connected to an inverter or high-current charger.
- **WHY:** A fuse protects the DC cable from melting and catching fire, not the battery's energy capacity; sizing by Ah instead of (inverter_watts / 0.9 / battery_voltage) * 1.25 causes either nuisance trips or under-protected cables that turn red and ignite under sustained load.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): demonstrates that a 314Ah 12V LiFePO4 battery powering a 2,000W inverter draws 185A (2,000W / 0.9 / 12V) and requires a 250A fuse (185A * 1.25 rounded up), completely independent of its 314Ah rating. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-104` — dc_inverter_current_calculation (`PRIMARY`)
- **DON'T:** DO NOT use nominal or resting battery voltage (e.g., 12.8V) when calculating maximum inverter draw for fuse and cable sizing; use loaded sagged voltage (e.g., 12.0V).
- **WHEN:** Computing peak DC continuous current (inverter watts divided by efficiency and voltage) to size main battery fuses and conductors.
- **WHY:** Constant-power inverters pull higher amperage as battery terminal voltage drops under heavy load; using 12.8V nominal instead of 12.0V underestimates peak DC draw (e.g., 173.6A vs. 185A at 2,222W DC), risking undersized fuses and overheated conductors.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly uses 12V rather than 12.8V nominal in his 2,000W inverter calculation (2,222W / 12V = 185A) to account for voltage drop under load. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-105` — dc_fuse_voltage_rating (`PRIMARY`)
- **DON'T:** NEVER install 32V-rated automotive fuses (MIDI, MEGA, or ANL) on a 48V LiFePO4 battery system.
- **WHEN:** Protecting a nominal 48V LiFePO4 battery bank (which charges up to ~58V DC) against overcurrent or short-circuit faults.
- **WHY:** When circuit voltage exceeds a fuse's 32V DC arc-extinction rating, blowing the element does not guarantee circuit disconnection; the 48V–58V potential sustains an electrical arc across the blown gap, continuing to conduct fault current until cables melt and burn down vans, garages, or cabins.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): warns that standard 32V MIDI, MEGA, and ANL fuses fail to extinguish arcs on 48V banks—requiring 58V MRBF (small banks), 125V+ Class T, or NH00/NT00 fuses—and notes 32V fuses on 48V systems burn down vans, garages, and cabins. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-106` — lifepo4_short_circuit_interrupt_rating (`PRIMARY`)
- **DON'T:** DO NOT use a standard 32V MEGA fuse (2,000A interrupt rating) on high-capacity LiFePO4 banks whose dead-short current exceeds 2,000A (such as a 314Ah 12V bank).
- **WHEN:** Choosing fuse topology for low-internal-resistance LiFePO4 batteries where potential fault current approaches ~10x Ah capacity (or Vmax / internal resistance).
- **WHY:** LiFePO4 cells have milliohm internal resistance (e.g., 6.66 mΩ at 14.6V = 2,200A single-battery fault current, and far higher in parallel); exceeding the fuse's Short Circuit Current Interrupt Rating (ICC) turns the fuse into an arcing welding rod that keeps conducting until wires melt and catch fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): measures a 12V 314Ah LiFePO4 battery at 6.66 mΩ internal resistance (14.6V / 0.00666Ω = 2,200A fault current), disqualifying a 250A 32V MEGA fuse whose interrupt rating is capped at 2,000A. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-107` — lifepo4_bms_short_circuit_limits (`PRIMARY`)
- **DON'T:** NEVER rely on a LiFePO4 battery's internal BMS to interrupt a dead short circuit in place of an appropriately rated Class T, NH00, or MRBF fuse.
- **WHEN:** Designing primary short-circuit protection for single or multi-battery LiFePO4 banks capable of multi-thousand-amp fault currents.
- **WHY:** Relying on BMS MOSFET switching for short-circuit interruption is a marketing myth; instantaneous multi-thousand-amp fault currents from low-resistance LiFePO4 cells can overwhelm or weld solid-state BMS protection before disconnecting, leaving the short live and igniting cabling.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly rejects BMS short-circuit protection as 'marketing' after demonstrating 2,200A+ fault currents from a single 12V LiFePO4 battery. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-108` — dc_circuit_breaker_selection (`PRIMARY`)
- **DON'T:** NEVER use cheap automotive circuit breakers with red reset buttons for LiFePO4 battery overcurrent or short-circuit protection.
- **WHEN:** Selecting resettable DC circuit breakers instead of fuses on any 12V, 24V, or 48V LiFePO4 battery-to-inverter circuit.
- **WHY:** Inexpensive automotive resettable breakers have dangerously low short-circuit interrupt ratings and unreliable trip mechanisms; during a real LiFePO4 short circuit dumping thousands of amps, their internal contacts weld shut instead of opening, turning protection into useless 'decoration' while wiring burns.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): flags cheap red-reset-button automotive breakers as untrustworthy because low interrupt ratings cause them to weld shut under real short circuits. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-109` — dc_breaker_voltage_rating (`PRIMARY`)
- **DON'T:** NEVER install a DC circuit breaker rated for '48V max' (even from reputable brands like Blue Sea Systems) on a nominal 48V LiFePO4 battery bank.
- **WHEN:** Choosing a trusted marine/DC thermal-magnetic breaker for a 48V nominal (16S) LiFePO4 system.
- **WHY:** A nominal 48V LiFePO4 battery charges up to ~58V DC, exceeding a 48V-max breaker's rated voltage by ~10V; attempting to interrupt a fault above rated voltage risks sustained internal arcing and failure to clear the circuit, requiring a high-voltage DC MCCB (e.g., 500V DC / 25kA AIC) or Class T/NH00 fuse instead.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): specifically warns against using a Blue Sea Systems 48V-max breaker on a 48V LiFePO4 bank because charging hits ~58V above specification. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-111` — parallel_battery_fusing (`PRIMARY`)
- **DON'T:** DO NOT connect multiple LiFePO4 batteries in parallel using only one shared main fuse; NEVER omit an individual positive fuse on each parallel battery.
- **WHEN:** Wiring two or more LiFePO4 batteries in parallel onto a common busbar or inverter bank.
- **WHY:** Without a per-battery positive fuse, an internal short in one battery or its feeder cable causes every other healthy parallel battery to dump thousands of amps of combined fault current straight into that single shorted branch, bypassing any downstream main inverter fuse and causing catastrophic fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): recommends placing an individual fuse off each parallel battery's positive terminal so a single shorted battery or cable cannot short-circuit the rest of the bank. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-112` — dc_cable_ampacity_insulation (`PRIMARY`)
- **DON'T:** DO NOT size DC battery cables without verifying the conductor insulation's temperature rating (90°C PVC vs. 105°C welding cable vs. 200°C silicone) and ensuring cable ampacity exceeds the fuse rating.
- **WHEN:** Selecting wire gauge (AWG or mm²) between a LiFePO4 battery, its main fuse (e.g., 250A), and the inverter.
- **WHY:** Conductor ampacity depends heavily on insulation thermal limits: a 250A circuit requires 1/0 AWG (50 mm²) with 105°C synthetic rubber welding cable, whereas 90°C PVC insulation needs 4/0 AWG (120 mm²); picking 1/0 AWG PVC cable allows the conductor to overheat and melt before a 250A fuse blows.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): contrasts 1/0 AWG (50 mm²) 105°C welding cable against 4/0 AWG (120 mm²) 90°C PVC cable for the exact same 250A battery fuse. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-115` — lifepo4_bms_temperature_and_voltage_protection (`PRIMARY`)
- **DON'T:** NEVER charge LiFePO4 cells when they are below freezing/cold or operate LiFePO4 packs without a BMS enforcing cold-charge, over-voltage, and over-discharge cutoffs.
- **WHEN:** Charging, discharging, or assembling LiFePO4 battery packs in unheated spaces, winter environments, or DIY cell builds.
- **WHY:** Without active BMS cutoffs for cold temperatures, high voltage, and deep discharge, charging cold LiFePO4 cells or exceeding cell voltage limits causes instant irreversible cell death or rapid, permanent capacity collapse.
- **PROOF:** DIY Solar Power with Will Prowse ('The Rules of LiFePO4'): states directly that without a BMS protecting against over-discharge, overcharge, and charging when cold, LiFePO4 cells can be 'instantly dead or lose all their capacity very quickly.' ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-116` — lifepo4_storage_self_discharge (`PRIMARY`)
- **DON'T:** NEVER put a LiFePO4 battery into multi-month or multi-year storage at 0%–10% state of charge—store at ~50% SoC and top up every few months.
- **WHEN:** Storing backup or prepper LiFePO4 batteries unused in a closet, basement, or garage (especially in hot or tropical environments).
- **WHY:** Even after the BMS disconnects external loads at 0%, cells continue self-discharging at ~3% per month (rising to 5%–6% per month in hot climates); starting from 0%–10% SoC drains cells below 0% over months, permanently ruining the pack and risking internal cell shorting and gas venting.
- **PROOF:** DIY Solar Power with Will Prowse ('The Rules of LiFePO4'): identifies storing discharged LiFePO4 batteries as the #1 cause of BMS-protected battery death, citing 3%/month self-discharge (5–6% in tropics) causing permanent damage, shorted cells, and gas venting. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-117` — lifepo4_charge_cutoff_and_balancing (`PRIMARY`)
- **DON'T:** DO NOT cap LiFePO4 charging at 80%–90% SoC (or add active balancers instead of charging to 100%) out of fear of NMC/NCA-style high-voltage degradation.
- **WHEN:** Configuring solar charge controllers or inverter charge profiles and maintaining cell balance in a LiFePO4 bank.
- **WHY:** LiFePO4's iron-phosphate lattice tolerates 100% SoC at low solar C-rates without NMC/NCA-style degradation, whereas BMS passive dissipative balancers only activate when cells reach 100% SoC; stopping at 80%–90% starves the balancer, causes progressive cell imbalance, and wastes 20%–40% of usable capacity to inevitable calendar aging.
- **PROOF:** DIY Solar Power with Will Prowse ('The Rules of LiFePO4'): debunks the 80–90% NMC/NCA charge-cap myth and bolt-on active balancer obsession, explaining that charging to 100% triggers the BMS passive balancer (just like 100 kWh EV packs) and avoids losing 40% usable capacity to calendar fade. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-120` — inverter_dc_capacitor_precharge (`PRIMARY`)
- **DON'T:** NEVER connect an off-grid inverter above 1700–2000 W (or any 24 V / 48 V+ inverter) directly to a LiFePO4 battery bank without pre-charging its capacitors through a 25 W 30 Ω resistor.
- **WHEN:** When commissioning or reconnecting a high-wattage or higher-voltage (24 V, 48 V+) DC-to-AC inverter to a LiFePO4 battery bank.
- **WHY:** Empty inverter input capacitors draw a massive instantaneous inrush surge from low-impedance lithium cells that damages the battery BMS protection circuit and strikes a violent arc capable of vaporizing terminal metal into molten ejecta toward your eyes.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 1) displays a cratered, vaporized battery terminal destroyed by direct-connecting a 48 V 5 kW inverter without a 25 W 30 Ω pre-charge resistor. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-121` — inverter_capacitor_discharge (`PRIMARY`)
- **DON'T:** DO NOT dead-short a disconnected high-voltage inverter's negative lead onto its positive terminal to bleed capacitors; discharge it through a 30–50 Ω resistor instead.
- **WHEN:** When disconnecting a 24 V, 48 V, or higher-voltage inverter from a battery bank for maintenance, transport, or rewiring.
- **WHY:** Inverter DC bus capacitors retain significant stored electrical potential for weeks or months after disconnecting the battery; shorting the negative lead directly to positive creates a high-current arc that damages terminals and stresses internal components.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 2) demonstrates bleeding a disconnected inverter's negative lead onto its positive terminal through a 30 Ω (or 50 Ω) resistor so subsequent direct contact produces no spark. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-122` — battery_fuse_sizing_methodology (`PRIMARY`)
- **DON'T:** NEVER size a lithium battery main fuse to match the battery's amp-hour (Ah) capacity rating (such as putting a 200 A fuse on a 200 Ah battery).
- **WHEN:** When selecting overcurrent protection between a LiFePO4 battery bank and a DC-to-AC power inverter.
- **WHY:** A fuse protects the cable from overheating and catching fire rather than protecting battery capacity; sizing by Ah ignores actual inverter load current and wire ampacity, risking either nuisance trips or unprotected conductors melting during a fault.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 1) warns against the widespread error of pairing a 200 Ah battery with a 200 A fuse, sizing instead from the 2000 W inverter's actual DC current draw. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-124` — inverter_bundled_cable_ampacity (`PRIMARY`)
- **DON'T:** NEVER keep inverter-bundled 35 mm² (AWG 2, 175 A max) cables in service behind a 200–250 A fuse just because you currently only run a 1500 W appliance on a 2000 W inverter.
- **WHEN:** When installing a 2000 W 12 V inverter with factory-supplied 35 mm² (AWG 2) leads and a fuse rated for the inverter's full capacity.
- **WHY:** Over time an operator will draw the inverter's full 2000 W (~192 A DC); a 200–250 A fuse will not blow during prolonged 192 A operation, allowing current above the 175 A cable limit to overheat the 35 mm² wire, melt its insulation, and ignite a fire.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 2) notes that the Creabest 2000 W inverter includes 35 mm² (AWG 2) leads capped at 175 A, requiring an upgrade to 50 mm² (AWG 1, >250 A) whenever a 200 A or 250 A fuse is installed. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-125` — fuse_breaking_capacity_aic (`PRIMARY`)
- **DON'T:** NEVER choose a LiFePO4 battery fuse by amp rating and 32 V voltage rating alone while ignoring its short-circuit breaking (interrupting) capacity.
- **WHEN:** When choosing between AMI, MIDI, MEGA, AMG, or ANL fuse types for a low-impedance 12 V or 24 V lithium battery bank.
- **WHY:** Lithium batteries can discharge thousands of amps in a fraction of a second during a dead short; if a fuse's breaking capacity is too low, the arc bridges the melted element—turning the fuse into a welding rod that keeps conducting fault current and causes a fire.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", parts 2–3) describes low-breaking-capacity fuses turning into a "welding rod" under lithium short circuits and recommends ANL fuses (~6000 A breaking capacity, 2–3x higher than alternatives). ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-126` — cable_fuse_ampacity_hierarchy (`PRIMARY`)
- **DON'T:** NEVER install a cable whose continuous current rating is lower than the amp rating of the fuse protecting that circuit.
- **WHEN:** When pairing DC conductor gauges with overcurrent protection on any lithium battery-to-inverter or load branch.
- **WHY:** If the fuse rating exceeds the conductor's continuous ampacity, sustained overloads below the fuse trip threshold will overheat the conductor, melt its insulation, and start an electrical fire before the fuse ever interrupts the circuit.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 3) states as an absolute safety rule that cable ampacity must always exceed the fuse rating and advises oversizing cable gauge rather than risking fire. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-127` — bms_cutoff_vs_dedicated_fuse (`PRIMARY`)
- **DON'T:** DO NOT rely on cheap generic inline DC circuit breakers or the battery BMS's electronic cutoff as your primary high-energy short-circuit protection.
- **WHEN:** When designing primary short-circuit and fire protection for high-current 12 V–24 V LiFePO4 battery installations.
- **WHY:** BMS electronic cutoffs may react too slowly or fail under massive dead-short surges, while low-grade inline circuit breakers lack adequate interrupting capacity and fail to clear high-energy lithium faults safely before cables ignite.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 3) explicitly warns against trusting cheap inline circuit-breaker products or relying solely on BMS cutoff responsiveness instead of a high-breaking-capacity ANL fuse. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-128` — high_current_fault_switching (`PRIMARY`)
- **DON'T:** NEVER use standard relays or ordinary mechanical disconnect switches to close into or interrupt a dead short on a large lithium battery bank.
- **WHEN:** When switching under high-fault-energy conditions or performing dead-short fault testing on multi-kilowatt-hour LiFePO4 banks.
- **WHY:** Massive instantaneous fault current creates a sustained high-energy arc across relay or disconnect-switch contacts that immediately fries and destroys the switch hardware, creating severe arc-flash and blast hazards.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) reports that dead-short testing a 30 kWh bank fried both a relay and a disconnect switch, requiring a massive rope-actuated knife switch operated from a safe distance. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-129` — breaker_aic_welded_closed_failure (`PRIMARY`)
- **DON'T:** NEVER deploy a low-breaking-capacity (1,000–2,000 A AIC) 48 V DC breaker on a large LiFePO4 bank, and NEVER assume toggling its handle open actually cut power after a fault.
- **WHEN:** When selecting or inspecting 48 V DC overcurrent protection on multi-kWh lithium banks instead of 10,000–25,000 A MCCBs or Class T fuses.
- **WHY:** Fault currents exceeding a 1,000–2,000 A breaker's breaking capacity weld its internal contacts shut; manual open/close handle cycling appears functional while 300+ A continues flowing, heating the breaker past 310°F until it melts and ignites.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) demonstrated a 48 V low-AIC breaker welding closed during a dead short—passing 300 A regardless of handle position and exceeding 310°F on his thermal camera toward melting. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-130` — bms_impedance_vs_raw_cell_fault_current (`PRIMARY`)
- **DON'T:** DO NOT extrapolate fault current or protection behavior from a BMS-equipped battery to raw LiFePO4 cells, and DO NOT run cells or batteries lacking overcurrent protection without external fuses.
- **WHEN:** When sizing short-circuit protection for DIY raw prismatic LiFePO4 packs or drop-in batteries whose BMS lacks overcurrent trip.
- **WHY:** A BMS adds substantial series resistance that throttles peak dead-short current; raw cells lack that resistance and unleash dramatically higher fault currents, while a battery with only over-temperature protection fails to clear dead shorts and sustains thermal damage.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) showed a 12 V battery lacking overcurrent protection failed to trip a dead short and hit over-temperature failure, whereas raw 12 V cells bypassed BMS impedance to deliver vastly higher fault current. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-131` — breaker_mechanical_trip_indication (`PRIMARY`)
- **DON'T:** DO NOT rely on a breaker's external reset arm position alone to diagnose whether a circuit tripped or cleared during a 300 A+ DC fault.
- **WHEN:** When testing, troubleshooting, or resetting DC circuit breakers on lithium battery systems after an overcurrent or short-circuit event.
- **WHY:** Marginal or stressed DC breakers can fail to trip consistently on a first 300 A surge or open their internal contacts without flipping out the external reset lever, creating deceptive circuit-state readings during live fault recovery.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) observed one breaker fail to trip on its initial 300 A test before tripping on retry, and another breaker disconnect current internally while its reset arm failed to flip out. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-132` — dc_overcurrent_fusing (`PRIMARY`)
- **DON'T:** DO NOT use knockoff or uncertified 150 A AMG/DC fuses to protect high-current lithium battery circuits.
- **WHEN:** When selecting overcurrent protection for 12 V to 48 V LiFePO4 battery banks that can sustain hundreds of amps.
- **WHY:** In live overload testing, a knockoff 150 A AMG fuse carried 300 A continuous (200% of rating) without tripping, only opening on a dead short—allowing wiring to overheat and melt insulation before the fuse clears.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") tested a knockoff 150 A AMG fuse at 300 A continuous and found it would not trip, only opening under a full dead short. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-133` — lifepo4_bms_fault_recovery (`PRIMARY`)
- **DON'T:** NEVER assume a BMS-protected lithium battery bank is safely de-energized just because dead-shorted terminal voltage drops below 1 V.
- **WHEN:** Immediately after an overcurrent or dead-short fault trips a parallel BMS-protected LiFePO4 battery bank.
- **WHY:** Electronic BMS overcurrent protection interrupts the fault faster than thermal breakers, dropping bus voltage below 1 V, then automatically resets and re-energizes the bank after a few seconds—creating an unexpected live-bus re-arc and electrocution hazard.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted an 88 kWh bank, measured below 1 V after BMS shutdown, and observed the batteries beep, auto-reset, and restore bus voltage a few seconds later. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-134` — lifepo4_bms_thermal_breaker_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT simply reset a tripped battery thermal breaker and keep running a BMS-protected lithium battery as if nothing failed.
- **WHEN:** When an external or onboard thermal breaker trips on a BMS-protected lithium battery after a short-circuit or overcurrent event.
- **WHY:** The electronic BMS acts much faster than a thermal breaker during a fault; if the slower thermal breaker actually tripped, it indicates the BMS likely failed welded in a closed position and can no longer protect the cells, requiring full battery replacement.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") observed during 88 kWh short-circuit testing that the BMS tripped first while the thermal breaker stayed closed, noting a tripped thermal breaker means the BMS failed closed and the battery must be replaced. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-135` — high_current_dc_switching_safety (`PRIMARY`)
- **DON'T:** NEVER engage or break a high-capacity lithium battery dead short directly with an unenclosed mechanical knife switch.
- **WHEN:** When switching or fault-testing high-amperage LiFePO4 battery banks capable of millisecond multi-thousand-amp surges.
- **WHY:** Even if a series breaker is expected to trip first, the massive initial current surge and DC arc at the knife switch contacts will violently blow up the switch and spray molten or vaporized copper shrapnel in every direction.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") warned against using a knife switch to close a raw-cell 48 V short circuit even with a series breaker, noting the switch would blow up and throw copper everywhere. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-136` — raw_lifepo4_cell_fault_current (`PRIMARY`)
- **DON'T:** NEVER treat a raw-cell 48 V lithium battery bank without a BMS as having the same fault-current ceiling as a BMS-protected bank.
- **WHEN:** When building, fusing, or testing custom 48 V raw-cell LiFePO4 packs instead of prebuilt BMS-integrated modules.
- **WHY:** Raw LiFePO4 cells have minimal internal impedance and can instantaneously dump thousands of amps into a short circuit, whereas small BMS MOSFETs and supply conductors choke fault current—creating extreme arc-flash and vaporized-copper blast hazards on raw-cell banks.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") contrasted BMS-limited 30 kWh and 88 kWh banks with a raw-cell 48 V battery, noting raw cells output thousands of amps that cannot be pushed through a small BMS and refusing to stand near a raw-cell dead short. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-137` — dc_fuse_coordination_wire_heating (`PRIMARY`)
- **DON'T:** DO NOT assume small supply cables or a 30 kWh BMS-limited bank will trip high-capacity DC fuses before sustaining an uncontrolled arc.
- **WHEN:** When coordinating high-breaking-capacity fuses (such as 500 V, 20,000 A rated fuses) on BMS-protected battery banks with small conductors.
- **WHY:** Small supply conductors rapidly heat up under fault current, raising their electrical resistance and throttling the current below the fuse's multi-second trip threshold—allowing a dangerous sustained arc without ever blowing the fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted a 30 kWh BMS-protected bank across test fuses and produced a sustained hot arc without tripping the fuses because heating wires increased resistance and limited current. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-139` — lithium_bank_arc_flash_testing (`PRIMARY`)
- **DON'T:** NEVER conduct dead-short testing on large (e.g., 88 kWh) lithium banks without an inline backup breaker and physical blast shielding.
- **WHEN:** When load-testing or intentionally shorting multi-module 48 V / 88 kWh LiFePO4 battery banks.
- **WHY:** Even with BMS protection, the first-millisecond surge across paralleled 200 A batteries can produce an explosive shockwave and throw vaporized copper everywhere if the BMS fails or delays, requiring both a series backup breaker and a steel barrier between the operator and bank.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") installed a series backup breaker and operated from outside the building behind a steel wall to mitigate shockwave and vaporized-copper hazards on the 88 kWh dead short. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-140` — dc_thermal_breaker_response_time (`PRIMARY`)
- **DON'T:** DO NOT rely on slow thermal circuit breakers to protect lithium batteries against fast dead-short surges when electronic BMS protection is bypassed or absent.
- **WHEN:** When designing primary short-circuit protection for lithium battery systems subject to rapid high-current fault surges.
- **WHY:** Thermal breakers rely on heat accumulation and react far slower than solid-state BMS protection; during a dead short, they fail to trip before the BMS cuts out or before destructive arcing and downstream heating occur.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") demonstrated during 88 kWh short-circuit tests that the battery thermal breakers failed to trip while the electronic BMS reacted far faster to interrupt the fault. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-141` — parallel_bms_short_circuit_behavior (`PRIMARY`)
- **DON'T:** DO NOT assume scaling a BMS-protected bank from 30 kWh to 88 kWh guarantees higher sustained fault current to clear an upstream fuse.
- **WHEN:** When sizing main bank fuses across paralleled BMS-protected lithium batteries (e.g., comparing 30 kWh vs. 88 kWh banks).
- **WHY:** Paralleled BMS units on an 88 kWh bank can detect the dead short simultaneously and shut down faster than a smaller 30 kWh bank—producing an even smaller arc and failing to deliver the multi-second current required to trip a 500 V / 20,000 A fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") found the 88 kWh dead short produced a smaller arc than the 30 kWh bank and still left high-AIC breakers untripped because all parallel BMS units detected the fault and shut off simultaneously. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-001` — aerospace_radhard_electronics (`ENCYC`)
- **DON'T:** NEVER deploy standard un-hardened CMOS ICs in space or very high-altitude environments without radiation hardening against single-event latch-up (SEL).
- **WHEN:** Spacecraft, high-altitude avionics, or ionizing-radiation environments containing cosmic-ray heavy ions or solar protons.
- **WHY:** An ionizing particle strike creates a single-event upset that injects enough charge to trigger the parasitic PNPN thyristor, latching a self-sustaining short circuit that cannot clear without a power cycle and can burn out the chip.
- **PROOF:** "Another common cause of latch-ups is ionizing radiation which makes this a significant issue in electronic products designed for space (or very high-altitude) applications. A single-event latch-up is a latch-up caused by a single-event upset, typically heavy ions or protons from cosmic rays or solar flares." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-002` — analog_rf_stability (`ENCYC`)
- **DON'T:** DO NOT leave unintended feedback paths in RF, audio, or analog amplifying stages where loop gain and phase shift satisfy self-sustaining oscillation conditions.
- **WHEN:** RF, audio, and analog amplifier stages with parasitic coupling and high high-frequency gain.
- **WHY:** Unintentional feedback with sufficient gain and phase shift turns the amplifier into an oscillator, causing nonlinear distortion of desired signals, radiated/conducted EMI, wasted power, and destructive heating capable of damaging connected loads such as speakers.
- **PROOF:** "Parasitic oscillation is an unintended self-sustaining oscillation in an electronic circuit, typically caused by unintentional feedback combined with sufficient gain and phase shift in an amplifying device... The oscillations waste power and may cause undesirable heating. For example, an audio power amplifier that goes into parasitic oscillation may generate enough power to damage connected speakers." ([source](https://en.wikipedia.org/wiki/Parasitic_oscillation))

### `EE-003` — digital_clock_domain_crossing (`ENCYC`)
- **DON'T:** DO NOT sample asynchronous signals or signals crossing independent clock domains directly into synchronous logic without synchronizers (or arbiters in self-timed logic), nor violate flip-flop setup and hold times.
- **WHEN:** Asynchronous inputs, multi-clock-domain interfaces, or synchronous flip-flops operated near setup/hold boundaries.
- **WHY:** Sampling during a transition traps the bistable element in an unstable equilibrium (Buridan's ass) at a forbidden intermediate voltage/current level for an unbounded resolution time, causing downstream gates to interpret inconsistent logic levels and glitch.
- **PROOF:** "In metastable states, the circuit may be unable to settle into a stable '0' or '1' logic level within the time required... Metastable states are inherent features of asynchronous digital systems, and of systems with more than one independent clock domain... avoidable in fully synchronous systems when the input setup and hold time requirements on flip-flops are satisfied." ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `EE-004` — digital_signal_integrity (`ENCYC`)
- **DON'T:** DO NOT allow parasitic oscillation to occur on logic transitions in digital circuits driving edge-sensitive downstream stages.
- **WHEN:** Digital logic gates undergoing switching transitions while driving counters or other edge-triggered sequential stages.
- **WHY:** Self-sustaining oscillation superimposed on a logic transition crosses switching thresholds repeatedly, causing downstream edge-sensitive logic such as counters to register multiple spurious clock/trigger pulses instead of one transition.
- **PROOF:** "In digital circuits, parasitic oscillations may only occur on particular logic transitions and may result in erratic operation of subsequent stages; for example, a counter stage may see many spurious pulses and count erratically." ([source](https://en.wikipedia.org/wiki/Parasitic_oscillation))

### `EE-005` — electromagnetics_power_transmission (`ENCYC`)
- **DON'T:** DO NOT use thick solid conductors sized solely by DC cross-section for high-frequency AC, RF, or long-distance AC power transmission instead of litz wire, tubular conductors, or HVDC.
- **WHEN:** High-frequency AC/RF windings and transmission lines, or large-diameter 50–60 Hz AC power conductors.
- **WHY:** Changing magnetic fields induce opposing eddy currents that push current exponentially to the outer skin depth, leaving the conductor core carrying negligible current and sharply increasing effective AC resistance and copper loss/weight.
- **PROOF:** "It is caused by opposing eddy currents induced by the changing magnetic field resulting from the alternating current... Skin effect reduces the effective cross-section of the conductor and thus increases its effective resistance. At 60 Hz in copper, skin depth is about 8.5 mm. At high frequencies, skin depth becomes much smaller." ([source](https://en.wikipedia.org/wiki/Skin_effect))

### `EE-008` — esd_reliability_safety (`ENCYC`)
- **DON'T:** DO NOT omit worker grounding, antistatic shielding, or humidity control in electronics handling areas, nor assume ESD is harmless when no spark is seen or heard.
- **WHEN:** During manufacturing, testing, or handling of integrated circuits and solid-state electronics, or in environments with flammable gas, fuel vapor, or coal dust.
- **WHY:** Visible air breakdown requires ~4 MV/m, so invisible and silent sub-spark discharges still easily exceed solid-state IC breakdown limits to cause permanent latent or catastrophic failure—or ignite explosive gas, vapor, and dust atmospheres.
- **PROOF:** Wikipedia Electrostatic discharge notes air sparks require >~4 million V/m, while 'less dramatic forms, which may be neither seen nor heard, yet still be large enough to cause damage to sensitive electronic devices' permanently destroy ICs unless mitigated via EPAs, grounding, antistatic gear, and humidity control. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `EE-012` — fluid_machinery_materials (`ENCYC`)
- **DON'T:** DO NOT allow local static fluid pressure on high-velocity wet surfaces (propeller suction sides, pump impellers) to fall below the liquid's vapor pressure upstream of a higher-pressure zone.
- **WHEN:** In hydraulic pumps, marine propellers, valves, or liquid-cooling loops where fluid acceleration drops static pressure near solid boundaries.
- **WHY:** Sub-vapor-pressure zones nucleate vapor bubbles that violently collapse when convected into higher-pressure regions; repeated shock-wave implosions near rigid surfaces drive cyclic surface fatigue, pitting, and structural erosion.
- **PROOF:** Wikipedia Cavitation documents that vapor cavities nucleated where static pressure falls below vapor pressure implode upon entering higher-pressure (lower-velocity) zones, generating localized shock waves that inflict cyclic stress and surface-fatigue wear on nearby hard surfaces. ([source](https://en.wikipedia.org/wiki/Cavitation))

### `EE-013` — grid_monitoring_race_conditions (`ENCYC`)
- **DON'T:** NEVER ship unsynchronized race conditions in real-time electric power transmission monitoring and alarm software.
- **WHEN:** When operating real-time grid telemetry and alarm software (such as General Electric Energy's XA/21) responsible for surfacing local power transmission outages.
- **WHY:** A race condition in the monitoring software can cause a local outage event to go undetected, preventing operator intervention until the disturbance cascades into a wide-area blackout.
- **PROOF:** Northeast blackout of 2003: triggered by a local outage that went undetected due to a race condition in General Electric Energy's XA/21 monitoring software. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `EE-022` — ic_reliability_cmos (`ENCYC`)
- **DON'T:** NEVER allow voltage on an input or output pin of a CMOS/MOSFET digital IC to exceed a supply rail by more than one diode drop (including from ESD or voltage spikes).
- **WHEN:** Digital ICs built with complementary PMOS/NMOS output drivers exposed to I/O overvoltage spikes, rail transients, or ESD.
- **WHY:** Exceeding the rail by >1 diode drop forward-biases the parasitic PNPN thyristor formed by adjacent PMOS and NMOS structures, locking both parasitic transistors into mutual saturation as a low-impedance rail-to-rail short that persists until power-down or overcurrent destruction.
- **PROOF:** "A common cause of latch-up is a positive or negative voltage spike on an input or output pin of a digital chip that exceeds the rail voltage by more than a diode drop... triggering a parasitic structure... equivalent to a thyristor (or SCR), a PNPN structure... They both keep each other in saturation... until a power-down." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-023` — ic_reliability_physics (`ENCYC`)
- **DON'T:** DO NOT exceed safe DC current-density limits in scaled-down microelectronic metal interconnects.
- **WHEN:** In integrated circuits and fine-pitch microelectronic traces carrying sustained high DC current densities, especially at smaller process nodes.
- **WHY:** High-density electron flow imparts momentum to metal ions, driving gradual mass transport along the conductor; shrinking trace cross-sections amplify current density and accelerate open/short failures from displaced metal.
- **PROOF:** Wikipedia Electromigration explains that high direct current densities cause momentum transfer from conducting electrons to diffusing metal atoms, transporting conductor material—an effect whose severity increases as IC feature sizes shrink. ([source](https://en.wikipedia.org/wiki/Electromigration))

### `EE-024` — manufacturing_metallurgy (`ENCYC`)
- **DON'T:** NEVER weld susceptible steels with damp welding rods or perform poorly controlled electroplating without controlling surface atomic hydrogen ingress.
- **WHEN:** Fabricating, welding, acid-etching, or electroplating steels and susceptible alloys that retain fabrication residual stresses.
- **WHY:** Electrochemical plating reactions or moisture contacting molten weld metal generate atomic hydrogen directly at the metal surface, where it dissolves quickly at room temperature and combines with residual stress to trigger hydrogen-induced cracking.
- **PROOF:** "Hydrogen can also be introduced during manufacturing by the presence of moisture during welding or while the metal is molten. The most common causes of failure in practice are poorly controlled electroplating or damp welding rods." ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `EE-025` — manufacturing_stress_relief (`ENCYC`)
- **DON'T:** DO NOT leave un-annealed cold-working residual stresses or high crevice stress concentrations in metal alloys intended for mildly corrosive service environments.
- **WHEN:** Cold-worked, tightly assembled, or crevice-loaded alloy hardware exposed to chemical process environments.
- **WHY:** Locked-in fabrication or assembly tensile stress supplies the mechanical driving force needed for trace corrosive species to nucleate and propagate stress-corrosion cracks prematurely without external overload.
- **PROOF:** "The stresses can be the result of the crevice loads due to stress concentration, or can be caused by the type of assembly or residual stresses from fabrication (e.g. cold working); the residual stresses can be relieved by annealing or other surface treatments." ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-026` — materials_corrosion_mechanics (`ENCYC`)
- **DON'T:** NEVER rely on bright, uncorroded surface appearance to rule out structural failure in tensile-stressed metal alloys exposed to chemically specific environments, especially at elevated temperatures.
- **WHEN:** Normally ductile alloys carrying tensile stress in chemical process or service environments containing trace alloy-specific active agents, particularly at elevated temperature.
- **WHY:** Stress corrosion cracking attacks selectively along stress paths with minimal uniform surface corrosion, hiding dense networks of rapidly propagating microscopic cracks beneath a shiny surface until sudden brittle rupture occurs.
- **PROOF:** "The chemical environment that causes SCC for a given alloy is often one which is only mildly corrosive to the metal. Hence, metal parts with severe SCC can appear bright and shiny, while being filled with microscopic cracks... only very small concentrations of certain highly active chemicals are needed to produce catastrophic cracking" ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-027` — materials_electrochemistry (`ENCYC`)
- **DON'T:** NEVER place dissimilar metals in direct electrical contact when both can be bridged by an electrolyte without electrical isolation or corrosion mitigation.
- **WHEN:** Bimetallic joints, fasteners, busbars, or housings exposed to moisture, condensation, or conductive fluids.
- **WHY:** The two metals plus the electrolyte form a galvanic electrochemical cell, driving anodic dissolution of the more active metal just as in a single-use battery cell.
- **PROOF:** Galvanic corrosion occurs when "one metal corrodes when it is in electrical contact with another, different metal, and both are in the presence of an electrolyte." ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `EE-028` — materials_fatigue_testing (`ENCYC`)
- **DON'T:** DO NOT predict variable-amplitude fatigue crack-growth life solely from constant-amplitude long-crack coupon averages when short cracks or underloads occur.
- **WHEN:** When projecting component crack-growth lifetime from constant-amplitude coupon fatigue data under variable service load spectra.
- **WHY:** Short cracks and intermittent underload cycles accelerate crack propagation significantly faster than constant-amplitude long-crack averages predict, yielding non-conservative lifetime estimates and premature fracture.
- **PROOF:** Wikipedia Fatigue explicitly warns that crack-growth rates differ significantly from constant-amplitude coupon test averages due to 'the increased rate of crack growth associated with short cracks or after the application of an underload.' ([source](https://en.wikipedia.org/wiki/Fatigue_%28material%29))

### `EE-029` — materials_structural_fatigue (`ENCYC`)
- **DON'T:** DO NOT assume a cyclically loaded component is safe from fracture simply because stresses stay well below static yield strength, or leave stress concentrations (holes, interfaces) unmitigated.
- **WHEN:** In metals, composites, plastics, or ceramics subjected to repeated cyclic mechanical loading over thousands of cycles.
- **WHY:** Local stress concentrations nucleate microscopic cracks at stresses far below bulk yield; each load cycle advances the crack until its stress intensity factor exceeds fracture toughness, triggering sudden brittle-appearing fracture without prior yielding.
- **PROOF:** Wikipedia Fatigue states: 'The stress values that cause fatigue damage are typically much less than the yield strength of the material,' with microscopic cracks initiating at holes, persistent slip bands, grain boundaries, or composite interfaces and growing until exceeding fracture toughness. ([source](https://en.wikipedia.org/wiki/Fatigue_%28material%29))

### `EE-030` — materials_thermal_mechanics (`ENCYC`)
- **DON'T:** DO NOT design high-temperature or long-duration load-bearing components solely against short-term yield strength without accounting for time-dependent creep deformation.
- **WHEN:** When metals operate under sustained mechanical stress near a high fraction of their melting point (e.g., turbine blades), or when polymers experience persistent stress or stacked/rolled storage.
- **WHY:** Time-dependent creep/cold flow slowly accumulates plastic strain even strictly below yield strength, accelerating with temperature; over long service exposures, dimensional growth violates tight clearances (e.g., blade-to-casing contact) or fuses stacked polymer films.
- **PROOF:** Wikipedia Creep documents that persistent sub-yield stresses at elevated temperature (or in plastics as cold flow) accumulate strain over time—causing e.g. turbine blades to creep into casing contact and fail, or stacked plastic sheets to stick together without blocking agents. ([source](https://en.wikipedia.org/wiki/Creep_%28deformation%29))

### `EE-031` — metallurgy_structural_integrity (`ENCYC`)
- **DON'T:** DO NOT subject stressed high-strength steels (or Fe, Ni, Ti, Co, or Pd alloys) near room temperature (< 150 °C) to atomic hydrogen sources such as acid pickling, aqueous corrosion, or cathodic protection.
- **WHEN:** High-strength steel or susceptible alloy parts under applied or residual tensile stress at low strain rates around ambient temperature.
- **WHY:** Small atomic hydrogen rapidly permeates the metal lattice and lowers the critical stress required for crack initiation and propagation, causing sudden brittle fracture well below normal ductile limits.
- **PROOF:** "Hydrogen embrittlement is maximised at around room temperature in steels, and most metals are relatively immune to hydrogen embrittlement at temperatures above 150 °C. Hydrogen embrittlement requires the presence of both atomic ('diffusible') hydrogen and a mechanical stress to induce crack growth... higher-strength steels are more susceptible" ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `EE-040` — pcb_grounding_emc (`ENCYC`)
- **DON'T:** DO NOT tie vulnerable single-ended signal circuits to multiple distinct ground points instead of referencing them to a single ground point or using differential signaling.
- **WHEN:** Audio, video, and computer interconnects or multi-node circuits referencing a shared ground return path.
- **WHY:** Current flowing between ground points (including current induced by electromagnetic induction in the closed loop) creates an I*R voltage drop, shifting the local ground reference potential and injecting hum, noise, and interference into single-ended signals.
- **PROOF:** A ground loop occurs when "enough current is flowing in the connection between the two ground points to produce a voltage drop and cause the two points to be at different potentials... ensuring that all vulnerable signal circuits are referenced to one point as ground." ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `EE-044` — power_electronics_inductive_switching (`ENCYC`)
- **DON'T:** NEVER switch off or abruptly reduce supply current to an inductive load without a parallel flyback (freewheeling) diode or equivalent voltage-clamping path across the inductor.
- **WHEN:** Switch-controlled inductive loads, switching power supplies, and inverters during turn-off transitions.
- **WHY:** Interrupting inductor current forces an extreme voltage transient across the inductive load as magnetic energy resists instantaneous current drop, overstressing switches and circuit nodes unless shunted by a flyback diode.
- **PROOF:** "A flyback diode (also called freewheeling diode) is any diode connected across an inductor used to eliminate flyback, which is the sudden voltage spike seen across an inductive load when its supply current is suddenly reduced or interrupted." ([source](https://en.wikipedia.org/wiki/Flyback_diode))

### `EE-046` — power_grid_operations (`ENCYC`)
- **DON'T:** DO NOT delay requesting import/load reduction while parallel transmission corridors carry redistributed overload current inside a short stability window.
- **WHEN:** Following an automatic N-1 trip of a heavily loaded cross-border or regional high-voltage AC tie-line (e.g., 400 kV).
- **WHY:** Power diverted onto parallel interconnect paths can exceed their continuous rating with only a brief thermal/stability grace period (~15 minutes); spending minutes troubleshooting before shedding load leaves insufficient time to execute demand cuts, triggering cascading trips and total grid collapse.
- **PROOF:** In the 2003 Italy blackout, after the 400 kV Lukmanier line tripped, redistributed current overloaded parallel French lines that could hold stably for ~15 min; waiting 10 min before requesting GRTN load reduction (which took another 10 min) exceeded the window and blacked out 56 million people across Italy for 12 hours. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-047` — power_grid_protection (`ENCYC`)
- **DON'T:** DO NOT attempt repeated re-energization of a tripped high-voltage AC tie-line once a large phase angle difference has developed across the open circuit.
- **WHEN:** Immediately after a major AC transmission corridor trips off-line while power continues flowing through longer/higher-impedance parallel paths.
- **WHY:** Diverted current across parallel corridors creates an angular phase separation across the open breaker; closing onto a large phase difference is physically impossible/blocked, so futile re-close attempts waste irrecoverable minutes before parallel lines cascade-trip.
- **PROOF:** Wikipedia 2003 Italy blackout documents that the Swiss operator repeatedly tried to re-energize the 400 kV Lukmanier line, 'which was impossible because a large phase difference had developed across the line,' burning 10 minutes of the 15-minute parallel-line overload grace period. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-048` — power_grid_resilience (`ENCYC`)
- **DON'T:** DO NOT skip cold-weather winterization on natural gas power plants and fuel-supply infrastructure in temperate regional power grids.
- **WHEN:** In cost-optimized or deregulated regional grids located in mild climates (e.g., ERCOT in Texas) exposed to rare multi-day sub-freezing winter storms.
- **WHY:** Deregulation cost-cutting on contingency preparation leaves gas plants and fuel infrastructure unprotected against freezing; simultaneous cold-weather heating demand spikes and >5x larger natural gas supply collapses rapidly exhaust spinning reserves and push the grid to black-start failure.
- **PROOF:** In the February 2021 Texas power crisis, un-winterized natural gas production dropped >5x more than wind turbines during Winter Storm Uri, leaving 4.5M+ homes/businesses without power, causing >=246 deaths and >=$26.5B in damages, and bringing ERCOT 4 minutes 37 seconds from complete grid collapse. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `EE-049` — power_protection_design (`ENCYC`)
- **DON'T:** DO NOT select fuses or circuit breakers solely from steady-state full-load current ratings for AC motors, transformers, or power converters with input capacitance.
- **WHEN:** Switch-on energization of inductive machines, transformers, or capacitive-input power supplies.
- **WHY:** Initial magnetizing or capacitor-charging surge currents exceed steady-state current by multiple times for several cycles, causing fast steady-state-sized protection to nuisance-trip on normal startup if inrush tolerance is ignored.
- **PROOF:** "Alternating-current electric motors and transformers may draw several times their normal full-load current when first energized, for a few cycles... Power converters also often have inrush currents much higher than their steady-state currents, due to the charging current of the input capacitance." ([source](https://en.wikipedia.org/wiki/Inrush_current))

### `EE-050` — power_safety_grounding (`ENCYC`)
- **DON'T:** NEVER remove safety earth ground connections from equipment as a shortcut to eliminate a ground loop.
- **WHEN:** Troubleshooting hum or ground-loop noise on mains-powered audio, video, or instrumentation hardware.
- **WHY:** Cutting the earth conductor breaks the loop current path but simultaneously strips away the protective fault-current path, leaving exposed conductive parts unsafe under insulation or wiring faults.
- **PROOF:** "The removal of ground connections to equipment in an effort to eliminate ground loops will also eliminate the protection the safety ground connection is intended to provide." ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `EE-051` — power_sequencing_digital (`ENCYC`)
- **DON'T:** DO NOT sequence multi-rail systems such that active data lines drive a digital IC whose power supply rails have not yet reached nominal voltage.
- **WHEN:** Power-up transients in multi-voltage-domain boards and mixed-rail digital systems.
- **WHY:** Signals arriving on I/O pins before the receiving IC's supply rail rises exceed the unpowered rail plus a diode drop, breaking down internal junctions and firing parasitic SCR latch-up across the device.
- **PROOF:** "This frequently happens in circuits which use multiple supply voltages that do not come up in the required sequence on power-up, leading to voltages on data lines exceeding the input rating of parts that have not yet reached a nominal supply voltage." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-053` — signal_integrity_emc (`ENCYC`)
- **DON'T:** DO NOT route adjacent signal conductors where their electric, magnetic, or traveling fields overlap without isolation or spacing.
- **WHEN:** In structured cabling, PCB trace pairs, audio harnesses, or dense integrated-circuit interconnects.
- **WHY:** Overlapping electric and magnetic fields couple energy between neighboring conductors via parasitic mutual capacitance and mutual inductance, injecting unwanted signal artifacts into victim channels.
- **PROOF:** Wikipedia Crosstalk documents that overlapping electric, magnetic, or traveling fields between circuits create undesired capacitive and inductive coupling (e.g., magnetic fields inducing smaller signals in neighboring wires) across cabling, audio, IC, and wireless systems. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `EE-054` — signal_integrity_pcb (`ENCYC`)
- **DON'T:** DO NOT share a non-zero-impedance signal return path across multiple electrical circuits or channels.
- **WHEN:** In PCBs, structured cabling, audio electronics, or integrated circuits where multiple signal channels share a return conductor.
- **WHY:** Return currents from one channel flowing through the shared return path's finite resistance and inductance generate a voltage drop across that impedance, directly superimposing interference onto every other channel referencing the same return.
- **PROOF:** Wikipedia Crosstalk states: 'In electrical circuits sharing a common signal return path, electrical impedance in the return path creates common impedance coupling between the signals, resulting in crosstalk.' ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `EE-055` — thermal_stability_power (`ENCYC`)
- **DON'T:** DO NOT operate electrical circuits, exothermic chemical processes, or mass concrete pours in regimes where rising temperature increases current/power dissipation or exothermic reaction rate faster than heat dissipation.
- **WHEN:** Semiconductors/electrical loads whose current rises with temperature, exothermic chemical systems, or large-volume curing concrete without active heat removal.
- **WHY:** A positive electro-thermal or thermo-chemical feedback loop turns any temperature perturbation into higher power dissipation or faster exothermic heat release, driving self-accelerating temperature rise to destruction.
- **PROOF:** "Thermal runaway occurs in situations where an increase in temperature changes the conditions in a way that causes a further increase in temperature, often leading to a destructive result. It is a kind of uncontrolled positive feedback... associated with increased current flow and power dissipation [or] strongly exothermic reactions" ([source](https://en.wikipedia.org/wiki/Thermal_runaway))

### `EE-056` — thermomechanical_materials (`ENCYC`)
- **DON'T:** DO NOT expose materials—especially brittle solids such as glass—to abrupt large temperature differentials across the structure.
- **WHEN:** Rapid heating or cooling events where hot media meet cold solids (e.g., pouring boiling water into cold glass) creating steep spatial thermal gradients.
- **WHY:** Differential thermal expansion between hot and cold regions of the same body creates internal mechanical strain; once this thermal strain exceeds the material's tensile strength, the part fractures.
- **PROOF:** "Thermal shock is a type of thermal stress caused by a sudden change in temperature... The load is caused by the different parts of the material expanding differently at their respective temperatures, resulting in internal strain. When the strain exceeds the tensile strength of the material, it causes mechanical failure of the material, resulting in fracture" ([source](https://en.wikipedia.org/wiki/Thermal_shock))

## Tier A — Empirical Failure Modes & Postmortems (16)

### `EE-058` — pcb-design (`PRIMARY`)
- **DON'T:** DO NOT rely on a single adjacent pin-to-pin measurement when identifying an unknown fine-pitch SMD IC package.
- **WHEN:** Reverse-engineering or replacing an unidentified SMT component on a PCB where standard IPC-7351 pitches differ by fractions of a millimeter (e.g., 1.0 mm vs. 1.25 mm) using manual calipers or a ruler.
- **WHY:** Measurement uncertainty across a single pin gap easily spans the 0.25 mm difference between close standard pitches, causing package and footprint misidentification; measuring across multiple pins and dividing by the pin count reduces per-pitch measurement error proportionally.
- **PROOF:** Answer warns "it can be difficult to tell (for example) the difference between a 1mm pitch to a 1.25mm pitch. Make sure the measurement is precise, or measure across multiple pins and divide by the number of pins to get the pin pitch." ([source](https://electronics.stackexchange.com/a/334129))

### `EE-059` — pcb_esd_dfm (`PRIMARY`)
- **DON'T:** DO NOT hardwire a peripheral's USB shield directly in solid copper without a 0 Ω resistor footprint (or configurable link) assuming the host obeys single-end shield grounding.
- **WHEN:** During PCB layout of any shielded-connector device (USB, Ethernet) facing 4 kV+ ESD compliance testing or unknown upstream hosts.
- **WHY:** Upstream hosts frequently violate the convention that only the host grounds the shield; committing solid copper prevents post-layout swapping between direct ground, RC termination, or isolation if ESD contact-discharge tests fail or ground-loop currents emerge.
- **PROOF:** Answer cites real-world ESD test failures on a stainless-steel-housed device that only passed 4 kV contact discharge after adding an RC link and metal contact tab, and advises always placing a 0 Ω resistor on shield-to-ground because host compliance cannot be assumed. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-087` — mixed_gauge_conduit_fill (`PRIMARY`)
- **DON'T:** DO NOT use NEC Chapter 9 Annex C fill tables (such as Table C.1 for EMT) to determine conduit capacity when pulling conductors of different wire gauges in the same raceway.
- **WHEN:** Planning commercial conduit pulls that combine different conductor sizes (e.g., one #3 AWG and three #6 AWG) inside a single raceway.
- **WHY:** Annex C tables are pre-figured solely under the assumption that every conductor in the conduit is the exact same gauge; applying them to mixed-gauge pulls yields wrong conductor limits that exceed the 40% volume allowance, risking jammed pulls, insulation damage, and overheating.
- **PROOF:** Electrician U (How to Master Commercial Panel Wiring: Tips Electricians Swear By, part 1) warning that Annex C Table C.1 assumes uniform wire size and requires a different calculation method for mixed gauges like a #3 AWG with three #6 AWG conductors. ([source](https://www.youtube.com/watch?v=_SbQcswuzns))

### `EE-092` — conduit_strapping_support (`PRIMARY`)
- **DON'T:** NEVER install Electrical Metallic Tubing (EMT) without support within 3 feet of every box, cabinet, conduit body, or termination point and at intervals not exceeding 10 feet along the run.
- **WHEN:** Routing and strapping EMT raceway runs between junction boxes, panels, or conduit bodies.
- **WHY:** Unsupported EMT exerts mechanical leverage and stress on connectors, locknuts, and termination hubs, risking pulled-apart couplings or broken grounding continuity through the raceway and failing NEC 358.30 inspection checks.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 358.30 EMT strapping distances. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-098` — grounding_electrode_sizing (`PRIMARY`)
- **DON'T:** DO NOT confuse the Grounding Electrode Conductor (GEC, sized per NEC Table 250.66) with the Equipment Grounding Conductor (EGC, sized per Table 250.122) when sizing service grounding.
- **WHEN:** Sizing conductors from service equipment to earth electrodes (rods, pipes, plates) versus circuit fault-clearing conductors inside conduit.
- **WHY:** The GEC connects the panel to earth to stabilize voltage and handle lightning surges (capped at 6 AWG copper per NEC 250.66(A) when feeding only a rod, pipe, or plate), whereas the EGC clears internal faults; applying the wrong table causes mis-sized grounding conductors that fail service inspections.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) distinguishing Table 250.66 / 250.66(A) (6 AWG copper cap for rod/pipe/plate-only connections) from Table 250.122 EGC sizing. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-100` — residential_remodel_demo (`PRIMARY`)
- **DON'T:** DO NOT cut wires loose or remove electrical boxes, switches, and devices from hanging wiring during remodel demolition before the electrician traces and maps the existing circuits.
- **WHEN:** Gutting drywall and framing in an existing structure where partial walls remain and circuits are still connected.
- **WHY:** Electricians rely on intact boxes and devices to identify their knowns—home runs, 3-way travelers, switch legs, and incoming/outgoing hots; once demolition workers hack devices off, electricians cannot see through remaining walls and must spend excessive labor chasing unidentified conductors.
- **PROOF:** Dustin Stelzer / Electrician U (5 Tips for Electricians working in Residential Remodels, part 1) recounting remodel jobs where demo crews cut boxes off hanging wires, destroying circuit identification. ([source](https://www.youtube.com/watch?v=fU5IQNMsXXQ))

### `EE-101` — mixed_signal_pcb_grounding (`PRIMARY`)
- **DON'T:** DO NOT split the ground plane between analog and digital sections on a mixed-signal PCB; use a single continuous solid ground plane instead.
- **WHEN:** Designing or troubleshooting mixed-signal PCBs containing both analog and digital circuits, especially when trying to prevent or fix EMI failures.
- **WHY:** Splitting the ground plane between analog and digital domains causes EMI problems on real boards; Rick Hartley eliminated EMI failures across roughly two dozen boards simply by removing their ground splits, and Robert Feranec confirmed encountering the exact same EMI failure mode.
- **PROOF:** Rick Hartley and Robert Feranec (Fedevel Academy, 'Ground in PCB Layout - Separate or Not Separate?'): Hartley states he has never split analog and digital grounds since starting PCB design in 1977 and resolved roughly two dozen EMI cases by removing ground splits, which Feranec corroborates from his own experience. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-102` — mixed_signal_pcb_layout_partitioning (`PRIMARY`)
- **DON'T:** DO NOT pack analog and digital circuits tightly together or route analog traces into the digital area (or vice versa), even over a unified solid ground plane.
- **WHEN:** Laying out components and routing signals on a mixed-signal PCB with a single unsplit ground plane, or after removing a ground split during EMI remediation.
- **WHY:** Placing analog and digital sections too close together with traces crossing into the opposing region allows high-frequency digital harmonic energy to couple into analog signals and make them misfire or malfunction until the circuits are separated and the crossing traces are rerouted.
- **PROOF:** Rick Hartley (with Robert Feranec, 'Ground in PCB Layout - Separate or Not Separate?'): cites the sole case in his career where removing a ground split caused a circuit malfunction because analog and digital parts were too close together with traces crossing between domains; separating the circuits and rerouting those traces stopped the misfiring. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-110` — dc_mccb_load_switching (`PRIMARY`)
- **DON'T:** DO NOT use a DC molded case circuit breaker (MCCB) as an everyday on/off switch to break full continuous inverter load.
- **WHEN:** Isolating a high-voltage/high-amperage LiFePO4 battery bank protected by a DC MCCB (e.g., 500V DC, 600A, 25kA interrupt rating).
- **WHY:** Opening an MCCB repeatedly under full DC load draws heavy internal arcs across the contacts, degrading contact surfaces and risking premature breaker failure; shutting down loads/inverters first before opening the breaker preserves contact integrity.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): advises against switching DC MCCBs under full load, instructing users to turn off loads first before opening the breaker. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-113` — system_voltage_architecture (`PRIMARY`)
- **DON'T:** DO NOT build a 12V battery system for inverters larger than 2,000W (e.g., 3,000W+ loads); step up to 24V or 48V instead.
- **WHEN:** Architecting nominal DC bus voltage for an off-grid solar/inverter installation exceeding 2,000W AC output.
- **WHY:** At 12V, pushing past 2,000W drives DC currents into 'the red zone' (>200A–300A+), forcing massive, prohibitively expensive cabling (4/0 AWG+), oversized fuses, and heavy voltage-drop/heat losses that disappear when doubling or quadrupling system voltage to 24V or 48V.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): caps his 12V recommendation at 2,000W maximum and directs anyone needing a 3,000W+ inverter to 24V or 48V to avoid expensive oversized cables. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-114` — lifepo4_bms_sleep_recovery (`PRIMARY`)
- **DON'T:** DO NOT declare a ~0V LiFePO4 battery dead or defective when an auto-sensing charger/inverter-charger refuses to start; wake it with ~14V from a bench supply or 11–14.6V jumper battery first.
- **WHEN:** Troubleshooting an SOK, Ampere Time, Chins, Battle Born, or similar BMS-protected LiFePO4 battery discharged to cutoff where an auto-detecting charger (e.g., AIMS 75A 12V/24V converter) stays off.
- **WHY:** When a LiFePO4 BMS trips low-voltage disconnect, terminal voltage reads ~0V; auto-voltage-selecting chargers/inverter-chargers refuse to engage because they cannot detect whether the bank is 12V or 24V, mimicking a bricked battery even though applying a brief 14V/10A supply or jumper battery wakes the BMS and triggers normal charging.
- **PROOF:** Current Connected ('How to Wake a Sleeping LiFePO4 Battery'): demonstrates on an Amazon customer-returned 0V SOK battery and an AIMS 75A 12V/24V charger that applying 14V at 10A from a bench supply instantly restores 13.5V and triggers the AIMS charger. ([source](https://www.youtube.com/watch?v=TJ_Klwp-JyM))

### `EE-118` — lifepo4_bms_serviceability (`PRIMARY`)
- **DON'T:** DO NOT build long-term solar storage around sealed LiFePO4 batteries whose BMS cannot be swapped or replaced with an exact-match spare.
- **WHEN:** When specifying or deploying LiFePO4 battery banks intended for multi-year off-grid or residential solar operation.
- **WHY:** In low C-rate solar cycling, LiFePO4 cells rarely fail before exhibiting minor capacity fade, whereas the BMS electronics are the primary point of failure and will eventually die, stranding healthy cells inside an unserviceable pack.
- **PROOF:** DIY Solar Power with Will Prowse ("The Rules of LiFePO4", part 3) explains that LiFePO4 cell failure is rare while BMS failure is "not if but when," advising buyers to choose swappable-BMS batteries and stock exact-match spare BMS units. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-119` — lifepo4_thermal_storage_aging (`PRIMARY`)
- **DON'T:** DO NOT store LiFePO4 batteries long-term at 100% state of charge in hot (>100°F) environments or leave them unmonitored without a nearby charger.
- **WHEN:** When placing LiFePO4 solar batteries into extended storage or mounting them in hot outdoor south-facing enclosures.
- **WHY:** High ambient heat (well above the 70°F optimum) combined with holding cells at 100% state of charge accelerates calendar aging and capacity fade, while unmonitored storage at improper SoC risks deep discharge without timely recharging.
- **PROOF:** DIY Solar Power with Will Prowse ("The Rules of LiFePO4", part 3) reports accelerated calendar aging at 100% SoC in 100°F+ Las Vegas summers versus a 70°F optimum, and directs storing at 50% SoC with periodic checks and a charger nearby. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-123` — inverter_dc_current_derating (`PRIMARY`)
- **DON'T:** DO NOT calculate inverter DC fuse and cable current by dividing nominal AC output watts by resting 12.8 V without factoring in inverter inefficiency and voltage sag down to 12.0 V.
- **WHEN:** When computing worst-case continuous DC current for a 12 V LiFePO4 inverter circuit under full rated AC load.
- **WHY:** Omitting conversion losses (e.g., 87% efficiency) and battery voltage sag to 12.0 V underestimates actual DC draw (191.6 A instead of 180 A on a 2000 W load), leading to undersized cables and fuses operating dangerously close to continuous thermal or BMS trip limits.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 1) demonstrates with a Creabest 2000 W inverter at 87% minimum efficiency (2299 W DC / 12 V = 191.6 A vs. 180 A at 12.8 V) against a 200 A Watt Cycle BMS limit. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-138` — battery_busbar_fault_current_sizing (`PRIMARY`)
- **DON'T:** NEVER expect 2 AWG interconnects or 500 A-limited battery busbars to sustain thousands of amps long enough to clear high-AIC fuses.
- **WHEN:** When verifying overcurrent protection against high-breaking-capacity (20,000 A) DC fuses rated to require multi-second fault current.
- **WHY:** While an 88 kWh bank with 200 A-rated batteries can surge violently for the first millisecond, 500 A battery busbar limits and 2 AWG interconnecting cables throttle sustained fault current below the thousands of amps for several seconds needed to open high-AIC fuses.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") showed an 88 kWh bank with 500 A busbar limits and 2 AWG ("2 W") cables could not sustain thousands of amps for several seconds to trip a 500 V, 20,000 A breaking-capacity fuse. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-060` — power_grid_architecture (`ENCYC`)
- **DON'T:** DO NOT keep a large regional electric grid electrically isolated with minimal external transmission ties to evade federal regulatory oversight.
- **WHEN:** When designing or governing a regional power interconnection vulnerable to correlated region-wide extreme weather events.
- **WHY:** Minimal inter-regional tie capacity physically bottlenecks emergency power imports when domestic generation fails across the whole region simultaneously, eliminating external reserve sharing and forcing catastrophic blackouts.
- **PROOF:** Wikipedia 2021 Texas power crisis notes Texas kept its grid separate from the two major U.S. national grids to avoid federal oversight; during Winter Storm Uri, the limited external ties prevented importing enough out-of-state electricity to avert widespread load shedding and near-total collapse. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))
