# Embedded Systems, Firmware, RTOS & IoT — Negative-Space Constraints (`25` verified)

> Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking  
> **Compressed constraints:** `25` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `FW-001` — automotive_rearview_display_compliance
- **DON'T:** Do not ship vehicle software updates without regression-verifying rearview camera image rendering during reverse operation against FMVSS 111 ('Rear Visibility') requirements.
- **WHEN (Context/Regime):** On 2022-2023 Lucid Air vehicles running software versions between 2.015 and 2.0.50 when operating in reverse.
- **WHY IT BREAKS:** A software defect in those builds prevents the rearview camera feed from displaying, stripping rear visibility during reversing and causing noncompliance with Federal Motor Vehicle Safety Standard 111.
- **PROOF:** NHTSA Recall 23V520000 (Lucid Recall SR-23-02-0) recalling 2022-2023 Lucid Air vehicles on software versions 2.015 to 2.0.50 where the rearview camera image fails to display, failing FMVSS 111. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V520000))

### `FW-002` — clocks_and_security
- **DON'T:** DO NOT use computer clock drift as the basis for random number generators without protection against timing observation.
- **WHEN (Context/Regime):** Random number generation on computing systems relying on local oscillator/clock drift.
- **WHY IT BREAKS:** Clock-drift-derived RNGs expose timing behavior that attackers can exploit via timing attacks to compromise unpredictability.
- **PROOF:** Wikipedia "Clock drift" explicitly notes that random number generators built from computer clock drift can be exploited by timing attacks (no specific CVE or incident is named in the provided excerpt). ([source](https://en.wikipedia.org/wiki/Clock_drift))

### `FW-003` — cross_architecture_leakage_testing
- **DON'T:** Do NOT rely exclusively on hardware-in-the-loop dynamic testing to validate cache side-channel security across diverse or emerging CPU architectures.
- **WHEN (Context/Regime):** Qualifying software or cryptographic libraries for deployment across multiple CPU generations or non-standard cache configurations.
- **WHY IT BREAKS:** Hardware-in-the-loop runs only measure the single physical chip under test and cannot be reconfigured across varying cache geometries or replacement policies, leaving architecture-specific side-channel regressions undetected on unmeasured targets.
- **PROOF:** In 'CMACS: Concrete Microarchitecture-Aware Cache Side-Channel Analysis Framework' (arXiv:2612.38109v1), the authors highlight that dynamic hardware-in-the-loop techniques lack scalability and configurability across diverse or emerging architectures, motivating parameterizable microarchitecture-aware binary analysis tested over 12 configurations. ([source](http://arxiv.org/abs/2612.38109v1))

### `FW-004` — dma_and_io
- **DON'T:** DO NOT use programmed input-output (PIO) instead of DMA for large memory copies, scatter-gather transfers, or sustained device transfers when the CPU must execute other work concurrently.
- **WHEN (Context/Regime):** Peripheral or memory-to-memory data transfers where the CPU cannot keep up with transfer rates or must perform other tasks while waiting on a slow transfer.
- **WHY IT BREAKS:** Programmed I/O fully occupies the CPU for the entire duration of the transfer, leaving it unavailable for any other work, whereas DMA lets the CPU initiate the transfer, run other operations, and handle a completion interrupt from the DMAC.
- **PROOF:** PIO vs. DMA execution model documented in Wikipedia "Direct memory access" (including I/O Acceleration Technology for large copies and scatter-gather; no specific incident is named in the provided excerpt). ([source](https://en.wikipedia.org/wiki/Direct_memory_access))

### `FW-005` — electromechanical_switching
- **DON'T:** DO NOT use standard switches lacking special arc-prevention construction to open high-powered electrical circuits.
- **WHEN (Context/Regime):** Separating movable electromechanical contacts to interrupt current in high-powered electrical circuits.
- **WHY IT BREAKS:** Separating current-carrying contacts in high-powered circuits without special arc-suppression construction produces destructive electrical arcing across the opening contacts.
- **PROOF:** Destructive contact arcing when opening high-powered circuits with unspecialized electromechanical switches (no specific incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Switch))

### `FW-006` — ev_inverter_fault_handling
- **DON'T:** Never ship EV propulsion control firmware that lacks a graceful fault-response and driver-warning path when an inverter power module fails.
- **WHEN (Context/Regime):** An inverter power module failure occurs while running Lucid Air vehicle software version 2.0.64 or older.
- **WHY IT BREAKS:** Without proper fault isolation or driver alert logic in firmware <= 2.0.64, an inverter power module fault immediately cuts vehicle drive power with zero advance warning, creating a sudden crash hazard in traffic.
- **PROOF:** NHTSA Recall 23V523000 (Lucid recall SR-23-04-0): 2022-2023 Lucid Air software versions 2.0.64 and older may not respond properly to an inverter power module failure, causing loss of drive power without warning. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V523000))

### `FW-007` — flash_and_storage
- **DON'T:** DO NOT repeatedly overwrite fixed physical blocks on flash memory or phase-change memory without wear leveling.
- **WHEN (Context/Regime):** Performing repeated erase and write cycles on erasable non-volatile storage media (flash memory or phase-change memory).
- **WHY IT BREAKS:** Concentrating repetitive write loads onto the same physical blocks exhausts those blocks far earlier than the rest of the array, shortening the service life of the storage medium.
- **PROOF:** Block wear concentration in erasable flash memory (SSDs, USB flash drives) and phase-change memory mitigated by wear-leveling distribution (no specific failure incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Wear_leveling))

### `FW-008` — flash_and_storage
- **DON'T:** DO NOT write a single machine word to a non-erased location in NOR flash memory without erasing first.
- **WHEN (Context/Regime):** Programming individual machine words into NOR flash memory.
- **WHY IT BREAKS:** NOR flash only allows a single machine word to be written to an already-erased location; floating-gate cells must be electrically erased before they can be reprogrammed.
- **PROOF:** Floating-gate MOSFET NOR flash erase-before-write requirement (invented by Fujio Masuoka at Toshiba in 1980, marketed 1987; no specific firmware bug is named in the source text). ([source](https://en.wikipedia.org/wiki/Flash_memory))

### `FW-009` — flash_and_storage
- **DON'T:** DO NOT use NAND flash memory for direct code execution (execute-in-place) or fine-grained random-access word reads.
- **WHEN (Context/Regime):** Selecting flash memory architecture for direct firmware execution versus high-capacity bulk data storage.
- **WHY IT BREAKS:** NAND flash uses a serial access architecture and must be erased, written, and read in blocks or pages rather than independent bytes or machine words, making random-access execution inefficient compared to NOR flash.
- **PROOF:** Serial block/page-access architecture of NAND flash versus byte/word random-access NOR flash (Toshiba floating-gate flash; no specific failure is named in the source text). ([source](https://en.wikipedia.org/wiki/Flash_memory))

### `FW-010` — flash_and_storage
- **DON'T:** DO NOT treat NAND or NOR flash memory blocks as having unlimited write endurance like SRAM when storing frequently updated configuration data.
- **WHEN (Context/Regime):** Replacing battery-powered static RAM with NAND or NOR flash to persist mutable configuration data in digital products.
- **WHY IT BREAKS:** Flash memory cells can endure only a relatively small number of write cycles in a specific block, causing frequent in-place configuration updates to wear out that block prematurely.
- **PROOF:** Finite block write-cycle endurance of floating-gate NAND and NOR flash compared to battery-powered static RAM (no specific failure incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Flash_memory))

### `FW-011` — fmvss_111_camera_pipeline
- **DON'T:** Never ship infotainment or camera-pipeline software that allows the rearview camera image to fail to render upon shifting into reverse.
- **WHEN (Context/Regime):** Shifting the transmission into reverse across affected 2021-2025 Volvo vehicle models.
- **WHY IT BREAKS:** A software defect drops or fails to initialize the rearview camera display feed upon reverse gear selection, violating FMVSS 111 and removing rear obstacle visibility during backing maneuvers.
- **PROOF:** NHTSA Recall 25V282000 (Volvo recall R10320): 2021-2025 Volvo XC40, V90, S90, V90CC, C40, XC60, S60, V60, V60CC, XC90, EC40, and EX40 vehicles fail FMVSS 111 ('Rear Visibility') because the rearview camera image may not display in reverse. ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V282000))

### `FW-012` — heterogeneous_dram_rowhammer
- **DON'T:** Do NOT bound DRAM Rowhammer threat models on heterogeneous FPGA-CPU servers using CPU-achievable hammering rates or bit-flip counts.
- **WHEN (Context/Regime):** Evaluating DRAM Rowhammer resilience or refresh-based mitigations on servers hosting tenant-accessible FPGAs connected to host main memory.
- **WHY IT BREAKS:** An FPGA can drive memory transactions to host DRAM at higher sustained hammering cadence than CPU cores (2x faster), producing ~4x more bit flips on the same physical DRAM modules and invalidating CPU-calibrated Rowhammer safety margins.
- **PROOF:** In 'JackHammer: Efficient Rowhammer on Heterogeneous FPGA-CPU Platforms' (arXiv:1912.11523v3), the JackHammer attack executed from an FPGA against host main memory runs twice as fast as a typical CPU Rowhammer attack on the exact same system and induces roughly four times as many bit flips. ([source](http://arxiv.org/abs/1912.11523v3))

### `FW-013` — hv_contactor_firmware_hardware_pairing
- **DON'T:** Do not rely exclusively on a vehicle software update to resolve uncommanded EV propulsion contactor opening without also inspecting and replacing contactor switches as necessary.
- **WHEN (Context/Regime):** When executing recall remediation for unexpected drive-motor contactor opening on 2022-2023 Lucid Air vehicles.
- **WHY IT BREAKS:** When physical contactor switch hardware is compromised alongside control behavior, software updates alone cannot guarantee the contact switches will remain closed under motor load.
- **PROOF:** NHTSA Recall 23V110000 (Lucid Recall SR-23-01-0) remedy requiring Lucid Service Centers to update vehicle software and replace contactor switches as necessary on 2022-2023 Lucid Air vehicles. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V110000))

### `FW-014` — iot_sensor_data_integrity
- **DON'T:** Do NOT use traditional scalar-domain Reversible Data Hiding (RDH) to protect integrity and provenance of dispersed or homomorphically aggregated IoT/WSN sensor data.
- **WHEN (Context/Regime):** Dispersed and resource-constrained Wireless Sensor Networks (WSNs) and IoT edge nodes (e.g., ESP32) performing privacy-preserving aggregation with partially homomorphic encryption.
- **WHY IT BREAKS:** Scalar-domain RDH couples watermark capacity to the host scalar range and creates weak entanglement between host data and watermark, leaving encrypted aggregates vulnerable to False Data Injection (FDI) and targeted homomorphic injection attacks.
- **PROOF:** "Complex domain approach for reversible data hiding and homomorphic encryption: General framework and application to dispersed data" shows scalar RDH suffers range-bound capacity and weak host-watermark entanglement susceptible to homomorphic injection attacks, whereas complex-domain H[i]dden-EG and H[i]dden-AggP improve False Data Injection (FDI) resilience by 10^5 to 10^19 while remaining feasible within ESP32 sensor duty cycles. ([source](http://arxiv.org/abs/2510.03770v4))

### `FW-015` — memory_architecture
- **DON'T:** DO NOT share a mutable memory region across multiple CPUs or clients with local caches without a cache coherence protocol (such as snooping or directory-based coherence).
- **WHEN (Context/Regime):** Multiprocessing systems where multiple CPUs or clients hold local cached copies of the same shared memory region.
- **WHY IT BREAKS:** A modification made to the shared region by one client may not be seen by other clients, leaving different clients operating on mismatched data copies and producing errors.
- **PROOF:** Multiprocessing shared-memory requirement documented in Wikipedia "Cache coherence" (no specific hardware bug or incident is named in the provided excerpt). ([source](https://en.wikipedia.org/wiki/Cache_coherence))

### `FW-016` — radiation_effects
- **DON'T:** DO NOT treat all radiation-induced single-event effects (SEEs) as non-destructive, recoverable soft errors like single-event upsets (SEUs).
- **WHEN (Context/Regime):** Operating live microelectronic devices (microprocessors, semiconductor memory, or power transistors) exposed to ionizing particles such as ions, electrons, or photons.
- **WHY IT BREAKS:** While an SEU only flips a logic or memory bit via free charge from ionization without permanently damaging functionality, single-event latch-up (SEL), single-event gate rupture (SEGR), and single-event burnout (SEB) permanently damage transistors and circuits.
- **PROOF:** Physical distinction in semiconductor SEE classification between non-destructive SEU bit flips and permanently destructive SEL, SEGR, and SEB events (no specific hardware incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Single-event_upset))

### `FW-017` — redundant_safety_controller_wiring
- **DON'T:** Do NOT deploy redundant subsea BOP control pods without verifying that backup solenoid battery circuits have zero parasitic drain from miswiring and that dual-coil solenoid valves are wired to actuate in concert.
- **WHEN (Context/Regime):** Pre-deployment integration and testing of enclosed subsea emergency shutdown pods (e.g., dual yellow/blue AMF/deadman pods using 9V logic and 27V actuator batteries).
- **WHY IT BREAKS:** Miswiring a backup battery circuit silently depletes emergency actuation power prior to an incident, while miswiring either coil of a dual-coil solenoid prevents the coils from working in concert when rig power and communications are lost, causing common-mode failure of redundant pods.
- **PROOF:** US CSB Deepwater Horizon (2010) investigation: both redundant AMF/deadman control pods failed during the blowout because the blue pod had been miswired prior to seafloor installation (draining its 27-volt solenoid battery) while the yellow pod's blind shear ram solenoid had miswired dual electrical coils. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `FW-018` — rtos_scheduling
- **DON'T:** DO NOT rely on time-sharing OS best-effort scheduling assumptions (such as shared buffers and unbounded completion latency) for real-time microcontroller tasks.
- **WHEN (Context/Regime):** Processing events and data with critically defined time and resource constraints on resource-constrained microcontrollers.
- **WHY IT BREAKS:** Unlike time-sharing systems such as Unix that share resources best-effort via schedulers and data buffers, an RTOS requires all operations to verifiably complete within defined time and resource constraints or else the RTOS will fail safe.
- **PROOF:** Verifiable time- and resource-bound completion invariant of event-driven preemptive RTOSes versus Unix time-sharing (no specific failure incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Real-time_operating_system))

### `FW-019` — shared_vehicle_software_blast_radius
- **DON'T:** Never deploy a shared reverse-camera display software baseline across a multi-year, multi-powertrain vehicle lineup without deterministic FMVSS 111 verification on every variant.
- **WHEN (Context/Regime):** Sharing a common camera/infotainment software stack across 2021-2025 Volvo model lines and powertrains.
- **WHY IT BREAKS:** Sharing an unhardened reverse-camera software stack across 5 model years and 12+ models amplifies a single rendering bug into a fleet-wide FMVSS 111 non-compliance spanning ICE and EV platforms simultaneously.
- **PROOF:** NHTSA Recall 25V908000 (Volvo recall R10333): A single rearview-camera software defect hit 12+ Volvo models across ICE, hybrid, and BEV powertrains spanning 2021-2025 (XC40, V90, C40BEV, S90, V90CC, XC60, S60, V60, V60CC, XC90, EC40, EX40). ([source](https://www.nhtsa.gov/recalls?nhtsaId=25V908000))

### `FW-020` — signal_integrity_and_pcb
- **DON'T:** DO NOT assume a logic gate's local ground potential remains fixed relative to its input gate voltage during transistor switching.
- **WHEN (Context/Regime):** Fast or simultaneous transistor switching in digital logic circuits.
- **WHY IT BREAKS:** Transistor switching induces ground bounce, causing the gate voltage to appear lower than the local ground potential and driving unstable logic-gate operation.
- **PROOF:** Ground bounce switching transient phenomenon in transistor logic gates (no specific board failure is named in the source text). ([source](https://en.wikipedia.org/wiki/Ground_bounce))

### `FW-021` — signal_integrity_and_pcb
- **DON'T:** DO NOT treat high-bit-rate or long-distance interconnects (package, PCB, backplane, or inter-system links) as ideal binary conductors.
- **WHEN (Context/Regime):** Transmitting digital bit streams at high bit rates or over longer interconnects where interconnect flight time is significant relative to the bit period.
- **WHY IT BREAKS:** Digital signals are physically analog voltage or current waveforms; at high bit rates or longer distances, ringing, crosstalk, ground bounce, distortion, signal loss, and power supply noise degrade the waveform until bit errors and system failure occur.
- **PROOF:** Analog waveform degradation via ringing, crosstalk, ground bounce, distortion, signal loss, and power supply noise (no specific hardware incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Signal_integrity))

### `FW-022` — signal_integrity_and_pcb
- **DON'T:** DO NOT transfer on-chip signal-integrity design assumptions directly to chip-to-chip, PCB, or backplane interconnects.
- **WHEN (Context/Regime):** Engineering signal integrity across electronics packaging levels from internal IC routing to package, PCB, backplane, and inter-system links.
- **WHY IT BREAKS:** The ratio of interconnect flight time to bit period differs substantially between on-chip paths and chip-to-chip connections, requiring different signal-integrity mitigation approaches to avoid bit errors and failure.
- **PROOF:** Interconnect flight-time versus bit-period scaling difference between internal IC connections and chip-to-chip interconnects (no specific hardware incident is named in the source text). ([source](https://en.wikipedia.org/wiki/Signal_integrity))

### `FW-023` — timing_and_communications
- **DON'T:** DO NOT run high-speed digital communication between crystal-clocked computers without an active synchronization mechanism.
- **WHEN (Context/Regime):** High-speed communication links between systems driven by independent crystal-based clocks.
- **WHY IT BREAKS:** All physical clocks run at slightly different rates from a reference clock; cumulative ppm drift (86.4 ms/day per ppm) causes clocks to gradually diverge and desynchronize unless resynchronized.
- **PROOF:** Quantitative drift specification in Wikipedia "Clock drift": 1 ppm equals 86.4 ms of drift per day, with common crystal watches ranging from ±1 to ±100 ppm (no specific failure incident is named in the provided excerpt). ([source](https://en.wikipedia.org/wiki/Clock_drift))

## Tier A — Repeated Empirical Failure Modes & Postmortems (2)

### `FW-024` — iot_security
- **DON'T:** DO NOT expose consumer Linux devices (such as IP cameras and home routers) to networks without hardening against remote botnet takeover, especially after public malware source releases.
- **WHEN (Context/Regime):** Online consumer devices running Linux (e.g., IP cameras and home routers) exposed to networked environments after Mirai's source code became publicly available.
- **WHY IT BREAKS:** Malware compromises exposed Linux consumer devices to enroll them into remotely controlled botnets for large-scale DDoS attacks, and open-sourced attack code enables derivative malware to reuse the techniques (note: the specific initial compromise vector is omitted from the provided excerpt).
- **PROOF:** August 2016 Mirai botnet discovery by MalwareMustDie, DDoS attacks on Brian Krebs' website (20 September 2016), OVH, and Dyn (October 2016), and subsequent source-code publication on Hack Forums. ([source](https://en.wikipedia.org/wiki/Mirai_%28malware%29))

### `FW-025` — networking_protocol_commoditization
- **DON'T:** Do not build proprietary high-speed local area networking hardware differentiated on QoS guarantees to compete against an open, rapidly commoditizing standard like Ethernet.
- **WHEN (Context/Regime):** Developing proprietary high-bandwidth LAN hardware (500 Mb/s FlowNet) targeting ATM, FDDI, and Fast Ethernet with QoS guarantees in the 1990s.
- **WHY IT BREAKS:** Open-standard Gigabit Ethernet commoditized raw link bandwidth rapidly enough to render both ATM and proprietary QoS-differentiated LAN hardware economically obsolete before adoption.
- **PROOF:** Postmortem by [lisper] on FlowNet (early 1990s 500 Mb/s LAN startup) in HN thread 'Ask HN: Show your failed projects and share a lesson you learned'. ([source](https://news.ycombinator.com/item?id=29673707))
