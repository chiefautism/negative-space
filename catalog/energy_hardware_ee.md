# Electrical Engineering, Power, Materials & Thermal — Negative-Space Constraints (`60` verified)

> Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout  
> **Compressed constraints:** `60` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (57)

### `EE-001` — aerospace_radhard_electronics
- **DON'T:** NEVER deploy standard un-hardened CMOS ICs in space or very high-altitude environments without radiation hardening against single-event latch-up (SEL).
- **WHEN (Context/Regime):** Spacecraft, high-altitude avionics, or ionizing-radiation environments containing cosmic-ray heavy ions or solar protons.
- **WHY IT BREAKS:** An ionizing particle strike creates a single-event upset that injects enough charge to trigger the parasitic PNPN thyristor, latching a self-sustaining short circuit that cannot clear without a power cycle and can burn out the chip.
- **PROOF:** "Another common cause of latch-ups is ionizing radiation which makes this a significant issue in electronic products designed for space (or very high-altitude) applications. A single-event latch-up is a latch-up caused by a single-event upset, typically heavy ions or protons from cosmic rays or solar flares." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-002` — analog_rf_stability
- **DON'T:** DO NOT leave unintended feedback paths in RF, audio, or analog amplifying stages where loop gain and phase shift satisfy self-sustaining oscillation conditions.
- **WHEN (Context/Regime):** RF, audio, and analog amplifier stages with parasitic coupling and high high-frequency gain.
- **WHY IT BREAKS:** Unintentional feedback with sufficient gain and phase shift turns the amplifier into an oscillator, causing nonlinear distortion of desired signals, radiated/conducted EMI, wasted power, and destructive heating capable of damaging connected loads such as speakers.
- **PROOF:** "Parasitic oscillation is an unintended self-sustaining oscillation in an electronic circuit, typically caused by unintentional feedback combined with sufficient gain and phase shift in an amplifying device... The oscillations waste power and may cause undesirable heating. For example, an audio power amplifier that goes into parasitic oscillation may generate enough power to damage connected speakers." ([source](https://en.wikipedia.org/wiki/Parasitic_oscillation))

### `EE-003` — digital_clock_domain_crossing
- **DON'T:** DO NOT sample asynchronous signals or signals crossing independent clock domains directly into synchronous logic without synchronizers (or arbiters in self-timed logic), nor violate flip-flop setup and hold times.
- **WHEN (Context/Regime):** Asynchronous inputs, multi-clock-domain interfaces, or synchronous flip-flops operated near setup/hold boundaries.
- **WHY IT BREAKS:** Sampling during a transition traps the bistable element in an unstable equilibrium (Buridan's ass) at a forbidden intermediate voltage/current level for an unbounded resolution time, causing downstream gates to interpret inconsistent logic levels and glitch.
- **PROOF:** "In metastable states, the circuit may be unable to settle into a stable '0' or '1' logic level within the time required... Metastable states are inherent features of asynchronous digital systems, and of systems with more than one independent clock domain... avoidable in fully synchronous systems when the input setup and hold time requirements on flip-flops are satisfied." ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `EE-004` — digital_signal_integrity
- **DON'T:** DO NOT allow parasitic oscillation to occur on logic transitions in digital circuits driving edge-sensitive downstream stages.
- **WHEN (Context/Regime):** Digital logic gates undergoing switching transitions while driving counters or other edge-triggered sequential stages.
- **WHY IT BREAKS:** Self-sustaining oscillation superimposed on a logic transition crosses switching thresholds repeatedly, causing downstream edge-sensitive logic such as counters to register multiple spurious clock/trigger pulses instead of one transition.
- **PROOF:** "In digital circuits, parasitic oscillations may only occur on particular logic transitions and may result in erratic operation of subsequent stages; for example, a counter stage may see many spurious pulses and count erratically." ([source](https://en.wikipedia.org/wiki/Parasitic_oscillation))

### `EE-005` — electromagnetics_power_transmission
- **DON'T:** DO NOT use thick solid conductors sized solely by DC cross-section for high-frequency AC, RF, or long-distance AC power transmission instead of litz wire, tubular conductors, or HVDC.
- **WHEN (Context/Regime):** High-frequency AC/RF windings and transmission lines, or large-diameter 50–60 Hz AC power conductors.
- **WHY IT BREAKS:** Changing magnetic fields induce opposing eddy currents that push current exponentially to the outer skin depth, leaving the conductor core carrying negligible current and sharply increasing effective AC resistance and copper loss/weight.
- **PROOF:** "It is caused by opposing eddy currents induced by the changing magnetic field resulting from the alternating current... Skin effect reduces the effective cross-section of the conductor and thus increases its effective resistance. At 60 Hz in copper, skin depth is about 8.5 mm. At high frequencies, skin depth becomes much smaller." ([source](https://en.wikipedia.org/wiki/Skin_effect))

### `EE-006` — emi_shielding_usb
- **DON'T:** DO NOT isolate a USB connector shield or couple it to shield/logic ground through a resistor or capacitor simply to block ground loops in standard USB hardware.
- **WHEN (Context/Regime):** When terminating a USB connector shield on a PCB near the I/O connector section where shield ground ties to logic ground at a single point (or multiple points in an aperture-free solid metal enclosure).
- **WHY IT BREAKS:** Effective cable shielding requires the lowest possible inductance/impedance path to shunt common-mode noise; inserting a resistor or capacitor forces high-frequency common-mode currents to divert through parasitic capacitance and radiate into the environment, nullifying the shield.
- **PROOF:** Top answer (35 upvotes) states there is 'rarely... a reasonable reason' to insert resistors or capacitors at the shield-to-ground connection because 'such tactics will prevent ground loops, but they will also rend your shielding all but ineffective' by forcing noise through parasitic capacitance. ([source](https://electronics.stackexchange.com/a/10778))

### `EE-007` — esd_ground_loops
- **DON'T:** DO NOT hard-ground a shielded cable (USB, Ethernet) to earth/circuit ground at both ends when one end is floating (e.g., battery laptop) and the other is mains-earth-referenced.
- **WHEN (Context/Regime):** When interconnecting two systems via a shielded cable (USB, Ethernet) whose local 0 V or earth references can differ in potential.
- **WHY IT BREAKS:** Because cable shields have very low DC resistance (e.g., 0.2 Ω), even a small 1 V potential difference between disagreeing ground references drives multi-ampere fault currents (1 V / 0.2 Ω = 5 A) through the shield and connected interface hardware, causing thermal or electrical damage.
- **PROOF:** Answer (29 upvotes) demonstrates that a 0.2 Ω shield path across a 1 V reference mismatch between a battery-powered laptop and mains-earthed equipment drives 5 A of damaging current where it should not flow. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-008` — esd_reliability_safety
- **DON'T:** DO NOT omit worker grounding, antistatic shielding, or humidity control in electronics handling areas, nor assume ESD is harmless when no spark is seen or heard.
- **WHEN (Context/Regime):** During manufacturing, testing, or handling of integrated circuits and solid-state electronics, or in environments with flammable gas, fuel vapor, or coal dust.
- **WHY IT BREAKS:** Visible air breakdown requires ~4 MV/m, so invisible and silent sub-spark discharges still easily exceed solid-state IC breakdown limits to cause permanent latent or catastrophic failure—or ignite explosive gas, vapor, and dust atmospheres.
- **PROOF:** Wikipedia Electrostatic discharge notes air sparks require >~4 million V/m, while 'less dramatic forms, which may be neither seen nor heard, yet still be large enough to cause damage to sensitive electronic devices' permanently destroy ICs unless mitigated via EPAs, grounding, antistatic gear, and humidity control. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `EE-009` — ev_hv_propulsion_contactors
- **DON'T:** Do not deploy electrically activated high-voltage contact switches in an EV drive-motor power path without guarding against uncommanded opening during propulsion.
- **WHEN (Context/Regime):** During active drive-motor energy transfer in 2022-2023 Lucid Air vehicles.
- **WHY IT BREAKS:** Unexpected opening of the electrically activated contactors immediately interrupts high-voltage energy flow to the drive motors, shutting down the electric motors and causing sudden loss of drive power.
- **PROOF:** NHTSA Recall 23V110000 (Lucid Recall SR-23-01-0) on 2022-2023 Lucid Air vehicles where electrically activated contact switches transferring energy to drive motors may unexpectedly open. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V110000))

### `EE-010` — ev_iccu_12v_charging_architecture
- **DON'T:** Do not design or operate an EV electrical architecture in which damage to the Integrated Charging Control Unit (ICCU) halts 12-volt battery charging without protecting against sudden loss of propulsion.
- **WHEN (Context/Regime):** During driving operation on 2022-2024 Kia EV6 vehicles when the ICCU becomes damaged and stops charging the 12V battery.
- **WHY IT BREAKS:** Once the damaged ICCU ceases charging the 12-volt auxiliary battery, 12V bus depletion shuts down critical vehicle control systems and results in loss of drive power.
- **PROOF:** NHTSA Recall 24V200000 (Kia Recall SC302) on 2022-2024 Kia EV6 vehicles where ICCU damage stops 12-volt battery charging and causes loss of drive power. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V200000))

### `EE-011` — evse_thermal_protection
- **DON'T:** Never ship a portable 220V/240V EV charging cable capable of 100% charge current draw without an incorporated temperature sensor in the cable/plug.
- **WHEN (Context/Regime):** Delivering continuous 100% charging current through a portable/compact 220V/240V EVSE cord into unmonitored home receptacles.
- **WHY IT BREAKS:** Without an incorporated thermal sensor to throttle or cut off load on temperature rise, high-resistance heating in an under-rated home outlet or cable continues unchecked at 100% current until overheating causes a fire.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Using the industrial 220V/240V plug at 100% charge setting overheated home outlets or charging cables; Porsche's remedy replaces the cord with a 220V/240V cable incorporating a temperature sensor. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-012` — fluid_machinery_materials
- **DON'T:** DO NOT allow local static fluid pressure on high-velocity wet surfaces (propeller suction sides, pump impellers) to fall below the liquid's vapor pressure upstream of a higher-pressure zone.
- **WHEN (Context/Regime):** In hydraulic pumps, marine propellers, valves, or liquid-cooling loops where fluid acceleration drops static pressure near solid boundaries.
- **WHY IT BREAKS:** Sub-vapor-pressure zones nucleate vapor bubbles that violently collapse when convected into higher-pressure regions; repeated shock-wave implosions near rigid surfaces drive cyclic surface fatigue, pitting, and structural erosion.
- **PROOF:** Wikipedia Cavitation documents that vapor cavities nucleated where static pressure falls below vapor pressure implode upon entering higher-pressure (lower-velocity) zones, generating localized shock waves that inflict cyclic stress and surface-fatigue wear on nearby hard surfaces. ([source](https://en.wikipedia.org/wiki/Cavitation))

### `EE-013` — grid_monitoring_race_conditions
- **DON'T:** NEVER ship unsynchronized race conditions in real-time electric power transmission monitoring and alarm software.
- **WHEN (Context/Regime):** When operating real-time grid telemetry and alarm software (such as General Electric Energy's XA/21) responsible for surfacing local power transmission outages.
- **WHY IT BREAKS:** A race condition in the monitoring software can cause a local outage event to go undetected, preventing operator intervention until the disturbance cascades into a wide-area blackout.
- **PROOF:** Northeast blackout of 2003: triggered by a local outage that went undetected due to a race condition in General Electric Energy's XA/21 monitoring software. ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `EE-014` — grounding
- **DON'T:** DO NOT connect CHASSIS_GND and digital SIGNAL_GND together directly on the PCB inside a metal enclosure.
- **WHEN (Context/Regime):** PCBs with shielded I/O connectors (e.g., RJ45, RS232, USB) enclosed in a metal chassis where connector shields terminate on a peripheral CHASSIS_GND moat.
- **WHY IT BREAKS:** Bonding CHASSIS_GND to SIGNAL_GND on the PCB injects external EMI/RFI and ESD transients from cable shields onto the digital ground plane. Keeping them isolated on the PCB and bonding each separately to the metal chassis (with connector shields touching the chassis or using an adjacent mounting screw) keeps interference and static discharge off the PCB.
- **PROOF:** Answer specifies: "signal GND is connected to the metal case using mounting holes. Chassis GND is connected to the metal case using mounting holes. Chassis GND and Signal GND are NOT connected together on the PCB, but instead use the metal case for that connection" so "any noise or static discharge would stay on the shield/chassis and never make it inside the box or onto the PCB." ([source](https://electronics.stackexchange.com/a/19564))

### `EE-015` — grounding
- **DON'T:** DO NOT leave AC mains neutral floating (unbonded from earth) in a distributed power system under the belief that it isolates users from electric shock.
- **WHEN (Context/Regime):** Distributed AC mains power networks serving buildings and neighboring premises.
- **WHY IT BREAKS:** In a real distributed system, unknown alternate paths back to the transformer (such as ground faults in neighboring systems) can still complete a circuit through a person touching active; furthermore, a floating neutral allows ground-path shorts to couple across in-house and neighboring premises unpredictably.
- **PROOF:** Answer states "With a floating system it is possible to have a short between both in-house and neighboring systems via the ground path... Turning a light on in your house can cause a light to go on in your neighbors house too" and "in a distributed power system... you have no way to know if there is some other path back to the transformer via a different route... you may be in danger of being electrocuted just as much as if your neutral was grounded." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-016` — grounding
- **DON'T:** DO NOT operate AC power distribution switchgear on an ungrounded/floating neutral system.
- **WHEN (Context/Regime):** AC power transmission and distribution switchgear systems.
- **WHY IT BREAKS:** Without an earth ground reference, static electricity accumulates until breakdown voltage is reached, triggering arcing inside switchgear that causes transmitted power loss, overheating, and fires.
- **PROOF:** Answer states: "Without a ground, static electricity will build up to the point where arcing will occur in the switchgear causing significant loss in transmitted power, overheating, fires etc." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-017` — grounding
- **DON'T:** DO NOT omit the earth-to-neutral return path on appliances with grounded metal chassis.
- **WHEN (Context/Regime):** Mains-powered appliances with earth-grounded enclosures protected by fuses or circuit breakers.
- **WHY IT BREAKS:** Fuses and breakers rely on high fault current to trip quickly; without a bonded low-impedance return path from ground back to neutral, an internal live-to-chassis short fails to produce predictable overcurrent tripping, leaving the chassis energized and endangering users.
- **PROOF:** Answer explains: "by giving ground a return path to neutral, a short to the grounded chassis of an appliance causes a predictable outcome in terms of a fuse or breaker response. This provides a great deal of preemptive protection to the user." ([source](https://electronics.stackexchange.com/a/361824))

### `EE-018` — grounding
- **DON'T:** DO NOT expose standard transformer-isolated Ethernet ports (without a common ground) to common-mode voltage differences exceeding ~1500 V.
- **WHEN (Context/Regime):** Interconnecting independently powered devices over standard 8P8C Ethernet links that lack a dedicated signal ground wire.
- **WHY IT BREAKS:** Ethernet omits a common ground conductor by isolating both ends with transformers; common-mode potential differences beyond the transformers' ~1500 V isolation rating exceed their dielectric barrier.
- **PROOF:** Answer states: "Ethernet uses transformers on both sides. This way there is no need for common ground as long as the common mode voltage stays below 1500V generally. The isolation specification of the transformers." ([source](https://electronics.stackexchange.com/a/303310))

### `EE-019` — grounding
- **DON'T:** DO NOT float a benchtop oscilloscope (defeating its earth ground) to probe mains/wall-powered equipment.
- **WHEN (Context/Regime):** Measuring waveforms on wall-powered units under test with a benchtop oscilloscope that has exposed BNC ground shells, probe ground clips, or auxiliary cables (such as RS-232 to a PC).
- **WHY IT BREAKS:** Floating a large chassis puts hazardous potential on exposed BNC connectors and probe ground clips. Moreover, forgotten peripheral links like RS-232 to an earth-grounded PC silently re-ground the scope; attaching the probe clip to a non-earth DUT node immediately shorts it to earth and blows a fuse (or worse). Isolate the DUT with an isolation transformer or use a battery-powered handheld scope instead.
- **PROOF:** Answer warns floating a large scope "would include exposed ground on the BNC connectors and the probe ground clips" creating danger, and notes "a permanent RS-232 connection to my computer" means "The scope would actually not be floating. At best a fuse would pop when it is first connected to a wall powered unit under test in the wrong place." ([source](https://electronics.stackexchange.com/a/27076))

### `EE-020` — grounding
- **DON'T:** DO NOT attach an earth-referenced oscilloscope's ground clip to arbitrary nodes of a wall-powered circuit as if it were an isolated multimeter.
- **WHEN (Context/Regime):** Probing AC wall-powered equipment using a standard earth-referenced benchtop oscilloscope.
- **WHY IT BREAKS:** Unlike an isolated multimeter, the scope's ground clip clamps the probed node directly to earth ground, shorting any non-earth node or elevating other parts of the DUT to dangerous ground-referenced potentials.
- **PROOF:** Answer contrasts a "Grounded" multimeter with bench scopes, explaining "Once the scope is connected, it provides a ground reference to that part of the circuit so other parts could then be at high ground-referenced voltages, which could be dangerous" and warns against "placing the grounding clip incorrectly". ([source](https://electronics.stackexchange.com/a/27076))

### `EE-021` — hv_traction_battery_soc_and_replacement
- **DON'T:** Do not charge EVs affected by potential HV cell electrode misalignment above 80% state of charge before repair, and do not treat an 80% charge cap as a permanent substitute for replacing the high-voltage battery system assembly.
- **WHEN (Context/Regime):** During interim charging and permanent repair of 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles under NHTSA Recall 26V431000.
- **WHY IT BREAKS:** Limiting charge to 80% only mitigates interim risk, whereas the physical electrode misalignment inside the cells remains present until the entire high-voltage battery system assembly is replaced.
- **PROOF:** NHTSA Recall 26V431000 (Kia Recall SC375) instructing owners to limit charging to a maximum of 80% until dealers replace the high-voltage battery system assembly on 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V431000))

### `EE-022` — ic_reliability_cmos
- **DON'T:** NEVER allow voltage on an input or output pin of a CMOS/MOSFET digital IC to exceed a supply rail by more than one diode drop (including from ESD or voltage spikes).
- **WHEN (Context/Regime):** Digital ICs built with complementary PMOS/NMOS output drivers exposed to I/O overvoltage spikes, rail transients, or ESD.
- **WHY IT BREAKS:** Exceeding the rail by >1 diode drop forward-biases the parasitic PNPN thyristor formed by adjacent PMOS and NMOS structures, locking both parasitic transistors into mutual saturation as a low-impedance rail-to-rail short that persists until power-down or overcurrent destruction.
- **PROOF:** "A common cause of latch-up is a positive or negative voltage spike on an input or output pin of a digital chip that exceeds the rail voltage by more than a diode drop... triggering a parasitic structure... equivalent to a thyristor (or SCR), a PNPN structure... They both keep each other in saturation... until a power-down." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-023` — ic_reliability_physics
- **DON'T:** DO NOT exceed safe DC current-density limits in scaled-down microelectronic metal interconnects.
- **WHEN (Context/Regime):** In integrated circuits and fine-pitch microelectronic traces carrying sustained high DC current densities, especially at smaller process nodes.
- **WHY IT BREAKS:** High-density electron flow imparts momentum to metal ions, driving gradual mass transport along the conductor; shrinking trace cross-sections amplify current density and accelerate open/short failures from displaced metal.
- **PROOF:** Wikipedia Electromigration explains that high direct current densities cause momentum transfer from conducting electrons to diffusing metal atoms, transporting conductor material—an effect whose severity increases as IC feature sizes shrink. ([source](https://en.wikipedia.org/wiki/Electromigration))

### `EE-024` — manufacturing_metallurgy
- **DON'T:** NEVER weld susceptible steels with damp welding rods or perform poorly controlled electroplating without controlling surface atomic hydrogen ingress.
- **WHEN (Context/Regime):** Fabricating, welding, acid-etching, or electroplating steels and susceptible alloys that retain fabrication residual stresses.
- **WHY IT BREAKS:** Electrochemical plating reactions or moisture contacting molten weld metal generate atomic hydrogen directly at the metal surface, where it dissolves quickly at room temperature and combines with residual stress to trigger hydrogen-induced cracking.
- **PROOF:** "Hydrogen can also be introduced during manufacturing by the presence of moisture during welding or while the metal is molten. The most common causes of failure in practice are poorly controlled electroplating or damp welding rods." ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `EE-025` — manufacturing_stress_relief
- **DON'T:** DO NOT leave un-annealed cold-working residual stresses or high crevice stress concentrations in metal alloys intended for mildly corrosive service environments.
- **WHEN (Context/Regime):** Cold-worked, tightly assembled, or crevice-loaded alloy hardware exposed to chemical process environments.
- **WHY IT BREAKS:** Locked-in fabrication or assembly tensile stress supplies the mechanical driving force needed for trace corrosive species to nucleate and propagate stress-corrosion cracks prematurely without external overload.
- **PROOF:** "The stresses can be the result of the crevice loads due to stress concentration, or can be caused by the type of assembly or residual stresses from fabrication (e.g. cold working); the residual stresses can be relieved by annealing or other surface treatments." ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-026` — materials_corrosion_mechanics
- **DON'T:** NEVER rely on bright, uncorroded surface appearance to rule out structural failure in tensile-stressed metal alloys exposed to chemically specific environments, especially at elevated temperatures.
- **WHEN (Context/Regime):** Normally ductile alloys carrying tensile stress in chemical process or service environments containing trace alloy-specific active agents, particularly at elevated temperature.
- **WHY IT BREAKS:** Stress corrosion cracking attacks selectively along stress paths with minimal uniform surface corrosion, hiding dense networks of rapidly propagating microscopic cracks beneath a shiny surface until sudden brittle rupture occurs.
- **PROOF:** "The chemical environment that causes SCC for a given alloy is often one which is only mildly corrosive to the metal. Hence, metal parts with severe SCC can appear bright and shiny, while being filled with microscopic cracks... only very small concentrations of certain highly active chemicals are needed to produce catastrophic cracking" ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `EE-027` — materials_electrochemistry
- **DON'T:** NEVER place dissimilar metals in direct electrical contact when both can be bridged by an electrolyte without electrical isolation or corrosion mitigation.
- **WHEN (Context/Regime):** Bimetallic joints, fasteners, busbars, or housings exposed to moisture, condensation, or conductive fluids.
- **WHY IT BREAKS:** The two metals plus the electrolyte form a galvanic electrochemical cell, driving anodic dissolution of the more active metal just as in a single-use battery cell.
- **PROOF:** Galvanic corrosion occurs when "one metal corrodes when it is in electrical contact with another, different metal, and both are in the presence of an electrolyte." ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `EE-028` — materials_fatigue_testing
- **DON'T:** DO NOT predict variable-amplitude fatigue crack-growth life solely from constant-amplitude long-crack coupon averages when short cracks or underloads occur.
- **WHEN (Context/Regime):** When projecting component crack-growth lifetime from constant-amplitude coupon fatigue data under variable service load spectra.
- **WHY IT BREAKS:** Short cracks and intermittent underload cycles accelerate crack propagation significantly faster than constant-amplitude long-crack averages predict, yielding non-conservative lifetime estimates and premature fracture.
- **PROOF:** Wikipedia Fatigue explicitly warns that crack-growth rates differ significantly from constant-amplitude coupon test averages due to 'the increased rate of crack growth associated with short cracks or after the application of an underload.' ([source](https://en.wikipedia.org/wiki/Fatigue_%28material%29))

### `EE-029` — materials_structural_fatigue
- **DON'T:** DO NOT assume a cyclically loaded component is safe from fracture simply because stresses stay well below static yield strength, or leave stress concentrations (holes, interfaces) unmitigated.
- **WHEN (Context/Regime):** In metals, composites, plastics, or ceramics subjected to repeated cyclic mechanical loading over thousands of cycles.
- **WHY IT BREAKS:** Local stress concentrations nucleate microscopic cracks at stresses far below bulk yield; each load cycle advances the crack until its stress intensity factor exceeds fracture toughness, triggering sudden brittle-appearing fracture without prior yielding.
- **PROOF:** Wikipedia Fatigue states: 'The stress values that cause fatigue damage are typically much less than the yield strength of the material,' with microscopic cracks initiating at holes, persistent slip bands, grain boundaries, or composite interfaces and growing until exceeding fracture toughness. ([source](https://en.wikipedia.org/wiki/Fatigue_%28material%29))

### `EE-030` — materials_thermal_mechanics
- **DON'T:** DO NOT design high-temperature or long-duration load-bearing components solely against short-term yield strength without accounting for time-dependent creep deformation.
- **WHEN (Context/Regime):** When metals operate under sustained mechanical stress near a high fraction of their melting point (e.g., turbine blades), or when polymers experience persistent stress or stacked/rolled storage.
- **WHY IT BREAKS:** Time-dependent creep/cold flow slowly accumulates plastic strain even strictly below yield strength, accelerating with temperature; over long service exposures, dimensional growth violates tight clearances (e.g., blade-to-casing contact) or fuses stacked polymer films.
- **PROOF:** Wikipedia Creep documents that persistent sub-yield stresses at elevated temperature (or in plastics as cold flow) accumulate strain over time—causing e.g. turbine blades to creep into casing contact and fail, or stacked plastic sheets to stick together without blocking agents. ([source](https://en.wikipedia.org/wiki/Creep_%28deformation%29))

### `EE-031` — metallurgy_structural_integrity
- **DON'T:** DO NOT subject stressed high-strength steels (or Fe, Ni, Ti, Co, or Pd alloys) near room temperature (< 150 °C) to atomic hydrogen sources such as acid pickling, aqueous corrosion, or cathodic protection.
- **WHEN (Context/Regime):** High-strength steel or susceptible alloy parts under applied or residual tensile stress at low strain rates around ambient temperature.
- **WHY IT BREAKS:** Small atomic hydrogen rapidly permeates the metal lattice and lowers the critical stress required for crack initiation and propagation, causing sudden brittle fracture well below normal ductile limits.
- **PROOF:** "Hydrogen embrittlement is maximised at around room temperature in steels, and most metals are relatively immune to hydrogen embrittlement at temperatures above 150 °C. Hydrogen embrittlement requires the presence of both atomic ('diffusible') hydrogen and a mechanical stress to induce crack growth... higher-strength steels are more susceptible" ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `EE-032` — mosfet
- **DON'T:** NEVER leave a power MOSFET gate floating/unterminated (Rg = infinity) when drain-to-source voltage Vds can be applied or ramped.
- **WHEN (Context/Regime):** Power MOSFETs (e.g., N-channel IRF510) during off-state intervals such as startup, when the gate driver is inactive and Vds ramps over milliseconds.
- **WHY IT BREAKS:** Internal drain-gate capacitance Cgd and gate-source capacitance Cgs form a capacitive voltage divider; with no finite gate-to-source pulldown resistor Rg to bleed charge, rising Vds couples through Cgd onto the gate and elevates Vgs passively, risking unintended turn-on.
- **PROOF:** Answer models the FET with Cgd, Cgs, and pulldown Rg, noting "A voltage appears on the drain to source while Rg = infinity. This is a condition that should never occur in a real circuit" because the network forms "a simple capacitive divider with resistive pull down" that couples Vds onto Vgs. ([source](https://electronics.stackexchange.com/a/66555))

### `EE-033` — mosfet
- **DON'T:** NEVER allow a MOSFET's P-type body/substrate (including in 4-terminal MOSFETs) to sit at a higher voltage than its source or drain.
- **WHEN (Context/Regime):** Operating or biasing any MOSFET (discrete or 4-terminal) across varying source and drain potentials.
- **WHY IT BREAKS:** The P-doped body forms P-N junction diodes with both the source and drain; if body potential exceeds either terminal, that junction forward-biases and conducts unintended substrate current instead of maintaining channel isolation.
- **PROOF:** Answer diagrams the two P-N junctions in the substrate and states "one can see it's pretty important that the body is always at a lower voltage than the source or the drain. Otherwise, you forward-bias the diodes, and that's probably not what you wanted." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-034` — mosfet
- **DON'T:** NEVER short a MOSFET's body to its source through external package leads instead of directly on the silicon die (or leave the body unshorted under high drain current).
- **WHEN (Context/Regime):** High-current MOSFET switching or CMOS operation where non-zero Rds(on) generates substantial channel voltage drop.
- **WHY IT BREAKS:** A MOSFET contains a parasitic NPN BJT (and CMOS contains PNPN parasitic thyristors). High drain current across Rds(on) creates enough voltage drop to forward-bias the body-source junction, turning the device into a BJT or triggering CMOS latchup; external shorting leads introduce parasitic inductance and resistance that fail to firmly clamp the parasitic BJT's base-emitter junction.
- **PROOF:** Answer explains "If the drain current is high, then the voltage across the channel... can also be high, because R_DS(on) is non-zero. If it's high enough to forward-bias the body-source diode, you don't have a MOSFET anymore: you have a BJT" (and in CMOS, a "parasitic thyristor" causing "latchup"), adding that external shorting leads add "high parasitic inductance and resistance, making the 'holding off' of the parasitic BJT not so strong. Instead, you short them right at the die." ([source](https://electronics.stackexchange.com/a/72603))

### `EE-035` — mosfet
- **DON'T:** DO NOT drive high-gate-capacitance power MOSFETs at high switching frequencies without high-current gate drivers or assume gate switching remains low-loss.
- **WHEN (Context/Regime):** High-frequency switching of power MOSFETs (e.g., TO-220 packages) where gate capacitance is charged and dumped to GND every cycle.
- **WHY IT BREAKS:** Repeatedly charging and discharging large gate capacitances requires momentary currents up to hundreds of mA (often needing +/-500 mA gate drivers). Dumping gate charge to GND dissipates energy as heat every cycle, and resistive power dissipation scales as P = I^2 * R, so doubling switching/drive current quadruples heat generation and erodes steady-state efficiency gains.
- **PROOF:** Answer states "MOSFETs start losing their efficiency gains the faster you switch them" because "discharging that tiny little charge to GND... is just dumping it and converting it into heat", noting "high gate capacitances can involve rather large (up to hundreds of mA, for example, for a TO-220-sized part) momentary... currents" requiring "+/-500mA" gate drivers and power loss scaling as "P = I^2 * R". ([source](https://electronics.stackexchange.com/a/527268))

### `EE-036` — mosfet
- **DON'T:** DO NOT drive a DC brush motor with a PWM frequency at or below the motor's first-order cutoff frequency fc = 1 / (2*pi*tau).
- **WHEN (Context/Regime):** Speed control of a DC brush motor via fixed-voltage PWM (e.g., 24 V H-bridge) expecting linear speed response proportional to duty cycle.
- **WHY IT BREAKS:** A DC motor acts as a first-order low-pass filter with cutoff fc = 1/(2*pi*tau). When PWM frequency is not above fc, the motor does not attenuate the square-wave switching harmonics into their DC average, preventing smooth linear speed response to duty cycle.
- **PROOF:** Answer models the motor as a low-pass filter "omega(s)/V(s) = K / (tau*s + 1)" with "f_c = 1 / (2*pi*tau)" and states "as long as your frequency is beyond the cutoff, your motor will only see the DC part or the average of the PWM signal and you will have a speed in concordance with the PWM duty cycle." ([source](https://electronics.stackexchange.com/a/242301))

### `EE-037` — motor_controller_overcurrent_protection
- **DON'T:** Do not deploy a front windshield wiper motor controller whose power stage lacks margin or protection against excessive electrical current draw.
- **WHEN (Context/Regime):** During operation of high-load front windshield wiper drive electronics (such as on the 2024 Tesla Cybertruck) subject to excessive electrical current.
- **WHY IT BREAKS:** Excessive electrical current destroys or disables the wiper motor controller, causing total windshield wiper failure that degrades driver visibility in inclement weather and increases crash risk.
- **PROOF:** NHTSA Recall 24V456000 (Tesla recall SB-24-17-006) recalled 2024 Tesla Cybertruck vehicles after excessive electrical current was found to cause front windshield wiper motor controller failure, requiring wiper motor replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V456000))

### `EE-038` — pcb-design
- **DON'T:** DO NOT place decoupling capacitors far from a digital IC's power and ground pins or route them through long leads/traces.
- **WHEN (Context/Regime):** Bypassing digital ICs (such as LQFP100 MCUs) whose current draw changes abruptly over nanoseconds while fed by a main power supply whose regulation loop takes microseconds to tens of microseconds to respond.
- **WHY IT BREAKS:** Power supply feeds have inductance and cannot react within nanoseconds. At the high frequencies generated by nanosecond current steps, inductance in long leads between the decoupling capacitor and the IC pins impedes rapid current delivery from the local capacitive reservoir before the main power supply catches up, causing transient rail droop.
- **PROOF:** Answer states a single-board power supply catches up in "a few microseconds (us) or tens of us" whereas digital chips change current draw "in only a few nanoseconds (ns)", so "the decoupling cap has to be close to the digital chip power and ground leads to do its job, else the inductance in those leads gets in the way of it delivering the extra current quickly before the main power feed can catch up." ([source](https://electronics.stackexchange.com/a/15143))

### `EE-039` — pcb_emi_grounding
- **DON'T:** DO NOT allow high-frequency return currents from a microcontroller and its crystal load capacitors to flow across the main PCB ground plane; tie the micro's ground pins and crystal-cap grounds locally on the top layer and connect to the main ground plane at only a single point.
- **WHEN (Context/Regime):** During PCB layout of a clocked microcontroller and crystal oscillator circuit (e.g., 12 MHz) over a main ground plane.
- **WHY IT BREAKS:** High-frequency harmonic currents from the microcontroller and crystal capacitors flowing across the main ground plane drive the plane itself as a center-fed patch antenna, radiating EMI across the board.
- **PROOF:** StackExchange top answer (40 upvotes) on 12 MHz crystal layout warns that letting MCU/crystal-cap high-frequency return currents flow across the main ground plane creates a 'center-fed patch antenna', solved by a local top-layer ground net with a single tie point. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-040` — pcb_grounding_emc
- **DON'T:** DO NOT tie vulnerable single-ended signal circuits to multiple distinct ground points instead of referencing them to a single ground point or using differential signaling.
- **WHEN (Context/Regime):** Audio, video, and computer interconnects or multi-node circuits referencing a shared ground return path.
- **WHY IT BREAKS:** Current flowing between ground points (including current induced by electromagnetic induction in the closed loop) creates an I*R voltage drop, shifting the local ground reference potential and injecting hum, noise, and interference into single-ended signals.
- **PROOF:** A ground loop occurs when "enough current is flowing in the connection between the two ground points to produce a voltage drop and cause the two points to be at different potentials... ensuring that all vulnerable signal circuits are referenced to one point as ground." ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `EE-041` — pcb_power_integrity
- **DON'T:** DO NOT space apart the single-point power and ground feed entries into a high-frequency microcontroller island or omit a local ceramic bypass capacitor (e.g., 10 µF) straddling them on the microcontroller side.
- **WHEN (Context/Regime):** When routing power and ground into an isolated local ground/power net feeding a high-frequency microcontroller.
- **WHY IT BREAKS:** Separated feed points enlarge the high-frequency current loop and increase the patch-antenna drive level of escaping currents, whereas adjacent feed points shunted by an immediate local ceramic capacitor trap HF power-to-ground currents inside the local island.
- **PROOF:** Answer explicitly notes placing the two single feed points near each other with a ~10 µF ceramic capacitor immediately on the micro side provides a second-level HF shunt and reduces the patch-antenna drive level of escaping currents. ([source](https://electronics.stackexchange.com/a/39147))

### `EE-042` — power_distribution_grids
- **DON'T:** Do NOT calculate extreme-event outage resilience metrics for power distribution grids from raw linear forced-line-outage counts without taking the logarithm of the outage data.
- **WHEN (Context/Regime):** Quantifying electrical power distribution system resilience from utility forced-line-outage records across large extreme hazard events.
- **WHY IT BREAKS:** Un-transformed forced line outage counts from large extreme events lack statistical stability across event magnitudes; taking the logarithm of the outage data is required to preserve statistical accuracy in the resulting resilience index (LENORI).
- **PROOF:** In "Measuring outage resilience in a distribution system with the number of outages in large events" (arXiv:2603.16832v2), the LENORI resilience index explicitly ensures statistical accuracy when measuring distribution-grid strength from utility outage data by taking the logarithm of forced line outage counts in large extreme events. ([source](http://arxiv.org/abs/2603.16832v2))

### `EE-043` — power_electronics_gate_drive
- **DON'T:** DO NOT drive a high-side N-channel MOSFET or low-side P-channel MOSFET with ground-referenced control signals, or let |V_GS| exceed the gate-oxide breakdown limit (±V_gsm).
- **WHEN (Context/Regime):** When switching high-voltage DC rails (e.g., 400 V) using MOSFETs in high-side NMOS or low-side PMOS configurations.
- **WHY IT BREAKS:** MOSFET conduction and oxide survival depend strictly on gate voltage relative to the source (V_GS between V_th and ±V_gsm); in high-side NMOS or low-side PMOS topologies the source sits near the switched rail, so ground-referenced gate signals either fail to reach V_th or exceed ±V_gsm across the thin gate oxide and destroy the transistor.
- **PROOF:** Answer (26 upvotes) notes gate-oxide thickness fixes a symmetric ±V_gsm destruction limit relative to the source, forcing high-side NMOS (Circuit 1) and low-side PMOS (Circuit 4) gates to ride ~400 V above ground (or 400 V below the 400 V rail), making low-side NMOS and high-side PMOS far safer to drive. ([source](https://electronics.stackexchange.com/a/18894))

### `EE-044` — power_electronics_inductive_switching
- **DON'T:** NEVER switch off or abruptly reduce supply current to an inductive load without a parallel flyback (freewheeling) diode or equivalent voltage-clamping path across the inductor.
- **WHEN (Context/Regime):** Switch-controlled inductive loads, switching power supplies, and inverters during turn-off transitions.
- **WHY IT BREAKS:** Interrupting inductor current forces an extreme voltage transient across the inductive load as magnetic energy resists instantaneous current drop, overstressing switches and circuit nodes unless shunted by a flyback diode.
- **PROOF:** "A flyback diode (also called freewheeling diode) is any diode connected across an inductor used to eliminate flyback, which is the sudden voltage spike seen across an inductive load when its supply current is suddenly reduced or interrupted." ([source](https://en.wikipedia.org/wiki/Flyback_diode))

### `EE-045` — power_electronics_mosfet
- **DON'T:** DO NOT equate MOSFET 'saturation' (V_DS > V_GS - V_TH) with a fully closed switch, or expect raising V_GS to increase load current once R_DS drops far below the series load resistance.
- **WHEN (Context/Regime):** When switching a series-resistor-limited load (e.g., LED + R1) with an NMOS transistor and sweeping V_GS above V_TH.
- **WHY IT BREAKS:** In MOSFET saturation (V_DS > V_GS - V_TH), the channel acts as a constant current source rather than a low-resistance switch; once gate overdrive drives R_DS much smaller than series load R1, the voltage divider R1 / (R1 + R_DS) drops virtually the entire rail across R1 (pulling V_DS near 0 V), so R1 fixes the current and further V_GS increases produce zero additional current.
- **PROOF:** Answer (37 upvotes) clarifies that MOSFET saturation behaves like a V_DS-independent current source, and in an LED + series resistor R1 circuit, once V_GS ≈ 4 V makes R_DS << R1, R1 drops ~10 V of the 12 V supply and caps current regardless of higher V_GS. ([source](https://electronics.stackexchange.com/a/18904))

### `EE-046` — power_grid_operations
- **DON'T:** DO NOT delay requesting import/load reduction while parallel transmission corridors carry redistributed overload current inside a short stability window.
- **WHEN (Context/Regime):** Following an automatic N-1 trip of a heavily loaded cross-border or regional high-voltage AC tie-line (e.g., 400 kV).
- **WHY IT BREAKS:** Power diverted onto parallel interconnect paths can exceed their continuous rating with only a brief thermal/stability grace period (~15 minutes); spending minutes troubleshooting before shedding load leaves insufficient time to execute demand cuts, triggering cascading trips and total grid collapse.
- **PROOF:** In the 2003 Italy blackout, after the 400 kV Lukmanier line tripped, redistributed current overloaded parallel French lines that could hold stably for ~15 min; waiting 10 min before requesting GRTN load reduction (which took another 10 min) exceeded the window and blacked out 56 million people across Italy for 12 hours. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-047` — power_grid_protection
- **DON'T:** DO NOT attempt repeated re-energization of a tripped high-voltage AC tie-line once a large phase angle difference has developed across the open circuit.
- **WHEN (Context/Regime):** Immediately after a major AC transmission corridor trips off-line while power continues flowing through longer/higher-impedance parallel paths.
- **WHY IT BREAKS:** Diverted current across parallel corridors creates an angular phase separation across the open breaker; closing onto a large phase difference is physically impossible/blocked, so futile re-close attempts waste irrecoverable minutes before parallel lines cascade-trip.
- **PROOF:** Wikipedia 2003 Italy blackout documents that the Swiss operator repeatedly tried to re-energize the 400 kV Lukmanier line, 'which was impossible because a large phase difference had developed across the line,' burning 10 minutes of the 15-minute parallel-line overload grace period. ([source](https://en.wikipedia.org/wiki/2003_Italy_blackout))

### `EE-048` — power_grid_resilience
- **DON'T:** DO NOT skip cold-weather winterization on natural gas power plants and fuel-supply infrastructure in temperate regional power grids.
- **WHEN (Context/Regime):** In cost-optimized or deregulated regional grids located in mild climates (e.g., ERCOT in Texas) exposed to rare multi-day sub-freezing winter storms.
- **WHY IT BREAKS:** Deregulation cost-cutting on contingency preparation leaves gas plants and fuel infrastructure unprotected against freezing; simultaneous cold-weather heating demand spikes and >5x larger natural gas supply collapses rapidly exhaust spinning reserves and push the grid to black-start failure.
- **PROOF:** In the February 2021 Texas power crisis, un-winterized natural gas production dropped >5x more than wind turbines during Winter Storm Uri, leaving 4.5M+ homes/businesses without power, causing >=246 deaths and >=$26.5B in damages, and bringing ERCOT 4 minutes 37 seconds from complete grid collapse. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))

### `EE-049` — power_protection_design
- **DON'T:** DO NOT select fuses or circuit breakers solely from steady-state full-load current ratings for AC motors, transformers, or power converters with input capacitance.
- **WHEN (Context/Regime):** Switch-on energization of inductive machines, transformers, or capacitive-input power supplies.
- **WHY IT BREAKS:** Initial magnetizing or capacitor-charging surge currents exceed steady-state current by multiple times for several cycles, causing fast steady-state-sized protection to nuisance-trip on normal startup if inrush tolerance is ignored.
- **PROOF:** "Alternating-current electric motors and transformers may draw several times their normal full-load current when first energized, for a few cycles... Power converters also often have inrush currents much higher than their steady-state currents, due to the charging current of the input capacitance." ([source](https://en.wikipedia.org/wiki/Inrush_current))

### `EE-050` — power_safety_grounding
- **DON'T:** NEVER remove safety earth ground connections from equipment as a shortcut to eliminate a ground loop.
- **WHEN (Context/Regime):** Troubleshooting hum or ground-loop noise on mains-powered audio, video, or instrumentation hardware.
- **WHY IT BREAKS:** Cutting the earth conductor breaks the loop current path but simultaneously strips away the protective fault-current path, leaving exposed conductive parts unsafe under insulation or wiring faults.
- **PROOF:** "The removal of ground connections to equipment in an effort to eliminate ground loops will also eliminate the protection the safety ground connection is intended to provide." ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `EE-051` — power_sequencing_digital
- **DON'T:** DO NOT sequence multi-rail systems such that active data lines drive a digital IC whose power supply rails have not yet reached nominal voltage.
- **WHEN (Context/Regime):** Power-up transients in multi-voltage-domain boards and mixed-rail digital systems.
- **WHY IT BREAKS:** Signals arriving on I/O pins before the receiving IC's supply rail rises exceed the unpowered rail plus a diode drop, breaking down internal junctions and firing parasitic SCR latch-up across the device.
- **PROOF:** "This frequently happens in circuits which use multiple supply voltages that do not come up in the required sequence on power-up, leading to voltages on data lines exceeding the input rating of parts that have not yet reached a nominal supply voltage." ([source](https://en.wikipedia.org/wiki/Latch-up))

### `EE-052` — residential_ev_outlet_ampacity
- **DON'T:** Never assume a residential 220V/240V outlet that physically mates with an industrial 220V/240V EVSE plug can safely sustain 100% EV charger current draw.
- **WHEN (Context/Regime):** Plugging a portable 220V/240V EV charging system configured at the 100% charge setting into existing home power outlets.
- **WHY IT BREAKS:** Mechanical plug compatibility does not guarantee continuous-duty thermal/ampacity capacity of the home branch circuit or receptacle; sustained 100% EVSE load overheats incapable outlets and cords to ignition risk.
- **PROOF:** NHTSA Recall 23V841000 (Porsche recall APB6): Documents that when using the industrial 220V/240V plug at the 100% charge setting, some home power outlets are incapable of handling the required current, causing outlet or cable overheating. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V841000))

### `EE-053` — signal_integrity_emc
- **DON'T:** DO NOT route adjacent signal conductors where their electric, magnetic, or traveling fields overlap without isolation or spacing.
- **WHEN (Context/Regime):** In structured cabling, PCB trace pairs, audio harnesses, or dense integrated-circuit interconnects.
- **WHY IT BREAKS:** Overlapping electric and magnetic fields couple energy between neighboring conductors via parasitic mutual capacitance and mutual inductance, injecting unwanted signal artifacts into victim channels.
- **PROOF:** Wikipedia Crosstalk documents that overlapping electric, magnetic, or traveling fields between circuits create undesired capacitive and inductive coupling (e.g., magnetic fields inducing smaller signals in neighboring wires) across cabling, audio, IC, and wireless systems. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `EE-054` — signal_integrity_pcb
- **DON'T:** DO NOT share a non-zero-impedance signal return path across multiple electrical circuits or channels.
- **WHEN (Context/Regime):** In PCBs, structured cabling, audio electronics, or integrated circuits where multiple signal channels share a return conductor.
- **WHY IT BREAKS:** Return currents from one channel flowing through the shared return path's finite resistance and inductance generate a voltage drop across that impedance, directly superimposing interference onto every other channel referencing the same return.
- **PROOF:** Wikipedia Crosstalk states: 'In electrical circuits sharing a common signal return path, electrical impedance in the return path creates common impedance coupling between the signals, resulting in crosstalk.' ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `EE-055` — thermal_stability_power
- **DON'T:** DO NOT operate electrical circuits, exothermic chemical processes, or mass concrete pours in regimes where rising temperature increases current/power dissipation or exothermic reaction rate faster than heat dissipation.
- **WHEN (Context/Regime):** Semiconductors/electrical loads whose current rises with temperature, exothermic chemical systems, or large-volume curing concrete without active heat removal.
- **WHY IT BREAKS:** A positive electro-thermal or thermo-chemical feedback loop turns any temperature perturbation into higher power dissipation or faster exothermic heat release, driving self-accelerating temperature rise to destruction.
- **PROOF:** "Thermal runaway occurs in situations where an increase in temperature changes the conditions in a way that causes a further increase in temperature, often leading to a destructive result. It is a kind of uncontrolled positive feedback... associated with increased current flow and power dissipation [or] strongly exothermic reactions" ([source](https://en.wikipedia.org/wiki/Thermal_runaway))

### `EE-056` — thermomechanical_materials
- **DON'T:** DO NOT expose materials—especially brittle solids such as glass—to abrupt large temperature differentials across the structure.
- **WHEN (Context/Regime):** Rapid heating or cooling events where hot media meet cold solids (e.g., pouring boiling water into cold glass) creating steep spatial thermal gradients.
- **WHY IT BREAKS:** Differential thermal expansion between hot and cold regions of the same body creates internal mechanical strain; once this thermal strain exceeds the material's tensile strength, the part fractures.
- **PROOF:** "Thermal shock is a type of thermal stress caused by a sudden change in temperature... The load is caused by the different parts of the material expanding differently at their respective temperatures, resulting in internal strain. When the strain exceeds the tensile strength of the material, it causes mechanical failure of the material, resulting in fracture" ([source](https://en.wikipedia.org/wiki/Thermal_shock))

### `EE-057` — traction_battery_module_integrity
- **DON'T:** Never leave high-voltage traction battery modules uninspected or unreplaced in service once module-level internal short-circuit susceptibility is identified.
- **WHEN (Context/Regime):** Operating or servicing 2021-2023 Porsche Taycan vehicles equipped with suspect high-voltage battery modules.
- **WHY IT BREAKS:** An internal short circuit inside a battery module bypasses pack-level external isolation and rapidly discharges cell energy at the fault site, creating an acute fire hazard that requires module-level inspection and replacement.
- **PROOF:** NHTSA Recall 23V840000 (Porsche recall APB5): 2021-2023 Porsche Taycan models (4S, GTS, Turbo, Turbo S, Cross Turismo, Sport Turismo) may experience a short circuit within HV battery modules, requiring dealer inspection and module replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V840000))

## Tier A — Repeated Empirical Failure Modes & Postmortems (3)

### `EE-058` — pcb-design
- **DON'T:** DO NOT rely on a single adjacent pin-to-pin measurement when identifying an unknown fine-pitch SMD IC package.
- **WHEN (Context/Regime):** Reverse-engineering or replacing an unidentified SMT component on a PCB where standard IPC-7351 pitches differ by fractions of a millimeter (e.g., 1.0 mm vs. 1.25 mm) using manual calipers or a ruler.
- **WHY IT BREAKS:** Measurement uncertainty across a single pin gap easily spans the 0.25 mm difference between close standard pitches, causing package and footprint misidentification; measuring across multiple pins and dividing by the pin count reduces per-pitch measurement error proportionally.
- **PROOF:** Answer warns "it can be difficult to tell (for example) the difference between a 1mm pitch to a 1.25mm pitch. Make sure the measurement is precise, or measure across multiple pins and divide by the number of pins to get the pin pitch." ([source](https://electronics.stackexchange.com/a/334129))

### `EE-059` — pcb_esd_dfm
- **DON'T:** DO NOT hardwire a peripheral's USB shield directly in solid copper without a 0 Ω resistor footprint (or configurable link) assuming the host obeys single-end shield grounding.
- **WHEN (Context/Regime):** During PCB layout of any shielded-connector device (USB, Ethernet) facing 4 kV+ ESD compliance testing or unknown upstream hosts.
- **WHY IT BREAKS:** Upstream hosts frequently violate the convention that only the host grounds the shield; committing solid copper prevents post-layout swapping between direct ground, RC termination, or isolation if ESD contact-discharge tests fail or ground-loop currents emerge.
- **PROOF:** Answer cites real-world ESD test failures on a stainless-steel-housed device that only passed 4 kV contact discharge after adding an RC link and metal contact tab, and advises always placing a 0 Ω resistor on shield-to-ground because host compliance cannot be assumed. ([source](https://electronics.stackexchange.com/a/389988))

### `EE-060` — power_grid_architecture
- **DON'T:** DO NOT keep a large regional electric grid electrically isolated with minimal external transmission ties to evade federal regulatory oversight.
- **WHEN (Context/Regime):** When designing or governing a regional power interconnection vulnerable to correlated region-wide extreme weather events.
- **WHY IT BREAKS:** Minimal inter-regional tie capacity physically bottlenecks emergency power imports when domestic generation fails across the whole region simultaneously, eliminating external reserve sharing and forcing catastrophic blackouts.
- **PROOF:** Wikipedia 2021 Texas power crisis notes Texas kept its grid separate from the two major U.S. national grids to avoid federal oversight; during Winter Storm Uri, the limited external ties prevented importing enough out-of-state electricity to avert widespread load shedding and near-total collapse. ([source](https://en.wikipedia.org/wiki/2021_Texas_power_crisis))
