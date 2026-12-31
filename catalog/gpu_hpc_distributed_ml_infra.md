# GPU Kernels, CUDA, HPC & Distributed ML Infra — Negative-Space Constraints (`37` verified)

> Warp divergence, bank conflicts, NUMA/false sharing, silent data corruption & NCCL deadlocks  
> **Compressed constraints:** `37` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (26)

### `HPC-001` — collective_communication
- **DON'T:** Do NOT allow distributed deep learning workloads using non-preemptive collective libraries like NCCL to invoke multiple GPU collectives in inconsistent orders across ranks.
- **WHEN (Context/Regime):** Executing concurrent or overlapping GPU collective communication operations across multiple GPUs in distributed DNN training.
- **WHY IT BREAKS:** Without bottom-library-level preemption for GPU collectives, out-of-order collective invocations across GPUs create a circular wait where each rank blocks indefinitely waiting on another rank's collective.
- **PROOF:** arXiv:2303.06324v2 ("Comprehensive Deadlock Prevention for GPU Collective Communication") established that circular collective dependencies cause permanent GPU collective deadlocks when applications do not enforce a globally consistent invocation order, requiring bottom-library-level collective preemption (DFCCL) to eliminate deadlocks without strict ordering. ([source](http://arxiv.org/abs/2303.06324v2))

### `HPC-002` — cuda_synchronization
- **DON'T:** Do NOT rely solely on normal dynamic execution or runtime tests to detect CUDA synchronization bugs.
- **WHEN (Context/Regime):** Testing or verifying correctness of barrier and shared-memory synchronization in CUDA GPU kernels.
- **WHY IT BREAKS:** CUDA-specific thread-scheduling characteristics mask race conditions and synchronization defects during ordinary execution runs, whereas bytecode-level memory-access simulation deterministically exposes conflicting accesses.
- **PROOF:** arXiv:1905.01833v3 ("Characterizing and Detecting CUDA Program Bugs") studied 319 bugs across 5 popular CUDA GitHub projects and showed that simulating LLVM bytecode memory accesses (Simulee) uncovered 20/27 studied synchronization bugs plus 26 previously unknown synchronization bugs (10 developer-confirmed) that escaped standard testing. ([source](http://arxiv.org/abs/1905.01833v3))

### `HPC-003` — distributed_ml_debugging
- **DON'T:** Do NOT assume observed failure symptoms in distributed LLM frameworks (DeepSpeed, Megatron-LM, Colossal-AI) localize to the component where the error surfaces.
- **WHEN (Context/Regime):** Diagnosing crashes, hangs, or degraded performance in multi-GPU LLM training and inference frameworks.
- **WHY IT BREAKS:** Distributed allocation strategy bugs and cross-component communication faults propagate across ranks and layers before surfacing, misleading single-component debugging.
- **PROOF:** arXiv:2506.10426v1 ("Towards Understanding Bugs in Distributed Training and Inference Frameworks for Large Language Models") analyzed 308 fixed bugs across DeepSpeed, Megatron-LM, and Colossal-AI and found a consistent disconnect between symptoms and root causes driven by allocation strategy errors, distributed communication errors, and cross-component interactions. ([source](http://arxiv.org/abs/2506.10426v1))

### `HPC-004` — distributed_training_scheduling
- **DON'T:** Do NOT use a single static data-allocation or straggler-mitigation strategy across both dedicated and non-dedicated distributed training clusters.
- **WHEN (Context/Regime):** Running large-scale distributed training on clusters subject to resource contention or hardware heterogeneity.
- **WHY IT BREAKS:** Different straggler causes (contention in non-dedicated clusters vs. hardware heterogeneity in dedicated clusters) require distinct dynamic data sharding and fault-tolerance policies; static or single-mode mitigation leaves fast workers stalled.
- **PROOF:** arXiv:2404.09679v1 ("AntDT: A Self-Adaptive Distributed Training Framework for Leader and Straggler Nodes") showed that prior fixed straggler handlers fail across diverse straggler types, whereas separating cluster-specific adaptive policies (AntDT-ND vs. AntDT-DD) with stateful dynamic sharding outperformed SOTA by >3x and cut Alipay homepage ranking training from 27.8 hours to 5.4 hours. ([source](http://arxiv.org/abs/2404.09679v1))

### `HPC-005` — floating_point_numerics
- **DON'T:** DO NOT add small floating-point increments to large-magnitude accumulators assuming uniform numeric spacing across exponents.
- **WHEN (Context/Regime):** Fixed-significand floating-point arithmetic combining values separated by orders of magnitude.
- **WHY IT BREAKS:** Representable spacing varies with the exponent rather than staying uniform, so rounding the sum to the fixed significand width truncates or drops low-order digits of the smaller operand.
- **PROOF:** Non-uniform floating-point spacing and significand rounding loss (e.g., 12.345 + 1.0001 rounding to 13.345 in 5-digit significand FP) ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `HPC-006` — floating_point_numerics
- **DON'T:** NEVER assume non-terminating fractions or values exceeding the significand width are represented exactly in floating-point arithmetic.
- **WHEN (Context/Regime):** Any base-2 or base-10 floating-point computation with repeating fractions or numbers requiring more digits than the format's significand.
- **WHY IT BREAKS:** A fixed-length significand encodes only a finite subset of real numbers and rounds every non-representable value or arithmetic output to a nearby representable floating-point number.
- **PROOF:** Fixed-significand floating-point rounding approximation (e.g., 1/3 or 7716/625 in 5-digit decimal FP) ([source](https://en.wikipedia.org/wiki/Floating-point_arithmetic))

### `HPC-007` — gpu_memory_subsystem_architecture
- **DON'T:** Do NOT assume obfuscating GPU memory coalescing to stop timing side channels requires sacrificing cryptographic throughput or keeping Miss Status Holding Registers (MSHRs) isolated per warp.
- **WHEN (Context/Regime):** Designing GPU microarchitectural defenses against coalescing timing attacks without degrading crypto kernel latency.
- **WHY IT BREAKS:** Avoiding coalescing randomization out of performance fears leaves the key-dependent transaction signal intact, whereas cross-warp merging in a hierarchical MSHR recoups and exceeds the obfuscation overhead (+7% throughput) while lowering the attacker's signal-to-noise ratio.
- **PROOF:** In 'Hardware/Software Obfuscation against Timing Side-channel Attack on a GPU' (arXiv:2007.16175v1), randomizing coalescing-unit width, permuting data structures, and introducing a hierarchical MSHR that merges transactions across different warps increased attack effort up to 1433x / 178x while simultaneously improving encryption/decryption performance by up to 7%. ([source](http://arxiv.org/abs/2007.16175v1))

### `HPC-008` — gpu_numerical_correctness
- **DON'T:** Do NOT rely on runtime error traps or generic input sampling to validate GPU mathematical kernels against numerical bugs.
- **WHEN (Context/Regime):** Testing or maintaining GPU mathematical functions used in deep learning and scientific computing libraries.
- **WHY IT BREAKS:** GPU kernels lack reliable built-in numerical error-checking mechanisms and test oracles, so edge-case input values/types interact with GPU-specific programming conventions to produce silent incorrect outputs or crashes under standard tests.
- **PROOF:** arXiv:2611.05121v1 ("An Investigation on Numerical Bugs in GPU Programs Towards Automated Bug Detection") analyzed 397 real-world GPU numerical bugs from GitHub and built GPU-NBDetect, uncovering 226 bugs across 186 mathematical functions in 4 libraries (60 developer-confirmed) that depended on specific input values/types and lacked runtime error-checking mechanisms or test oracles. ([source](http://arxiv.org/abs/2611.05121v1))

### `HPC-009` — gpu_quantized_arithmetic
- **DON'T:** Do NOT use unweighted row-and-column checksum ABFT (such as TR-ABFT) to guarantee SDC detection in quantized integer GPU GEMMs.
- **WHEN (Context/Regime):** Protecting integer GPU matrix multiplications against silent tensor-core faults.
- **WHY IT BREAKS:** Zero-sum error patterns arranged along row and column axes cancel identically in unweighted row/column checksums, passing ABFT verification undetected despite corrupting the output matrix.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") proved on an NVIDIA H100 that unweighted row/column checksums are blind by construction to error patterns that cancel on both axes (including constructed patterns TR-ABFT never detects), whereas a randomized Freivalds gate over 3 points in a 61-bit prime field bounds miss probability to <= 2^-141. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-010` — gpu_quantized_arithmetic
- **DON'T:** Do NOT rely on binary-verdict ABFT or weighted grid codes when multiple colliding SDC errors per row must be localized and repaired in quantized GEMMs.
- **WHEN (Context/Regime):** Diagnosing or correcting multi-bit/colliding faults inside quantized integer GEMM outputs without blind recomputation.
- **WHY IT BREAKS:** Binary ABFT discards localization information entirely, and weighted grid codes lack sufficient algebraic syndrome structure to uniquely solve for multiple colliding error positions and magnitudes within a row.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") showed on NVIDIA H100 that binary ABFT cannot identify error locations/magnitudes and weighted grid codes detect patterns they cannot correct, requiring multi-prime per-row power-sum syndromes decoded via Berlekamp-Massey, Chien search, and Forney to recover up to 4 colliding errors per row. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-011` — gpu_quantized_arithmetic
- **DON'T:** Do NOT choose in-place syndrome repair over full GEMM recomputation to reduce recovery latency after an SDC gate fires on GPU GEMMs.
- **WHEN (Context/Regime):** Handling a detected SDC in a trailing-verification GEMM pipeline on data-center GPUs (N=16384 to N=65536).
- **WHY IT BREAKS:** Decoding multi-prime syndromes (diagnosis) takes longer than re-executing the highly optimized vendor cuBLASLt GEMM kernel, so in-place patching increases recovery latency rather than saving time.
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") measured recovery across four matrix sizes and seven fault classes on an NVIDIA H100 and found that recomputing the cuBLASLt GEMM was faster than in-place recovery in every configuration tested because diagnosis dominates recovery cost. ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-012` — gpu_quantized_arithmetic
- **DON'T:** Do NOT extrapolate large-matrix Freivalds GEMM verification overhead (11% at N=65536) to medium/smaller GEMM shapes.
- **WHEN (Context/Regime):** Budgeting throughput overhead for trailing Freivalds SDC verification kernels on quantized GPU workloads.
- **WHY IT BREAKS:** Verification time scales less favorably relative to vendor GEMM compute at smaller matrix sizes, causing nearly 4.5x higher relative latency overhead at N=16384 (49%) than at N=65536 (11%).
- **PROOF:** arXiv:2609.19743v1 ("Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic") benchmarked a 3-point 61-bit-prime Freivalds gate on NVIDIA H100 and measured its cost at 49% of cuBLASLt GEMM time at N=16384 versus 11% at N=65536 (and 30% end-to-end throughput cost in an INT8 medical LLM). ([source](http://arxiv.org/abs/2609.19743v1))

### `HPC-013` — gpu_reliability_modeling
- **DON'T:** Do NOT estimate application-level GPU soft-error SDC rates using only a single-level fault model (low-level particle-strike injection alone or architectural-level injection alone).
- **WHEN (Context/Regime):** Evaluating application-level soft-error SDC rates for high-performance or safety-critical GPU workloads.
- **WHY IT BREAKS:** Single-level models ignore either hardware masking from unprotected low-level state to architectural state or program-level masking from architectural state to final outputs, inflating predicted failure rates and distorting comparative trends.
- **PROOF:** arXiv:2005.01445v1 ("Estimating Silent Data Corruption Rates Using a Two-Level Model") demonstrated on GPU architectures that using only one of the two modeling levels (strike-to-architecture manifestation vs. architecture-to-output propagation) overestimates SDC rates and produces different resilience trends. ([source](http://arxiv.org/abs/2005.01445v1))

### `HPC-014` — gpu_silent_data_corruption
- **DON'T:** Do NOT rely on NaN, +INF, or -INF checks as the primary detector for GPU Silent Data Corruption (SDC) in LLM training or CUDA workloads.
- **WHEN (Context/Regime):** Monitoring large-scale GPU training or CUDA kernel outputs for hardware-induced Silent Data Corruption.
- **WHY IT BREAKS:** 98.99% of gate-level stuck-at SDC outcomes manifest as valid finite numbers rather than NaN/+INF/-INF, so exception-value guards silently pass corrupted tensors downstream.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") ran >3M simulator hours of gate-level stuck-at fault injection across 63 CUDA micro-benchmarks on a production data-center GPU and found NaN/+INF/-INF accounted for only 1.01% of SDC outcomes. ([source](http://arxiv.org/abs/2605.04213v1))

### `HPC-015` — gpu_silent_data_corruption
- **DON'T:** Do NOT assume GPU SDC memory or output corruptions are spatially independent or uniformly distributed across threads and addresses.
- **WHEN (Context/Regime):** Designing software-based GPU fault injection or checksum/ECC protection schemes for CUDA kernels.
- **WHY IT BREAKS:** Shared hardware execution units cause stuck-at faults to induce warp-aligned spatial correlation and periodic address corruptions, violating uniform-random error assumptions.
- **PROOF:** arXiv:2605.04213v1 ("The Anatomy of Silent Data Corruption: GPU Error Pattern Study and Modeling Guidance") extracted gate-level GPU SDC profiles across 63 CUDA micro-benchmarks and found warp-aligned spatial correlation and periodicity in corruption addresses. ([source](http://arxiv.org/abs/2605.04213v1))

### `HPC-016` — llm_training_reliability
- **DON'T:** Do NOT extrapolate LLM training resilience observed under low-frequency faults or one numeric format (e.g., BF16/FP16) to FP8 or moderate fault rates on critical datapaths.
- **WHEN (Context/Regime):** Running or certifying LLM pre-training across mixed/reduced precisions (FP16, BF16, FP8) on aging or defect-prone GPU silicon.
- **WHY IT BREAKS:** Permanent hardware fault sensitivity varies sharply by datapath and numeric format; even moderate fault rates that appear benign in one regime cause catastrophic training divergence when hitting critical datapaths or vulnerable precisions.
- **PROOF:** arXiv:2604.10390v2 ("LLM-PRISM: Characterizing Silent Data Corruption from Permanent GPU Faults in LLM Training") evaluated 7,664 Megatron-LM runs across FP16, BF16, and FP8 coupled with RTL-level GPU fault simulation, finding highly non-uniform fault impact where critical datapaths and specific precision formats trigger catastrophic divergence even at moderate fault rates. ([source](http://arxiv.org/abs/2604.10390v2))

### `HPC-017` — llm_training_reliability
- **DON'T:** Do NOT rely exclusively on system-level hardware or OS error reporting to guard LLM pre-training against matrix-multiply SDC.
- **WHEN (Context/Regime):** Pre-training LLMs on large GPU fleets where intermittent matrix-multiply hardware faults can occur.
- **WHY IT BREAKS:** Intermittent SDC in matrix-multiply datapaths generates no system-level hardware interrupt or ECC trap, allowing corrupted gradient updates to silently enter optimizer state.
- **PROOF:** arXiv:2604.00726v1 ("Exploring Silent Data Corruption as a Reliability Challenge in LLM Training") injected intermittent faults into GPU matrix-multiply instructions during LLaMA (60M, 350M, 1.3B) pre-training and demonstrated that hardware-induced faults bypass system-level detection mechanisms while corrupting gradients and parameters. ([source](http://arxiv.org/abs/2604.00726v1))

### `HPC-018` — llm_training_reliability
- **DON'T:** Do NOT dismiss short-lived spikes in loss, gradient norm, or attention logits during LLM pre-training as benign stochastic noise without recomputing the affected step.
- **WHEN (Context/Regime):** Detecting anomalous transient spikes in loss, gradient norm, or attention logits during LLM pre-training.
- **WHY IT BREAKS:** Even if a spike is brief and does not immediately emit NaNs, committing the corrupted gradient update permanently perturbs model weights and can trigger downstream divergence or NaN propagation.
- **PROOF:** arXiv:2604.00726v1 ("Exploring Silent Data Corruption as a Reliability Challenge in LLM Training") observed across LLaMA 60M/350M/1.3B runs that locally originating matrix-multiply SDCs manifest as short-lived spikes in loss, gradient norm, and attention logits that cause persistent parameter divergence or NaN propagation, and that recomputing the most recent step upon detection mitigates the corruption. ([source](http://arxiv.org/abs/2604.00726v1))

### `HPC-019` — memory_hierarchy_thrashing
- **DON'T:** NEVER overcommit physical RAM with aggregate active working sets exceeding total real storage page frames.
- **WHEN (Context/Regime):** Paged virtual memory systems where concurrent processes' frequently accessed pages outgrow physical RAM capacity.
- **WHY IT BREAKS:** Once working sets pass the critical RAM page-frame threshold, resolving each page fault evicts pages that must immediately be re-read from disk, causing paging overhead to overwhelm application computation and collapse throughput indefinitely.
- **PROOF:** Virtual-memory working-set thrashing collapse ([source](https://en.wikipedia.org/wiki/Thrashing_%28computer_science%29))

### `HPC-020` — memory_reliability
- **DON'T:** NEVER run critical databases, industrial control workloads, or infrastructural memory caches on non-ECC memory.
- **WHEN (Context/Regime):** Production memory subsystems where stored bit flips and silent data corruption cannot be tolerated.
- **WHY IT BREAKS:** Non-ECC memory cannot detect flipped bits, silently returning corrupted words on read that differ from the data originally written.
- **PROOF:** Silent bit-flip data corruption in non-ECC memory vs. single-bit error immunity in ECC memory ([source](https://en.wikipedia.org/wiki/ECC_memory))

### `HPC-021` — memory_reliability
- **DON'T:** DO NOT rely on parity-enabled non-ECC memory to maintain error-free operation under single-bit flips.
- **WHEN (Context/Regime):** Systems substituting parity-checked non-ECC memory for full error correction code (ECC) DRAM.
- **WHY IT BREAKS:** Parity support on non-ECC memory detects bit corruption without an error correction code to reconstruct the flipped bit, leaving the read word uncorrectable.
- **PROOF:** Non-ECC parity error-detection-only limitation ([source](https://en.wikipedia.org/wiki/ECC_memory))

### `HPC-022` — mixed_precision_fp16
- **DON'T:** NEVER store or accumulate values outside the ±65,504 range in IEEE 754-2008 binary16 (FP16).
- **WHEN (Context/Regime):** 16-bit half-precision binary floating-point storage and arithmetic using a 5-bit exponent.
- **WHY IT BREAKS:** The 5-bit exponent in IEEE 754-2008 binary16 bounds representable magnitudes strictly to ±65,504.
- **PROOF:** IEEE 754-2008 binary16 (FP16) ±65,504 dynamic range limit ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-023` — mixed_precision_fp16
- **DON'T:** DO NOT accumulate or compare values near 1.0 with step increments finer than 1/1024 in IEEE 754-2008 binary16 (FP16).
- **WHEN (Context/Regime):** FP16 reductions, weights, or numerical updates operating around magnitude 1.0.
- **WHY IT BREAKS:** Because the minimum representable binary16 number strictly greater than 1 is 1 + 1/1024, smaller increments cannot be resolved and round away.
- **PROOF:** IEEE 754-2008 binary16 minimum representable value above 1 (1 + 1/1024) ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-024` — parallel_scaling
- **DON'T:** DO NOT add parallel processors or optimize a single subsystem expecting proportional end-to-end speedup when the unimproved fraction dominates runtime.
- **WHEN (Context/Regime):** Fixed-problem-size parallel execution where only a fraction of total execution time runs on the accelerated or parallelized component.
- **WHY IT BREAKS:** Overall performance improvement is bounded by the fraction of time the improved part is actually used, so the unimproved serial fraction caps total speedup regardless of added compute resources.
- **PROOF:** Amdahl's law (AFIPS Spring Joint Computer Conference, 1967) ([source](https://en.wikipedia.org/wiki/Amdahl%27s_law))

### `HPC-025` — performance_modeling
- **DON'T:** DO NOT prioritize compute-throughput optimizations on a kernel operating below the roofline model's memory-bandwidth ceiling.
- **WHEN (Context/Regime):** Kernels whose arithmetic intensity places their attainable performance beneath the sloped memory-bandwidth roof rather than the flat peak-compute roof.
- **WHY IT BREAKS:** Kernel performance is strictly bounded below both platform-specific ceilings; without improving locality or arithmetic intensity to raise the bandwidth ceiling, compute-side optimizations cannot surpass memory-bandwidth starvation.
- **PROOF:** Roofline model memory-bandwidth ceiling bottleneck ([source](https://en.wikipedia.org/wiki/Roofline_model))

### `HPC-026` — virtual_memory
- **DON'T:** DO NOT touch unmapped or disk-backed virtual memory pages inside latency-critical execution paths without prior mapping and resident preparation.
- **WHEN (Context/Regime):** Processes accessing virtual memory pages lacking an active virtual-address mapping or resident physical RAM backing.
- **WHY IT BREAKS:** The memory management unit raises a page-fault exception that traps to the operating system kernel to install the virtual mapping and potentially load the page contents from disk backup.
- **PROOF:** MMU page-fault exception kernel trap and disk-backing load latency ([source](https://en.wikipedia.org/wiki/Page_fault))

## Tier A — Repeated Empirical Failure Modes & Postmortems (7)

### `HPC-027` — cache_coherency
- **DON'T:** DO NOT place independently read-only or thread-private data inside the same cache block as data actively mutated by another processor.
- **WHEN (Context/Regime):** Multiprocessor systems with distributed, coherent caches managing memory at fixed cache-block granularity.
- **WHY IT BREAKS:** The caching protocol is unaware of independent sub-block fields and forces the non-mutating participant to repeatedly reload the entire cache block without logical necessity, incurring true-sharing coherence overhead.
- **PROOF:** False sharing cache-block coherence invalidation overhead ([source](https://en.wikipedia.org/wiki/False_sharing))

### `HPC-028` — cpu_gpu_microarchitecture
- **DON'T:** DO NOT deepen a microprocessor instruction pipeline without pairing it with a commensurately accurate branch predictor for conditional jumps.
- **WHEN (Context/Regime):** Pipelined microprocessors with 10 to 20 pipeline stages between instruction fetch and conditional-jump resolution in the execute stage.
- **WHY IT BREAKS:** A conditional jump outcome is unknown until it passes the execute stage, forcing speculative fetch and execution; every misprediction discards all speculatively or partially executed instructions and restarts the pipeline, wasting clock cycles equal to the fetch-to-execute stage depth (10–20 clock cycles).
- **PROOF:** Branch misprediction pipeline flush penalty (10–20 clock-cycle stall in modern long-pipeline microprocessors). ([source](https://en.wikipedia.org/wiki/Branch_predictor))

### `HPC-029` — distributed_ml_training
- **DON'T:** DO NOT train deep feedforward networks or long-sequence recurrent neural networks unfolded via backpropagation through time (BPTT) with hyperbolic tangent (tanh) activations alone.
- **WHEN (Context/Regime):** Multi-layer feedforward networks or RNNs unfolded into one layer per sequence time-step during backpropagation, where tanh activation derivatives lie in [0, 1].
- **WHY IT BREAKS:** Backpropagation computes earlier-layer weight updates via repeated chain-rule multiplications across every downstream layer or unfolded time-step; multiplying derivatives in [0, 1] shrinks earlier-layer gradients exponentially relative to later layers, destabilizing, slowing, or halting training.
- **PROOF:** Vanishing gradient problem (and inverse exploding gradient problem), formally identified in Hochreiter's 1991 diplom thesis. ([source](https://en.wikipedia.org/wiki/Vanishing_gradient_problem))

### `HPC-030` — memory_hierarchy_thrashing
- **DON'T:** DO NOT perform unpartitioned random accesses across huge data structures whose working set exceeds RAM or cache capacity.
- **WHEN (Context/Regime):** Programs executing random memory traversals over oversized data structures across virtual memory or lower cache hierarchy levels.
- **WHY IT BREAKS:** A large, non-local working set triggers continual page faults or cache evictions, forcing the system to spend the majority of execution time fetching and evicting resources rather than computing.
- **PROOF:** Random-access working-set thrashing and cache-level thrashing ([source](https://en.wikipedia.org/wiki/Thrashing_%28computer_science%29))

### `HPC-031` — mixed_precision_fp16
- **DON'T:** DO NOT use 16-bit FP16 storage for numerical applications where higher precision is essential outside tolerant domains like image processing and neural networks.
- **WHEN (Context/Regime):** Scientific or general numerical workloads requiring tight precision across wide dynamic ranges.
- **WHY IT BREAKS:** Compressing floating-point values into 2 bytes with a 5-bit exponent severely restricts both representable range and significand resolution relative to higher-precision formats.
- **PROOF:** IEEE 754-2008 binary16 low-precision storage domain constraint ([source](https://en.wikipedia.org/wiki/Half-precision_floating-point_format))

### `HPC-032` — numa_architecture
- **DON'T:** DO NOT place a processor's active working memory on a non-local NUMA node instead of its node-local memory.
- **WHEN (Context/Regime):** Multiprocessing NUMA systems where memory access time depends on physical memory placement relative to the processor.
- **WHY IT BREAKS:** Accessing memory attached to another processor or shared across processors is slower than accessing local memory and increases contention traffic on the memory bus.
- **PROOF:** Non-uniform memory access (NUMA) remote-memory latency and memory-bus traffic penalty ([source](https://en.wikipedia.org/wiki/Non-uniform_memory_access))

### `HPC-033` — numa_architecture
- **DON'T:** DO NOT run low-locality or high-lock-contention workloads across NUMA nodes expecting symmetric multiprocessing (SMP) scaling.
- **WHEN (Context/Regime):** Parallel workloads with frequent cross-node synchronization or scattered memory access running on NUMA servers.
- **WHY IT BREAKS:** NUMA only delivers performance benefits when processors operate primarily within their own local cache node with low lock contention; scattered access and lock contention force repeated slow non-local bus transfers.
- **PROOF:** NUMA locality-of-reference and lock-contention scaling bottleneck ([source](https://en.wikipedia.org/wiki/Non-uniform_memory_access))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (4)

### `HPC-034` — memory_bandwidth
- **DON'T:** DO NOT budget or model kernel memory throughput using advertised theoretical peak memory bandwidth.
- **WHEN (Context/Regime):** Performance estimation for data-intensive reads/stores on semiconductor memory systems.
- **WHY IT BREAKS:** Advertised memory bandwidth is a theoretical upper bound that real workloads are guaranteed not to reach; sustained observed bandwidth is strictly lower and varies with the kernel's memory access pattern.
- **PROOF:** Theoretical peak vs. access-pattern-dependent sustained memory bandwidth ceiling ([source](https://en.wikipedia.org/wiki/Memory_bandwidth))

### `HPC-035` — parallel_scaling
- **DON'T:** DO NOT apply Amdahl's fixed-problem-size speedup limit to size-scaled parallel workloads.
- **WHEN (Context/Regime):** Parallel workloads whose problem size grows proportionally with available computing resources.
- **WHY IT BREAKS:** Amdahl's law assumes a fixed problem size and yields pessimistic scaling predictions that ignore the higher effective speedup achieved when problem size scales with processor count.
- **PROOF:** Gustafson–Barsis's law (Reevaluating Amdahl's Law, 1988) ([source](https://en.wikipedia.org/wiki/Gustafson%27s_law))

### `HPC-036` — parallel_scaling
- **DON'T:** DO NOT project Gustafson's scaled-work speedup onto fixed-problem-size workloads when adding processors.
- **WHEN (Context/Regime):** Parallel tasks where the problem size remains constant as additional processors are allocated.
- **WHY IT BREAKS:** Gustafson's law achieves larger effective speedup only by growing the problem size with available resources; when problem size stays fixed, serial execution overhead cannot be diluted.
- **PROOF:** Gustafson–Barsis's law fixed-size vs. scaled-problem boundary ([source](https://en.wikipedia.org/wiki/Gustafson%27s_law))

### `HPC-037` — performance_modeling
- **DON'T:** DO NOT evaluate multi-core or accelerator kernel efficiency solely by percent-of-peak compute performance.
- **WHEN (Context/Regime):** Benchmarking and diagnosing compute kernels on multi-core, many-core, or accelerator architectures.
- **WHY IT BREAKS:** Simple percent-of-peak FLOPS ignores arithmetic intensity and the machine's memory-bandwidth ceiling, hiding whether low utilization stems from implementation inefficiency or a hard bandwidth limit.
- **PROOF:** Roofline model dual-ceiling performance bound (arithmetic intensity vs. bandwidth and compute ceilings) ([source](https://en.wikipedia.org/wiki/Roofline_model))
