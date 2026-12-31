# Electrical Engineering & Thermal (`93` distilled walls · `17` Diamond S3)

> Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (73)

### `EE-006` — emi_shielding_usb (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT isolate a USB connector shield or couple it to shield/logic ground through a resistor or capacitor simply to block ground loops in standard USB hardware.
- **WHEN:** When terminating a USB connector shield on a PCB near the I/O connector section where shield ground ties to logic ground at a single point (or multiple points in an aperture-free solid metal enclosure).
- **WHY:** Effective cable shielding requires the lowest possible inductance/impedance path to shunt common-mode noise; inserting a resistor or capacitor forces high-frequency common-mode currents to divert through parasitic capacitance and radiate into the environment, nullifying the shield.
- **PROOF:** Top answer (35 upvotes) states there is 'rarely... a reasonable reason' to insert resistors or capacitors at the shield-to-ground connection because 'such tactics will prevent ground loops, but they will also rend your shielding all but ineffective' by forcing noise through parasitic capacitance. ([source](https://electronics.stackexchange.com/a/10778))

### `EE-015` — grounding (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT leave AC mains neutral floating (unbonded from earth) in a distributed power system under the belief that it isolates users from electric shock.
- **WHEN:** Distributed AC mains power networks serving buildings and neighboring premises.
- **WHY:** In a real distributed system, unknown alternate paths back to the transformer (such as ground faults in neighboring systems) can still complete a circuit through a person touching active; furthermore, a floating neutral allows ground-path shorts to couple across in-house and neighboring premises unpredictably.
- **PROOF:** Answer states "With a floating system it is possible to have a short between both in-house and neighboring systems via the ground path... Turning a light on in your house can cause a light to go on in your neighbors house too" and "in a distributed power system... you have no way to know if there is some other path back to the transformer via a different route... you may be in danger of being electrocuted just as much as if your neutral was grounded." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-034` — mosfet (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER short a MOSFET's body to its source through external package leads instead of directly on the silicon die (or leave the body unshorted under high drain current).
- **WHEN:** High-current MOSFET switching or CMOS operation where non-zero Rds(on) generates substantial channel voltage drop.
- **WHY:** A MOSFET contains a parasitic NPN BJT (and CMOS contains PNPN parasitic thyristors). High drain current across Rds(on) creates enough voltage drop to forward-bias the body-source junction, turning the device into a BJT or triggering CMOS latchup; external shorting leads introduce parasitic inductance and resistance that fail to firmly clamp the parasitic BJT's base-emitter junction.
- **PROOF:** Answer explains "If the drain current is high, then the voltage across the channel... can also be high, because R_DS(on) is non-zero. If it's high enough to forward-bias the body-source diode, you don't have a MOSFET anymore: you have a BJT" (and in CMOS, a "parasitic thyristor" causing "latchup"), adding that external shorting leads add "high parasitic inductance and resistance, making the 'holding off' of the parasitic BJT not so strong. Instead, you short them right at the die." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-045` — power_electronics_mosfet (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT equate MOSFET 'saturation' (V_DS > V_GS - V_TH) with a fully closed switch, or expect raising V_GS to increase load current once R_DS drops far below the series load resistance.
- **WHEN:** When switching a series-resistor-limited load (e.g., LED + R1) with an NMOS transistor and sweeping V_GS above V_TH.
- **WHY:** In MOSFET saturation (V_DS > V_GS - V_TH), the channel acts as a constant current source rather than a low-resistance switch; once gate overdrive drives R_DS much smaller than series load R1, the voltage divider R1 / (R1 + R_DS) drops virtually the entire rail across R1 (pulling V_DS near 0 V), so R1 fixes the current and further V_GS increases produce zero additional current.
- **PROOF:** Answer (37 upvotes) clarifies that MOSFET saturation behaves like a V_DS-independent current source, and in an LED + series resistor R1 circuit, once V_GS ≈ 4 V makes R_DS << R1, R1 drops ~10 V of the 12 V supply and caps current regardless of higher V_GS. ([source](https://electronics.stackexchange.com/a/18904))

### `EE-088` — conductor_ampacity_termination (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER size THHN circuit conductors using the 90°C ampacity column; use the 60°C column for equipment rated 100A or less (or 14–1 AWG) and the 75°C column above 100A (or >1 AWG) unless terminals are listed and labeled higher.
- **WHEN:** Selecting THHN wire gauges for branch circuits or feeders landing on breakers, disconnects, or equipment terminals.
- **WHY:** Even though THHN insulation is rated 90°C, equipment terminals are limited to 60°C or 75°C per NEC 110.14(C); sizing from the 90°C column (valid for derating calculations only) overheats termination lugs beyond their thermal listing, creating a fire risk and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) detailing NEC 110.14(C) terminal temperature limits versus THHN 90°C insulation ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-090` — voltage_drop_grounding (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER upsize ungrounded circuit conductors for voltage drop without proportionally increasing the Equipment Grounding Conductor (EGC) gauge per NEC 250.122(B).
- **WHEN:** Increasing phase conductor wire sizes on long branch-circuit or feeder runs to compensate for voltage drop.
- **WHY:** Keeping the EGC at the original Table 250.122 size while upsizing phase wires creates excessive fault-loop impedance over the run, preventing adequate fault current from tripping the breaker fast enough and causing NEC 250.122(B) inspection failure.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 250.122(B) as a commonly missed field rule that fails inspections. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-117` — lifepo4_charge_cutoff_and_balancing (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT cap LiFePO4 charging at 80%–90% SoC (or add active balancers instead of charging to 100%) out of fear of NMC/NCA-style high-voltage degradation.
- **WHEN:** Configuring solar charge controllers or inverter charge profiles and maintaining cell balance in a LiFePO4 bank.
- **WHY:** LiFePO4's iron-phosphate lattice tolerates 100% SoC at low solar C-rates without NMC/NCA-style degradation, whereas BMS passive dissipative balancers only activate when cells reach 100% SoC; stopping at 80%–90% starves the balancer, causes progressive cell imbalance, and wastes 20%–40% of usable capacity to inevitable calendar aging.
- **PROOF:** DIY Solar Power with Will Prowse ('The Rules of LiFePO4'): debunks the 80–90% NMC/NCA charge-cap myth and bolt-on active balancer obsession, explaining that charging to 100% triggers the BMS passive balancer (just like 100 kWh EV packs) and avoids losing 40% usable capacity to calendar fade. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-137` — dc_fuse_coordination_wire_heating (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume small supply cables or a 30 kWh BMS-limited bank will trip high-capacity DC fuses before sustaining an uncontrolled arc.
- **WHEN:** When coordinating high-breaking-capacity fuses (such as 500 V, 20,000 A rated fuses) on BMS-protected battery banks with small conductors.
- **WHY:** Small supply conductors rapidly heat up under fault current, raising their electrical resistance and throttling the current below the fuse's multi-second trip threshold—allowing a dangerous sustained arc without ever blowing the fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted a 30 kWh BMS-protected bank across test fuses and produced a sustained hot arc without tripping the fuses because heating wires increased resistance and limited current. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-142` — ccvt_subsidence_zone1_overreach (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER set instantaneous Zone-1 distance reach aggressively close to the remote bus (>80-85%) on lines fed by Coupling-Capacitor Voltage Transformers (CCVTs) without transient overreach blocking.
- **WHEN:** When applying high-speed Zone-1 mho or quadrilateral distance protection on EHV/HV lines using CCVTs rather than wound inductive VTs.
- **WHY:** When a severe external fault collapses primary voltage near zero, energy trapped in the CCVT's capacitive divider, tuning reactor, and ferroresonance suppression circuit discharges as a low-frequency subsidence transient for 1-2 cycles; this depresses measured fundamental voltage below actual bus voltage, artificially shrinking Z = V/I so an out-of-section fault appears inside Zone 1.
- **PROOF:** SEL and IEEE distance protection analyses demonstrate that CCVT 1-2 cycle subsidence transients under-estimate fundamental V during close-in external faults, inducing Zone-1 transient overreach unless mitigated by dynamic Zone-1 reach reduction or CCVT transient detection logic. ([source](https://selinc.com/api/download/122616/?lang=en-us))

### `EE-144` — transformer_core_gic_reluctance (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate 3-leg core-form transformer GIC tolerance to single-phase banks, 5-leg core-form, or shell-type grounded-wye transformers when modeling reactive losses and hot-spot heating.
- **WHEN:** When performing NERC TPL-007 GMD thermal and reactive-power vulnerability assessments or siting neutral DC blocking devices.
- **WHY:** In a 3-leg core-form unit, zero-sequence DC flux must return through high-reluctance air/tank paths, limiting saturation; conversely, single-phase banks, 5-leg core-form, and shell-type transformers provide low-reluctance iron return yokes for DC flux, driving deep half-cycle saturation, extreme VAR consumption, and stray-flux winding overheating at tiny GIC levels.
- **PROOF:** DOE/NERC GMD technical assessments and Doble/EnerNex studies establish that single-phase, 5-leg core-form, and shell-type transformers saturate under much smaller DC GIC bias than 3-leg core-form units due to low zero-sequence reluctance paths. ([source](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1002&context=ece_present))

### `EE-147` — ct_subsidence_50bf_false_trip (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on slow-resetting fundamental-only overcurrent detectors in 50BF schemes without fast subsidence-current dropout detection or 52a/zero-crossing supervision.
- **WHEN:** When setting Breaker Failure (50BF) fault-detector dropout margins and coordination timers on high X/R substations subject to severe CT DC offset.
- **WHY:** Even when the circuit breaker successfully extinguishes primary fault current at current zero, trapped magnetic energy in a saturated CT core discharges through the secondary L/R burden as a decaying exponential DC subsidence current; if this tail keeps the 50BF current detector asserted past the tight breaker-failure timer, 50BF falsely back-trips the entire substation bus.
- **PROOF:** IEEE C37.119 and SEL breaker-failure protection design notes identify CT secondary subsidence current as a primary cause of delayed 50BF reset and false bus back-trips unless dedicated subsidence-current detection and fast-reset algorithms are used. ([source](https://tizagrp.com/en/guides/dead-zone-and-stub-protection/))

### `EE-151` — plated_lithium_runaway_onset (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate aged or cold-cycled cell thermal safety using fresh-cell thermal runaway onset temperatures
- **WHEN:** Setting BMS thermal trip limits and safety margins for battery packs exposed to repeated cold fast-charging
- **WHY:** Plated metallic lithium is far more reactive than intercalated LiC6; it slashes the activation energy threshold for exothermic reaction with organic carbonate electrolyte right as SEI breakdown starts around 80-120 C, well before separator melt.
- **PROOF:** Calorimetry and thermal-runaway studies (ResearchGate / Nature portfolio literature) show plated metallic lithium reacts violently with organic liquid electrolyte upon SEI decomposition (80-120 C), dramatically lowering thermal runaway activation energy compared to unplated cells (researchgate.net). ([source](https://www.researchgate.net/publication/337371091_Thermal_Runaway_Triggered_by_Plated_Lithium_on_the_Anode_after_Fast_Charging))

### `EE-026` — materials_corrosion_mechanics (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely on bright, uncorroded surface appearance to rule out structural failure in tensile-stressed metal alloys exposed to chemically specific environments, especially at elevated temperatures.
- **WHEN:** Normally ductile alloys carrying tensile stress in chemical process or service environments containing trace alloy-specific active agents, particularly at elevated temperature.
- **WHY:** Stress corrosion cracking attacks selectively along stress paths with minimal uniform surface corrosion, hiding dense networks of rapidly propagating microscopic cracks beneath a shiny surface until sudden brittle rupture occurs.
- **PROOF:** "The chemical environment that causes SCC for a given alloy is often one which is only mildly corrosive to the metal. Hence, metal parts with severe SCC can appear bright and shiny, while being filled with microscopic cracks... only very small concentrations of certain highly active chemicals are needed to produce catastrophic cracking" ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-028` — materials_fatigue_testing (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT predict variable-amplitude fatigue crack-growth life solely from constant-amplitude long-crack coupon averages when short cracks or underloads occur.
- **WHEN:** When projecting component crack-growth lifetime from constant-amplitude coupon fatigue data under variable service load spectra.
- **WHY:** Short cracks and intermittent underload cycles accelerate crack propagation significantly faster than constant-amplitude long-crack averages predict, yielding non-conservative lifetime estimates and premature fracture.
- **PROOF:** Wikipedia Fatigue explicitly warns that crack-growth rates differ significantly from constant-amplitude coupon test averages due to 'the increased rate of crack growth associated with short cracks or after the application of an underload.' ([source](https://en.wikipedia.org/wiki/Fatigue_%28material%29))

### `EE-047` — power_grid_protection (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT attempt repeated re-energization of a tripped high-voltage AC tie-line once a large phase angle difference has developed across the open circuit.
- **WHEN:** Immediately after a major AC transmission corridor trips off-line while power continues flowing through longer/higher-impedance parallel paths.
- **WHY:** Diverted current across parallel corridors creates an angular phase separation across the open breaker; closing onto a large phase difference is physically impossible/blocked, so futile re-close attempts waste irrecoverable minutes before parallel lines cascade-trip.
- **PROOF:** Wikipedia 2003 Italy blackout documents that the Swiss operator repeatedly tried to re-energize the 400 kV Lukmanier line, 'which was impossible because a large phase difference had developed across the line,' burning 10 minutes of the 15-minute parallel-line overload grace period. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-007` — esd_ground_loops (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT hard-ground a shielded cable (USB, Ethernet) to earth/circuit ground at both ends when one end is floating (e.g., battery laptop) and the other is mains-earth-referenced.
- **WHEN:** When interconnecting two systems via a shielded cable (USB, Ethernet) whose local 0 V or earth references can differ in potential.
- **WHY:** Because cable shields have very low DC resistance (e.g., 0.2 Ω), even a small 1 V potential difference between disagreeing ground references drives multi-ampere fault currents (1 V / 0.2 Ω = 5 A) through the shield and connected interface hardware, causing thermal or electrical damage.
- **PROOF:** Answer (29 upvotes) demonstrates that a 0.2 Ω shield path across a 1 V reference mismatch between a battery-powered laptop and mains-earthed equipment drives 5 A of damaging current where it should not flow. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-011` — evse_thermal_protection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Never ship a portable 220V/240V EV charging cable capable of 100% charge current draw without an incorporated temperature sensor in the cable/plug.
- **WHEN:** Delivering continuous 100% charging current through a portable/compact 220V/240V EVSE cord into unmonitored home receptacles.
- **WHY:** Without an incorporated thermal sensor to throttle or cut off load on temperature rise, high-resistance heating in an under-rated home outlet or cable continues unchecked at 100% current until overheating causes a fire.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Using the industrial 220V/240V plug at 100% charge setting overheated home outlets or charging cables; Porsche's remedy replaces the cord with a 220V/240V cable incorporating a temperature sensor. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-014` — grounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT connect CHASSIS_GND and digital SIGNAL_GND together directly on the PCB inside a metal enclosure.
- **WHEN:** PCBs with shielded I/O connectors (e.g., RJ45, RS232, USB) enclosed in a metal chassis where connector shields terminate on a peripheral CHASSIS_GND moat.
- **WHY:** Bonding CHASSIS_GND to SIGNAL_GND on the PCB injects external EMI/RFI and ESD transients from cable shields onto the digital ground plane. Keeping them isolated on the PCB and bonding each separately to the metal chassis (with connector shields touching the chassis or using an adjacent mounting screw) keeps interference and static discharge off the PCB.
- **PROOF:** Answer specifies: "signal GND is connected to the metal case using mounting holes. Chassis GND is connected to the metal case using mounting holes. Chassis GND and Signal GND are NOT connected together on the PCB, but instead use the metal case for that connection" so "any noise or static discharge would stay on the shield/chassis and never make it inside the box or onto the PCB." ([source](https://electronics.stackexchange.com/a/19564))

### `EE-016` — grounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT operate AC power distribution switchgear on an ungrounded/floating neutral system.
- **WHEN:** AC power transmission and distribution switchgear systems.
- **WHY:** Without an earth ground reference, static electricity accumulates until breakdown voltage is reached, triggering arcing inside switchgear that causes transmitted power loss, overheating, and fires.
- **PROOF:** Answer states: "Without a ground, static electricity will build up to the point where arcing will occur in the switchgear causing significant loss in transmitted power, overheating, fires etc." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-017` — grounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT omit the earth-to-neutral return path on appliances with grounded metal chassis.
- **WHEN:** Mains-powered appliances with earth-grounded enclosures protected by fuses or circuit breakers.
- **WHY:** Fuses and breakers rely on high fault current to trip quickly; without a bonded low-impedance return path from ground back to neutral, an internal live-to-chassis short fails to produce predictable overcurrent tripping, leaving the chassis energized and endangering users.
- **PROOF:** Answer explains: "by giving ground a return path to neutral, a short to the grounded chassis of an appliance causes a predictable outcome in terms of a fuse or breaker response. This provides a great deal of preemptive protection to the user." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-018` — grounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expose standard transformer-isolated Ethernet ports (without a common ground) to common-mode voltage differences exceeding ~1500 V.
- **WHEN:** Interconnecting independently powered devices over standard 8P8C Ethernet links that lack a dedicated signal ground wire.
- **WHY:** Ethernet omits a common ground conductor by isolating both ends with transformers; common-mode potential differences beyond the transformers' ~1500 V isolation rating exceed their dielectric barrier.
- **PROOF:** Answer states: "Ethernet uses transformers on both sides. This way there is no need for common ground as long as the common mode voltage stays below 1500V generally. The isolation specification of the transformers." ([source](https://electronics.stackexchange.com/a/303310))

### `EE-032` — mosfet (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave a power MOSFET gate floating/unterminated (Rg = infinity) when drain-to-source voltage Vds can be applied or ramped.
- **WHEN:** Power MOSFETs (e.g., N-channel IRF510) during off-state intervals such as startup, when the gate driver is inactive and Vds ramps over milliseconds.
- **WHY:** Internal drain-gate capacitance Cgd and gate-source capacitance Cgs form a capacitive voltage divider; with no finite gate-to-source pulldown resistor Rg to bleed charge, rising Vds couples through Cgd onto the gate and elevates Vgs passively, risking unintended turn-on.
- **PROOF:** Answer models the FET with Cgd, Cgs, and pulldown Rg, noting "A voltage appears on the drain to source while Rg = infinity. This is a condition that should never occur in a real circuit" because the network forms "a simple capacitive divider with resistive pull down" that couples Vds onto Vgs. ([source](https://electronics.stackexchange.com/a/66555))

### `EE-033` — mosfet (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow a MOSFET's P-type body/substrate (including in 4-terminal MOSFETs) to sit at a higher voltage than its source or drain.
- **WHEN:** Operating or biasing any MOSFET (discrete or 4-terminal) across varying source and drain potentials.
- **WHY:** The P-doped body forms P-N junction diodes with both the source and drain; if body potential exceeds either terminal, that junction forward-biases and conducts unintended substrate current instead of maintaining channel isolation.
- **PROOF:** Answer diagrams the two P-N junctions in the substrate and states "one can see it's pretty important that the body is always at a lower voltage than the source or the drain. Otherwise, you forward-bias the diodes, and that's probably not what you wanted." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-035` — mosfet (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT drive high-gate-capacitance power MOSFETs at high switching frequencies without high-current gate drivers or assume gate switching remains low-loss.
- **WHEN:** High-frequency switching of power MOSFETs (e.g., TO-220 packages) where gate capacitance is charged and dumped to GND every cycle.
- **WHY:** Repeatedly charging and discharging large gate capacitances requires momentary currents up to hundreds of mA (often needing +/-500 mA gate drivers). Dumping gate charge to GND dissipates energy as heat every cycle, and resistive power dissipation scales as P = I^2 * R, so doubling switching/drive current quadruples heat generation and erodes steady-state efficiency gains.
- **PROOF:** Answer states "MOSFETs start losing their efficiency gains the faster you switch them" because "discharging that tiny little charge to GND... is just dumping it and converting it into heat", noting "high gate capacitances can involve rather large (up to hundreds of mA, for example, for a TO-220-sized part) momentary... currents" requiring "+/-500mA" gate drivers and power loss scaling as "P = I^2 * R". ([source](https://electronics.stackexchange.com/a/527268))

### `EE-036` — mosfet (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT drive a DC brush motor with a PWM frequency at or below the motor's first-order cutoff frequency fc = 1 / (2*pi*tau).
- **WHEN:** Speed control of a DC brush motor via fixed-voltage PWM (e.g., 24 V H-bridge) expecting linear speed response proportional to duty cycle.
- **WHY:** A DC motor acts as a first-order low-pass filter with cutoff fc = 1/(2*pi*tau). When PWM frequency is not above fc, the motor does not attenuate the square-wave switching harmonics into their DC average, preventing smooth linear speed response to duty cycle.
- **PROOF:** Answer models the motor as a low-pass filter "omega(s)/V(s) = K / (tau*s + 1)" with "f_c = 1 / (2*pi*tau)" and states "as long as your frequency is beyond the cutoff, your motor will only see the DC part or the average of the PWM signal and you will have a speed in concordance with the PWM duty cycle." ([source](https://electronics.stackexchange.com/a/242301))

### `EE-039` — pcb_emi_grounding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow high-frequency return currents from a microcontroller and its crystal load capacitors to flow across the main PCB ground plane; tie the micro's ground pins and crystal-cap grounds locally on the top layer and connect to the main ground plane at only a single point.
- **WHEN:** During PCB layout of a clocked microcontroller and crystal oscillator circuit (e.g., 12 MHz) over a main ground plane.
- **WHY:** High-frequency harmonic currents from the microcontroller and crystal capacitors flowing across the main ground plane drive the plane itself as a center-fed patch antenna, radiating EMI across the board.
- **PROOF:** StackExchange top answer (40 upvotes) on 12 MHz crystal layout warns that letting MCU/crystal-cap high-frequency return currents flow across the main ground plane creates a 'center-fed patch antenna', solved by a local top-layer ground net with a single tie point. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-041` — pcb_power_integrity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT space apart the single-point power and ground feed entries into a high-frequency microcontroller island or omit a local ceramic bypass capacitor (e.g., 10 µF) straddling them on the microcontroller side.
- **WHEN:** When routing power and ground into an isolated local ground/power net feeding a high-frequency microcontroller.
- **WHY:** Separated feed points enlarge the high-frequency current loop and increase the patch-antenna drive level of escaping currents, whereas adjacent feed points shunted by an immediate local ceramic capacitor trap HF power-to-ground currents inside the local island.
- **PROOF:** Answer explicitly notes placing the two single feed points near each other with a ~10 µF ceramic capacitor immediately on the micro side provides a second-level HF shunt and reduces the patch-antenna drive level of escaping currents. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-042` — power_distribution_grids (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT calculate extreme-event outage resilience metrics for power distribution grids from raw linear forced-line-outage counts without taking the logarithm of the outage data.
- **WHEN:** Quantifying electrical power distribution system resilience from utility forced-line-outage records across large extreme hazard events.
- **WHY:** Un-transformed forced line outage counts from large extreme events lack statistical stability across event magnitudes; taking the logarithm of the outage data is required to preserve statistical accuracy in the resulting resilience index (LENORI).
- **PROOF:** In "Measuring outage resilience in a distribution system with the number of outages in large events" (arXiv:2603.16832v2), the LENORI resilience index explicitly ensures statistical accuracy when measuring distribution-grid strength from utility outage data by taking the logarithm of forced line outage counts in large extreme events. ([source](http://arxiv.org/abs/2603.16832v2))

### `EE-043` — power_electronics_gate_drive (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT drive a high-side N-channel MOSFET or low-side P-channel MOSFET with ground-referenced control signals, or let |V_GS| exceed the gate-oxide breakdown limit (±V_gsm).
- **WHEN:** When switching high-voltage DC rails (e.g., 400 V) using MOSFETs in high-side NMOS or low-side PMOS configurations.
- **WHY:** MOSFET conduction and oxide survival depend strictly on gate voltage relative to the source (V_GS between V_th and ±V_gsm); in high-side NMOS or low-side PMOS topologies the source sits near the switched rail, so ground-referenced gate signals either fail to reach V_th or exceed ±V_gsm across the thin gate oxide and destroy the transistor.
- **PROOF:** Answer (26 upvotes) notes gate-oxide thickness fixes a symmetric ±V_gsm destruction limit relative to the source, forcing high-side NMOS (Circuit 1) and low-side PMOS (Circuit 4) gates to ride ~400 V above ground (or 400 V below the 400 V rail), making low-side NMOS and high-side PMOS far safer to drive. ([source](https://electronics.stackexchange.com/a/18894))

### `EE-052` — residential_ev_outlet_ampacity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Never assume a residential 220V/240V outlet that physically mates with an industrial 220V/240V EVSE plug can safely sustain 100% EV charger current draw.
- **WHEN:** Plugging a portable 220V/240V EV charging system configured at the 100% charge setting into existing home power outlets.
- **WHY:** Mechanical plug compatibility does not guarantee continuous-duty thermal/ampacity capacity of the home branch circuit or receptacle; sustained 100% EVSE load overheats incapable outlets and cords to ignition risk.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Documents that when using the industrial 220V/240V plug at the 100% charge setting, some home power outlets are incapable of handling the required current, causing outlet or cable overheating. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-061` — li_ion_low_temp_charge_lockout (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy a lithium-ion battery pack or BMS without a hardware/firmware charge lockout below 0°C (32°F).
- **WHEN:** When designing Li-ion powered appliances or equipment used in unheated or freezing environments (RVs, vans, cabins, boats).
- **WHY:** Allowing charging below 0°C (32°F) causes irreversible lithium-ion cell damage, leading to an internal short circuit and a thermal runaway fire event; bypassing the pack with direct 12V power eliminates this risk.
- **PROOF:** CPSC Recall #27142 (CompoCloset S1 Dry Flush Sealing Toilets and S1 Adapter Kits), remediated with a 12V battery-bypass cable and replacement battery. ([source](https://www.cpsc.gov/Recalls/2027/CompoCloset-Recalls-Dry-Flush-Toilets-and-Adapter-Kits-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-Hazard))

### `EE-063` — measurement_tool_button_cell_access (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT exempt scientific, educational, or precision measurement instruments from Reese's Law button-cell compartment security and warnings.
- **WHEN:** When designing consumer-accessible digital timers, digital calipers, or battery-powered measurement tools using button or coin cells.
- **WHY:** Even non-toy instrumentation sold into consumer channels violates mandatory federal button-cell standards and Reese's Law if the battery compartment is easily opened by children and lacks required product/packaging warnings, risking ingestion, internal chemical burns, and death.
- **PROOF:** CPSC Recall #27138 (Arbor Scientific Digital Stopwatch Timers Model 52-3200 and Digital Calipers Model 01-1030). ([source](https://www.cpsc.gov/Recalls/2027/Arbor-Scientific-Recalls-Digital-Timers-and-Calipers-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Consumer-Products-with-Button-Cell-Batteries))

### `EE-065` — wet_appliance_cord_length (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT ship corded wet-environment electric appliances such as pressure washers with an undersized power cord shorter than practical operating reach.
- **WHEN:** Designing or certifying corded wet-duty electric appliances (e.g., 1.2 GPM electric pressure washers with 20-foot hoses) intended for outdoor wet-surface operation.
- **WHY:** An inadequate-length integrated power cord encourages users to bridge the distance with an unsealed extension cord across wet work surfaces, creating exposed cord-to-cord junctions that cause electric shock and electrocution.
- **PROOF:** CPSC Recall #27084 (2026-11-12): QIOMALA 1.2 GPM electric pressure washers (model HWT12P) recalled for lacking an adequate-length power cord, encouraging extension cord use and posing shock and electrocution hazards. ([source](https://cpsc.gov/Recalls/2027/QIOMALA-Pressure-Washers-Recalled-Due-to-Serious-Risk-of-Injury-or-Death-from-Shock-and-Electrocution-Hazards))

### `EE-069` — recalled_li_ion_disposal_streams (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER instruct or allow recalled lithium-ion battery packs or sealed Li-ion devices to be discarded in trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** Managing disposal instructions, reverse logistics, or end-of-life containment for lithium-ion battery packs or built-in Li-ion products recalled for overheating or fire hazards.
- **WHY:** Defective or recalled lithium-ion packs present a substantially higher fire risk than normal spent batteries and can ignite inside municipal waste compactors, general recycling streams, or unmonitored retail collection boxes, requiring pre-confirmed municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #27065 (2026-11-05): Bose S1 Pro / S1 Pro+ Lithium-Ion Battery Packs (7 reports of melting, smoke, or fire; 6 property damage) explicitly prohibit trash, curbside recycling, and retail battery recycling box disposal (also CPSC #27009 Gobi Heat and #27011 Kobayashi). ([source](https://www.cpsc.gov/Recalls/2027/Bose-Recalls-Lithium-Ion-Battery-Packs-for-S1-Pro-and-S1-Pro-Bluetooth-Speaker-Systems-Due-to-Risk-of-Injury-from-Fire-and-Overheating-Hazards-0))

### `EE-076` — recalled_li_ion_disposal_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER instruct consumers or technicians to dispose of recalled, fire-prone lithium-ion power banks in household trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** When decommissioning, quarantining, or issuing end-of-life disposal guidance for recalled or explosion-prone lithium-ion battery packs.
- **WHY:** Recalled lithium-ion packs carry an elevated fire and explosion risk; mechanical compaction in trash/recycling streams or unisolated co-mingling in retail battery boxes can trigger violent cell ignition and catastrophic property fires, requiring pre-verified municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #26792 (NEWDERY power bank ZHX-PB22: 9 reports of exploding and igniting including a $2 million property-damage fire and 1 burn injury; CPSC explicitly prohibits trash, curbside, and retail battery recycling box disposal). ([source](https://cpsc.gov/Recalls/2026/NEWDERY-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Risk-of-Serious-Injury-Sold-on-Amazon))

### `EE-083` — tube_amp_metal_base_electrocution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install or operate aftermarket metal-base vacuum tubes in vacuum-tube headphone amplifiers unless the socket and chassis circuit are engineered and verified to keep the exposed metal base isolated from live voltages.
- **WHEN:** When tube-rolling or servicing vacuum-tube audio amplifiers such as the AudioLineOut Studio Six (model ST6) originally supplied with non-electrified factory tubes.
- **WHY:** Replacing originally supplied vacuum tubes with aftermarket metal-base tubes in an unisolated socket/amplifier design allows the bare exterior metal base of the tube to become electrified, creating an exposed live conductor that poses a risk of serious injury or death from electrocution.
- **PROOF:** CPSC Recall #26720 (2026-08-27): AudioLineOut Studio Six Headphone Amplifiers (model ST6) ([source](https://cpsc.gov/Recalls/2026/AudioLineOut-Recalls-Studio-Six-Headphone-Amplifiers-Due-to-Risk-of-Serious-Injury-or-Death-from-Electrocution-Hazard))

### `EE-086` — conduit_raceway_fill (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER exceed NEC Chapter 9 Table 1 conduit fill limits—53% for 1 conductor, 31% for 2 conductors, and 40% for more than 2 conductors (e.g., max 16 #12 THHN wires in 3/4-inch EMT per Annex C Table C.1).
- **WHEN:** Sizing EMT or other raceways and pulling bundled circuit conductors into a commercial panel or enclosure.
- **WHY:** Overfilling a raceway eliminates the 60% free air space needed to dissipate heat from current-carrying conductors, trapping heat that destroys insulation and damages wires during pulls while failing inspector measurement checks at conduit entries.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) and Electrician U (How to Master Commercial Panel Wiring, part 1) on NEC Chapter 9 Table 1 (53-31-40 rule) and Annex C Table C.1. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-093` — overcurrent_protection_sizing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install an overcurrent protective device exceeding NEC 240.4(D) hard ceilings (such as the 30-amp maximum ceiling) on small copper conductors regardless of Table 310.16 ampacities.
- **WHEN:** Selecting circuit breaker sizes for small-gauge branch-circuit copper conductors inside a panelboard.
- **WHY:** NEC 240.4(D) sets strict maximum overcurrent ceilings regardless of higher 75°C or 90°C ampacity values in Table 310.16; oversizing the breaker relative to conductor gauge and terminal ratings permits dangerous overheating before tripping and fails panel inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) warning that NEC 240.4(D) imposes hard breaker ceilings (30A max) that override Table 310.16 ampacity ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-095` — multiwire_branch_circuits (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER land the two hot conductors of a Multiwire Branch Circuit (MWBC) sharing a neutral onto the same phase leg in a panelboard.
- **WHEN:** Terminating two ungrounded conductors that share a common neutral onto breakers in a multi-phase panel.
- **WHY:** On opposite phases, the shared neutral carries only the difference between the two hot currents; when landed on the same phase, the neutral carries the additive combined current of both circuits simultaneously, severely overheating the neutral and creating a fire hazard.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) explaining how landing MWBC hots on the same phase overloads the shared neutral and causes fires. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-096` — multiwire_branch_circuits (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER terminate a Multiwire Branch Circuit (MWBC) with a shared neutral on separate single-pole breakers without a two-pole breaker or handle tie providing a common disconnecting means.
- **WHEN:** Installing or servicing shared-neutral multiwire branch circuits inside a distribution panelboard.
- **WHY:** Without a common disconnecting means per NEC 210.4(B), switching off one breaker leaves the companion hot energized and returning current on the shared neutral, creating an unexpected electrocution hazard when opening the neutral downstream and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) noting inspectors check every panel for shared neutrals lacking NEC 210.4(B) handle ties. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-104` — dc_inverter_current_calculation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use nominal or resting battery voltage (e.g., 12.8V) when calculating maximum inverter draw for fuse and cable sizing; use loaded sagged voltage (e.g., 12.0V).
- **WHEN:** Computing peak DC continuous current (inverter watts divided by efficiency and voltage) to size main battery fuses and conductors.
- **WHY:** Constant-power inverters pull higher amperage as battery terminal voltage drops under heavy load; using 12.8V nominal instead of 12.0V underestimates peak DC draw (e.g., 173.6A vs. 185A at 2,222W DC), risking undersized fuses and overheated conductors.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly uses 12V rather than 12.8V nominal in his 2,000W inverter calculation (2,222W / 12V = 185A) to account for voltage drop under load. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-105` — dc_fuse_voltage_rating (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install 32V-rated automotive fuses (MIDI, MEGA, or ANL) on a 48V LiFePO4 battery system.
- **WHEN:** Protecting a nominal 48V LiFePO4 battery bank (which charges up to ~58V DC) against overcurrent or short-circuit faults.
- **WHY:** When circuit voltage exceeds a fuse's 32V DC arc-extinction rating, blowing the element does not guarantee circuit disconnection; the 48V–58V potential sustains an electrical arc across the blown gap, continuing to conduct fault current until cables melt and burn down vans, garages, or cabins.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): warns that standard 32V MIDI, MEGA, and ANL fuses fail to extinguish arcs on 48V banks—requiring 58V MRBF (small banks), 125V+ Class T, or NH00/NT00 fuses—and notes 32V fuses on 48V systems burn down vans, garages, and cabins. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-106` — lifepo4_short_circuit_interrupt_rating (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use a standard 32V MEGA fuse (2,000A interrupt rating) on high-capacity LiFePO4 banks whose dead-short current exceeds 2,000A (such as a 314Ah 12V bank).
- **WHEN:** Choosing fuse topology for low-internal-resistance LiFePO4 batteries where potential fault current approaches ~10x Ah capacity (or Vmax / internal resistance).
- **WHY:** LiFePO4 cells have milliohm internal resistance (e.g., 6.66 mΩ at 14.6V = 2,200A single-battery fault current, and far higher in parallel); exceeding the fuse's Short Circuit Current Interrupt Rating (ICC) turns the fuse into an arcing welding rod that keeps conducting until wires melt and catch fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): measures a 12V 314Ah LiFePO4 battery at 6.66 mΩ internal resistance (14.6V / 0.00666Ω = 2,200A fault current), disqualifying a 250A 32V MEGA fuse whose interrupt rating is capped at 2,000A. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-107` — lifepo4_bms_short_circuit_limits (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a LiFePO4 battery's internal BMS to interrupt a dead short circuit in place of an appropriately rated Class T, NH00, or MRBF fuse.
- **WHEN:** Designing primary short-circuit protection for single or multi-battery LiFePO4 banks capable of multi-thousand-amp fault currents.
- **WHY:** Relying on BMS MOSFET switching for short-circuit interruption is a marketing myth; instantaneous multi-thousand-amp fault currents from low-resistance LiFePO4 cells can overwhelm or weld solid-state BMS protection before disconnecting, leaving the short live and igniting cabling.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly rejects BMS short-circuit protection as 'marketing' after demonstrating 2,200A+ fault currents from a single 12V LiFePO4 battery. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-108` — dc_circuit_breaker_selection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use cheap automotive circuit breakers with red reset buttons for LiFePO4 battery overcurrent or short-circuit protection.
- **WHEN:** Selecting resettable DC circuit breakers instead of fuses on any 12V, 24V, or 48V LiFePO4 battery-to-inverter circuit.
- **WHY:** Inexpensive automotive resettable breakers have dangerously low short-circuit interrupt ratings and unreliable trip mechanisms; during a real LiFePO4 short circuit dumping thousands of amps, their internal contacts weld shut instead of opening, turning protection into useless 'decoration' while wiring burns.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): flags cheap red-reset-button automotive breakers as untrustworthy because low interrupt ratings cause them to weld shut under real short circuits. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-109` — dc_breaker_voltage_rating (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install a DC circuit breaker rated for '48V max' (even from reputable brands like Blue Sea Systems) on a nominal 48V LiFePO4 battery bank.
- **WHEN:** Choosing a trusted marine/DC thermal-magnetic breaker for a 48V nominal (16S) LiFePO4 system.
- **WHY:** A nominal 48V LiFePO4 battery charges up to ~58V DC, exceeding a 48V-max breaker's rated voltage by ~10V; attempting to interrupt a fault above rated voltage risks sustained internal arcing and failure to clear the circuit, requiring a high-voltage DC MCCB (e.g., 500V DC / 25kA AIC) or Class T/NH00 fuse instead.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): specifically warns against using a Blue Sea Systems 48V-max breaker on a 48V LiFePO4 bank because charging hits ~58V above specification. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-111` — parallel_battery_fusing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT connect multiple LiFePO4 batteries in parallel using only one shared main fuse; NEVER omit an individual positive fuse on each parallel battery.
- **WHEN:** Wiring two or more LiFePO4 batteries in parallel onto a common busbar or inverter bank.
- **WHY:** Without a per-battery positive fuse, an internal short in one battery or its feeder cable causes every other healthy parallel battery to dump thousands of amps of combined fault current straight into that single shorted branch, bypassing any downstream main inverter fuse and causing catastrophic fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): recommends placing an individual fuse off each parallel battery's positive terminal so a single shorted battery or cable cannot short-circuit the rest of the bank. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-112` — dc_cable_ampacity_insulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT size DC battery cables without verifying the conductor insulation's temperature rating (90°C PVC vs. 105°C welding cable vs. 200°C silicone) and ensuring cable ampacity exceeds the fuse rating.
- **WHEN:** Selecting wire gauge (AWG or mm²) between a LiFePO4 battery, its main fuse (e.g., 250A), and the inverter.
- **WHY:** Conductor ampacity depends heavily on insulation thermal limits: a 250A circuit requires 1/0 AWG (50 mm²) with 105°C synthetic rubber welding cable, whereas 90°C PVC insulation needs 4/0 AWG (120 mm²); picking 1/0 AWG PVC cable allows the conductor to overheat and melt before a 250A fuse blows.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): contrasts 1/0 AWG (50 mm²) 105°C welding cable against 4/0 AWG (120 mm²) 90°C PVC cable for the exact same 250A battery fuse. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-125` — fuse_breaking_capacity_aic (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER choose a LiFePO4 battery fuse by amp rating and 32 V voltage rating alone while ignoring its short-circuit breaking (interrupting) capacity.
- **WHEN:** When choosing between AMI, MIDI, MEGA, AMG, or ANL fuse types for a low-impedance 12 V or 24 V lithium battery bank.
- **WHY:** Lithium batteries can discharge thousands of amps in a fraction of a second during a dead short; if a fuse's breaking capacity is too low, the arc bridges the melted element—turning the fuse into a welding rod that keeps conducting fault current and causes a fire.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", parts 2–3) describes low-breaking-capacity fuses turning into a "welding rod" under lithium short circuits and recommends ANL fuses (~6000 A breaking capacity, 2–3x higher than alternatives). ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-127` — bms_cutoff_vs_dedicated_fuse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on cheap generic inline DC circuit breakers or the battery BMS's electronic cutoff as your primary high-energy short-circuit protection.
- **WHEN:** When designing primary short-circuit and fire protection for high-current 12 V–24 V LiFePO4 battery installations.
- **WHY:** BMS electronic cutoffs may react too slowly or fail under massive dead-short surges, while low-grade inline circuit breakers lack adequate interrupting capacity and fail to clear high-energy lithium faults safely before cables ignite.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 3) explicitly warns against trusting cheap inline circuit-breaker products or relying solely on BMS cutoff responsiveness instead of a high-breaking-capacity ANL fuse. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-129` — breaker_aic_welded_closed_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deploy a low-breaking-capacity (1,000–2,000 A AIC) 48 V DC breaker on a large LiFePO4 bank, and NEVER assume toggling its handle open actually cut power after a fault.
- **WHEN:** When selecting or inspecting 48 V DC overcurrent protection on multi-kWh lithium banks instead of 10,000–25,000 A MCCBs or Class T fuses.
- **WHY:** Fault currents exceeding a 1,000–2,000 A breaker's breaking capacity weld its internal contacts shut; manual open/close handle cycling appears functional while 300+ A continues flowing, heating the breaker past 310°F until it melts and ignites.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) demonstrated a 48 V low-AIC breaker welding closed during a dead short—passing 300 A regardless of handle position and exceeding 310°F on his thermal camera toward melting. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-140` — dc_thermal_breaker_response_time (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on slow thermal circuit breakers to protect lithium batteries against fast dead-short surges when electronic BMS protection is bypassed or absent.
- **WHEN:** When designing primary short-circuit protection for lithium battery systems subject to rapid high-current fault surges.
- **WHY:** Thermal breakers rely on heat accumulation and react far slower than solid-state BMS protection; during a dead short, they fail to trip before the BMS cuts out or before destructive arcing and downstream heating occur.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") demonstrated during 88 kWh short-circuit tests that the battery thermal breakers failed to trip while the electronic BMS reacted far faster to interrupt the fault. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-141` — parallel_bms_short_circuit_behavior (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume scaling a BMS-protected bank from 30 kWh to 88 kWh guarantees higher sustained fault current to clear an upstream fuse.
- **WHEN:** When sizing main bank fuses across paralleled BMS-protected lithium batteries (e.g., comparing 30 kWh vs. 88 kWh banks).
- **WHY:** Paralleled BMS units on an 88 kWh bank can detect the dead short simultaneously and shut down faster than a smaller 30 kWh bank—producing an even smaller arc and failing to deliver the multi-second current required to trip a 500 V / 20,000 A fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") found the 88 kWh dead short produced a smaller arc than the 30 kWh bank and still left high-AIC breakers untripped because all parallel BMS units detected the fault and shut off simultaneously. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-146` — breaker_failure_dead_zone (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER place protection CTs on only one side of a power circuit breaker without dedicated dead-zone/end-fault protection and direct transfer trip to the remote/adjacent source.
- **WHEN:** When designing substation buswork, live-tank or single-CT dead-tank breaker bays, and IEEE C37.119 breaker-failure (50BF) schemes.
- **WHY:** A fault physically located between the open breaker contacts and a single-side CT lies outside the open breaker's interrupted current path; the local breaker opens as commanded so 50BF drops out or sees zero current on that side, yet the remote line or bus continues feeding the un-cleared dead-zone fault into a catastrophic prolonged arc flash.
- **PROOF:** IEEE Std C37.119 and IEEE PSRC breaker-failure guides document the CT-to-breaker dead zone (and live-tank support-column flashovers), requiring overlapping CT zones, end-fault logic, or column ground-fault protection to prevent uncleared arc flashes. ([source](https://www.pes-psrc.org/kb/report/092.pdf))

### `EE-148` — ct_saturation_50bf_dropout (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit zero-crossing holdover / saturation-restraint extensions or 52a backup supervision on 50BF overcurrent detectors fed by CTs that can saturate on high-DC-offset faults.
- **WHEN:** When configuring 50BF current supervision on high-fault-current feeders or breaker-and-a-half bays where extended clearing escalates arc-flash incident energy.
- **WHY:** During severe DC-offset saturation, secondary CT current collapses to near zero for large fractions of each cycle; if the 50BF overcurrent element drops out during these zeroed portions of the waveform, it resets the 50BF timer repeatedly, completely blinding breaker-failure backup while a stuck breaker sustains an escalating arc flash.
- **PROOF:** IEEE C37.119 and PSRC 50BF protection practices mandate zero-crossing dropout extensions, saturation-tolerant filtering, and hybrid 52a/re-trip logic to prevent CT saturation from resetting the 50BF timer during stuck-breaker faults. ([source](https://www.pes-psrc.org/kb/report/092.pdf))

### `EE-150` — subzero_lithium_plating (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER permit high C-rate charging below 0 C based solely on pack voltage limits without active pre-heating or impedance-derived anode potential bounds
- **WHEN:** Designing BMS fast-charge derating curves and pre-conditioning logic for cold-climate EV and stationary Li-ion packs
- **WHY:** Below 0 C, sluggish Li+ intercalation kinetics and elevated electrolyte viscosity drive the local graphite surface potential negative versus Li/Li+ even while cell terminal voltage appears within spec, depositing metallic lithium onto the anode.
- **PROOF:** Electrochemical extreme-fast-charging studies (NIH/PMC) confirm sub-zero high-rate charging increases electrolyte viscosity and charge-transfer overpotential, pushing local graphite anode potential below Li/Li+ equilibrium and plating metallic lithium (nih.gov). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675798/))

### `EE-152` — dendrite_separator_isc (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a sub-zero fast-charge event that completes without immediate fault as benign when lithium plating diagnostics are absent
- **WHEN:** Validating BMS state-of-health (SoH) and latent internal-short detection across multi-cycle fleet operation
- **WHY:** Plated lithium grows in needle-like or mossy dendritic morphologies that propagate across later normal cycles until physically puncturing the porous polymer separator, creating a microscopic internal short whose intense Joule heating triggers full-cell melt at 130-150 C.
- **PROOF:** MDPI and NIH/PMC dendrite failure studies establish that mossy and needle-like plated lithium dendrites elongate over subsequent charge-discharge cycles until piercing the polymer separator, causing localized Joule heating, SEI failure, and separator melt at 130-150 C (mdpi.com). ([source](https://www.mdpi.com/2304-6740/14/5/138))

### `EE-019` — grounding (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT float a benchtop oscilloscope (defeating its earth ground) to probe mains/wall-powered equipment.
- **WHEN:** Measuring waveforms on wall-powered units under test with a benchtop oscilloscope that has exposed BNC ground shells, probe ground clips, or auxiliary cables (such as RS-232 to a PC).
- **WHY:** Floating a large chassis puts hazardous potential on exposed BNC connectors and probe ground clips. Moreover, forgotten peripheral links like RS-232 to an earth-grounded PC silently re-ground the scope; attaching the probe clip to a non-earth DUT node immediately shorts it to earth and blows a fuse (or worse). Isolate the DUT with an isolation transformer or use a battery-powered handheld scope instead.
- **PROOF:** Answer warns floating a large scope "would include exposed ground on the BNC connectors and the probe ground clips" creating danger, and notes "a permanent RS-232 connection to my computer" means "The scope would actually not be floating. At best a fuse would pop when it is first connected to a wall powered unit under test in the wrong place." ([source](https://electronics.stackexchange.com/a/27076))

### `EE-020` — grounding (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT attach an earth-referenced oscilloscope's ground clip to arbitrary nodes of a wall-powered circuit as if it were an isolated multimeter.
- **WHEN:** Probing AC wall-powered equipment using a standard earth-referenced benchtop oscilloscope.
- **WHY:** Unlike an isolated multimeter, the scope's ground clip clamps the probed node directly to earth ground, shorting any non-earth node or elevating other parts of the DUT to dangerous ground-referenced potentials.
- **PROOF:** Answer contrasts a "Grounded" multimeter with bench scopes, explaining "Once the scope is connected, it provides a ground reference to that part of the circuit so other parts could then be at high ground-referenced voltages, which could be dangerous" and warns against "placing the grounding clip incorrectly". ([source](https://electronics.stackexchange.com/a/27076))

### `EE-120` — inverter_dc_capacitor_precharge (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER connect an off-grid inverter above 1700–2000 W (or any 24 V / 48 V+ inverter) directly to a LiFePO4 battery bank without pre-charging its capacitors through a 25 W 30 Ω resistor.
- **WHEN:** When commissioning or reconnecting a high-wattage or higher-voltage (24 V, 48 V+) DC-to-AC inverter to a LiFePO4 battery bank.
- **WHY:** Empty inverter input capacitors draw a massive instantaneous inrush surge from low-impedance lithium cells that damages the battery BMS protection circuit and strikes a violent arc capable of vaporizing terminal metal into molten ejecta toward your eyes.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 1) displays a cratered, vaporized battery terminal destroyed by direct-connecting a 48 V 5 kW inverter without a 25 W 30 Ω pre-charge resistor. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-121` — inverter_capacitor_discharge (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT dead-short a disconnected high-voltage inverter's negative lead onto its positive terminal to bleed capacitors; discharge it through a 30–50 Ω resistor instead.
- **WHEN:** When disconnecting a 24 V, 48 V, or higher-voltage inverter from a battery bank for maintenance, transport, or rewiring.
- **WHY:** Inverter DC bus capacitors retain significant stored electrical potential for weeks or months after disconnecting the battery; shorting the negative lead directly to positive creates a high-current arc that damages terminals and stresses internal components.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 2) demonstrates bleeding a disconnected inverter's negative lead onto its positive terminal through a 30 Ω (or 50 Ω) resistor so subsequent direct contact produces no spark. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-131` — breaker_mechanical_trip_indication (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on a breaker's external reset arm position alone to diagnose whether a circuit tripped or cleared during a 300 A+ DC fault.
- **WHEN:** When testing, troubleshooting, or resetting DC circuit breakers on lithium battery systems after an overcurrent or short-circuit event.
- **WHY:** Marginal or stressed DC breakers can fail to trip consistently on a first 300 A surge or open their internal contacts without flipping out the external reset lever, creating deceptive circuit-state readings during live fault recovery.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) observed one breaker fail to trip on its initial 300 A test before tripping on retry, and another breaker disconnect current internally while its reset arm failed to flip out. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-133` — lifepo4_bms_fault_recovery (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a BMS-protected lithium battery bank is safely de-energized just because dead-shorted terminal voltage drops below 1 V.
- **WHEN:** Immediately after an overcurrent or dead-short fault trips a parallel BMS-protected LiFePO4 battery bank.
- **WHY:** Electronic BMS overcurrent protection interrupts the fault faster than thermal breakers, dropping bus voltage below 1 V, then automatically resets and re-energizes the bank after a few seconds—creating an unexpected live-bus re-arc and electrocution hazard.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted an 88 kWh bank, measured below 1 V after BMS shutdown, and observed the batteries beep, auto-reset, and restore bus voltage a few seconds later. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-004` — digital_signal_integrity (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT allow parasitic oscillation to occur on logic transitions in digital circuits driving edge-sensitive downstream stages.
- **WHEN:** Digital logic gates undergoing switching transitions while driving counters or other edge-triggered sequential stages.
- **WHY:** Self-sustaining oscillation superimposed on a logic transition crosses switching thresholds repeatedly, causing downstream edge-sensitive logic such as counters to register multiple spurious clock/trigger pulses instead of one transition.
- **PROOF:** "In digital circuits, parasitic oscillations may only occur on particular logic transitions and may result in erratic operation of subsequent stages; for example, a counter stage may see many spurious pulses and count erratically." ([source](https://en.wikipedia.org/wiki/Parasitic_oscillation))

### `EE-005` — electromagnetics_power_transmission (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT use thick solid conductors sized solely by DC cross-section for high-frequency AC, RF, or long-distance AC power transmission instead of litz wire, tubular conductors, or HVDC.
- **WHEN:** High-frequency AC/RF windings and transmission lines, or large-diameter 50–60 Hz AC power conductors.
- **WHY:** Changing magnetic fields induce opposing eddy currents that push current exponentially to the outer skin depth, leaving the conductor core carrying negligible current and sharply increasing effective AC resistance and copper loss/weight.
- **PROOF:** "It is caused by opposing eddy currents induced by the changing magnetic field resulting from the alternating current... Skin effect reduces the effective cross-section of the conductor and thus increases its effective resistance. At 60 Hz in copper, skin depth is about 8.5 mm. At high frequencies, skin depth becomes much smaller." ([source](https://en.wikipedia.org/wiki/Skin_effect))

### `EE-022` — ic_reliability_cmos (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow voltage on an input or output pin of a CMOS/MOSFET digital IC to exceed a supply rail by more than one diode drop (including from ESD or voltage spikes).
- **WHEN:** Digital ICs built with complementary PMOS/NMOS output drivers exposed to I/O overvoltage spikes, rail transients, or ESD.
- **WHY:** Exceeding the rail by >1 diode drop forward-biases the parasitic PNPN thyristor formed by adjacent PMOS and NMOS structures, locking both parasitic transistors into mutual saturation as a low-impedance rail-to-rail short that persists until power-down or overcurrent destruction.
- **PROOF:** "A common cause of latch-up is a positive or negative voltage spike on an input or output pin of a digital chip that exceeds the rail voltage by more than a diode drop... triggering a parasitic structure... equivalent to a thyristor (or SCR), a PNPN structure... They both keep each other in saturation... until a power-down." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-025` — manufacturing_stress_relief (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT leave un-annealed cold-working residual stresses or high crevice stress concentrations in metal alloys intended for mildly corrosive service environments.
- **WHEN:** Cold-worked, tightly assembled, or crevice-loaded alloy hardware exposed to chemical process environments.
- **WHY:** Locked-in fabrication or assembly tensile stress supplies the mechanical driving force needed for trace corrosive species to nucleate and propagate stress-corrosion cracks prematurely without external overload.
- **PROOF:** "The stresses can be the result of the crevice loads due to stress concentration, or can be caused by the type of assembly or residual stresses from fabrication (e.g. cold working); the residual stresses can be relieved by annealing or other surface treatments." ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-031` — metallurgy_structural_integrity (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT subject stressed high-strength steels (or Fe, Ni, Ti, Co, or Pd alloys) near room temperature (< 150 °C) to atomic hydrogen sources such as acid pickling, aqueous corrosion, or cathodic protection.
- **WHEN:** High-strength steel or susceptible alloy parts under applied or residual tensile stress at low strain rates around ambient temperature.
- **WHY:** Small atomic hydrogen rapidly permeates the metal lattice and lowers the critical stress required for crack initiation and propagation, causing sudden brittle fracture well below normal ductile limits.
- **PROOF:** "Hydrogen embrittlement is maximised at around room temperature in steels, and most metals are relatively immune to hydrogen embrittlement at temperatures above 150 °C. Hydrogen embrittlement requires the presence of both atomic ('diffusible') hydrogen and a mechanical stress to induce crack growth... higher-strength steels are more susceptible" ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `EE-046` — power_grid_operations (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT delay requesting import/load reduction while parallel transmission corridors carry redistributed overload current inside a short stability window.
- **WHEN:** Following an automatic N-1 trip of a heavily loaded cross-border or regional high-voltage AC tie-line (e.g., 400 kV).
- **WHY:** Power diverted onto parallel interconnect paths can exceed their continuous rating with only a brief thermal/stability grace period (~15 minutes); spending minutes troubleshooting before shedding load leaves insufficient time to execute demand cuts, triggering cascading trips and total grid collapse.
- **PROOF:** In the 2003 Italy blackout, after the 400 kV Lukmanier line tripped, redistributed current overloaded parallel French lines that could hold stably for ~15 min; waiting 10 min before requesting GRTN load reduction (which took another 10 min) exceeded the window and blacked out 56 million people across Italy for 12 hours. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-049` — power_protection_design (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT select fuses or circuit breakers solely from steady-state full-load current ratings for AC motors, transformers, or power converters with input capacitance.
- **WHEN:** Switch-on energization of inductive machines, transformers, or capacitive-input power supplies.
- **WHY:** Initial magnetizing or capacitor-charging surge currents exceed steady-state current by multiple times for several cycles, causing fast steady-state-sized protection to nuisance-trip on normal startup if inrush tolerance is ignored.
- **PROOF:** "Alternating-current electric motors and transformers may draw several times their normal full-load current when first energized, for a few cycles... Power converters also often have inrush currents much higher than their steady-state currents, due to the charging current of the input capacitance." ([source](https://en.wikipedia.org/wiki/Inrush_current))

### `EE-051` — power_sequencing_digital (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT sequence multi-rail systems such that active data lines drive a digital IC whose power supply rails have not yet reached nominal voltage.
- **WHEN:** Power-up transients in multi-voltage-domain boards and mixed-rail digital systems.
- **WHY:** Signals arriving on I/O pins before the receiving IC's supply rail rises exceed the unpowered rail plus a diode drop, breaking down internal junctions and firing parasitic SCR latch-up across the device.
- **PROOF:** "This frequently happens in circuits which use multiple supply voltages that do not come up in the required sequence on power-up, leading to voltages on data lines exceeding the input rating of parts that have not yet reached a nominal supply voltage." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-054` — signal_integrity_pcb (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT share a non-zero-impedance signal return path across multiple electrical circuits or channels.
- **WHEN:** In PCBs, structured cabling, audio electronics, or integrated circuits where multiple signal channels share a return conductor.
- **WHY:** Return currents from one channel flowing through the shared return path's finite resistance and inductance generate a voltage drop across that impedance, directly superimposing interference onto every other channel referencing the same return.
- **PROOF:** Wikipedia Crosstalk states: 'In electrical circuits sharing a common signal return path, electrical impedance in the return path creates common impedance coupling between the signals, resulting in crosstalk.' ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `EE-024` — manufacturing_metallurgy (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER weld susceptible steels with damp welding rods or perform poorly controlled electroplating without controlling surface atomic hydrogen ingress.
- **WHEN:** Fabricating, welding, acid-etching, or electroplating steels and susceptible alloys that retain fabrication residual stresses.
- **WHY:** Electrochemical plating reactions or moisture contacting molten weld metal generate atomic hydrogen directly at the metal surface, where it dissolves quickly at room temperature and combines with residual stress to trigger hydrogen-induced cracking.
- **PROOF:** "Hydrogen can also be introduced during manufacturing by the presence of moisture during welding or while the metal is molten. The most common causes of failure in practice are poorly controlled electroplating or damp welding rods." ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

## Tier A — Empirical Failure Modes & Postmortems (20)

### `EE-101` — mixed_signal_pcb_grounding (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT split the ground plane between analog and digital sections on a mixed-signal PCB; use a single continuous solid ground plane instead.
- **WHEN:** Designing or troubleshooting mixed-signal PCBs containing both analog and digital circuits, especially when trying to prevent or fix EMI failures.
- **WHY:** Splitting the ground plane between analog and digital domains causes EMI problems on real boards; Rick Hartley eliminated EMI failures across roughly two dozen boards simply by removing their ground splits, and Robert Feranec confirmed encountering the exact same EMI failure mode.
- **PROOF:** Rick Hartley and Robert Feranec (Fedevel Academy, 'Ground in PCB Layout - Separate or Not Separate?'): Hartley states he has never split analog and digital grounds since starting PCB design in 1977 and resolved roughly two dozen EMI cases by removing ground splits, which Feranec corroborates from his own experience. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-149` — sympathetic_inrush_ferroresonance (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER energize unloaded transformers through series-graded open breakers, single-pole switching, or parallel to already-energized banks without checking 87T 2nd-harmonic blocking and EMT ferroresonance damping.
- **WHEN:** When planning substation energization sequences during black-start restoration or parallel transformer switching in low-short-circuit networks.
- **WHY:** Switching a parallel bank induces transient DC-offset sympathetic inrush in the already-energized transformer—potentially tripping healthy 87T differential relays—while energizing an unloaded saturable iron core through breaker grading capacitance or open-phase coupling excites chaotic ferroresonance overvoltages that rupture surge arresters and transformer insulation.
- **PROOF:** RTDS/CIGRE and IntechOpen/IEEE PSRC transformer transient analyses document sympathetic inrush misoperations on 87T relays and destructive multi-per-unit ferroresonance overvoltages during unbalanced or series-capacitive switching. ([source](https://www.rtds.com/technology/case_studies/generator-and-transformer-protection---bc-hydro))

### `EE-059` — pcb_esd_dfm (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT hardwire a peripheral's USB shield directly in solid copper without a 0 Ω resistor footprint (or configurable link) assuming the host obeys single-end shield grounding.
- **WHEN:** During PCB layout of any shielded-connector device (USB, Ethernet) facing 4 kV+ ESD compliance testing or unknown upstream hosts.
- **WHY:** Upstream hosts frequently violate the convention that only the host grounds the shield; committing solid copper prevents post-layout swapping between direct ground, RC termination, or isolation if ESD contact-discharge tests fail or ground-loop currents emerge.
- **PROOF:** Answer cites real-world ESD test failures on a stainless-steel-housed device that only passed 4 kV contact discharge after adding an RC link and metal contact tab, and advises always placing a 0 Ω resistor on shield-to-ground because host compliance cannot be assumed. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-087` — mixed_gauge_conduit_fill (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use NEC Chapter 9 Annex C fill tables (such as Table C.1 for EMT) to determine conduit capacity when pulling conductors of different wire gauges in the same raceway.
- **WHEN:** Planning commercial conduit pulls that combine different conductor sizes (e.g., one #3 AWG and three #6 AWG) inside a single raceway.
- **WHY:** Annex C tables are pre-figured solely under the assumption that every conductor in the conduit is the exact same gauge; applying them to mixed-gauge pulls yields wrong conductor limits that exceed the 40% volume allowance, risking jammed pulls, insulation damage, and overheating.
- **PROOF:** Electrician U (How to Master Commercial Panel Wiring: Tips Electricians Swear By, part 1) warning that Annex C Table C.1 assumes uniform wire size and requires a different calculation method for mixed gauges like a #3 AWG with three #6 AWG conductors. ([source](https://www.youtube.com/watch?v=_SbQcswuzns))

### `EE-092` — conduit_strapping_support (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER install Electrical Metallic Tubing (EMT) without support within 3 feet of every box, cabinet, conduit body, or termination point and at intervals not exceeding 10 feet along the run.
- **WHEN:** Routing and strapping EMT raceway runs between junction boxes, panels, or conduit bodies.
- **WHY:** Unsupported EMT exerts mechanical leverage and stress on connectors, locknuts, and termination hubs, risking pulled-apart couplings or broken grounding continuity through the raceway and failing NEC 358.30 inspection checks.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 358.30 EMT strapping distances. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-098` — grounding_electrode_sizing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT confuse the Grounding Electrode Conductor (GEC, sized per NEC Table 250.66) with the Equipment Grounding Conductor (EGC, sized per Table 250.122) when sizing service grounding.
- **WHEN:** Sizing conductors from service equipment to earth electrodes (rods, pipes, plates) versus circuit fault-clearing conductors inside conduit.
- **WHY:** The GEC connects the panel to earth to stabilize voltage and handle lightning surges (capped at 6 AWG copper per NEC 250.66(A) when feeding only a rod, pipe, or plate), whereas the EGC clears internal faults; applying the wrong table causes mis-sized grounding conductors that fail service inspections.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) distinguishing Table 250.66 / 250.66(A) (6 AWG copper cap for rod/pipe/plate-only connections) from Table 250.122 EGC sizing. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-102` — mixed_signal_pcb_layout_partitioning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pack analog and digital circuits tightly together or route analog traces into the digital area (or vice versa), even over a unified solid ground plane.
- **WHEN:** Laying out components and routing signals on a mixed-signal PCB with a single unsplit ground plane, or after removing a ground split during EMI remediation.
- **WHY:** Placing analog and digital sections too close together with traces crossing into the opposing region allows high-frequency digital harmonic energy to couple into analog signals and make them misfire or malfunction until the circuits are separated and the crossing traces are rerouted.
- **PROOF:** Rick Hartley (with Robert Feranec, 'Ground in PCB Layout - Separate or Not Separate?'): cites the sole case in his career where removing a ground split caused a circuit malfunction because analog and digital parts were too close together with traces crossing between domains; separating the circuits and rerouting those traces stopped the misfiring. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-110` — dc_mccb_load_switching (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use a DC molded case circuit breaker (MCCB) as an everyday on/off switch to break full continuous inverter load.
- **WHEN:** Isolating a high-voltage/high-amperage LiFePO4 battery bank protected by a DC MCCB (e.g., 500V DC, 600A, 25kA interrupt rating).
- **WHY:** Opening an MCCB repeatedly under full DC load draws heavy internal arcs across the contacts, degrading contact surfaces and risking premature breaker failure; shutting down loads/inverters first before opening the breaker preserves contact integrity.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): advises against switching DC MCCBs under full load, instructing users to turn off loads first before opening the breaker. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-113` — system_voltage_architecture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT build a 12V battery system for inverters larger than 2,000W (e.g., 3,000W+ loads); step up to 24V or 48V instead.
- **WHEN:** Architecting nominal DC bus voltage for an off-grid solar/inverter installation exceeding 2,000W AC output.
- **WHY:** At 12V, pushing past 2,000W drives DC currents into 'the red zone' (>200A–300A+), forcing massive, prohibitively expensive cabling (4/0 AWG+), oversized fuses, and heavy voltage-drop/heat losses that disappear when doubling or quadrupling system voltage to 24V or 48V.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): caps his 12V recommendation at 2,000W maximum and directs anyone needing a 3,000W+ inverter to 24V or 48V to avoid expensive oversized cables. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-118` — lifepo4_bms_serviceability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT build long-term solar storage around sealed LiFePO4 batteries whose BMS cannot be swapped or replaced with an exact-match spare.
- **WHEN:** When specifying or deploying LiFePO4 battery banks intended for multi-year off-grid or residential solar operation.
- **WHY:** In low C-rate solar cycling, LiFePO4 cells rarely fail before exhibiting minor capacity fade, whereas the BMS electronics are the primary point of failure and will eventually die, stranding healthy cells inside an unserviceable pack.
- **PROOF:** DIY Solar Power with Will Prowse ("The Rules of LiFePO4", part 3) explains that LiFePO4 cell failure is rare while BMS failure is "not if but when," advising buyers to choose swappable-BMS batteries and stock exact-match spare BMS units. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-123` — inverter_dc_current_derating (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT calculate inverter DC fuse and cable current by dividing nominal AC output watts by resting 12.8 V without factoring in inverter inefficiency and voltage sag down to 12.0 V.
- **WHEN:** When computing worst-case continuous DC current for a 12 V LiFePO4 inverter circuit under full rated AC load.
- **WHY:** Omitting conversion losses (e.g., 87% efficiency) and battery voltage sag to 12.0 V underestimates actual DC draw (191.6 A instead of 180 A on a 2000 W load), leading to undersized cables and fuses operating dangerously close to continuous thermal or BMS trip limits.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 1) demonstrates with a Creabest 2000 W inverter at 87% minimum efficiency (2299 W DC / 12 V = 191.6 A vs. 180 A at 12.8 V) against a 200 A Watt Cycle BMS limit. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-138` — battery_busbar_fault_current_sizing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expect 2 AWG interconnects or 500 A-limited battery busbars to sustain thousands of amps long enough to clear high-AIC fuses.
- **WHEN:** When verifying overcurrent protection against high-breaking-capacity (20,000 A) DC fuses rated to require multi-second fault current.
- **WHY:** While an 88 kWh bank with 200 A-rated batteries can surge violently for the first millisecond, 500 A battery busbar limits and 2 AWG interconnecting cables throttle sustained fault current below the thousands of amps for several seconds needed to open high-AIC fuses.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") showed an 88 kWh bank with 500 A busbar limits and 2 AWG ("2 W") cables could not sustain thousands of amps for several seconds to trip a 500 V, 20,000 A breaking-capacity fuse. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-143` — sso_phasor_filter_blind_spot (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on standard fundamental-frequency (50/60 Hz) cosine/Fourier-filtered overcurrent or distance relays to detect and clear subsynchronous oscillations (SSO).
- **WHEN:** When specifying protection and disturbance monitoring for IBR plants or synchronous generators near series-compensated corridors or weak grids.
- **WHY:** Digital distance and overcurrent relays use full-cycle Fourier/cosine bandpass filters centered at 50/60 Hz specifically to reject off-nominal frequencies; as a result, growing 10-40 Hz SSO currents pass invisibly through the protection blind spot until overvoltage or mechanical/converter destruction occurs.
- **PROOF:** CIGRE USNC and ERCOT SSO protection analyses confirm standard digital relay phasor filters attenuate sub-synchronous components, necessitating dedicated sub-harmonic/SSO relays and high-rate point-on-wave monitors. ([source](http://cigre-usnc.org/wp-content/uploads/2015/10/Gong.pdf))

### `EE-145` — gic_relay_87t_24_misoperation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume transformer differential (87T) second-harmonic restraint or unrestrained overexcitation (24 V/Hz) elements behave identically during sustained GIC saturation as during transient energization inrush.
- **WHEN:** When configuring transformer protection (87T, 24 V/Hz, 50/51) for EHV autotransformers and step-up units exposed to geomagnetic storms.
- **WHY:** Unlike decaying energization inrush, GIC half-cycle saturation is quasi-continuous and produces anomalous even/odd harmonic ratios that can confuse legacy 87T restraint or trip unrestrained overcurrent elements, while extreme distorted flux triggers V/Hz (24) overexcitation trips on transformers critically needed to support collapsing grid voltage.
- **PROOF:** DOE/EnerNex/Doble NERC TPL-007 protection analyses document false 24 V/Hz trips, 87T harmonic-restraint anomalies, and 59N/50FP capacitor harmonic trips during GIC saturation events. ([source](https://www.enernex.com/blog/geomagnetic-disturbance-gmd-grid-impact-assessment-studies/))

### `EE-153` — precharge_sequencing_fault (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT transition from precharge to main-positive contactor closure on a fixed timer alone without verifying DC-link ΔV convergence
- **WHEN:** Implementing BMS precharge sequencing across varying DC-link capacitances, temperatures, or downstream loads
- **WHY:** If downstream leakage, low temperature, or a DC-bus short slows capacitor charging, a blind timeout closes the main positive contactor across a large remaining voltage delta instead of >=90-95% pack voltage (ΔV < 20 V), arc-welding the main contacts.
- **PROOF:** TE Connectivity precharge design guidance specifies closing main negative, charging through the precharge resistor until DC-link voltage reaches 90-95% of pack voltage (ΔV < 20 V), and only then closing main positive before opening precharge (te.com). ([source](https://www.te.com/content/dam/te-com/documents/channel/marketing-materials/auto-white-paper-evc-250-main-contactor-english.pdf))

### `EE-154` — dc_arc_extinction_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on standard AC-rated switching or unassisted air-gap contactors to interrupt high-voltage DC fault currents
- **WHEN:** Specifying main disconnect contactors and arc-suppression chambers for 400 V to 1500 V EV and BESS DC buses
- **WHY:** Unlike AC currents that cross zero naturally to quench plasma, unidirectional HVDC sustains a high-energy arc across separating contacts, eroding or welding the contact bridge shut if interrupted under load or fault without magnetic/hermetic arc extinction.
- **PROOF:** Durakool HVDC contactor physics documentation details that DC arcs lack current zero-crossings and sustain plasma across opening gaps, requiring dedicated arc-extinction design and precharge coordination to prevent contact melting and welding (durakool.com). ([source](https://www.durakool.com/media/wqej3oyj/hvdc-contactors-failure-modes.pdf))

### `EE-155` — pyrofuse_welded_contactor_backup (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER depend solely on passive thermal melting fuses as backup isolation for welded HVDC contactors during crashes or mid-range faults
- **WHEN:** Designing redundant galvanic disconnect architectures for high-voltage EV battery packs and BESS racks
- **WHY:** Once a contactor welds closed, the BMS cannot open it; passive thermal fuses require large sustained fault currents (taking seconds or minutes at mid-level faults) and ignore crash or welded-contactor triggers, leaving live HV exposed without <1 ms pyrotechnic severance.
- **PROOF:** Sensata pyrofuse technical specifications show passive thermal fuses take seconds or minutes to melt under overcurrent, whereas an actively triggered pyrofuse fires a micro-gas piston to sever the busbar mechanically in under 1 ms (sensata.com). ([source](https://www.sensata.com/sites/default/files/a/sensata-el-ev-pyrofuse-whitepaper.pdf?cb=ff3aedae))

### `EE-156` — bms_welded_contactor_diagnostics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely exclusively on contactor coil command state or a single auxiliary switch without post-open terminal voltage verification
- **WHEN:** Implementing BMS key-off and fault-isolation safety diagnostics on dual-pole (positive + negative) HVDC packs
- **WHY:** If one pole welds shut while the opposite contactor opens, downstream load voltage collapses and masks the welded pole; the system silently loses double-fault galvanic safety until a ground fault or second-pole failure completes a lethal circuit.
- **PROOF:** Hotson International HVDC BMS architecture guidance mandates continuous monitoring of terminal voltage across contactor poles alongside auxiliary feedback so stuck-closed or welded contactors trigger immediate fault isolation (hotsoninternational.com). ([source](https://www.hotsoninternational.com/anti-welding-of-high-voltage-dc-contactors-in-forklift-battery-packs/))

### `EE-058` — pcb-design (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on a single adjacent pin-to-pin measurement when identifying an unknown fine-pitch SMD IC package.
- **WHEN:** Reverse-engineering or replacing an unidentified SMT component on a PCB where standard IPC-7351 pitches differ by fractions of a millimeter (e.g., 1.0 mm vs. 1.25 mm) using manual calipers or a ruler.
- **WHY:** Measurement uncertainty across a single pin gap easily spans the 0.25 mm difference between close standard pitches, causing package and footprint misidentification; measuring across multiple pins and dividing by the pin count reduces per-pitch measurement error proportionally.
- **PROOF:** Answer warns "it can be difficult to tell (for example) the difference between a 1mm pitch to a 1.25mm pitch. Make sure the measurement is precise, or measure across multiple pins and divide by the number of pins to get the pin pitch." ([source](https://electronics.stackexchange.com/a/334129))

### `EE-114` — lifepo4_bms_sleep_recovery (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT declare a ~0V LiFePO4 battery dead or defective when an auto-sensing charger/inverter-charger refuses to start; wake it with ~14V from a bench supply or 11–14.6V jumper battery first.
- **WHEN:** Troubleshooting an SOK, Ampere Time, Chins, Battle Born, or similar BMS-protected LiFePO4 battery discharged to cutoff where an auto-detecting charger (e.g., AIMS 75A 12V/24V converter) stays off.
- **WHY:** When a LiFePO4 BMS trips low-voltage disconnect, terminal voltage reads ~0V; auto-voltage-selecting chargers/inverter-chargers refuse to engage because they cannot detect whether the bank is 12V or 24V, mimicking a bricked battery even though applying a brief 14V/10A supply or jumper battery wakes the BMS and triggers normal charging.
- **PROOF:** Current Connected ('How to Wake a Sleeping LiFePO4 Battery'): demonstrates on an Amazon customer-returned 0V SOK battery and an AIMS 75A 12V/24V charger that applying 14V at 10A from a bench supply instantly restores 13.5V and triggers the AIMS charger. ([source](https://www.youtube.com/watch?v=TJ_Klwp-JyM))
