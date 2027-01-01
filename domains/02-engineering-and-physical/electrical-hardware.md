# Electrical Engineering & Thermal (`103` walls · `53` code-provable [51.5%] · `50` informal-only · `21` Diamond S3)

> Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (78)

### `EE-006` — emi_shielding_usb (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT isolate a USB connector shield or couple it to shield/logic ground through a resistor or capacitor simply to block ground loops in standard USB hardware.
- **WHEN:** When terminating a USB connector shield on a PCB near the I/O connector section where shield ground ties to logic ground at a single point (or multiple points in an aperture-free solid metal enclosure).
- **WHY:** Effective cable shielding requires the lowest possible inductance/impedance path to shunt common-mode noise; inserting a resistor or capacitor forces high-frequency common-mode currents to divert through parasitic capacitance and radiate into the environment, nullifying the shield.
- **PROOF:** Top answer (35 upvotes) states there is 'rarely... a reasonable reason' to insert resistors or capacitors at the shield-to-ground connection because 'such tactics will prevent ground loops, but they will also rend your shielding all but ineffective' by forcing noise through parasitic capacitance. ([source](https://electronics.stackexchange.com/a/10778))

### `EE-015` — grounding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT leave AC mains neutral floating (unbonded from earth) in a distributed power system under the belief that it isolates users from electric shock.
- **WHEN:** Distributed AC mains power networks serving buildings and neighboring premises.
- **WHY:** In a real distributed system, unknown alternate paths back to the transformer (such as ground faults in neighboring systems) can still complete a circuit through a person touching active; furthermore, a floating neutral allows ground-path shorts to couple across in-house and neighboring premises unpredictably.
- **PROOF:** Answer states "With a floating system it is possible to have a short between both in-house and neighboring systems via the ground path... Turning a light on in your house can cause a light to go on in your neighbors house too" and "in a distributed power system... you have no way to know if there is some other path back to the transformer via a different route... you may be in danger of being electrocuted just as much as if your neutral was grounded." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-034` — mosfet (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER short a MOSFET's body to its source through external package leads instead of directly on the silicon die (or leave the body unshorted under high drain current).
- **WHEN:** High-current MOSFET switching or CMOS operation where non-zero Rds(on) generates substantial channel voltage drop.
- **WHY:** A MOSFET contains a parasitic NPN BJT (and CMOS contains PNPN parasitic thyristors). High drain current across Rds(on) creates enough voltage drop to forward-bias the body-source junction, turning the device into a BJT or triggering CMOS latchup; external shorting leads introduce parasitic inductance and resistance that fail to firmly clamp the parasitic BJT's base-emitter junction.
- **PROOF:** Answer explains "If the drain current is high, then the voltage across the channel... can also be high, because R_DS(on) is non-zero. If it's high enough to forward-bias the body-source diode, you don't have a MOSFET anymore: you have a BJT" (and in CMOS, a "parasitic thyristor" causing "latchup"), adding that external shorting leads add "high parasitic inductance and resistance, making the 'holding off' of the parasitic BJT not so strong. Instead, you short them right at the die." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-045` — power_electronics_mosfet (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT equate MOSFET 'saturation' (V_DS > V_GS - V_TH) with a fully closed switch, or expect raising V_GS to increase load current once R_DS drops far below the series load resistance.
- **WHEN:** When switching a series-resistor-limited load (e.g., LED + R1) with an NMOS transistor and sweeping V_GS above V_TH.
- **WHY:** In MOSFET saturation (V_DS > V_GS - V_TH), the channel acts as a constant current source rather than a low-resistance switch; once gate overdrive drives R_DS much smaller than series load R1, the voltage divider R1 / (R1 + R_DS) drops virtually the entire rail across R1 (pulling V_DS near 0 V), so R1 fixes the current and further V_GS increases produce zero additional current.
- **PROOF:** Answer (37 upvotes) clarifies that MOSFET saturation behaves like a V_DS-independent current source, and in an LED + series resistor R1 circuit, once V_GS ≈ 4 V makes R_DS << R1, R1 drops ~10 V of the 12 V supply and caps current regardless of higher V_GS. ([source](https://electronics.stackexchange.com/a/18904))

### `EE-137` — dc_fuse_coordination_wire_heating (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assume small supply cables or a 30 kWh BMS-limited bank will trip high-capacity DC fuses before sustaining an uncontrolled arc.
- **WHEN:** When coordinating high-breaking-capacity fuses (such as 500 V, 20,000 A rated fuses) on BMS-protected battery banks with small conductors.
- **WHY:** Small supply conductors rapidly heat up under fault current, raising their electrical resistance and throttling the current below the fuse's multi-second trip threshold—allowing a dangerous sustained arc without ever blowing the fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted a 30 kWh BMS-protected bank across test fuses and produced a sustained hot arc without tripping the fuses because heating wires increased resistance and limited current. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-142` — ccvt_subsidence_zone1_overreach (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER set instantaneous Zone-1 distance reach aggressively close to the remote bus (>80-85%) on lines fed by Coupling-Capacitor Voltage Transformers (CCVTs) without transient overreach blocking.
- **WHEN:** When applying high-speed Zone-1 mho or quadrilateral distance protection on EHV/HV lines using CCVTs rather than wound inductive VTs.
- **WHY:** When a severe external fault collapses primary voltage near zero, energy trapped in the CCVT's capacitive divider, tuning reactor, and ferroresonance suppression circuit discharges as a low-frequency subsidence transient for 1-2 cycles; this depresses measured fundamental voltage below actual bus voltage, artificially shrinking Z = V/I so an out-of-section fault appears inside Zone 1.
- **PROOF:** SEL and IEEE distance protection analyses demonstrate that CCVT 1-2 cycle subsidence transients under-estimate fundamental V during close-in external faults, inducing Zone-1 transient overreach unless mitigated by dynamic Zone-1 reach reduction or CCVT transient detection logic. ([source](https://selinc.com/api/download/122616/?lang=en-us))

### `EE-144` — transformer_core_gic_reluctance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER extrapolate 3-leg core-form transformer GIC tolerance to single-phase banks, 5-leg core-form, or shell-type grounded-wye transformers when modeling reactive losses and hot-spot heating.
- **WHEN:** When performing NERC TPL-007 GMD thermal and reactive-power vulnerability assessments or siting neutral DC blocking devices.
- **WHY:** In a 3-leg core-form unit, zero-sequence DC flux must return through high-reluctance air/tank paths, limiting saturation; conversely, single-phase banks, 5-leg core-form, and shell-type transformers provide low-reluctance iron return yokes for DC flux, driving deep half-cycle saturation, extreme VAR consumption, and stray-flux winding overheating at tiny GIC levels.
- **PROOF:** DOE/NERC GMD technical assessments and Doble/EnerNex studies establish that single-phase, 5-leg core-form, and shell-type transformers saturate under much smaller DC GIC bias than 3-leg core-form units due to low zero-sequence reluctance paths. ([source](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1002&context=ece_present))

### `EE-147` — ct_subsidence_50bf_false_trip (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER rely on slow-resetting fundamental-only overcurrent detectors in 50BF schemes without fast subsidence-current dropout detection or 52a/zero-crossing supervision.
- **WHEN:** When setting Breaker Failure (50BF) fault-detector dropout margins and coordination timers on high X/R substations subject to severe CT DC offset.
- **WHY:** Even when the circuit breaker successfully extinguishes primary fault current at current zero, trapped magnetic energy in a saturated CT core discharges through the secondary L/R burden as a decaying exponential DC subsidence current; if this tail keeps the 50BF current detector asserted past the tight breaker-failure timer, 50BF falsely back-trips the entire substation bus.
- **PROOF:** IEEE C37.119 and SEL breaker-failure protection design notes identify CT secondary subsidence current as a primary cause of delayed 50BF reset and false bus back-trips unless dedicated subsidence-current detection and fast-reset algorithms are used. ([source](https://tizagrp.com/en/guides/dead-zone-and-stub-protection/))

### `EE-157` — mlcc_dc_bias (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER assume upgrading a Class II MLCC from X5R to X7R or raising its rated voltage guarantees lower DC-bias capacitance loss at the same applied DC voltage.
- **WHEN:** When selecting replacement or higher-margin Class II barium-titanate (BaTiO3) MLCCs for DC-DC converter output filters or decoupling rails.
- **WHY:** X5R (-55 to +85 C) and X7R (-55 to +125 C) define only temperature tolerance bands, while rated voltage is an insulation rating rather than a dielectric field-saturation guarantee; three vendors' 10 uF 6.3 V 0805 X7R capacitors lost 35% to 65% at rated voltage (leaving 3.5-6.5 uF), and Novak et al. (2011) measured 1 uF 16 V 0603 X7R parts performing equal to or worse than comparable X5R parts under DC bias.
- **PROOF:** EPCI Passive Components Blog ("MLCC DC BIAS and AGEING Capacitance Loss Explained"), citing Istvan Novak et al. (2011) 1 uF 16 V 0603 X5R/X7R measurements at 100 Hz / 500 mV RMS and Figure 3 three-vendor 10 uF 6.3 V 0805 X7R comparison (-35% to -65% at 6.3 V; -12% to -32% at 3.3 V). ([source](https://passive-components.eu/high-cv-mlcc-dc-bias-and-ageing-capacitance-loss-explained-2/))

### `EE-159` — mlcc_nonlinear_capacitance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER plug a vendor's small-signal AC DC-bias curve directly into large-signal hold-up or load-step energy calculations without integrating dq/dV over the actual voltage excursion and dwell history.
- **WHEN:** When sizing Class II MLCC bulk/hold-up banks or calculating switching-regulator transient droop from datasheet or SimSurfing DC-bias curves.
- **WHY:** Ferroelectric polarisation is nonlinear and hysteretic: C_diff(V) = dq/dV measured with a small AC signal after a 60 s bias dwell does not equal total charge delivered over a large voltage swing, drops further under small (<100 mV) AC operating ripple, and relaxes past short sweep dwells—in a worked 5 V rail example, a nominal 10 uF 6.3 V X5R 0805 capacitor delivers ~2.9 uF after operating derating and ~2.33 uF after -20% tolerance.
- **PROOF:** EPCI Passive Components Blog Sections 2.4, 2.7 & 3.1 (citing Murata Sept 2022 SimSurfing 60 s bias-dwell protocol, Novak et al. 2011 500 mV RMS vs. 10 mV AC divergence, and worked 5 V rail 10 uF 6.3 V X5R 0805 -> 2.33 uF worst-case calculation). ([source](https://passive-components.eu/high-cv-mlcc-dc-bias-and-ageing-capacitance-loss-explained-2/))

### `EE-158` — mlcc_ageing_and_reflow (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT qualify Class II MLCC capacitance margins on freshly reflowed boards without subtracting multi-decade logarithmic ferroelectric ageing from the vendor referee time.
- **WHEN:** When measuring power-rail loop stability, RC timing constants, or filter cutoffs on boards within hours of SMT solder reflow.
- **WHY:** Heating BaTiO3 above its ~125 C Curie temperature during solder reflow resets ferroelectric domains and temporarily restores capacitance, after which domain relaxation decays capacitance logarithmically via C(t) = C(t_ref)[1 - (A/100)*log10(t/t_ref)]—typically ~5.0%/decade (48 h referee time) for BME X5R and ~2.0%/decade (1,000 h referee time) for BME X7R—causing factory-passing boards to drift out of spec in the field.
- **PROOF:** EPCI Passive Components Blog Table 3 (KEMET BME X5R 5.0%/decade at 48 h referee time vs. BME X7R 2.0%/decade at 1,000 h referee time; Eq. 2 logarithmic decay law) and Murata FAQ char/0005 (~125 C BaTiO3 Curie crystal transition). ([source](https://passive-components.eu/high-cv-mlcc-dc-bias-and-ageing-capacitance-loss-explained-2/))

### `EE-088` — conductor_ampacity_termination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size THHN circuit conductors using the 90°C ampacity column; use the 60°C column for equipment rated 100A or less (or 14–1 AWG) and the 75°C column above 100A (or >1 AWG) unless terminals are listed and labeled higher.
- **WHEN:** Selecting THHN wire gauges for branch circuits or feeders landing on breakers, disconnects, or equipment terminals.
- **WHY:** Even though THHN insulation is rated 90°C, equipment terminals are limited to 60°C or 75°C per NEC 110.14(C); sizing from the 90°C column (valid for derating calculations only) overheats termination lugs beyond their thermal listing, creating a fire risk and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) detailing NEC 110.14(C) terminal temperature limits versus THHN 90°C insulation ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-090` — voltage_drop_grounding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER upsize ungrounded circuit conductors for voltage drop without proportionally increasing the Equipment Grounding Conductor (EGC) gauge per NEC 250.122(B).
- **WHEN:** Increasing phase conductor wire sizes on long branch-circuit or feeder runs to compensate for voltage drop.
- **WHY:** Keeping the EGC at the original Table 250.122 size while upsizing phase wires creates excessive fault-loop impedance over the run, preventing adequate fault current from tripping the breaker fast enough and causing NEC 250.122(B) inspection failure.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 250.122(B) as a commonly missed field rule that fails inspections. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-117` — lifepo4_charge_cutoff_and_balancing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cap LiFePO4 charging at 80%–90% SoC (or add active balancers instead of charging to 100%) out of fear of NMC/NCA-style high-voltage degradation.
- **WHEN:** Configuring solar charge controllers or inverter charge profiles and maintaining cell balance in a LiFePO4 bank.
- **WHY:** LiFePO4's iron-phosphate lattice tolerates 100% SoC at low solar C-rates without NMC/NCA-style degradation, whereas BMS passive dissipative balancers only activate when cells reach 100% SoC; stopping at 80%–90% starves the balancer, causes progressive cell imbalance, and wastes 20%–40% of usable capacity to inevitable calendar aging.
- **PROOF:** DIY Solar Power with Will Prowse ('The Rules of LiFePO4'): debunks the 80–90% NMC/NCA charge-cap myth and bolt-on active balancer obsession, explaining that charging to 100% triggers the BMS passive balancer (just like 100 kWh EV packs) and avoids losing 40% usable capacity to calendar fade. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-151` — plated_lithium_runaway_onset (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate aged or cold-cycled cell thermal safety using fresh-cell thermal runaway onset temperatures
- **WHEN:** Setting BMS thermal trip limits and safety margins for battery packs exposed to repeated cold fast-charging
- **WHY:** Plated metallic lithium is far more reactive than intercalated LiC6; it slashes the activation energy threshold for exothermic reaction with organic carbonate electrolyte right as SEI breakdown starts around 80-120 C, well before separator melt.
- **PROOF:** Calorimetry and thermal-runaway studies (ResearchGate / Nature portfolio literature) show plated metallic lithium reacts violently with organic liquid electrolyte upon SEI decomposition (80-120 C), dramatically lowering thermal runaway activation energy compared to unplated cells (researchgate.net). ([source](https://www.researchgate.net/publication/337371091_Thermal_Runaway_Triggered_by_Plated_Lithium_on_the_Anode_after_Fast_Charging))

### `EE-167` — sic_power_electronics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on static DC-HTGS qualification to bound lifetime VGS(th) drift in SiC MOSFETs
- **WHEN:** When designing high-frequency bipolar-driven (>16 kHz, 10^8+ cycles) SiC converters with negative VGS(off)
- **WHY:** Static DC High-Temperature Gate Bias misses Gate Switching Instability (GSI), where repeated bipolar swings between positive VGS(on) and negative VGS(off) dynamically pump SiC/SiO2 interface traps. Past 10^8 cycles, AC GSI drift overtakes DC drift, shifting VGS(th) upward, shrinking overdrive (VGS(on) - VGS(th)), and escalating channel resistance Rch losses.
- **PROOF:** Infineon Gate Switching Stress (GSS) tests at VGS = +20 V / -10 V, Tj = 150 C, fsw = 500 kHz revealed a steeper AC-fit ΔVGS(th) slope overtaking DC drift past 10^8 cycles, requiring end-of-application-profile cycle modeling (e.g., 1.52e13 cycles over 20 years at 48 kHz, 50% duty). ([source](https://www.infineon.com/assets/row/public/documents/24/54/infineon-sic-mosfet-enhances-stability-under-real-application-conditions-article-en.pdf))

### `EE-172` — sic_power_electronics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate SiC MOSFET body-diode bipolar degradation lifetimes using thermal or electrical stress acceleration
- **WHEN:** When qualifying SiC MOSFETs for 3rd-quadrant freewheeling or synchronous rectification via the body diode
- **WHY:** Electron-hole recombination during body-diode conduction expands Basal Plane Dislocations (BPDs) into resistive Shockley stacking faults, raising RDS(on) and leakage. However, bipolar instability has no known acceleration factor or predictive wear-out model; it behaves as <100 h infant mortality governed strictly by factory BPD screening.
- **PROOF:** Wolfspeed Reliability Director D. Gajewski (PowerAmerica 2021) reports zero failures in 1000 h BDOL across 61x 3.3 kV (40 A) and 65x 10 kV (15 A) MOSFETs after BPD screening, noting bipolar failures occur in <100 h with no known acceleration factor or wear-out model. ([source](https://poweramericainstitute.org/wp-content/uploads/2021/11/5.-SiC-Reliability-DGajewski-20211116.pdf))

### `EE-173` — sic_power_electronics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT qualify high-voltage SiC converters for cosmic-ray neutron SEB exclusively at maximum junction temperature
- **WHEN:** When sizing DC-link VDS/Vaval derating for high-altitude, traction, or cold-ambient SiC power stages
- **WHY:** Terrestrial neutron Single-Event Burnout (SEB) in the SiC drift region has a negative temperature coefficient—colder junction temperatures raise carrier impact ionization and abrupt FIT failure rates without prior parametric drift—and scales directly with die area and VDS/Vaval independently of gate voltage VGS.
- **PROOF:** Wolfspeed neutron beam data (Lichtenwalner et al., IRPS 2018 / ECSRCM 2021 in PowerAmerica 2021, slides 38-44) fits lambda proportional to exp((T0 - T)/C6), proving colder TJ increases FIT/cm^2, drift-region breakdown dominates (0/6 fails <=850 V for 1200 V SiC), and VGS has zero effect. ([source](https://poweramericainstitute.org/wp-content/uploads/2021/11/5.-SiC-Reliability-DGajewski-20211116.pdf))

### `EE-007` — esd_ground_loops (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT hard-ground a shielded cable (USB, Ethernet) to earth/circuit ground at both ends when one end is floating (e.g., battery laptop) and the other is mains-earth-referenced.
- **WHEN:** When interconnecting two systems via a shielded cable (USB, Ethernet) whose local 0 V or earth references can differ in potential.
- **WHY:** Because cable shields have very low DC resistance (e.g., 0.2 Ω), even a small 1 V potential difference between disagreeing ground references drives multi-ampere fault currents (1 V / 0.2 Ω = 5 A) through the shield and connected interface hardware, causing thermal or electrical damage.
- **PROOF:** Answer (29 upvotes) demonstrates that a 0.2 Ω shield path across a 1 V reference mismatch between a battery-powered laptop and mains-earthed equipment drives 5 A of damaging current where it should not flow. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-014` — grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT connect CHASSIS_GND and digital SIGNAL_GND together directly on the PCB inside a metal enclosure.
- **WHEN:** PCBs with shielded I/O connectors (e.g., RJ45, RS232, USB) enclosed in a metal chassis where connector shields terminate on a peripheral CHASSIS_GND moat.
- **WHY:** Bonding CHASSIS_GND to SIGNAL_GND on the PCB injects external EMI/RFI and ESD transients from cable shields onto the digital ground plane. Keeping them isolated on the PCB and bonding each separately to the metal chassis (with connector shields touching the chassis or using an adjacent mounting screw) keeps interference and static discharge off the PCB.
- **PROOF:** Answer specifies: "signal GND is connected to the metal case using mounting holes. Chassis GND is connected to the metal case using mounting holes. Chassis GND and Signal GND are NOT connected together on the PCB, but instead use the metal case for that connection" so "any noise or static discharge would stay on the shield/chassis and never make it inside the box or onto the PCB." ([source](https://electronics.stackexchange.com/a/19564))

### `EE-016` — grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT operate AC power distribution switchgear on an ungrounded/floating neutral system.
- **WHEN:** AC power transmission and distribution switchgear systems.
- **WHY:** Without an earth ground reference, static electricity accumulates until breakdown voltage is reached, triggering arcing inside switchgear that causes transmitted power loss, overheating, and fires.
- **PROOF:** Answer states: "Without a ground, static electricity will build up to the point where arcing will occur in the switchgear causing significant loss in transmitted power, overheating, fires etc." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-017` — grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT omit the earth-to-neutral return path on appliances with grounded metal chassis.
- **WHEN:** Mains-powered appliances with earth-grounded enclosures protected by fuses or circuit breakers.
- **WHY:** Fuses and breakers rely on high fault current to trip quickly; without a bonded low-impedance return path from ground back to neutral, an internal live-to-chassis short fails to produce predictable overcurrent tripping, leaving the chassis energized and endangering users.
- **PROOF:** Answer explains: "by giving ground a return path to neutral, a short to the grounded chassis of an appliance causes a predictable outcome in terms of a fuse or breaker response. This provides a great deal of preemptive protection to the user." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-032` — mosfet (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER leave a power MOSFET gate floating/unterminated (Rg = infinity) when drain-to-source voltage Vds can be applied or ramped.
- **WHEN:** Power MOSFETs (e.g., N-channel IRF510) during off-state intervals such as startup, when the gate driver is inactive and Vds ramps over milliseconds.
- **WHY:** Internal drain-gate capacitance Cgd and gate-source capacitance Cgs form a capacitive voltage divider; with no finite gate-to-source pulldown resistor Rg to bleed charge, rising Vds couples through Cgd onto the gate and elevates Vgs passively, risking unintended turn-on.
- **PROOF:** Answer models the FET with Cgd, Cgs, and pulldown Rg, noting "A voltage appears on the drain to source while Rg = infinity. This is a condition that should never occur in a real circuit" because the network forms "a simple capacitive divider with resistive pull down" that couples Vds onto Vgs. ([source](https://electronics.stackexchange.com/a/66555))

### `EE-033` — mosfet (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER allow a MOSFET's P-type body/substrate (including in 4-terminal MOSFETs) to sit at a higher voltage than its source or drain.
- **WHEN:** Operating or biasing any MOSFET (discrete or 4-terminal) across varying source and drain potentials.
- **WHY:** The P-doped body forms P-N junction diodes with both the source and drain; if body potential exceeds either terminal, that junction forward-biases and conducts unintended substrate current instead of maintaining channel isolation.
- **PROOF:** Answer diagrams the two P-N junctions in the substrate and states "one can see it's pretty important that the body is always at a lower voltage than the source or the drain. Otherwise, you forward-bias the diodes, and that's probably not what you wanted." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-035` — mosfet (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT drive high-gate-capacitance power MOSFETs at high switching frequencies without high-current gate drivers or assume gate switching remains low-loss.
- **WHEN:** High-frequency switching of power MOSFETs (e.g., TO-220 packages) where gate capacitance is charged and dumped to GND every cycle.
- **WHY:** Repeatedly charging and discharging large gate capacitances requires momentary currents up to hundreds of mA (often needing +/-500 mA gate drivers). Dumping gate charge to GND dissipates energy as heat every cycle, and resistive power dissipation scales as P = I^2 * R, so doubling switching/drive current quadruples heat generation and erodes steady-state efficiency gains.
- **PROOF:** Answer states "MOSFETs start losing their efficiency gains the faster you switch them" because "discharging that tiny little charge to GND... is just dumping it and converting it into heat", noting "high gate capacitances can involve rather large (up to hundreds of mA, for example, for a TO-220-sized part) momentary... currents" requiring "+/-500mA" gate drivers and power loss scaling as "P = I^2 * R". ([source](https://electronics.stackexchange.com/a/527268))

### `EE-036` — mosfet (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT drive a DC brush motor with a PWM frequency at or below the motor's first-order cutoff frequency fc = 1 / (2*pi*tau).
- **WHEN:** Speed control of a DC brush motor via fixed-voltage PWM (e.g., 24 V H-bridge) expecting linear speed response proportional to duty cycle.
- **WHY:** A DC motor acts as a first-order low-pass filter with cutoff fc = 1/(2*pi*tau). When PWM frequency is not above fc, the motor does not attenuate the square-wave switching harmonics into their DC average, preventing smooth linear speed response to duty cycle.
- **PROOF:** Answer models the motor as a low-pass filter "omega(s)/V(s) = K / (tau*s + 1)" with "f_c = 1 / (2*pi*tau)" and states "as long as your frequency is beyond the cutoff, your motor will only see the DC part or the average of the PWM signal and you will have a speed in concordance with the PWM duty cycle." ([source](https://electronics.stackexchange.com/a/242301))

### `EE-039` — pcb_emi_grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT allow high-frequency return currents from a microcontroller and its crystal load capacitors to flow across the main PCB ground plane; tie the micro's ground pins and crystal-cap grounds locally on the top layer and connect to the main ground plane at only a single point.
- **WHEN:** During PCB layout of a clocked microcontroller and crystal oscillator circuit (e.g., 12 MHz) over a main ground plane.
- **WHY:** High-frequency harmonic currents from the microcontroller and crystal capacitors flowing across the main ground plane drive the plane itself as a center-fed patch antenna, radiating EMI across the board.
- **PROOF:** StackExchange top answer (40 upvotes) on 12 MHz crystal layout warns that letting MCU/crystal-cap high-frequency return currents flow across the main ground plane creates a 'center-fed patch antenna', solved by a local top-layer ground net with a single tie point. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-041` — pcb_power_integrity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT space apart the single-point power and ground feed entries into a high-frequency microcontroller island or omit a local ceramic bypass capacitor (e.g., 10 µF) straddling them on the microcontroller side.
- **WHEN:** When routing power and ground into an isolated local ground/power net feeding a high-frequency microcontroller.
- **WHY:** Separated feed points enlarge the high-frequency current loop and increase the patch-antenna drive level of escaping currents, whereas adjacent feed points shunted by an immediate local ceramic capacitor trap HF power-to-ground currents inside the local island.
- **PROOF:** Answer explicitly notes placing the two single feed points near each other with a ~10 µF ceramic capacitor immediately on the micro side provides a second-level HF shunt and reduces the patch-antenna drive level of escaping currents. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-043` — power_electronics_gate_drive (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT drive a high-side N-channel MOSFET or low-side P-channel MOSFET with ground-referenced control signals, or let |V_GS| exceed the gate-oxide breakdown limit (±V_gsm).
- **WHEN:** When switching high-voltage DC rails (e.g., 400 V) using MOSFETs in high-side NMOS or low-side PMOS configurations.
- **WHY:** MOSFET conduction and oxide survival depend strictly on gate voltage relative to the source (V_GS between V_th and ±V_gsm); in high-side NMOS or low-side PMOS topologies the source sits near the switched rail, so ground-referenced gate signals either fail to reach V_th or exceed ±V_gsm across the thin gate oxide and destroy the transistor.
- **PROOF:** Answer (26 upvotes) notes gate-oxide thickness fixes a symmetric ±V_gsm destruction limit relative to the source, forcing high-side NMOS (Circuit 1) and low-side PMOS (Circuit 4) gates to ride ~400 V above ground (or 400 V below the 400 V rail), making low-side NMOS and high-side PMOS far safer to drive. ([source](https://electronics.stackexchange.com/a/18894))

### `EE-095` — multiwire_branch_circuits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER land the two hot conductors of a Multiwire Branch Circuit (MWBC) sharing a neutral onto the same phase leg in a panelboard.
- **WHEN:** Terminating two ungrounded conductors that share a common neutral onto breakers in a multi-phase panel.
- **WHY:** On opposite phases, the shared neutral carries only the difference between the two hot currents; when landed on the same phase, the neutral carries the additive combined current of both circuits simultaneously, severely overheating the neutral and creating a fire hazard.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) explaining how landing MWBC hots on the same phase overloads the shared neutral and causes fires. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-104` — dc_inverter_current_calculation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT use nominal or resting battery voltage (e.g., 12.8V) when calculating maximum inverter draw for fuse and cable sizing; use loaded sagged voltage (e.g., 12.0V).
- **WHEN:** Computing peak DC continuous current (inverter watts divided by efficiency and voltage) to size main battery fuses and conductors.
- **WHY:** Constant-power inverters pull higher amperage as battery terminal voltage drops under heavy load; using 12.8V nominal instead of 12.0V underestimates peak DC draw (e.g., 173.6A vs. 185A at 2,222W DC), risking undersized fuses and overheated conductors.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly uses 12V rather than 12.8V nominal in his 2,000W inverter calculation (2,222W / 12V = 185A) to account for voltage drop under load. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-106` — lifepo4_short_circuit_interrupt_rating (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT use a standard 32V MEGA fuse (2,000A interrupt rating) on high-capacity LiFePO4 banks whose dead-short current exceeds 2,000A (such as a 314Ah 12V bank).
- **WHEN:** Choosing fuse topology for low-internal-resistance LiFePO4 batteries where potential fault current approaches ~10x Ah capacity (or Vmax / internal resistance).
- **WHY:** LiFePO4 cells have milliohm internal resistance (e.g., 6.66 mΩ at 14.6V = 2,200A single-battery fault current, and far higher in parallel); exceeding the fuse's Short Circuit Current Interrupt Rating (ICC) turns the fuse into an arcing welding rod that keeps conducting until wires melt and catch fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): measures a 12V 314Ah LiFePO4 battery at 6.66 mΩ internal resistance (14.6V / 0.00666Ω = 2,200A fault current), disqualifying a 250A 32V MEGA fuse whose interrupt rating is capped at 2,000A. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-111` — parallel_battery_fusing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT connect multiple LiFePO4 batteries in parallel using only one shared main fuse; NEVER omit an individual positive fuse on each parallel battery.
- **WHEN:** Wiring two or more LiFePO4 batteries in parallel onto a common busbar or inverter bank.
- **WHY:** Without a per-battery positive fuse, an internal short in one battery or its feeder cable causes every other healthy parallel battery to dump thousands of amps of combined fault current straight into that single shorted branch, bypassing any downstream main inverter fuse and causing catastrophic fire.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): recommends placing an individual fuse off each parallel battery's positive terminal so a single shorted battery or cable cannot short-circuit the rest of the bank. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-140` — dc_thermal_breaker_response_time (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT rely on slow thermal circuit breakers to protect lithium batteries against fast dead-short surges when electronic BMS protection is bypassed or absent.
- **WHEN:** When designing primary short-circuit protection for lithium battery systems subject to rapid high-current fault surges.
- **WHY:** Thermal breakers rely on heat accumulation and react far slower than solid-state BMS protection; during a dead short, they fail to trip before the BMS cuts out or before destructive arcing and downstream heating occur.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") demonstrated during 88 kWh short-circuit tests that the battery thermal breakers failed to trip while the electronic BMS reacted far faster to interrupt the fault. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-141` — parallel_bms_short_circuit_behavior (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT assume scaling a BMS-protected bank from 30 kWh to 88 kWh guarantees higher sustained fault current to clear an upstream fuse.
- **WHEN:** When sizing main bank fuses across paralleled BMS-protected lithium batteries (e.g., comparing 30 kWh vs. 88 kWh banks).
- **WHY:** Paralleled BMS units on an 88 kWh bank can detect the dead short simultaneously and shut down faster than a smaller 30 kWh bank—producing an even smaller arc and failing to deliver the multi-second current required to trip a 500 V / 20,000 A fuse.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") found the 88 kWh dead short produced a smaller arc than the 30 kWh bank and still left high-AIC breakers untripped because all parallel BMS units detected the fault and shut off simultaneously. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-146` — breaker_failure_dead_zone (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER place protection CTs on only one side of a power circuit breaker without dedicated dead-zone/end-fault protection and direct transfer trip to the remote/adjacent source.
- **WHEN:** When designing substation buswork, live-tank or single-CT dead-tank breaker bays, and IEEE C37.119 breaker-failure (50BF) schemes.
- **WHY:** A fault physically located between the open breaker contacts and a single-side CT lies outside the open breaker's interrupted current path; the local breaker opens as commanded so 50BF drops out or sees zero current on that side, yet the remote line or bus continues feeding the un-cleared dead-zone fault into a catastrophic prolonged arc flash.
- **PROOF:** IEEE Std C37.119 and IEEE PSRC breaker-failure guides document the CT-to-breaker dead zone (and live-tank support-column flashovers), requiring overlapping CT zones, end-fault logic, or column ground-fault protection to prevent uncleared arc flashes. ([source](https://www.pes-psrc.org/kb/report/092.pdf))

### `EE-148` — ct_saturation_50bf_dropout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER omit zero-crossing holdover / saturation-restraint extensions or 52a backup supervision on 50BF overcurrent detectors fed by CTs that can saturate on high-DC-offset faults.
- **WHEN:** When configuring 50BF current supervision on high-fault-current feeders or breaker-and-a-half bays where extended clearing escalates arc-flash incident energy.
- **WHY:** During severe DC-offset saturation, secondary CT current collapses to near zero for large fractions of each cycle; if the 50BF overcurrent element drops out during these zeroed portions of the waveform, it resets the 50BF timer repeatedly, completely blinding breaker-failure backup while a stuck breaker sustains an escalating arc flash.
- **PROOF:** IEEE C37.119 and PSRC 50BF protection practices mandate zero-crossing dropout extensions, saturation-tolerant filtering, and hybrid 52a/re-trip logic to prevent CT saturation from resetting the 50BF timer during stuck-breaker faults. ([source](https://www.pes-psrc.org/kb/report/092.pdf))

### `EE-161` — mixed_signal_grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT copy a single-converter evaluation-board split-AGND/DGND star-ground topology onto a PCB containing multiple ADCs/DACs or multiple interconnected boards.
- **WHEN:** When designing multi-converter boards (e.g., multiple ADCs/DACs) or multi-card backplane mixed-signal systems.
- **WHY:** Tying AGND and DGND together under each converter creates multiple low-impedance loops between planes across the PCB, making a single-point star ground physically impossible and circulating noisy digital return currents through sensitive analog sections; TI SLYT512 requires a single solid partitioned plane or tying AGND/DGND solidly under all converters with only DGND connected back to the supply.
- **PROOF:** Texas Instruments SLYT512 (2Q 2013, "Grounding when multiple data converters are used on a single board" & "Multicard mixed-signal systems", Figure 7, 8-layer PCB with 3 DACs and 2 ADCs). ([source](https://www.ti.com/lit/pdf/slyt512))

### `EE-166` — sic_power_electronics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT qualify half-bridge SiC MOSFET Miller turn-on immunity exclusively at rated load current
- **WHEN:** When sizing turn-off gate resistance (RGoff) and off-state bias for high-dv/dt SiC half-bridges
- **WHY:** At 0 A load current, the complementary switch body diode never conducts prior to commutation, eliminating reverse-recovery dv/dt softening and common-source inductive negative feedback that pulls VGS down. At 40 A those effects relieve Miller coupling, whereas 0 A at 175 C maximizes capacitive dvDS/dt pull-up through CGD and causes unmasked shoot-through.
- **PROOF:** Infineon characterization of 1200 V / 45 mOhm CoolSiC MOSFETs at 800 V DC bus and 50 V/ns proved 0 A at 175 C is the worst-case boundary for Q*rr +10% Miller shoot-through in both TO-247 3-pin and 4-pin packages, holding across 40 A load tests. ([source](https://www.infineon.com/assets/row/public/documents/24/54/infineon-bodos-parasitic-turn-on-article-en.pdf))

### `EE-168` — sic_power_electronics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT parallel SiC MOSFETs or switch full load with VGS(on) below 18 V unless PTC RDS(on) is verified
- **WHEN:** When paralleling SiC MOSFET dies for high-current stages or selecting gate-driver UVLO thresholds
- **WHY:** Because SiC MOSFETs have low transconductance (gm), channel resistance RCH—which has a negative temperature coefficient (NTC)—dominates over RJ + RDRIFT below ~18 V. Hotter parallel dies experience dropping RDS(on) and hog current into thermal runaway, while generic 5-12 V silicon UVLO drivers permit switching inside this destructive NTC regime.
- **PROOF:** onsemi TND6237/D Fig. 1-2 and Eqs. (3)-(4) show SiC RDS(on) is parabolic/NTC at VGS = 14 V, jumps 2.3x from 188 mOhm (VGS = 20 V) to 438 mOhm (VGS = 12 V) at 20 A, and only enters clean PTC current-sharing above VGS > 18 V, demanding dedicated ~16-18 V UVLO. ([source](https://my.avnet.com/wcm/connect/b3b05c5d-6006-4dea-8938-d922ba0dbb32/Whitepaper+-+SiC+MOSFETs+Gate+Drive+Optimization.pdf?MOD=AJPERES&ContentCache=NONE&CACHE=NONE&CVID=oQxzKpy))

### `EE-169` — sic_power_electronics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER reuse multi-microsecond IGBT DESAT blanking or assume flat current saturation in SiC MOSFETs
- **WHEN:** When designing short-circuit fault detection and DESAT R-C filtering for 600-1700 V SiC bridges
- **WHY:** Lacking a sharp saturation knee, a SiC MOSFET behaves as a variable resistor rather than a constant-current source during short circuits: drain current surges to 10-20x rated pulse current while VDS rises sluggishly. With 2-3 us short-circuit withstand times, multi-microsecond blanking or >10 kOhm DESAT series resistors (~100 us RC lag with diode Cj) guarantee die destruction.
- **PROOF:** Infineon CoolSiC SCWT is 2-3 us (TLI4971 AC sensor trips in ~950 ns at 300 A peak vs 25 A nominal, 600 V DC); onsemi TND6237/D warns ID hits 10-20x rated pulse current before DESAT trips and requires 5-10 kOhm R1 with 500 ns blanking (R1 >> 10 kOhm adds ~100 us RC lag). ([source](https://www.infineon.com/assets/row/public/documents/24/54/infineon-fast-short-circuit-protection-of-sic-mosfets-through-ac-current-sensors-article-en.pdf))

### `EE-171` — sic_power_electronics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER raise SiC VGS(on) from +15 V to +19 V for marginal RDS(on) gains without derating short-circuit time
- **WHEN:** When tuning turn-on gate voltage on Gen 3 or Gen 4 SiC MOSFETs for efficiency vs fault ruggedness
- **WHY:** Above +15 V, the SiC inversion channel saturates so RDS(on) and switching-energy gains flatten sharply—especially at 175 C—while turn-on di/dt and peak fault current continue climbing, rapidly shrinking short-circuit withstand time (tSC) and critical failure energy (ESC).
- **PROOF:** Wolfspeed PRD-08937 (Gen 3 & Gen 4 1200 V) measures Gen 4 RDS(on) at 175 C dropping only 0.5 mOhm (16.1 to 15.6 mOhm, ~3%) from +15 V to +19 V and Gen 3 Esw savings halving from ~200 J/V (11-13 V) to ~75 J/V (17-19 V), while dropping VGS(on) from 17 V to 11 V gains >=2 us tSC. ([source](https://assets.wolfspeed.com/uploads/2025/01/Wolfspeed_PRD-08937_Impact_of_Vgs_on_SiC_MOSFET_Characteristics.pdf))

### `EE-174` — hvdc_commutation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER restrict LCC-HVDC commutation-failure prevention logic solely to receiving-end AC bus voltage sags
- **WHEN:** When configuring rectifier minimum-trigger (min-alpha) limits and recovery ramps in LCC-HVDC links
- **WHY:** During a sending-end (rectifier) AC fault, the rectifier clamps to min-alpha (5 deg). Upon fault clearance, low alpha_R drives a rapid DC current surge IdI into the inverter, either depressing inverter commutation voltage UI via reactive draw (Control Mode 1) or collapsing CCC advance angle beta_CC (Control Mode 2), cutting extinction angle gamma below the 7.2 deg thyristor deionization limit.
- **PROOF:** Liang et al. (CSEE JPES, +-800 kV / 8000 MW Hypersim HIL & CIGRE benchmark) show 100 ms rectifier AC faults cause inverter CF at UI = 0.9859 p.u. / IdI = 1.13 p.u. (Mode 1) and via beta_CC dropping from 55.4 to 40 deg (Mode 2); dynamic alpha_lim (21.88-29 deg) + 0.03 s inertia prevents CF. ([source](https://www.sciopen.com/local/article_pdf/10.17775/CSEEJPES.2022.04900.pdf))

### `EE-020` — grounding (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT attach an earth-referenced oscilloscope's ground clip to arbitrary nodes of a wall-powered circuit as if it were an isolated multimeter.
- **WHEN:** Probing AC wall-powered equipment using a standard earth-referenced benchtop oscilloscope.
- **WHY:** Unlike an isolated multimeter, the scope's ground clip clamps the probed node directly to earth ground, shorting any non-earth node or elevating other parts of the DUT to dangerous ground-referenced potentials.
- **PROOF:** Answer contrasts a "Grounded" multimeter with bench scopes, explaining "Once the scope is connected, it provides a ground reference to that part of the circuit so other parts could then be at high ground-referenced voltages, which could be dangerous" and warns against "placing the grounding clip incorrectly". ([source](https://electronics.stackexchange.com/a/27076))

### `EE-120` — inverter_dc_capacitor_precharge (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER connect an off-grid inverter above 1700–2000 W (or any 24 V / 48 V+ inverter) directly to a LiFePO4 battery bank without pre-charging its capacitors through a 25 W 30 Ω resistor.
- **WHEN:** When commissioning or reconnecting a high-wattage or higher-voltage (24 V, 48 V+) DC-to-AC inverter to a LiFePO4 battery bank.
- **WHY:** Empty inverter input capacitors draw a massive instantaneous inrush surge from low-impedance lithium cells that damages the battery BMS protection circuit and strikes a violent arc capable of vaporizing terminal metal into molten ejecta toward your eyes.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 1) displays a cratered, vaporized battery terminal destroyed by direct-connecting a 48 V 5 kW inverter without a 25 W 30 Ω pre-charge resistor. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-121` — inverter_capacitor_discharge (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT dead-short a disconnected high-voltage inverter's negative lead onto its positive terminal to bleed capacitors; discharge it through a 30–50 Ω resistor instead.
- **WHEN:** When disconnecting a 24 V, 48 V, or higher-voltage inverter from a battery bank for maintenance, transport, or rewiring.
- **WHY:** Inverter DC bus capacitors retain significant stored electrical potential for weeks or months after disconnecting the battery; shorting the negative lead directly to positive creates a high-current arc that damages terminals and stresses internal components.
- **PROOF:** DIY Solar Power with Will Prowse ("How to Pre-charge Large Off-grid Inverters SAFELY", part 2) demonstrates bleeding a disconnected inverter's negative lead onto its positive terminal through a 30 Ω (or 50 Ω) resistor so subsequent direct contact produces no spark. ([source](https://www.youtube.com/watch?v=ZlrtmJRfSP8))

### `EE-170` — sic_power_electronics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT route a gate-driver Miller clamp over long traces or ignore isolation capacitance at high dv/dt
- **WHEN:** When clamping 50-100 V/ns half-bridge switch nodes or powering floating high-side SiC gate drivers
- **WHY:** A Miller clamp only suppresses false turn-on if its shunting impedance beats the driver pull-down path; trace Rp and Lp between an IC-internal clamp and the MOSFET gate choke off displacement current. Simultaneously, every 1 pF of stray isolation capacitance across floating gate-driver DC-DC supplies injects 100 mA peak common-mode current at 100 V/ns.
- **PROOF:** TI SBAA697 (Nov 2025) shows internal Miller clamps fail when package/PCB Rp and Lp exceed gate return impedance at high dv/dt, requiring local external clamps or -5 V VEE; onsemi TND6237/D calculates I = C*dV/dt = 100 mA per 1 pF at 100 V/ns across floating DC-DC transformers. ([source](https://www.ti.com/lit/pdf/sbaa697))

### `EE-011` — evse_thermal_protection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never ship a portable 220V/240V EV charging cable capable of 100% charge current draw without an incorporated temperature sensor in the cable/plug.
- **WHEN:** Delivering continuous 100% charging current through a portable/compact 220V/240V EVSE cord into unmonitored home receptacles.
- **WHY:** Without an incorporated thermal sensor to throttle or cut off load on temperature rise, high-resistance heating in an under-rated home outlet or cable continues unchecked at 100% current until overheating causes a fire.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Using the industrial 220V/240V plug at 100% charge setting overheated home outlets or charging cables; Porsche's remedy replaces the cord with a 220V/240V cable incorporating a temperature sensor. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-018` — grounding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expose standard transformer-isolated Ethernet ports (without a common ground) to common-mode voltage differences exceeding ~1500 V.
- **WHEN:** Interconnecting independently powered devices over standard 8P8C Ethernet links that lack a dedicated signal ground wire.
- **WHY:** Ethernet omits a common ground conductor by isolating both ends with transformers; common-mode potential differences beyond the transformers' ~1500 V isolation rating exceed their dielectric barrier.
- **PROOF:** Answer states: "Ethernet uses transformers on both sides. This way there is no need for common ground as long as the common mode voltage stays below 1500V generally. The isolation specification of the transformers." ([source](https://electronics.stackexchange.com/a/303310))

### `EE-042` — power_distribution_grids (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT calculate extreme-event outage resilience metrics for power distribution grids from raw linear forced-line-outage counts without taking the logarithm of the outage data.
- **WHEN:** Quantifying electrical power distribution system resilience from utility forced-line-outage records across large extreme hazard events.
- **WHY:** Un-transformed forced line outage counts from large extreme events lack statistical stability across event magnitudes; taking the logarithm of the outage data is required to preserve statistical accuracy in the resulting resilience index (LENORI).
- **PROOF:** In "Measuring outage resilience in a distribution system with the number of outages in large events" (arXiv:2603.16832v2), the LENORI resilience index explicitly ensures statistical accuracy when measuring distribution-grid strength from utility outage data by taking the logarithm of forced line outage counts in large extreme events. ([source](http://arxiv.org/abs/2603.16832v2))

### `EE-052` — residential_ev_outlet_ampacity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never assume a residential 220V/240V outlet that physically mates with an industrial 220V/240V EVSE plug can safely sustain 100% EV charger current draw.
- **WHEN:** Plugging a portable 220V/240V EV charging system configured at the 100% charge setting into existing home power outlets.
- **WHY:** Mechanical plug compatibility does not guarantee continuous-duty thermal/ampacity capacity of the home branch circuit or receptacle; sustained 100% EVSE load overheats incapable outlets and cords to ignition risk.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Documents that when using the industrial 220V/240V plug at the 100% charge setting, some home power outlets are incapable of handling the required current, causing outlet or cable overheating. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-061` — li_ion_low_temp_charge_lockout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a lithium-ion battery pack or BMS without a hardware/firmware charge lockout below 0°C (32°F).
- **WHEN:** When designing Li-ion powered appliances or equipment used in unheated or freezing environments (RVs, vans, cabins, boats).
- **WHY:** Allowing charging below 0°C (32°F) causes irreversible lithium-ion cell damage, leading to an internal short circuit and a thermal runaway fire event; bypassing the pack with direct 12V power eliminates this risk.
- **PROOF:** CPSC Recall #27142 (CompoCloset S1 Dry Flush Sealing Toilets and S1 Adapter Kits), remediated with a 12V battery-bypass cable and replacement battery. ([source](https://www.cpsc.gov/Recalls/2027/CompoCloset-Recalls-Dry-Flush-Toilets-and-Adapter-Kits-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-Hazard))

### `EE-063` — measurement_tool_button_cell_access (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt scientific, educational, or precision measurement instruments from Reese's Law button-cell compartment security and warnings.
- **WHEN:** When designing consumer-accessible digital timers, digital calipers, or battery-powered measurement tools using button or coin cells.
- **WHY:** Even non-toy instrumentation sold into consumer channels violates mandatory federal button-cell standards and Reese's Law if the battery compartment is easily opened by children and lacks required product/packaging warnings, risking ingestion, internal chemical burns, and death.
- **PROOF:** CPSC Recall #27138 (Arbor Scientific Digital Stopwatch Timers Model 52-3200 and Digital Calipers Model 01-1030). ([source](https://www.cpsc.gov/Recalls/2027/Arbor-Scientific-Recalls-Digital-Timers-and-Calipers-Due-to-Risk-of-Serious-Injury-or-Death-from-Battery-Ingestion-Violate-Mandatory-Standard-for-Consumer-Products-with-Button-Cell-Batteries))

### `EE-065` — wet_appliance_cord_length (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship corded wet-environment electric appliances such as pressure washers with an undersized power cord shorter than practical operating reach.
- **WHEN:** Designing or certifying corded wet-duty electric appliances (e.g., 1.2 GPM electric pressure washers with 20-foot hoses) intended for outdoor wet-surface operation.
- **WHY:** An inadequate-length integrated power cord encourages users to bridge the distance with an unsealed extension cord across wet work surfaces, creating exposed cord-to-cord junctions that cause electric shock and electrocution.
- **PROOF:** CPSC Recall #27084 (2026-11-12): QIOMALA 1.2 GPM electric pressure washers (model HWT12P) recalled for lacking an adequate-length power cord, encouraging extension cord use and posing shock and electrocution hazards. ([source](https://cpsc.gov/Recalls/2027/QIOMALA-Pressure-Washers-Recalled-Due-to-Serious-Risk-of-Injury-or-Death-from-Shock-and-Electrocution-Hazards))

### `EE-069` — recalled_li_ion_disposal_streams (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instruct or allow recalled lithium-ion battery packs or sealed Li-ion devices to be discarded in trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** Managing disposal instructions, reverse logistics, or end-of-life containment for lithium-ion battery packs or built-in Li-ion products recalled for overheating or fire hazards.
- **WHY:** Defective or recalled lithium-ion packs present a substantially higher fire risk than normal spent batteries and can ignite inside municipal waste compactors, general recycling streams, or unmonitored retail collection boxes, requiring pre-confirmed municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #27065 (2026-11-05): Bose S1 Pro / S1 Pro+ Lithium-Ion Battery Packs (7 reports of melting, smoke, or fire; 6 property damage) explicitly prohibit trash, curbside recycling, and retail battery recycling box disposal (also CPSC #27009 Gobi Heat and #27011 Kobayashi). ([source](https://www.cpsc.gov/Recalls/2027/Bose-Recalls-Lithium-Ion-Battery-Packs-for-S1-Pro-and-S1-Pro-Bluetooth-Speaker-Systems-Due-to-Risk-of-Injury-from-Fire-and-Overheating-Hazards-0))

### `EE-076` — recalled_li_ion_disposal_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instruct consumers or technicians to dispose of recalled, fire-prone lithium-ion power banks in household trash, curbside recycling, or retail battery drop-off boxes.
- **WHEN:** When decommissioning, quarantining, or issuing end-of-life disposal guidance for recalled or explosion-prone lithium-ion battery packs.
- **WHY:** Recalled lithium-ion packs carry an elevated fire and explosion risk; mechanical compaction in trash/recycling streams or unisolated co-mingling in retail battery boxes can trigger violent cell ignition and catastrophic property fires, requiring pre-verified municipal household hazardous waste (HHW) handling.
- **PROOF:** CPSC Recall #26792 (NEWDERY power bank ZHX-PB22: 9 reports of exploding and igniting including a $2 million property-damage fire and 1 burn injury; CPSC explicitly prohibits trash, curbside, and retail battery recycling box disposal). ([source](https://cpsc.gov/Recalls/2026/NEWDERY-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Risk-of-Serious-Injury-Sold-on-Amazon))

### `EE-083` — tube_amp_metal_base_electrocution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install or operate aftermarket metal-base vacuum tubes in vacuum-tube headphone amplifiers unless the socket and chassis circuit are engineered and verified to keep the exposed metal base isolated from live voltages.
- **WHEN:** When tube-rolling or servicing vacuum-tube audio amplifiers such as the AudioLineOut Studio Six (model ST6) originally supplied with non-electrified factory tubes.
- **WHY:** Replacing originally supplied vacuum tubes with aftermarket metal-base tubes in an unisolated socket/amplifier design allows the bare exterior metal base of the tube to become electrified, creating an exposed live conductor that poses a risk of serious injury or death from electrocution.
- **PROOF:** CPSC Recall #26720 (2026-08-27): AudioLineOut Studio Six Headphone Amplifiers (model ST6) ([source](https://cpsc.gov/Recalls/2026/AudioLineOut-Recalls-Studio-Six-Headphone-Amplifiers-Due-to-Risk-of-Serious-Injury-or-Death-from-Electrocution-Hazard))

### `EE-086` — conduit_raceway_fill (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exceed NEC Chapter 9 Table 1 conduit fill limits—53% for 1 conductor, 31% for 2 conductors, and 40% for more than 2 conductors (e.g., max 16 #12 THHN wires in 3/4-inch EMT per Annex C Table C.1).
- **WHEN:** Sizing EMT or other raceways and pulling bundled circuit conductors into a commercial panel or enclosure.
- **WHY:** Overfilling a raceway eliminates the 60% free air space needed to dissipate heat from current-carrying conductors, trapping heat that destroys insulation and damages wires during pulls while failing inspector measurement checks at conduit entries.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) and Electrician U (How to Master Commercial Panel Wiring, part 1) on NEC Chapter 9 Table 1 (53-31-40 rule) and Annex C Table C.1. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-093` — overcurrent_protection_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install an overcurrent protective device exceeding NEC 240.4(D) hard ceilings (such as the 30-amp maximum ceiling) on small copper conductors regardless of Table 310.16 ampacities.
- **WHEN:** Selecting circuit breaker sizes for small-gauge branch-circuit copper conductors inside a panelboard.
- **WHY:** NEC 240.4(D) sets strict maximum overcurrent ceilings regardless of higher 75°C or 90°C ampacity values in Table 310.16; oversizing the breaker relative to conductor gauge and terminal ratings permits dangerous overheating before tripping and fails panel inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) warning that NEC 240.4(D) imposes hard breaker ceilings (30A max) that override Table 310.16 ampacity ratings. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-096` — multiwire_branch_circuits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER terminate a Multiwire Branch Circuit (MWBC) with a shared neutral on separate single-pole breakers without a two-pole breaker or handle tie providing a common disconnecting means.
- **WHEN:** Installing or servicing shared-neutral multiwire branch circuits inside a distribution panelboard.
- **WHY:** Without a common disconnecting means per NEC 210.4(B), switching off one breaker leaves the companion hot energized and returning current on the shared neutral, creating an unexpected electrocution hazard when opening the neutral downstream and failing inspection.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) noting inspectors check every panel for shared neutrals lacking NEC 210.4(B) handle ties. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-105` — dc_fuse_voltage_rating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install 32V-rated automotive fuses (MIDI, MEGA, or ANL) on a 48V LiFePO4 battery system.
- **WHEN:** Protecting a nominal 48V LiFePO4 battery bank (which charges up to ~58V DC) against overcurrent or short-circuit faults.
- **WHY:** When circuit voltage exceeds a fuse's 32V DC arc-extinction rating, blowing the element does not guarantee circuit disconnection; the 48V–58V potential sustains an electrical arc across the blown gap, continuing to conduct fault current until cables melt and burn down vans, garages, or cabins.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): warns that standard 32V MIDI, MEGA, and ANL fuses fail to extinguish arcs on 48V banks—requiring 58V MRBF (small banks), 125V+ Class T, or NH00/NT00 fuses—and notes 32V fuses on 48V systems burn down vans, garages, and cabins. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-107` — lifepo4_bms_short_circuit_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a LiFePO4 battery's internal BMS to interrupt a dead short circuit in place of an appropriately rated Class T, NH00, or MRBF fuse.
- **WHEN:** Designing primary short-circuit protection for single or multi-battery LiFePO4 banks capable of multi-thousand-amp fault currents.
- **WHY:** Relying on BMS MOSFET switching for short-circuit interruption is a marketing myth; instantaneous multi-thousand-amp fault currents from low-resistance LiFePO4 cells can overwhelm or weld solid-state BMS protection before disconnecting, leaving the short live and igniting cabling.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): explicitly rejects BMS short-circuit protection as 'marketing' after demonstrating 2,200A+ fault currents from a single 12V LiFePO4 battery. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-108` — dc_circuit_breaker_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use cheap automotive circuit breakers with red reset buttons for LiFePO4 battery overcurrent or short-circuit protection.
- **WHEN:** Selecting resettable DC circuit breakers instead of fuses on any 12V, 24V, or 48V LiFePO4 battery-to-inverter circuit.
- **WHY:** Inexpensive automotive resettable breakers have dangerously low short-circuit interrupt ratings and unreliable trip mechanisms; during a real LiFePO4 short circuit dumping thousands of amps, their internal contacts weld shut instead of opening, turning protection into useless 'decoration' while wiring burns.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): flags cheap red-reset-button automotive breakers as untrustworthy because low interrupt ratings cause them to weld shut under real short circuits. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-109` — dc_breaker_voltage_rating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install a DC circuit breaker rated for '48V max' (even from reputable brands like Blue Sea Systems) on a nominal 48V LiFePO4 battery bank.
- **WHEN:** Choosing a trusted marine/DC thermal-magnetic breaker for a 48V nominal (16S) LiFePO4 system.
- **WHY:** A nominal 48V LiFePO4 battery charges up to ~58V DC, exceeding a 48V-max breaker's rated voltage by ~10V; attempting to interrupt a fault above rated voltage risks sustained internal arcing and failure to clear the circuit, requiring a high-voltage DC MCCB (e.g., 500V DC / 25kA AIC) or Class T/NH00 fuse instead.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): specifically warns against using a Blue Sea Systems 48V-max breaker on a 48V LiFePO4 bank because charging hits ~58V above specification. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-112` — dc_cable_ampacity_insulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT size DC battery cables without verifying the conductor insulation's temperature rating (90°C PVC vs. 105°C welding cable vs. 200°C silicone) and ensuring cable ampacity exceeds the fuse rating.
- **WHEN:** Selecting wire gauge (AWG or mm²) between a LiFePO4 battery, its main fuse (e.g., 250A), and the inverter.
- **WHY:** Conductor ampacity depends heavily on insulation thermal limits: a 250A circuit requires 1/0 AWG (50 mm²) with 105°C synthetic rubber welding cable, whereas 90°C PVC insulation needs 4/0 AWG (120 mm²); picking 1/0 AWG PVC cable allows the conductor to overheat and melt before a 250A fuse blows.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): contrasts 1/0 AWG (50 mm²) 105°C welding cable against 4/0 AWG (120 mm²) 90°C PVC cable for the exact same 250A battery fuse. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-125` — fuse_breaking_capacity_aic (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER choose a LiFePO4 battery fuse by amp rating and 32 V voltage rating alone while ignoring its short-circuit breaking (interrupting) capacity.
- **WHEN:** When choosing between AMI, MIDI, MEGA, AMG, or ANL fuse types for a low-impedance 12 V or 24 V lithium battery bank.
- **WHY:** Lithium batteries can discharge thousands of amps in a fraction of a second during a dead short; if a fuse's breaking capacity is too low, the arc bridges the melted element—turning the fuse into a welding rod that keeps conducting fault current and causes a fire.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", parts 2–3) describes low-breaking-capacity fuses turning into a "welding rod" under lithium short circuits and recommends ANL fuses (~6000 A breaking capacity, 2–3x higher than alternatives). ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-127` — bms_cutoff_vs_dedicated_fuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on cheap generic inline DC circuit breakers or the battery BMS's electronic cutoff as your primary high-energy short-circuit protection.
- **WHEN:** When designing primary short-circuit and fire protection for high-current 12 V–24 V LiFePO4 battery installations.
- **WHY:** BMS electronic cutoffs may react too slowly or fail under massive dead-short surges, while low-grade inline circuit breakers lack adequate interrupting capacity and fail to clear high-energy lithium faults safely before cables ignite.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 3) explicitly warns against trusting cheap inline circuit-breaker products or relying solely on BMS cutoff responsiveness instead of a high-breaking-capacity ANL fuse. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-129` — breaker_aic_welded_closed_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a low-breaking-capacity (1,000–2,000 A AIC) 48 V DC breaker on a large LiFePO4 bank, and NEVER assume toggling its handle open actually cut power after a fault.
- **WHEN:** When selecting or inspecting 48 V DC overcurrent protection on multi-kWh lithium banks instead of 10,000–25,000 A MCCBs or Class T fuses.
- **WHY:** Fault currents exceeding a 1,000–2,000 A breaker's breaking capacity weld its internal contacts shut; manual open/close handle cycling appears functional while 300+ A continues flowing, heating the breaker past 310°F until it melts and ignites.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) demonstrated a 48 V low-AIC breaker welding closed during a dead short—passing 300 A regardless of handle position and exceeding 310°F on his thermal camera toward melting. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-150` — subzero_lithium_plating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit high C-rate charging below 0 C based solely on pack voltage limits without active pre-heating or impedance-derived anode potential bounds
- **WHEN:** Designing BMS fast-charge derating curves and pre-conditioning logic for cold-climate EV and stationary Li-ion packs
- **WHY:** Below 0 C, sluggish Li+ intercalation kinetics and elevated electrolyte viscosity drive the local graphite surface potential negative versus Li/Li+ even while cell terminal voltage appears within spec, depositing metallic lithium onto the anode.
- **PROOF:** Electrochemical extreme-fast-charging studies (NIH/PMC) confirm sub-zero high-rate charging increases electrolyte viscosity and charge-transfer overpotential, pushing local graphite anode potential below Li/Li+ equilibrium and plating metallic lithium (nih.gov). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675798/))

### `EE-152` — dendrite_separator_isc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a sub-zero fast-charge event that completes without immediate fault as benign when lithium plating diagnostics are absent
- **WHEN:** Validating BMS state-of-health (SoH) and latent internal-short detection across multi-cycle fleet operation
- **WHY:** Plated lithium grows in needle-like or mossy dendritic morphologies that propagate across later normal cycles until physically puncturing the porous polymer separator, creating a microscopic internal short whose intense Joule heating triggers full-cell melt at 130-150 C.
- **PROOF:** MDPI and NIH/PMC dendrite failure studies establish that mossy and needle-like plated lithium dendrites elongate over subsequent charge-discharge cycles until piercing the polymer separator, causing localized Joule heating, SEI failure, and separator melt at 130-150 C (mdpi.com). ([source](https://www.mdpi.com/2304-6740/14/5/138))

### `EE-163` — un383_battery_certification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a multi-cell lithium battery pack by air relying solely on component cells' UN 38.3 certifications without completing battery-level UN 38.3 qualification.
- **WHEN:** When assembling custom lithium-ion or lithium-metal battery packs from individually UN 38.3 certified cells for air freight.
- **WHY:** UN Manual 38.3.2.1 explicitly mandates that every assembled battery type—even when built exclusively from previously tested component cells—must pass battery-level T.1–T.5 (plus T.7 if rechargeable), and IATA carriers and PHMSA hold cargo immediately when the 10-element Test Summary does not match the exact assembled pack model, Wh, and mass.
- **PROOF:** UN Manual of Tests and Criteria Sub-section 38.3.2.1 ("All non-rechargeable battery types, including those composed of previously tested cells, shall be subjected to tests T.1 to T.5. All rechargeable battery types... T.1 to T.5 and T.7") and PHMSA 49 CFR § 173.185 Test Summary rules. ([source](https://www.prba.org/wp-content/uploads/Sub-section-38.3-UN-Manual-6th-Revised-Edition-with-corrections.pdf))

### `EE-164` — un383_retest_triggers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT modify BMS protection firmware, cutoff thresholds, protective hardware, or cell-connection topology on a UN 38.3 certified pack without retesting it as a new type.
- **WHEN:** When pushing OTA/factory BMS firmware updates, swapping protection MOSFETs/ICs, or reconfiguring 2S2P to 4S1P packs after initial UN 38.3 certification.
- **WHY:** Under UN 38.3.2.2 Note (b)–(f), any change to protective hardware or software, safety vents, cell count/connection mode, or mass (for T.4 shock <150 g_n) classifies the pack as an uncertified "new type" even if nominal Wh and voltage change by <20%, voiding the Test Summary and triggering PHMSA 49 CFR § 173.185 civil penalties and air-cargo seizures.
- **PROOF:** UN Manual of Tests and Criteria Sub-section 38.3.2.2(b) & Note (a)–(f) (explicitly listing "A change of protective devices, including hardware and software" and "connecting mode of component cells") and PHMSA 2024 Test Summary guidance. ([source](https://unece.org/fileadmin/DAM/trans/danger/publi/manual/Manual%20Rev5%20Section%2038-3.pdf))

### `EE-165` — un383_pass_fail_criteria (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a single-cell protected lithium battery is exempt from UN 38.3 T.7 Overcharge or passes T.1/T.2 solely because no fire, rupture, or visible leak occurred.
- **WHEN:** When qualifying 1S lithium packs equipped with a PCM/BMS or reviewing UN 38.3 T.1 Altitude (11.6 kPa) and T.2 Thermal (+72 C / -40 C) test reports.
- **WHY:** Under 38.3.2.1 and 38.3.3(d), single-cell batteries equipped with overcharge protection must undergo T.7 (only unprotected component units relying on external equipment protection are exempt), and T.1/T.2 fail even without fire or visible leakage if post-test OCV drops below 90% of initial OCV or mass loss exceeds Table 38.3.1 limits (0.5% M<1 g, 0.2% 1–75 g, 0.1% M>75 g).
- **PROOF:** UN Manual of Tests and Criteria Sub-section 38.3.2.1, 38.3.3(d), Table 38.3.1 (0.5% for M<1 g, 0.2% for 1–75 g, 0.1% for M>75 g mass-loss limits), and 38.3.4.1.3 / 38.3.4.2.3 (≥90% pre-test OCV requirement). ([source](https://www.prba.org/wp-content/uploads/Sub-section-38.3-UN-Manual-6th-Revised-Edition-with-corrections.pdf))

### `EE-177` — subsea_power_electronics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER submerge unmodified sealed press-pack or gel-potted planar power modules in pressure-compensated oil
- **WHEN:** When adapting power semiconductor converters for deep-sea pressure-balanced vessels up to 300 bar (3000 m)
- **WHY:** Standard press-pack IGBTs trap sealed SF6 gas cavities and standard planar modules contain an air pocket between the silicone gel and plastic cover. Under hydrostatic pressurization or rapid pressure slews, those gas voids implode and crush bond wires or housings; only opened structures vacuum-filled with degassed incompressible dielectric ester survive.
- **PROOF:** Pittini & Hernes (SINTEF Energy Research, SPE 154399, Feb 2012) tested components up to 100 bar N2 (12 s slew) and 300 bar Midel 7131 synthetic ester, proving unmodified sealed housings deform permanently while opened, vacuum-filled chip assemblies operated continuously for 3 months at 300 bar and 600 V. ([source](https://www.spe.org/media/filer_public/88/94/8894838e-b7ee-4588-b27f-1a3c39d7b12c/02_12_17_154399.pdf))

### `EE-178` — subsea_power_electronics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume hyperbaric oil testing bounds 1-bar dielectric breakdown or that silicone gel blocks seawater ingress
- **WHEN:** When qualifying pressure-neutral gel-encapsulated or oil-filled subsea high-voltage electronics for deployment
- **WHY:** Dielectric liquid breakdown strength increases with hydrostatic pressure, making 1-bar surface operation—not 300-bar depth—the worst-case electrical breakdown regime, while stripping gel exposes bare dies to particulate flashover. Simultaneously, RTV-2 silicone gel is permeable to water and gases; diffused seawater deposits ionic salts along the PCB surface, collapsing partial-discharge inception voltage by nearly an order of magnitude.
- **PROOF:** Pittini & Hernes (SPE 154399) establish 1 bar—not 300 bar—as the critical liquid voltage-breakdown regime (while warning gel-stripped dies flash over from oil contaminants); Univ. of Rostock (MDPI Energies 16(14):5353, 2023) measured 5 mm FR-4 PD inception plunging from ~31 kV to 3.884 kV after 26 d in 90 C water and 16.70 pC bipolar PD at 8.260 kV in seawater. ([source](https://www.mdpi.com/1996-1073/16/14/5353))

### `EE-019` — grounding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT float a benchtop oscilloscope (defeating its earth ground) to probe mains/wall-powered equipment.
- **WHEN:** Measuring waveforms on wall-powered units under test with a benchtop oscilloscope that has exposed BNC ground shells, probe ground clips, or auxiliary cables (such as RS-232 to a PC).
- **WHY:** Floating a large chassis puts hazardous potential on exposed BNC connectors and probe ground clips. Moreover, forgotten peripheral links like RS-232 to an earth-grounded PC silently re-ground the scope; attaching the probe clip to a non-earth DUT node immediately shorts it to earth and blows a fuse (or worse). Isolate the DUT with an isolation transformer or use a battery-powered handheld scope instead.
- **PROOF:** Answer warns floating a large scope "would include exposed ground on the BNC connectors and the probe ground clips" creating danger, and notes "a permanent RS-232 connection to my computer" means "The scope would actually not be floating. At best a fuse would pop when it is first connected to a wall powered unit under test in the wrong place." ([source](https://electronics.stackexchange.com/a/27076))

### `EE-131` — breaker_mechanical_trip_indication (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a breaker's external reset arm position alone to diagnose whether a circuit tripped or cleared during a 300 A+ DC fault.
- **WHEN:** When testing, troubleshooting, or resetting DC circuit breakers on lithium battery systems after an overcurrent or short-circuit event.
- **WHY:** Marginal or stressed DC breakers can fail to trip consistently on a first 300 A surge or open their internal contacts without flipping out the external reset lever, creating deceptive circuit-state readings during live fault recovery.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank!", part 1) observed one breaker fail to trip on its initial 300 A test before tripping on retry, and another breaker disconnect current internally while its reset arm failed to flip out. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-133` — lifepo4_bms_fault_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a BMS-protected lithium battery bank is safely de-energized just because dead-shorted terminal voltage drops below 1 V.
- **WHEN:** Immediately after an overcurrent or dead-short fault trips a parallel BMS-protected LiFePO4 battery bank.
- **WHY:** Electronic BMS overcurrent protection interrupts the fault faster than thermal breakers, dropping bus voltage below 1 V, then automatically resets and re-energizes the bank after a few seconds—creating an unexpected live-bus re-arc and electrocution hazard.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") dead-shorted an 88 kWh bank, measured below 1 V after BMS shutdown, and observed the batteries beep, auto-reset, and restore bus voltage a few seconds later. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

## Tier A — Empirical Failure Modes & Postmortems (25)

### `EE-101` — mixed_signal_pcb_grounding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT split the ground plane between analog and digital sections on a mixed-signal PCB; use a single continuous solid ground plane instead.
- **WHEN:** Designing or troubleshooting mixed-signal PCBs containing both analog and digital circuits, especially when trying to prevent or fix EMI failures.
- **WHY:** Splitting the ground plane between analog and digital domains causes EMI problems on real boards; Rick Hartley eliminated EMI failures across roughly two dozen boards simply by removing their ground splits, and Robert Feranec confirmed encountering the exact same EMI failure mode.
- **PROOF:** Rick Hartley and Robert Feranec (Fedevel Academy, 'Ground in PCB Layout - Separate or Not Separate?'): Hartley states he has never split analog and digital grounds since starting PCB design in 1977 and resolved roughly two dozen EMI cases by removing ground splits, which Feranec corroborates from his own experience. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-149` — sympathetic_inrush_ferroresonance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER energize unloaded transformers through series-graded open breakers, single-pole switching, or parallel to already-energized banks without checking 87T 2nd-harmonic blocking and EMT ferroresonance damping.
- **WHEN:** When planning substation energization sequences during black-start restoration or parallel transformer switching in low-short-circuit networks.
- **WHY:** Switching a parallel bank induces transient DC-offset sympathetic inrush in the already-energized transformer—potentially tripping healthy 87T differential relays—while energizing an unloaded saturable iron core through breaker grading capacitance or open-phase coupling excites chaotic ferroresonance overvoltages that rupture surge arresters and transformer insulation.
- **PROOF:** RTDS/CIGRE and IntechOpen/IEEE PSRC transformer transient analyses document sympathetic inrush misoperations on 87T relays and destructive multi-per-unit ferroresonance overvoltages during unbalanced or series-capacitive switching. ([source](https://www.rtds.com/technology/case_studies/generator-and-transformer-protection---bc-hydro))

### `EE-176` — hvdc_commutation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER assume CFPREV firing advance prevents first-cycle commutation failure mid-commutation or in weak SCR <= 3 grids
- **WHEN:** When specifying LCC-HVDC fault ride-through margins for low Short-Circuit Ratio (SCR <= 3) receiving grids
- **WHY:** If an AC voltage dip strikes after valve commutation has already started, advancing subsequent firing pulses cannot restore the active valve's lost voltage-time area. Worse, in weak networks (SCR = 3), advancing the inverter firing angle spikes reactive power consumption, depressing the AC bus voltage further into multi-valve collapse.
- **PROOF:** Oketch (Chalmers Univ. / ABB Ludvika, 2016) point-of-wave scans (100-118 ms, 2 ms steps) show both existing and improved CFPREV fail at 104, 106, 108, and 114 ms on 1-phase faults (SCR = 5) and fail on all 3-phase faults (83-92% voltage), while SCR = 3 fails at 85% 1-phase voltage where SCR = 5 rides through. ([source](https://publications.lib.chalmers.se/records/fulltext/242743/242743.pdf))

### `EE-102` — mixed_signal_pcb_layout_partitioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT pack analog and digital circuits tightly together or route analog traces into the digital area (or vice versa), even over a unified solid ground plane.
- **WHEN:** Laying out components and routing signals on a mixed-signal PCB with a single unsplit ground plane, or after removing a ground split during EMI remediation.
- **WHY:** Placing analog and digital sections too close together with traces crossing into the opposing region allows high-frequency digital harmonic energy to couple into analog signals and make them misfire or malfunction until the circuits are separated and the crossing traces are rerouted.
- **PROOF:** Rick Hartley (with Robert Feranec, 'Ground in PCB Layout - Separate or Not Separate?'): cites the sole case in his career where removing a ground split caused a circuit malfunction because analog and digital parts were too close together with traces crossing between domains; separating the circuits and rerouting those traces stopped the misfiring. ([source](https://www.youtube.com/watch?v=vALt6Sd9vlY))

### `EE-113` — system_voltage_architecture (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT build a 12V battery system for inverters larger than 2,000W (e.g., 3,000W+ loads); step up to 24V or 48V instead.
- **WHEN:** Architecting nominal DC bus voltage for an off-grid solar/inverter installation exceeding 2,000W AC output.
- **WHY:** At 12V, pushing past 2,000W drives DC currents into 'the red zone' (>200A–300A+), forcing massive, prohibitively expensive cabling (4/0 AWG+), oversized fuses, and heavy voltage-drop/heat losses that disappear when doubling or quadrupling system voltage to 24V or 48V.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): caps his 12V recommendation at 2,000W maximum and directs anyone needing a 3,000W+ inverter to 24V or 48V to avoid expensive oversized cables. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-123` — inverter_dc_current_derating (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT calculate inverter DC fuse and cable current by dividing nominal AC output watts by resting 12.8 V without factoring in inverter inefficiency and voltage sag down to 12.0 V.
- **WHEN:** When computing worst-case continuous DC current for a 12 V LiFePO4 inverter circuit under full rated AC load.
- **WHY:** Omitting conversion losses (e.g., 87% efficiency) and battery voltage sag to 12.0 V underestimates actual DC draw (191.6 A instead of 180 A on a 2000 W load), leading to undersized cables and fuses operating dangerously close to continuous thermal or BMS trip limits.
- **PROOF:** Solar Saving ("How to Size Your Lithium Battery Fuse to Inverter?", part 1) demonstrates with a Creabest 2000 W inverter at 87% minimum efficiency (2299 W DC / 12 V = 191.6 A vs. 180 A at 12.8 V) against a 200 A Watt Cycle BMS limit. ([source](https://www.youtube.com/watch?v=coLpetdzzx0))

### `EE-138` — battery_busbar_fault_current_sizing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER expect 2 AWG interconnects or 500 A-limited battery busbars to sustain thousands of amps long enough to clear high-AIC fuses.
- **WHEN:** When verifying overcurrent protection against high-breaking-capacity (20,000 A) DC fuses rated to require multi-second fault current.
- **WHY:** While an 88 kWh bank with 200 A-rated batteries can surge violently for the first millisecond, 500 A battery busbar limits and 2 AWG interconnecting cables throttle sustained fault current below the thousands of amps for several seconds needed to open high-AIC fuses.
- **PROOF:** DIY Solar Power with Will Prowse ("DEAD SHORT 88kWh Lithium Battery Bank! What Will Break First?!") showed an 88 kWh bank with 500 A busbar limits and 2 AWG ("2 W") cables could not sustain thousands of amps for several seconds to trip a 500 V, 20,000 A breaking-capacity fuse. ([source](https://www.youtube.com/watch?v=mEeIDxOkN9w))

### `EE-143` — sso_phasor_filter_blind_spot (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER rely on standard fundamental-frequency (50/60 Hz) cosine/Fourier-filtered overcurrent or distance relays to detect and clear subsynchronous oscillations (SSO).
- **WHEN:** When specifying protection and disturbance monitoring for IBR plants or synchronous generators near series-compensated corridors or weak grids.
- **WHY:** Digital distance and overcurrent relays use full-cycle Fourier/cosine bandpass filters centered at 50/60 Hz specifically to reject off-nominal frequencies; as a result, growing 10-40 Hz SSO currents pass invisibly through the protection blind spot until overvoltage or mechanical/converter destruction occurs.
- **PROOF:** CIGRE USNC and ERCOT SSO protection analyses confirm standard digital relay phasor filters attenuate sub-synchronous components, necessitating dedicated sub-harmonic/SSO relays and high-rate point-on-wave monitors. ([source](http://cigre-usnc.org/wp-content/uploads/2015/10/Gong.pdf))

### `EE-145` — gic_relay_87t_24_misoperation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER assume transformer differential (87T) second-harmonic restraint or unrestrained overexcitation (24 V/Hz) elements behave identically during sustained GIC saturation as during transient energization inrush.
- **WHEN:** When configuring transformer protection (87T, 24 V/Hz, 50/51) for EHV autotransformers and step-up units exposed to geomagnetic storms.
- **WHY:** Unlike decaying energization inrush, GIC half-cycle saturation is quasi-continuous and produces anomalous even/odd harmonic ratios that can confuse legacy 87T restraint or trip unrestrained overcurrent elements, while extreme distorted flux triggers V/Hz (24) overexcitation trips on transformers critically needed to support collapsing grid voltage.
- **PROOF:** DOE/EnerNex/Doble NERC TPL-007 protection analyses document false 24 V/Hz trips, 87T harmonic-restraint anomalies, and 59N/50FP capacitor harmonic trips during GIC saturation events. ([source](https://www.enernex.com/blog/geomagnetic-disturbance-gmd-grid-impact-assessment-studies/))

### `EE-153` — precharge_sequencing_fault (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT transition from precharge to main-positive contactor closure on a fixed timer alone without verifying DC-link ΔV convergence
- **WHEN:** Implementing BMS precharge sequencing across varying DC-link capacitances, temperatures, or downstream loads
- **WHY:** If downstream leakage, low temperature, or a DC-bus short slows capacitor charging, a blind timeout closes the main positive contactor across a large remaining voltage delta instead of >=90-95% pack voltage (ΔV < 20 V), arc-welding the main contacts.
- **PROOF:** TE Connectivity precharge design guidance specifies closing main negative, charging through the precharge resistor until DC-link voltage reaches 90-95% of pack voltage (ΔV < 20 V), and only then closing main positive before opening precharge (te.com). ([source](https://www.te.com/content/dam/te-com/documents/channel/marketing-materials/auto-white-paper-evc-250-main-contactor-english.pdf))

### `EE-160` — pdn_anti_resonance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT leave parallel PDN decoupling anti-resonance peaks unverified under operating DC bias on the assumption that nominal capacitance ratios fix the impedance profile.
- **WHEN:** When paralleling multiple Class II MLCC values or footprints on high-di/dt power distribution networks to suppress switching noise.
- **WHY:** DC-bias capacitance loss reduces effective C while mounting inductance and ESL remain essentially constant, shifting LC resonant and parallel anti-resonant frequencies upward and altering impedance peak height—which can land an undamped anti-resonance spike squarely on a clock or switching harmonic and trigger FCC radiated emissions failure.
- **PROOF:** EPCI Passive Components Blog Section 3.2 Figure 12 (citing Istvan Novak et al. parasitic-interconnect parallel-capacitor model showing upward resonant/anti-resonant shift as capacitance drops under constant ESL). ([source](https://passive-components.eu/high-cv-mlcc-dc-bias-and-ageing-capacitance-loss-explained-2/))

### `EE-162` — differential_pair_emi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT route high-speed differential pairs (USB, LVDS, PCIe) over a reference-plane void or split on the assumption that return current cancels exclusively within the pair.
- **WHEN:** When routing differential pairs across power-plane islands, dense via anti-pad voids, or split AGND/DGND pours.
- **WHY:** Trace-length skew, manufacturing asymmetry, and common-mode noise prevent 100% differential cancellation inside real PCB pairs, so a fraction of return current and common-mode energy still couples to the reference plane; crossing a slot induces differential-to-common-mode conversion and leaks RF energy directly through the slot aperture.
- **PROOF:** Analog Devices Technical Article ("Successful PCB Grounding with Mixed-Signal Chips — Follow the Path of Least Impedance") and mixed-signal differential-pair return-path guidance. ([source](https://www.analog.com/en/resources/technical-articles/successful-pcb-grounding-with-mixedsignal-chips--follow-the-path-of-least-impedance.html))

### `EE-175` — hvdc_commutation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT evaluate post-fault LCC-HVDC commutation margin using fundamental-frequency voltage magnitude alone
- **WHEN:** When designing CFPREV and post-fault recovery controllers to stop consecutive LCC-HVDC commutation failures
- **WHY:** Surging DC current after the first commutation failure saturates converter transformers, injecting 2nd-15th order harmonics into the inverter bus. Even after fundamental voltage and current appear recovered, harmonic distortion shrinks the available commutation voltage-time area and shifts line-voltage zero crossings by Δφ, triggering secondary commutation failures.
- **PROOF:** MDPI Processes 10(10):2073 (CIGRE PSCAD, 200 ms 3-phase fault) measured 42.4% 2nd-15th harmonic distortion during fault and a 26.1% post-fault saturation peak at 2.24 s; harmonic area + zero-crossing offset modeling prevented CF up to 23.8% 3-phase and 67.28% 1-phase fault severity vs 17.9% for standard CFPREV. ([source](https://www.mdpi.com/2227-9717/10/10/2073))

### `EE-059` — pcb_esd_dfm (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hardwire a peripheral's USB shield directly in solid copper without a 0 Ω resistor footprint (or configurable link) assuming the host obeys single-end shield grounding.
- **WHEN:** During PCB layout of any shielded-connector device (USB, Ethernet) facing 4 kV+ ESD compliance testing or unknown upstream hosts.
- **WHY:** Upstream hosts frequently violate the convention that only the host grounds the shield; committing solid copper prevents post-layout swapping between direct ground, RC termination, or isolation if ESD contact-discharge tests fail or ground-loop currents emerge.
- **PROOF:** Answer cites real-world ESD test failures on a stainless-steel-housed device that only passed 4 kV contact discharge after adding an RC link and metal contact tab, and advises always placing a 0 Ω resistor on shield-to-ground because host compliance cannot be assumed. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-087` — mixed_gauge_conduit_fill (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use NEC Chapter 9 Annex C fill tables (such as Table C.1 for EMT) to determine conduit capacity when pulling conductors of different wire gauges in the same raceway.
- **WHEN:** Planning commercial conduit pulls that combine different conductor sizes (e.g., one #3 AWG and three #6 AWG) inside a single raceway.
- **WHY:** Annex C tables are pre-figured solely under the assumption that every conductor in the conduit is the exact same gauge; applying them to mixed-gauge pulls yields wrong conductor limits that exceed the 40% volume allowance, risking jammed pulls, insulation damage, and overheating.
- **PROOF:** Electrician U (How to Master Commercial Panel Wiring: Tips Electricians Swear By, part 1) warning that Annex C Table C.1 assumes uniform wire size and requires a different calculation method for mixed gauges like a #3 AWG with three #6 AWG conductors. ([source](https://www.youtube.com/watch?v=_SbQcswuzns))

### `EE-092` — conduit_strapping_support (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install Electrical Metallic Tubing (EMT) without support within 3 feet of every box, cabinet, conduit body, or termination point and at intervals not exceeding 10 feet along the run.
- **WHEN:** Routing and strapping EMT raceway runs between junction boxes, panels, or conduit bodies.
- **WHY:** Unsupported EMT exerts mechanical leverage and stress on connectors, locknuts, and termination hubs, risking pulled-apart couplings or broken grounding continuity through the raceway and failing NEC 358.30 inspection checks.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 1) citing NEC 358.30 EMT strapping distances. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-098` — grounding_electrode_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confuse the Grounding Electrode Conductor (GEC, sized per NEC Table 250.66) with the Equipment Grounding Conductor (EGC, sized per Table 250.122) when sizing service grounding.
- **WHEN:** Sizing conductors from service equipment to earth electrodes (rods, pipes, plates) versus circuit fault-clearing conductors inside conduit.
- **WHY:** The GEC connects the panel to earth to stabilize voltage and handle lightning surges (capped at 6 AWG copper per NEC 250.66(A) when feeding only a rod, pipe, or plate), whereas the EGC clears internal faults; applying the wrong table causes mis-sized grounding conductors that fail service inspections.
- **PROOF:** Voltage Vault (10 NEC Mistakes That Fail Inspections & Exams, part 2) distinguishing Table 250.66 / 250.66(A) (6 AWG copper cap for rod/pipe/plate-only connections) from Table 250.122 EGC sizing. ([source](https://www.youtube.com/watch?v=rf7mOtcPAMQ))

### `EE-110` — dc_mccb_load_switching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use a DC molded case circuit breaker (MCCB) as an everyday on/off switch to break full continuous inverter load.
- **WHEN:** Isolating a high-voltage/high-amperage LiFePO4 battery bank protected by a DC MCCB (e.g., 500V DC, 600A, 25kA interrupt rating).
- **WHY:** Opening an MCCB repeatedly under full DC load draws heavy internal arcs across the contacts, degrading contact surfaces and risking premature breaker failure; shutting down loads/inverters first before opening the breaker preserves contact integrity.
- **PROOF:** Cleversolarpower by Nick ('How to Size Your Battery Fuse to Inverter'): advises against switching DC MCCBs under full load, instructing users to turn off loads first before opening the breaker. ([source](https://www.youtube.com/watch?v=32yXMsXmZ8A))

### `EE-118` — lifepo4_bms_serviceability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build long-term solar storage around sealed LiFePO4 batteries whose BMS cannot be swapped or replaced with an exact-match spare.
- **WHEN:** When specifying or deploying LiFePO4 battery banks intended for multi-year off-grid or residential solar operation.
- **WHY:** In low C-rate solar cycling, LiFePO4 cells rarely fail before exhibiting minor capacity fade, whereas the BMS electronics are the primary point of failure and will eventually die, stranding healthy cells inside an unserviceable pack.
- **PROOF:** DIY Solar Power with Will Prowse ("The Rules of LiFePO4", part 3) explains that LiFePO4 cell failure is rare while BMS failure is "not if but when," advising buyers to choose swappable-BMS batteries and stock exact-match spare BMS units. ([source](https://www.youtube.com/watch?v=UbZiHzflKMY))

### `EE-154` — dc_arc_extinction_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on standard AC-rated switching or unassisted air-gap contactors to interrupt high-voltage DC fault currents
- **WHEN:** Specifying main disconnect contactors and arc-suppression chambers for 400 V to 1500 V EV and BESS DC buses
- **WHY:** Unlike AC currents that cross zero naturally to quench plasma, unidirectional HVDC sustains a high-energy arc across separating contacts, eroding or welding the contact bridge shut if interrupted under load or fault without magnetic/hermetic arc extinction.
- **PROOF:** Durakool HVDC contactor physics documentation details that DC arcs lack current zero-crossings and sustain plasma across opening gaps, requiring dedicated arc-extinction design and precharge coordination to prevent contact melting and welding (durakool.com). ([source](https://www.durakool.com/media/wqej3oyj/hvdc-contactors-failure-modes.pdf))

### `EE-155` — pyrofuse_welded_contactor_backup (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER depend solely on passive thermal melting fuses as backup isolation for welded HVDC contactors during crashes or mid-range faults
- **WHEN:** Designing redundant galvanic disconnect architectures for high-voltage EV battery packs and BESS racks
- **WHY:** Once a contactor welds closed, the BMS cannot open it; passive thermal fuses require large sustained fault currents (taking seconds or minutes at mid-level faults) and ignore crash or welded-contactor triggers, leaving live HV exposed without <1 ms pyrotechnic severance.
- **PROOF:** Sensata pyrofuse technical specifications show passive thermal fuses take seconds or minutes to melt under overcurrent, whereas an actively triggered pyrofuse fires a micro-gas piston to sever the busbar mechanically in under 1 ms (sensata.com). ([source](https://www.sensata.com/sites/default/files/a/sensata-el-ev-pyrofuse-whitepaper.pdf?cb=ff3aedae))

### `EE-156` — bms_welded_contactor_diagnostics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely exclusively on contactor coil command state or a single auxiliary switch without post-open terminal voltage verification
- **WHEN:** Implementing BMS key-off and fault-isolation safety diagnostics on dual-pole (positive + negative) HVDC packs
- **WHY:** If one pole welds shut while the opposite contactor opens, downstream load voltage collapses and masks the welded pole; the system silently loses double-fault galvanic safety until a ground fault or second-pole failure completes a lethal circuit.
- **PROOF:** Hotson International HVDC BMS architecture guidance mandates continuous monitoring of terminal voltage across contactor poles alongside auxiliary feedback so stuck-closed or welded contactors trigger immediate fault isolation (hotsoninternational.com). ([source](https://www.hotsoninternational.com/anti-welding-of-high-voltage-dc-contactors-in-forklift-battery-packs/))

### `EE-058` — pcb-design (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a single adjacent pin-to-pin measurement when identifying an unknown fine-pitch SMD IC package.
- **WHEN:** Reverse-engineering or replacing an unidentified SMT component on a PCB where standard IPC-7351 pitches differ by fractions of a millimeter (e.g., 1.0 mm vs. 1.25 mm) using manual calipers or a ruler.
- **WHY:** Measurement uncertainty across a single pin gap easily spans the 0.25 mm difference between close standard pitches, causing package and footprint misidentification; measuring across multiple pins and dividing by the pin count reduces per-pitch measurement error proportionally.
- **PROOF:** Answer warns "it can be difficult to tell (for example) the difference between a 1mm pitch to a 1.25mm pitch. Make sure the measurement is precise, or measure across multiple pins and divide by the number of pins to get the pin pitch." ([source](https://electronics.stackexchange.com/a/334129))

### `EE-114` — lifepo4_bms_sleep_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT declare a ~0V LiFePO4 battery dead or defective when an auto-sensing charger/inverter-charger refuses to start; wake it with ~14V from a bench supply or 11–14.6V jumper battery first.
- **WHEN:** Troubleshooting an SOK, Ampere Time, Chins, Battle Born, or similar BMS-protected LiFePO4 battery discharged to cutoff where an auto-detecting charger (e.g., AIMS 75A 12V/24V converter) stays off.
- **WHY:** When a LiFePO4 BMS trips low-voltage disconnect, terminal voltage reads ~0V; auto-voltage-selecting chargers/inverter-chargers refuse to engage because they cannot detect whether the bank is 12V or 24V, mimicking a bricked battery even though applying a brief 14V/10A supply or jumper battery wakes the BMS and triggers normal charging.
- **PROOF:** Current Connected ('How to Wake a Sleeping LiFePO4 Battery'): demonstrates on an Amazon customer-returned 0V SOK battery and an AIMS 75A 12V/24V charger that applying 14V at 10A from a bench supply instantly restores 13.5V and triggers the AIMS charger. ([source](https://www.youtube.com/watch?v=TJ_Klwp-JyM))

### `EE-179` — subsea_power_electronics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on widening planar PCB creepage gaps across unslotted FR-4 under silicone gel for subsea HV isolation
- **WHEN:** When routing >3 kV conductors on pressure-neutral silicone-gel-encapsulated subsea PCBs
- **WHY:** Water permeating silicone gel accumulates preferentially along the continuous gel-to-FR-4 boundary, forming an interfacial conductive moisture film that bridges even wide 5-10 mm planar clearances. Physically milling a narrow slit through the FR-4 laminate interrupts this continuous moisture-collection plane and redistributes tangential electric stress, outperforming double the unslotted creepage distance.
- **PROOF:** Univ. of Rostock (MDPI Energies 16(14):5353, 2023, Fig. 9-10) demonstrated that milling a 4 mm x 1 mm intermediate slit in a 5 mm FR-4 gap raised 90 C water-aged PD inception from 3.884 kV to 12.91 kV (3.3x) and raised near-failure withstand from 26.08 kV to 36.35 kV—outperforming an unslotted 10 mm gap (31.32 kV). ([source](https://www.mdpi.com/1996-1073/16/14/5353))
