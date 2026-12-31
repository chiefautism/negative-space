# Semiconductors, VLSI, ASIC Tape-Out & Yield — Negative-Space Constraints (`44` verified)

> CDC metastability, hold-time violations, antenna effect, electromigration & mask respins  
> **Compressed constraints:** `44` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (33)

### `VLSI-001` — clock_domain_crossing
- **DON'T:** NEVER connect a single-bit or multi-bit signal directly from one clock domain to another without synchronizing it to the destination clock domain.
- **WHEN (Context/Regime):** Digital multi-clock ASIC/SoC subsystems transferring single-bit control or multi-bit signal groups between different or asynchronous clock domains.
- **WHY IT BREAKS:** Direct unsynchronized crossings cause setup/hold conflicts in destination registers, generating metastability or combinational glitches that corrupt captured values.
- **PROOF:** Clock domain crossing (CDC) glitches and metastability causing corrupted state/data reception in the destination clock domain. ([source](https://en.wikipedia.org/wiki/Clock_domain_crossing))

### `VLSI-002` — clock_domain_crossing
- **DON'T:** NEVER feed asynchronous external inputs or cross-clock signals directly into synchronous combinational logic without a synchronizer (or self-timed arbiter).
- **WHEN (Context/Regime):** Synchronous systems sampling asynchronous inputs or systems spanning multiple independent clock domains.
- **WHY IT BREAKS:** Metastability is inherent across independent clock boundaries; without a synchronizer to bound synchronization-failure probability (or an arbiter that stalls until resolution), intermediate logic levels propagate failures.
- **PROOF:** Unbounded metastable state resolution causing system failures and logic glitches across asynchronous boundaries. ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `VLSI-003` — device_reliability_aging
- **DON'T:** NEVER operate MOS transistors in channel electric-field regimes that accelerate electrons or holes past the gate-dielectric interface potential barrier without hot-carrier aging margining.
- **WHEN (Context/Regime):** Solid-state MOS transistors where channel electric fields raise electron or hole kinetic energy enough to break interface states at the gate dielectric.
- **WHY IT BREAKS:** Energetic carriers surmount the interface barrier, break interface states, and become trapped in the gate dielectric, permanently altering transistor switching characteristics.
- **PROOF:** Hot-carrier injection (HCI) permanently shifting MOSFET switching characteristics via trapped dielectric charge. ([source](https://en.wikipedia.org/wiki/Hot-carrier_injection))

### `VLSI-004` — device_reliability_aging
- **DON'T:** NEVER clock-gate pMOS-heavy low-power logic to a complete static stop for extended intervals without NBTI wake-up guardbands (switch to a low-frequency clock instead).
- **WHEN (Context/Regime):** Portable or low-power CMOS designs using full clock gating under sustained negative gate-to-source bias on pMOS transistors.
- **WHY IT BREAKS:** Halting switching prevents the millisecond-to-hour dissipation of positive charges trapped at the oxide-semiconductor boundary, rapidly increasing Vth and reducing drain current/transconductance so the block fails when the clock resumes.
- **PROOF:** Clock-gating-accelerated Negative-Bias Temperature Instability (NBTI) causing circuit failure upon clock re-enable. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-005` — dram_physical_security
- **DON'T:** NEVER rely on physical row isolation in high-density DRAM when software can rapidly activate the same rows without hardware Rowhammer mitigation.
- **WHEN (Context/Regime):** High-cell-density modern DRAM modules subjected to specially crafted memory access patterns that rapidly and repeatedly activate identical memory rows.
- **WHY IT BREAKS:** Close physical proximity in high-density DRAM causes electrical interaction and charge leakage from repeatedly activated rows into adjacent unaddressed rows, flipping stored bits and breaking memory isolation.
- **PROOF:** Rowhammer charge-leakage bit flips in unaddressed neighboring DRAM rows enabling privilege-escalation exploits. ([source](https://en.wikipedia.org/wiki/Row_hammer))

### `VLSI-006` — esd_protection
- **DON'T:** DO NOT handle unshielded solid-state electronics or ICs outside an Electrostatic Protective Area (EPA) or assume ESD did not occur merely because no visible spark or audible snap was observed.
- **WHEN (Context/Regime):** Assembly, handling, or transport of integrated circuits and solid-state components near charged objects or dielectrics.
- **WHY IT BREAKS:** Visible electric sparks in air require field strengths above approximately 4 million V/m, whereas sub-visible, inaudible ESD events still expose ICs to high voltages that permanently damage solid-state devices.
- **PROOF:** Sub-visible Electrostatic Discharge (ESD) permanent solid-state IC damage below the ~4 million V/m visible air-spark threshold. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `VLSI-007` — esd_protection
- **DON'T:** NEVER permit highly charging materials, ungrounded human workers, or uncontrolled humidity inside IC handling areas, and DO NOT qualify IC ESD tolerance using only a single discharge model.
- **WHEN (Context/Regime):** Semiconductor manufacturing EPAs and device-level ESD simulator qualification testing.
- **WHY IT BREAKS:** Triboelectric charging materials, ungrounded operators, and uncontrolled humidity allow static accumulation and corona, brush, or spark breakdown; both Human Body Model (HBM) and Charged Device Model (CDM) ESD simulators are required to cover distinct human-contact and charged-package discharge mechanisms.
- **PROOF:** Human Body Model (HBM) and Charged Device Model (CDM) ESD failures and Electrostatic Protective Area (EPA) breaches. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `VLSI-008` — gpu_fault_modeling
- **DON'T:** Do NOT model GPU Silent Data Corruption or validate hardware resilience using single-bit-flip fault injection alone.
- **WHEN (Context/Regime):** Building software fault injectors or evaluating architectural SDC resilience of production-class GPUs.
- **WHY IT BREAKS:** More than 60% of GPU bit-flip SDC events are multi-bit flips; restricting fault models to single-bit flips systematically under-represents real error patterns and yields inaccurate resilience estimates.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") showed across >3M simulator hours of gate-level stuck-at fault injection on a production data-center GPU that single-bit flips constitute less than 40% of bit-flip SDC events. ([source](http://arxiv.org/abs/2605.04213v1))

### `VLSI-009` — hardware_fuzzing_architecture
- **DON'T:** Do NOT adopt hardware fuzzing on RTL/IC designs without resolving hardware-to-software model conversion efficiency, golden reference model (GRM) fidelity, and hardware-appropriate coverage metrics.
- **WHEN (Context/Regime):** When deploying software-inspired hardware fuzzing across processors, SoCs, and third-party IPs during the IC design cycle.
- **WHY IT BREAKS:** Inefficient conversion of hardware modules into software models bottlenecks execution throughput, while inadequate GRMs or misaligned coverage metrics impair bug-detection reliability across complex hardware designs.
- **PROOF:** "The Emergence of Hardware Fuzzing: A Critical Review of its Significance" (SoK) identifies inefficient conversion of hardware modules into software models, golden reference model (GRM) dependencies, coverage metric choices, and toolchain limits as primary obstacles undermining hardware fuzzing effectiveness and reliability. ([source](http://arxiv.org/abs/2403.12812v1))

### `VLSI-010` — hybrid_hardware_verification
- **DON'T:** Do NOT combine formal verification tools with a hardware fuzzer without explicit scheduling and target-selection heuristics.
- **WHEN (Context/Regime):** When building formal-assisted processor fuzzing pipelines.
- **WHY IT BREAKS:** Without scheduling and heuristic point selection, formal verification and fuzzing either under-utilize or over-utilize solver capacity on low-value states instead of unlocking the specific hard-to-reach design regions blocking fuzzer progress.
- **PROOF:** HyPFuzz ("HyPFuzz: Formal-Assisted Processor Fuzzing") required both a scheduling strategy to prevent under- or over-utilization of formal tools and fuzzers and heuristic target-point selection to reach 11.68x faster coverage and uncover two new CVEs across five open-source processors. ([source](http://arxiv.org/abs/2304.02485v3))

### `VLSI-011` — ic_design_verification
- **DON'T:** Do NOT rely exclusively on human-intervention-heavy dynamic and formal Design Verification (DV) late in the IC cycle for complex SoCs and third-party IPs.
- **WHEN (Context/Regime):** When verifying complex processors, SoCs, and integrated third-party IPs during the IC design cycle.
- **WHY IT BREAKS:** Traditional DV strategies fail to scale smoothly to intricate multi-IP designs and demand substantial manual effort, creating prolonged verification schedules and exposing silicon projects to costly re-engineering if bugs are found late.
- **PROOF:** "The Emergence of Hardware Fuzzing: A Critical Review of its Significance" documents that scalability limits and heavy human intervention in traditional dynamic and formal DV prolong verification durations for intricate processors, SoCs, and third-party IPs, risking high re-engineering costs without early automated bug detection. ([source](http://arxiv.org/abs/2403.12812v1))

### `VLSI-012` — latchup_and_esd
- **DON'T:** NEVER allow data-driving supply rails to power up ahead of a receiving multi-supply IC's nominal supply voltage.
- **WHEN (Context/Regime):** Multi-supply digital ICs during power-up when active data lines exceed the input voltage rating of blocks whose local rail has not reached nominal voltage.
- **WHY IT BREAKS:** Over-driven input lines trigger internal junction breakdown and fire the parasitic PNPN thyristor (SCR) formed by totem-pole PMOS/NMOS drivers, locking PNP and NPN transistors in saturation between rails.
- **PROOF:** Multi-supply power-up sequencing latch-up causing rail-to-rail shorting and destructive overcurrent. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-013` — latchup_and_esd
- **DON'T:** NEVER let positive or negative voltage spikes on a digital IC I/O pin exceed the local supply rails by more than one diode drop.
- **WHEN (Context/Regime):** Digital MOSFET ICs subjected to input/output pin transients or electrostatic discharge (ESD) events exceeding VDD + Vdiode or dropping below VSS - Vdiode.
- **WHY IT BREAKS:** Exceeding the rail by a diode drop forward-biases and latches the parasitic PNPN SCR structure in the totem-pole PMOS/NMOS output stage, sustaining destructive overcurrent between supply rails.
- **PROOF:** Pin-overshoot or ESD-triggered parasitic SCR latch-up creating a low-impedance short circuit between power rails. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-014` — latchup_and_esd
- **DON'T:** NEVER allow power-supply voltage transients to exceed an IC's absolute maximum supply rating.
- **WHEN (Context/Regime):** MOSFET integrated circuits experiencing transient power-supply spikes above absolute maximum VDD ratings.
- **WHY IT BREAKS:** Supply overvoltage breaks down an internal junction and triggers the parasitic PNPN SCR structure into self-sustaining low-impedance conduction across power rails.
- **PROOF:** Overvoltage-induced junction breakdown triggering destructive CMOS latch-up. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-015` — microarchitecture_security
- **DON'T:** NEVER allow speculative execution following a branch misprediction to perform memory accesses dependent on private data, even behind an architectural bounds check.
- **WHEN (Context/Regime):** Modern microprocessors using branch prediction and speculative execution running security-sensitive code.
- **WHY IT BREAKS:** Although mispredicted speculative execution is architecturally discarded, data-dependent speculative memory reads leave persistent state changes in the CPU data cache, creating a timing side-channel through which attackers extract private data.
- **PROOF:** Spectre Variant 1 (CVE-2017-5753, Bounds Check Bypass) speculative data-cache timing side-channel. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-016` — microarchitecture_security
- **DON'T:** DO NOT run untrusted JavaScript in a JIT engine sharing process memory with cross-origin website data or browser secrets without Spectre mitigations.
- **WHEN (Context/Regime):** Web browser JavaScript JIT engines executing on speculative-execution microprocessors.
- **WHY IT BREAKS:** JIT-compiled JavaScript can trigger branch misprediction and speculative execution to read memory belonging to another website or the browser itself and leak those secrets through observable data-cache timing side-channels.
- **PROOF:** JavaScript JIT Spectre side-channel reading cross-origin website and browser memory. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-017` — on_chip_sca_fault_countermeasures
- **DON'T:** Do NOT implement fault-injection detection and power side-channel masking as separate, single-vector hardware countermeasures when securing FPGA/ASIC cryptographic circuits.
- **WHEN (Context/Regime):** Adding circuit-level physical security primitives to constrained FPGA or ASIC designs (such as Xilinx Spartan-6 targets) facing both power SCA and fault/Trojan threats.
- **WHY IT BREAKS:** Developing disjoint per-vector countermeasures incurs separate design and hardware costs without unified spatial-temporal visibility, whereas an integrated PRO grid simultaneously monitors on-chip power-network frequency anomalies across space/time and randomizes power draw to mask cipher execution at low cost.
- **PROOF:** In 'Programmable RO (PRO): A Multipurpose Countermeasure against Side-channel and Fault Injection Attack' (arXiv:2106.13784v1), a Xilinx Spartan-6 FPGA prototype demonstrates that a single on-chip grid of Programmable Ring Oscillators (PROs) detects EM fault injection, power glitches, and hardware Trojans in time and location via RO frequency monitoring while also injecting random frequency-switching power noise that significantly reduces cipher side-channel leakage. ([source](http://arxiv.org/abs/2106.13784v1))

### `VLSI-018` — photolithography_opc
- **DON'T:** NEVER tape out sub-wavelength IC layouts to photomasks without Optical Proximity Correction (OPC) for pattern-density linewidth bias and line-end shortening.
- **WHEN (Context/Regime):** Photolithographic wafer patterning across differing feature densities (array center vs. edge, nested vs. isolated lines) and critical line ends such as gate-over-field-oxide overlaps.
- **WHY IT BREAKS:** Optical diffraction and process effects narrow or widen lines by density and shorten line ends relative to drawn layout, distorting device electrical behavior unless edges are shifted or augmented with scattering bars and hammerhead/dog-ear serifs.
- **PROOF:** Diffraction- and process-induced linewidth variation and line-end shortening (e.g., degraded gate overlap on field oxide) altering fabricated electrical properties. ([source](https://en.wikipedia.org/wiki/Optical_proximity_correction))

### `VLSI-019` — power_thermal_architecture
- **DON'T:** DO NOT architect advanced-node ICs (e.g., 8 nm class) assuming all on-die transistors can be powered on simultaneously at nominal operating voltage within the Thermal Design Power (TDP) constraint.
- **WHEN (Context/Regime):** Post-Dennard-scaling integrated circuits, projected at 8 nm nodes, even under server workloads with abundant client request-level parallelism.
- **WHY IT BREAKS:** Because Dennard scaling broke down, efficiency gains in smaller transistors do not scale proportionally with transistor count per unit area; powering all transistors at nominal voltage spikes power density beyond cooling limits, forcing 50–80% of circuitry to remain dark silicon to stay within safe operating temperatures.
- **PROOF:** Dark Silicon power-density wall (50–80% unpowered circuitry projected at 8 nm technology nodes). ([source](https://en.wikipedia.org/wiki/Dark_silicon))

### `VLSI-020` — power_thermal_architecture
- **DON'T:** DO NOT size power delivery systems or peak power budgets of a CPU, GPU, or SoC to its Thermal Design Power (TDP) rating.
- **WHEN (Context/Regime):** CPUs, GPUs, and SoCs operating above non-turbo base frequency during peak power bursts.
- **WHY IT BREAKS:** TDP only represents maximum heat a component generates and its cooling system dissipates during normal operation at a non-turbo base frequency; microprocessor peak power typically reaches 1.5x TDP, and GPUs exhibit an even larger peak-to-TDP discrepancy.
- **PROOF:** Microprocessor 1.5x peak-to-TDP power ratio and larger GPU peak-vs-TDP power excursion. ([source](https://en.wikipedia.org/wiki/Thermal_design_power))

### `VLSI-021` — processor_security_verification
- **DON'T:** Do NOT rely on standalone hardware fuzzing (or standalone formal verification) to find vulnerabilities in deep, hard-to-reach processor control- and data-flow logic.
- **WHEN (Context/Regime):** When verifying security-critical control-flow and data-flow logic inside modern processors.
- **WHY IT BREAKS:** Standalone hardware fuzzers fail to penetrate hard-to-reach processor design spaces, while standalone formal verification misses complex multi-step reachable states, leaving security-critical logic unverified until formal tools guide fuzzing into deep states.
- **PROOF:** In "HyPFuzz: Formal-Assisted Processor Fuzzing", evaluating five widely-used open-source processors showed HyPFuzz achieved 11.68x faster coverage than the latest processor fuzzer and uncovered three new vulnerabilities (yielding two new CVEs) missed by prior extensive fuzzing and formal verification. ([source](http://arxiv.org/abs/2304.02485v3))

### `VLSI-022` — radiation_effects
- **DON'T:** DO NOT classify all single-event effects (SEEs) from ionizing particle strikes on live microelectronic devices as transient, non-destructive soft errors (SEUs) recoverable via state reset.
- **WHEN (Context/Regime):** Live microprocessors, semiconductor memories, or power transistors struck by ionizing particles (ions, electrons, or photons).
- **WHY IT BREAKS:** While a Single-Event Upset (SEU) only alters a logic or memory bit via free ionization charge without permanent damage, ionizing strikes within the same SEE class can trigger SEL, SEGR, or SEB, inflicting permanent physical damage on transistors and circuits.
- **PROOF:** Single-Event Latch-up (SEL), Single-Event Gate Rupture (SEGR), and Single-Event Burnout (SEB) permanent device destruction vs. non-destructive Single-Event Upset (SEU). ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `VLSI-023` — radiation_effects
- **DON'T:** NEVER assume a single ionizing particle lacks sufficient energy to corrupt logic or memory state in live semiconductor devices.
- **WHEN (Context/Regime):** Live microelectronic logic elements, memory bits, microprocessors, or power transistors exposed to individual ions, electrons, or photons.
- **WHY IT BREAKS:** One single ionizing particle striking in or close to a sensitive node creates enough free ionization charge to invert the node state, producing an immediate SEU soft error in device output or operation.
- **PROOF:** Single-Event Upset (SEU) / Single-Event Error (SEE) bit-flip induced by one ionizing particle. ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `VLSI-024` — radiation_hardening
- **DON'T:** NEVER deploy standard unhardened CMOS ICs in space or very high-altitude environments without radiation-hardening latch-up elimination.
- **WHEN (Context/Regime):** Spacecraft or very high-altitude electronics exposed to ionizing radiation (heavy ions or protons from cosmic rays or solar flares).
- **WHY IT BREAKS:** Ionizing particle strikes generate a single-event upset that triggers the parasitic PNPN SCR structure into a self-sustaining low-impedance short between supply rails until power is removed.
- **PROOF:** Single-event latch-up (SEL) induced by cosmic-ray or solar-flare heavy ions and protons. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-025` — reliability_electromigration
- **DON'T:** NEVER route high-density direct current (DC) through minimum-width scaled IC metal interconnects without electromigration current-density sizing.
- **WHEN (Context/Regime):** Microelectronic ICs carrying high DC current densities as interconnect feature geometries shrink.
- **WHY IT BREAKS:** Momentum transfer from conducting electrons gradually displaces diffusing metal atoms/ions along the conductor, transporting material and worsening wear-out as cross-sections decrease.
- **PROOF:** Electromigration-induced ion transport degrading scaled IC metal conductors under high DC current density. ([source](https://en.wikipedia.org/wiki/Electromigration))

### `VLSI-026` — signal_integrity
- **DON'T:** DO NOT share a non-zero-impedance common signal return path across multiple active IC, cabling, or transmission channels.
- **WHEN (Context/Regime):** Integrated circuits, structured cabling, audio electronics, or communication circuits sharing a common signal return path.
- **WHY IT BREAKS:** Electrical impedance in the shared return path converts return current from one signal into voltage variations along the return path, creating common impedance coupling that injects undesired noise into every other signal sharing that return.
- **PROOF:** Common-impedance coupling crosstalk (XT) across shared signal return paths. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `VLSI-027` — signal_integrity
- **DON'T:** NEVER route adjacent IC interconnects or transmission channels so close that their electric, magnetic, or traveling fields overlap without isolation.
- **WHEN (Context/Regime):** Integrated circuit interconnects, structured cabling, or communication channels carrying active signals.
- **WHY IT BREAKS:** Overlapping electric, magnetic, or traveling fields produce undesired capacitive, inductive, or conductive coupling—for example, magnetic fields inducing spurious signals in neighboring wires—corrupting adjacent channels via crosstalk.
- **PROOF:** Capacitive, inductive, and electromagnetic interference crosstalk (XT) between neighboring conductors. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `VLSI-028` — static_timing_analysis
- **DON'T:** NEVER set maximum synchronous clock frequency assuming zero clock arrival skew (Tskew i,j = TCj - TCi) between sequentially adjacent registers.
- **WHEN (Context/Regime):** High-speed synchronous digital ICs where gate delay, advanced-node wire propagation delay, path length, temperature, and physical composition vary across sequentially adjacent edge-triggered registers Ri and Rj.
- **WHY IT BREAKS:** Differential clock arrival times (TCj vs. TCi) shrink the effective combinational propagation window, preventing register inputs from settling before the next capturing clock edge.
- **PROOF:** Clock skew timing failure causing edge-triggered registers to latch stale or unsettled combinational logic values. ([source](https://en.wikipedia.org/wiki/Clock_skew))

### `VLSI-029` — static_timing_analysis
- **DON'T:** NEVER violate flip-flop setup or hold time requirements in a synchronous digital circuit.
- **WHEN (Context/Regime):** Fully synchronous edge-triggered digital circuits where input transitions overlap flip-flop setup or hold windows around the clock edge.
- **WHY IT BREAKS:** Sampling a changing input traps the storage element in an unstable equilibrium at a forbidden intermediate voltage/current level for an unbounded duration, causing downstream gates to behave unpredictably and glitch.
- **PROOF:** Flip-flop metastability (Buridan's ass paradox) producing forbidden intermediate voltage levels and downstream logic glitches. ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `VLSI-030` — tensor_core_reliability
- **DON'T:** Do NOT assume INT32 tensor-core accumulators used in quantized integer GPU GEMMs are protected by hardware parity or ECC.
- **WHEN (Context/Regime):** Running quantized integer matrix multiplications (e.g., INT8 LLM inference) on GPU tensor cores.
- **WHY IT BREAKS:** Because tensor-core INT32 accumulators lack both parity and ECC hardware, single or multi-bit transient faults produce silent numerical corruption without raising any hardware or CUDA error.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") explicitly documents that INT32 accumulators inside GPU tensor cores have neither parity nor ECC, causing transient datapath faults to return valid-format wrong integers with no interrupt. ([source](http://arxiv.org/abs/2609.19743v1))

### `VLSI-031` — transistor_reliability
- **DON'T:** DO NOT operate MOSFETs continuously close to or beyond their specified operating voltages merely because they survive initial operation without immediate oxide breakdown.
- **WHEN (Context/Regime):** Long-time MOSFET operation under relatively low electric fields when biased close to or beyond specified operating voltages.
- **WHY IT BREAKS:** Unlike immediate strong-field breakdown, prolonged bias drives electron tunneling current through the gate oxide, progressively forming a conducting path through the gate oxide to the substrate until dielectric breakdown permanently destroys the MOSFET.
- **PROOF:** Time-Dependent Gate Oxide Breakdown / Time-Dependent Dielectric Breakdown (TDDB) transistor aging failure. ([source](https://en.wikipedia.org/wiki/Time-dependent_gate_oxide_breakdown))

### `VLSI-032` — wafer_fabrication
- **DON'T:** NEVER transport in-process wafers with copper interconnect wiring in ambient cleanroom air outside nitrogen-purged sealed FOUPs.
- **WHEN (Context/Regime):** Inter-tool automated wafer transport in modern semiconductor fabs using copper wiring.
- **WHY IT BREAKS:** Oxygen in ambient air oxidizes exposed copper wiring on wafers, while surrounding cleanroom air is dirtier than the sealed FOUP mini-environment; nitrogen-purged FOUPs prevent copper oxidation and protect working-die wafer yield.
- **PROOF:** Copper interconnect oxidation and wafer yield loss outside nitrogen-purged Front Opening Unified Pods (FOUPs). ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))

### `VLSI-033` — wafer_manufacturing_antenna
- **DON'T:** NEVER route metal connected to a MOS gate electrode during wafer plasma processing without an attached source/drain diffusion diode (or fab antenna-rule mitigation such as jumpering/diodes).
- **WHEN (Context/Regime):** MOS IC fabrication during plasma processing before upper interconnect layers link the net to a source/drain driver implant, across few-molecules-thick SiO2 or high-κ gate dielectrics.
- **WHY IT BREAKS:** Floating conductors collect plasma charge and elevate gate voltage above normal operating voltage; without a source/drain implant diode to clamp voltage via lower-voltage non-destructive forward or reverse breakdown, the gate dielectric breaks down.
- **PROOF:** Plasma-induced gate oxide damage (antenna violation) causing destructive breakdown of the thin gate dielectric and yield/reliability failure. ([source](https://en.wikipedia.org/wiki/Antenna_effect))

## Tier A — Repeated Empirical Failure Modes & Postmortems (6)

### `VLSI-034` — design_for_test
- **DON'T:** DO NOT tape out ASICs without enforcing Design for Testing (DFT) rules and testability features prior to Automatic Test Pattern Generation (ATPG).
- **WHEN (Context/Regime):** IC hardware manufacturing flows using ATE test programs or in-system self-tests to screen and diagnose defective silicon.
- **WHY IT BREAKS:** Manufacturing validation compares device-under-test (DUT) vector responses against known-good circuit patterns and logs diagnostics to localize defects; omitting DFT rules cripples ATPG pattern generation and prevents diagnosing the physical source of manufacturing failures.
- **PROOF:** ATPG failure to isolate manufacturing defects during ATE and in-system DUT vector-comparison testing without DFT compliance. ([source](https://en.wikipedia.org/wiki/Design_for_testing))

### `VLSI-035` — device_reliability_aging
- **DON'T:** NEVER reduce supply operating voltage in portable CMOS designs without proportionally expanding relative NBTI threshold-drift margins.
- **WHEN (Context/Regime):** Low-voltage portable CMOS circuits operating under negative gate-to-source bias over power-law aging timescales.
- **WHY IT BREAKS:** Trapped positive interface charges partially cancel negative gate voltage and elevate Vth; at lower supply voltages, that same delta-Vth becomes a much larger fraction of the logic swing and disrupts circuit operation.
- **PROOF:** Low-voltage NBTI operational disruption where threshold shift consumes an excessive fraction of VDD. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-036` — device_reliability_aging
- **DON'T:** NEVER assume adjacent minimum-area MOSFETs will maintain matched electrical parameters over lifetime in scaled technologies.
- **WHEN (Context/Regime):** Deeply scaled MOSFET circuits relying on close matching of adjacent small-gate-area transistors.
- **WHY IT BREAKS:** Shrinking gate area reduces spatial averaging of trapped positive oxide-semiconductor charges, causing different adjacent transistors to accumulate divergent NBTI threshold shifts.
- **PROOF:** Small-area stochastic NBTI divergence defeating transistor-matching variability tolerance schemes. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-037` — device_reliability_aging
- **DON'T:** NEVER treat bias-temperature threshold instability as exclusively a pMOS degradation mode in accumulation-biased nMOS or high-κ metal-gate stacks.
- **WHEN (Context/Regime):** nMOS transistors biased in accumulation (negative gate bias) or positively biased in high-κ metal-gate CMOS processes.
- **WHY IT BREAKS:** Negative gate bias traps boundary charges in accumulation-mode nMOS via the same NBTI mechanism, while positive gate bias induces significant PBTI threshold drift in high-κ metal-gate nMOS devices.
- **PROOF:** Accumulation-mode nMOS NBTI and high-κ metal-gate nMOS Positive-Bias Temperature Instability (PBTI) threshold degradation. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-038` — static_timing_analysis
- **DON'T:** DO NOT embed full rigorous circuit simulation inside the inner loop of logic synthesis, placement and routing, or late in-place timing optimization passes.
- **WHEN (Context/Regime):** High-performance synchronous digital IC design flows performing repeated timing evaluations across synthesis, layout, and late optimization.
- **WHY IT BREAKS:** Full rigorous circuit simulation is computationally too slow to be practical across the iterative inner loop of timing optimizers; fast Static Timing Analysis (STA) using simplified timing models is required to achieve timing closure.
- **PROOF:** Static Timing Analysis (STA) PERT-based simplified delay calculation replacing full circuit simulation in EDA inner loops. ([source](https://en.wikipedia.org/wiki/Static_timing_analysis))

### `VLSI-039` — wafer_fabrication
- **DON'T:** DO NOT rely on ambient cleanroom air cleanliness alone for advanced-node wafer processing instead of sealed equipment and FOUP mini-environments.
- **WHEN (Context/Regime):** Multi-step photolithographic and physico-chemical semiconductor fabrication at advanced nodes (14/10/7 nm).
- **WHY IT BREAKS:** Surrounding fab cleanroom air contains higher contamination levels than tolerable at the wafer surface; the interior of processing tools and sealed FOUPs must maintain an isolated mini-environment cleaner than the cleanroom air to preserve working-die yield.
- **PROOF:** Wafer yield degradation when processing equipment and transport pods fail to maintain cleaner-than-cleanroom mini-environments. ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (5)

### `VLSI-040` — device_reliability_aging
- **DON'T:** NEVER rule out hot-carrier injection (HCI) reliability degradation solely because bulk device temperature is nominal.
- **WHEN (Context/Regime):** Evaluating solid-state MOS transistor reliability under high local fields at nominal ambient or junction temperatures.
- **WHY IT BREAKS:** "Hot" in HCI denotes the effective temperature modeling high-kinetic-energy carrier density rather than bulk device thermal temperature, so interface-state breakage and dielectric trapping proceed even when overall device temperature is unremarkable.
- **PROOF:** Diagnostic blind spot in HCI qualification caused by conflating carrier-density effective temperature with overall device temperature. ([source](https://en.wikipedia.org/wiki/Hot-carrier_injection))

### `VLSI-041` — latchup_and_esd
- **DON'T:** NEVER attempt to clear an active CMOS latch-up via logic reset or signal toggling without cycling rail power.
- **WHEN (Context/Regime):** Debugging or recovering an IC whose parasitic PNPN structure has latched into low-impedance conduction.
- **WHY IT BREAKS:** Once triggered, the stacked parasitic PNP and NPN transistors keep each other in saturation as long as the SCR remains forward-biased and current flows; only a power cycle breaks conduction.
- **PROOF:** Persistent SCR saturation maintaining rail-to-rail latch-up short circuit until full power-down. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-042` — microarchitecture_security
- **DON'T:** DO NOT assume silicon or firmware mitigations for Spectre-V2 and Meltdown protect against Spectre-V1 (bounds check bypass) vulnerabilities.
- **WHEN (Context/Regime):** Microprocessors incorporating Intel 2018 hardware/firmware Spectre-V2 and Meltdown redesigns without OS/user-mode software mitigations.
- **WHY IT BREAKS:** Intel's early-2018 CPU redesign specifically targeted Spectre-V2 (branch target injection) and Meltdown while leaving Spectre-V1 (bounds check bypass) unmitigated in hardware, requiring OS kernel and user-mode software patches (at performance cost) to prevent exploitation.
- **PROOF:** Persistence of CVE-2017-5753 (Spectre-V1) despite early-2018 Intel CPU hardware redesigns for Spectre-V2 (CVE-2017-5715) and Meltdown. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-043` — static_timing_analysis
- **DON'T:** DO NOT rely on Static Timing Analysis (STA) as an exact model of circuit timing where logical interactions between signals govern path behavior.
- **WHEN (Context/Regime):** Synchronous digital circuits analyzed via STA during synthesis, placement and routing, or signoff.
- **WHY IT BREAKS:** STA achieves its computational speedup over full circuit simulation by using simplified timing models and mostly ignoring logical interactions in circuits, which blinds it to timing dependencies caused by logical interactions.
- **PROOF:** Static Timing Analysis (STA) speedup approximation that mostly ignores logical interactions. ([source](https://en.wikipedia.org/wiki/Static_timing_analysis))

### `VLSI-044` — wafer_fabrication
- **DON'T:** DO NOT schedule advanced-node (14/10/7 nm) ASIC fab runs expecting rapid turnaround before die singulation and packaging.
- **WHEN (Context/Regime):** Full photolithographic and physico-chemical wafer fabrication at 14 nm, 10 nm, or 7 nm process nodes.
- **WHY IT BREAKS:** Repeated sequences of thermal oxidation, thin-film deposition, ion implantation, etching, and photolithography across the wafer take 11–13 weeks on industry average and up to 15 weeks before dies can even undergo singulation (dicing) and packaging.
- **PROOF:** 11–13 week average (up to 15 week) 14/10/7 nm multi-step wafer fabrication cycle time. ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))
