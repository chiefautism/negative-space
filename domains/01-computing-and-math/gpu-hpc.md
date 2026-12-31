# GPU Kernels, HPC & ML Infra (`125` constraints)

> Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (31)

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

### `HPC-118` — monitoring_utilization_averaging_trap (`PRIMARY`)
- **DON'T:** NEVER assume a resource has no saturation or latency bottleneck just because monitoring shows average utilization below 100% (such as <= 80% over 5-minute intervals).
- **WHEN:** When diagnosing latency spikes or CPU/disk stalls using time-averaged monitoring dashboards.
- **WHY:** Short bursts hitting 100% utilization for seconds at a time build up run-queue saturation and severe tail latency while averaging out to <= 80% over 5-minute reporting windows, masking the bottleneck completely.
- **PROOF:** Brendan Gregg's "The USE Method" ("Does Low Utilization Mean No Saturation?"), citing a customer suffering CPU latency spikes whose 5-minute monitoring never exceeded 80% despite hitting 100% CPU for seconds at a time. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-123` — linux_load_average_uninterruptible_io (`PRIMARY`)
- **DON'T:** NEVER interpret Linux load averages (uptime, top, /proc/loadavg) as pure CPU demand or drive CPU autoscaling from them alone without checking runnable vs D-state task metrics.
- **WHEN:** When diagnosing high Linux load averages or configuring cloud instance autoscaling rules based on load average thresholds.
- **WHY:** Unlike TENEX and other OSes, Linux since 0.99 patchlevel 14 (Nov 1993) counts TASK_UNINTERRUPTIBLE ("D" state in ps/top) threads blocked on disk I/O, swap, or kernel locks via nr_uninterruptible, so slow storage or lock contention spikes load averages even when CPUs are idle.
- **PROOF:** Brendan Gregg's "Linux Load Averages: Solving the Mystery", recovering Matthias Urlichs's Oct 29, 1993 kernel/sched.c patch from oldlinux.org archives showing uninterruptible swap/I/O tasks were intentionally folded into Linux load averages. ([source](https://www.brendangregg.com/blog/2017-08-08/linux-load-averages.html))

### `HPC-124` — linux_load_average_exponential_damping (`PRIMARY`)
- **DON'T:** DO NOT treat the 1-, 5-, and 15-minute Linux load average numbers as true arithmetic averages over 1, 5, and 15 minutes or expect a 1-thread saturation run to hit 1.0 at 60 seconds.
- **WHEN:** When interpreting the magnitude and decay rate of Linux 1/5/15-minute load averages during transient workload spikes or benchmarks.
- **WHY:** Kernel constants EXP_1, EXP_5, and EXP_15 in include/linux/sched/loadavg.h compute exponentially-damped moving sums of 5-second samples, so historical load lingers well beyond 1, 5, and 15 minutes and a single-threaded CPU-bound loop starting from idle reaches only ~0.62 at the 1-minute mark.
- **PROOF:** Brendan Gregg's "Linux Load Averages: Solving the Mystery", citing include/linux/sched/loadavg.h (EXP_1=1884, EXP_5=2014, EXP_15=2037) and an empirical idle-to-1-thread experiment reaching ~0.62 after 60 seconds. ([source](https://www.brendangregg.com/blog/2017-08-08/linux-load-averages.html))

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

## Tier A — Empirical Failure Modes & Postmortems (90)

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

### `HPC-056` — kv_cache_prefix_hashing (`PRIMARY`)
- **DON'T:** DO NOT insert partial KV cache blocks into the prefix hash table or evict middle-of-prefix blocks on standard contiguous attention kernels.
- **WHEN:** Implementing or configuring hash-based automatic prefix caching (APC) in vLLM with standard prefix attention kernels.
- **WHY:** Partial blocks have incomplete token sets that cannot be safely shared by prefix hash across requests, while evicting an arbitrary block in the middle of a cached prefix creates gapped token layouts ("ooooxxxxxooooxxx") that standard attention kernels cannot compute without a sparse-gap kernel.
- **PROOF:** vllm-project/vllm#2614 ([RFC] Automatic Prefix Caching) design notes specifying hash(prefix tokens, tokens in this block), keeping partial blocks out of the hash table, and noting gapped "ooooxxxxxooooxxxoooxxxooooxxx" attention kernel requirements. ([source](https://github.com/vllm-project/vllm/issues/2614))

### `HPC-057` — fp8_moe_tensor_parallelism (`PRIMARY`)
- **DON'T:** DO NOT run FP8-quantized MoE models with a tensor parallel degree that shrinks per-shard gate/up output_size below divisibility by block_n=128.
- **WHEN:** Serving Qwen3MoE FP8 checkpoints in vLLM at high tensor parallelism (e.g., --tensor-parallel-size 8) without --enable-expert-parallel.
- **WHY:** Tensor-parallel sharding divides the MoE gate and up projection dimensions across ranks; at TP=8, the per-rank output_size drops to 192, which fails the FP8 weight quantization block alignment check (192 % 128 != 0) in create_weights (fp8.py:477) and raises a ValueError.
- **PROOF:** vllm-project/vllm#17327 ValueError in vllm/model_executor/layers/quantization/fp8.py:477 ("The output_size of gate's and up's weight = 192 is not divisible by weight quantization block_n = 128"), resolved by TP=4 or TP=8 with --enable-expert-parallel. ([source](https://github.com/vllm-project/vllm/issues/17327))

### `HPC-058` — fp8_qkv_weight_sharding (`PRIMARY`)
- **DON'T:** DO NOT deploy FP8 dense Qwen3 models on vLLM v0.8.4 without upgrading to v0.8.5 or newer.
- **WHEN:** Loading FP8 dense Qwen3 weights under tensor-parallel sharding on vLLM v0.8.4.
- **WHY:** In v0.8.4, load_qkv_weight in vllm/model_executor/parameter.py:149 invokes param_data.narrow(self.output_dim, shard_offset, ...) with an out-of-bounds shard_offset (e.g., 2048 against a valid range of [-18, 18]), crashing model loading with an IndexError.
- **PROOF:** vllm-project/vllm#17327 IndexError in vllm/model_executor/parameter.py:149 ("start out of range (expected to be in range of [-18, 18], but got 2048)") on vLLM v0.8.4. ([source](https://github.com/vllm-project/vllm/issues/17327))

### `HPC-059` — blackwell_cuda_build_isolation (`PRIMARY`)
- **DON'T:** NEVER install precompiled vLLM wheels or skip python use_existing_torch.py when building vLLM for NVIDIA RTX 5080 or RTX 5090 Blackwell GPUs.
- **WHEN:** Deploying vLLM on consumer Blackwell GPUs (RTX 5080/5090) inside an NGC PyTorch container (nvcr.io/nvidia/pytorch:25.02-py3).
- **WHY:** Precompiled vLLM wheels lack CUDA 12.8 and PyTorch 2.6 nvcc support required to compile kernels for Blackwell architectures, and running setup.py develop without use_existing_torch.py causes pip dependencies to overwrite the container's Blackwell-compatible PyTorch build.
- **PROOF:** vllm-project/vllm#14452 Blackwell setup guide requiring CUDA 12.8 + PyTorch 2.6 container, vLLM commit >= ed6ea06, and python use_existing_torch.py prior to setup.py develop. ([source](https://github.com/vllm-project/vllm/issues/14452))

### `HPC-060` — spec_decode_noncausal_attention (`PRIMARY`)
- **DON'T:** DO NOT route non-causal or sliding-window DFlash speculative decoding workloads through TRTLLM, CuteDSL, or XQA attention backends in vLLM.
- **WHEN:** Serving DFlash speculative decoding models (e.g., Qwen3-8B-DFlash, Gemma4 DFlash, MiMo-V2.5-Pro-FP4-DFlash) including FP8 KV-cache setups.
- **WHY:** DFlash requires non-causal decode-style attention and/or sliding-window attention; TRTLLM lacks decode-optimized DFlash kernels (forcing fallback to TRTLLM-gen causal prefill on Blackwell), while FlashInfer's CuteDSL and Hopper XQA custom-mask kernels are not integrated into vLLM—only FlashInfer's default cutlass backend supports non-causal DFlash prefills.
- **PROOF:** vllm-project/vllm#46105 ([Tracking][Spec Decode] DFlash Bring-Up Tracker) referencing flashinfer#3570 (TRTLLM pending decode kernels) and vllm#43081 enabling FlashInfer default cutlass backend. ([source](https://github.com/vllm-project/vllm/issues/46105))

### `HPC-061` — chunked_prefill_feature_conflict (`PRIMARY`)
- **DON'T:** DO NOT enable prefix caching, sliding window attention, or multi-LoRA while chunked prefill remains active on Meta Llama 3.1 models.
- **WHEN:** Serving Llama 3.1 models in vLLM where chunked prefill is enabled by default alongside prefix caching, sliding window, or multi-LoRA.
- **WHY:** vLLM's chunked prefill scheduler and attention execution path are incompatible with prefix caching, sliding window attention, and multi-LoRA; you must set --enable-chunked-prefill=false and lower --max-model-len (e.g., 4096) if full-context prefill without chunking causes CUDA OOM.
- **PROOF:** vllm-project/vllm#6689 ([Model] Meta Llama 3.1 Know Issues & FAQ) documenting incompatibility and requiring --enable-chunked-prefill=false with optional --max-model-len=4096. ([source](https://github.com/vllm-project/vllm/issues/6689))

### `HPC-062` — llama3_rope_scaling_validation (`PRIMARY`)
- **DON'T:** DO NOT serve Meta Llama 3.1 checkpoints with vLLM earlier than v0.5.3.post1 or Hugging Face transformers earlier than 4.43.1.
- **WHEN:** Loading Llama 3.1 model configs containing extended llama3 rope_scaling metadata (rope_type, low_freq_factor, high_freq_factor).
- **WHY:** Older vLLM and transformers releases expect legacy rope_scaling dicts with only 'type' and 'factor' fields, causing model initialization to abort with KeyError: 'type' or ValueError when encountering Llama 3.1's five-field rope_scaling schema.
- **PROOF:** vllm-project/vllm#6689 reporting KeyError: 'type' (fixed in vLLM v0.5.3.post1) and ValueError on rope_scaling dict fields (requiring transformers >= 4.43.1). ([source](https://github.com/vllm-project/vllm/issues/6689))

### `HPC-063` — pipeline_parallel_sampling_seed (`PRIMARY`)
- **DON'T:** DO NOT rely on per-request random seeds for deterministic sampling when running vLLM with pipeline parallelism.
- **WHEN:** Serving requests with per-request seed parameters on multi-stage pipeline-parallel vLLM deployments.
- **WHY:** Per-request random seed propagation and RNG state handling do not function across pipeline-parallel worker stages in vLLM, breaking deterministic per-request seeding.
- **PROOF:** vllm-project/vllm#6689 and cross-referenced vllm-project/vllm#6449 noting per-request random seed does not work with pipeline parallel deployments. ([source](https://github.com/vllm-project/vllm/issues/6689))

### `HPC-064` — attention_sinks_gpu_arch_mismatch (`PRIMARY`)
- **DON'T:** DO NOT deploy models that use attention sinks (e.g., openai/gpt-oss-120b) on Ada Lovelace GPUs (RTX 4090) using vLLM's V1 FlashAttention backend.
- **WHEN:** Launching models with attention sinks on 2x RTX 4090 48GB GPUs using --tensor-parallel-size 2 and Ray distributed executor.
- **WHY:** Attention sinks in vLLM's V1 FlashAttention backend require FlashAttention 3 (Hopper+), which is unsupported on Ada Lovelace (RTX 4090); RayWorkerWrapper fails load_model with "AssertionError: Sinks are only supported in FlashAttention 3" and can deadlock distributed execution.
- **PROOF:** vllm-project/vllm#22331 RayWorkerWrapper load_model AssertionError ("Sinks are only supported in FlashAttention 3") on 2x RTX 4090 48GB serving openai/gpt-oss-120b. ([source](https://github.com/vllm-project/vllm/issues/22331))

### `HPC-065` — kv_cache_warmup_logprobs_oom (`PRIMARY`)
- **DON'T:** DO NOT assume vLLM's startup KV-cache memory profiling prevents CUDA OOM when serving requests with large logprobs counts.
- **WHEN:** Running evaluation or production workloads requesting many logprobs (e.g., lm-eval-harness MMLU or ARC benchmarks) near KV-cache capacity.
- **WHY:** vLLM computes available KV-cache blocks by measuring peak activation memory during a warmup long prefill without logprobs; at runtime, large logprobs allocations add unbudgeted VRAM pressure outside scheduler control, triggering CUDA OOM and AsyncEngineDeadError.
- **PROOF:** vllm-project/vllm#5907 ([Bug]: TRACKING ISSUE: CUDA OOM with Logprobs) linking #5890, #5060 (AsyncEngineDeadError), and lm-eval-harness MMLU/ARC OOM failures. ([source](https://github.com/vllm-project/vllm/issues/5907))

### `HPC-066` — rlhf_colocated_sleep_wakeup_oom (`PRIMARY`)
- **DON'T:** NEVER call inference_engine.wake_up() across both weights and KV cache while FSDP training weights remain on the same GPU for NCCL weight sync.
- **WHEN:** Running colocated RLHF pipelines (e.g., verl fsdp_vllm sharding manager) updating vLLM weights on GPU without CPU offloading on large models (e.g., 32B).
- **WHY:** Calling monolithic wake_up() before load_weights() forces the GPU to hold three full footprints simultaneously—old discarded vLLM weights, reallocated KV cache, and the new FSDP state_dict—causing CUDA OOM unless weights are woken up separately via wake_up(tags=("weights",)) and updated in-place before allocating KV cache.
- **PROOF:** vllm-project/vllm#15254 documenting verl fsdp_vllm.py:94 (volcengine/verl#302) triple-allocation OOM during RLHF weight update. ([source](https://github.com/vllm-project/vllm/issues/15254))

### `HPC-067` — colocated_engine_vram_budget (`PRIMARY`)
- **DON'T:** DO NOT co-locate multiple vLLM server processes on the same GPU with low --gpu-memory-utilization (e.g., 0.4) without verifying post-weight KV cache headroom.
- **WHEN:** Running multiple vLLM containers pinned to the same GPU (--gpus '"device=1"') or setting --gpu-memory-utilization 0.4 with --max-model-len 4096/8192 on vLLM >= 0.2.5.
- **WHY:** vLLM sizes each engine's budget as a fraction of total GPU memory minus weights and warmup activation memory; when weights and warmup activations consume >= 40% of VRAM (especially with higher memory overhead in vLLM >= 0.2.5), initialization fails with "ValueError: No available memory for the cache blocks" even though substantial GPU VRAM remains free.
- **PROOF:** vllm-project/vllm#2248 ValueError ("No available memory for the cache blocks") when running NumbersStation/nsql-llama-2-7B at --gpu-memory-utilization 0.4 alongside defog/sqlcoder2 on device=1. ([source](https://github.com/vllm-project/vllm/issues/2248))

### `HPC-068` — multimodal_cuda_graph_limits (`PRIMARY`)
- **DON'T:** DO NOT launch Llama-3.2 Vision models in vLLM with CUDA graphs active, multi-image/interleaved prompts, or on non-NVIDIA GPUs.
- **WHEN:** Serving meta-llama/Llama-3.2-11B-Vision-Instruct or 90B-Vision-Instruct in vLLM.
- **WHY:** Initial vLLM support for Llama-3.2 Vision requires --enforce-eager to bypass CUDA graph capture incompatibilities, caps batch concurrency (--max-num-seqs 16 for 11B, 32 for 90B), executes only on NVIDIA GPUs, and supports only a single leading image per prompt (rejecting multiple or interleaved images).
- **PROOF:** vllm-project/vllm#8826 (Llama3.2 Vision Model: Guides and Issues) specifying --enforce-eager, single leading image constraint, NVIDIA-only support, and max-num-seqs limits. ([source](https://github.com/vllm-project/vllm/issues/8826))

### `HPC-069` — cuda_oom_diagnostics (`PRIMARY`)
- **DON'T:** NEVER trust PyTorch's CUDA OOM 'already allocated', 'cached', and 'free' GiB counters as proof that a small tensor allocation can succeed.
- **WHEN:** When debugging RuntimeError: CUDA out of memory in multi-hour training jobs using torch.multiprocessing.Queue workers or external profilers.
- **WHY:** PyTorch's caching allocator metrics only reflect its own tracked tensor pool; external CUDA contexts, IPC/multiprocessing overhead, or allocator fragmentation can cause a tiny 12.50 MiB cudaMalloc inside model forward() to fail even when the OOM message reports 8.57 MiB allocated, 4.68 MiB cached, and 9.28 GiB free on a 10.92 GiB GPU.
- **PROOF:** pytorch/pytorch#16417: Training failed with 'RuntimeError: CUDA out of memory. Tried to allocate 12.50 MiB (GPU 0; 10.92 GiB total capacity; 8.57 MiB already allocated; 9.28 GiB free; 4.68 MiB cached)'. ([source](https://github.com/pytorch/pytorch/issues/16417))

### `HPC-070` — streaming_multiprocessing_oom (`PRIMARY`)
- **DON'T:** NEVER assume a lightweight model that passes early batches with ample VRAM headroom is safe from sudden CUDA OOM hours later when fed via torch.multiprocessing.Queue.
- **WHEN:** When streaming large datasets (e.g., ~70 GiB of text) line-by-line through torch.multiprocessing.Queue iterators under memory_profiler in multi-hour GPU training runs.
- **WHY:** Long-running streaming pipelines combining multiprocessing.Queue preprocessing with memory_profiler can run cleanly for hours before abruptly failing on a minimal 12.50 MiB allocation inside model forward(), making short initial smoke runs blind to delayed multi-hour CUDA memory exhaustion.
- **PROOF:** pytorch/pytorch#16417: Lightweight model training on ~70 GiB of text with torch.multiprocessing.Queue and memory_profiler crashed with CUDA OOM (12.50 MiB requested) only after 3 hours of training. ([source](https://github.com/pytorch/pytorch/issues/16417))

### `HPC-071` — cuda_async_illegal_memory_access (`PRIMARY`)
- **DON'T:** NEVER rely on short deterministic runs or pure-PyTorch nn.Module layers to rule out 'CUDA error: an illegal memory access was encountered'.
- **WHEN:** When running standard GPU tensor pipelines combining nn.Conv1d, nn.MaxPool1d, repeat, torch.cat, and transpose().contiguous() (e.g., PointNet segmentation).
- **WHY:** Asynchronous GPU kernel execution can trigger out-of-bounds memory accesses stochastically without any regular step pattern; standard built-in ops can surface 'CUDA error: an illegal memory access was encountered' randomly across runs, masking the fault without synchronous launch checking.
- **PROOF:** pytorch/pytorch#21819: Standard PointNet InstanceSeg module using Conv1d, F.relu, MaxPool1d, repeat, cat, and transpose(2,1).contiguous() hit 'RuntimeError: CUDA error: an illegal memory access was encountered' randomly with no regular pattern. ([source](https://github.com/pytorch/pytorch/issues/21819))

### `HPC-072` — cuda_availability_vs_kernel_image (`PRIMARY`)
- **DON'T:** NEVER treat torch.cuda.is_available() == True as proof that the installed PyTorch binary contains executable CUDA kernels for the target GPU.
- **WHEN:** When deploying prebuilt PyTorch CUDA wheels (e.g., PyTorch 1.3.1 built with CUDA 10.1) onto older NVIDIA GPUs (e.g., GeForce GTX 780).
- **WHY:** torch.cuda.is_available() only verifies CUDA driver/device visibility rather than SASS/PTX kernel image compatibility; execution immediately crashes on the first GPU kernel dispatch with 'RuntimeError: CUDA error: no kernel image is available for execution on the device'.
- **PROOF:** pytorch/pytorch#31285: On Windows 10 with GeForce GTX 780 and driver 441.22, PyTorch 1.3.1 (CUDA 10.1) returned True from torch.cuda.is_available() and then crashed on torch.tensor([1.0, 2.0]).cuda() with 'no kernel image is available for execution on the device'. ([source](https://github.com/pytorch/pytorch/issues/31285))

### `HPC-073` — cuda_tensor_repr_kernel_launch (`PRIMARY`)
- **DON'T:** NEVER print, log, or evaluate __repr__ on a CUDA tensor as a kernel-free inspection when GPU kernel compatibility is unverified.
- **WHEN:** When running interactive REPL, debugger, or print-debugging statements on CUDA tensors (e.g., torch.tensor([1.0, 2.0]).cuda()) before verifying kernel execution.
- **WHY:** Evaluating Tensor.__repr__ invokes torch._tensor_str._str -> torch.isfinite -> (tensor == tensor) & (tensor.abs() != inf) -> torch.masked_select, which dispatches multiple CUDA kernels on the device and crashes immediately if no matching kernel image exists.
- **PROOF:** pytorch/pytorch#31285: Stack trace of 'torch.tensor([1.0, 2.0]).cuda()' crashed inside torch/tensor.py __repr__ -> _tensor_str._str -> functional.py isfinite -> masked_select with 'no kernel image is available for execution on the device'. ([source](https://github.com/pytorch/pytorch/issues/31285))

### `HPC-074` — cuda_wheel_sm_arch_mismatch (`PRIMARY`)
- **DON'T:** NEVER expect reinstalling NVIDIA drivers, Anaconda, or conda cudatoolkit to fix 'CUDA error: no kernel image is available for execution on the device'.
- **WHEN:** When a prebuilt PyTorch wheel fails with 'no kernel image is available' on a GPU whose compute capability was dropped from that CUDA wheel build.
- **WHY:** Compiled SASS/PTX kernel images for supported SM architectures are baked into the PyTorch wheel at build time; reinstalling host NVIDIA drivers (e.g., 441.22) or conda cudatoolkit packages cannot supply missing compute-capability kernels to PyTorch's precompiled extensions.
- **PROOF:** pytorch/pytorch#31285: Uninstalling and reinstalling Anaconda, NVIDIA drivers (441.22), and cudatoolkit left PyTorch 1.3.1 (CUDA 10.1) failing with the exact same 'no kernel image is available for execution on the device' error on GeForce GTX 780. ([source](https://github.com/pytorch/pytorch/issues/31285))

### `HPC-075` — windows_native_dll_resolution (`PRIMARY`)
- **DON'T:** NEVER assume 'import torch' on Windows Anaconda will identify the missing CUDA, MKL, or MSVC runtime library when native dynamic linking breaks.
- **WHEN:** When importing PyTorch in a Windows Python/Anaconda environment with missing, shadowed, or incompatible native shared-library dependencies.
- **WHY:** torch/__init__.py executes 'from torch._C import *' at module import time; if any transitive DLL required by the _C extension cannot be resolved by the Windows loader, import aborts with the opaque 'ImportError: DLL load failed: The specified module could not be found' without naming the missing dependency.
- **PROOF:** pytorch/pytorch#4518: Running 'import torch' in Anaconda on Windows failed at torch/__init__.py line 76 ('from torch._C import *') with 'ImportError: DLL load failed: The specified module could not be found'. ([source](https://github.com/pytorch/pytorch/issues/4518))

### `HPC-076` — dataloader_fork_pin_memory_leak (`PRIMARY`)
- **DON'T:** NEVER combine DataLoader with both num_workers > 0 and pin_memory=True across multi-epoch fork-based runs without guarding Caffe2 pthreadpool state.
- **WHEN:** When iterating a multi-worker DataLoader (e.g., num_workers=2) with pin_memory=True across multiple epochs on Linux (e.g., Ubuntu 18.04, PyTorch 1.9.0.dev).
- **WHY:** Initializing pin_memory/tensor execution in the parent process activates Caffe2's pthreadpool; when subsequent epochs fork new DataLoader workers, each child inherits an already-initialized pthreadpool across fork(), emitting '[W pthreadpool-cpp.cc:88] Warning: Leaking Caffe2 thread-pool after fork' in every worker.
- **PROOF:** pytorch/pytorch#57273: DataLoader(FakeData(transform=ToTensor()), num_workers=2, pin_memory=True) emitted two 'Leaking Caffe2 thread-pool after fork' warnings per epoch from epoch 2 through epoch 5, while num_workers=0 or pin_memory=False produced zero warnings. ([source](https://github.com/pytorch/pytorch/issues/57273))

### `HPC-077` — dataloader_single_epoch_smoke_blindspot (`PRIMARY`)
- **DON'T:** NEVER clear a DataLoader(num_workers>0, pin_memory=True) pipeline for fork-safety using only a 1-epoch smoke test.
- **WHEN:** When validating multi-worker DataLoader pipelines with pin_memory=True on POSIX systems that spawn workers via fork() between epochs.
- **WHY:** During epoch 1, the parent process has not yet left an initialized Caffe2 pthreadpool prior to the initial worker fork, so epoch 1 completes silently; the 'Leaking Caffe2 thread-pool after fork' failure only triggers on epoch 2 and every subsequent epoch when workers are re-forked.
- **PROOF:** pytorch/pytorch#57273: Output log shows 'epoch 1:' completed with zero warnings, whereas 'epoch 2:' through 'epoch 5:' each printed two '[W pthreadpool-cpp.cc:88] Warning: Leaking Caffe2 thread-pool after fork' warnings. ([source](https://github.com/pytorch/pytorch/issues/57273))

### `HPC-078` — double_reverse_autodiff_jvp_oom (`PRIMARY`)
- **DON'T:** NEVER compute Jacobian-vector products (JVPs) on GPU neural networks by simulating forward-mode autodiff with two nested reverse-mode passes.
- **WHEN:** When computing JVPs or forward-mode directional derivatives on GPU models (even architectures as small as AlexNet) without native forward-mode AD.
- **WHY:** Emulating forward-mode autodiff via double reverse-mode differentiation constructs and retains higher-order backward computation graphs across all intermediate activations in GPU VRAM, blowing past device memory limits even on AlexNet whereas true forward-mode AD avoids retaining the reverse tape.
- **PROOF:** pytorch/pytorch#10223: Simulating forward-mode autodiff by running reverse-mode twice to compute a Jacobian-vector product caused the GPU to run out of memory on AlexNet. ([source](https://github.com/pytorch/pytorch/issues/10223))

### `HPC-079` — apple_silicon_mps_inference (`PRIMARY`)
- **DON'T:** DO NOT route HuggingFace BERT inference (batch size 64) to PyTorch's `mps` backend on M1 Apple Silicon assuming GPU availability guarantees a speedup over CPU.
- **WHEN:** Running Transformer/BERT sequence inference on Apple Silicon M1 (`macOS 12.3 arm64`) with PyTorch `mps` backend (`1.12.0.dev20220518`) where `torch.backends.mps.is_available()` is `True`.
- **WHY:** Even when MPS is properly hooked up and drives the GPU to 98.8% utilization and 15711 mW power draw in `powermetrics`, inefficient backend kernel execution causes a ~2x latency regression compared to CPU (36.00 s vs 18.38 s).
- **PROOF:** pytorch/pytorch#77799: `BertForSequenceClassification` (`bert-base-cased`, batch 64, 100 `timeit` iterations under `torch.no_grad()`) on M1 Mac Pro (macOS 12.3 arm64, PyTorch `1.12.0.dev20220518`) ran in 36.00 s on `mps` vs 18.38 s on CPU (and 0.82 s on CUDA 11.6 A10G), despite 98.8% GPU utilization and 15711 mW GPU power draw. ([source](https://github.com/pytorch/pytorch/issues/77799))

### `HPC-080` — apple_silicon_ane_offload (`PRIMARY`)
- **DON'T:** DO NOT assume enabling PyTorch `mps` or compiling PyTorch from source with `Accelerate.framework` BLAS on Apple Silicon arm64 offloads neural network inference to the Apple Neural Engine (ANE).
- **WHEN:** Deploying PyTorch models on Apple Silicon M1 hardware (`arm64`) using `torch.device("mps")` or source builds linked against `Accelerate.framework`.
- **WHY:** PyTorch's `mps` and `Accelerate.framework` paths execute on the Apple GPU and CPU BLAS respectively without dispatching ops to the ANE module, leaving ANE power consumption at zero and denying any ANE acceleration.
- **PROOF:** pytorch/pytorch#77799: Building PyTorch `1.12.0.dev20220518` from source on M1 Mac Pro (`macOS 12.3 arm64`, `Clang 13.1.6`) selected `Accelerate.framework` as BLAS in CMake logs, yet `powermetrics` during BERT `mps` inference showed 15711 mW GPU power and zero ANE power consumption. ([source](https://github.com/pytorch/pytorch/issues/77799))

### `HPC-081` — apple_silicon_source_build (`PRIMARY`)
- **DON'T:** DO NOT rebuild PyTorch nightly from source on macOS arm64 expecting local Clang/Accelerate compilation to eliminate `mps` Transformer inference regressions present in nightly wheels.
- **WHEN:** Debugging a severe `mps` vs CPU inference slowdown on macOS 12.3 arm64 using PyTorch `1.12.0.dev20220518` nightly binaries.
- **WHY:** The 2x MPS slowdown stems from the underlying MPS kernel implementation rather than binary packaging or missing local compiler flags, so compiling from source with Clang and Accelerate.framework reproduces the exact same regression.
- **PROOF:** pytorch/pytorch#77799: Author built PyTorch from source on macOS 12.3 arm64 (`Clang 13.1.6`, `Accelerate.framework`) and observed zero performance difference vs `1.12.0.dev20220518` nightly (still ~36.00 s vs 18.38 s CPU). ([source](https://github.com/pytorch/pytorch/issues/77799))

### `HPC-082` — cuda_arch_wheel_compatibility (`PRIMARY`)
- **DON'T:** DO NOT deploy NVIDIA Ampere GPUs (`sm_86`, e.g., GeForce RTX 3080) with PyTorch wheels built against CUDA 10.2, even if `compute_37` PTX is listed in the build's supported capabilities.
- **WHEN:** Provisioning PyTorch environments on Ampere-architecture GPUs (`sm_86`) using default `cudatoolkit 10.2` channels or CUDA 10.2 wheels.
- **WHY:** PyTorch CUDA 10.2 builds lack `sm_86` SASS binaries and CUDA 11.x runtime support, and PyTorch rejects `sm_86` compatibility despite `compute_37` PTX inclusion, causing immediate runtime failure on any CUDA execution.
- **PROOF:** pytorch/pytorch#45028: GeForce RTX 3080 (`sm_86`) failed at runtime on PyTorch with `torch.cuda_version == '10.2'` (`sm_37 sm_50 sm_60 sm_61 sm_70 sm_75 compute_37`), throwing `GeForce RTX 3080 with CUDA capability sm_86 is not compatible with the current PyTorch installation` until replaced with a CUDA 11.x wheel. ([source](https://github.com/pytorch/pytorch/issues/45028))

### `HPC-083` — pytorch_dtype_dispatch_gaps (`PRIMARY`)
- **DON'T:** DO NOT assume the presence of a dtype attribute in PyTorch's public Python API (such as `torch.complex64` or `torch.complex128`) means basic tensor constructors or operations work for that dtype.
- **WHEN:** Using newly introduced or experimental PyTorch dtypes (`torch.complex64`, `torch.complex128`) in tensor creation or downstream kernels without verifying kernel registration.
- **WHY:** PyTorch deliberately merges dtype enum/API symbols ahead of backend kernel implementations so external libraries can target them, causing even basic tensor allocation calls like `torch.zeros` to raise `RuntimeError` by default.
- **PROOF:** pytorch/pytorch#755: After `PR #11173` added `torch.complex64` and `torch.complex128` dtypes to PyTorch, calling `torch.zeros({2,2}, dtype=torch.complex64)` still threw `RuntimeError: complex64 not supported by PyTorch`. ([source](https://github.com/pytorch/pytorch/issues/755))

### `HPC-084` — pytorch_cpp_extension_abi (`PRIMARY`)
- **DON'T:** DO NOT build long-lived out-of-tree PyTorch C++ kernel extensions inheriting internal dispatch classes like `TypeDefault` expecting C++ API stability across PyTorch releases.
- **WHEN:** Implementing custom dtypes or large kernel suites outside PyTorch core via C++ dispatch inheritance (`TypeDefault`) to avoid upstream review bottlenecks.
- **WHY:** PyTorch core makes no stability guarantee on internal C++ APIs and defers extension hooks across major releases (e.g., PyTorch 1.0), so upstream C++ refactors break out-of-tree extension builds and dispatch overrides.
- **PROOF:** pytorch/pytorch#755: Out-of-repo complex kernel extension (`Roger-luo/pytorch-complex`) inheriting `TypeDefault` (`PR #11013`) was explicitly warned that PyTorch may make breaking changes in the C++ API and that required hooks would not ship with PyTorch 1.0. ([source](https://github.com/pytorch/pytorch/issues/755))

### `HPC-085` — pytorch_cpu_half_precision (`PRIMARY`)
- **DON'T:** DO NOT rely on PyTorch native CPU `half` (`float16`) tensors having functional operator parity beyond minimal allocation when models fall back from GPU to CPU.
- **WHEN:** Running mixed-precision or `float16` (`half`) PyTorch tensor workloads that execute or fall back onto CPU tensors.
- **WHY:** Native CPU `half` tensor support in PyTorch covers only minimal basic operations like allocation rather than full compute kernels, causing unsupported-dtype failures when fp16 tensors touch CPU execution paths.
- **PROOF:** pytorch/pytorch#755: Core maintainer design specification explicitly characterized PyTorch's native support for CPU half tensors as "extremely impoverished", citing it as the baseline for minimal allocation-only dtype support. ([source](https://github.com/pytorch/pytorch/issues/755))

### `HPC-086` — pytorch_parallel_scan_primitives (`PRIMARY`)
- **DON'T:** DO NOT assume PyTorch provides a native general parallel associative scan primitive (like `jax.lax.associative_scan`) or that third-party `lxxue/prefix_sum` supports arbitrary associative binary operators.
- **WHEN:** Porting parallel state-space model filtering/smoothing (e.g., parallel Kalman smoothers) or CRF algorithms from JAX/TFP into PyTorch.
- **WHY:** Without native parallel associative scan for arbitrary binary operators, `lxxue/prefix_sum` cannot express non-additive associative transitions, forcing sequential loops over time steps or custom CUDA kernel development.
- **PROOF:** pytorch/pytorch#95408: PyTorch lacked a native parallel associative scan equivalent to `jax.lax.associative_scan` or `tfp.math.scan_associative`, and external package `lxxue/prefix_sum` was limited strictly to plain prefix sums rather than general binary operators for CRFs or parallel Kalman smoothing. ([source](https://github.com/pytorch/pytorch/issues/95408))

### `HPC-087` — rocm_windows_framework_gap (`PRIMARY`)
- **DON'T:** DO NOT assume AMD's release of ROCm support for Windows (`docs.amd.com`) enables PyTorch GPU execution on Windows AMD GPUs.
- **WHEN:** Planning PyTorch GPU training or inference deployments on Windows hosts equipped with AMD GPUs based on AMD ROCm Windows documentation.
- **WHY:** Vendor driver/SDK availability for ROCm on Windows does not imply PyTorch backend compilation or wheel distribution for Windows ROCm, leaving PyTorch unable to target AMD GPUs on Windows.
- **PROOF:** pytorch/pytorch#106608: Even after AMD published official ROCm Windows support documentation on `docs.amd.com`, PyTorch still lacked Windows AMD GPU support (`ROCm & Windows Support` remained an open feature request). ([source](https://github.com/pytorch/pytorch/issues/106608))

### `HPC-088` — cuda_plugin_registration (`PRIMARY`)
- **DON'T:** DO NOT assume GPU visibility in tf.config.list_physical_devices('GPU') guarantees cuDNN, cuFFT, and cuBLAS are active.
- **WHEN:** Running TensorFlow 2.14.0 (e.g., source build on WSL2 Ubuntu 22 with CUDA 11.8 and cuDNN 8.7) during startup device checks.
- **WHY:** XLA stream_executor can fail with 'Attempting to register factory for plugin cuDNN/cuFFT/cuBLAS when one has already been registered' in cuda_dnn.cc, cuda_fft.cc, and cuda_blas.cc, leaving physical GPU enumeration intact while silently disabling cuDNN acceleration for RNN and FFNN training.
- **PROOF:** tensorflow/tensorflow#62075 (TF 2.14.0-rc1 on GTX 1660 Ti: list_physical_devices('GPU') succeeds while cuda_dnn.cc:9342, cuda_fft.cc:609, and cuda_blas.cc:1518 emit duplicate plugin factory registration errors) ([source](https://github.com/tensorflow/tensorflow/issues/62075))

### `HPC-089` — windows_dll_packaging (`PRIMARY`)
- **DON'T:** NEVER install both tensorflow and tensorflow-gpu into the same Windows Python environment or pair CUDA 9.0 with cuDNN 8.0.
- **WHEN:** Installing TensorFlow 1.11.0 via pip on Windows 10 (Python 3.6.6) with mismatched CUDA/cuDNN or overlapping CPU/GPU packages.
- **WHY:** Overlapping CPU/GPU package files and incompatible native DLL dependencies break SWIG's imp.load_dynamic call on _pywrap_tensorflow_internal during import tensorflow, raising 'ImportError: DLL load failed: The specified module could not be found' even after updating PATH and VC++ Redistributables.
- **PROOF:** tensorflow/tensorflow#22794 (pip install tensorflow followed by pip install tensorflow-gpu on Win10 Python 3.6.6 with CUDA 9.0 / cuDNN 8.0 crashes in pywrap_tensorflow_internal.py swig_import_helper) ([source](https://github.com/tensorflow/tensorflow/issues/22794))

### `HPC-090` — cuda_runtime_packaging (`PRIMARY`)
- **DON'T:** DO NOT rely on Ubuntu's apt nvidia-cuda-toolkit plus cuDNN .deb packages to provide libcudart.so.11.0 for TensorFlow 2.4+.
- **WHEN:** Installing TensorFlow 2.4.0 via pip on Ubuntu 20.04 using distro nvidia-cuda-toolkit alongside libcudnn8/libcudnn8-dev (+cuda11.0).
- **WHY:** Distro nvidia-cuda-toolkit does not supply CUDA 11.0 runtime libraries and libcudnn8/libcudnn8-dev omit libcudart, so TensorFlow's dso_loader.cc fails to dlopen libcudart.so.11.0, falls back to cudart_stub.cc, and reports zero physical GPUs.
- **PROOF:** tensorflow/tensorflow#45930 (Ubuntu 20.04 + TF 2.4.0 + nvidia-cuda-toolkit + libcudnn8_8.0.5.39-1+cuda11.0 logs 'Could not load dynamic library libcudart.so.11.0' in dso_loader.cc:60) ([source](https://github.com/tensorflow/tensorflow/issues/45930))

### `HPC-091` — go_binding_gpu_config (`PRIMARY`)
- **DON'T:** DO NOT adopt TensorFlow Go bindings for GPU workloads that require per-session GPUOptions such as memory limits or growth flags.
- **WHEN:** Configuring NewSession in the official TensorFlow Go bindings when custom GPUOptions protobuf fields must be passed.
- **WHY:** The GPUOptions struct is trapped inside an unimportable Go internal package and 'go generate' fails on the protobuf directory, preventing external Go callers from constructing or supplying GPUOptions to NewSession.
- **PROOF:** tensorflow/tensorflow#22926 (GPUOptions resides in internal package and go generate fails for protobuf directory, blocking GPUOptions configuration in Go NewSession) ([source](https://github.com/tensorflow/tensorflow/issues/22926))

### `HPC-092` — cudnn_initialization (`PRIMARY`)
- **DON'T:** DO NOT debug 'UnknownError: Failed to get convolution algorithm' as an op-level kernel bug without inspecting earlier cuDNN warnings.
- **WHEN:** Running CNN workloads like Faster R-CNN in TensorFlow 1.12 on CUDA 9.0 / cuDNN 7.4 (e.g., GTX 1080 8GB) across pip or source builds.
- **WHY:** When cuDNN fails during initialization prior to graph execution, TensorFlow still dispatches _call_tf_sessionrun and surfaces a generic 'Failed to get convolution algorithm' UnknownError on the first conv op, masking the earlier startup warning that explains why cuDNN failed to initialize.
- **PROOF:** tensorflow/tensorflow#24828 (TF 1.12 + CUDA 9.0 + cuDNN 7.4 on GTX 1080 running Faster R-CNN raises UnknownError in session.py:_call_tf_sessionrun pointing to suppressed prior cuDNN init warnings) ([source](https://github.com/tensorflow/tensorflow/issues/24828))

### `HPC-093` — gpu_memory_allocation (`PRIMARY`)
- **DON'T:** DO NOT instantiate TensorFlow 2 models on multi-tenant or iterative GPU hosts without capping or enabling growth on VRAM allocation.
- **WHEN:** Creating a TensorFlow 2.1 model on a high-VRAM GPU (e.g., Tesla V100 32GB with CUDA 10.1) under default allocator settings.
- **WHY:** TensorFlow 2 eagerly reserves nearly all available GPU memory upon model creation regardless of model size, leaving zero headroom for co-located workloads or retry loops and leaving subsequent runs vulnerable to premature OOM if VRAM is not cleanly reclaimed.
- **PROOF:** tensorflow/tensorflow#36465 (TF 2.1.0-rc2 on Tesla V100 32GB: model creation immediately claims nearly all 32GB in nvidia-smi before fitting) ([source](https://github.com/tensorflow/tensorflow/issues/36465))

### `HPC-094` — gpu_oom_recovery (`PRIMARY`)
- **DON'T:** NEVER assume a caught or fatal batch-size OOM in TensorFlow 2 model.fit() releases GPU VRAM for subsequent training runs.
- **WHEN:** Increasing batch size in TensorFlow 2.1 model.fit() until OOM occurs and then attempting to run another model on the same GPU.
- **WHY:** TensorFlow 2 lacks a reliable in-process API to clear allocated GPU memory after an OOM failure; VRAM can remain marked as used in nvidia-smi even with no active GPU process listed, causing subsequent model runs to OOM much earlier until a host/device reset.
- **PROOF:** tensorflow/tensorflow#36465 (After large-batch OOM on V100 32GB, nvidia-smi still shows VRAM consumed with no GPU process running, forcing a machine reboot to clear memory) ([source](https://github.com/tensorflow/tensorflow/issues/36465))

### `HPC-095` — cuda_soname_abi (`PRIMARY`)
- **DON'T:** DO NOT expect a newer CUDA minor release (e.g., CUDA 9.1) to satisfy a TensorFlow build linked against an earlier minor SONAME (e.g., 9.0).
- **WHEN:** Importing tf-nightly or prebuilt GPU TensorFlow binaries on Linux hosts that have CUDA 8.0 and CUDA 9.1 installed in ldconfig without CUDA 9.0.
- **WHY:** TensorFlow dynamically links against the exact major.minor SONAME (libcublas.so.9.0); ldconfig entries for libcublas.so.8.0 and libcublas.so.9.1 do not satisfy the dynamic linker, causing an immediate ImportError on import tensorflow.
- **PROOF:** tensorflow/tensorflow#15604 (tf-nightly crashes with 'ImportError: libcublas.so.9.0: cannot open shared object file' despite ldconfig -v listing libcublas.so.8.0 and libcublas.so.9.1) ([source](https://github.com/tensorflow/tensorflow/issues/15604))

### `HPC-096` — cuda_driver_installation (`PRIMARY`)
- **DON'T:** DO NOT install the NVIDIA driver bundled inside a CUDA toolkit archive when managing host GPU drivers via apt-get.
- **WHEN:** Provisioning Ubuntu LTS GPU hosts (e.g., GCE instances with 410+ apt drivers) with a CUDA 10.0.130 tarball installation.
- **WHY:** Installing the bundled CUDA toolkit driver on top of apt-managed NVIDIA drivers risks overwriting or desynchronizing kernel modules and userspace libraries, which is why TensorFlow's CUDA 10 build instructions explicitly require skipping the driver during .tgz installation.
- **PROOF:** tensorflow/tensorflow#22706 (Official TF CUDA 10 bring-up notes: 'Install 410+ driver using apt-get' and 'CUDA 10.0.130 from .tgz install (do not install the driver)') ([source](https://github.com/tensorflow/tensorflow/issues/22706))

### `HPC-097` — cuda_toolchain_compatibility (`PRIMARY`)
- **DON'T:** DO NOT assume official pip TensorFlow releases support new CUDA major versions or arbitrary GPU Compute Capabilities out of the box.
- **WHEN:** Deploying on newly released CUDA/cuDNN/TensorRT stacks (e.g., CUDA 10 / TensorRT 5 on TF 1.11–1.12) or GPUs outside standard SM targets.
- **WHY:** Official TensorFlow pip wheels lag major CUDA releases (CUDA 10 was deferred from TF 1.12 to TF 1.13) and bake in only fixed Compute Capabilities (3.7, 5.2, 6.0, 6.1, 7.0), forcing teams on newer toolchains or TensorRT versions to compile from source via Bazel.
- **PROOF:** tensorflow/tensorflow#22706 (CUDA 10 deferred to TF 1.13 official builds; TF 1.12 binaries restricted to Compute Capabilities 3.7, 5.2, 6.0, 6.1, 7.0 and TensorRT 5 unsupported) ([source](https://github.com/tensorflow/tensorflow/issues/22706))

### `HPC-098` — python_c_extension_abi (`PRIMARY`)
- **DON'T:** NEVER copy or alias a compiled TensorFlow wheel across Python minor versions as a shortcut for missing Linux release binaries.
- **WHEN:** Shipping or installing Linux TensorFlow binaries built for Python 3.5 into a Python 3.6 runtime environment.
- **WHY:** Compiled C-extension modules such as tensorflow.python.framework.fast_tensor_util hardcode their compile-time Python ABI version, causing importlib._bootstrap to emit RuntimeWarning mismatches between compiletime 3.5 and runtime 3.6 upon import tensorflow.
- **PROOF:** tensorflow/tensorflow#14182 (Linux Python 3.6 import warns 'compiletime version 3.5 of module tensorflow.python.framework.fast_tensor_util does not match runtime version 3.6' due to copied 3.5 binary) ([source](https://github.com/tensorflow/tensorflow/issues/14182))

### `HPC-099` — gpu_batch_evaluation_oom (`PRIMARY`)
- **DON'T:** NEVER pass an entire test split in a single feed_dict to Tensor.eval() on GPU instead of running mini-batch evaluation.
- **WHEN:** Evaluating a convolutional neural network (e.g., MNIST CNN on an 8GB/4GB-class GTX 980) with accuracy.eval(feed_dict={x: mnist.test.images}).
- **WHY:** Feeding all 10,000 test examples simultaneously forces TensorFlow to allocate full-split intermediate feature maps (such as [10000, 18, 18, 32] activations) concurrently in GPU VRAM, triggering ResourceExhaustedError OOM even on a tiny MNIST network.
- **PROOF:** tensorflow/tensorflow#136 (GTX 980 + CUDA 7.0 + cuDNN v2 raises 'ResourceExhaustedError: OOM when allocating tensor with shapedim { size: 10000 } dim { size: 18 } dim { size: 18 } dim { size: 32 }' during mnist.test.images eval) ([source](https://github.com/tensorflow/tensorflow/issues/136))

### `HPC-100` — cuda_cudnn_memory_init (`PRIMARY`)
- **DON'T:** NEVER assume CUDNN_STATUS_INTERNAL_ERROR in cuda_dnn.cc indicates host RAM exhaustion or skip setting gpu_options.allow_growth = True before launching TensorFlow GPU sessions
- **WHEN:** Running TensorFlow 1.13 GPU (tf-nightly-gpu 1.13.0-dev20181219) with CUDA 10 and cuDNN 7.4.1 on an 8 GB RTX 2070 GPU
- **WHY:** TensorFlow's default GPU session allocation consumes device VRAM upfront despite 20+ GB free host RAM and 64 GB swap, causing cudnnCreate to fail with CUDNN_STATUS_INTERNAL_ERROR at tensorflow/stream_executor/cuda/cuda_dnn.cc:334; enabling gpu_options.allow_growth = True resolves the failure for custom graphs (and CUDA_VISIBLE_DEVICES='-1' falls back to CPU), though tensorflow/models/official/mnist/ still triggers the same error even with allow_growth = True.
- **PROOF:** tensorflow/tensorflow#24496 (tf-nightly-gpu 1.13.0-dev20181219, CUDA 10, cuDNN 7.4.1, RTX 2070 8GB, 32GB RAM / 64GB swap: cuda_dnn.cc:334 CUDNN_STATUS_INTERNAL_ERROR resolved in custom model by gpu_options.allow_growth = True or CUDA_VISIBLE_DEVICES = '-1', while tensorflow/models/official/mnist/ still failed) ([source](https://github.com/tensorflow/tensorflow/issues/24496))

### `HPC-101` — triton_dot_transpose_layout_encoding (`PRIMARY`)
- **DON'T:** DO NOT replace tl.dot(q, k, trans_b=True) with tl.dot(q, tl.trans(k)) in Triton kernels that feed the result into floating-point comparisons.
- **WHEN:** In Triton attention kernels (such as FlashAttention forward) when using a transposed second operand in tl.dot before a downstream comparison.
- **WHY:** Passing an explicit tl.trans(k) into tl.dot alters the TritonGPU layout encoding relative to trans_b=True, causing downstream triton_gpu.cmpf ops to fail MLIR verification because cmpf requires identical layout encodings across all operands.
- **PROOF:** triton-lang/triton#1956 ("error: 'triton_gpu.cmpf' op requires the same encoding for all operands") ([source](https://github.com/triton-lang/triton/issues/1956))

### `HPC-102` — triton_axis_info_divisibility (`PRIMARY`)
- **DON'T:** NEVER assume tl.multiple_of or Triton AxisInfo divisibility guarantees every element in a tensor is a multiple of that value.
- **WHEN:** When placing tl.multiple_of compiler hints on multi-dimensional pointer/offset tensors in Triton kernels or relying on Triton matmul docs.
- **WHY:** Per AxisInfo.h, Triton's divisibility metadata maps dimension d to the largest power-of-two dividing only the first element of all values along dimension d (e.g., [10..13, 18..21] / [20..23, 28..31] has divisibility [1, 2]), so treating it as per-element divisibility leads to unsound alignment reasoning.
- **PROOF:** triton-lang/triton#1324 ("Fix multiple_of documentation and document max_contiguous", AxisInfo.h divisibility comment) ([source](https://github.com/triton-lang/triton/issues/1324))

### `HPC-103` — triton_block_pointer_transpose (`PRIMARY`)
- **DON'T:** NEVER apply tl.trans directly to a 2D tile loaded via tl.make_block_ptr and store it back through a block pointer.
- **WHEN:** When loading a 2D tile with tl.load(tl.make_block_ptr(..., order=(1, 0))) and storing tl.trans(x) back to an output block pointer.
- **WHY:** Calling tl.trans on a tensor loaded from a Triton block pointer silently produces corrupted output values that fail torch.allclose against x.transpose(-2, -1) without triggering any compile-time or runtime error.
- **PROOF:** triton-lang/triton#2150 ("tl.trans of block pointer returns a wrong result", 64x64 block pointer reproducer) ([source](https://github.com/triton-lang/triton/issues/2150))

### `HPC-104` — hopper_wgmma_pipelining_hazards (`PRIMARY`)
- **DON'T:** NEVER pass wgmma.mma_async LHS matrix-A fragments directly from ldmatrix in registers across pipelined loop iterations without waiting for all prior wgmma groups.
- **WHEN:** On NVIDIA Hopper (sm_90) when Triton's WGMMAPipeline lowers a pipelined loop with an empty dot prologue (e.g., ldmatrix feeding wgmma.mma_async directly via if/concat).
- **WHY:** WGMMAPipeline.cpp sets warp_group_dot_wait pendings to properlyAsyncDots.size() - 1, which only guarantees the first wgmma.mma_async finished before the next iteration; prologue writes can overwrite input registers of later in-flight wgmma.mma_async instructions, causing a silent PTX RAW hazard.
- **PROOF:** triton-lang/triton#9433 ("RAW hazard with pipelined wgmma and LHS in register", WGMMAPipeline.cpp#L657-L666) ([source](https://github.com/triton-lang/triton/issues/9433))

### `HPC-105` — ptxas_hopper_codegen_bugs (`PRIMARY`)
- **DON'T:** NEVER ship Hopper sm_90a kernels using non-power-of-two integer modulos or masked tl.int16 arithmetic compiled with bundled ptxas 12.9.86 without differential device validation.
- **WHEN:** When compiling Triton kernels for H100 (sm_90a, PTX 8.8) with ptxas 12.9.86 containing explicit tl.int16 arithmetic under tl.where or non-power-of-two remainders narrowed to packed 16-bit ops.
- **WHY:** LLVM emits two add.s16x2 ops sharing the same immediate-loaded register (%r35 = 65537), and ptxas 12.9.86 miscompiles the second instruction into VIADD.16x2 R4, R4, 0x0, silently dropping the low-half addition (corrupting 16/256 or 256/1024 outputs) while TRITON_INTERPRET=1 and ptxas 13.3.33 remain exact.
- **PROOF:** triton-lang/triton#11581 ("ptxas 12.9.86 drops the immediate of a second add.s16x2: wrong results on H100", differential fuzzer) ([source](https://github.com/triton-lang/triton/issues/11581))

### `HPC-106` — hopper_wgmma_smem_padding (`PRIMARY`)
- **DON'T:** NEVER enable Hopper WGMMA (MMAv3) for N=8 TF32 tiles unless Triton's shared-memory allocator pads those tensors to 16 elements.
- **WHEN:** On NVIDIA H100 (sm_90) executing tightly packed shared-memory kernels (such as PyTorch Inductor GEMM/XLA fusions) with N=8 TF32 tile dimensions.
- **WHY:** Although the PTX ISA supports N=8 WGMMA, it requires 16-element SMEM padding. Without SMEM padding, the WGMMA descriptor reads out of bounds; isolated unit tests silently read zeroed slack SMEM, whereas dense Inductor fusions read garbage or exceed physical SMEM and crash with CUDA_ERROR_ILLEGAL_ADDRESS.
- **PROOF:** triton-lang/triton#10629 ("CUDA_ERROR_ILLEGAL_ADDRESS on H100 for N=8 TF32 (regression from #10234)") ([source](https://github.com/triton-lang/triton/issues/10629))

### `HPC-107` — triton_matmul_boundary_masking (`PRIMARY`)
- **DON'T:** NEVER compute Triton matmul tile row/column pointers using modular wrapping (% M or % N) instead of explicit boundary masks with other=0.0.
- **WHEN:** When implementing tiled GEMM kernels in Triton (including patterns copied from the official matmul tutorial) accumulating FP16/FP32 dot products across large K dimensions.
- **WHY:** Modular wrapping (pid_m * BLOCK_M + arange) % M causes out-of-tile threads to load valid-but-wrong rows/columns instead of zeros; even though tl.store masks out-of-bounds writes, tl.dot accumulates and rounds wrapped partial products into the accumulator, causing FP16 error to scale linearly with K (0.125 at K=8192).
- **PROOF:** triton-lang/triton#9839 ("Tutorial matmul: modular index wrapping causes FP16 error scaling with K (0.125 at K=8192)") ([source](https://github.com/triton-lang/triton/issues/9839))

### `HPC-108` — triton_multi_gpu_device_context (`PRIMARY`)
- **DON'T:** NEVER launch a Triton kernel on tensors residing on a non-zero GPU (e.g., cuda:1) without ensuring the active CUDA device matches the tensor's device.
- **WHEN:** In multi-GPU PyTorch/Triton workloads when passing tensors allocated on cuda:1 or higher to a @triton.jit kernel while the active device remains cuda:0.
- **WHY:** Triton's launch-time pointer check rejects tensors residing on a non-active secondary GPU as inaccessible, aborting execution with the misleading exception "ValueError: Pointer argument (at 0) cannot be accessed from Triton (cpu tensor?)".
- **PROOF:** triton-lang/triton#2441 ("Tensor on cuda device 1 cannot be accessed from Triton (cpu tensor?)") ([source](https://github.com/triton-lang/triton/issues/2441))

### `HPC-109` — triton_multidim_reduction_bugs (`PRIMARY`)
- **DON'T:** NEVER assume tl.max or tl.sum on >1D singleton-axis tensors (such as [16, 1] reduced to [1]) matches 1D reduction behavior across Triton 2.2.0.
- **WHEN:** When running tl.max() or tl.sum() reductions over tensors with rank > 1 (e.g., shape [16, 1] reduced to [1]) in Triton 2.2.0.
- **WHY:** In Triton 2.2.0, reductions on >1D tensors silently produce wrong values (such as tl.max returning 1.004396 instead of the true max 1.745240 on a [16, 1] tensor) while 1D tensors and Triton 2.1.0 compute accurately, causing silent numerical corruption.
- **PROOF:** triton-lang/triton#3013 ("Incorrect result of tl.max() in Triton2.2.0") ([source](https://github.com/triton-lang/triton/issues/3013))

### `HPC-110` — triton_associative_scan_ordering (`PRIMARY`)
- **DON'T:** NEVER use tl.associative_scan with a non-commutative operator (such as packed cumulative EMA) without verifying operand ordering for sequence lengths >= 128.
- **WHEN:** When implementing non-commutative associative scans in Triton (e.g., cumulative EMA (x_a, gamma_a) (+) (x_b, gamma_b) packed in int64) on sequences of length >= 128.
- **WHY:** tl.associative_scan applies reversed operand order combine_fn(b, a) during intra-chunk accumulation but combine_fn(a, b) during inter-chunk merging; flipping operands fixes sequence_length <= 64, whereas at length >= 128 the first 64 values pass while the second 64 are always wrong.
- **PROOF:** triton-lang/triton#2359 ("associative_scan gives incorrect result for non-commutative operator") ([source](https://github.com/triton-lang/triton/issues/2359))

### `HPC-111` — triton_int64_float32_abs_miscompile (`PRIMARY`)
- **DON'T:** NEVER chain int64 negation, .to(tl.float32), and tl.abs() in affected Triton/Inductor kernels without validating sign-bit handling.
- **WHEN:** When lowering fused Triton kernels that load tl.int64 values, negate them (-tmp0), convert via .to(tl.float32), and apply tl.abs().
- **WHY:** The fused sequence -tmp0 -> tmp1.to(tl.float32) -> tl.abs(tmp2) miscompiles so that tl.abs fails to clear the negative sign on x=1 (int64), silently storing [-1.0, -1.0, -1.0, -1.0] instead of [1.0, 1.0, 1.0, 1.0].
- **PROOF:** triton-lang/triton#1337 ("Type conversion and tl.abs produces wrong result", TorchInductor triton_fused__to_copy_abs_neg_0 repro) ([source](https://github.com/triton-lang/triton/issues/1337))

### `HPC-112` — benchmarking_live_verification (`PRIMARY`)
- **DON'T:** DO NOT run benchmarks in passive "fire-and-forget" mode and present only benchmark output scores without running live OS profiling tools during execution.
- **WHEN:** When evaluating server platforms, programming stacks, databases, or storage/application vendors via benchmarks.
- **WHY:** Passive benchmarking frequently measures B while claiming to benchmark A and concluding C, producing impressive comparative bar charts that are wrong or misleading almost every time and drive costly architectural choices.
- **PROOF:** Brendan Gregg's "Active Benchmarking & Benchmarking Crimes" essay, noting countless slide decks and blog posts with passive bar charts that failed under investigation because no supporting live analysis was performed. ([source](https://www.brendangregg.com/activebenchmarking.html))

### `HPC-113` — benchmarking_bottleneck_attribution (`PRIMARY`)
- **DON'T:** NEVER accept or publish a benchmark result without identifying the true limiting factor (why it scored X and not 2X) with live tool evidence such as pidstat -t 1 or prstat -mLc 1.
- **WHEN:** When reporting or reviewing comparative performance benchmark numbers for hardware or software stacks.
- **WHY:** Without live per-thread CPU or I/O evidence proving what saturated, teams falsely attribute single-threaded client bottlenecks or host CPU limits to the target filesystem, database, or server platform.
- **PROOF:** Brendan Gregg's "Active Benchmarking" checklist, citing file system benchmarks actually limited by server CPU speed and single-threaded benchmark binaries, proven via Linux "pidstat -t 1" or Solaris "prstat -mLc 1". ([source](https://www.brendangregg.com/activebenchmarking.html))

### `HPC-114` — benchmarking_statistical_validation (`PRIMARY`)
- **DON'T:** NEVER perform statistical analysis (e.g., in R or CoV checks) on post-run benchmark numbers before active benchmarking with iostat and live tools confirms the target was actually tested.
- **WHEN:** When analyzing raw benchmark numbers to build confidence intervals or validate performance test conclusions.
- **WHY:** Applying sound statistical methods to invalid or misdirected benchmark runs makes false conclusions appear mathematically trustworthy, compounding bad decisions unless excessive CoV happens to flag the run as broken.
- **PROOF:** Brendan Gregg's "Active Benchmarking" section on Statistical Analysis ("iostat first, R later"), warning that sound statistics frequently validate benchmarks that tested the wrong target. ([source](https://www.brendangregg.com/activebenchmarking.html))

### `HPC-115` — benchmarking_steady_state_duration (`PRIMARY`)
- **DON'T:** DO NOT judge system capacity from brief, transient benchmark executions when a steady-state workload configured to run for hours is needed to analyze all components.
- **WHEN:** When running an active benchmark to isolate steady-state system limiters across CPUs, disks, and networks.
- **WHY:** Short runs terminate before steady-state behavior stabilizes and leave insufficient time to run secondary OS diagnostic tools across all hardware and software layers to expose the true bottleneck.
- **PROOF:** Brendan Gregg's "Active Benchmarking" summary, advising configuring benchmarks to run in a steady state for hours so all involved components can be analyzed live with other tools. ([source](https://www.brendangregg.com/activebenchmarking.html))

### `HPC-116` — benchmarking_source_and_env_hygiene (`PRIMARY`)
- **DON'T:** DO NOT run a comparative benchmark without first auditing its source code, Makefiles, compiler flags, client/server version parity, resource controls, and network path.
- **WHEN:** When setting up comparative benchmarks between systems, filesystems, or client-server architectures.
- **WHY:** Uninspected benchmark builds and environments silently skew results via single-threaded binaries, mismatched client/server software versions, software resource throttles, client-server network bottlenecks, noisy neighbors, or testing raw disk I/O instead of file system I/O.
- **PROOF:** Brendan Gregg's "Active Benchmarking" Problem Checklist (including his Bonnie++ analysis on SmartOS/illumos and Fedora/Linux), cataloging seven recurring benchmark invalidation traps. ([source](https://www.brendangregg.com/activebenchmarking.html))

### `HPC-117` — systems_performance_triage_use_method (`PRIMARY`)
- **DON'T:** DO NOT begin a serious server performance investigation by staring at whatever pre-collected dashboard metrics exist and trying to reason backwards.
- **WHEN:** When triaging a production server performance issue across CPUs, memory, network, storage, controllers, and interconnects.
- **WHY:** Working backwards from partial pre-existing metrics leaves critical blind spots on uninstrumented resources; iterating every resource for Utilization, Saturation, and Errors solves ~80% of server issues with ~5% effort and converts unknown-unknowns into known-unknowns.
- **PROOF:** Brendan Gregg's "The USE Method" (modeled on the 1969 Boeing 707 Emergency Checklist), explaining how question-first resource checklists catch bottlenecks missed by metric-first debugging. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-119` — systems_recoverable_error_blindspot (`PRIMARY`)
- **DON'T:** DO NOT ignore recoverable hardware or device error counters (NIC late collisions, soft/hard storage errors, correctable CPU cache ECC events) just because requests eventually succeed.
- **WHEN:** When investigating degraded throughput or latency on servers with redundant device pools or retry-capable I/O paths.
- **WHY:** Recoverable errors trigger silent operation retries or drop failed devices out of redundant pools, severely degrading overall performance while leaving no fatal application crash to point at the failing component.
- **PROOF:** Brendan Gregg's "The USE Method" ("Metrics" & "Harder Metrics"), detailing how fifty NIC late collisions, storage soft/hard errors, or correctable CPU cache ECC faults degrade performance invisibly via retries and degraded redundancy. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-120` — systems_cache_vs_queue_ordering (`PRIMARY`)
- **DON'T:** DO NOT start bottleneck triage by tuning hardware cache hit rates (such as CPU caches or MMU TLB/TSB) before ruling out systemic queueing resource saturation with the USE Method.
- **WHEN:** When prioritizing performance diagnostics across CPUs, memory, storage, and hardware caches under heavy load.
- **WHY:** Unlike service-request queueing resources that suffer severe performance degradation under high utilization and saturation, hardware caches actually improve performance under high utilization, so tuning caches early misses the real systemic bottleneck.
- **PROOF:** Brendan Gregg's "The USE Method" ("Resource List"), explaining why MMU TLB/TSB and CPU caches are excluded from the initial USE queueing checklist and checked only after systemic bottlenecks are ruled out. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-121` — systems_interconnect_and_bus_saturation (`PRIMARY`)
- **DON'T:** DO NOT omit CPU, memory, and I/O interconnects or storage/network controllers from bottleneck checks; map maximum bus bandwidths on a Functional Block Diagram and inspect interconnect counters.
- **WHEN:** When diagnosing elusive server bottlenecks or designing hardware architectures before physical components are fixed.
- **WHY:** Interconnect saturation (observable via memory stall cycles, high CPI, or Intel uncore bus counters) cannot be easily fixed in software once deployed—often requiring mainboard upgrades or zero-copy rewrites—whereas annotating bus max bandwidths on a Functional Block Diagram exposes limits before any measurement.
- **PROOF:** Brendan Gregg's "The USE Method" ("Functional Block Diagram" & "Harder Metrics"), citing Sun Fire V480 bus diagrams and custom counter scripts like "amd64htcpu" for HyperTransport. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-122` — systems_dual_resource_storage_and_memory (`PRIMARY`)
- **DON'T:** DO NOT check storage devices solely for I/O busy percent and wait queues while neglecting capacity exhaustion, and DO NOT mistake failed malloc() calls for physical RAM exhaustion.
- **WHEN:** When auditing storage and memory resources using USE Method metrics on Unix/Linux servers.
- **WHY:** Storage devices act as both service-request queueing resources (I/O) and population capacity resources, either of which can stall a host; meanwhile, physical memory saturation manifests as anonymous paging, thread swapping, and page scanning, whereas failed malloc() calls usually reflect virtual memory exhaustion.
- **PROOF:** Brendan Gregg's "The USE Method" ("Resource List", "Metrics", and "Harder Metrics"), distinguishing storage I/O vs capacity bottlenecks and physical paging/swapping vs virtual malloc() errors. ([source](https://www.brendangregg.com/usemethod.html))

### `HPC-125` — linux_load_average_cpu_count_heuristic (`PRIMARY`)
- **DON'T:** DO NOT automatically diagnose a CPU performance problem simply because Linux load averages exceed the host CPU count, without corroborating with run-queue and I/O metrics.
- **WHEN:** When triaging alerts triggered because 1/5/15-minute Linux load averages exceed logical CPU count.
- **WHY:** Because Linux load averages conflate runnable CPU demand with uninterruptible I/O or lock waits and exponentially damp prior spikes, exceeding CPU count is ambiguous on its own and misleads operators into scaling CPUs when I/O or lock contention is the bottleneck.
- **PROOF:** Brendan Gregg's "Linux Load Averages: Solving the Mystery", explicitly qualifying "higher than your CPU count" as "(it depends)" and noting load averages are difficult to interpret without companion metrics. ([source](https://www.brendangregg.com/blog/2017-08-08/linux-load-averages.html))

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
