# GPU Kernels, HPC & ML Infra (`55` constraints)

> Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (28)

### `HPC-001` — collective_communication (`PRIMARY`)
- **DON'T:** Do NOT allow distributed deep learning workloads using non-preemptive collective libraries like NCCL to invoke multiple GPU collectives in inconsistent orders across ranks.
- **WHEN:** Executing concurrent or overlapping GPU collective communication operations across multiple GPUs in distributed DNN training.
- **WHY:** Without bottom-library-level preemption for GPU collectives, out-of-order collective invocations across GPUs create a circular wait where each rank blocks indefinitely waiting on another rank's collective.
- **PROOF:** arXiv:2303.06324v2 ("Comprehensive Deadlock Prevention for GPU Collective Communication") established that circular collective dependencies cause permanent GPU collective deadlocks when applications do not enforce a globally consistent invocation order, requiring bottom-library-level collective preemption (DFCCL) to eliminate deadlocks without strict ordering. ([source](http://arxiv.org/abs/2303.06324v2))

### `HPC-002` — cuda_synchronization (`PRIMARY`)
- **DON'T:** Do NOT rely solely on normal dynamic execution or runtime tests to detect CUDA synchronization bugs.
- **WHEN:** Testing or verifying correctness of barrier and shared-memory synchronization in CUDA GPU kernels.
- **WHY:** CUDA-specific thread-scheduling characteristics mask race conditions and synchronization defects during ordinary execution runs, whereas bytecode-level memory-access simulation deterministically exposes conflicting accesses.
- **PROOF:** arXiv:1905.01833v3 ("Characterizing and Detecting CUDA Program Bugs") studied 319 bugs across 5 popular CUDA GitHub projects and showed that simulating LLVM bytecode memory accesses (Simulee) uncovered 20/27 studied synchronization bugs plus 26 previously unknown synchronization bugs (10 developer-confirmed) that escaped standard testing. ([source](http://arxiv.org/abs/1905.01833v3))

### `HPC-003` — distributed_ml_debugging (`PRIMARY`)
- **DON'T:** Do NOT assume observed failure symptoms in distributed LLM frameworks (DeepSpeed, Megatron-LM, Colossal-AI) localize to the component where the error surfaces.
- **WHEN:** Diagnosing crashes, hangs, or degraded performance in multi-GPU LLM training and inference frameworks.
- **WHY:** Distributed allocation strategy bugs and cross-component communication faults propagate across ranks and layers before surfacing, misleading single-component debugging.
- **PROOF:** arXiv:2506.10426v1 ("Towards Understanding Bugs in Distributed Training and Inference Frameworks for Large Language Models") analyzed 308 fixed bugs across DeepSpeed, Megatron-LM, and Colossal-AI and found a consistent disconnect between symptoms and root causes driven by allocation strategy errors, distributed communication errors, and cross-component interactions. ([source](http://arxiv.org/abs/2506.10426v1))

### `HPC-004` — distributed_training_scheduling (`PRIMARY`)
- **DON'T:** Do NOT use a single static data-allocation or straggler-mitigation strategy across both dedicated and non-dedicated distributed training clusters.
- **WHEN:** Running large-scale distributed training on clusters subject to resource contention or hardware heterogeneity.
- **WHY:** Different straggler causes (contention in non-dedicated clusters vs. hardware heterogeneity in dedicated clusters) require distinct dynamic data sharding and fault-tolerance policies; static or single-mode mitigation leaves fast workers stalled.
- **PROOF:** arXiv:2404.09679v1 ("AntDT: A Self-Adaptive Distributed Training Framework for Leader and Straggler Nodes") showed that prior fixed straggler handlers fail across diverse straggler types, whereas separating cluster-specific adaptive policies (AntDT-ND vs. AntDT-DD) with stateful dynamic sharding outperformed SOTA by >3x and cut Alipay homepage ranking training from 27.8 hours to 5.4 hours. ([source](http://arxiv.org/abs/2404.09679v1))

### `HPC-007` — gpu_memory_subsystem_architecture (`PRIMARY`)
- **DON'T:** Do NOT assume obfuscating GPU memory coalescing to stop timing side channels requires sacrificing cryptographic throughput or keeping Miss Status Holding Registers (MSHRs) isolated per warp.
- **WHEN:** Designing GPU microarchitectural defenses against coalescing timing attacks without degrading crypto kernel latency.
- **WHY:** Avoiding coalescing randomization out of performance fears leaves the key-dependent transaction signal intact, whereas cross-warp merging in a hierarchical MSHR recoups and exceeds the obfuscation overhead (+7% throughput) while lowering the attacker's signal-to-noise ratio.
- **PROOF:** In 'Hardware/Software Obfuscation against Timing Side-channel Attack on a GPU' (arXiv:2007.16175v1), randomizing coalescing-unit width, permuting data structures, and introducing a hierarchical MSHR that merges transactions across different warps increased attack effort up to 1433x / 178x while simultaneously improving encryption/decryption performance by up to 7%. ([source](http://arxiv.org/abs/2007.16175v1))

### `HPC-008` — gpu_numerical_correctness (`PRIMARY`)
- **DON'T:** Do NOT rely on runtime error traps or generic input sampling to validate GPU mathematical kernels against numerical bugs.
- **WHEN:** Testing or maintaining GPU mathematical functions used in deep learning and scientific computing libraries.
- **WHY:** GPU kernels lack reliable built-in numerical error-checking mechanisms and test oracles, so edge-case input values/types interact with GPU-specific programming conventions to produce silent incorrect outputs or crashes under standard tests.
- **PROOF:** arXiv:2611.05121v1 ("An Investigation on Numerical Bugs in GPU Programs Towards Automated Bug Detection") analyzed 397 real-world GPU numerical bugs from GitHub and built GPU-NBDetect, uncovering 226 bugs across 186 mathematical functions in 4 libraries (60 developer-confirmed) that depended on specific input values/types and lacked runtime error-checking mechanisms or test oracles. ([source](http://arxiv.org/abs/2611.05121v1))

### `HPC-009` — gpu_quantized_arithmetic (`PRIMARY`)
- **DON'T:** Do NOT use unweighted row-and-column checksum ABFT (such as TR-ABFT) to guarantee SDC detection in quantized integer GPU GEMMs.
- **WHEN:** Protecting integer GPU matrix multiplications against silent tensor-core faults.
- **WHY:** Zero-sum error patterns arranged along row and column axes cancel identically in unweighted row/column checksums, passing ABFT verification undetected despite corrupting the output matrix.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") proved on an NVIDIA H100 that unweighted row/column checksums are blind by construction to error patterns that cancel on both axes (including constructed patterns TR-ABFT never detects), whereas a randomized Freivalds gate over 3 points in a 61-bit prime field bounds miss probability to <= 2^-141. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-010` — gpu_quantized_arithmetic (`PRIMARY`)
- **DON'T:** Do NOT rely on binary-verdict ABFT or weighted grid codes when multiple colliding SDC errors per row must be localized and repaired in quantized GEMMs.
- **WHEN:** Diagnosing or correcting multi-bit/colliding faults inside quantized integer GEMM outputs without blind recomputation.
- **WHY:** Binary ABFT discards localization information entirely, and weighted grid codes lack sufficient algebraic syndrome structure to uniquely solve for multiple colliding error positions and magnitudes within a row.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") showed on NVIDIA H100 that binary ABFT cannot identify error locations/magnitudes and weighted grid codes detect patterns they cannot correct, requiring multi-prime per-row power-sum syndromes decoded via Berlekamp-Massey, Chien search, and Forney to recover up to 4 colliding errors per row. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-011` — gpu_quantized_arithmetic (`PRIMARY`)
- **DON'T:** Do NOT choose in-place syndrome repair over full GEMM recomputation to reduce recovery latency after an SDC gate fires on GPU GEMMs.
- **WHEN:** Handling a detected SDC in a trailing-verification GEMM pipeline on data-center GPUs (N=16384 to N=65536).
- **WHY:** Decoding multi-prime syndromes (diagnosis) takes longer than re-executing the highly optimized vendor cuBLASLt GEMM kernel, so in-place patching increases recovery latency rather than saving time.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") measured recovery across four matrix sizes and seven fault classes on an NVIDIA H100 and found that recomputing the cuBLASLt GEMM was faster than in-place recovery in every configuration tested because diagnosis dominates recovery cost. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-012` — gpu_quantized_arithmetic (`PRIMARY`)
- **DON'T:** Do NOT extrapolate large-matrix Freivalds GEMM verification overhead (11% at N=65536) to medium/smaller GEMM shapes.
- **WHEN:** Budgeting throughput overhead for trailing Freivalds SDC verification kernels on quantized GPU workloads.
- **WHY:** Verification time scales less favorably relative to vendor GEMM compute at smaller matrix sizes, causing nearly 4.5x higher relative latency overhead at N=16384 (49%) than at N=65536 (11%).
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") benchmarked a 3-point 61-bit-prime Freivalds gate on NVIDIA H100 and measured its cost at 49% of cuBLASLt GEMM time at N=16384 versus 11% at N=65536 (and 30% end-to-end throughput cost in an INT8 medical LLM). ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-013` — gpu_reliability_modeling (`PRIMARY`)
- **DON'T:** Do NOT estimate application-level GPU soft-error SDC rates using only a single-level fault model (low-level particle-strike injection alone or architectural-level injection alone).
- **WHEN:** Evaluating application-level soft-error SDC rates for high-performance or safety-critical GPU workloads.
- **WHY:** Single-level models ignore either hardware masking from unprotected low-level state to architectural state or program-level masking from architectural state to final outputs, inflating predicted failure rates and distorting comparative trends.
- **PROOF:** arXiv:2005.01445v1 ("Estimating Silent Data Corruption Rates Using a Two-Level Model") demonstrated on GPU architectures that using only one of the two modeling levels (strike-to-architecture manifestation vs. architecture-to-output propagation) overestimates SDC rates and produces different resilience trends. ([source](http://arxiv.org/abs/2005.01445v1))

### `HPC-014` — gpu_silent_data_corruption (`PRIMARY`)
- **DON'T:** Do NOT rely on NaN, +INF, or -INF checks as the primary detector for GPU Silent Data Corruption (SDC) in LLM training or CUDA workloads.
- **WHEN:** Monitoring large-scale GPU training or CUDA kernel outputs for hardware-induced Silent Data Corruption.
- **WHY:** 98.99% of gate-level stuck-at SDC outcomes manifest as valid finite numbers rather than NaN/+INF/-INF, so exception-value guards silently pass corrupted tensors downstream.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") ran >3M simulator hours of gate-level stuck-at fault injection across 63 CUDA micro-benchmarks on a production data-center GPU and found NaN/+INF/-INF accounted for only 1.01% of SDC outcomes. ([source](http://arxiv.org/abs/2605.04213v1))

### `HPC-015` — gpu_silent_data_corruption (`PRIMARY`)
- **DON'T:** Do NOT assume GPU SDC memory or output corruptions are spatially independent or uniformly distributed across threads and addresses.
- **WHEN:** Designing software-based GPU fault injection or checksum/ECC protection schemes for CUDA kernels.
- **WHY:** Shared hardware execution units cause stuck-at faults to induce warp-aligned spatial correlation and periodic address corruptions, violating uniform-random error assumptions.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") extracted gate-level GPU SDC profiles across 63 CUDA micro-benchmarks and found warp-aligned spatial correlation and periodicity in corruption addresses. ([source](http://arxiv.org/abs/2605.04213v1))

### `HPC-016` — llm_training_reliability (`PRIMARY`)
- **DON'T:** Do NOT extrapolate LLM training resilience observed under low-frequency faults or one numeric format (e.g., BF16/FP16) to FP8 or moderate fault rates on critical datapaths.
- **WHEN:** Running or certifying LLM pre-training across mixed/reduced precisions (FP16, BF16, FP8) on aging or defect-prone GPU silicon.
- **WHY:** Permanent hardware fault sensitivity varies sharply by datapath and numeric format; even moderate fault rates that appear benign in one regime cause catastrophic training divergence when hitting critical datapaths or vulnerable precisions.
- **PROOF:** arXiv:2604.10390v2 ("LLM-PRISM: Characterizing Silent Data Corruption from Permanent GPU Faults in LLM Training") evaluated 7,664 Megatron-LM runs across FP16, BF16, and FP8 coupled with RTL-level GPU fault simulation, finding highly non-uniform fault impact where critical datapaths and specific precision formats trigger catastrophic divergence even at moderate fault rates. ([source](http://arxiv.org/abs/2604.10390v2))

### `HPC-017` — llm_training_reliability (`PRIMARY`)
- **DON'T:** Do NOT rely exclusively on system-level hardware or OS error reporting to guard LLM pre-training against matrix-multiply SDC.
- **WHEN:** Pre-training LLMs on large GPU fleets where intermittent matrix-multiply hardware faults can occur.
- **WHY:** Intermittent SDC in matrix-multiply datapaths generates no system-level hardware interrupt or ECC trap, allowing corrupted gradient updates to silently enter optimizer state.
- **PROOF:** arXiv:2604.00726v1 ("Exploring Silent Data Corruption as a Reliability Challenge in LLM Training") injected intermittent faults into GPU matrix-multiply instructions during LLaMA (60M, 350M, 1.3B) pre-training and demonstrated that hardware-induced faults bypass system-level detection mechanisms while corrupting gradients and parameters. ([source](http://arxiv.org/abs/2604.00726v1))

### `HPC-018` — llm_training_reliability (`PRIMARY`)
- **DON'T:** Do NOT dismiss short-lived spikes in loss, gradient norm, or attention logits during LLM pre-training as benign stochastic noise without recomputing the affected step.
- **WHEN:** Detecting anomalous transient spikes in loss, gradient norm, or attention logits during LLM pre-training.
- **WHY:** Even if a spike is brief and does not immediately emit NaNs, committing the corrupted gradient update permanently perturbs model weights and can trigger downstream divergence or NaN propagation.
- **PROOF:** arXiv:2604.00726v1 ("Exploring Silent Data Corruption as a Reliability Challenge in LLM Training") observed across LLaMA 60M/350M/1.3B runs that locally originating matrix-multiply SDCs manifest as short-lived spikes in loss, gradient norm, and attention logits that cause persistent parameter divergence or NaN propagation, and that recomputing the most recent step upon detection mitigates the corruption. ([source](http://arxiv.org/abs/2604.00726v1))

### `HPC-040` — raid6_degraded_mode_sdc (`PRIMARY`)
- **DON'T:** NEVER deploy RAID 6 expecting protection against silent random bit errors once the array enters degraded mode with one or more known disk failures.
- **WHEN:** When a storage array using standard RAID 6 double-parity coding is operating in degraded mode (known erasures Z >= 1).
- **WHY:** RAID 6's minimum code distance limits error handling to (E,Z)=(1,0), (0,1), or (0,2); once Z >= 1 known erasure consumes parity capacity, the array loses all capability to detect or correct unknown random errors (E >= 1), turning them directly into silent data corruption.
- **PROOF:** Beyond RAID 6 --- an Efficient Systematic Code Protecting Against Multiple Errors, Erasures, and Silent Data Corruption — RAID 6 only detects and corrects (E,Z) in {(1,0),(0,1),(0,2)}, whereas a Z+2E <= 4 quintuple-parity code prevents SDC until Z >= 3. ([source](http://arxiv.org/abs/1806.08266v2))

### `HPC-052` — abft_unweighted_checksum_cancellation (`PRIMARY`)
- **DON'T:** NEVER rely on unweighted row-and-column checksum ABFT to detect Silent Data Corruption in quantized GPU integer matrix multiplications.
- **WHEN:** When guarding quantized GEMM outputs on GPUs using Algorithm-Based Fault Tolerance (such as TR-ABFT) against multi-element or structured tensor-core SDCs.
- **WHY:** Unweighted row and column checksums are algebraically blind by construction to error patterns whose values sum to zero along both row and column axes, and even weighted grid codes only yield binary detection without localizing or repairing colliding errors.
- **PROOF:** Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic — demonstrated on H100 across 7 fault classes and 4 matrix sizes that constructed canceling error patterns bypass TR-ABFT completely while SProbe catches all of them. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-005` — floating_point_numerics (`ENCYC`)
- **DON'T:** DO NOT add small floating-point increments to large-magnitude accumulators assuming uniform numeric spacing across exponents.
- **WHEN:** Fixed-significand floating-point arithmetic combining values separated by orders of magnitude.
- **WHY:** Representable spacing varies with the exponent rather than staying uniform, so rounding the sum to the fixed significand width truncates or drops low-order digits of the smaller operand.
- **PROOF:** Non-uniform floating-point spacing and significand rounding loss (e.g., 12.345 + 1.0001 rounding to 13.345 in 5-digit significand FP) ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `HPC-006` — floating_point_numerics (`ENCYC`)
- **DON'T:** NEVER assume non-terminating fractions or values exceeding the significand width are represented exactly in floating-point arithmetic.
- **WHEN:** Any base-2 or base-10 floating-point computation with repeating fractions or numbers requiring more digits than the format's significand.
- **WHY:** A fixed-length significand encodes only a finite subset of real numbers and rounds every non-representable value or arithmetic output to a nearby representable floating-point number.
- **PROOF:** Fixed-significand floating-point rounding approximation (e.g., 1/3 or 7716/625 in 5-digit decimal FP) ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `HPC-019` — memory_hierarchy_thrashing (`ENCYC`)
- **DON'T:** NEVER overcommit physical RAM with aggregate active working sets exceeding total real storage page frames.
- **WHEN:** Paged virtual memory systems where concurrent processes' frequently accessed pages outgrow physical RAM capacity.
- **WHY:** Once working sets pass the critical RAM page-frame threshold, resolving each page fault evicts pages that must immediately be re-read from disk, causing paging overhead to overwhelm application computation and collapse throughput indefinitely.
- **PROOF:** Virtual-memory working-set thrashing collapse ([source](https://en.wikipedia.org/wiki/Thrashing_%28computer_science%29))

### `HPC-020` — memory_reliability (`ENCYC`)
- **DON'T:** NEVER run critical databases, industrial control workloads, or infrastructural memory caches on non-ECC memory.
- **WHEN:** Production memory subsystems where stored bit flips and silent data corruption cannot be tolerated.
- **WHY:** Non-ECC memory cannot detect flipped bits, silently returning corrupted words on read that differ from the data originally written.
- **PROOF:** Silent bit-flip data corruption in non-ECC memory vs. single-bit error immunity in ECC memory ([source](https://en.wikipedia.org/wiki/ECC_memory))

### `HPC-021` — memory_reliability (`ENCYC`)
- **DON'T:** DO NOT rely on parity-enabled non-ECC memory to maintain error-free operation under single-bit flips.
- **WHEN:** Systems substituting parity-checked non-ECC memory for full error correction code (ECC) DRAM.
- **WHY:** Parity support on non-ECC memory detects bit corruption without an error correction code to reconstruct the flipped bit, leaving the read word uncorrectable.
- **PROOF:** Non-ECC parity error-detection-only limitation ([source](https://en.wikipedia.org/wiki/ECC_memory))

### `HPC-022` — mixed_precision_fp16 (`ENCYC`)
- **DON'T:** NEVER store or accumulate values outside the ±65,504 range in IEEE 754-2008 binary16 (FP16).
- **WHEN:** 16-bit half-precision binary floating-point storage and arithmetic using a 5-bit exponent.
- **WHY:** The 5-bit exponent in IEEE 754-2008 binary16 bounds representable magnitudes strictly to ±65,504.
- **PROOF:** IEEE 754-2008 binary16 (FP16) ±65,504 dynamic range limit ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-023` — mixed_precision_fp16 (`ENCYC`)
- **DON'T:** DO NOT accumulate or compare values near 1.0 with step increments finer than 1/1024 in IEEE 754-2008 binary16 (FP16).
- **WHEN:** FP16 reductions, weights, or numerical updates operating around magnitude 1.0.
- **WHY:** Because the minimum representable binary16 number strictly greater than 1 is 1 + 1/1024, smaller increments cannot be resolved and round away.
- **PROOF:** IEEE 754-2008 binary16 minimum representable value above 1 (1 + 1/1024) ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-024` — parallel_scaling (`ENCYC`)
- **DON'T:** DO NOT add parallel processors or optimize a single subsystem expecting proportional end-to-end speedup when the unimproved fraction dominates runtime.
- **WHEN:** Fixed-problem-size parallel execution where only a fraction of total execution time runs on the accelerated or parallelized component.
- **WHY:** Overall performance improvement is bounded by the fraction of time the improved part is actually used, so the unimproved serial fraction caps total speedup regardless of added compute resources.
- **PROOF:** Amdahl's law (AFIPS Spring Joint Computer Conference, 1967) ([source](https://en.wikipedia.org/wiki/Amdahl%27s_law))

### `HPC-025` — performance_modeling (`ENCYC`)
- **DON'T:** DO NOT prioritize compute-throughput optimizations on a kernel operating below the roofline model's memory-bandwidth ceiling.
- **WHEN:** Kernels whose arithmetic intensity places their attainable performance beneath the sloped memory-bandwidth roof rather than the flat peak-compute roof.
- **WHY:** Kernel performance is strictly bounded below both platform-specific ceilings; without improving locality or arithmetic intensity to raise the bandwidth ceiling, compute-side optimizations cannot surpass memory-bandwidth starvation.
- **PROOF:** Roofline model memory-bandwidth ceiling bottleneck ([source](https://en.wikipedia.org/wiki/Roofline_model))

### `HPC-026` — virtual_memory (`ENCYC`)
- **DON'T:** DO NOT touch unmapped or disk-backed virtual memory pages inside latency-critical execution paths without prior mapping and resident preparation.
- **WHEN:** Processes accessing virtual memory pages lacking an active virtual-address mapping or resident physical RAM backing.
- **WHY:** The memory management unit raises a page-fault exception that traps to the operating system kernel to install the virtual mapping and potentially load the page contents from disk backup.
- **PROOF:** MMU page-fault exception kernel trap and disk-backing load latency ([source](https://en.wikipedia.org/wiki/Page_fault))

## Tier A — Empirical Failure Modes & Postmortems (23)

### `HPC-038` — nccl_grouped_collective_ordering (`PRIMARY`)
- **DON'T:** DO NOT assume NCCL command group submission order determines collective execution order or share aliased buffers across concurrent CUDA streams without distinguishing matching from execution semantics.
- **WHEN:** When programming multi-GPU collectives combining NCCL command groups, multiple CUDA streams, host threads, or communicators.
- **WHY:** NCCL collective matching across ranks, execution ordering, and implicit synchronization provided by command groups follow distinct rules; conflating matching order with execution order or improperly aliasing buffers triggers deadlocks and undefined behavior.
- **PROOF:** Making Sense of NCCL: An Operational Semantics for NVIDIA's Collective Communications Library — 147 litmus tests run up to 1M iterations exposed ambiguities in collective matching and grouped-call ordering, prompting three proposed NCCL User Guide revisions. ([source](http://arxiv.org/abs/2612.12035v1))

### `HPC-039` — cpu_fleet_sdc_observability (`PRIMARY`)
- **DON'T:** NEVER rely solely on CPU hardware error-reporting mechanisms to detect silicon-defect-induced Silent Data Corruptions in production compute fleets.
- **WHEN:** When operating large-scale datacenter infrastructure fleets across CPU generations where silicon manufacturing defects can escape pre-deployment screening.
- **WHY:** CPU hardware error-reporting mechanisms fail to capture silicon-defect SDCs, leaving zero hardware trace while corrupted values propagate up the stack into application-level data loss that requires months of engineering time to root-cause.
- **PROOF:** Silent Data Corruptions at Scale — 18+ months of production fleet monitoring and silent error test scenarios across hundreds of thousands of machines detected hundreds of defective CPUs invisible to hardware error reporting. ([source](http://arxiv.org/abs/2102.11245v1))

### `HPC-041` — llm_training_sdc_divergence (`PRIMARY`)
- **DON'T:** DO NOT treat non-crashing LLM training runs with only small per-submodule or single-step gradient perturbations as unaffected by Silent Data Corruption.
- **WHEN:** When training LLMs at scale on cloud clusters where nodes can exhibit hardware SDCs without raising explicit failure signals.
- **WHY:** Even though SDC perturbations at individual submodule computations or single optimizer steps often appear small, they accumulate along the non-convex optimization trajectory, causing models to converge to different optima with different weights and triggering loss spikes.
- **PROOF:** Understanding Silent Data Corruption in LLM Training — deterministic XLA comparison between healthy production nodes and cloud nodes swept out for SDC showed divergent convergence weights and training loss spikes despite small local perturbations. ([source](http://arxiv.org/abs/2502.12340v1))

### `HPC-042` — gpu_sdc_reliability_modeling (`PRIMARY`)
- **DON'T:** DO NOT estimate GPU application-level Silent Data Corruption rates from low-level architectural fault injection alone without modeling output propagation.
- **WHEN:** When evaluating application-level SDC susceptibility of GPU workloads to soft errors where full-application low-level fault simulation is intractable.
- **WHY:** Using only low-level particle-strike manifestation without composing architecture-to-program-output propagation ignores masking along execution paths, systematically overestimating true application SDC rates and distorting architectural reliability trends.
- **PROOF:** Estimating Silent Data Corruption Rates Using a Two-Level Model — GPU architecture reliability evaluations demonstrated that using only one of the two modeling levels overestimates SDC rates and produces different reliability trends. ([source](http://arxiv.org/abs/2005.01445v1))

### `HPC-043` — fpga_axi_routing_delay_sdc (`PRIMARY`)
- **DON'T:** NEVER assume logically clean SRAM-FPGA bitstreams without logic bit-flips are safe from Silent Data Corruption across AXI interconnects in neutron environments.
- **WHEN:** When running SRAM-based FPGA SoCs (such as Zynq UltraScale+ MPSoCs) with AXI-connected accelerators in neutron-rich or radiation-exposed environments.
- **WHY:** Single-event upsets in configuration memory perturb programmable routing resources and introduce small propagation delay shifts that remain logically transparent, yet violate physical timing margins on AXI data transfers and produce silent data corruption.
- **PROOF:** From Routing Delay Shifts to Silent Data Corruption: Neutron-Induced SEU Effects in AXI-Based Zynq UltraScale+ MPSoCs — neutron irradiation and ICAP fault injection on ZCU104 statistically correlated routing delay shifts with AXI communication failures. ([source](http://arxiv.org/abs/2609.30538v1))

### `HPC-044` — llm_precision_permanent_fault_sdc (`PRIMARY`)
- **DON'T:** DO NOT assume LLM pre-training resilience observed under low-rate permanent GPU faults generalizes uniformly across critical datapaths or FP16, BF16, and FP8 formats.
- **WHEN:** When pre-training LLMs in reduced-precision regimes (FP16, BF16, FP8) on GPU fleets exposed to permanent hardware defects from manufacturing escapes or aging.
- **WHY:** Although LLM optimization resists low-frequency faults on non-critical logic, vulnerability is highly non-uniform: faults hitting critical GPU datapaths under sensitive numeric formats induce catastrophic training divergence even at moderate fault rates.
- **PROOF:** LLM-PRISM: Characterizing Silent Data Corruption from Permanent GPU Faults in LLM Training — 7,664 Megatron-LM runs across FP16, BF16, and FP8 with RTL-level GPU fault simulation proved non-uniform catastrophic divergence across formats and datapaths. ([source](http://arxiv.org/abs/2604.10390v2))

### `HPC-045` — llm_matmul_sdc_step_rollback (`PRIMARY`)
- **DON'T:** DO NOT commit LLM optimizer parameter updates past detected spikes in gradient norm, attention logits, or loss without rolling back and recomputing the step.
- **WHEN:** During LLM pretraining when intermittent SDCs strike GPU matrix-multiply kernels and trigger anomalous parameter updates or transient metric spikes.
- **WHY:** Locally originating matmul faults can cause NaN propagation, short-lived spikes in loss, gradient norm, and attention logits, and lock in persistent parameter divergence if the corrupted update is retained instead of recomputing the affected step.
- **PROOF:** Exploring Silent Data Corruption as a Reliability Challenge in LLM Training — fault injection into GPU matrix-multiply instructions on LLaMA 60M, 350M, and 1.3B models showed persistent parameter divergence mitigated by recomputing the latest step upon detection. ([source](http://arxiv.org/abs/2604.00726v1))

### `HPC-046` — transformer_pass_asymmetric_sdc (`PRIMARY`)
- **DON'T:** DO NOT apply uniform, computation-agnostic Silent Data Corruption protection across both forward and backward passes of Transformer LLM training.
- **WHEN:** When designing or deploying runtime SDC detection and mitigation for Transformer LLM training workloads across forward and backward passes.
- **WHY:** Forward-pass SDC vulnerability is strongly location-dependent—faults on the Query/Key (Q/K) path cause persistent training deviations—whereas backward-pass vulnerability is governed by gradient exponent distributions rather than op location, making uniform protection misallocated.
- **PROOF:** TrainSDC: Characterizing and Mitigating Silent Data Corruption in Large Language Model Training — systematic characterization on Llama 3.2-1B and Qwen3-0.6B showed forward Q/K location sensitivity vs backward gradient-exponent sensitivity. ([source](http://arxiv.org/abs/2608.30769v1))

### `HPC-047` — gpu_sdc_multibit_warp_correlation (`PRIMARY`)
- **DON'T:** NEVER model or validate GPU SDC resilience using only single-bit-flip or spatially independent random fault injection.
- **WHEN:** When building software-based fault injection (SFI) benchmarks or evaluating resilience of CUDA kernels and LLM training stacks on data-center GPUs.
- **WHY:** In real gate-level GPU hardware faults, single-bit flips account for less than 40% of bit-flip events while corruption addresses exhibit periodicity and warp-aligned spatial correlation, causing naive single-bit random SFI to misrepresent real failure patterns.
- **PROOF:** The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance — gate-level stuck-at GPU fault injection revealed single-bit flips are <40% of bit-flip events, with warp-aligned spatial correlation and periodic address patterns. ([source](http://arxiv.org/abs/2605.04213v1))

### `HPC-048` — nccl_distributed_numerics_testing (`PRIMARY`)
- **DON'T:** DO NOT validate distributed GPU reduction numerics, bit-exactness, or NCCL collective behavior using CPU backends, fake process groups, or network-only simulators.
- **WHEN:** When testing or debugging multi-rank distributed GPU code for numerical equivalence, reduction order, or NCCL collective semantics without a full multi-GPU cluster.
- **WHY:** CPU backends alter floating-point reduction numerics, fake process groups skip communication entirely, and network simulators omit device-kernel execution order, failing to reproduce NCCL's actual reduction ordering and rounding behavior.
- **PROOF:** SMCCL: Multi-Rank NCCL on a Single GPU — validated against 1,142 collective test cases, 12 data types, and 5 reduction ops; only running NCCL's actual device code reproduced fp32 bit-identical pipeline-parallel GPT steps matching 2, 4, and 8 B200 GPUs. ([source](http://arxiv.org/abs/2612.43155v1))

### `HPC-049` — gpu_sdc_screening_oracle (`PRIMARY`)
- **DON'T:** NEVER screen AI accelerators for Silent Data Corruption by re-running the identical test on the same device or relying on floating-point tolerance bounds.
- **WHEN:** When running single-device SDC diagnostic screening on AI accelerators (such as A100, H100, or L40S GPUs) for floating-point kernels.
- **WHY:** Deterministic permanent or instruction-level faults corrupt identical re-runs the same way (catching nearly zero faults), while approximate floating-point tolerance bounds either trigger false positives on healthy GPUs or mask small corruptions unless replaced by bit-exact input transformations.
- **PROOF:** Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators — on A100, H100, and L40S GPUs, textbook error bounds raised false alarms, re-running caught almost no injected kernel faults, while exact transforms caught 3 in 4 and 21/21 instruction-level scenarios. ([source](http://arxiv.org/abs/2612.32694v1))

### `HPC-050` — gpu_exact_oracle_kernel_dependence (`PRIMARY`)
- **DON'T:** DO NOT deploy an exact-transformation SDC oracle across GPU operators or data types without empirical admission and soak verification on healthy hardware.
- **WHEN:** When admitting input-transformation oracles (row permutation/duplication, reduction-axis exponent shifts) to screen GPU library kernels across operators and numeric types.
- **WHY:** Whether an input transformation preserves every output bit depends on the specific implementation of each library kernel; deploying an unvetted oracle across untested (operator, data type) cells causes false alarms until empirically soaked on healthy GPUs.
- **PROOF:** Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators — soak testing withdrew one transformation oracle from two (operator, data type) cells before achieving 0 false alarms across 865,280 fresh healthy tests. ([source](http://arxiv.org/abs/2612.32694v1))

### `HPC-051` — tensor_core_int32_unprotected_accumulator (`PRIMARY`)
- **DON'T:** NEVER assume GPU tensor core INT32 accumulators used in quantized integer GEMM inference are protected by hardware parity or ECC.
- **WHEN:** When running quantized integer neural network inference (e.g., INT8 GEMMs) on GPU tensor cores in safety-critical or high-reliability deployments.
- **WHY:** The INT32 accumulators inside GPU tensor cores lack both parity and ECC protection, so a transient datapath fault returns a syntactically valid but corrupted integer without raising any hardware interrupt or error flag.
- **PROOF:** Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic — explicitly notes GPU tensor core INT32 accumulators have neither parity nor ECC, allowing transient datapath faults in an INT8 medical LLM to return wrong integers silently without interrupts. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-053` — sdc_inplace_repair_vs_recompute (`PRIMARY`)
- **DON'T:** DO NOT implement in-place syndrome repair instead of full GEMM recomputation as a latency optimization for tensor-core INT32 SDC recovery.
- **WHEN:** When recovering from a detected SDC after a lightweight verification gate (such as a Freivalds gate) fires on large GPU tensor-core GEMMs (N=16384 to 65536).
- **WHY:** In syndrome-decoded GPU recovery, diagnosing the exact corrupted column and error magnitude via multi-prime power-sum decoding dominates total recovery latency, making full GEMM recomputation faster than in-place repair in every tested configuration.
- **PROOF:** Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic — H100 measurements showed recomputation was faster than in-place recovery in every configuration tested because syndrome diagnosis dominates recovery cost. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-054` — nccl_m2n_flat_send_egress_amplification (`PRIMARY`)
- **DON'T:** DO NOT use flat direct point-to-point sends to reshard model weights across replicated M-to-N destination process groups over inter-node fabrics.
- **WHEN:** When transferring weights from M source ranks to N destination ranks with differing tensor layouts where destination ranks hold replicas across multi-node NVLink domains (e.g., GB200 NVL72 with NDR InfiniBand).
- **WHY:** Flat direct sends multiply egress network traffic across every destination replica instead of sending a single copy per destination NVLink domain and overlapping local NVLink replication; on a GB200 NVL72 cluster with NDR InfiniBand, a single FFN-MoE layer transfer slows from 9.8 ms to 77.3 ms (a 7.9x penalty).
- **PROOF:** NCCL M2N: A Layout- and Topology-Aware Collective for Distributed Tensor Resharding — FFN-MoE layer transfer on GB200 NVL72 + NDR InfiniBand: 77.3 ms (flat direct sends) vs 9.8 ms (NCCL M2N), 7.9x slowdown. ([source](http://arxiv.org/abs/2610.07516v1))

### `HPC-055` — nccl_reshard_allgather_broadcast_bottleneck (`PRIMARY`)
- **DON'T:** DO NOT use legacy all-gather followed by root broadcast to synchronize resharded weights between distinct training and rollout process groups.
- **WHEN:** When resharding model weights between distributed training and rollout generation process groups at multi-hundred-GPU scale (e.g., 256-GPU DeepSeek-V3 RL steps).
- **WHY:** Gather-then-broadcast funnels all network injection through a single root rank and forces transfer of full gathered weights that destination ranks do not need for their local shards; in 256-GPU DeepSeek-V3 NeMo-RL runs, this inflates weight-sync latency to 5.78 s (vs 2.77 s) and consumes 29.4% of RL step time.
- **PROOF:** NCCL M2N: A Layout- and Topology-Aware Collective for Distributed Tensor Resharding — DeepSeek-V3 on 256 GPUs in NeMo-RL: legacy all-gather + broadcast takes 29.4% of RL step time (5.78 s vs 2.77 s weight-sync time). ([source](http://arxiv.org/abs/2610.07516v1))

### `HPC-027` — cache_coherency (`ENCYC`)
- **DON'T:** DO NOT place independently read-only or thread-private data inside the same cache block as data actively mutated by another processor.
- **WHEN:** Multiprocessor systems with distributed, coherent caches managing memory at fixed cache-block granularity.
- **WHY:** The caching protocol is unaware of independent sub-block fields and forces the non-mutating participant to repeatedly reload the entire cache block without logical necessity, incurring true-sharing coherence overhead.
- **PROOF:** False sharing cache-block coherence invalidation overhead ([source](https://en.wikipedia.org/wiki/False_sharing))

### `HPC-028` — cpu_gpu_microarchitecture (`ENCYC`)
- **DON'T:** DO NOT deepen a microprocessor instruction pipeline without pairing it with a commensurately accurate branch predictor for conditional jumps.
- **WHEN:** Pipelined microprocessors with 10 to 20 pipeline stages between instruction fetch and conditional-jump resolution in the execute stage.
- **WHY:** A conditional jump outcome is unknown until it passes the execute stage, forcing speculative fetch and execution; every misprediction discards all speculatively or partially executed instructions and restarts the pipeline, wasting clock cycles equal to the fetch-to-execute stage depth (10–20 clock cycles).
- **PROOF:** Branch misprediction pipeline flush penalty (10–20 clock-cycle stall in modern long-pipeline microprocessors). ([source](https://en.wikipedia.org/wiki/Branch_predictor))

### `HPC-029` — distributed_ml_training (`ENCYC`)
- **DON'T:** DO NOT train deep feedforward networks or long-sequence recurrent neural networks unfolded via backpropagation through time (BPTT) with hyperbolic tangent (tanh) activations alone.
- **WHEN:** Multi-layer feedforward networks or RNNs unfolded into one layer per sequence time-step during backpropagation, where tanh activation derivatives lie in [0, 1].
- **WHY:** Backpropagation computes earlier-layer weight updates via repeated chain-rule multiplications across every downstream layer or unfolded time-step; multiplying derivatives in [0, 1] shrinks earlier-layer gradients exponentially relative to later layers, destabilizing, slowing, or halting training.
- **PROOF:** Vanishing gradient problem (and inverse exploding gradient problem), formally identified in Hochreiter's 1991 diplom thesis. ([source](https://en.wikipedia.org/wiki/Vanishing_gradient_problem))

### `HPC-030` — memory_hierarchy_thrashing (`ENCYC`)
- **DON'T:** DO NOT perform unpartitioned random accesses across huge data structures whose working set exceeds RAM or cache capacity.
- **WHEN:** Programs executing random memory traversals over oversized data structures across virtual memory or lower cache hierarchy levels.
- **WHY:** A large, non-local working set triggers continual page faults or cache evictions, forcing the system to spend the majority of execution time fetching and evicting resources rather than computing.
- **PROOF:** Random-access working-set thrashing and cache-level thrashing ([source](https://en.wikipedia.org/wiki/Thrashing_%28computer_science%29))

### `HPC-031` — mixed_precision_fp16 (`ENCYC`)
- **DON'T:** DO NOT use 16-bit FP16 storage for numerical applications where higher precision is essential outside tolerant domains like image processing and neural networks.
- **WHEN:** Scientific or general numerical workloads requiring tight precision across wide dynamic ranges.
- **WHY:** Compressing floating-point values into 2 bytes with a 5-bit exponent severely restricts both representable range and significand resolution relative to higher-precision formats.
- **PROOF:** IEEE 754-2008 binary16 low-precision storage domain constraint ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-032` — numa_architecture (`ENCYC`)
- **DON'T:** DO NOT place a processor's active working memory on a non-local NUMA node instead of its node-local memory.
- **WHEN:** Multiprocessing NUMA systems where memory access time depends on physical memory placement relative to the processor.
- **WHY:** Accessing memory attached to another processor or shared across processors is slower than accessing local memory and increases contention traffic on the memory bus.
- **PROOF:** Non-uniform memory access (NUMA) remote-memory latency and memory-bus traffic penalty ([source](https://en.wikipedia.org/wiki/Non-uniform_memory_access))

### `HPC-033` — numa_architecture (`ENCYC`)
- **DON'T:** DO NOT run low-locality or high-lock-contention workloads across NUMA nodes expecting symmetric multiprocessing (SMP) scaling.
- **WHEN:** Parallel workloads with frequent cross-node synchronization or scattered memory access running on NUMA servers.
- **WHY:** NUMA only delivers performance benefits when processors operate primarily within their own local cache node with low lock contention; scattered access and lock contention force repeated slow non-local bus transfers.
- **PROOF:** NUMA locality-of-reference and lock-contention scaling bottleneck ([source](https://en.wikipedia.org/wiki/Non-uniform_memory_access))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `HPC-034` — memory_bandwidth (`ENCYC`)
- **DON'T:** DO NOT budget or model kernel memory throughput using advertised theoretical peak memory bandwidth.
- **WHEN:** Performance estimation for data-intensive reads/stores on semiconductor memory systems.
- **WHY:** Advertised memory bandwidth is a theoretical upper bound that real workloads are guaranteed not to reach; sustained observed bandwidth is strictly lower and varies with the kernel's memory access pattern.
- **PROOF:** Theoretical peak vs. access-pattern-dependent sustained memory bandwidth ceiling ([source](https://en.wikipedia.org/wiki/Memory_bandwidth))

### `HPC-035` — parallel_scaling (`ENCYC`)
- **DON'T:** DO NOT apply Amdahl's fixed-problem-size speedup limit to size-scaled parallel workloads.
- **WHEN:** Parallel workloads whose problem size grows proportionally with available computing resources.
- **WHY:** Amdahl's law assumes a fixed problem size and yields pessimistic scaling predictions that ignore the higher effective speedup achieved when problem size scales with processor count.
- **PROOF:** Gustafson–Barsis's law (Reevaluating Amdahl's Law, 1988) ([source](https://en.wikipedia.org/wiki/Gustafson%27s_law))

### `HPC-036` — parallel_scaling (`ENCYC`)
- **DON'T:** DO NOT project Gustafson's scaled-work speedup onto fixed-problem-size workloads when adding processors.
- **WHEN:** Parallel tasks where the problem size remains constant as additional processors are allocated.
- **WHY:** Gustafson's law achieves larger effective speedup only by growing the problem size with available resources; when problem size stays fixed, serial execution overhead cannot be diluted.
- **PROOF:** Gustafson–Barsis's law fixed-size vs. scaled-problem boundary ([source](https://en.wikipedia.org/wiki/Gustafson%27s_law))

### `HPC-037` — performance_modeling (`ENCYC`)
- **DON'T:** DO NOT evaluate multi-core or accelerator kernel efficiency solely by percent-of-peak compute performance.
- **WHEN:** Benchmarking and diagnosing compute kernels on multi-core, many-core, or accelerator architectures.
- **WHY:** Simple percent-of-peak FLOPS ignores arithmetic intensity and the machine's memory-bandwidth ceiling, hiding whether low utilization stems from implementation inefficiency or a hard bandwidth limit.
- **PROOF:** Roofline model dual-ceiling performance bound (arithmetic intensity vs. bandwidth and compute ceilings) ([source](https://en.wikipedia.org/wiki/Roofline_model))
