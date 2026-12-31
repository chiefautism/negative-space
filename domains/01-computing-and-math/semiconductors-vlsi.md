# Semiconductors, VLSI & ASIC Tape-Out (`133` constraints)

> CDC metastability, hold-time violations, antenna effect, electromigration & yield  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (95)

### `VLSI-008` — gpu_fault_modeling (`PRIMARY`)
- **DON'T:** Do NOT model GPU Silent Data Corruption or validate hardware resilience using single-bit-flip fault injection alone.
- **WHEN:** Building software fault injectors or evaluating architectural SDC resilience of production-class GPUs.
- **WHY:** More than 60% of GPU bit-flip SDC events are multi-bit flips; restricting fault models to single-bit flips systematically under-represents real error patterns and yields inaccurate resilience estimates.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") showed across >3M simulator hours of gate-level stuck-at fault injection on a production data-center GPU that single-bit flips constitute less than 40% of bit-flip SDC events. ([source](http://arxiv.org/abs/2605.04213v1))

### `VLSI-009` — hardware_fuzzing_architecture (`PRIMARY`)
- **DON'T:** Do NOT adopt hardware fuzzing on RTL/IC designs without resolving hardware-to-software model conversion efficiency, golden reference model (GRM) fidelity, and hardware-appropriate coverage metrics.
- **WHEN:** When deploying software-inspired hardware fuzzing across processors, SoCs, and third-party IPs during the IC design cycle.
- **WHY:** Inefficient conversion of hardware modules into software models bottlenecks execution throughput, while inadequate GRMs or misaligned coverage metrics impair bug-detection reliability across complex hardware designs.
- **PROOF:** "The Emergence of Hardware Fuzzing: A Critical Review of its Significance" (SoK) identifies inefficient conversion of hardware modules into software models, golden reference model (GRM) dependencies, coverage metric choices, and toolchain limits as primary obstacles undermining hardware fuzzing effectiveness and reliability. ([source](http://arxiv.org/abs/2403.12812v1))

### `VLSI-010` — hybrid_hardware_verification (`PRIMARY`)
- **DON'T:** Do NOT combine formal verification tools with a hardware fuzzer without explicit scheduling and target-selection heuristics.
- **WHEN:** When building formal-assisted processor fuzzing pipelines.
- **WHY:** Without scheduling and heuristic point selection, formal verification and fuzzing either under-utilize or over-utilize solver capacity on low-value states instead of unlocking the specific hard-to-reach design regions blocking fuzzer progress.
- **PROOF:** HyPFuzz ("HyPFuzz: Formal-Assisted Processor Fuzzing") required both a scheduling strategy to prevent under- or over-utilization of formal tools and fuzzers and heuristic target-point selection to reach 11.68x faster coverage and uncover two new CVEs across five open-source processors. ([source](http://arxiv.org/abs/2304.02485v3))

### `VLSI-011` — ic_design_verification (`PRIMARY`)
- **DON'T:** Do NOT rely exclusively on human-intervention-heavy dynamic and formal Design Verification (DV) late in the IC cycle for complex SoCs and third-party IPs.
- **WHEN:** When verifying complex processors, SoCs, and integrated third-party IPs during the IC design cycle.
- **WHY:** Traditional DV strategies fail to scale smoothly to intricate multi-IP designs and demand substantial manual effort, creating prolonged verification schedules and exposing silicon projects to costly re-engineering if bugs are found late.
- **PROOF:** "The Emergence of Hardware Fuzzing: A Critical Review of its Significance" documents that scalability limits and heavy human intervention in traditional dynamic and formal DV prolong verification durations for intricate processors, SoCs, and third-party IPs, risking high re-engineering costs without early automated bug detection. ([source](http://arxiv.org/abs/2403.12812v1))

### `VLSI-017` — on_chip_sca_fault_countermeasures (`PRIMARY`)
- **DON'T:** Do NOT implement fault-injection detection and power side-channel masking as separate, single-vector hardware countermeasures when securing FPGA/ASIC cryptographic circuits.
- **WHEN:** Adding circuit-level physical security primitives to constrained FPGA or ASIC designs (such as Xilinx Spartan-6 targets) facing both power SCA and fault/Trojan threats.
- **WHY:** Developing disjoint per-vector countermeasures incurs separate design and hardware costs without unified spatial-temporal visibility, whereas an integrated PRO grid simultaneously monitors on-chip power-network frequency anomalies across space/time and randomizes power draw to mask cipher execution at low cost.
- **PROOF:** In 'Programmable RO (PRO): A Multipurpose Countermeasure against Side-channel and Fault Injection Attack' (arXiv:2106.13784v1), a Xilinx Spartan-6 FPGA prototype demonstrates that a single on-chip grid of Programmable Ring Oscillators (PROs) detects EM fault injection, power glitches, and hardware Trojans in time and location via RO frequency monitoring while also injecting random frequency-switching power noise that significantly reduces cipher side-channel leakage. ([source](http://arxiv.org/abs/2106.13784v1))

### `VLSI-021` — processor_security_verification (`PRIMARY`)
- **DON'T:** Do NOT rely on standalone hardware fuzzing (or standalone formal verification) to find vulnerabilities in deep, hard-to-reach processor control- and data-flow logic.
- **WHEN:** When verifying security-critical control-flow and data-flow logic inside modern processors.
- **WHY:** Standalone hardware fuzzers fail to penetrate hard-to-reach processor design spaces, while standalone formal verification misses complex multi-step reachable states, leaving security-critical logic unverified until formal tools guide fuzzing into deep states.
- **PROOF:** In "HyPFuzz: Formal-Assisted Processor Fuzzing", evaluating five widely-used open-source processors showed HyPFuzz achieved 11.68x faster coverage than the latest processor fuzzer and uncovered three new vulnerabilities (yielding two new CVEs) missed by prior extensive fuzzing and formal verification. ([source](http://arxiv.org/abs/2304.02485v3))

### `VLSI-030` — tensor_core_reliability (`PRIMARY`)
- **DON'T:** Do NOT assume INT32 tensor-core accumulators used in quantized integer GPU GEMMs are protected by hardware parity or ECC.
- **WHEN:** Running quantized integer matrix multiplications (e.g., INT8 LLM inference) on GPU tensor cores.
- **WHY:** Because tensor-core INT32 accumulators lack both parity and ECC hardware, single or multi-bit transient faults produce silent numerical corruption without raising any hardware or CUDA error.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") explicitly documents that INT32 accumulators inside GPU tensor cores have neither parity nor ECC, causing transient datapath faults to return valid-format wrong integers with no interrupt. ([source](http://arxiv.org/abs/2609.19743v1))

### `VLSI-045` — speculative_execution_cache_leak (`PRIMARY`)
- **DON'T:** NEVER allow speculative execution or branch prediction to populate microarchitectural caches before architectural access checks resolve.
- **WHEN:** During out-of-order or speculative processor execution crossing privilege or bounds-check boundaries.
- **WHY:** Transient instructions fetch restricted data into shared CPU caches before mispredicted or faulted checks roll back architectural state, enabling cache-timing recovery.
- **PROOF:** CWE-1037 (CVE-2017-5715, CVE-2017-5753 Spectre; CVE-2017-5754 Meltdown) ([source](https://cwe.mitre.org/data/definitions/1037.html))

### `VLSI-046` — jtag_rom_boot_race (`PRIMARY`)
- **DON'T:** DO NOT leave physical debug or test interfaces such as JTAG enabled during early ROM code execution prior to access-control locking.
- **WHEN:** During SoC boot when immutable ROM loads or initializes cryptographic keys before debug authentication is enforced.
- **WHY:** An active unauthenticated debug port creates a timing window and race condition during ROM execution, letting physical probes halt cores and extract internal keys.
- **PROOF:** CWE-1191 (CVE-2019-18827 JTAG not disabled during ROM execution) ([source](https://cwe.mitre.org/data/definitions/1191.html))

### `VLSI-047` — silicon_lock_bit_reset_bypass (`PRIMARY`)
- **DON'T:** NEVER allow software writes or partial chip resets to clear sticky security lock bits without also resetting or scrubbing the protected registers.
- **WHEN:** When hardware registers or cryptographic engines rely on sticky lock bits to restrict read/write permissions after initialization.
- **WHY:** If a partial reset clears lock permissions while preserving register state or crypto contexts, subsequent unprivileged software can read or alter protected hardware assets.
- **PROOF:** CWE-1231 (CVE-2017-6283 chip reset clears RSA read/write lock permissions) ([source](https://cwe.mitre.org/data/definitions/1231.html))

### `VLSI-048` — hardware_lock_bit_coverage_gap (`PRIMARY`)
- **DON'T:** DO NOT enforce hardware write-protection via asynchronous interrupt handlers or partial lock bits that leave alternate control registers unprotected.
- **WHEN:** When protecting boot flash, BIOS, or critical SoC configuration registers with hardware lock bits.
- **WHY:** Relying on an interrupt handler to revert a write-enable bit opens a race window for unauthorized writes, and uncovered control paths bypass the lock completely.
- **PROOF:** CWE-1233 (CVE-2014-8273 BIOS write-enable race; CVE-2018-9085 unset flash lock bit; CVE-2025-61972 missing register lock protection) ([source](https://cwe.mitre.org/data/definitions/1233.html))

### `VLSI-049` — voltage_clock_glitch_efuse_bypass (`PRIMARY`)
- **DON'T:** NEVER omit on-die voltage and clock glitch detectors around secure boot sequencers and eFuse read-control logic.
- **WHEN:** On SoCs and microcontrollers enforcing secure boot or protecting secret eFuses against physical tampering.
- **WHY:** External power or clock impulses induce setup/hold timing violations that skip conditional branch checks in boot logic, unlocking debug shells and protected eFuse reads.
- **PROOF:** CWE-1247 (CVE-2019-17391 eFuse read via glitching; CVE-2021-33478 boot shell access via impulses) ([source](https://cwe.mitre.org/data/definitions/1247.html))

### `VLSI-050` — token_comparison_power_sidechannel (`PRIMARY`)
- **DON'T:** DO NOT implement security-token or MAC comparison circuits with data-dependent power profiles or unbounded verification retries.
- **WHEN:** In hardware authentication, CMAC verification, or debug-unlock logic exposed to physical power monitoring.
- **WHY:** Early-exit or value-dependent switching activity creates measurable current differences between valid and invalid bytes, allowing iterative recovery of the reference secret.
- **PROOF:** CWE-1255 (CVE-2020-12788 CMAC verification vulnerable to timing and power side-channel attacks) ([source](https://cwe.mitre.org/data/definitions/1255.html))

### `VLSI-051` — software_dvfs_rapl_sidechannel (`PRIMARY`)
- **DON'T:** NEVER expose unvalidated software interfaces to hardware voltage/frequency scaling or fine-grained energy telemetry counters.
- **WHEN:** When processors allow OS or local software access to DVFS voltage controls or power-reporting interfaces like RAPL.
- **WHY:** Software-induced undervolting triggers deterministic computation faults inside privileged enclaves, while fine-grained power telemetry leaks cryptographic secrets.
- **PROOF:** CWE-1256 (CVE-2019-11157 Plundervolt; CVE-2020-8694 and CVE-2020-8695 PLATYPUS RAPL leak) ([source](https://cwe.mitre.org/data/definitions/1256.html))

### `VLSI-052` — debug_entry_uncleared_crypto_state (`PRIMARY`)
- **DON'T:** NEVER transition a hardware accelerator or SoC into debug mode without hardware-enforced zeroization of keys and intermediate registers.
- **WHEN:** Whenever a chip or hardware accelerator transitions from secure cryptographic execution into a debug-accessible state.
- **WHY:** Residual key material and intermediate round states remain latched in internal SRAM or pipeline registers, allowing a connected debugger to read out protected secrets.
- **PROOF:** CWE-1258 (CVE-2021-33080 uncleared debug information in SSD memory accelerator) ([source](https://cwe.mitre.org/data/definitions/1258.html))

### `VLSI-053` — overlapping_memory_protection_ranges (`PRIMARY`)
- **DON'T:** DO NOT allow hardware address-decoder or register-window configurations to define overlapping protected and unprotected memory ranges.
- **WHEN:** In MMUs, memory protection units, remapping registers, and processor ring-isolation decoders.
- **WHY:** Overlapping base/limit decode regions create conflicting priority resolution in bus fabric, enabling lower-privilege rings or remapped devices to read or corrupt protected RAM.
- **PROOF:** CWE-1260 (CVE-2008-7096 remapping register overlap; REF-1100 ring 0 register window overlap into protected RAM) ([source](https://cwe.mitre.org/data/definitions/1260.html))

### `VLSI-054` — mmio_msr_missing_access_control (`PRIMARY`)
- **DON'T:** NEVER expose hardware MMIO or Model Specific Registers without privilege checks and safe error handling for invalid register writes.
- **WHEN:** Across memory-mapped hardware control interfaces, MSRs, and virtualized interrupt controllers.
- **WHY:** Unrestricted register interfaces let unprivileged software corrupt security state or elevate privileges, while unhandled invalid values trigger fatal hardware or host crashes.
- **PROOF:** CWE-1262 (CVE-2020-12446 MSR exposure; CVE-2014-2915 unrestricted debug registers; CVE-2021-3011 fatal error on invalid register write) ([source](https://cwe.mitre.org/data/definitions/1262.html))

### `VLSI-055` — control_data_channel_desync (`PRIMARY`)
- **DON'T:** NEVER allow hardware data-forwarding pipelines to propagate speculative loads ahead of asynchronous permission or fault-check completion.
- **WHEN:** In pipelined processor datapaths where memory-access control logic and data-forwarding channels operate out of lockstep.
- **WHY:** Control-data desynchronization lets protected data influence microarchitectural state such as the L1 data cache before the permission fault halts instruction retirement.
- **PROOF:** CWE-1264 (CVE-2017-5754 data cache disclosure via speculative control/data desynchronization) ([source](https://cwe.mitre.org/data/definitions/1264.html))

### `VLSI-056` — power_transition_uncleared_security_state (`PRIMARY`)
- **DON'T:** DO NOT transition across power-down or debug states without clearing volatile secrets and persisting mandatory security flags beforehand.
- **WHEN:** During SoC/RTL power-state transitions, brownouts, or debug-mode entries in security modules such as TPMs.
- **WHY:** Volatile secrets left behind leak across the boundary, while unpersisted security flags such as failed authorization counters reset across power loss, enabling brute-force resets.
- **PROOF:** CWE-1272 (CVE-2020-12926 TPM failed authorization flag not set across power loss) ([source](https://cwe.mitre.org/data/definitions/1272.html))

### `VLSI-057` — secure_boot_sram_bus_exposure (`PRIMARY`)
- **DON'T:** NEVER stage verified bootloader code from NVM into volatile SRAM without locking out all alternate bus masters and peripheral interfaces.
- **WHEN:** During secure-boot transfer and execution from on-chip or external volatile memory.
- **WHY:** Even if NVM signature verification succeeds, unprotected DMA engines or secondary interfaces can overwrite the volatile SRAM image post-check to hijack execution.
- **PROOF:** CWE-1274 (CVE-2019-2267 locked secure-boot volatile memory modified via alternate interfaces) ([source](https://cwe.mitre.org/data/definitions/1274.html))

### `VLSI-058` — masked_rom_sem_imaging_exposure (`PRIMARY`)
- **DON'T:** NEVER store cryptographic keys or static secrets in masked ROM or unshielded standard-cell netlist structures.
- **WHEN:** On ASICs and secure elements where an adversary can physically decapsulate the die.
- **WHY:** Masked ROM encodes bit patterns directly in physical diffusion or metal-via layers, making secrets directly visible under scanning electron microscopy compared to OTP memory.
- **PROOF:** CWE-1278 (IC imaging via scanning electron microscopy recovers secrets from masked ROM and circuit netlists) ([source](https://cwe.mitre.org/data/definitions/1278.html))

### `VLSI-059` — instruction_sequence_core_deadlock (`PRIMARY`)
- **DON'T:** DO NOT ship processor core decode or execution state machines without formal deadlock verification against arbitrary or invalid instruction sequences.
- **WHEN:** In CPU front-end decode, microcode, and pipeline interlock logic handling malformed or rare instruction combinations.
- **WHY:** Unverified interlock dependencies triggered by specific instruction encodings or sequences can stall pipeline arbitration permanently, hanging the processor until a hard reset.
- **PROOF:** CWE-1281 (CVE-2021-26339 AMD CPU core hang sequence; CVE-1999-1476 Intel Pentium invalid CMPXCHG8B deadlock) ([source](https://cwe.mitre.org/data/definitions/1281.html))

### `VLSI-060` — swd_init_flash_protection_race (`PRIMARY`)
- **DON'T:** NEVER sequence debug-port initialization ahead of non-volatile flash readout protection enforcement in silicon debug chains.
- **WHEN:** In microcontrollers and SoCs integrating Serial Wire Debug or multi-component debug chains with flash readout protection.
- **WHY:** If the debug interface becomes responsive before flash protection locks take effect, a race window allows crafted command sequences to dump protected firmware.
- **PROOF:** CWE-1296 (CVE-2017-18347 STM32F0 RDP Level 1 bypass via SWD initialization race condition) ([source](https://cwe.mitre.org/data/definitions/1296.html))

### `VLSI-061` — alternate_bus_access_bypass (`PRIMARY`)
- **DON'T:** NEVER enforce flash or register access controls solely on the primary Data Bus (DBUS) while leaving alternate buses or debug interfaces unguarded.
- **WHEN:** When a microcontroller or SoC exposes protected memory or registers across multiple paths such as DBUS, IBUS, Mini-PCIe DMA, or shadow registers.
- **WHY:** Blocking transactions only on the primary bus leaves secondary paths unmediated, letting an untrusted master read protected flash via IBUS or DMA directly into restricted memory.
- **PROOF:** CWE-1299 (CVE-2020-8004 flash read via IBUS despite DBUS block; CVE-2020-9285 unrestricted Mini-PCIe DMA; CVE-2022-38399 unprotected serial path) ([source](https://cwe.mitre.org/data/definitions/1299.html))

### `VLSI-062` — runtime_dft_debug_activation (`PRIMARY`)
- **DON'T:** NEVER leave DFT scan chains, error-injection hooks, or test/debug logic activatable during normal runtime operation in production silicon.
- **WHEN:** When a processor or SoC ships out of manufacturing test and transitions into untrusted runtime execution environments.
- **WHY:** Runtime-accessible debug modes bypass architectural privilege boundaries, enabling unprivileged code to read/write system secrets or inject bus transmission errors to alter execution.
- **PROOF:** CWE-1313 (CVE-2021-33150 and CVE-2021-0146: processor runtime activation of test/debug logic enabling privilege escalation) ([source](https://cwe.mitre.org/data/definitions/1313.html))

### `VLSI-063` — unprotected_sensor_scaling_registers (`PRIMARY`)
- **DON'T:** NEVER leave sensor calibration, scaling, or parametric configuration registers writable by untrusted or non-secure software.
- **WHEN:** When on-die thermal, power, or voltage sensors drive hardware fault-shutdown loops or trusted execution computations.
- **WHY:** Untrusted writes to scaling parameters distort sensor readings, inducing false fault shutdowns (DoS), suppressing thermal/power trip limits to damage silicon, or injecting computational faults into TEEs.
- **PROOF:** CWE-1314 (CVE-2017-8252: kernel fault injection into TrustZone computations on Snapdragon SoCs via unprotected parametric sensor values) ([source](https://cwe.mitre.org/data/definitions/1314.html))

### `VLSI-064` — fabric_address_map_overlap (`PRIMARY`)
- **DON'T:** NEVER allow programmable BARs or fabric address decoders to map unprotected address ranges overlapping with protected memory regions.
- **WHEN:** When configuring on-chip interconnect address maps or host-programmable base address registers (such as MCHBAR) alongside hardware security boundaries.
- **WHY:** Overlapping protected and unprotected ranges lets a bus transaction route to the unprotected alias or prevents hardware protection engines (like VT-d during SENTER) from enforcing isolation.
- **PROOF:** CWE-1316 (CVE-2009-4419: modifying MCHBAR to overlap an attacker-controlled region prevents SENTER from applying VT-d protection) ([source](https://cwe.mitre.org/data/definitions/1316.html))

### `VLSI-065` — unauthenticated_fabric_bridge (`PRIMARY`)
- **DON'T:** NEVER bridge transactions between IP blocks on an on-chip fabric without propagating and checking requester privilege and identity attributes.
- **WHEN:** When an AHB/AXI fabric bridge connects a lower-trust domain (such as a host interface) to a privileged subsystem like a BMC.
- **WHY:** Stripping or omitting privilege/identity checks at the bridge grants the downstream IP's full physical address space to upstream untrusted initiators for arbitrary memory reads and writes.
- **PROOF:** CWE-1317 (CVE-2019-6260: BMC AHB bridges allow unauthenticated arbitrary physical address space read/write access from the host) ([source](https://cwe.mitre.org/data/definitions/1317.html))

### `VLSI-066` — emfi_security_init_bypass (`PRIMARY`)
- **DON'T:** NEVER initialize memory-bus protection state from a single unprotected flash-to-register load without electromagnetic fault injection (EM-FI) countermeasures.
- **WHEN:** When a microcontroller or SoC boots and copies security configuration flags from non-volatile memory to configure bus access controls.
- **WHY:** An EM-FI pulse during the register initialization window corrupts the fetched protection state, causing the memory bus to initialize in an unprotected state with security checks disabled.
- **PROOF:** CWE-1319 (CVE-2020-27211: EM-FI during flash register load causes incorrect memory bus initialization, leaving the SoC unprotected) ([source](https://cwe.mitre.org/data/definitions/1319.html))

### `VLSI-067` — memory_circuit_data_remanence (`PRIMARY`)
- **DON'T:** NEVER rely on logical memory-clear or partial erase commands alone when deprovisioning memory circuits that held cryptographic keys or secrets.
- **WHEN:** When clearing SRAM, flash, or other hardware memory cells during key zeroization, context teardown, or device reset.
- **WHY:** Physical charge trapping, incomplete cell clearing, or unzeroed residual regions leave secrets physically readable in memory circuits after the erase operation completes.
- **PROOF:** CWE-1330 (Remanent Data Readable after Memory Erase; CVE-2019-8575: base station factory reset leaves previous WPA2 key and SSID recoverable) ([source](https://cwe.mitre.org/data/definitions/1330.html))

### `VLSI-068` — noc_shared_resource_isolation (`PRIMARY`)
- **DON'T:** NEVER share unpartitioned Network-on-Chip (NoC) buffers, links, or arbitration queues between trusted and untrusted IP agents.
- **WHEN:** When an SoC NoC multiplexes traffic from security-sensitive domains and untrusted workloads over common fabric resources.
- **WHY:** Contention for shared queues and fabric bandwidth creates deterministic timing side-channels to infer trusted traffic and allows untrusted agents to starve or DoS critical paths.
- **PROOF:** CWE-1331 (CVE-2021-33096: improper isolation of shared Network-on-Chip resources enables timing channels and denial of service) ([source](https://cwe.mitre.org/data/definitions/1331.html))

### `VLSI-069` — transient_microcode_assist_state (`PRIMARY`)
- **DON'T:** NEVER leave dirty microarchitectural buffer state uncleared across incorrect microcode assists or transient execution rollbacks.
- **WHEN:** When a speculative CPU pipeline triggers a fault, microcode assist, or load-value speculation that aborts and squashes architectural state.
- **WHY:** Unsanitized internal buffers persist after pipeline squash, letting transient dependent instructions sample stale values (e.g., via Load Value Injection) and leak them over a side-channel.
- **PROOF:** CWE-1342 (CVE-2020-0551: Load Value Injection via transient execution and uncleared microarchitectural state after microcode assists) ([source](https://cwe.mitre.org/data/definitions/1342.html))

### `VLSI-070` — transient_shared_cache_bypass (`PRIMARY`)
- **DON'T:** NEVER permit transient, non-architectural execution paths to bypass page-table or enclave privilege checks when reading shared caches like L1D.
- **WHEN:** When a processor executes speculatively past faulting loads, TSX aborts, or across user/kernel/enclave boundaries sharing L1D or fill buffers.
- **WHY:** Even though the faulting instruction never retires, transient dependent operations fetch restricted data from the shared cache and encode its value into microarchitectural cache-line state.
- **PROOF:** CWE-1421 (CVE-2017-5715 user-mode transient access to L1D kernel data; CVE-2018-3615 SGX enclave L1D leak; CVE-2019-1135 TSX Asynchronous Abort) ([source](https://cwe.mitre.org/data/definitions/1421.html))

### `VLSI-071` — shared_branch_predictor_poisoning (`PRIMARY`)
- **DON'T:** NEVER share branch target buffers, branch history, or return stack buffers unsafely across privilege, VM, or process isolation boundaries.
- **WHEN:** When untrusted code executes prior to a context switch, privilege transition, or prediction barrier on a speculative CPU.
- **WHY:** Trained or underflowed shared predictor state steers speculative control flow in the privileged domain toward attacker-chosen gadgets, leaking cross-boundary memory via covert channels.
- **PROOF:** CWE-1423 (CVE-2017-5754 Spectre v2 BTI; CVE-2022-0001 Branch History Injection; CVE-2022-29901 Retbleed RSB underflow) ([source](https://cwe.mitre.org/data/definitions/1423.html))

### `VLSI-072` — silent_hardware_integrity_drop (`PRIMARY`)
- **DON'T:** NEVER allow a hardware security interface to silently discard failed transactions without raising an immediate fault or error interrupt.
- **WHEN:** When a Root-of-Trust or memory-protection interface detects an integrity check failure or unauthorized operation.
- **WHY:** Silently dropping failed checks without signaling lets the host or downstream logic continue executing with corrupted or unverified data as if the check succeeded.
- **PROOF:** CWE-1429 ([REF-1468]: open-source silicon Root of Trust fails to report memory request integrity failures, continuing to process data) ([source](https://cwe.mitre.org/data/definitions/1429.html))

### `VLSI-073` — rtl_simulation_synthesis_mismatch (`PRIMARY`)
- **DON'T:** NEVER write non-synthesizable or synthesis-ambiguous HDL constructs in control, address-decode, or PC-update paths without gate-level equivalence verification.
- **WHEN:** When RTL written in Verilog or VHDL passes behavioral simulation and is lowered to a gate-level netlist by synthesis tools.
- **WHY:** Differences between simulator and synthesizer semantics alter address calculations, LSU debug-load returns, or program-counter updates in silicon, causing unintended memory access or control flow.
- **PROOF:** CWE-1461 (CVE-2025-51678 netlist address/coprocessor mismatch; CVE-2025-51677 incomplete LSU debug-load data; CVE-2025-51679 undefined PC updates) ([source](https://cwe.mitre.org/data/definitions/1461.html))

### `VLSI-074` — speculative_axi_write_propagation (`PRIMARY`)
- **DON'T:** NEVER speculatively propagate an AXI write request downstream before write data reception or completion timeouts are guaranteed on a shared bus.
- **WHEN:** When designing a multi-manager shared on-chip bus interconnect where an untrusted or buggy manager can stall write-data beats.
- **WHY:** Forwarding the write address phase without bounded write-data completion lets a single stalled manager occupy downstream subordinate channels and deadlock or stall the entire shared bus.
- **PROOF:** CWE-1476 ([REF-1586]: commercial AXI interconnect IPs allow a manager to stall the shared bus via uncompleted speculative write propagation) ([source](https://cwe.mitre.org/data/definitions/1476.html))

### `VLSI-077` — emc_shielding_grounding (`PRIMARY`)
- **DON'T:** DO NOT isolate a USB connector shield from ground or insert a resistor or capacitor between shield ground and circuit ground.
- **WHEN:** When terminating a USB connector shield on a PCB, especially when grouping I/O connectors in one zone with a single shield-to-logic ground connection.
- **WHY:** Shielding effectiveness demands the lowest possible impedance path to shunt common-mode noise; inserting a resistor or capacitor (or floating the shield) to prevent rare USB ground loops forces high-frequency noise through parasitic capacitance instead, radiating EMI into the environment and rendering the shield ineffective.
- **PROOF:** electronics.SE question "How to connect USB Connector shield?" (low-impedance single-point I/O ground tie vs RC-isolated shield radiating EMI) ([source](https://electronics.stackexchange.com/questions/4515/how-to-connect-usb-connector-shield))

### `VLSI-079` — signal_integrity_transmission_lines (`PRIMARY`)
- **DON'T:** DO NOT assume a PCB trace maintains its 50-ohm sqrt(L/C) characteristic impedance at low frequencies or high dielectric-loss frequencies, nor pick non-standard impedances like 167 ohms.
- **WHEN:** When modeling PCB trace impedance Z0 from per-unit-length R, L, C, and G across wide frequency ranges or selecting a target transmission-line impedance.
- **WHY:** The frequency-independent Z0 = sqrt(L/C) approximation holds only where R << j*omega*L and G -> 0: at low frequencies inductive reactance j*omega*L becomes small so line resistance R dominates, while at very high frequencies dielectric conductance loss G becomes significant; furthermore, choosing non-standard impedances like 167 ohms prevents sourcing compatible connectors.
- **PROOF:** electronics.SE question "How can PCB trace have 50 ohm impedance regardless of length and signal frequency?" (RLGC breakdown when R and G are non-negligible and lack of 167-ohm connectors) ([source](https://electronics.stackexchange.com/questions/75368/how-can-pcb-trace-have-50-ohm-impedance-regardless-of-length-and-signal-frequenc))

### `VLSI-080` — pcb_clock_emc_grounding (`PRIMARY`)
- **DON'T:** DO NOT connect microcontroller ground pins and crystal load-capacitor grounds directly into the main ground plane instead of a local single-point-tied net.
- **WHEN:** When routing a high-frequency crystal oscillator (e.g., 12 MHz) and its load capacitors for a microcontroller over a main PCB ground plane.
- **WHY:** Microcontroller return currents and crystal capacitor currents carry heavy high-frequency content; letting them flow across the main ground plane turns the plane into a center-fed patch antenna, whereas tying MCU ground pins and crystal cap grounds together on the top layer and joining the main ground plane at a single point confines the HF loops locally.
- **PROOF:** electronics.SE question "Competing PCB Crystal layout recommendations" (+40 layout critique showing 12 MHz crystal return currents turning a main ground plane into a center-fed patch antenna) ([source](https://electronics.stackexchange.com/questions/39136/competing-pcb-crystal-layout-recommendations))

### `VLSI-084` — pcb_stackup_signal_integrity (`PRIMARY`)
- **DON'T:** DO NOT assume only GND planes serve as high-frequency signal return paths or sacrifice thin signal-to-plane dielectric spacing to add a second GND plane.
- **WHEN:** When designing a 4-layer stack-up (such as Signal / GND / VCC / Signal) for controlled-impedance routing and low EMI.
- **WHY:** A high-speed signal routed over a solid reference plane returns over that plane even when its DC potential is VCC rather than GND; prioritizing extra GND planes over minimizing trace-to-plane height (such as 4-5 mil FR4 dielectric) degrades impedance control and increases radiation.
- **PROOF:** electronics.SE question "The best stack-up possible with a four-layer PCB?" (+68 answer explaining VCC reference-plane returns and prioritizing 4-5 mil trace-to-plane height) ([source](https://electronics.stackexchange.com/questions/41470/the-best-stack-up-possible-with-a-four-layer-pcb))

### `VLSI-085` — pcb_thermal_ampacity (`PRIMARY`)
- **DON'T:** DO NOT pick a PCB trace-width temperature-rise curve without subtracting maximum ambient temperature from the 105 C conductor ceiling.
- **WHEN:** When sizing copper trace widths for sustained current (e.g., 400 mA) via IPC ampacity nomographs inside elevated-ambient enclosures such as 80 C.
- **WHY:** Because copper conductor temperature must not exceed 105 C, an 80 C ambient leaves less than 25 C of allowable self-heating (105 C - 80 C), requiring the 20 C rise curve and wider traces; sizing from a higher delta-T curve pushes total trace temperature past the 105 C ceiling.
- **PROOF:** electronics.SE question "Standard PCB trace widths?" (+52 answer applying the IPC nomograph at 80 C ambient to cap allowable rise under 25 C via the 20 C curve) ([source](https://electronics.stackexchange.com/questions/5403/standard-pcb-trace-widths))

### `VLSI-088` — bga_packaging_thermal_cycling (`PRIMARY`)
- **DON'T:** NEVER rigidly couple a low-CTE silicon chip package to a higher-CTE PCB solely through uncompliant BGA solder balls across high power-cycling regimes.
- **WHEN:** When designing or selecting ball grid array (BGA) semiconductor packages for devices subject to repeated power-on heating and power-off cooling thermal cycles.
- **WHY:** Because the embedded silicon chip gives the chip package a lower coefficient of thermal expansion (CTE) than the host printed circuit board (PCB), repeated heating and cooling causes the package and PCB to expand at significantly different rates, wrenching the intervening solder balls out of shape and back until solder ball failure breaks electrical and mechanical connections and fails the device.
- **PROOF:** Tessera, Inc. v. Micron Technology, Inc. (E.D. Tex. Mar. 22, 2006), construing U.S. Patent Nos. 5,679,977, 5,852,326, 6,133,627, 6,433,419, and 6,465,893 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VLSI-089` — pcb_transmission_line_return_path (`PRIMARY`)
- **DON'T:** NEVER route a high-speed PCB trace as an isolated copper conductor without a continuous, closely coupled return copper path.
- **WHEN:** When laying out digital or high-speed signal traces on any multi-layer PCB stackup.
- **WHY:** A transmission line is formed by both the signal trace and its return copper; signal energy travels as electric and magnetic fields inside the dielectric space between them, so omitting or breaking the adjacent return path forces fields to spread and radiate.
- **PROOF:** Rick Hartley on Robert Feranec's PCB stackup session explaining how signal energy propagates as electric and magnetic fields in the dielectric bound to both the trace and return plane. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-090` — pcb_4layer_stackup_emi_coupling (`PRIMARY`)
- **DON'T:** NEVER put adjacent X and Y signal layers on Layer 1 and Layer 2 above a Layer 3 ground plane on a 4-layer PCB.
- **WHEN:** When choosing a 4-layer stackup for microcontroller or automotive boards that route power instead of using a dedicated power plane.
- **WHY:** Fields from Layer 1 signals travel all the way through Layer 2 to reach the Layer 3 ground reference, coupling energy directly into Layer 2 traces and generating common-mode currents across the outer layers that drive severe radiated EMI.
- **PROOF:** Rick Hartley consulting on US automotive microcontroller boards on Robert Feranec's channel, noting Sig-Sig-Gnd-Sig outer-layer stacking is a primary stackup cause of EMI failures. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-091` — pcb_crosstalk_emi_vs_signal_integrity (`PRIMARY`)
- **DON'T:** DO NOT assume orthogonal X/Y routing or clean digital IC noise margins protect a dual-signal-layer stackup from failing EMI compliance.
- **WHEN:** When routing perpendicular signal layers (e.g., X on Layer 1, Y on Layer 2) sharing a single reference ground plane on Layer 3.
- **WHY:** Digital ICs have noise margins requiring tens to hundreds of milliamps of coupled noise to cause a signal integrity failure, whereas radiated EMI limits fail with just a few microamps of common-mode energy coupled between the overlapping signal fields.
- **PROOF:** Rick Hartley explaining to Robert Feranec why perpendicular Layer 1/Layer 2 routing passes digital logic checks yet fails EMC testing due to microamp-level common-mode coupling. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-092` — pcb_coplanar_ground_via_stitching (`PRIMARY`)
- **DON'T:** DO NOT tie coplanar ground guard traces or copper pours on a signal layer to the ground plane only at both ends; stitch them with ground vias at least every 1/10 wavelength of the maximum signal harmonic.
- **WHEN:** When adding coplanar ground traces or ground pours alongside outer-layer signals to contain fields on a compromised stackup.
- **WHY:** Ground traces or pours connected only at their ends allow resonances to develop inside the dielectric space at harmonic frequencies, turning the guard copper into a radiating structure instead of containing the fields.
- **PROOF:** Rick Hartley citing Eric Bogatin's Altium Live presentation and Dan Baker's (NXP) automotive board redesign on Robert Feranec's stackup talk. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-094` — pcb_external_cable_half_wave_radiation (`PRIMARY`)
- **DON'T:** NEVER allow traces exposed to inter-layer common-mode coupling to exit directly onto external cables without return-path isolation.
- **WHEN:** When routing off-board connector traces on a PCB whose attached cable length approaches a half-wavelength of switching harmonics (e.g., 6 inches / 150 mm at 1 GHz).
- **WHY:** Even microamps of common-mode energy picked up between coupled signal layers travel out onto the attached cable, where a half-wavelength match (150 mm at 1 GHz) creates a standing wave that turns the entire cable into a resonant radiating antenna.
- **PROOF:** Rick Hartley demonstrating to Robert Feranec how common-mode energy coupled onto Layer 2 exits to a 6-inch (150 mm) cable and radiates as a half-wave standing-wave antenna at 1 GHz. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-095` — pcb_rise_time_harmonic_bandwidth (`PRIMARY`)
- **DON'T:** NEVER estimate a PCB's highest harmonic frequency or EMI risk from its clock rate (such as 10 MHz) instead of checking the IC's edge rise/fall time in IBIS or SPICE models.
- **WHEN:** When determining via-stitching spacing, stackup shielding needs, or cable resonance frequencies for low-clock-rate digital designs.
- **WHY:** Fast silicon edge rates dictate harmonic content regardless of clock frequency; a 500 ps rise/fall time found in an IBIS or SPICE model injects 1 GHz harmonic energy into every switching signal even when the clock runs at only 10 MHz.
- **PROOF:** Rick Hartley recounting consulting cases to Robert Feranec where '10 MHz' boards failed 1 GHz EMI because IBIS/SPICE models revealed 500 ps rise times. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-096` — pcb_via_transition_return_via (`PRIMARY`)
- **DON'T:** NEVER route a signal via from an outer unshielded layer to another signal layer across a ground plane (e.g., Layer 1 to Layer 2 or Layer 4 across Layer 3 ground) without placing an adjacent ground via.
- **WHEN:** When changing signal layers with a via in a stackup where the two signal layers do not enclose and share the same single adjacent reference plane.
- **WHY:** Unlike a Layer 2-to-4 transition straddling a Layer 3 ground plane where fields follow the plane opening cleanly, transitioning from Layer 1 without an adjacent ground via forces electric and magnetic fields to spread through the dielectric, creating common-mode energy.
- **PROOF:** Rick Hartley comparing Layer 2-to-4 transitions against Layer 1-to-2/4 via transitions on Robert Feranec's stackup deep dive. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-098` — pcb_prepreg_dk_weave_variation (`PRIMARY`)
- **DON'T:** DO NOT assume a single generic FR-4 dielectric constant (Dk) across all layers or ignore glass-weave style, routing direction, and frequency in impedance calculations.
- **WHEN:** When modeling controlled-impedance microstrip or stripline traces across multi-layer PCB prepregs and cores.
- **WHY:** Different prepreg glass weaves exhibit substantially different nominal Dk values (e.g., 4.25 for type 2116 vs 4.6 for type 7628) and shift further with signal frequency and routing orientation relative to the weave, pulling real trace impedance off target.
- **PROOF:** Phil's Lab (Video #56) comparing prepreg 2116 (nominal Dk 4.25) vs 7628 (nominal Dk 4.6) and noting weave, routing-direction, and frequency dependencies. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-099` — pcb_inner_copper_weight_ampacity (`PRIMARY`)
- **DON'T:** DO NOT specify heavy copper above 1 oz on inner PCB layers or size traces assuming 1 oz ampacity when inner layers default to 0.5 oz foil.
- **WHEN:** When selecting copper weights and trace widths for power distribution on multi-layer PCBs.
- **WHY:** Standard fabrication limits inner layers to about 1 oz max and defaults them to 0.5 oz; halving copper thickness from 1 oz to 0.5 oz cuts a 1 mm trace's current rating at a 20 C temperature rise from 3.2 A down to 1.9 A, risking overheating or unmanufacturable inner layers.
- **PROOF:** Phil's Lab (Video #56) calculating 20 C-rise current capacity for a 1 mm trace (1.9 A at 0.5 oz vs 3.2 A at 1 oz) and noting inner-layer 1 oz max fabrication limits. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-104` — pcb_return_current_path (`PRIMARY`)
- **DON'T:** DO NOT assume AC return currents above a couple of kilohertz take the shortest straight-line geometric path across a ground plane instead of tracking directly underneath the forward signal trace.
- **WHEN:** When routing signals or designing ground planes for circuits operating at AC frequencies from a couple of kilohertz upward.
- **WHY:** At AC frequencies above a few kilohertz, return current concentrates directly beneath the forward trace on the adjacent reference plane rather than taking the shortest point-to-point path; obstructing or splitting the plane under the trace forces large loop areas that ruin signal integrity and radiate EMI.
- **PROOF:** Phil's Lab #56 (PCB Stack-Up and Build-Up), golden rule on AC return current behavior starting around a couple of kilohertz vs. DC shortest-path intuition. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-106` — pcb_dielectric_energy_propagation (`PRIMARY`)
- **DON'T:** DO NOT treat PCB signal propagation as copper-only conduction while neglecting the dielectric core and prepreg space between the signal trace and its reference plane.
- **WHEN:** Selecting PCB build-up core/prepreg thicknesses and pairing signal layers with reference planes for controlled-impedance or high-speed routing.
- **WHY:** Because electromagnetic signal energy actually propagates in the dielectric space between the signal copper and its reference copper, inconsistent dielectric thicknesses or missing adjacent reference planes directly alter wave propagation, impedance, and EMI containment.
- **PROOF:** Phil's Lab #56 (PCB Stack-Up and Build-Up), noting that signal energy flows in the dielectric space between the copper layers while referencing manufacturer core/prepreg build-up specs. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-107` — pcb_stitching_via_layer_transition (`PRIMARY`)
- **DON'T:** NEVER transition a high-frequency or critical signal trace between PCB layers that use different ground reference planes (such as top layer L1 referenced to L2 GND down to bottom layer L12 referenced to L11 GND) without placing a ground stitching via nearby.
- **WHEN:** Routing a signal across a layer-changing via whose source layer and destination layer reference different ground planes in a multi-layer stack-up.
- **WHY:** Without a local stitching via bridging the two ground planes, the return current flowing directly beneath the trace on the initial ground plane has no vertical transition path and spreads widely across the entire ground plane, losing controlled return impedance.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), Keysight ADS 1 MHz AC current density simulation on a 12-layer board comparing 0 stitching vias vs. 1 stitching via near the L1-to-L12 transition. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-108` — pcb_stitching_via_placement_distance (`PRIMARY`)
- **DON'T:** DO NOT place a ground stitching via far away (such as mid-board distant from the signal via) from the layer transition where a signal changes reference planes.
- **WHEN:** Positioning ground stitching vias to support a signal via transitioning between layers with separate ground reference planes.
- **WHY:** The AC return current flows under the signal trace up to the transition and then detours laterally across the plane to reach the distant ground via before switching planes, enlarging the current loop and dispersing return current away from the trace.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), Keysight ADS simulation moving the single ground stitching via from right beside the signal via to the middle of the board. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-110` — pcb_multi_plane_return_current (`PRIMARY`)
- **DON'T:** DO NOT assume high-frequency return current is confined solely to the single nearest adjacent ground plane when multiple ground planes exist underneath a signal layer.
- **WHEN:** Routing high-current or critical signals on a multi-layer stack-up with multiple ground planes (e.g., L2 and L4) below the trace, even without changing the primary reference plane.
- **WHY:** Even when a signal stays on L1 and L3 sharing L2 as its primary reference plane, Keysight ADS current-density results show non-zero return current also coupling onto the deeper L4 ground plane, leaving secondary return paths unmanaged if L2 and L4 are never stitched.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), Keysight ADS simulation of L1-to-L3 routing over L2 GND showing unexpected return current density also flowing on the deeper L4 ground plane. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-111` — pcb_via_fencing_return_confinement (`PRIMARY`)
- **DON'T:** DO NOT expect adding a cluster of extra stitching vias solely at a single layer-change point (e.g., 6 vias instead of 1) to eliminate all plane-wide return-current spreading for ultra-critical traces; pair flanking ground tracks with dense ground vias along the path instead.
- **WHEN:** Designing ultra-critical signal routes that require near-total confinement of return currents without leakage into surrounding ground plane areas.
- **WHY:** Adding 6 vias purely at the transition gives only marginal improvement over 1 via; without co-routed ground tracks and dense ground vias flanking the signal trace, residual return currents still diffuse outward across the ground planes.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), Keysight ADS comparison showing 6 stitching vias at the transition differed only slightly from 1 via, whereas flanking ground tracks + dense ground vias virtually eliminated off-track plane currents. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-113` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** DO NOT leave asynchronous clock domain crossings unconstrained as synchronous in static timing analysis without an explicit set_clock_groups -asynchronous constraint
- **WHEN:** When two flip-flops communicate across clock domains from independent sources or different frequencies with no fixed phase relationship
- **WHY:** Because launch and capture clock edge arrivals drift non-deterministically from cycle to cycle, an edge pair will eventually have near-zero margin; since STA always checks the most restrictive edge pair, unconstrained asynchronous crossings flood reports with false violations and waste tool effort.
- **PROOF:** Maharshi Sanand Yadav T ("Asynchronous Clocks & Exclusive Signals in VLSI | Logically vs Physically Exclusive Explained") demonstrating two domains C1 and C2 with F1->F2 crossing flooding STA with impossible edge-pair timing checks unless explicitly constrained as asynchronous. ([source](https://www.youtube.com/watch?v=58THohSdab8))

### `VLSI-114` — cdc_metastability_synchronization (`PRIMARY`)
- **DON'T:** NEVER route data directly from a launch flip-flop in one asynchronous clock domain to a capture flip-flop in another without a multi-flop synchronizer chain
- **WHEN:** When transferring signals across two clock domains (e.g., C1 to C2) that share no deterministic phase relationship
- **WHY:** If the capture flip-flop input transitions too close to its active clock edge, the flop enters metastability and takes an unpredictable time to settle to a valid 0 or 1, corrupting downstream captured data regardless of timing constraints.
- **PROOF:** Maharshi Sanand Yadav T ("Asynchronous Clocks & Exclusive Signals in VLSI | Logically vs Physically Exclusive Explained", Figure 7.1) showing flip-flop F1 (C1) feeding F2 (C2) entering metastability unless a two-flop synchronizer chain is placed between them. ([source](https://www.youtube.com/watch?v=58THohSdab8))

### `VLSI-115` — clock_tree_mux_exclusivity (`PRIMARY`)
- **DON'T:** NEVER allow two clocks (such as generated clocks GC1 and GC2) to coexist simultaneously on the same physical net without declaring them -physically_exclusive
- **WHEN:** When two clocks derived from different sources converge onto a single shared wire or flip-flop clock pin (such as a 2:1 clock mux output)
- **WHY:** Driving the same physical wire with two clocks simultaneously creates a clocking conflict where the receiving flip-flop faces two competing clock waveforms unless the paths are mux-selected and constrained as physically exclusive.
- **PROOF:** Maharshi Sanand Yadav T ("Asynchronous Clocks & Exclusive Signals in VLSI | Logically vs Physically Exclusive Explained") analyzing generated clocks GC1 and GC2 at the output of a 2:1 clock multiplexer feeding flip-flop F1. ([source](https://www.youtube.com/watch?v=58THohSdab8))

### `VLSI-116` — sta_crosstalk_signal_integrity (`PRIMARY`)
- **DON'T:** DO NOT declare separate clocks routed on parallel physical nets as -physically_exclusive instead of -logically_exclusive
- **WHEN:** When two clocks (e.g., C1 and C2) drive non-interacting logic sets with no connecting data paths, yet both clock wires run physically in parallel on silicon
- **WHY:** Marking parallel clocks as -physically_exclusive tells STA they never coexist electrically and disables cross-talk analysis completely, silently hiding real aggressor-victim capacitive coupling noise that degrades setup and hold margins on neighboring nets.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") contrasting parallel clocks C1 and C2 (requiring -logically_exclusive so cross-talk is checked) against mux-shared GC1 and GC2. ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-119` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** NEVER place clocks that are asynchronous or mutually exclusive to one another inside the same -group list in a set_clock_groups command
- **WHEN:** When grouping multiple clocks (e.g., clk1–clk3 and clk4–clk6) under a single set_clock_groups -asynchronous or exclusive constraint
- **WHY:** set_clock_groups applies the asynchronous or exclusive relationship only BETWEEN distinct -group flags and assumes no independence WITHIN a single -group; placing mutually asynchronous clocks inside one -group leaves STA treating them as synchronous to each other.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") demonstrating `-group [get_clocks clk1 clk2 clk3] -group [get_clocks clk4 clk5 clk6]` and warning that no exclusivity is assumed among clocks within the same group. ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-120` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** DO NOT apply -physically_exclusive set_clock_groups directly to upstream root clocks when exclusivity only holds downstream of a clock mux
- **WHEN:** When root clocks C1 and C2 drive other logic or run in parallel elsewhere in the chip before converging onto a local 2:1 multiplexer
- **WHY:** Applying exclusivity directly to root clocks C1 and C2 suppresses timing and/or cross-talk verification across the entire design wherever C1 and C2 interact outside the mux, instead of scoping exclusivity locally to generated clocks GC1 and GC2 at the mux output.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") warning practitioners to "use generated clocks for local exclusivity to avoid impacting other parts of the design." ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-121` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** NEVER define a second create_generated_clock on a shared multiplexer output pin without passing the -add switch
- **WHEN:** When attaching multiple generated clocks (e.g., GC1 from mux1/A and GC2 from mux1/B) onto the same 2:1 mux output pin (mux1/Z)
- **WHY:** Omitting -add on the second create_generated_clock causes synthesis and STA tools to overwrite the first generated clock on that pin instead of co-attaching both, silently dropping one clock mode from timing and exclusivity analysis.
- **PROOF:** Maharshi Sanand Yadav T ("Asynchronous Clocks & Exclusive Signals in VLSI | Logically vs Physically Exclusive Explained") demonstrating GC1 on `[get_pins mux1/Z]` followed by GC2 on `[get_pins mux1/Z]` requiring `-add` for multiple generated clocks on one net. ([source](https://www.youtube.com/watch?v=58THohSdab8))

### `VLSI-124` — sdc_physically_exclusive_clocks (`PRIMARY`)
- **DON'T:** NEVER apply two generated clocks onto the same physical net simultaneously without declaring them as physically exclusive in SDC constraints.
- **WHEN:** When two generated clocks (e.g., GC1 and GC2 derived from muxed parent clocks C1 and C2) share the single output wire of a 2:1 clock multiplexer.
- **WHY:** Driving the same physical wire with two different clocks creates an electrical and tool-level conflict where downstream flip-flops face a dilemma over which clock edge to capture, even when parent clocks C1 and C2 are logically exclusive.
- **PROOF:** Maharshi Sanand Yadav T on SDC constraints: applying generated clocks GC1 and GC2 simultaneously onto the single output net of a 2:1 multiplexer causes a clock conflict at the downstream flip-flop unless constrained as physically exclusive. ([source](https://www.youtube.com/watch?v=OCCIt5O8OS8))

### `VLSI-127` — sta_asynchronous_clock_groups (`PRIMARY`)
- **DON'T:** NEVER leave asynchronous clocks without an explicit asynchronous clock-group SDC constraint during synthesis and Static Timing Analysis.
- **WHEN:** When two clock domains (C1 and C2) originate from independent clock sources or have no fixed, deterministic phase relationship.
- **WHY:** Relative launch and capture edge arrivals drift every cycle until an edge pair has near-zero margin; because STA always checks the most restrictive edge pair, omitting asynchronous clock-group constraints creates impossible timing requirements that flood STA with false violations and waste implementation effort.
- **PROOF:** Maharshi Sanand Yadav T on asynchronous clocks in SDC/STA: leaving C1 and C2 unconstrained causes STA to evaluate the most restrictive non-deterministic edge pair and flood analysis with false violations until an explicit asynchronous clock-group constraint is set. ([source](https://www.youtube.com/watch?v=dS5_WyWNzxY))

### `VLSI-128` — fpga_sta_signoff_discipline (`PRIMARY`)
- **DON'T:** NEVER sign off on an FPGA build that still reports even 1 to 10 place-and-route timing errors just because it appears to work on a lab bench.
- **WHEN:** When evaluating FPGA place-and-route timing reports after testing a bitstream that seems to run normally at room temperature on a bench.
- **WHY:** Place-and-route timing analysis checks setup and hold margins across worst-case temperature and voltage extremes; a design with negative slack can run cleanly at nominal bench conditions and then fail intermittently when temperature or supply voltage shifts.
- **PROOF:** nandland (Russell Merrick) on FPGA place-and-route timing errors: stressing designs across worst-case temperature and voltage corners means even 1-10 timing errors make reliability unguaranteed despite working on a lab bench. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-130` — fpga_datapath_pipelining (`PRIMARY`)
- **DON'T:** NEVER chain multi-step arithmetic operations like division, addition, and multiplication in a single-cycle Verilog assignment on high-speed FPGA paths.
- **WHEN:** When writing synchronous RTL math expressions on 8-bit+ buses targeting 100 MHz (10 ns clock period) or faster FPGA place-and-route constraints.
- **WHY:** A single-line chained arithmetic expression expands into 100+ lookup tables (LUTs) and routing wires; cumulative LUT plus interconnect propagation delay exceeds the clock period and produces negative slack until broken across intermediate pipeline registers.
- **PROOF:** nandland (Russell Merrick) live iCEcube2 demo on a Lattice Go Board: computing `(r0_data / 3 + 1) * 5` in one cycle synthesized ~100+ LUTs and failed 100 MHz timing at 89 MHz, whereas pipelining into 3 registered stages reached 110 MHz with 981 ps positive slack. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-001` — clock_domain_crossing (`ENCYC`)
- **DON'T:** NEVER connect a single-bit or multi-bit signal directly from one clock domain to another without synchronizing it to the destination clock domain.
- **WHEN:** Digital multi-clock ASIC/SoC subsystems transferring single-bit control or multi-bit signal groups between different or asynchronous clock domains.
- **WHY:** Direct unsynchronized crossings cause setup/hold conflicts in destination registers, generating metastability or combinational glitches that corrupt captured values.
- **PROOF:** Clock domain crossing (CDC) glitches and metastability causing corrupted state/data reception in the destination clock domain. ([source](https://en.wikipedia.org/wiki/Clock_domain_crossing))

### `VLSI-002` — clock_domain_crossing (`ENCYC`)
- **DON'T:** NEVER feed asynchronous external inputs or cross-clock signals directly into synchronous combinational logic without a synchronizer (or self-timed arbiter).
- **WHEN:** Synchronous systems sampling asynchronous inputs or systems spanning multiple independent clock domains.
- **WHY:** Metastability is inherent across independent clock boundaries; without a synchronizer to bound synchronization-failure probability (or an arbiter that stalls until resolution), intermediate logic levels propagate failures.
- **PROOF:** Unbounded metastable state resolution causing system failures and logic glitches across asynchronous boundaries. ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `VLSI-003` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER operate MOS transistors in channel electric-field regimes that accelerate electrons or holes past the gate-dielectric interface potential barrier without hot-carrier aging margining.
- **WHEN:** Solid-state MOS transistors where channel electric fields raise electron or hole kinetic energy enough to break interface states at the gate dielectric.
- **WHY:** Energetic carriers surmount the interface barrier, break interface states, and become trapped in the gate dielectric, permanently altering transistor switching characteristics.
- **PROOF:** Hot-carrier injection (HCI) permanently shifting MOSFET switching characteristics via trapped dielectric charge. ([source](https://en.wikipedia.org/wiki/Hot-carrier_injection))

### `VLSI-004` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER clock-gate pMOS-heavy low-power logic to a complete static stop for extended intervals without NBTI wake-up guardbands (switch to a low-frequency clock instead).
- **WHEN:** Portable or low-power CMOS designs using full clock gating under sustained negative gate-to-source bias on pMOS transistors.
- **WHY:** Halting switching prevents the millisecond-to-hour dissipation of positive charges trapped at the oxide-semiconductor boundary, rapidly increasing Vth and reducing drain current/transconductance so the block fails when the clock resumes.
- **PROOF:** Clock-gating-accelerated Negative-Bias Temperature Instability (NBTI) causing circuit failure upon clock re-enable. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-005` — dram_physical_security (`ENCYC`)
- **DON'T:** NEVER rely on physical row isolation in high-density DRAM when software can rapidly activate the same rows without hardware Rowhammer mitigation.
- **WHEN:** High-cell-density modern DRAM modules subjected to specially crafted memory access patterns that rapidly and repeatedly activate identical memory rows.
- **WHY:** Close physical proximity in high-density DRAM causes electrical interaction and charge leakage from repeatedly activated rows into adjacent unaddressed rows, flipping stored bits and breaking memory isolation.
- **PROOF:** Rowhammer charge-leakage bit flips in unaddressed neighboring DRAM rows enabling privilege-escalation exploits. ([source](https://en.wikipedia.org/wiki/Row_hammer))

### `VLSI-006` — esd_protection (`ENCYC`)
- **DON'T:** DO NOT handle unshielded solid-state electronics or ICs outside an Electrostatic Protective Area (EPA) or assume ESD did not occur merely because no visible spark or audible snap was observed.
- **WHEN:** Assembly, handling, or transport of integrated circuits and solid-state components near charged objects or dielectrics.
- **WHY:** Visible electric sparks in air require field strengths above approximately 4 million V/m, whereas sub-visible, inaudible ESD events still expose ICs to high voltages that permanently damage solid-state devices.
- **PROOF:** Sub-visible Electrostatic Discharge (ESD) permanent solid-state IC damage below the ~4 million V/m visible air-spark threshold. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `VLSI-007` — esd_protection (`ENCYC`)
- **DON'T:** NEVER permit highly charging materials, ungrounded human workers, or uncontrolled humidity inside IC handling areas, and DO NOT qualify IC ESD tolerance using only a single discharge model.
- **WHEN:** Semiconductor manufacturing EPAs and device-level ESD simulator qualification testing.
- **WHY:** Triboelectric charging materials, ungrounded operators, and uncontrolled humidity allow static accumulation and corona, brush, or spark breakdown; both Human Body Model (HBM) and Charged Device Model (CDM) ESD simulators are required to cover distinct human-contact and charged-package discharge mechanisms.
- **PROOF:** Human Body Model (HBM) and Charged Device Model (CDM) ESD failures and Electrostatic Protective Area (EPA) breaches. ([source](https://en.wikipedia.org/wiki/Electrostatic_discharge))

### `VLSI-012` — latchup_and_esd (`ENCYC`)
- **DON'T:** NEVER allow data-driving supply rails to power up ahead of a receiving multi-supply IC's nominal supply voltage.
- **WHEN:** Multi-supply digital ICs during power-up when active data lines exceed the input voltage rating of blocks whose local rail has not reached nominal voltage.
- **WHY:** Over-driven input lines trigger internal junction breakdown and fire the parasitic PNPN thyristor (SCR) formed by totem-pole PMOS/NMOS drivers, locking PNP and NPN transistors in saturation between rails.
- **PROOF:** Multi-supply power-up sequencing latch-up causing rail-to-rail shorting and destructive overcurrent. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-013` — latchup_and_esd (`ENCYC`)
- **DON'T:** NEVER let positive or negative voltage spikes on a digital IC I/O pin exceed the local supply rails by more than one diode drop.
- **WHEN:** Digital MOSFET ICs subjected to input/output pin transients or electrostatic discharge (ESD) events exceeding VDD + Vdiode or dropping below VSS - Vdiode.
- **WHY:** Exceeding the rail by a diode drop forward-biases and latches the parasitic PNPN SCR structure in the totem-pole PMOS/NMOS output stage, sustaining destructive overcurrent between supply rails.
- **PROOF:** Pin-overshoot or ESD-triggered parasitic SCR latch-up creating a low-impedance short circuit between power rails. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-014` — latchup_and_esd (`ENCYC`)
- **DON'T:** NEVER allow power-supply voltage transients to exceed an IC's absolute maximum supply rating.
- **WHEN:** MOSFET integrated circuits experiencing transient power-supply spikes above absolute maximum VDD ratings.
- **WHY:** Supply overvoltage breaks down an internal junction and triggers the parasitic PNPN SCR structure into self-sustaining low-impedance conduction across power rails.
- **PROOF:** Overvoltage-induced junction breakdown triggering destructive CMOS latch-up. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-015` — microarchitecture_security (`ENCYC`)
- **DON'T:** NEVER allow speculative execution following a branch misprediction to perform memory accesses dependent on private data, even behind an architectural bounds check.
- **WHEN:** Modern microprocessors using branch prediction and speculative execution running security-sensitive code.
- **WHY:** Although mispredicted speculative execution is architecturally discarded, data-dependent speculative memory reads leave persistent state changes in the CPU data cache, creating a timing side-channel through which attackers extract private data.
- **PROOF:** Spectre Variant 1 (CVE-2017-5753, Bounds Check Bypass) speculative data-cache timing side-channel. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-016` — microarchitecture_security (`ENCYC`)
- **DON'T:** DO NOT run untrusted JavaScript in a JIT engine sharing process memory with cross-origin website data or browser secrets without Spectre mitigations.
- **WHEN:** Web browser JavaScript JIT engines executing on speculative-execution microprocessors.
- **WHY:** JIT-compiled JavaScript can trigger branch misprediction and speculative execution to read memory belonging to another website or the browser itself and leak those secrets through observable data-cache timing side-channels.
- **PROOF:** JavaScript JIT Spectre side-channel reading cross-origin website and browser memory. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-018` — photolithography_opc (`ENCYC`)
- **DON'T:** NEVER tape out sub-wavelength IC layouts to photomasks without Optical Proximity Correction (OPC) for pattern-density linewidth bias and line-end shortening.
- **WHEN:** Photolithographic wafer patterning across differing feature densities (array center vs. edge, nested vs. isolated lines) and critical line ends such as gate-over-field-oxide overlaps.
- **WHY:** Optical diffraction and process effects narrow or widen lines by density and shorten line ends relative to drawn layout, distorting device electrical behavior unless edges are shifted or augmented with scattering bars and hammerhead/dog-ear serifs.
- **PROOF:** Diffraction- and process-induced linewidth variation and line-end shortening (e.g., degraded gate overlap on field oxide) altering fabricated electrical properties. ([source](https://en.wikipedia.org/wiki/Optical_proximity_correction))

### `VLSI-019` — power_thermal_architecture (`ENCYC`)
- **DON'T:** DO NOT architect advanced-node ICs (e.g., 8 nm class) assuming all on-die transistors can be powered on simultaneously at nominal operating voltage within the Thermal Design Power (TDP) constraint.
- **WHEN:** Post-Dennard-scaling integrated circuits, projected at 8 nm nodes, even under server workloads with abundant client request-level parallelism.
- **WHY:** Because Dennard scaling broke down, efficiency gains in smaller transistors do not scale proportionally with transistor count per unit area; powering all transistors at nominal voltage spikes power density beyond cooling limits, forcing 50–80% of circuitry to remain dark silicon to stay within safe operating temperatures.
- **PROOF:** Dark Silicon power-density wall (50–80% unpowered circuitry projected at 8 nm technology nodes). ([source](https://en.wikipedia.org/wiki/Dark_silicon))

### `VLSI-020` — power_thermal_architecture (`ENCYC`)
- **DON'T:** DO NOT size power delivery systems or peak power budgets of a CPU, GPU, or SoC to its Thermal Design Power (TDP) rating.
- **WHEN:** CPUs, GPUs, and SoCs operating above non-turbo base frequency during peak power bursts.
- **WHY:** TDP only represents maximum heat a component generates and its cooling system dissipates during normal operation at a non-turbo base frequency; microprocessor peak power typically reaches 1.5x TDP, and GPUs exhibit an even larger peak-to-TDP discrepancy.
- **PROOF:** Microprocessor 1.5x peak-to-TDP power ratio and larger GPU peak-vs-TDP power excursion. ([source](https://en.wikipedia.org/wiki/Thermal_design_power))

### `VLSI-022` — radiation_effects (`ENCYC`)
- **DON'T:** DO NOT classify all single-event effects (SEEs) from ionizing particle strikes on live microelectronic devices as transient, non-destructive soft errors (SEUs) recoverable via state reset.
- **WHEN:** Live microprocessors, semiconductor memories, or power transistors struck by ionizing particles (ions, electrons, or photons).
- **WHY:** While a Single-Event Upset (SEU) only alters a logic or memory bit via free ionization charge without permanent damage, ionizing strikes within the same SEE class can trigger SEL, SEGR, or SEB, inflicting permanent physical damage on transistors and circuits.
- **PROOF:** Single-Event Latch-up (SEL), Single-Event Gate Rupture (SEGR), and Single-Event Burnout (SEB) permanent device destruction vs. non-destructive Single-Event Upset (SEU). ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `VLSI-023` — radiation_effects (`ENCYC`)
- **DON'T:** NEVER assume a single ionizing particle lacks sufficient energy to corrupt logic or memory state in live semiconductor devices.
- **WHEN:** Live microelectronic logic elements, memory bits, microprocessors, or power transistors exposed to individual ions, electrons, or photons.
- **WHY:** One single ionizing particle striking in or close to a sensitive node creates enough free ionization charge to invert the node state, producing an immediate SEU soft error in device output or operation.
- **PROOF:** Single-Event Upset (SEU) / Single-Event Error (SEE) bit-flip induced by one ionizing particle. ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `VLSI-024` — radiation_hardening (`ENCYC`)
- **DON'T:** NEVER deploy standard unhardened CMOS ICs in space or very high-altitude environments without radiation-hardening latch-up elimination.
- **WHEN:** Spacecraft or very high-altitude electronics exposed to ionizing radiation (heavy ions or protons from cosmic rays or solar flares).
- **WHY:** Ionizing particle strikes generate a single-event upset that triggers the parasitic PNPN SCR structure into a self-sustaining low-impedance short between supply rails until power is removed.
- **PROOF:** Single-event latch-up (SEL) induced by cosmic-ray or solar-flare heavy ions and protons. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-025` — reliability_electromigration (`ENCYC`)
- **DON'T:** NEVER route high-density direct current (DC) through minimum-width scaled IC metal interconnects without electromigration current-density sizing.
- **WHEN:** Microelectronic ICs carrying high DC current densities as interconnect feature geometries shrink.
- **WHY:** Momentum transfer from conducting electrons gradually displaces diffusing metal atoms/ions along the conductor, transporting material and worsening wear-out as cross-sections decrease.
- **PROOF:** Electromigration-induced ion transport degrading scaled IC metal conductors under high DC current density. ([source](https://en.wikipedia.org/wiki/Electromigration))

### `VLSI-026` — signal_integrity (`ENCYC`)
- **DON'T:** DO NOT share a non-zero-impedance common signal return path across multiple active IC, cabling, or transmission channels.
- **WHEN:** Integrated circuits, structured cabling, audio electronics, or communication circuits sharing a common signal return path.
- **WHY:** Electrical impedance in the shared return path converts return current from one signal into voltage variations along the return path, creating common impedance coupling that injects undesired noise into every other signal sharing that return.
- **PROOF:** Common-impedance coupling crosstalk (XT) across shared signal return paths. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `VLSI-027` — signal_integrity (`ENCYC`)
- **DON'T:** NEVER route adjacent IC interconnects or transmission channels so close that their electric, magnetic, or traveling fields overlap without isolation.
- **WHEN:** Integrated circuit interconnects, structured cabling, or communication channels carrying active signals.
- **WHY:** Overlapping electric, magnetic, or traveling fields produce undesired capacitive, inductive, or conductive coupling—for example, magnetic fields inducing spurious signals in neighboring wires—corrupting adjacent channels via crosstalk.
- **PROOF:** Capacitive, inductive, and electromagnetic interference crosstalk (XT) between neighboring conductors. ([source](https://en.wikipedia.org/wiki/Crosstalk))

### `VLSI-028` — static_timing_analysis (`ENCYC`)
- **DON'T:** NEVER set maximum synchronous clock frequency assuming zero clock arrival skew (Tskew i,j = TCj - TCi) between sequentially adjacent registers.
- **WHEN:** High-speed synchronous digital ICs where gate delay, advanced-node wire propagation delay, path length, temperature, and physical composition vary across sequentially adjacent edge-triggered registers Ri and Rj.
- **WHY:** Differential clock arrival times (TCj vs. TCi) shrink the effective combinational propagation window, preventing register inputs from settling before the next capturing clock edge.
- **PROOF:** Clock skew timing failure causing edge-triggered registers to latch stale or unsettled combinational logic values. ([source](https://en.wikipedia.org/wiki/Clock_skew))

### `VLSI-029` — static_timing_analysis (`ENCYC`)
- **DON'T:** NEVER violate flip-flop setup or hold time requirements in a synchronous digital circuit.
- **WHEN:** Fully synchronous edge-triggered digital circuits where input transitions overlap flip-flop setup or hold windows around the clock edge.
- **WHY:** Sampling a changing input traps the storage element in an unstable equilibrium at a forbidden intermediate voltage/current level for an unbounded duration, causing downstream gates to behave unpredictably and glitch.
- **PROOF:** Flip-flop metastability (Buridan's ass paradox) producing forbidden intermediate voltage levels and downstream logic glitches. ([source](https://en.wikipedia.org/wiki/Metastability_%28electronics%29))

### `VLSI-031` — transistor_reliability (`ENCYC`)
- **DON'T:** DO NOT operate MOSFETs continuously close to or beyond their specified operating voltages merely because they survive initial operation without immediate oxide breakdown.
- **WHEN:** Long-time MOSFET operation under relatively low electric fields when biased close to or beyond specified operating voltages.
- **WHY:** Unlike immediate strong-field breakdown, prolonged bias drives electron tunneling current through the gate oxide, progressively forming a conducting path through the gate oxide to the substrate until dielectric breakdown permanently destroys the MOSFET.
- **PROOF:** Time-Dependent Gate Oxide Breakdown / Time-Dependent Dielectric Breakdown (TDDB) transistor aging failure. ([source](https://en.wikipedia.org/wiki/Time-dependent_gate_oxide_breakdown))

### `VLSI-032` — wafer_fabrication (`ENCYC`)
- **DON'T:** NEVER transport in-process wafers with copper interconnect wiring in ambient cleanroom air outside nitrogen-purged sealed FOUPs.
- **WHEN:** Inter-tool automated wafer transport in modern semiconductor fabs using copper wiring.
- **WHY:** Oxygen in ambient air oxidizes exposed copper wiring on wafers, while surrounding cleanroom air is dirtier than the sealed FOUP mini-environment; nitrogen-purged FOUPs prevent copper oxidation and protect working-die wafer yield.
- **PROOF:** Copper interconnect oxidation and wafer yield loss outside nitrogen-purged Front Opening Unified Pods (FOUPs). ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))

### `VLSI-033` — wafer_manufacturing_antenna (`ENCYC`)
- **DON'T:** NEVER route metal connected to a MOS gate electrode during wafer plasma processing without an attached source/drain diffusion diode (or fab antenna-rule mitigation such as jumpering/diodes).
- **WHEN:** MOS IC fabrication during plasma processing before upper interconnect layers link the net to a source/drain driver implant, across few-molecules-thick SiO2 or high-κ gate dielectrics.
- **WHY:** Floating conductors collect plasma charge and elevate gate voltage above normal operating voltage; without a source/drain implant diode to clamp voltage via lower-voltage non-destructive forward or reverse breakdown, the gate dielectric breaks down.
- **PROOF:** Plasma-induced gate oxide damage (antenna violation) causing destructive breakdown of the thin gate dielectric and yield/reliability failure. ([source](https://en.wikipedia.org/wiki/Antenna_effect))

## Tier A — Empirical Failure Modes & Postmortems (33)

### `VLSI-075` — pcb_power_integrity (`PRIMARY`)
- **DON'T:** DO NOT place 100nF decoupling capacitors away from digital IC power and ground pins just because lab tests pass or tracks seem short.
- **WHEN:** When bypassing digital ICs like an LQFP100 MCU whose current draw switches in a few nanoseconds while the main power supply responds in microseconds.
- **WHY:** Main power supplies take microseconds or tens of microseconds to catch up to a voltage drop, whereas digital chips change current draw sharply within a few nanoseconds and act as wideband AC current sinks. Inductance in longer capacitor-to-pin leads blocks the decoupling capacitor from supplying rapid transient current before the main supply responds, degrading supply integrity outside benign lab conditions.
- **PROOF:** electronics.SE question "Decoupling caps, PCB layout" (+449 answer on 100nF 0402 decoupling for an LQFP100 MCU passing initial lab checks) ([source](https://electronics.stackexchange.com/questions/15135/decoupling-caps-pcb-layout))

### `VLSI-076` — pcb_substrates_packaging (`PRIMARY`)
- **DON'T:** DO NOT deploy standard FR4 glass-epoxy or untreated polyimide/Kapton PCBs expecting 5% KCl down-hole brine to dissolve the board.
- **WHEN:** When designing down-hole electronics inside dissolving aluminum or magnesium housings exposed to circulated 5% Potassium Chloride (KCl) brine.
- **WHY:** Although 5% KCl brine dissolves aluminum or magnesium housings, FR4 glass-epoxy boards do not dissolve in brine, and even polyimide/Kapton flex films require alkaline decomposition in 0.1-0.3M NaOH or 1-2 days in 1:1 Methanol:THF (or alternatives like nitric acid, hot-water-separating ReUSE polymers, or cellulose with conductive ink).
- **PROOF:** electronics.SE question "Looking for circuit board material that can be dissolved" (down-hole Al/Mg 5% KCl brine dissolution vs FR4 and Kapton chemical requirements) ([source](https://electronics.stackexchange.com/questions/459944/looking-for-circuit-board-material-that-can-be-dissolved))

### `VLSI-078` — pcb_mechanical_reliability (`PRIMARY`)
- **DON'T:** NEVER use hot-melt glue or fast-setting hard white ceramic-finish adhesive as permanent vibration retention for PCB-mounted components.
- **WHEN:** When securing heavy or vibration-exposed PCB components that need more mechanical support than their solder joints alone provide.
- **WHY:** Both hot-melt glue and hard white ceramic-finish adhesive exhibit strong initial bonding so assemblies pass short-term checks, yet both fail miserably within months to roughly one year in service; 20+ year survival requires mechanical clamps/brackets or low-modulus neutral-cure silicone rubber (with hot glue used at most as a temporary tack while silicone cures).
- **PROOF:** electronics.SE question "What kind of glue should I use for PCB-mounted components to avoid vibrations?" (+80 practitioner report of <1-year field failure of hot-melt and hard white glues vs 20+ year neutral-cure silicone) ([source](https://electronics.stackexchange.com/questions/18525/what-kind-of-glue-should-i-use-for-pcb-mounted-components-to-avoid-vibrations))

### `VLSI-081` — pcb_layout_dfm (`PRIMARY`)
- **DON'T:** DO NOT use 0402 zero-ohm resistors as bridging jumpers over PCB copper traces.
- **WHEN:** When placing zero-ohm SMT jumpers to cross over routed traces on single-layer or space-constrained PCBs.
- **WHY:** An 0402 resistor footprint is physically too small to span and clear an average PCB trace underneath its body, causing layout violations or shorts; designers must step up to 0603 or 0805 zero-ohm jumpers when bridging traces.
- **PROOF:** electronics.SE question "What is the usage of Zero Ohm & MiliOhm Resistor?" (0402 package too small to bridge an average trace; 0603 or 0805 required) ([source](https://electronics.stackexchange.com/questions/42756/what-is-the-usage-of-zero-ohm-miliohm-resistor))

### `VLSI-082` — pcb_power_measurement_dfm (`PRIMARY`)
- **DON'T:** DO NOT omit an inline zero-ohm/shunt resistor footprint on very low-current final PCBs on the assumption that pre-layout current measurements suffice.
- **WHEN:** When bringing up very low-current circuits where final PCB geometry and substrate material leakage noticeably affect current draw.
- **WHY:** In very low-current designs, the final PCB layout and dielectric material alter real current consumption compared to breadboard or eval tests, so omitting a zero-ohm placeholder footprint that can be swapped for a milliohm shunt resistor forces engineers to physically cut traces on the final board to measure current.
- **PROOF:** electronics.SE question "What is the usage of Zero Ohm & MiliOhm Resistor?" (PCB layout and board material altering very low-current draw, forcing trace cuts if no 0-ohm shunt placeholder exists) ([source](https://electronics.stackexchange.com/questions/42756/what-is-the-usage-of-zero-ohm-miliohm-resistor))

### `VLSI-083` — pcb_stackup_reworkability (`PRIMARY`)
- **DON'T:** DO NOT choose a GND / Signal / Signal / GND four-layer stack-up merely to avoid ground vias on boards that may need bring-up rework.
- **WHEN:** When selecting a 4-layer PCB stack-up for prototypes or boards likely to require probing, trace cuts, or rework after fabrication.
- **WHY:** Routing all signals on the two internal layers sandwiched between outer ground planes makes post-fabrication probing, cutting, and bodge-wire rework severely difficult compared to outer-layer signal routing, making via-count savings a false economy.
- **PROOF:** electronics.SE question "The best stack-up possible with a four-layer PCB?" (+68 answer warning that burying all signals internally makes board rework extremely painful) ([source](https://electronics.stackexchange.com/questions/41470/the-best-stack-up-possible-with-a-four-layer-pcb))

### `VLSI-086` — pcb_ground_plane_hatching (`PRIMARY`)
- **DON'T:** NEVER use a cross-hatched ground plane on modern PCBs or route controlled-impedance traces off a 45-degree angle to a hatch pattern.
- **WHEN:** Thin-board PCB layouts using a cross-hatched ground plane to widen controlled-impedance traces on adjacent layers.
- **WHY:** Cross-hatched ground planes restrict controlled-impedance traces to 45 degrees relative to the hatch pattern and still greatly increase mutual inductance between signals, producing severe crosstalk compared to a solid ground plane.
- **PROOF:** electronics.SE 'Solid ground-plane vs hatched ground-plane': top answer (+36) explains cross-hatching forces 45-degree controlled-impedance routing and greatly increases mutual inductance and crosstalk. ([source](https://electronics.stackexchange.com/questions/5139/solid-ground-plane-vs-hatched-ground-plane))

### `VLSI-087` — high_speed_return_path (`PRIMARY`)
- **DON'T:** DO NOT rely on a cross-hatched ground plane when the hatch grid size approaches the spatial length of the digital signal's rise time.
- **WHEN:** High-frequency or fast-edge digital PCBs attempting to widen controlled-impedance traces using hatched ground copper.
- **WHY:** Impedance modification over a hatched plane holds only when hatch size is much less than the signal's rise-time length; as signal frequency rises, the hatch must be spaced so tightly that it loses all benefit over a solid ground plane.
- **PROOF:** electronics.SE 'Solid ground-plane vs hatched ground-plane': top answer (+36) notes hatch size must remain much smaller than the signal rise-time length, collapsing any benefit at higher digital frequencies. ([source](https://electronics.stackexchange.com/questions/5139/solid-ground-plane-vs-hatched-ground-plane))

### `VLSI-093` — pcb_ic_near_field_ground_pour (`PRIMARY`)
- **DON'T:** DO NOT leave the outer copper layer directly underneath a noisy or poorly shielded IC bare when troubleshooting near-field coupling.
- **WHEN:** When laying out or remediating a board containing an IC with poor internal shielding that radiates fields onto surrounding outer-layer traces.
- **WHY:** Without a top-layer ground pour stitched down with multiple ground vias directly under the package, high-energy fields emitted by the IC spread outward across the board surface and couple into adjacent traces and components.
- **PROOF:** Dan Baker (NXP automotive FAE) redesign shared by Rick Hartley on Robert Feranec's channel, using a via-stitched Layer 1 ground pour under an emissive IC to pull fields down into the PCB. ([source](https://www.youtube.com/watch?v=52fxuRGifLU))

### `VLSI-097` — pcb_high_layer_count_thickness (`PRIMARY`)
- **DON'T:** DO NOT design a 12-or-more-layer PCB assuming it will meet a standard 1.6 mm finished board thickness constraint.
- **WHEN:** When budgeting mechanical enclosure clearances, card-edge connectors, or stackups for dense 12+ layer designs.
- **WHY:** While 4- to 10-layer boards typically fit within standard 1.6 mm thickness, reaching 12 or more layers accumulates extra prepreg, core dielectric, and copper foil layers that force the finished PCB thicker than 1.6 mm.
- **PROOF:** Phil's Lab (Video #56: PCB Stack-Up and Build-Up) detailing layer-count versus minimum board thickness limits above 8-10 layers. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-100` — pcb_custom_stackup_fab_stock (`PRIMARY`)
- **DON'T:** NEVER finalize a custom PCB stackup, core sizes, or prepreg thicknesses in ECAD before verifying stocked materials and standard buildups with your manufacturer.
- **WHEN:** When starting a new 4- to 10+-layer PCB design that requires specific dielectric thicknesses or non-standard impedance profiles.
- **WHY:** Fabricators stock fixed core sizes (such as 0.2, 0.5, and 0.8 mm) and specific prepreg styles; designing around unstocked materials or non-standard buildups causes manufacturability rejections, lead-time delays, or unexpected dielectric substitutions.
- **PROOF:** Phil's Lab (Video #56) emphasizing checking standard N-layer buildups, stocked prepregs, and core sizes (0.2/0.5/0.8 mm) directly with the PCB manufacturer first. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-101` — pcb_impedance_target_trace_width (`PRIMARY`)
- **DON'T:** DO NOT request a controlled-impedance stackup from your PCB fab without specifying your required trace width for BGA/pad pitch and via-channel routing density.
- **WHEN:** When asking a fabricator to generate an 8- or 10-layer controlled-impedance stackup (e.g., 50-ohm single-ended and 100-ohm differential) for dense SoC/DDR designs.
- **WHY:** Without a target trace-width constraint (such as 0.1 mm), the manufacturer may select dielectric thicknesses that require wider traces to hit 50/100 ohms, which physically cannot fit between fine-pitch pads or via arrays and force a stackup redesign mid-layout.
- **PROOF:** Phil's Lab (Video #56) on his 10-layer Zynq SoC + DDR3 + QSPI + eMMC board, requesting a ~0.1 mm target width for 50-ohm single-ended and 100-ohm differential (0.1 mm width / 0.2 mm spacing) to clear fine pad pitches and vias. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-102` — pcb_ecad_vs_fab_impedance_solver (`PRIMARY`)
- **DON'T:** DO NOT trust your ECAD tool's built-in impedance calculator over the exact trace widths, spacings, and dielectric specs calculated by your PCB manufacturer.
- **WHEN:** When entering impedance profiles (e.g., 50-ohm single-ended, 100-ohm differential) into ECAD tools like Altium Designer's Layer Stack Manager.
- **WHY:** ECAD stackup calculators rely on generic approximations and nominal Dk entries, whereas the PCB manufacturer knows their exact prepreg resin content, etched trace geometry, and real dielectric constants required to hit target impedance in production.
- **PROOF:** Phil's Lab (Video #56) importing manufacturer-calculated 8- and 10-layer stackup tables into Altium Designer while warning to trust the manufacturer's impedance specs over Altium's built-in calculator. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-103` — pcb_stackup_layer_assignment (`PRIMARY`)
- **DON'T:** NEVER begin PCB trace routing or arbitrarily assign layer types before defining the full layer-by-layer stack-up (Signal, solid Ground, Power) and manufacturer-verified core/prepreg build-up thicknesses.
- **WHEN:** Before starting trace layout on any multi-layer PCB (such as 6-layer or 8-layer designs) with signal, power, and ground requirements.
- **WHY:** Arbitrary layer ordering leaves signal layers without an adjacent solid reference plane and disrupts core/prepreg dielectric spacing, breaking return paths and degrading EMC/EMI, signal integrity, and power delivery across the finished board.
- **PROOF:** Phil's Lab #56 (PCB Stack-Up and Build-Up), explaining that stack-up layer assignments (e.g., 6-layer or 8-layer boards) and manufacturer core/prepreg thicknesses must be systematically set before routing. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-105` — pcb_power_delivery_stackup (`PRIMARY`)
- **DON'T:** DO NOT route power solely with traces on high-speed circuits or separate power and ground planes without pairing a solid power plane adjacent to a ground plane when low-inductance power delivery is needed.
- **WHEN:** Designing the PCB stack-up and power distribution network for high-speed or high-bandwidth circuits rather than low-speed systems.
- **WHY:** Unlike low-speed circuits where trace-routed power suffices, high-speed circuits suffer degraded power delivery and lose the built-in parallel-plate interplane capacitance formed when a solid power plane is coupled tightly adjacent to a ground plane.
- **PROOF:** Phil's Lab #56 (PCB Stack-Up and Build-Up), contrasting low-speed trace-routed power against high-speed power delivery using adjacent power and ground planes as a parallel-plate capacitor. ([source](https://www.youtube.com/watch?v=QAOEtfvCaMw))

### `VLSI-109` — pcb_multi_signal_return_crosstalk (`PRIMARY`)
- **DON'T:** NEVER allow return currents of critical signals to spread unconstrained across ground planes on dense boards carrying 50 to 1,000+ signals by omitting localized return-current control.
- **WHEN:** Laying out production multi-layer PCBs with dozens to thousands of active signals sharing common ground planes.
- **WHY:** When signals lack localized return paths at plane transitions, their return currents spread across the shared planes and mix with the return currents of hundreds of other nets, causing cross-coupling and degrading overall signal quality.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), warning that unlike his 2-net test board, real boards with 50, hundreds, or thousands of signals suffer signal quality degradation when spread-out return currents mix. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-112` — pcb_decoupling_via_return_reliance (`PRIMARY`)
- **DON'T:** DO NOT rely blindly on incidental decoupling-capacitor ground vias to carry high-frequency return currents across ground planes for critical signals without verifying dedicated transition stitching.
- **WHEN:** Routing critical high-speed signals across reference plane changes on boards populated with decoupling capacitors whose ground vias tie planes together.
- **WHY:** Decoupling-capacitor ground vias are placed for IC power integrity rather than signal transitions, so depending on them leaves return currents taking unguided detours between distant capacitor vias and mixing with unrelated plane currents.
- **PROOF:** Robert Feranec (How GND VIAs Improve Your PCB Layout), noting that while numerous decoupling-capacitor ground vias often connect planes incidentally, relying on them blindly leaves critical signal return paths uncontrolled. ([source](https://www.youtube.com/watch?v=nPx2iqmVAHY))

### `VLSI-117` — sta_crosstalk_signal_integrity (`PRIMARY`)
- **DON'T:** DO NOT constrain muxed generated clocks sharing a single output net solely as -logically_exclusive instead of -physically_exclusive
- **WHEN:** When two generated clocks (e.g., GC1 and GC2) share the same 2:1 multiplexer output net (mux1/Z) and can never toggle on that net at the same time
- **WHY:** Because -logically_exclusive keeps cross-talk analysis active between the listed clocks, STA wastes compute or flags bogus aggressor-victim cross-talk coupling between waveforms that cannot physically coexist on the wire.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") highlighting as a core interview and signoff distinction that logically exclusive evaluates cross-talk whereas physically exclusive ignores cross-talk. ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-118` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** NEVER combine -logically_exclusive, -physically_exclusive, or -asynchronous switches in the same set_clock_groups SDC command
- **WHEN:** When authoring SDC constraints for synthesis or STA in designs that contain both asynchronous domains and logically or physically exclusive muxed clocks
- **WHY:** The relationship flags in set_clock_groups are strictly mutually exclusive; passing multiple relationship switches in one command breaks SDC syntax rules and causes constraint errors or ignored clock group exclusions.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") explicitly stating that the exclusivity/async options are mutually exclusive and only one may be used per set_clock_groups command. ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-122` — sta_sdc_clock_constraints (`PRIMARY`)
- **DON'T:** DO NOT define a generated clock at a clock multiplexer output pin without the -combinational switch and the exact mux input pin as -source
- **WHEN:** When creating separate generated clocks (GC1, GC2) to model local clock propagation through a combinational 2:1 multiplexer (mux1/A, mux1/B to mux1/Z)
- **WHY:** Omitting -combinational or failing to anchor -source on the exact mux input leg (mux1/A vs mux1/B) breaks combinational clock path attribution in STA, preventing accurate latency propagation and per-leg exclusivity tracking.
- **PROOF:** Maharshi Sanand Yadav T ("Asynchronous Clocks & Exclusive Signals in VLSI | Logically vs Physically Exclusive Explained") specifying `create_generated_clock -name GC1 -source [get_pins mux1/A] [get_pins mux1/Z] -combinational` and `GC2` sourced from `mux1/B`. ([source](https://www.youtube.com/watch?v=58THohSdab8))

### `VLSI-123` — sta_crosstalk_signal_integrity (`PRIMARY`)
- **DON'T:** DO NOT omit -allow_paths on set_clock_groups -asynchronous when cross-talk analysis is still required between physically adjacent asynchronous clocks
- **WHEN:** When two clock domains are asynchronous (infinite timing window) yet physical routing proximity requires STA to still evaluate cross-talk coupling on active paths
- **WHY:** By default, set_clock_groups -asynchronous disables both timing path checks and cross-talk analysis between the groups; omitting -allow_paths suppresses cross-talk aggressor-victim checks even when parallel routing causes real signal integrity coupling.
- **PROOF:** Maharshi Sanand Yadav T ("set clock groups | set_clock_group | SDC Constraints | Synthesis and STA") explaining that `-allow_paths` is added with `-asynchronous` to keep timing paths active while still performing cross-talk analysis. ([source](https://www.youtube.com/watch?v=JsLuB7K_Ud4))

### `VLSI-125` — sdc_clock_exclusivity_modeling (`PRIMARY`)
- **DON'T:** DO NOT conflate logically exclusive clocks with physically exclusive clocks when writing SDC clock-group constraints for synthesis and STA.
- **WHEN:** When authoring SDC clock-group constraints for multi-clock designs that contain both isolated clock domains and multiplexed clock nets.
- **WHY:** Logically exclusive clocks physically coexist on separate nets in the chip while sharing no combinational data interaction, whereas physically exclusive clocks cannot coexist electrically on the same net at all; misclassifying them mismodels either inter-domain paths or single-net conflicts.
- **PROOF:** Maharshi Sanand Yadav T comparing logically exclusive vs. physically exclusive SDC constraints: logically exclusive is design-level connectivity separation, while physically exclusive is net-level electrical separation. ([source](https://www.youtube.com/watch?v=OCCIt5O8OS8))

### `VLSI-126` — sdc_logically_exclusive_checks (`PRIMARY`)
- **DON'T:** DO NOT leave setup and hold checks enabled between two clocks that have zero combinational data paths connecting their flip-flop domains.
- **WHEN:** When two clocks (C1 and C2) are both physically present in a VLSI design but drive completely disjoint flip-flop sets with no data communication between them.
- **WHY:** Because data paths driven by logically exclusive clocks never communicate or interfere with each other, leaving inter-clock setup and hold checks active forces synthesis and STA tools to analyze nonexistent functional paths.
- **PROOF:** Maharshi Sanand Yadav T on logically exclusive clocks: when C1 and C2 drive separate flip-flop sets with no connecting combinational logic, setup and hold checks between those clocks are unnecessary. ([source](https://www.youtube.com/watch?v=OCCIt5O8OS8))

### `VLSI-129` — fpga_timing_closure_strategy (`PRIMARY`)
- **DON'T:** DO NOT fix FPGA place-and-route setup timing errors by lowering your target clock frequency constraint below the system requirement.
- **WHEN:** When place-and-route fails to meet a pre-determined clock frequency constraint (e.g., achieving only 89 MHz on a 100 MHz target) due to long combinational delay.
- **WHY:** System clock frequencies are locked in at the earliest architecture stage by I/O interfaces and throughput budgets; reducing the clock constraint masks the critical path instead of resolving the propagation delay bottleneck, breaking system compatibility.
- **PROOF:** nandland (Russell Merrick) on fixing timing errors in iCEcube2: dropping a 100 MHz clock constraint to 90 MHz to clear negative slack is almost never a real option because clock speed is fixed early in design; pipelining the combinational path is the proper fix. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-131` — fpga_timing_report_triage (`PRIMARY`)
- **DON'T:** DO NOT hunt blindly through the middle or end of a verbose FPGA timing report when diagnosing why place-and-route failed timing.
- **WHEN:** When debugging negative slack in a multi-page FPGA place-and-route timing analysis report containing synthesized net names.
- **WHY:** Scanning deep into a massive timing report wastes debugging time on secondary or passing paths, whereas the worst-case critical path report at the very top pinpoints the exact launch/capture registers and logic cloud causing the worst violation.
- **PROOF:** nandland (Russell Merrick) timing report walkthrough in iCEcube2: the critical path report at the top of the file immediately identifies the worst failing register-to-register path (`r0_data` to `o_data`) and its LUT/mux chain. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-132` — fpga_input_clock_domain_registration (`PRIMARY`)
- **DON'T:** DO NOT feed raw external module input ports straight into heavy combinational logic without first registering them into the target clock domain.
- **WHEN:** When bringing external input signals (`i_data`) into a synchronous Verilog module clocked by `i_clk` prior to multi-stage datapath operations.
- **WHY:** Without an input-stage flip-flop anchoring the signal to `i_clk`, synthesis and place-and-route tools lack clear clock-domain framing on the path and external I/O pin delay adds directly to the combinational propagation cloud.
- **PROOF:** nandland (Russell Merrick) Verilog timing example: sampling `i_data` into `r0_data` on `i_clk` before computing arithmetic ensures the place-and-route tool recognizes `i_clk` domain ownership for the datapath. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-133` — fpga_pipeline_latency_budgeting (`PRIMARY`)
- **DON'T:** DO NOT insert pipeline registers into an FPGA datapath to fix setup timing without updating downstream consumers for the added cycle latency.
- **WHEN:** When splitting a failing single-cycle combinational operation into multi-stage registered pipeline logic to achieve positive setup slack.
- **WHY:** Although pipelining preserves one output per clock edge once the pipeline fills, each added register stage delays the first valid output and shifts data alignment by one clock cycle, desynchronizing downstream FSMs or control signals if uncompensated.
- **PROOF:** nandland (Russell Merrick) pipelining demo: adding `r1_data` and `r2_data` stages consumed 16 more flip-flops (20 -> 39 total FFs) and delayed `o_data` by 2 extra clock cycles (3 cycles total instead of 1) while maintaining per-clock throughput. ([source](https://www.youtube.com/watch?v=uTzb4oNcIvQ))

### `VLSI-034` — design_for_test (`ENCYC`)
- **DON'T:** DO NOT tape out ASICs without enforcing Design for Testing (DFT) rules and testability features prior to Automatic Test Pattern Generation (ATPG).
- **WHEN:** IC hardware manufacturing flows using ATE test programs or in-system self-tests to screen and diagnose defective silicon.
- **WHY:** Manufacturing validation compares device-under-test (DUT) vector responses against known-good circuit patterns and logs diagnostics to localize defects; omitting DFT rules cripples ATPG pattern generation and prevents diagnosing the physical source of manufacturing failures.
- **PROOF:** ATPG failure to isolate manufacturing defects during ATE and in-system DUT vector-comparison testing without DFT compliance. ([source](https://en.wikipedia.org/wiki/Design_for_testing))

### `VLSI-035` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER reduce supply operating voltage in portable CMOS designs without proportionally expanding relative NBTI threshold-drift margins.
- **WHEN:** Low-voltage portable CMOS circuits operating under negative gate-to-source bias over power-law aging timescales.
- **WHY:** Trapped positive interface charges partially cancel negative gate voltage and elevate Vth; at lower supply voltages, that same delta-Vth becomes a much larger fraction of the logic swing and disrupts circuit operation.
- **PROOF:** Low-voltage NBTI operational disruption where threshold shift consumes an excessive fraction of VDD. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-036` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER assume adjacent minimum-area MOSFETs will maintain matched electrical parameters over lifetime in scaled technologies.
- **WHEN:** Deeply scaled MOSFET circuits relying on close matching of adjacent small-gate-area transistors.
- **WHY:** Shrinking gate area reduces spatial averaging of trapped positive oxide-semiconductor charges, causing different adjacent transistors to accumulate divergent NBTI threshold shifts.
- **PROOF:** Small-area stochastic NBTI divergence defeating transistor-matching variability tolerance schemes. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-037` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER treat bias-temperature threshold instability as exclusively a pMOS degradation mode in accumulation-biased nMOS or high-κ metal-gate stacks.
- **WHEN:** nMOS transistors biased in accumulation (negative gate bias) or positively biased in high-κ metal-gate CMOS processes.
- **WHY:** Negative gate bias traps boundary charges in accumulation-mode nMOS via the same NBTI mechanism, while positive gate bias induces significant PBTI threshold drift in high-κ metal-gate nMOS devices.
- **PROOF:** Accumulation-mode nMOS NBTI and high-κ metal-gate nMOS Positive-Bias Temperature Instability (PBTI) threshold degradation. ([source](https://en.wikipedia.org/wiki/Negative-bias_temperature_instability))

### `VLSI-038` — static_timing_analysis (`ENCYC`)
- **DON'T:** DO NOT embed full rigorous circuit simulation inside the inner loop of logic synthesis, placement and routing, or late in-place timing optimization passes.
- **WHEN:** High-performance synchronous digital IC design flows performing repeated timing evaluations across synthesis, layout, and late optimization.
- **WHY:** Full rigorous circuit simulation is computationally too slow to be practical across the iterative inner loop of timing optimizers; fast Static Timing Analysis (STA) using simplified timing models is required to achieve timing closure.
- **PROOF:** Static Timing Analysis (STA) PERT-based simplified delay calculation replacing full circuit simulation in EDA inner loops. ([source](https://en.wikipedia.org/wiki/Static_timing_analysis))

### `VLSI-039` — wafer_fabrication (`ENCYC`)
- **DON'T:** DO NOT rely on ambient cleanroom air cleanliness alone for advanced-node wafer processing instead of sealed equipment and FOUP mini-environments.
- **WHEN:** Multi-step photolithographic and physico-chemical semiconductor fabrication at advanced nodes (14/10/7 nm).
- **WHY:** Surrounding fab cleanroom air contains higher contamination levels than tolerable at the wafer surface; the interior of processing tools and sealed FOUPs must maintain an isolated mini-environment cleaner than the cleanroom air to preserve working-die yield.
- **PROOF:** Wafer yield degradation when processing equipment and transport pods fail to maintain cleaner-than-cleanroom mini-environments. ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `VLSI-040` — device_reliability_aging (`ENCYC`)
- **DON'T:** NEVER rule out hot-carrier injection (HCI) reliability degradation solely because bulk device temperature is nominal.
- **WHEN:** Evaluating solid-state MOS transistor reliability under high local fields at nominal ambient or junction temperatures.
- **WHY:** "Hot" in HCI denotes the effective temperature modeling high-kinetic-energy carrier density rather than bulk device thermal temperature, so interface-state breakage and dielectric trapping proceed even when overall device temperature is unremarkable.
- **PROOF:** Diagnostic blind spot in HCI qualification caused by conflating carrier-density effective temperature with overall device temperature. ([source](https://en.wikipedia.org/wiki/Hot-carrier_injection))

### `VLSI-041` — latchup_and_esd (`ENCYC`)
- **DON'T:** NEVER attempt to clear an active CMOS latch-up via logic reset or signal toggling without cycling rail power.
- **WHEN:** Debugging or recovering an IC whose parasitic PNPN structure has latched into low-impedance conduction.
- **WHY:** Once triggered, the stacked parasitic PNP and NPN transistors keep each other in saturation as long as the SCR remains forward-biased and current flows; only a power cycle breaks conduction.
- **PROOF:** Persistent SCR saturation maintaining rail-to-rail latch-up short circuit until full power-down. ([source](https://en.wikipedia.org/wiki/Latch-up))

### `VLSI-042` — microarchitecture_security (`ENCYC`)
- **DON'T:** DO NOT assume silicon or firmware mitigations for Spectre-V2 and Meltdown protect against Spectre-V1 (bounds check bypass) vulnerabilities.
- **WHEN:** Microprocessors incorporating Intel 2018 hardware/firmware Spectre-V2 and Meltdown redesigns without OS/user-mode software mitigations.
- **WHY:** Intel's early-2018 CPU redesign specifically targeted Spectre-V2 (branch target injection) and Meltdown while leaving Spectre-V1 (bounds check bypass) unmitigated in hardware, requiring OS kernel and user-mode software patches (at performance cost) to prevent exploitation.
- **PROOF:** Persistence of CVE-2017-5753 (Spectre-V1) despite early-2018 Intel CPU hardware redesigns for Spectre-V2 (CVE-2017-5715) and Meltdown. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `VLSI-043` — static_timing_analysis (`ENCYC`)
- **DON'T:** DO NOT rely on Static Timing Analysis (STA) as an exact model of circuit timing where logical interactions between signals govern path behavior.
- **WHEN:** Synchronous digital circuits analyzed via STA during synthesis, placement and routing, or signoff.
- **WHY:** STA achieves its computational speedup over full circuit simulation by using simplified timing models and mostly ignoring logical interactions in circuits, which blinds it to timing dependencies caused by logical interactions.
- **PROOF:** Static Timing Analysis (STA) speedup approximation that mostly ignores logical interactions. ([source](https://en.wikipedia.org/wiki/Static_timing_analysis))

### `VLSI-044` — wafer_fabrication (`ENCYC`)
- **DON'T:** DO NOT schedule advanced-node (14/10/7 nm) ASIC fab runs expecting rapid turnaround before die singulation and packaging.
- **WHEN:** Full photolithographic and physico-chemical wafer fabrication at 14 nm, 10 nm, or 7 nm process nodes.
- **WHY:** Repeated sequences of thermal oxidation, thin-film deposition, ion implantation, etching, and photolithography across the wafer take 11–13 weeks on industry average and up to 15 weeks before dies can even undergo singulation (dicing) and packaging.
- **PROOF:** 11–13 week average (up to 15 week) 14/10/7 nm multi-step wafer fabrication cycle time. ([source](https://en.wikipedia.org/wiki/Semiconductor_device_fabrication))
