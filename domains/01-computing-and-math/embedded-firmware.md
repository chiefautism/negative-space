# Embedded Systems, RTOS & IoT (`99` walls · `53` code-provable [53.5%] · `46` informal-only · `17` Diamond S3)

> Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (65)

### `FW-012` — heterogeneous_dram_rowhammer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT bound DRAM Rowhammer threat models on heterogeneous FPGA-CPU servers using CPU-achievable hammering rates or bit-flip counts.
- **WHEN:** Evaluating DRAM Rowhammer resilience or refresh-based mitigations on servers hosting tenant-accessible FPGAs connected to host main memory.
- **WHY:** An FPGA can drive memory transactions to host DRAM at higher sustained hammering cadence than CPU cores (2x faster), producing ~4x more bit flips on the same physical DRAM modules and invalidating CPU-calibrated Rowhammer safety margins.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the JackHammer attack executed from an FPGA against host main memory runs twice as fast as a typical CPU Rowhammer attack on the exact same system and induces roughly four times as many bit flips. ([source](http://arxiv.org/abs/1912.11523v3))

### `FW-026` — speculative_execution_check_bypass (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely solely on branch-gated software access checks to guard secret memory reads.
- **WHEN:** When running on out-of-order processors with branch prediction and speculative execution.
- **WHY:** Speculative execution evaluates secret-dependent loads before branch checks retire, leaving measurable footprints in shared data caches.
- **PROOF:** CWE-1037; CVE-2017-5715 and CVE-2017-5753 (Spectre); CVE-2017-5754 (Meltdown). ([source](https://cwe.mitre.org/data/definitions/1037.html))

### `FW-032` — software_power_interface_faults (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER expose unvalidated software interfaces to CPU voltage scaling or power telemetry registers.
- **WHEN:** When OS drivers or hypervisors allow local software access to power, clock, or RAPL controls.
- **WHY:** Software-driven undervolting induces deterministic computation faults across privilege boundaries, while unrestricted power telemetry leaks secret data.
- **PROOF:** CWE-1256; CVE-2019-11157 (Plundervolt voltage interface fault), CVE-2020-8694 and CVE-2020-8695 (PLATYPUS RAPL disclosure). ([source](https://cwe.mitre.org/data/definitions/1256.html))

### `FW-048` — transient_microcode_assist_cleanup (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave microarchitectural buffer state uncleared across microcode assists or failed speculative load paths.
- **WHEN:** On out-of-order processors executing speculative loads or recovering from microcode assists across security boundaries.
- **WHY:** Stale microarchitectural state allows transient instructions to consume injected or leftover values and leak restricted data via side channels.
- **PROOF:** CWE-1342; CVE-2020-0551 (Load Value Injection via speculative execution exposing information locally) ([source](https://cwe.mitre.org/data/definitions/1342.html))

### `FW-049` — transient_shared_cache_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER permit transient operations after faults or transactional aborts to read architecturally restricted data in shared caches like L1D.
- **WHEN:** Across user/kernel, enclave/non-enclave, or cross-address-space boundaries sharing L1 data caches or microarchitectural buffers.
- **WHY:** Faulting or aborting transient execution reads cached privileged or enclave lines before retirement, exfiltrating secrets via covert channels.
- **PROOF:** CWE-1421; CVE-2017-5715, CVE-2018-3615 (L1D SGX exposure), CVE-2019-1135 (TSX Asynchronous Abort) ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `FW-050` — shared_branch_predictor_isolation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow shared branch target, branch history, or return stack buffer (RSB) state to steer transient execution across privilege or VM boundaries.
- **WHEN:** Whenever CPU execution transitions across process, VM, or user-kernel boundaries or crosses prediction barriers on shared predictor hardware.
- **WHY:** Unpartitioned or un-flushed predictor state lets lower-privilege code bias post-barrier speculative paths and leak out-of-bounds memory via covert channels.
- **PROOF:** CWE-1423; CVE-2017-5754 (Spectre v2 BTI), CVE-2022-0001 (Spectre-BHB), CVE-2022-29901 (Retbleed RSB underflow) ([source](https://cwe.mitre.org/data/definitions/1423.html))

### `FW-052` — rtl_simulation_synthesis_mismatch (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER rely solely on behavioral RTL simulation to sign off security-critical HDL logic without verifying the post-synthesis netlist.
- **WHEN:** When synthesizing Verilog/VHDL SoC pipelines, co-processor interfaces, debug LSU paths, or program-counter state machines.
- **WHY:** Synthesis tools can interpret HDL constructs differently from simulators, producing netlists with flawed address math, truncated debug reads, or undefined PC updates.
- **PROOF:** CWE-1461; CVE-2025-51678 (address/co-processor fetch mismatch), CVE-2025-51677 (incomplete debug-load LSU data), CVE-2025-51679 (undefined PC update) ([source](https://cwe.mitre.org/data/definitions/1461.html))

### `FW-079` — fault_countermeasure_bypass (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on a single unrandomized post-signature equality check as the sole Bellcore countermeasure against dual-glitch attackers.
- **WHEN:** When hardening embedded RSA-CRT implementations against laser or double-pulse voltage/EM fault injection adversaries.
- **WHY:** A second fault targeting the final verification branch can bypass the check and release the corrupted signature, whereas infective CRT schemes propagate internal errors into both factors so gcd reveals nothing.
- **PROOF:** Vigilant's countermeasure and Blomer/Seifert analyses (arXiv / EUROCRYPT literature) replace single-point branch checks with algebraic error infection across both prime moduli. ([source](https://arxiv.org/html/1401.8172v2))

### `FW-082` — rowhammer_key_corruption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enable cross-tenant memory deduplication alongside cryptographic keys or trusted public keys in shared physical DRAM.
- **WHEN:** When operating multi-tenant hypervisors or co-located workloads sharing physical DDR3/DDR4 DRAM modules.
- **WHY:** Deduplication lets an attacker align controlled pages adjacent to victim key structures in DRAM, using Rowhammer charge leakage to flip targeted key bits that weaken moduli or forge trust.
- **PROOF:** Flip Feng Shui (USENIX Security 2016) combined Kernel Samepage Merging deduplication with Rowhammer bit flips to corrupt victim RSA/OpenSSH keys and break authentication. ([source](https://files.usenix.org/s3fs-public/cdn/sec16_paper_razavi.pdf))

### `FW-090` — byzantine_fault_tolerance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume Triple Modular Redundancy (3 processing channels) tolerates a single arbitrary hardware fault without hardware-enforced Byzantine filtering at receiver boundaries.
- **WHEN:** Designing fault-containment zones, clock distribution, and deterministic backplane buses for safety-critical avionics.
- **WHY:** A marginally failing line driver or brownout can emit an intermediate voltage hovering near receiver logic thresholds, sampled as '1' by Channel A and '0' by Channel B; because 3 nodes cannot resolve a Byzantine split (requiring 3f+1=4), consensus fractures across the redundant channels.
- **PROOF:** Driscoll, Hall, Sivencrona & Zumsteg (Honeywell Labs / SAFEbus / NASA Langley): physical intermediate voltages, power dips, and marginal line drivers generate non-malicious Byzantine splits across avionics buses, mathematically requiring 3f+1=4 containment zones or hardware Byzantine guardians. ([source](https://klabs.org/DEI/References/interfaces/bus_safetycritical_rushby_2002.pdf))

### `FW-102` — debug_port_fault_injection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on a single-cycle boot-time fuse-to-register copy (such as unhardened APPROTECT) to enforce production SWD/JTAG debug lockout.
- **WHEN:** Locking down SWD/JTAG debug ports in production microcontroller silicon where non-volatile protection bits load into debug control registers at reset.
- **WHY:** A single precisely timed voltage or EM pulse during the reset-to-main transfer window corrupts the fuse-state load or protection branch, leaving SWD unlocked for the entire power cycle without triggering tamper alarms.
- **PROOF:** CVE-2020-27211 (Nordic Semiconductor nRF52840) allowed attackers to re-enable locked SWD debug interfaces and dump internal flash via a single voltage or EM glitch during boot-time APPROTECT evaluation. ([source](https://nvd.nist.gov/vuln/detail/CVE-2020-27211))

### `FW-107` — x86_extended_state_tracking (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on XGETBV XINUSE flags or XSAVE xstate_bv headers being deterministic across executions or context switches on x86 processors.
- **WHEN:** Implementing deterministic record-and-replay engines (such as rr), kernel lazy-restore invariants, or cryptographic equality checks using XGETBV/XSAVE state headers
- **WHY:** On affected Intel CPUs, executing AVX instructions followed by VZEROALL causes XINUSE flags read via XGETBV to fluctuate non-deterministically—accelerating under context switches—which breaks deterministic replay and state-tracking invariants.
- **PROOF:** google/security-research pocs/cpus/xgetbv/README.md (XGETBV non-determinism between XINUSE=0 and XINUSE=2 under AVX/VZEROALL and context switching) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/xgetbv/README.md))

### `FW-109` — x86_stack_engine_errata (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER encode EVEX-prefixed GPR-to-vector transfers that read RSP with the EVEX.X bit set on AMD Zen 4 processors.
- **WHEN:** Using EVEX-encoded mixed GPR/vector instructions (vmovq, vpinsrw, vcvtsi2ss) on stack-pointer values after push/pop sequences on Zen 4 cores
- **WHY:** Stack-engine updates from prior push/pop instructions are not tracked as dependencies when EVEX.X is set, causing instructions such as {evex} vmovq xmm13, rsp to silently load stale stack-pointer values lagging behind the true RSP.
- **PROOF:** google/security-research pocs/cpus/errata/amd/genoa-evex-rsp/README.md (AMD Zen 4 Family 0x19 Model 0x11 Stepping 0x01 Patch 0xa10113b EVEX.X RSP lag erratum) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/errata/amd/genoa-evex-rsp/README.md))

### `FW-087` — radiation_hardness_assurance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate flight Total Ionizing Dose (TID) survival from high-dose-rate lab tests alone, nor treat a Radiation Design Margin (RDM) of 2 as a 100% deterministic safety factor or SEE protection.
- **WHEN:** Qualifying bipolar linear ICs, CMOS devices, and precision quartz oscillators for orbital or deep-space radiation environments.
- **WHY:** Enhanced Low Dose Rate Sensitivity (ELDRS) causes trapped oxide charge to invert field oxides and collapse transistor gain at a fraction of high-rate TID limits, while model uncertainties of 2x across solar-flare/trapped-belt predictions leave zero real margin and zero protection against single-event latchup (SEL) or upset (SEU).
- **PROOF:** NASA JPL LLIS Entry 792 (TM 4322A PD-ED-1260): Linear IC OP42, rated >100 krads at high dose rates, failed at ~15 krads or lower under flight-like low dose rates (ELDRS); solar-flare/AP8 model uncertainties span RDM 3.5–11.5 (making RDM=2 a mass-driven risk balance, raised to 3 with local/spot shielding), and RDM excludes SEU/SEL single-event effects. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=792))

### `FW-123` — bootloader_sram_leakage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT copy protected flash firmware blocks into debugger-accessible SRAM for startup CRC verification while RDP Level 1 permits RAM reads.
- **WHEN:** Authoring bootloaders or self-test routines on MCUs where debug interfaces remain able to halt the core and inspect SRAM under partial readout protection.
- **WHY:** Resetting and halting the CPU right after each CRC block load exposes successive plaintext firmware slices in SRAM, defeating flash readout protection iteratively.
- **PROOF:** Cold-Boot Stepping (USENIX WOOT 2017, Fraunhofer AISEC) extracted protected STM32F0 flash block-by-block by halting startup SRAM CRC verification via reset timing. ([source](https://www.usenix.org/sites/default/files/conference/protected-files/woot17_slides_tatschner.pdf))

### `FW-003` — cross_architecture_leakage_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely exclusively on hardware-in-the-loop dynamic testing to validate cache side-channel security across diverse or emerging CPU architectures.
- **WHEN:** Qualifying software or cryptographic libraries for deployment across multiple CPU generations or non-standard cache configurations.
- **WHY:** Hardware-in-the-loop runs only measure the single physical chip under test and cannot be reconfigured across varying cache geometries or replacement policies, leaving architecture-specific side-channel regressions undetected on unmeasured targets.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), the authors highlight that dynamic hardware-in-the-loop techniques lack scalability and configurability across diverse or emerging architectures, motivating parameterizable microarchitecture-aware binary analysis tested over 12 configurations. ([source](http://arxiv.org/abs/2612.38109v1))

### `FW-014` — iot_sensor_data_integrity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT use traditional scalar-domain Reversible Data Hiding (RDH) to protect integrity and provenance of dispersed or homomorphically aggregated IoT/WSN sensor data.
- **WHEN:** Dispersed and resource-constrained Wireless Sensor Networks (WSNs) and IoT edge nodes (e.g., ESP32) performing privacy-preserving aggregation with partially homomorphic encryption.
- **WHY:** Scalar-domain RDH couples watermark capacity to the host scalar range and creates weak entanglement between host data and watermark, leaving encrypted aggregates vulnerable to False Data Injection (FDI) and targeted homomorphic injection attacks.
- **PROOF:** "Complex domain approach for reversible data hiding and homomorphic encryption: General framework and application to dispersed data" shows scalar RDH suffers range-bound capacity and weak host-watermark entanglement susceptible to homomorphic injection attacks, whereas complex-domain H[i]dden-EG and H[i]dden-AggP improve False Data Injection (FDI) resilience by 10^5 to 10^19 while remaining feasible within ESP32 sensor duty cycles. ([source](http://arxiv.org/abs/2510.03770v4))

### `FW-027` — on_chip_debug_rom_race (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave physical JTAG or debug interfaces active during early ROM boot execution.
- **WHEN:** During immutable ROM execution handling device keys before debug access controls lock.
- **WHY:** An enabled debug port during early boot creates a race window where physical attackers can halt execution or read sensitive registers holding keys.
- **PROOF:** CWE-1191; CVE-2019-18827 (JTAG enabled during ROM code execution enables key extraction race). ([source](https://cwe.mitre.org/data/definitions/1191.html))

### `FW-028` — hardware_lock_bit_reset_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow software writes or partial chip resets to clear sticky security lock bits.
- **WHEN:** After boot-time lock bits restrict write or read access to cryptographic or control registers.
- **WHY:** If a lock bit can be cleared via software or selective reset, attackers reset permissions while retaining access to protected crypto or memory regions.
- **PROOF:** CWE-1231; CVE-2017-6283 (chip reset clears critical read/write lock permissions for RSA function). ([source](https://cwe.mitre.org/data/definitions/1231.html))

### `FW-029` — firmware_flash_lock_race (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on interrupt handlers to revert flash write-enable bits instead of hardware write-locking.
- **WHEN:** When protecting BIOS or flash memory against unauthorized software writes post-boot.
- **WHY:** Software-triggered interrupt remediation leaves a timing window between write-enable assertion and reset, allowing flash writes before the lock restores.
- **PROOF:** CWE-1233; CVE-2014-8273 (interrupt handler race window permits BIOS writes), CVE-2018-9085, CVE-2025-61972. ([source](https://cwe.mitre.org/data/definitions/1233.html))

### `FW-030` — voltage_clock_glitch_secure_boot (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER ship secure-boot or eFuse-protected SoCs without hardware voltage and clock glitch detectors.
- **WHEN:** In physical devices enforcing secure boot, eFuse read protection, or debug shell locks.
- **WHY:** Transient power or clock impulses corrupt instruction fetch or comparison logic, skipping signature checks to expose eFuses or drop into a boot shell.
- **PROOF:** CWE-1247; CVE-2019-17391 (secure boot bypass and eFuse read via glitch), CVE-2021-33478 (boot shell via impulses). ([source](https://cwe.mitre.org/data/definitions/1247.html))

### `FW-031` — power_side_channel_token_check (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT implement variable-power security token or CMAC comparisons without strict retry limits.
- **WHEN:** When verifying authentication tokens or MACs in hardware exposed to physical power monitoring.
- **WHY:** Data-dependent power consumption leaks byte-level match outcomes, allowing an attacker with unlimited retries to reconstruct the reference secret.
- **PROOF:** CWE-1255; CVE-2020-12788 (CMAC verification vulnerable to timing and power side-channel attacks). ([source](https://cwe.mitre.org/data/definitions/1255.html))

### `FW-033` — debug_mode_crypto_state_leak (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT transition hardware accelerators into debug mode without zeroizing keys and intermediate registers.
- **WHEN:** Upon any transition into on-chip debug or diagnostic mode after cryptographic processing.
- **WHY:** Residual keys and intermediate cryptographic values remain readable in internal buffers, exposing secrets directly to an attached debugger.
- **PROOF:** CWE-1258; CVE-2021-33080 (uncleared debug info in SSD memory accelerator exposes sensitive system information). ([source](https://cwe.mitre.org/data/definitions/1258.html))

### `FW-034` — protected_memory_range_overlap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER permit memory-remapping or register-window configurations to overlap protected RAM ranges.
- **WHEN:** When configuring address-range decoders, register windows, or remapping registers across privilege rings.
- **WHY:** Overlapping address regions bypass range-based protection checks, letting lower-privilege code read or overwrite protected higher-privilege memory.
- **PROOF:** CWE-1260; CVE-2008-7096 (remapping registers compromise hardware), REF-1100 (register window overlaps protected system RAM). ([source](https://cwe.mitre.org/data/definitions/1260.html))

### `FW-036` — control_data_channel_desync (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow hardware data paths to forward loaded values before parallel security-check signals resolve.
- **WHEN:** In pipelined hardware where control/error validation runs concurrently with data forwarding.
- **WHY:** Desynchronization between control and data channels lets unauthorized data reach downstream execution units and leak via microarchitectural caches.
- **PROOF:** CWE-1264; CVE-2017-5754 (hardware speculative data forwarding before security check completion leaks via data cache). ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `FW-037` — power_transition_security_state (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT transition power or debug states without clearing volatile secrets and persisting security lockout flags.
- **WHEN:** Across device power-loss, sleep, or privilege-changing debug transitions on TPMs and SoCs.
- **WHY:** Failing to clear prior-state secrets or persist failed-auth flags across power loss resets brute-force protections and leaks restricted state.
- **PROOF:** CWE-1272; CVE-2020-12926 (missing TPM flag prevents failed authorization attempts from being recorded across power loss). ([source](https://cwe.mitre.org/data/definitions/1272.html))

### `FW-038` — volatile_boot_memory_access (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER stage verified bootloader code into volatile memory without locking all external bus and DMA write paths.
- **WHEN:** During secure boot after copying firmware from non-volatile storage into RAM for execution.
- **WHY:** Unprotected volatile memory lets untrusted peripherals or secondary interfaces overwrite the verified boot image before or during execution.
- **PROOF:** CWE-1274; CVE-2019-2267 (locked secure-bootloader volatile memory regions modified via alternate interfaces). ([source](https://cwe.mitre.org/data/definitions/1274.html))

### `FW-039` — debug_component_init_race (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT initialize external debug interfaces like SWD before flash readout protection locks are fully enforced.
- **WHEN:** On microcontrollers enforcing readout protection (e.g., RDP Level 1) with exposed SWD/JTAG pins.
- **WHY:** Initialization races or coarse debug component chaining allow crafted debug command sequences to extract protected flash before lock states settle.
- **PROOF:** CWE-1296; CVE-2017-18347 (STM32F0 RDP Level 1 bypassed via SWD command sequence during flash-protection init race); CVE-2020-1791. ([source](https://cwe.mitre.org/data/definitions/1296.html))

### `FW-040` — alternate_bus_interface_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce flash or memory access controls solely on the primary Data Bus without locking down Instruction Bus, shadow registers, and peripheral DMA paths.
- **WHEN:** When protecting internal flash, MMIO, or memory regions in SoCs with multiple bus masters or external expansion ports (e.g., IBUS, Mini-PCIe, serial).
- **WHY:** Alternate hardware paths bypass primary-bus access filters, letting unguarded buses or DMA-capable slots read protected flash or execute unauthorized commands.
- **PROOF:** CWE-1299; CVE-2020-8004 (DBUS-blocked internal flash accessed via IBUS), CVE-2020-9285 (unrestricted Mini-PCIe DMA), CVE-2022-38399 ([source](https://cwe.mitre.org/data/definitions/1299.html))

### `FW-043` — sensor_parametric_write_lock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave sensor scaling or calibration parametric registers writable by untrusted or non-privileged software.
- **WHEN:** On hardware thermal, power, or security-critical sensors whose parametric values scale raw measurements or influence trusted execution.
- **WHY:** Untrusted writes distort apparent sensor readings, inducing false fault shutdowns (DoS), physical hardware damage, or computational fault injection.
- **PROOF:** CWE-1314; CVE-2017-8252 (Snapdragon kernel able to inject computational faults during TrustZone execution) ([source](https://cwe.mitre.org/data/definitions/1314.html))

### `FW-044` — fabric_address_map_overlap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow on-chip fabric address maps or BAR registers to be programmed so protected and unprotected memory ranges overlap.
- **WHEN:** When configuring or exposing programmable memory-controller or interconnect address-map registers (e.g., MCHBAR) in SoC fabrics.
- **WHY:** Overlapping ranges resolve transactions against unprotected aliases, defeating hardware isolation such as VT-d protection during Measured Launch.
- **PROOF:** CWE-1316; CVE-2009-4419 (MCHBAR register modified to overlap attacker-controlled region, breaking SENTER VT-d protection) ([source](https://cwe.mitre.org/data/definitions/1316.html))

### `FW-045` — fabric_bridge_access_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER instantiate an on-chip fabric bridge between IP blocks without enforcing privilege and identity checks on forwarded transactions.
- **WHEN:** Across bus bridges connecting distinct trust domains or subsystems, such as host-to-BMC AHB bridges.
- **WHY:** Unchecked bridges forward unauthenticated host or network requests directly to the target IP's physical address space, enabling arbitrary memory R/W.
- **PROOF:** CWE-1317; CVE-2019-6260 (BMC AHB bridges permitting unauthenticated arbitrary read/write to BMC physical address space from host) ([source](https://cwe.mitre.org/data/definitions/1317.html))

### `FW-046` — emfi_security_state_init (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER load bus protection state from flash into a single unprotected register at boot without fault-injection countermeasures.
- **WHEN:** During SoC or microcontroller boot initialization when flash-stored configuration locks memory-bus security state.
- **WHY:** Electromagnetic fault injection (EM-FI) corrupts the single-read initialization path, leaving the memory bus in an unprotected state.
- **PROOF:** CWE-1319; CVE-2020-27211 (flash-loaded bus protection state corrupted via fault injection, leaving SoC memory bus unprotected) ([source](https://cwe.mitre.org/data/definitions/1319.html))

### `FW-047` — noc_shared_resource_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER share Network-on-Chip (NoC) fabric queues, buffers, or routing resources between trusted and untrusted agents without strict isolation.
- **WHEN:** In multi-tenant or multi-domain SoCs where untrusted and trusted IP agents traverse a common on-chip interconnect.
- **WHY:** Shared NoC contention leaks trusted agent activity over timing channels and lets untrusted traffic induce resource-exhaustion denial of service.
- **PROOF:** CWE-1331; CVE-2021-33096 (improper isolation of shared NoC resources causing denial of service) ([source](https://cwe.mitre.org/data/definitions/1331.html))

### `FW-051` — silent_hardware_integrity_drop (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER silently discard failed memory integrity checks or unexecuted hardware interface operations without immediate security feedback.
- **WHEN:** In hardware interfaces and Silicon Roots of Trust (RoT) processing memory requests or security-critical bus transactions.
- **WHY:** Suppressing error signaling prevents timely fault or attack detection, causing the RoT or controller to accept and process corrupted data.
- **PROOF:** CWE-1429; REF-1468 (open-source silicon Root of Trust silently failed to report memory integrity check failures and continued processing) ([source](https://cwe.mitre.org/data/definitions/1429.html))

### `FW-053` — bus_speculative_write_propagation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER speculatively propagate a write request onto a shared multi-manager bus before write data reception or completion timeouts are guaranteed.
- **WHEN:** In multi-manager on-chip interconnects (e.g., AXI bus fabrics) arbitration-forwarding write transactions across shared channels.
- **WHY:** Propagating an incomplete write without enforcing timely data arrival allows a single stalled or malicious manager to hang the entire shared bus.
- **PROOF:** CWE-1476; REF-1586 (commercial AXI interconnect IPs susceptible to bus stalls caused by manager write propagation) ([source](https://cwe.mitre.org/data/definitions/1476.html))

### `FW-083` — rowhammer_pte_escalation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely purely on MMU page-table isolation or software sandboxes to guard in-DRAM secrets without hardware Rowhammer defenses.
- **WHEN:** When isolating untrusted native or sandboxed code in shared DRAM across client, mobile, or multi-tenant server hardware.
- **WHY:** Repeatedly activating adjacent DRAM rows induces charge leakage in Page Table Entries, flipping address bits so an unprivileged mapping targets page tables or kernel memory for arbitrary read/write.
- **PROOF:** Google Project Zero (2015) and Drammer (ACM CCS 2016) demonstrated deterministic Rowhammer bit flips in Page Table Entries achieving kernel privilege escalation. ([source](https://projectzero.google/2015/03/exploiting-dram-rowhammer-bug-to-gain.html))

### `FW-084` — clock_voltage_glitching (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume an undervoltage or clock transient will safely reset an MCU rather than corrupting single instruction fetches or flag latches.
- **WHEN:** When relying on software privilege gates, secure-boot signature checks, or debug locks on MCUs lacking active glitch detectors.
- **WHY:** Brief supply droops or clock pulses violate register setup/hold margins for one cycle, skipping branch instructions or flipping check results while the remaining pipeline executes cleanly.
- **PROOF:** Hardware fault-injection research (CHES / Greg Deon / JICS) demonstrates single-instruction skips and comparison bypasses via sub-microsecond VCC crowbarring and clock glitching. ([source](https://gregdeon.com/files/oflynn-2018-SAE-secure_can_attacks.pdf))

### `FW-089` — redundancy_management (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER leave a masked hardware sensor failure resident in active redundancy-management state without permanent isolation or crew-visible latch clearing before subsequent faults occur.
- **WHEN:** Architecting Fault Detection and Isolation (FDI) state machines and reversion logic inside multiply-redundant inertial or air-data units.
- **WHY:** Redundancy managers verified only against single-fault scenarios can corrupt their exclusion state when a second sensor fails years later, accidentally un-masking and routing data from the long-dead first sensor across all three axes into primary flight computers.
- **PROOF:** ATSB Occurrence Investigation 200503722 (Malaysia Airlines Flight 124, B777-200ER 9M-MRG, Aug 1, 2005) and FAA AD 2005-18-51: a second ADIRU accelerometer fault caused redundancy software to reinstate data from an accelerometer that had failed and been masked in June 2001, triggering an uncommanded climb from FL380 to FL410. ([source](https://www.atsb.gov.au/investigations/200503722))

### `FW-092` — common_mode_software_faults (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER deploy identical fixed-width monotonic uptime counters across redundant safety-critical controllers without overflow-safe wraparound or staggered power-cycle diversity.
- **WHEN:** Implementing uptime watchdogs, frame counters, or periodic schedulers in replicated avionics Line Replaceable Units (GCUs, IMA modules).
- **WHY:** Identical redundant units powered on together increment identical uptime counters in lockstep and hit integer overflow (e.g., 2^31 centiseconds ≈ 248 days) at the exact same instant, triggering a simultaneous common-mode fail-safe trip across all channels.
- **PROOF:** FAA Airworthiness Directive 2015-09-07 (Boeing 787): continuous power-on for 248 days overflowed an internal GCU software counter, forcing all Generator Control Units into fail-safe shutdown simultaneously and causing potential total AC power loss in flight. ([source](https://www.federalregister.gov/documents/2015/05/01/2015-10066/airworthiness-directives-the-boeing-company-airplanes))

### `FW-093` — redundant_computer_synchronization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER couple a priority-interrupt-driven asynchronous primary flight computer set to a time-sliced synchronous backup computer without deterministic cycle-boundary synchronization gates.
- **WHEN:** Integrating dissimilar primary and backup flight-control executives that must continuously track telemetry for bumpless takeover.
- **WHY:** An initialization or interrupt-priority skew (40 ms on STS-1) shifts the asynchronous primary set's minor-cycle phase ahead of the synchronous backup's polling window, locking out backup synchronization even while every individual computer passes self-test.
- **PROOF:** NASA STS-1 Space Shuttle historical report (April 10, 1981 scrub at T-20 min): IBM's priority-interrupt-driven PASS began processing 40 milliseconds early relative to Rockwell's time-sliced Backup Flight System (BFS), permanently preventing BFS synchronization. ([source](https://www.nasa.gov/history/sts1/pages/computer.html))

### `FW-094` — nvic_interrupt_masking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call FreeRTOS FromISR APIs from an ARM Cortex-M ISR whose NVIC priority is numerically lower than configMAX_SYSCALL_INTERRUPT_PRIORITY.
- **WHEN:** Configuring NVIC interrupt priorities, configPRIO_BITS shifts, and BASEPRI-guarded RTOS critical sections on ARM Cortex-M cores.
- **WHY:** ARM NVIC inverts numeric urgency so 0 is highest priority while BASEPRI masks only priorities numerically >= its threshold; interrupts with priority 0..threshold-1 preempt inside taskENTER_CRITICAL() and race directly against kernel queue structures.
- **PROOF:** FreeRTOS ARM Cortex-M documentation demonstrates that uninitialized NVIC reset-default priority 0 or mis-shifted configPRIO_BITS bypass BASEPRI masking in critical sections, tripping vPortValidateInterruptPriority() or corrupting kernel lists. ([source](https://forums.freertos.org/t/understanding-priority-levels-of-isr-and-freertos-apis/10453))

### `FW-099` — bootloader_fault_injection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER feed attacker-modifiable external encrypted flash contents into a ROM CRC check that can be faulted into CPU control flow.
- **WHEN:** Designing ROM bootloaders and flash integrity verification pipelines on SoCs with external SPI flash against physical fault injection.
- **WHY:** Even with AES flash encryption enabled, bit-flips in external ciphertext alter the ROM's CRC32 output predictably; a single electromagnetic glitch injects that CRC output into the Program Counter to hijack execution before signature checks.
- **PROOF:** CVE-2023-35818 (USENIX / Espressif ESP32 V3) demonstrated a single EMFI pulse loading a flash-ciphertext-controlled 32-bit CRC result into the Program Counter, bypassing both Secure Boot and Flash Encryption to enter ROM UART download mode. ([source](https://www.usenix.org/conference/woot24/presentation/delvaux))

### `FW-100` — bootloader_tlv_segregation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER parse protected and unprotected firmware image TLV metadata sections through a shared lookup without enforcing per-tag signature coverage.
- **WHEN:** Implementing signed firmware container trailers (e.g., MCUboot TLVs) that mix signed image digests with unsigned metadata attributes.
- **WHY:** When verification signs only the protected TLV block while downstream attestation or dependency checks read any matching tag from the combined trailer, attackers inject unsigned metadata entries that pass signature validation.
- **PROOF:** CVE-2024-32883 (MCUboot) disclosed that missing strict tag segregation between protected and unprotected TLV trailer areas permitted injection of forged boot-record and dependency TLVs without invalidating the image signature. ([source](https://www.cve.org/CVERecord?id=CVE-2024-32883))

### `FW-101` — verified_boot_parsing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER resolve FIT/FDT configuration nodes or select fallback boot sub-images before cryptographic signature validation completes on all active nodes.
- **WHEN:** Implementing verified boot over structured multi-image device-tree containers such as Das U-Boot Flattened Image Trees (FIT).
- **WHY:** Evaluating untrusted configuration selection logic or unhashed sub-nodes before signature verification allows crafted FIT layouts to divert boot execution into unverified sub-images while bypassing the configured trust anchor.
- **PROOF:** CVE-2020-10648 (Das U-Boot) permitted verified-boot bypass via crafted alternative FIT image configurations due to improper structural input validation prior to enforcing verified-boot constraints. ([source](https://www.cve.org/CVERecord?id=CVE-2020-10648))

### `FW-103` — flash_filesystem_exhaustion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER mount an unbounded directory-indexing flash filesystem on flight or mission-critical RTOS boot without strict file-count caps and heap bounds.
- **WHEN:** Configuring non-volatile flash filesystems (e.g., VxWorks dosFsLib) and boot-time directory mounting in autonomous embedded systems.
- **WHY:** Accumulated telemetry or housekeeping files drive unbounded heap allocation during boot-time directory mounting; once heap is exhausted, critical tasks fault and trigger a watchdog reboot that immediately re-enters the same mount crash loop.
- **PROOF:** NASA JPL Spirit Mars rover anomaly investigation (JPL D-22919, Jan 2004) traced hourly reboot loops to VxWorks dosFsLib exhausting system RAM heap while indexing thousands of accumulated cruise-phase flash files at boot. ([source](https://llis.nasa.gov/lesson/1483))

### `FW-104` — integer_overflow_uptime (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER drive continuous-uptime safety-critical controllers with signed 32-bit sub-second tick counters without rollover-safe wraparound arithmetic.
- **WHEN:** Implementing monotonic uptime counters, watchdog timers, or synchronized redundant controller heartbeats in always-on avionics or industrial ECUs.
- **WHY:** When redundant control units power up simultaneously during production or maintenance, a signed 32-bit tick counter wraps from +2^31-1 to negative at 248.55 days on every channel concurrently, causing simultaneous multi-channel failsafe shutdown.
- **PROOF:** FAA Airworthiness Directive AD 2015-09-07 / AD 2018-20-15 mandated 120-day Boeing 787 power-cycling after a signed 32-bit 10 ms counter overflow at 248.55 days (2,147,483,647 ticks) could trip all four Generator Control Units into failsafe simultaneously. ([source](https://eepower.com/news/power-system-software-bug-could-bring-down-boeing-787s/))

### `FW-105` — clock_drift_accumulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER accumulate binary-truncated fixed-point 0.1 s clock increments over continuous multi-day operation in real-time tracking or guidance loops.
- **WHEN:** Converting integer hardware timer ticks (e.g., 100 ms intervals) into fixed-width floating-point timestamps for target tracking or control prediction.
- **WHY:** 1/10 has a non-terminating binary expansion; repeated addition or scaling in 24-bit float truncates sub-LSB bits linearly over hours, shifting time-correlated radar or Kalman range gates off fast-moving targets while internal self-tests pass.
- **PROOF:** Dhahran Patriot missile failure (Feb 25, 1991, 28 fatalities) resulted from converting integer 0.1 s ticks to 24-bit floating-point, accumulating ~0.34 s range-gate drift after >100 hours continuous operation and missing an incoming Scud. ([source](https://sites.math.rutgers.edu/~sg1108/Math373/Matherrors.html))

### `FW-110` — store_load_reordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT omit smp_mb() between a store and a subsequent load to a distinct address in mutual-exclusion or Dekker handoffs
- **WHEN:** Implementing store-then-load coordination across two shared variables on ARM64 or x86
- **WHY:** Without a full bidirectional barrier such as dmb ish, hardware store buffers delay store visibility past the subsequent load, allowing both threads to observe stale zero values simultaneously.
- **PROOF:** Linux kernel memory-barriers documentation: Store-Load litmus test requires smp_mb() (dmb ish on ARM64) to prevent both loads reading 0 ([source](https://lwn.net/Articles/576486/))

### `FW-127` — dram_isolation_firmware (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on software-only memory partitioning or single-row guard pages to isolate untrusted sandboxes on unmitigated LPDDR4x/DDR4 platforms.
- **WHEN:** Provisioning kernel page allocators and browser/VM sandboxes on hardware vulnerable to multi-row DRAM disturbance.
- **WHY:** Single-row guard pages cannot block distance-2 charge coupling when adjacent rows receive combined hammering, allowing unprivileged code to corrupt page-table or security structures.
- **PROOF:** Half-Double (USENIX Security 2022, Google & TU Graz) bypassed single-row expectations on LPDDR4x-equipped Chromebooks to achieve end-to-end sandbox escapes on patched kernels. ([source](https://www.usenix.org/conference/usenixsecurity22/presentation/kogler-half-double))

### `FW-017` — redundant_safety_controller_wiring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT deploy redundant subsea BOP control pods without verifying that backup solenoid battery circuits have zero parasitic drain from miswiring and that dual-coil solenoid valves are wired to actuate in concert.
- **WHEN:** Pre-deployment integration and testing of enclosed subsea emergency shutdown pods (e.g., dual yellow/blue AMF/deadman pods using 9V logic and 27V actuator batteries).
- **WHY:** Miswiring a backup battery circuit silently depletes emergency actuation power prior to an incident, while miswiring either coil of a dual-coil solenoid prevents the coils from working in concert when rig power and communications are lost, causing common-mode failure of redundant pods.
- **PROOF:** US CSB Deepwater Horizon (2010) investigation: both redundant AMF/deadman control pods failed during the blowout because the blue pod had been miswired prior to seafloor installation (draining its 27-volt solenoid battery) while the yellow pod's blind shear ram solenoid had miswired dual electrical coils. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `FW-019` — shared_vehicle_software_blast_radius (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Never deploy a shared reverse-camera display software baseline across a multi-year, multi-powertrain vehicle lineup without deterministic FMVSS 111 verification on every variant.
- **WHEN:** Sharing a common camera/infotainment software stack across 2021-2025 Volvo model lines and powertrains.
- **WHY:** Sharing an unhardened reverse-camera software stack across 5 model years and 12+ models amplifies a single rendering bug into a fleet-wide FMVSS 111 non-compliance spanning ICE and EV platforms simultaneously.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): A single rearview-camera software defect hit 12+ Volvo models across ICE, hybrid, and BEV powertrains spanning 2021-2025 (XC40, V90, C40BEV, S90, V90CC, XC60, S60, V60, V60CC, XC90, EC40, EX40). ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `FW-069` — rtos_isr_context_switch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that when a hardware Interrupt Service Routine (ISR) finishes executing, the RTOS will automatically return control to the exact same task it interrupted.
- **WHEN:** Writing preemptive RTOS tasks on systems where asynchronous hardware interrupts fire during task execution.
- **WHY:** Upon ISR exit, the RTOS scheduler re-evaluates ready tasks and may context-switch to a different task instead of resuming the preempted one, breaking any logic that assumes uninterrupted linear execution across an interrupt boundary.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") explicitly states that when an ISR finishes, execution returns to a task that "may or may not be the previously running task." ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-080` — tpm_bus_sniffing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a discrete TPM over an unencrypted SPI or LPC bus as the sole protector of disk keys without pre-boot authentication or bus encryption.
- **WHEN:** When deploying BitLocker, Clevis/LUKS, or measured-boot auto-unlock architectures on hardware with a discrete TPM chip.
- **WHY:** During unattended boot, the discrete TPM transmits the unsealed Volume Master Key in plaintext across exposed motherboard SPI/LPC traces to the CPU, enabling passive logic-analyzer capture.
- **PROOF:** Dolos Group (2021), Pulse Security, and BSI evaluations demonstrated physical SPI/LPC sniffing recovering plaintext Volume Master Keys from default TPM-only BitLocker and Clevis/LUKS boots. ([source](https://pulsesecurity.co.nz/articles/TPM-sniffing))

### `FW-081` — tpm_reset_interposition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust discrete TPM PCR measurements against physical attackers if the TPM reset line or SPI bus can be selectively gated independently of the host CPU.
- **WHEN:** When relying on discrete TPM PCR sealing or attestation in threat models where adversaries have brief physical motherboard access.
- **WHY:** An active interposer or reset pulse resets the TPM without resetting the CPU, allowing attacker-driven SPI commands to replay expected PCR extensions and unseal protected keys.
- **PROOF:** BSI (bund.de) and hardware security assessments document active SPI interposers and RST-line manipulation desynchronizing discrete TPM state from CPU boot state. ([source](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/Studies/Attacks_TPM2/Study_Attacks_TPM2.pdf?__blob=publicationFile&v=9))

### `FW-086` — pyro_arming_logic (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on FPGA truth tables or synchronous reset logic to inhibit pyrotechnic firing drivers during power-on before crystal clocks stabilize and internal charge pumps finish charging.
- **WHEN:** Designing spacecraft pyrotechnic arm/fire electronics using FPGAs, synchronous resets, or crystal-clocked state machines.
- **WHY:** Digital logic has an undefined analog startup window where clocks are not oscillating and charge-pumped pass gates are unpowered; ground support equipment often misses sub-millisecond power-on glitches unless asynchronous hardware SAFE/ENABLE inhibits and turn-on transient characterization are enforced.
- **PROOF:** NASA WIRE Mishap Investigation (LLIS Entry 634, Aug 11, 1999): On initial power-up of the WIRE pyro electronics box, crystal oscillator startup delay rendered synchronous reset non-deterministic while FPGAs ignored their truth tables until an internal charge pump started; turn-on transients latched firing logic, ejecting the telescope cover and venting all solid hydrogen cryogen. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=634))

### `FW-088` — thermal_runaway_calorimetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size spacecraft Li-ion thermal-runaway propagation barriers solely from total-energy bomb/ARC calorimetry or extrapolate large-cell runaway thresholds using small-cell trigger heaters.
- **WHEN:** Designing crewed or robotic spacecraft Li-ion battery packs and qualifying cell-to-cell thermal-runaway containment.
- **WHY:** Cell-to-cell propagation depends on the split between conductive casing heat and directed gas/ejecta plumes rather than total calorimetric yield alone; ignoring vent-path partitioning or biasing trigger energy yields invalid barrier margins and catastrophic pack propagation.
- **PROOF:** NASA NESC 2018 Technical Update (Passive Thermal TDT S-FTRC, >10 18650 2.3–3.5 Ah configurations): Standard bomb/ARC/copper-slug calorimeters fail to partition energy vented as hot ejecta/gases (which varies sharply by bottom-vent vs standard-vent design) from cell-casing conduction, while small-cell heater triggers inject excess energy that biases large-format cell runaway results. ([source](https://www.nasa.gov/wp-content/uploads/2015/04/nesc_technical_update_2018_-_mobile_0.pdf))

### `FW-098` — silicon_readout_protection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on STM32F0/F1-generation Readout Protection (RDP Level 1/2) or boot-time SRAM CRC verification to resist physical firmware extraction.
- **WHEN:** Storing cryptographic keys or proprietary firmware inside internal flash of legacy STM32F0/F1-class MCUs in physically accessible hardware.
- **WHY:** Targeted UV-C exposure discharges option-byte floating gates to downgrade RDP Level 2 to Level 1, a debug-interface bus race permits one flash read before protection latches, and cold-boot cycling leaks intermediate SRAM CRC state.
- **PROOF:** Obermaier & Tatschner (USENIX WOOT '17, Fraunhofer AISEC) "Shedding too much Light on a Microcontroller's Firmware Protection" bypassed STM32F0 RDP Level 2 via UV-C option-byte discharge, SWD first-access race, and cold-boot SRAM stepping. ([source](https://www.usenix.org/sites/default/files/conference/protected-files/woot17_slides_tatschner.pdf))

### `FW-106` — medical_firmware_fault_handling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER couple synchronous non-volatile Event History Log flash-sector writes directly to the primary therapy-halting watchdog or accept un-debounced keypad digits.
- **WHEN:** Implementing non-volatile audit logging and human-entry rate confirmation in life-sustaining infusion pump or ventilator firmware.
- **WHY:** Flash-erase/write stalls on full audit-log sectors starve the main loop and trip a therapy-killing watchdog timeout, while mechanical contact bounce without state-aware debounce turns a single decimal entry into a 10x drug overinfusion.
- **PROOF:** FDA Class I recalls for Baxter SIGMA Spectrum v8.00.02 ("Sharp Watchdog Timeout" halting infusion during Event History Log sector limits) and Cardinal Health Alaris SE (2006 seizure for key bounce doubling 3.6 to 36.6 mL/hr). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=152976))

### `FW-125` — fault_injection_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate microcontroller readout protection or secret-key unlock flows on a single-cycle, un-replicated option-byte branch check.
- **WHEN:** Protecting high-value embedded secrets such as hardware cryptocurrency wallet seeds on general-purpose MCUs exposed to physical possession.
- **WHY:** Targeted core-voltage dips or electromagnetic fault pulses timed to the boot option-byte check cause instruction skips or mis-evaluations, booting the chip in an open state.
- **PROOF:** Hardware wallet audits (Kraken Security Labs / Joe Grand Trezor/STM32 disclosures) showed voltage glitching bypassed STM32 RDP checks during boot to expose internal flash/SRAM seeds. ([source](https://sec-consult.com/blog/detail/secglitcher-part-1-reproducible-voltage-glitching-on-stm32-microcontrollers/))

### `FW-072` — esp32_hardware_timer_configuration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure an ESP32 hardware timer prescaler divider that exceeds a 16-bit integer (65,535) or an alarm max count that exceeds a 64-bit integer.
- **WHEN:** Calculating prescaler dividers and timer match counts from the 80 MHz base clock on ESP32 hardware timers.
- **WHY:** ESP32 timer hardware enforces a 16-bit prescaler and 64-bit counter; passing a divider or target count exceeding those register widths silently truncates or overflows the configuration, causing wildly wrong interrupt frequencies.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") notes each of the ESP32's four timers has a 16-bit prescaler and 64-bit counter on an 80 MHz base clock, warning to verify the divider fits 16 bits and the max count fits 64 bits. ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-112` — usb_capture_streaming (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a USB CDC virtual serial port for target control traffic concurrently with high-rate ADC trace streaming.
- **WHEN:** When running simultaneous UART target communications and continuous ADC sample capture over a shared USB capture device.
- **WHY:** USB CDC endpoints suffer bandwidth contention, buffering stalls, and dropped packets when competing with sustained bulk ADC transfers, causing intermittent timeouts and corrupted serial streams that dedicated vendor USB endpoints avoid.
- **PROOF:** tests/test_serial/README.md (test_cdc_stream, test_high_stress): notes "test_cdc_stream ... Tests the CDC interface while streaming ADC data. This one may fail" and references issue #565 for serial comms breaking during ongoing capture. ([source](https://github.com/newaetech/chipwhisperer/blob/develop/tests/test_serial/README.md))

### `FW-116` — inline_assembly_abi (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compile micro-ecc for ARM Thumb-1, high-optimization Thumb-2, or AVR without -fomit-frame-pointer and compiler optimizations enabled.
- **WHEN:** When building micro-ecc (uECC.c) with GCC inline assembly for AVR, ARM Thumb-1, or Thumb-2 at uECC_OPTIMIZATION_LEVEL >= 3.
- **WHY:** The hand-tuned multiprecision inline assembly exhausts the small general-purpose register file on Thumb and AVR unless the frame pointer is freed via -fomit-frame-pointer and register allocation runs with optimizations (-O1+); -O0 or frame-pointer retention triggers compile/ABI failure.
- **PROOF:** firmware/mcu/crypto/micro-ecc/README.md (Compilation Notes): requires -fomit-frame-pointer for Thumb-1 and ARM/Thumb-2 with uECC_OPTIMIZATION_LEVEL >= 3, and requires optimizations enabled for AVR. ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/mcu/crypto/micro-ecc/README.md))

### `FW-117` — fpga_side_channel_reproducibility (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an FPGA cryptographic bitstream rebuilt with a different Vivado version or implementation strategy preserves pre-characterized power/EM leakage locations.
- **WHEN:** When re-synthesizing FPGA side-channel targets (such as Cryptech ECC P-256) instead of flashing provided reference bitfiles.
- **WHY:** Even with identical RTL, differing synthesis passes, LUT packing, and place-and-route routing strategies redistribute dynamic switching capacitances and timing offsets, shifting where side-channel leakage manifests and breaking fixed-sample attack templates.
- **PROOF:** firmware/fpgas/ecc/README.md (Supported Platforms): "rebuilding (with a different Vivado version and/or implementation strategy) may cause the leakage to shift around a bit in a way that makes the sca204 notebooks not work out of the box". ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/fpgas/ecc/README.md))

### `FW-118` — fpga_crypto_mmio_registers (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER poll STATUS.ready for completion or write CONTROL.next=1 twice without clearing bit 1 on the Cryptech ecdsa256 FPGA core.
- **WHEN:** When driving the Cryptech ecdsa256 scalar base-point multiplier over its FMC register interface.
- **WHY:** STATUS[0] (ready) is hardwired to always read 1 for bus consistency regardless of whether Q = K * G is still running, so drivers must poll STATUS[1] (valid); additionally, multiplication triggers strictly on a 0-to-1 rising edge of CONTROL[1] (next), so a second run never starts unless CONTROL[1] is explicitly cleared first.
- **PROOF:** firmware/fpgas/cryptosrc/cryptech/ecdsa256/README.md (CONTROL, STATUS): "starts multiplication when the 'next' control bit changes from 0 to 1... must be cleared at first and then set to 1 again" and "the 'ready' control bit is simply hardwired to always read as 1." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/fpgas/cryptosrc/cryptech/ecdsa256/README.md))

## Tier A — Empirical Failure Modes & Postmortems (31)

### `FW-095` — dma_cache_coherency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call SCB_InvalidateDCache_by_Addr on a Cortex-M7 DMA receive buffer whose start address or byte size is not 32-byte aligned.
- **WHEN:** Using Write-Back L1 D-Cache alongside AXI/AHB DMA peripherals on ARM Cortex-M7 microcontrollers such as STM32F7/H7.
- **WHY:** Cortex-M7 cache invalidation rounds addresses down to 32-byte cache-line boundaries, silently discarding dirty CPU writes to adjacent variables, stack frames, or control blocks sharing the same 32-byte line without flushing them to RAM.
- **PROOF:** STMicroelectronics STM32H7/Cortex-M7 L1 cache coherency application notes document 32-byte cache-line truncation discarding dirty neighboring CPU variables during unaligned SCB_InvalidateDCache_by_Addr calls. ([source](https://community.st.com/stm32-mcus-products-25/sd-card-memory-corruption-due-to-overly-aggressive-cache-maintenance-83305))

### `FW-124` — debug_interface_fusing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow SWD/JTAG debug bus transactions to initialize or service memory reads before option-byte readout-protection latches fully settle.
- **WHEN:** Configuring reset-to-debug handshakes and option-byte loading state machines in microcontroller silicon and board-level boot sequences.
- **WHY:** Timing races during early debug attachment can slip unprotected memory reads into bus buffers before readout-protection gates assert across flash controllers.
- **PROOF:** Obermaier & Tatschner (USENIX WOOT 2017) identified custom SWD debug timing race conditions on STM32F0 devices that leaked protected flash bits into read buffers. ([source](https://www.aisec.fraunhofer.de/en/FirmwareProtection.html?source=techstories.org))

### `FW-096` — ota_cache_handoff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER verify an OTA payload only in RAM pre-flash or chain-load a newly written image on Cortex-M7 without cleaning and invalidating D-Cache and I-Cache.
- **WHEN:** Implementing A/B OTA image flashing and bootloader-to-application handoffs on cached ARM Cortex-M7 or similar MCUs.
- **WHY:** Write-back D-Cache lines or speculative prefetches let the bootloader hash stale RAM or jump into stale I-Cache opcodes from the prior slot, silently accepting corrupted flash bytes or executing mixed old/new instructions.
- **PROOF:** MCUboot Zephyr ARM Cortex-M7 chain-loading patches explicitly disable and invalidate I-Cache/D-Cache before jumping to newly programmed flash slots to eliminate stale cache execution and coherency mismatches. ([source](https://docs.mcuboot.com/release-notes.html))

### `FW-097` — spi_nor_brownout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER store active A/B OTA slot metadata in a single non-redundant flash sector or erase flash without hardware Brown-Out Reset above flash Vmin.
- **WHEN:** Updating bootloader swap trailers or embedded filesystems on SPI NOR/internal flash during peak radio current or battery droop.
- **WHY:** Flash sector erasure relies on high-voltage charge pumps; power droop mid-erase leaves floating-gate cells at indeterminate intermediate thresholds (half-erased garbage), corrupting single-sector boot flags and bricking recovery.
- **PROOF:** NXP LittleFS SPI NOR integration and power-loss resilience documentation requires dual-block copy-on-write metadata pairs and BOR guards because mid-erase power cuts leave SPI NOR sectors half-erased and unmountable. ([source](https://mcuxpresso.nxp.com/mcuxsdk/latest/middleware/littlefs/DESIGN.html))

### `FW-108` — x86_avx512_silicon_errata (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER emit EVEX-encoded three-operand VMOVLPS or VMOVHPS instructions in compilers or kernels targeting unpatched AMD Zen 4 (Genoa) processors.
- **WHEN:** Generating AVX-512VL SIMD code via compiler intrinsics or hand-written assembly for AMD Zen 4 server cores
- **WHY:** Three-operand EVEX VMOVLPS/VMOVHPS sequences (such as merging into distinct XMM destinations like xmm1 and xmm17) non-deterministically corrupt or zero out the destination vector register on affected Genoa steppings.
- **PROOF:** google/security-research pocs/cpus/errata/amd/genoa-lps-hps/README.md (AMD Zen 4 Family 0x19 Model 0x11 Stepping 0x01 Patch 0xa10113b EVEX VMOVLPS/VMOVHPS erratum) ([source](https://github.com/google/security-research/blob/master/pocs/cpus/errata/amd/genoa-lps-hps/README.md))

### `FW-113` — embedded_serial_protocols (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER transmit 250 to 255 bytes in a single SimpleSerial v2.1 COBS-encoded binary packet.
- **WHEN:** When packing binary command payloads into SimpleSerial v2.1 frames using the 8-bit dlen field.
- **WHY:** Although payload bytes are unrestricted binary values via COBS zero-elimination, dlen is explicitly restricted below 250 (max 249 bytes) so reserved framing/overhead markers do not collide with length encoding; sending 250+ bytes violates the frame parser.
- **PROOF:** firmware/mcu/simpleserial/README.rst (SimpleSerial v2.1): "All bytes in the packet may take any 8-bit binary value, except dlen, which is limited to less than 250. Therefore, only 249 bytes can be sent per packet." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/mcu/simpleserial/README.rst))

### `FW-025` — networking_protocol_commoditization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not build proprietary high-speed local area networking hardware differentiated on QoS guarantees to compete against an open, rapidly commoditizing standard like Ethernet.
- **WHEN:** Developing proprietary high-bandwidth LAN hardware (500 Mb/s FlowNet) targeting ATM, FDDI, and Fast Ethernet with QoS guarantees in the 1990s.
- **WHY:** Open-standard Gigabit Ethernet commoditized raw link bandwidth rapidly enough to render both ATM and proprietary QoS-differentiated LAN hardware economically obsolete before adoption.
- **PROOF:** Postmortem by [lisper] on FlowNet (early 1990s 500 Mb/s LAN startup) in HN thread 'Ask HN: Show your failed projects and share a lesson you learned'. ([source](https://news.ycombinator.com/item?id=29673707))

### `FW-054` — yocto_bitbake_explicit_rdepends (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT explicitly list shared library packages (such as libsystemd) in BitBake RDEPENDS_${PN} metadata.
- **WHEN:** When authoring Yocto/BitBake recipes for OpenBMC C/C++ binaries whose shared library linkage is inspected at package time.
- **WHY:** BitBake automatically scans compiled binaries to resolve runtime shared-library dependencies for images and SDKs; manual RDEPENDS entries rot as code dependencies evolve, silently pulling obsolete or unnecessary shared library packages into constrained BMC firmware images.
- **PROOF:** OpenBMC anti-patterns.md ("Explicit listing of shared library packages in RDEPENDS in bitbake metadata") documents legacy copy-pasted RDEPENDS_${PN} = "libsystemd" entries causing unnecessary shared libraries to bloat images after dependencies change. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-055` — systemd_env_live_patching (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use ExecStart=/usr/bin/env <binary> in systemd unit files as a PATH-shadowing workaround for live-patching read-only BMC filesystems.
- **WHEN:** When deploying or live-patching OpenBMC services and assets on a read-only root filesystem that has a writable persistent partition.
- **WHY:** Relying on /usr/bin/env PATH resolution to redirect /usr/bin/phosphor-hwmon to /usr/local/bin only enables patching standalone executables while leaving non-binary files, configs, and libraries on the read-only filesystem unpatchable, whereas mounting an overlayfs (/var/persist/usr over /usr) enables live patching any file without non-standard systemd ExecStart paths.
- **PROOF:** OpenBMC anti-patterns.md ("Use of /usr/bin/env in systemd service files") documents replacing /usr/bin/phosphor-hwmon via /usr/local/bin/phosphor-hwmon and prescribes overlayfs (/var/persist/usr -> /usr) with sed-based removal of /usr/bin/env. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-056` — fhs_daemon_in_path (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install long-running systemd-managed OpenBMC daemons into /usr/bin, /bin, /usr/sbin, or /sbin ($sbindir).
- **WHEN:** When packaging internal background daemons launched exclusively by systemd service units and never intended for direct user CLI invocation.
- **WHY:** Placing internal service daemons anywhere on ${PATH} exposes non-interactive daemon binaries directly in user shells and scripts, violating FHS/hier(7) semantics and making accidental or erroneous manual invocation likely instead of isolating them in /usr/libexec/<package>.
- **PROOF:** OpenBMC anti-patterns.md ("Incorrect placement of executables in /sbin, /usr/sbin or /bin, /usr/bin") cites hier(7) FHS definitions requiring internal-use-only daemons to reside in /usr/libexec/<package> rather than ${PATH}. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-057` — fhs_cli_in_sbin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install user-invoked OpenBMC CLI utilities into /sbin or /usr/sbin ($sbindir) in BitBake recipes, Makefiles, or configure scripts.
- **WHEN:** When packaging OpenBMC command-line tools intended for direct user execution on a BMC transitioning toward non-root user access.
- **WHY:** FHS reserves /usr/sbin for OS-installation system administration rather than managed-system BMC utilities; placing BMC user tools in sbin restricts visibility and execution under non-root accounts and breaks standard ${PATH} expectations instead of installing them in /usr/bin.
- **PROOF:** OpenBMC anti-patterns.md ("Incorrect placement of executables in /sbin, /usr/sbin or /bin, /usr/bin") documents early FHS misinterpretation in OpenBMC recipes and notes sbin is inappropriate as OpenBMC transitions to non-root access. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-058` — openbmc_swallow_unexpected_errors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER catch unexpected D-Bus exceptions or errno failures to only commit phosphor::logging::commit<InternalFailure>() and continue executing.
- **WHEN:** When an OpenBMC C++ daemon encounters an unhandled return code, errno value, or unexpected exception across D-Bus or system APIs without an explicit recovery contract.
- **WHY:** Continuing execution after an unexpected failure puts the daemon into corrupted or erratic state that degrades dependent BMC services, while emitting a generic InternalFailure log entry instead of propagating std::system_error or crashing suppresses the core dump and stack context required to diagnose and fix the defect.
- **PROOF:** OpenBMC anti-patterns.md ("Handling unexpected error codes and exceptions") cites catch (InternalFailure& e) { phosphor::logging::commit<InternalFailure>(); } as overused per the phosphor-logging README, depriving developers of core dumps and causing erratic service behavior. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-059` — openbmc_nonstandard_debug_logging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER emit daemon debug output via std::cout, printf, or fprintf or invent ad-hoc debug CLI flags (such as 0xff, -vv, or --vv) instead of journald debug level and -v/--verbose.
- **WHEN:** When instrumenting multi-process OpenBMC C++ daemons for cross-service troubleshooting and runtime debug verbosity control.
- **WHY:** Independent process stdio buffers (std::cout, printf, fprintf) flush at mismatched times before systemd-journald captures them, scrambling chronological event ordering across cooperating daemons, while incompatible per-daemon CLI flags block operators from enabling system-wide debug logging uniformly.
- **PROOF:** OpenBMC anti-patterns.md ("Non-standard debug application options and logging") documents incompatible flags (0xff, --vv, -vv, -v, --verbose) and stdout buffer-flush skew across applications captured by journald. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-060` — openbmc_dbus_raw_gpio_leak (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose raw hardware GPIOs directly as D-Bus interfaces for consumption by other OpenBMC applications.
- **WHEN:** When designing D-Bus APIs for platform control functions (such as host power-on sequences) currently wired through BMC GPIO pins.
- **WHY:** GPIOs are a board-level hardware implementation detail that newer platforms or design revisions often replace with non-GPIO mechanisms; exporting raw GPIOs onto D-Bus leaks physical wiring across multiple consumer daemons, creating tight cross-repo hardware coupling and breaking consumers when hardware signaling changes.
- **PROOF:** OpenBMC anti-patterns.md ("DBus interface representing GPIOs") cites three OpenBMC kernel lore mailing-list discussions (YV21cD3HOOGi7K2f, CAH2-KxBV9_0Dt79Quy0f4HkXXPdHfBw9FsG=4KwdWXBYNEA-ew, YtPrcDzaxXiM6vYJ) warning against leaking GPIO wiring onto D-Bus. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-062` — openbmc_lg2_message_regex_encoding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT embed ad-hoc KEY={VALUE} formatting inside lg2 MESSAGE strings for automated regex parsing when structured fields are already passed to lg2.
- **WHEN:** When logging structured diagnostic metadata via OpenBMC phosphor-logging lg2 APIs backed by systemd-journald.
- **WHY:** All key-value pairs passed to lg2 are natively stored as discrete, queryable systemd-journald structured fields even if omitted from MESSAGE; packing machine-parsed KEY={VAL} blobs into MESSAGE degrades human journalctl readability and couples tooling to brittle regexes over unstructured text.
- **PROOF:** OpenBMC anti-patterns.md ("Ill-defined data structuring in lg2 message strings") cites error("Error getting time, PATH={BMC_TIME_PATH} TIME INTERFACE={TIME_INTF} ERROR={ERR_EXCEP}", ...) vs phosphor-time-manager's structured lg2 usage. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-073` — mcu_nested_interrupts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enable or assume nested hardware interrupts (interrupts preempting other active ISRs) across microcontrollers without verifying chip-specific interrupt controller behavior.
- **WHEN:** Designing multi-interrupt firmware or porting interrupt handlers across different microcontroller architectures.
- **WHY:** Hardware interrupt nesting differs by MCU architecture—some chips serialize interrupts while others allow preemption—and enabling nested interrupts introduces complex reentrancy, priority inversion, and stack-overflow hazards inside ISRs.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") contrasts MCUs that allow only one hardware interrupt at a time with those allowing nested interrupts, calling nested interrupts "a whole bag of worms." ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-077` — pcb_shared_bus_resource_budgeting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design firmware polling or bus traffic around a single sensor or IC in isolation on a multi-chip PCB without budgeting shared communication bus bandwidth across all onboard devices.
- **WHEN:** Developing firmware for a circuit board containing multiple sensors and integrated circuits sharing communication buses alongside external links (Wi-Fi, BLE, cellular).
- **WHY:** Hyper-fixating on one peripheral's polling rate or bus transactions starves other chips sharing the same PCB buses and CPU time, causing missed sensor reads, resource starvation, and failures when integrating into the broader system.
- **PROOF:** hoff._world ("COMPLETE EMBEDDED SYSTEMS Roadmap - What Arduino Won't Teach You [part 1]") warns that on a PCB where multiple sensors and chips share communication buses, if you hyper-fixate on one component "you might starve the others of resources or polling." ([source](https://www.youtube.com/watch?v=Dzn0woX-WW0))

### `FW-085` — emfi_laser_localized_faults (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on global VCC brown-out and clock monitors to detect physical fault injection on high-assurance security silicon.
- **WHEN:** When designing or certifying HSMs, secure elements, or safety-critical crypto ASICs against laboratory fault-injection adversaries.
- **WHY:** EMFI coils and pulsed lasers induce localized eddy currents or photocurrents directly in targeted flip-flops or SRAM cells while global supply rails and clock trees remain within nominal thresholds.
- **PROOF:** Hardware security literature (JICS / CHES) shows localized EMFI and optical/laser fault injection alter internal SRAM and logic cells without triggering external pin-level monitors. ([source](https://jics.org.br/ojs/index.php/JICS/article/download/501/339/2338))

### `FW-091` — common_mode_software_faults (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model N-version diverse software channels as statistically independent failure probabilities (p^N) when allocating catastrophic hazard budgets across redundant flight computers.
- **WHEN:** Performing fault-tree or Markov safety allocations for multi-channel fly-by-wire software built from a common specification.
- **WHY:** Independent programming teams systematically misinterpret the exact same specification ambiguities, boundary conditions, and geometric edge cases, producing correlated common-mode bugs that trigger simultaneously across all N versions at rates orders of magnitude above p^N.
- **PROOF:** Knight & Leveson (1986, IEEE TSE) experimental evaluation of 27 independently written program versions across 1,000,000 test cases: coincident multi-version failures vastly exceeded statistical independence due to shared specification ambiguities and conceptual pitfalls. ([source](https://www.csc.kth.se/utbildning/kth/kurser/DA2210/vettig13/Seminarier/KnightLeveson.pdf))

### `FW-126` — fault_injection_resilience (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER store unencrypted cryptographic seeds solely in a general-purpose MCU whose core power rail can be directly crowbarred externally.
- **WHEN:** Designing physical custody hardware that relies on MCU internal flash without a dedicated secure element.
- **WHY:** External access to MCU VCAP/VDD decoupling nodes lets physical fault-injection rigs inject sub-microsecond voltage drops directly into core logic, corrupting boot-check execution.
- **PROOF:** Published hardware wallet extractions (SEC Consult / Kraken Security Labs / Joe Grand) bypassed general-purpose STM32 readout protection via precision power-rail voltage glitching. ([source](https://sec-consult.com/blog/detail/secglitcher-part-1-reproducible-voltage-glitching-on-stm32-microcontrollers/))

### `FW-061` — sdbusplus_long_inline_lambdas (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write inline lambdas of 10 or more lines inside Boost.Asio or sdbusplus::asio::connection::async_method_call callbacks instead of named functions with std::bind_front.
- **WHEN:** When implementing asynchronous D-Bus response handlers (such as dbus::utility::getSubTree) in OpenBMC C++ daemons.
- **WHY:** Long unnamed inline lambdas inside function scope lack symbol names for attaching debugger breakpoints or tracepoints, emit unreadable anonymous function signatures in logs, resist isolated unit testing, and produce inconsistent clang-format indentation that triggers merge conflicts across patchsets.
- **PROOF:** OpenBMC anti-patterns.md ("Very long lambda callbacks") documents dbus::utility::getSubTree and sdbusplus::asio::connection::async_method_call inline lambdas breaking debugging/tracepoints, clang-format patch application, and log readability, prescribing named handlers via std::bind_front. ([source](https://github.com/openbmc/docs/blob/master/anti-patterns.md))

### `FW-063` — mcu_clock_and_peripheral_bringup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT write or finalize I2C and hardware timer drivers before setting the microcontroller's final main system clock frequency (e.g., scaling from 1 MHz to 16 MHz).
- **WHEN:** During initial bare-metal microcontroller bring-up prior to implementing timing-sensitive peripheral drivers.
- **WHY:** Peripherals such as I2C and hardware timers derive their operating clocks from the main system clock, so altering the main clock frequency later invalidates timing dividers and breaks every dependent peripheral driver.
- **PROOF:** Artful Bytes ("Microcontroller Interrupts | Embedded System Project Series #17 [part 1]") explicitly changes the MCU clock from 1 MHz to 16 MHz before building the remaining drivers because peripherals like I2C and timers derive their own clocks from the main clock. ([source](https://www.youtube.com/watch?v=S-daLDfkoyY))

### `FW-066` — register_level_firmware_debugging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rule out single-register value mistakes during multi-day system-level debugging; audit exact register writes before assuming higher-level firmware logic is at fault.
- **WHEN:** Investigating stubborn, hard-to-reproduce system-level failures in low-level embedded firmware.
- **WHY:** In register-level firmware, a single wrong value written to one control or peripheral register can trigger subtle, seemingly unrelated system failures that burn days of debugging if low-level register state is not checked directly.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 2]") recounts spending days tracking down an elusive system-wide bug that was ultimately caused by a single incorrect value written to one hardware register. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))

### `FW-071` — rtos_hardware_timer_sampling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the RTOS tick timer for fixed-interval analog sampling when tighter timing precision than the OS tick is required; drive sampling with a dedicated hardware timer interrupt.
- **WHEN:** Implementing periodic analog/ADC sampling at deterministic intervals on an RTOS-based microcontroller such as an ESP32.
- **WHY:** The RTOS tick timer operates at coarse scheduler intervals subject to OS jitter, whereas a dedicated hardware timer interrupt derived from an 80 MHz clock with a prescaler delivers deterministic microsecond-accurate sampling intervals.
- **PROOF:** DigiKey ("Introduction to RTOS Part 9 - Hardware Interrupts") configures a dedicated ESP32 hardware timer interrupt on an 80 MHz base clock specifically to sample an analog value at a set interval with greater precision than the RTOS tick timer provides. ([source](https://www.youtube.com/watch?v=qsflCf6ahXU))

### `FW-078` — embedded_hardware_signal_debugging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on high-level OS-style debugger assumptions when troubleshooting embedded failures without explicitly tracing CPU code paths, data flow, and multi-chip electronic signaling.
- **WHEN:** Diagnosing cryptic, intermittent faults spanning microcontroller firmware and physical board-level hardware.
- **WHY:** Embedded failures arise at low level across multiple integrated circuits and physical electronic signals where debuggers offer far less visibility than full operating systems; without tracing execution and data flow across chips, root causes remain hidden.
- **PROOF:** hoff._world ("COMPLETE EMBEDDED SYSTEMS Roadmap - What Arduino Won't Teach You [part 1]") warns that embedded debug tools lack full-OS sophistication while failures span multiple chips and electronic signaling, requiring engineers to trace code paths and data flow across hardware. ([source](https://www.youtube.com/watch?v=Dzn0woX-WW0))

### `FW-111` — serial_uart_testing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER test XON/XOFF software flow control over a single-channel loopback without an out-of-band TX override.
- **WHEN:** When validating UART XOFF flow control on an FPGA or MCU target configured in pin-level loopback mode.
- **WHY:** Transmitting XOFF instructs the UART interface to halt TX; in a loopback topology where the host relies on the same TX path to transmit XON, disabling TX permanently prevents XON from ever being sent to un-stall the link.
- **PROOF:** tests/test_serial/README.md (test_sw_flow_control): "Limited test, as sending XOFF disables TX, so we can no longer send XON to turn this off." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/tests/test_serial/README.md))

### `FW-114` — 8bit_mcu_memory_constraints (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build cryptographic targets with SimpleSerial v1.1 (SS_VER_1_1) on memory-starved 8051 MCUs like the Nuvoton N76E003.
- **WHEN:** When compiling SDCC firmware for 8051 targets with tiny internal RAM/XRAM budgets running cryptographic routines.
- **WHY:** Counter-intuitively, the ostensibly simpler ASCII-encoded SimpleSerial v1.1 firmware exceeds the N76E003's memory model for crypto targets, whereas the binary COBS-based SS_VER_2_1 fits within the constrained RAM/ROM footprint.
- **PROOF:** firmware/mcu/numicro8051/README.md (Caveats): "Only SS_VER_2_1 is supported when using a crypto target. This is due to the N76E003 having a very small amount of memory, and the SS_VER_1_1 firmware won't fit the memory model for most targets." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/mcu/numicro8051/README.md))

### `FW-119` — vivado_fpga_build_configuration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select a Vivado design run in the pipelined AES project without manually updating the HALF_PIPE project setting.
- **WHEN:** When synthesizing different pipeline variants (HALF_PIPE 0, 1, 2, or 3) in Vivado for CW305 or CW312_A35 AES targets.
- **WHY:** In Vivado's project structure, HALF_PIPE is not bound to the design run properties; switching runs without manually changing HALF_PIPE under Project Manager settings silently builds the wrong pipeline architecture under the selected run's name.
- **PROOF:** firmware/fpgas/aes_pipelined/README.md (Implementation Notes): "the HALF_PIPE setting is not a property of the design run: when choosing a design run, you must also manually set the HALF_PIPE value (in 'settings', under the Project Manager tab)." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/fpgas/aes_pipelined/README.md))

### `FW-120` — fpga_board_variant_macros (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER define the A35 synthesis macro when building pipelined AES for the CW312T_A35 even though it uses an Artix-7 35T FPGA.
- **WHEN:** When configuring preprocessor defines across CW305_35t and CW312T_A35 targets in cw305_aes_pipelined.
- **WHY:** The A35 macro halves FIFO depths to accommodate CW305_35t BRAM constraints coupled with the CW305 parallel interface; defining it for the CW312T_A35 misconfigures its CW305/SS2 wrapper FIFO sizing despite sharing the XC7A35T silicon.
- **PROOF:** firmware/fpgas/aes_pipelined/README.md (Implementation Notes): "Additionally, A35 must be defined for the cw305_35t target (but not the CW312T_A35). This is used to halve the FIFO depths, to account for the reduced BRAM resources." ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/fpgas/aes_pipelined/README.md))

### `FW-121` — fpga_clocking_and_programming (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clock SimpleSerial FPGA AES targets away from 7.37 MHz or program Lattice iCE40 targets with use_fast_usb=True.
- **WHEN:** When bringing up Lattice iCE40 or Artix/Spartan SimpleSerial AES bitstreams over the CW308/CW312 HS2 clock pin.
- **WHY:** The FPGA UART divider hardcodes 38400 bps relative to a 7.37 MHz HS2 reference clock, so changing the clock frequency breaks UART baud timing; additionally, iCE40 SPI flash/FPGA programming via LatticeICE40 fails if fast USB transfer mode is enabled.
- **PROOF:** firmware/fpgas/aes/icestorm/README.md ("must be clocked at 7.37 MHz via the HS2 pin", "fpga.program(..., use_fast_usb=False)") and firmware/fpgas/aes/README.md ("fixed baud rate that is 38400 bps when the target is clocked at 7.37 MHz"). ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/fpgas/aes/icestorm/README.md))

### `FW-122` — side_channel_build_determinism (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER swap target arm-none-eabi-gcc compiler versions arbitrarily when reproducing side-channel or voltage/clock glitch attacks.
- **WHEN:** When compiling C crypto or password-check firmware for ARM targets across different host environments.
- **WHY:** Changing GCC versions alters instruction selection, register spilling, and loop alignment, which shifts cycle-accurate glitch offsets and changes Hamming-distance power leakage profiles, invalidating calibrated capture windows and glitch parameters.
- **PROOF:** docs/source/linux-install.rst (Required Packages): "The installer script downloads a specific version of the arm gcc compiler to minimize the effects of changing compilers on labs. You may want to get version 13.2 of arm-none-eabi-gcc". ([source](https://github.com/newaetech/chipwhisperer/blob/develop/docs/source/linux-install.rst))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `FW-064` — embedded_career_hardware_access (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept an embedded software engineering job assuming you will work on physical hardware or lab benches without confirming the role is not strictly simulator-only.
- **WHEN:** Evaluating embedded software engineering job offers in industrial, transit, or large-system domains.
- **WHY:** Many embedded teams isolate firmware engineers on hardware- and software-built simulations; developers can spend an entire tenure writing code against simulated targets without ever touching physical boards or observing live hardware behavior.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 1]") recounts working an embedded role for a train system where he never once accessed or saw the physical train or a blinking LED, working exclusively on hardware simulations. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))

### `FW-065` — embedded_career_job_eligibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT target US embedded software roles as a non-citizen or non-permanent-resident without screening for residency requirements, and DO NOT assume fully remote work is typical in embedded.
- **WHEN:** Job searching for embedded software engineering roles in the United States, especially early in a career.
- **WHY:** Embedded openings are much scarcer than general software jobs, many US positions tie to government work requiring citizenship or permanent residency, and physical hardware dependencies force the vast majority of roles to be on-site.
- **PROOF:** Greidi Ajalik ("Pros and Cons of Embedded Software Engineering [part 1]") explains he could not get an embedded role right after college before gaining residency due to US government-related job restrictions, and notes that most embedded positions are on-site. ([source](https://www.youtube.com/watch?v=dh46nqa9GWw))

### `FW-115` — dfu_bootloader_flashing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT flash raw compiled .bin firmware images directly to a QM DFU bootloader via dfu-util-qda.
- **WHEN:** When deploying updated application firmware over UART DFU to an Intel Quark Microcontroller bootloader.
- **WHY:** The bootloader's QFU/QFM parser requires target partition identifiers and optional Vendor/Product ID metadata headers; raw linker outputs lack this DFU envelope and are rejected or flashed to invalid offsets unless wrapped via qm_make_dfu.py.
- **PROOF:** firmware/mcu/intel_quark/boot_rom/tools/sysupdate/README.rst (qm_make_dfu): "the compiled binary needs to be converted to a QM (Quark Microcontroller) compatible DFU file before downloading to the device... using dfu-util-qda". ([source](https://github.com/newaetech/chipwhisperer/blob/develop/firmware/mcu/intel_quark/boot_rom/tools/sysupdate/README.rst))
