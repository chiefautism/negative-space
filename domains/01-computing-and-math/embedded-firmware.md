# Embedded Systems, RTOS & IoT (`54` distilled walls · `7` Diamond S3)

> Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (36)

### `FW-012` — heterogeneous_dram_rowhammer (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT bound DRAM Rowhammer threat models on heterogeneous FPGA-CPU servers using CPU-achievable hammering rates or bit-flip counts.
- **WHEN:** Evaluating DRAM Rowhammer resilience or refresh-based mitigations on servers hosting tenant-accessible FPGAs connected to host main memory.
- **WHY:** An FPGA can drive memory transactions to host DRAM at higher sustained hammering cadence than CPU cores (2x faster), producing ~4x more bit flips on the same physical DRAM modules and invalidating CPU-calibrated Rowhammer safety margins.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the JackHammer attack executed from an FPGA against host main memory runs twice as fast as a typical CPU Rowhammer attack on the exact same system and induces roughly four times as many bit flips. ([source](http://arxiv.org/abs/1912.11523v3))

### `FW-026` — speculative_execution_check_bypass (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on branch-gated software access checks to guard secret memory reads.
- **WHEN:** When running on out-of-order processors with branch prediction and speculative execution.
- **WHY:** Speculative execution evaluates secret-dependent loads before branch checks retire, leaving measurable footprints in shared data caches.
- **PROOF:** CWE-1037; CVE-2017-5715 and CVE-2017-5753 (Spectre); CVE-2017-5754 (Meltdown). ([source](https://cwe.mitre.org/data/definitions/1037.html))

### `FW-032` — software_power_interface_faults (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expose unvalidated software interfaces to CPU voltage scaling or power telemetry registers.
- **WHEN:** When OS drivers or hypervisors allow local software access to power, clock, or RAPL controls.
- **WHY:** Software-driven undervolting induces deterministic computation faults across privilege boundaries, while unrestricted power telemetry leaks secret data.
- **PROOF:** CWE-1256; CVE-2019-11157 (Plundervolt voltage interface fault), CVE-2020-8694 and CVE-2020-8695 (PLATYPUS RAPL disclosure). ([source](https://cwe.mitre.org/data/definitions/1256.html))

### `FW-048` — transient_microcode_assist_cleanup (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave microarchitectural buffer state uncleared across microcode assists or failed speculative load paths.
- **WHEN:** On out-of-order processors executing speculative loads or recovering from microcode assists across security boundaries.
- **WHY:** Stale microarchitectural state allows transient instructions to consume injected or leftover values and leak restricted data via side channels.
- **PROOF:** CWE-1342; CVE-2020-0551 (Load Value Injection via speculative execution exposing information locally) ([source](https://cwe.mitre.org/data/definitions/1342.html))

### `FW-049` — transient_shared_cache_isolation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER permit transient operations after faults or transactional aborts to read architecturally restricted data in shared caches like L1D.
- **WHEN:** Across user/kernel, enclave/non-enclave, or cross-address-space boundaries sharing L1 data caches or microarchitectural buffers.
- **WHY:** Faulting or aborting transient execution reads cached privileged or enclave lines before retirement, exfiltrating secrets via covert channels.
- **PROOF:** CWE-1421; CVE-2017-5715, CVE-2018-3615 (L1D SGX exposure), CVE-2019-1135 (TSX Asynchronous Abort) ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `FW-050` — shared_branch_predictor_isolation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow shared branch target, branch history, or return stack buffer (RSB) state to steer transient execution across privilege or VM boundaries.
- **WHEN:** Whenever CPU execution transitions across process, VM, or user-kernel boundaries or crosses prediction barriers on shared predictor hardware.
- **WHY:** Unpartitioned or un-flushed predictor state lets lower-privilege code bias post-barrier speculative paths and leak out-of-bounds memory via covert channels.
- **PROOF:** CWE-1423; CVE-2017-5754 (Spectre v2 BTI), CVE-2022-0001 (Spectre-BHB), CVE-2022-29901 (Retbleed RSB underflow) ([source](https://cwe.mitre.org/data/definitions/1423.html))

### `FW-052` — rtl_simulation_synthesis_mismatch (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely solely on behavioral RTL simulation to sign off security-critical HDL logic without verifying the post-synthesis netlist.
- **WHEN:** When synthesizing Verilog/VHDL SoC pipelines, co-processor interfaces, debug LSU paths, or program-counter state machines.
- **WHY:** Synthesis tools can interpret HDL constructs differently from simulators, producing netlists with flawed address math, truncated debug reads, or undefined PC updates.
- **PROOF:** CWE-1461; CVE-2025-51678 (address/co-processor fetch mismatch), CVE-2025-51677 (incomplete debug-load LSU data), CVE-2025-51679 (undefined PC update) ([source](https://cwe.mitre.org/data/definitions/1461.html))

### `FW-003` — cross_architecture_leakage_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT rely exclusively on hardware-in-the-loop dynamic testing to validate cache side-channel security across diverse or emerging CPU architectures.
- **WHEN:** Qualifying software or cryptographic libraries for deployment across multiple CPU generations or non-standard cache configurations.
- **WHY:** Hardware-in-the-loop runs only measure the single physical chip under test and cannot be reconfigured across varying cache geometries or replacement policies, leaving architecture-specific side-channel regressions undetected on unmeasured targets.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), the authors highlight that dynamic hardware-in-the-loop techniques lack scalability and configurability across diverse or emerging architectures, motivating parameterizable microarchitecture-aware binary analysis tested over 12 configurations. ([source](http://arxiv.org/abs/2612.38109v1))

### `FW-014` — iot_sensor_data_integrity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use traditional scalar-domain Reversible Data Hiding (RDH) to protect integrity and provenance of dispersed or homomorphically aggregated IoT/WSN sensor data.
- **WHEN:** Dispersed and resource-constrained Wireless Sensor Networks (WSNs) and IoT edge nodes (e.g., ESP32) performing privacy-preserving aggregation with partially homomorphic encryption.
- **WHY:** Scalar-domain RDH couples watermark capacity to the host scalar range and creates weak entanglement between host data and watermark, leaving encrypted aggregates vulnerable to False Data Injection (FDI) and targeted homomorphic injection attacks.
- **PROOF:** "Complex domain approach for reversible data hiding and homomorphic encryption: General framework and application to dispersed data" shows scalar RDH suffers range-bound capacity and weak host-watermark entanglement susceptible to homomorphic injection attacks, whereas complex-domain H[i]dden-EG and H[i]dden-AggP improve False Data Injection (FDI) resilience by 10^5 to 10^19 while remaining feasible within ESP32 sensor duty cycles. ([source](http://arxiv.org/abs/2510.03770v4))

### `FW-017` — redundant_safety_controller_wiring (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT deploy redundant subsea BOP control pods without verifying that backup solenoid battery circuits have zero parasitic drain from miswiring and that dual-coil solenoid valves are wired to actuate in concert.
- **WHEN:** Pre-deployment integration and testing of enclosed subsea emergency shutdown pods (e.g., dual yellow/blue AMF/deadman pods using 9V logic and 27V actuator batteries).
- **WHY:** Miswiring a backup battery circuit silently depletes emergency actuation power prior to an incident, while miswiring either coil of a dual-coil solenoid prevents the coils from working in concert when rig power and communications are lost, causing common-mode failure of redundant pods.
- **PROOF:** US CSB Deepwater Horizon (2010) investigation: both redundant AMF/deadman control pods failed during the blowout because the blue pod had been miswired prior to seafloor installation (draining its 27-volt solenoid battery) while the yellow pod's blind shear ram solenoid had miswired dual electrical coils. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `FW-019` — shared_vehicle_software_blast_radius (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Never deploy a shared reverse-camera display software baseline across a multi-year, multi-powertrain vehicle lineup without deterministic FMVSS 111 verification on every variant.
- **WHEN:** Sharing a common camera/infotainment software stack across 2021-2025 Volvo model lines and powertrains.
- **WHY:** Sharing an unhardened reverse-camera software stack across 5 model years and 12+ models amplifies a single rendering bug into a fleet-wide FMVSS 111 non-compliance spanning ICE and EV platforms simultaneously.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): A single rearview-camera software defect hit 12+ Volvo models across ICE, hybrid, and BEV powertrains spanning 2021-2025 (XC40, V90, C40BEV, S90, V90CC, XC60, S60, V60, V60CC, XC90, EC40, EX40). ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `FW-027` — on_chip_debug_rom_race (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave physical JTAG or debug interfaces active during early ROM boot execution.
- **WHEN:** During immutable ROM execution handling device keys before debug access controls lock.
- **WHY:** An enabled debug port during early boot creates a race window where physical attackers can halt execution or read sensitive registers holding keys.
- **PROOF:** CWE-1191; CVE-2019-18827 (JTAG enabled during ROM code execution enables key extraction race). ([source](https://cwe.mitre.org/data/definitions/1191.html))

### `FW-028` — hardware_lock_bit_reset_bypass (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow software writes or partial chip resets to clear sticky security lock bits.
- **WHEN:** After boot-time lock bits restrict write or read access to cryptographic or control registers.
- **WHY:** If a lock bit can be cleared via software or selective reset, attackers reset permissions while retaining access to protected crypto or memory regions.
- **PROOF:** CWE-1231; CVE-2017-6283 (chip reset clears critical read/write lock permissions for RSA function). ([source](https://cwe.mitre.org/data/definitions/1231.html))

### `FW-029` — firmware_flash_lock_race (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on interrupt handlers to revert flash write-enable bits instead of hardware write-locking.
- **WHEN:** When protecting BIOS or flash memory against unauthorized software writes post-boot.
- **WHY:** Software-triggered interrupt remediation leaves a timing window between write-enable assertion and reset, allowing flash writes before the lock restores.
- **PROOF:** CWE-1233; CVE-2014-8273 (interrupt handler race window permits BIOS writes), CVE-2018-9085, CVE-2025-61972. ([source](https://cwe.mitre.org/data/definitions/1233.html))

### `FW-030` — voltage_clock_glitch_secure_boot (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER ship secure-boot or eFuse-protected SoCs without hardware voltage and clock glitch detectors.
- **WHEN:** In physical devices enforcing secure boot, eFuse read protection, or debug shell locks.
- **WHY:** Transient power or clock impulses corrupt instruction fetch or comparison logic, skipping signature checks to expose eFuses or drop into a boot shell.
- **PROOF:** CWE-1247; CVE-2019-17391 (secure boot bypass and eFuse read via glitch), CVE-2021-33478 (boot shell via impulses). ([source](https://cwe.mitre.org/data/definitions/1247.html))

### `FW-031` — power_side_channel_token_check (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT implement variable-power security token or CMAC comparisons without strict retry limits.
- **WHEN:** When verifying authentication tokens or MACs in hardware exposed to physical power monitoring.
- **WHY:** Data-dependent power consumption leaks byte-level match outcomes, allowing an attacker with unlimited retries to reconstruct the reference secret.
- **PROOF:** CWE-1255; CVE-2020-12788 (CMAC verification vulnerable to timing and power side-channel attacks). ([source](https://cwe.mitre.org/data/definitions/1255.html))

### `FW-033` — debug_mode_crypto_state_leak (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT transition hardware accelerators into debug mode without zeroizing keys and intermediate registers.
- **WHEN:** Upon any transition into on-chip debug or diagnostic mode after cryptographic processing.
- **WHY:** Residual keys and intermediate cryptographic values remain readable in internal buffers, exposing secrets directly to an attached debugger.
- **PROOF:** CWE-1258; CVE-2021-33080 (uncleared debug info in SSD memory accelerator exposes sensitive system information). ([source](https://cwe.mitre.org/data/definitions/1258.html))

### `FW-034` — protected_memory_range_overlap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER permit memory-remapping or register-window configurations to overlap protected RAM ranges.
- **WHEN:** When configuring address-range decoders, register windows, or remapping registers across privilege rings.
- **WHY:** Overlapping address regions bypass range-based protection checks, letting lower-privilege code read or overwrite protected higher-privilege memory.
- **PROOF:** CWE-1260; CVE-2008-7096 (remapping registers compromise hardware), REF-1100 (register window overlaps protected system RAM). ([source](https://cwe.mitre.org/data/definitions/1260.html))

### `FW-036` — control_data_channel_desync (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow hardware data paths to forward loaded values before parallel security-check signals resolve.
- **WHEN:** In pipelined hardware where control/error validation runs concurrently with data forwarding.
- **WHY:** Desynchronization between control and data channels lets unauthorized data reach downstream execution units and leak via microarchitectural caches.
- **PROOF:** CWE-1264; CVE-2017-5754 (hardware speculative data forwarding before security check completion leaks via data cache). ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `FW-037` — power_transition_security_state (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT transition power or debug states without clearing volatile secrets and persisting security lockout flags.
- **WHEN:** Across device power-loss, sleep, or privilege-changing debug transitions on TPMs and SoCs.
- **WHY:** Failing to clear prior-state secrets or persist failed-auth flags across power loss resets brute-force protections and leaks restricted state.
- **PROOF:** CWE-1272; CVE-2020-12926 (missing TPM flag prevents failed authorization attempts from being recorded across power loss). ([source](https://cwe.mitre.org/data/definitions/1272.html))

### `FW-038` — volatile_boot_memory_access (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER stage verified bootloader code into volatile memory without locking all external bus and DMA write paths.
- **WHEN:** During secure boot after copying firmware from non-volatile storage into RAM for execution.
- **WHY:** Unprotected volatile memory lets untrusted peripherals or secondary interfaces overwrite the verified boot image before or during execution.
- **PROOF:** CWE-1274; CVE-2019-2267 (locked secure-bootloader volatile memory regions modified via alternate interfaces). ([source](https://cwe.mitre.org/data/definitions/1274.html))

### `FW-039` — debug_component_init_race (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT initialize external debug interfaces like SWD before flash readout protection locks are fully enforced.
- **WHEN:** On microcontrollers enforcing readout protection (e.g., RDP Level 1) with exposed SWD/JTAG pins.
- **WHY:** Initialization races or coarse debug component chaining allow crafted debug command sequences to extract protected flash before lock states settle.
- **PROOF:** CWE-1296; CVE-2017-18347 (STM32F0 RDP Level 1 bypassed via SWD command sequence during flash-protection init race); CVE-2020-1791. ([source](https://cwe.mitre.org/data/definitions/1296.html))

### `FW-040` — alternate_bus_interface_bypass (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enforce flash or memory access controls solely on the primary Data Bus without locking down Instruction Bus, shadow registers, and peripheral DMA paths.
- **WHEN:** When protecting internal flash, MMIO, or memory regions in SoCs with multiple bus masters or external expansion ports (e.g., IBUS, Mini-PCIe, serial).
- **WHY:** Alternate hardware paths bypass primary-bus access filters, letting unguarded buses or DMA-capable slots read protected flash or execute unauthorized commands.
- **PROOF:** CWE-1299; CVE-2020-8004 (DBUS-blocked internal flash accessed via IBUS), CVE-2020-9285 (unrestricted Mini-PCIe DMA), CVE-2022-38399 ([source](https://cwe.mitre.org/data/definitions/1299.html))

### `FW-043` — sensor_parametric_write_lock (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave sensor scaling or calibration parametric registers writable by untrusted or non-privileged software.
- **WHEN:** On hardware thermal, power, or security-critical sensors whose parametric values scale raw measurements or influence trusted execution.
- **WHY:** Untrusted writes distort apparent sensor readings, inducing false fault shutdowns (DoS), physical hardware damage, or computational fault injection.
- **PROOF:** CWE-1314; CVE-2017-8252 (Snapdragon kernel able to inject computational faults during TrustZone execution) ([source](https://cwe.mitre.org/data/definitions/1314.html))

### `FW-044` — fabric_address_map_overlap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow on-chip fabric address maps or BAR registers to be programmed so protected and unprotected memory ranges overlap.
- **WHEN:** When configuring or exposing programmable memory-controller or interconnect address-map registers (e.g., MCHBAR) in SoC fabrics.
- **WHY:** Overlapping ranges resolve transactions against unprotected aliases, defeating hardware isolation such as VT-d protection during Measured Launch.
- **PROOF:** CWE-1316; CVE-2009-4419 (MCHBAR register modified to overlap attacker-controlled region, breaking SENTER VT-d protection) ([source](https://cwe.mitre.org/data/definitions/1316.html))

### `FW-045` — fabric_bridge_access_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER instantiate an on-chip fabric bridge between IP blocks without enforcing privilege and identity checks on forwarded transactions.
- **WHEN:** Across bus bridges connecting distinct trust domains or subsystems, such as host-to-BMC AHB bridges.
- **WHY:** Unchecked bridges forward unauthenticated host or network requests directly to the target IP's physical address space, enabling arbitrary memory R/W.
- **PROOF:** CWE-1317; CVE-2019-6260 (BMC AHB bridges permitting unauthenticated arbitrary read/write to BMC physical address space from host) ([source](https://cwe.mitre.org/data/definitions/1317.html))

### `FW-046` — emfi_security_state_init (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER load bus protection state from flash into a single unprotected register at boot without fault-injection countermeasures.
- **WHEN:** During SoC or microcontroller boot initialization when flash-stored configuration locks memory-bus security state.
- **WHY:** Electromagnetic fault injection (EM-FI) corrupts the single-read initialization path, leaving the memory bus in an unprotected state.
- **PROOF:** CWE-1319; CVE-2020-27211 (flash-loaded bus protection state corrupted via fault injection, leaving SoC memory bus unprotected) ([source](https://cwe.mitre.org/data/definitions/1319.html))

### `FW-047` — noc_shared_resource_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER share Network-on-Chip (NoC) fabric queues, buffers, or routing resources between trusted and untrusted agents without strict isolation.
- **WHEN:** In multi-tenant or multi-domain SoCs where untrusted and trusted IP agents traverse a common on-chip interconnect.
- **WHY:** Shared NoC contention leaks trusted agent activity over timing channels and lets untrusted traffic induce resource-exhaustion denial of service.
- **PROOF:** CWE-1331; CVE-2021-33096 (improper isolation of shared NoC resources causing denial of service) ([source](https://cwe.mitre.org/data/definitions/1331.html))

### `FW-051` — silent_hardware_integrity_drop (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER silently discard failed memory integrity checks or unexecuted hardware interface operations without immediate security feedback.
- **WHEN:** In hardware interfaces and Silicon Roots of Trust (RoT) processing memory requests or security-critical bus transactions.
- **WHY:** Suppressing error signaling prevents timely fault or attack detection, causing the RoT or controller to accept and process corrupted data.
- **PROOF:** CWE-1429; REF-1468 (open-source silicon Root of Trust silently failed to report memory integrity check failures and continued processing) ([source](https://cwe.mitre.org/data/definitions/1429.html))

### `FW-053` — bus_speculative_write_propagation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER speculatively propagate a write request onto a shared multi-manager bus before write data reception or completion timeouts are guaranteed.
- **WHEN:** In multi-manager on-chip interconnects (e.g., AXI bus fabrics) arbitration-forwarding write transactions across shared channels.
- **WHY:** Propagating an incomplete write without enforcing timely data arrival allows a single stalled or malicious manager to hang the entire shared bus.
- **PROOF:** CWE-1476; REF-1586 (commercial AXI interconnect IPs susceptible to bus stalls caused by manager write propagation) ([source](https://cwe.mitre.org/data/definitions/1476.html))

### `FW-069` — rtos_isr_context_switch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume that when a hardware Interrupt Service Routine (ISR) finishes executing, the RTOS will automatically return control to the exact same task it interrupted.
- **WHEN:** Writing preemptive RTOS tasks on systems where asynchronous hardware interrupts fire during task execution.
- **WHY:** Upon ISR exit, the RTOS scheduler re-evaluates ready tasks and may context-switch to a different task instead of resuming the preempted one, breaking any logic that assumes uninterrupted linear execution across an interrupt boundary.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") explicitly states that when an ISR finishes, execution returns to a task that "may or may not be the previously running task." ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-072` — esp32_hardware_timer_configuration (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT configure an ESP32 hardware timer prescaler divider that exceeds a 16-bit integer (65,535) or an alarm max count that exceeds a 64-bit integer.
- **WHEN:** Calculating prescaler dividers and timer match counts from the 80 MHz base clock on ESP32 hardware timers.
- **WHY:** ESP32 timer hardware enforces a 16-bit prescaler and 64-bit counter; passing a divider or target count exceeding those register widths silently truncates or overflows the configuration, causing wildly wrong interrupt frequencies.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") notes each of the ESP32's four timers has a 16-bit prescaler and 64-bit counter on an 80 MHz base clock, warning to verify the divider fits 16 bits and the max count fits 64 bits. ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-002` — clocks_and_security (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT use computer clock drift as the basis for random number generators without protection against timing observation.
- **WHEN:** Random number generation on computing systems relying on local oscillator/clock drift.
- **WHY:** Clock-drift-derived RNGs expose timing behavior that attackers can exploit via timing attacks to compromise unpredictability.
- **PROOF:** Wikipedia "Clock drift" explicitly notes that random number generators built from computer clock drift can be exploited by timing attacks (no specific CVE or incident is named in the provided excerpt). ([source](https://en.wikipedia.org/wiki/Clock_drift))

### `FW-016` — radiation_effects (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat all radiation-induced single-event effects (SEEs) as non-destructive, recoverable soft errors like single-event upsets (SEUs).
- **WHEN:** Operating live microelectronic devices (microprocessors, semiconductor memory, or power transistors) exposed to ionizing particles such as ions, electrons, or photons.
- **WHY:** While an SEU only flips a logic or memory bit via free charge from ionization without permanently damaging functionality, single-event latch-up (SEL), single-event gate rupture (SEGR), and single-event burnout (SEB) permanently damage transistors and circuits.
- **PROOF:** Physical distinction in semiconductor SEE classification between non-destructive SEU bit flips and permanently destructive SEL, SEGR, and SEB events (no specific hardware incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `FW-020` — signal_integrity_and_pcb (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume a logic gate's local ground potential remains fixed relative to its input gate voltage during transistor switching.
- **WHEN:** Fast or simultaneous transistor switching in digital logic circuits.
- **WHY:** Transistor switching induces ground bounce, causing the gate voltage to appear lower than the local ground potential and driving unstable logic-gate operation.
- **PROOF:** Ground bounce switching transient phenomenon in transistor logic gates (no specific board failure is named in the source text). ([source](https://en.wikipedia.org/wiki/Ground_bounce))

### `FW-022` — signal_integrity_and_pcb (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT transfer on-chip signal-integrity design assumptions directly to chip-to-chip, PCB, or backplane interconnects.
- **WHEN:** Engineering signal integrity across electronics packaging levels from internal IC routing to package, PCB, backplane, and inter-system links.
- **WHY:** The ratio of interconnect flight time to bit period differs substantially between on-chip paths and chip-to-chip connections, requiring different signal-integrity mitigation approaches to avoid bit errors and failure.
- **PROOF:** Interconnect flight-time versus bit-period scaling difference between internal IC connections and chip-to-chip interconnects (no specific hardware incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Signal_integrity))

## Tier A — Empirical Failure Modes & Postmortems (16)

### `FW-025` — networking_protocol_commoditization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not build proprietary high-speed local area networking hardware differentiated on QoS guarantees to compete against an open, rapidly commoditizing standard like Ethernet.
- **WHEN:** Developing proprietary high-bandwidth LAN hardware (500 Mb/s FlowNet) targeting ATM, FDDI, and Fast Ethernet with QoS guarantees in the 1990s.
- **WHY:** Open-standard Gigabit Ethernet commoditized raw link bandwidth rapidly enough to render both ATM and proprietary QoS-differentiated LAN hardware economically obsolete before adoption.
- **PROOF:** Postmortem by [lisper] on FlowNet (early 1990s 500 Mb/s LAN startup) in HN thread 'Ask HN: Show your failed projects and share a lesson you learned'. ([source](https://news.ycombinator.com/item?id=29673707))

### `FW-054` — yocto_bitbake_explicit_rdepends (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT explicitly list shared library packages (such as libsystemd) in BitBake RDEPENDS_${PN} metadata.
- **WHEN:** When authoring Yocto/BitBake recipes for OpenBMC C/C++ binaries whose shared library linkage is inspected at package time.
- **WHY:** BitBake automatically scans compiled binaries to resolve runtime shared-library dependencies for images and SDKs; manual RDEPENDS entries rot as code dependencies evolve, silently pulling obsolete or unnecessary shared library packages into constrained BMC firmware images.
- **PROOF:** OpenBMC anti-patterns.md ("Explicit listing of shared library packages in RDEPENDS in bitbake metadata") documents legacy copy-pasted RDEPENDS_${PN} = "libsystemd" entries causing unnecessary shared libraries to bloat images after dependencies change. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-055` — systemd_env_live_patching (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use ExecStart=/usr/bin/env <binary> in systemd unit files as a PATH-shadowing workaround for live-patching read-only BMC filesystems.
- **WHEN:** When deploying or live-patching OpenBMC services and assets on a read-only root filesystem that has a writable persistent partition.
- **WHY:** Relying on /usr/bin/env PATH resolution to redirect /usr/bin/phosphor-hwmon to /usr/local/bin only enables patching standalone executables while leaving non-binary files, configs, and libraries on the read-only filesystem unpatchable, whereas mounting an overlayfs (/var/persist/usr over /usr) enables live patching any file without non-standard systemd ExecStart paths.
- **PROOF:** OpenBMC anti-patterns.md ("Use of /usr/bin/env in systemd service files") documents replacing /usr/bin/phosphor-hwmon via /usr/local/bin/phosphor-hwmon and prescribes overlayfs (/var/persist/usr -> /usr) with sed-based removal of /usr/bin/env. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-056` — fhs_daemon_in_path (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT install long-running systemd-managed OpenBMC daemons into /usr/bin, /bin, /usr/sbin, or /sbin ($sbindir).
- **WHEN:** When packaging internal background daemons launched exclusively by systemd service units and never intended for direct user CLI invocation.
- **WHY:** Placing internal service daemons anywhere on ${PATH} exposes non-interactive daemon binaries directly in user shells and scripts, violating FHS/hier(7) semantics and making accidental or erroneous manual invocation likely instead of isolating them in /usr/libexec/<package>.
- **PROOF:** OpenBMC anti-patterns.md ("Incorrect placement of executables in /sbin, /usr/sbin or /bin, /usr/bin") cites hier(7) FHS definitions requiring internal-use-only daemons to reside in /usr/libexec/<package> rather than ${PATH}. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-057` — fhs_cli_in_sbin (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT install user-invoked OpenBMC CLI utilities into /sbin or /usr/sbin ($sbindir) in BitBake recipes, Makefiles, or configure scripts.
- **WHEN:** When packaging OpenBMC command-line tools intended for direct user execution on a BMC transitioning toward non-root user access.
- **WHY:** FHS reserves /usr/sbin for OS-installation system administration rather than managed-system BMC utilities; placing BMC user tools in sbin restricts visibility and execution under non-root accounts and breaks standard ${PATH} expectations instead of installing them in /usr/bin.
- **PROOF:** OpenBMC anti-patterns.md ("Incorrect placement of executables in /sbin, /usr/sbin or /bin, /usr/bin") documents early FHS misinterpretation in OpenBMC recipes and notes sbin is inappropriate as OpenBMC transitions to non-root access. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-058` — openbmc_swallow_unexpected_errors (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER catch unexpected D-Bus exceptions or errno failures to only commit phosphor::logging::commit<InternalFailure>() and continue executing.
- **WHEN:** When an OpenBMC C++ daemon encounters an unhandled return code, errno value, or unexpected exception across D-Bus or system APIs without an explicit recovery contract.
- **WHY:** Continuing execution after an unexpected failure puts the daemon into corrupted or erratic state that degrades dependent BMC services, while emitting a generic InternalFailure log entry instead of propagating std::system_error or crashing suppresses the core dump and stack context required to diagnose and fix the defect.
- **PROOF:** OpenBMC anti-patterns.md ("Handling unexpected error codes and exceptions") cites catch (InternalFailure& e) { phosphor::logging::commit<InternalFailure>(); } as overused per the phosphor-logging README, depriving developers of core dumps and causing erratic service behavior. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-059` — openbmc_nonstandard_debug_logging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER emit daemon debug output via std::cout, printf, or fprintf or invent ad-hoc debug CLI flags (such as 0xff, -vv, or --vv) instead of journald debug level and -v/--verbose.
- **WHEN:** When instrumenting multi-process OpenBMC C++ daemons for cross-service troubleshooting and runtime debug verbosity control.
- **WHY:** Independent process stdio buffers (std::cout, printf, fprintf) flush at mismatched times before systemd-journald captures them, scrambling chronological event ordering across cooperating daemons, while incompatible per-daemon CLI flags block operators from enabling system-wide debug logging uniformly.
- **PROOF:** OpenBMC anti-patterns.md ("Non-standard debug application options and logging") documents incompatible flags (0xff, --vv, -vv, -v, --verbose) and stdout buffer-flush skew across applications captured by journald. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-060` — openbmc_dbus_raw_gpio_leak (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expose raw hardware GPIOs directly as D-Bus interfaces for consumption by other OpenBMC applications.
- **WHEN:** When designing D-Bus APIs for platform control functions (such as host power-on sequences) currently wired through BMC GPIO pins.
- **WHY:** GPIOs are a board-level hardware implementation detail that newer platforms or design revisions often replace with non-GPIO mechanisms; exporting raw GPIOs onto D-Bus leaks physical wiring across multiple consumer daemons, creating tight cross-repo hardware coupling and breaking consumers when hardware signaling changes.
- **PROOF:** OpenBMC anti-patterns.md ("DBus interface representing GPIOs") cites three OpenBMC kernel lore mailing-list discussions (YV21cD3HOOGi7K2f, CAH2-KxBV9_0Dt79Quy0f4HkXXPdHfBw9FsG=4KwdWXBYNEA-ew, YtPrcDzaxXiM6vYJ) warning against leaking GPIO wiring onto D-Bus. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-062` — openbmc_lg2_message_regex_encoding (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT embed ad-hoc KEY={VALUE} formatting inside lg2 MESSAGE strings for automated regex parsing when structured fields are already passed to lg2.
- **WHEN:** When logging structured diagnostic metadata via OpenBMC phosphor-logging lg2 APIs backed by systemd-journald.
- **WHY:** All key-value pairs passed to lg2 are natively stored as discrete, queryable systemd-journald structured fields even if omitted from MESSAGE; packing machine-parsed KEY={VAL} blobs into MESSAGE degrades human journalctl readability and couples tooling to brittle regexes over unstructured text.
- **PROOF:** OpenBMC anti-patterns.md ("Ill-defined data structuring in lg2 message strings") cites error("Error getting time, PATH={BMC_TIME_PATH} TIME INTERFACE={TIME_INTF} ERROR={ERR_EXCEP}", ...) vs phosphor-time-manager's structured lg2 usage. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-073` — mcu_nested_interrupts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enable or assume nested hardware interrupts (interrupts preempting other active ISRs) across microcontrollers without verifying chip-specific interrupt controller behavior.
- **WHEN:** Designing multi-interrupt firmware or porting interrupt handlers across different microcontroller architectures.
- **WHY:** Hardware interrupt nesting differs by MCU architecture—some chips serialize interrupts while others allow preemption—and enabling nested interrupts introduces complex reentrancy, priority inversion, and stack-overflow hazards inside ISRs.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") contrasts MCUs that allow only one hardware interrupt at a time with those allowing nested interrupts, calling nested interrupts "a whole bag of worms." ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-077` — pcb_shared_bus_resource_budgeting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT design firmware polling or bus traffic around a single sensor or IC in isolation on a multi-chip PCB without budgeting shared communication bus bandwidth across all onboard devices.
- **WHEN:** Developing firmware for a circuit board containing multiple sensors and integrated circuits sharing communication buses alongside external links (Wi-Fi, BLE, cellular).
- **WHY:** Hyper-fixating on one peripheral's polling rate or bus transactions starves other chips sharing the same PCB buses and CPU time, causing missed sensor reads, resource starvation, and failures when integrating into the broader system.
- **PROOF:** hoff._world ("COMPLETE EMBEDDED SYSTEMS Roadmap - What Arduino Won't Teach You [part 1]") warns that on a PCB where multiple sensors and chips share communication buses, if you hyper-fixate on one component "you might starve the others of resources or polling." ([source](https://www.youtube.com/watch?v=Dzn0woX-WW0))

### `FW-061` — sdbusplus_long_inline_lambdas (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER write inline lambdas of 10 or more lines inside Boost.Asio or sdbusplus::asio::connection::async_method_call callbacks instead of named functions with std::bind_front.
- **WHEN:** When implementing asynchronous D-Bus response handlers (such as dbus::utility::getSubTree) in OpenBMC C++ daemons.
- **WHY:** Long unnamed inline lambdas inside function scope lack symbol names for attaching debugger breakpoints or tracepoints, emit unreadable anonymous function signatures in logs, resist isolated unit testing, and produce inconsistent clang-format indentation that triggers merge conflicts across patchsets.
- **PROOF:** OpenBMC anti-patterns.md ("Very long lambda callbacks") documents dbus::utility::getSubTree and sdbusplus::asio::connection::async_method_call inline lambdas breaking debugging/tracepoints, clang-format patch application, and log readability, prescribing named handlers via std::bind_front. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-063` — mcu_clock_and_peripheral_bringup (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT write or finalize I2C and hardware timer drivers before setting the microcontroller's final main system clock frequency (e.g., scaling from 1 MHz to 16 MHz).
- **WHEN:** During initial bare-metal microcontroller bring-up prior to implementing timing-sensitive peripheral drivers.
- **WHY:** Peripherals such as I2C and hardware timers derive their operating clocks from the main system clock, so altering the main clock frequency later invalidates timing dividers and breaks every dependent peripheral driver.
- **PROOF:** Artful Bytes ("Microcontroller Interrupts | Embedded System Project Series #17 [part 1]") explicitly changes the MCU clock from 1 MHz to 16 MHz before building the remaining drivers because peripherals like I2C and timers derive their own clocks from the main clock. ([source](https://www.youtube.com/watch?v=S-daLDfkoyY))

### `FW-066` — register_level_firmware_debugging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rule out single-register value mistakes during multi-day system-level debugging; audit exact register writes before assuming higher-level firmware logic is at fault.
- **WHEN:** Investigating stubborn, hard-to-reproduce system-level failures in low-level embedded firmware.
- **WHY:** In register-level firmware, a single wrong value written to one control or peripheral register can trigger subtle, seemingly unrelated system failures that burn days of debugging if low-level register state is not checked directly.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 2]") recounts spending days tracking down an elusive system-wide bug that was ultimately caused by a single incorrect value written to one hardware register. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))

### `FW-071` — rtos_hardware_timer_sampling (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on the RTOS tick timer for fixed-interval analog sampling when tighter timing precision than the OS tick is required; drive sampling with a dedicated hardware timer interrupt.
- **WHEN:** Implementing periodic analog/ADC sampling at deterministic intervals on an RTOS-based microcontroller such as an ESP32.
- **WHY:** The RTOS tick timer operates at coarse scheduler intervals subject to OS jitter, whereas a dedicated hardware timer interrupt derived from an 80 MHz clock with a prescaler delivers deterministic microsecond-accurate sampling intervals.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") configures a dedicated ESP32 hardware timer interrupt on an 80 MHz base clock specifically to sample an analog value at a set interval with greater precision than the RTOS tick timer provides. ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-078` — embedded_hardware_signal_debugging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on high-level OS-style debugger assumptions when troubleshooting embedded failures without explicitly tracing CPU code paths, data flow, and multi-chip electronic signaling.
- **WHEN:** Diagnosing cryptic, intermittent faults spanning microcontroller firmware and physical board-level hardware.
- **WHY:** Embedded failures arise at low level across multiple integrated circuits and physical electronic signals where debuggers offer far less visibility than full operating systems; without tracing execution and data flow across chips, root causes remain hidden.
- **PROOF:** hoff._world ("COMPLETE EMBEDDED SYSTEMS Roadmap - What Arduino Won't Teach You [part 1]") warns that embedded debug tools lack full-OS sophistication while failures span multiple chips and electronic signaling, requiring engineers to trace code paths and data flow across hardware. ([source](https://www.youtube.com/watch?v=Dzn0woX-WW0))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `FW-064` — embedded_career_hardware_access (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT accept an embedded software engineering job assuming you will work on physical hardware or lab benches without confirming the role is not strictly simulator-only.
- **WHEN:** Evaluating embedded software engineering job offers in industrial, transit, or large-system domains.
- **WHY:** Many embedded teams isolate firmware engineers on hardware- and software-built simulations; developers can spend an entire tenure writing code against simulated targets without ever touching physical boards or observing live hardware behavior.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 1]") recounts working an embedded role for a train system where he never once accessed or saw the physical train or a blinking LED, working exclusively on hardware simulations. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))

### `FW-065` — embedded_career_job_eligibility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT target US embedded software roles as a non-citizen or non-permanent-resident without screening for residency requirements, and DO NOT assume fully remote work is typical in embedded.
- **WHEN:** Job searching for embedded software engineering roles in the United States, especially early in a career.
- **WHY:** Embedded openings are much scarcer than general software jobs, many US positions tie to government work requiring citizenship or permanent residency, and physical hardware dependencies force the vast majority of roles to be on-site.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 1]") explains he could not get an embedded role right after college before gaining residency due to US government-related job restrictions, and notes that most embedded positions are on-site. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))
