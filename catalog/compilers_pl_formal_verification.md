# Compilers, Undefined Behavior & Formal Verification — Negative-Space Constraints (`72` verified)

> Strict aliasing, Rustonomicon UB, memory ordering, floating-point & spec loopholes  
> **Compressed constraints:** `72` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (58)

### `COMP-001` — algorithms_and_invariants
- **DON'T:** NEVER execute binary search on an unsorted array.
- **WHEN (Context/Regime):** Searching an array of n elements via midpoint comparison and half-interval elimination prior to sorting.
- **WHY IT BREAKS:** Binary search eliminates the half-interval where the target cannot lie under monotonic order; on an unsorted array, discarding a half eliminates valid regions containing the target and yields false misses in O(log n) steps.
- **PROOF:** Half-interval elimination precondition invariant of binary search. ([source](https://en.wikipedia.org/wiki/Binary_search))

### `COMP-002` — binary_representation
- **DON'T:** NEVER hardcode two's complement bit-level assumptions as universal across all computing hardware.
- **WHEN (Context/Regime):** Writing low-level bit-manipulation, serialization, or portable binary integer code targeting heterogeneous or mainframe hardware such as Unisys ClearPath Dorado series.
- **WHY IT BREAKS:** Bit sequences encoding negative numbers differ fundamentally between two's complement, ones' complement (used by ClearPath Dorado), sign-magnitude, and offset binary, misinterpreting values and signs when two's complement layout is assumed.
- **PROOF:** Unisys ClearPath Dorado series mainframes using ones' complement signed integer representation alongside sign-magnitude, offset binary, and base -2 representations. ([source](https://en.wikipedia.org/wiki/Signed_number_representations))

### `COMP-003` — c_format_string_security
- **DON'T:** NEVER pass unchecked user input as the format string parameter to printf() or other C formatting functions.
- **WHEN (Context/Regime):** Any C/C++ call to printf()-family formatting functions where external, unvalidated input is passed directly as the format string argument.
- **WHY IT BREAKS:** Attacker-supplied %s and %x format tokens cause printf() to interpret words on the call stack and other memory locations as format arguments, printing sensitive stack and process memory.
- **PROOF:** Uncontrolled format string vulnerability class (discovered ~1989) exploiting %s and %x tokens in C printf(). ([source](https://en.wikipedia.org/wiki/Uncontrolled_format_string))

### `COMP-004` — c_format_string_security
- **DON'T:** NEVER expose C printf()-family format-string evaluation with %n enabled to untrusted or user-controlled format strings.
- **WHEN (Context/Regime):** C formatting calls accepting untrusted format strings where stack-resident values can serve as target addresses.
- **WHY IT BREAKS:** The %n token commands printf() to write the number of bytes formatted so far to an address read from the stack, turning formatting into an arbitrary memory write that crashes the program or executes harmful code.
- **PROOF:** Uncontrolled format string arbitrary-write primitive via the C %n specifier (discovered ~1989). ([source](https://en.wikipedia.org/wiki/Uncontrolled_format_string))

### `COMP-005` — cache_coherency
- **DON'T:** NEVER co-locate thread-private or read-mostly data inside the same cache block (cache line) as data modified by another core.
- **WHEN (Context/Regime):** Multicore or multiprocessor systems with hardware cache coherence where one participant reads immutable data sharing a cache block with data mutated by another participant.
- **WHY IT BREAKS:** Coherence hardware tracks ownership at the smallest cache-block unit rather than per variable; mutations by one core invalidate the entire block, forcing unaffected readers to reload the full cache block and pay true-sharing coherence overhead.
- **PROOF:** False sharing across distributed coherent caches operating at fixed cache-block granularity. ([source](https://en.wikipedia.org/wiki/False_sharing))

### `COMP-006` — compiler_backend_testing
- **DON'T:** Do NOT rely on generic end-to-end fuzzing or unconstrained IR mutations to test compiler backend code generation and instruction selection.
- **WHEN (Context/Regime):** When fuzzing complex compiler backends such as LLVM instruction selection across mature targets.
- **WHY IT BREAKS:** Unconstrained mutations fail IR validity checks before reaching code generation, and end-to-end fuzzing lacks visibility into backend instruction-selection execution, failing to achieve coverage in complex backend components.
- **PROOF:** In "IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation", combining validity-constrained IR mutations (structured control flow, vector types, function definitions) with instruction-selection instrumentation across 29 mature LLVM backend targets uncovered 74 confirmed upstream LLVM bugs (49 fixed, 5 backported to LLVM 15). ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-007` — compiler_fault_localization
- **DON'T:** Do not isolate LLVM or GCC compiler bugs solely by mutating compilation inputs to generate passing/failing tests without analyzing the causal sequence of internal compilation steps.
- **WHEN (Context/Regime):** Localizing root-cause compiler code elements behind failing test cases in complex multi-pass compilers such as LLVM and GCC.
- **WHY IT BREAKS:** Input-mutation techniques lack causal attribution over internal compilation step sequences, causing imprecise suspiciousness rankings and higher isolation latency across complex compiler pipelines.
- **PROOF:** In "Isolating Compiler Bugs through Compilation Steps Analysis", CompSCAN isolated 50, 85, 100, and 123 of 185 real-world LLVM and GCC bugs within Top-1/3/5/10 ranks while running faster per bug, outperforming input-mutation baselines ETEM (by 44.51%/50.18%/36.24%/24.49%) and ODFL (by 31.58%/49.12%/44.93%/21.78%). ([source](http://arxiv.org/abs/2510.13128v1))

### `COMP-008` — compiler_fuzzing_feedback
- **DON'T:** Do NOT guide compiler backend IR mutators using target-agnostic code coverage alone without instruction-selection matcher feedback.
- **WHEN (Context/Regime):** When fuzzing multi-target compiler code generation backends with diverse target architectures.
- **WHY IT BREAKS:** Standard coverage feedback does not track which backend instruction-selection matcher table entries were exercised, depriving the IR mutator of architecture-specific guidance needed to trigger target-dependent codegen bugs.
- **PROOF:** IRFuzzer ("IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation") instrumented compiler coding patterns to compute "matcher table coverage" and supply architecture-specific guidance to the mutator, finding 74 confirmed bugs across 29 mature LLVM backend targets. ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-009` — compiler_fuzzing_impact
- **DON'T:** Do NOT use compilation-time bug-trigger frequency or binary propagation counts of fuzzer-found miscompilation bugs as a proxy for real-world runtime divergence or test-suite failure rates in mature C/C++ compilers.
- **WHEN (Context/Regime):** Evaluating practical impact or triaging historical fuzzer-found (or user/formal-verification) miscompilation bugs in mature compilers like Clang/LLVM across large real-world C/C++ codebases.
- **WHY IT BREAKS:** Although nearly half of fuzzer-found bugs trigger during compilation and propagate to binaries in some packages, they mostly affect narrow corner cases, rarely alter generated assembly syntax, and seldom manifest as runtime divergences or regression test failures.
- **PROOF:** arXiv:1902.09334v3 ("A Systematic Impact Study for Fuzzer-Found Compiler Bugs") compiled >10M LOC across 309 Debian packages using 12% of historical fixed fuzzer-found Clang/LLVM bugs and 18 user/formal-verification bugs, finding almost half of fuzzer-found bugs propagate during compilation yet yield only 2 regression test failures total (1 for user/formal bugs) and no easily triggered runtime divergences. ([source](http://arxiv.org/abs/1902.09334v3))

### `COMP-010` — compiler_fuzzing_mutators
- **DON'T:** Do NOT limit mutational compiler fuzzers on mature compilers (GCC, LLVM) to generic mutators while ignoring mutators mined from historical bug reports, even when seeding with the full compiler test suite.
- **WHEN (Context/Regime):** Running mutational fuzz testing against mature compilers (GCC, LLVM) seeded with existing compiler test corpora.
- **WHY IT BREAKS:** Generic syntax/program mutators miss the specific bug-inducing program-element combinations documented in prior compiler issue histories, leaving real compiler defects unreached even with complete test-suite seed corpora.
- **PROOF:** arXiv:2510.07834v1 ("Bug Histories as Sources of Compiler Fuzzing Mutators") mined 587 mutators from 1,760 GCC and LLVM bug reports via IssueMut and, using all compiler test inputs as seeds, found 28 new bugs in GCC and 37 in LLVM (60 confirmed or fixed) missed by a state-of-the-art mutational compiler fuzzer. ([source](http://arxiv.org/abs/2510.07834v1))

### `COMP-011` — computability
- **DON'T:** NEVER attempt to build a general static analyzer or decision procedure that determines halting for all arbitrary program-input pairs.
- **WHEN (Context/Regime):** Analyzing arbitrary programs and inputs in any Turing-complete computation model without restricting the program class or permitting incomplete/unknown outcomes.
- **WHY IT BREAKS:** For any candidate decider f, a pathological program g can feed its own source and input to f and execute the opposite behavior (halt if f predicts infinite loop, loop if f predicts halt), forcing f to be wrong.
- **PROOF:** Alan Turing's 1937 Halting Problem undecidability proof via diagonalization with self-referential program g inverting decider f. ([source](https://en.wikipedia.org/wiki/Halting_problem))

### `COMP-012` — computability_and_formal_logic
- **DON'T:** NEVER attempt to build a universal decision procedure for first-order logical validity (Hilbert's Entscheidungsproblem), arbitrary program halting, or formal truth inside the same system.
- **WHEN (Context/Regime):** Constructing automated theorem provers, general program terminators, or formal semantic truth predicates intended to decide all inputs.
- **WHY IT BREAKS:** Diagonalization limits establish that truth is formally undefinable (Tarski), Hilbert's Entscheidungsproblem has no decision procedure (Church), and no algorithm can solve the halting problem (Turing).
- **PROOF:** Tarski's undefinability theorem, Church's proof on Hilbert's Entscheidungsproblem, and Turing's halting-problem undecidability theorem. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-013` — concurrency_and_logic_circuits
- **DON'T:** DO NOT allow shared state in concurrent software, distributed systems, or sequential switching circuits to depend on the sequence or timing of uncontrollable events without mutual exclusion.
- **WHEN (Context/Regime):** Concurrent or distributed software programs and sequential digital logic circuits where multiple threads, nodes, or signals interact without serialization.
- **WHY IT BREAKS:** Uncontrolled timing or event-ordering variations alter the system's substantive execution sequence, driving it into unexpected, inconsistent, or undesirable states.
- **PROOF:** David A. Huffman (1954), "The synthesis of sequential switching circuits", and concurrency race-hazard theory mitigated by mutual exclusion. ([source](https://en.wikipedia.org/wiki/Race_condition))

### `COMP-014` — cpu_microarchitecture_security
- **DON'T:** DO NOT rely on architectural memory protection or OS privilege boundaries alone to prevent cross-process memory reads on unpatched speculative-execution CPUs.
- **WHEN (Context/Regime):** Running untrusted or multi-tenant processes on Intel x86, IBM Power, or affected ARM processors (cloud servers, mobile devices, smart TVs, printers, networking gear) without Meltdown mitigations.
- **WHY IT BREAKS:** Speculative execution (Rogue Data Cache Load) lets a rogue process bypass architectural authorization checks and read all memory across unpatched iOS, Linux, macOS, and Windows systems.
- **PROOF:** Meltdown / Rogue Data Cache Load (RDCL), CVE-2017-5754 (disclosed January 2018). ([source](https://en.wikipedia.org/wiki/Meltdown_%28security_vulnerability%29))

### `COMP-015` — cpu_speculative_execution
- **DON'T:** NEVER rely on software bounds checks or branch conditions alone to isolate private memory from untrusted code or JIT-compiled scripts on speculative-execution CPUs.
- **WHEN (Context/Regime):** Modern microprocessors with branch prediction and speculative execution, including browser JavaScript JIT engines and OS/user-mode boundaries.
- **WHY IT BREAKS:** On branch misprediction, the CPU speculatively executes memory accesses that depend on private data; even though architectural state is rolled back, the resulting data cache state creates an observable timing side-channel that attackers probe to extract the private data.
- **PROOF:** CVE-2017-5753 (Spectre-V1 bounds check bypass) and CVE-2017-5715 (Spectre-V2 branch target injection), including JavaScript JIT engines reading cross-origin or browser process memory. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-016` — cpu_speculative_execution
- **DON'T:** DO NOT assume Intel's 2018 CPU hardware redesigns for Meltdown and Spectre-V2 eliminate Spectre-V1 bounds-check bypass vulnerabilities.
- **WHEN (Context/Regime):** Deploying software on processors with Meltdown and Spectre-V2 hardware mitigations without software-level Spectre-V1 protections.
- **WHY IT BREAKS:** The 2018 microarchitectural redesign specifically addressed Spectre-V2 and Meltdown, leaving Spectre-V1 bounds-check bypass speculative cache side-channels unmitigated in hardware and requiring OS/application software patches at a performance cost.
- **PROOF:** Intel's early 2018 CPU hardware mitigation announcement, which explicitly targeted Spectre variant 2 and Meltdown while excluding Spectre variant 1 (CVE-2017-5753). ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-017` — formal_logic_and_verification
- **DON'T:** NEVER attempt to build an algorithmically enumerable, consistent formal axiom system expected to prove or disprove every statement of natural-number arithmetic.
- **WHEN (Context/Regime):** Designing formal axiomatic theories or proof systems whose theorems can be listed by an effective procedure over natural-number arithmetic.
- **WHY IT BREAKS:** By Gödel's diagonal argument, any consistent, effectively enumerable arithmetic axiom system necessarily contains true statements that cannot be proved and false statements that cannot be disproved within the system.
- **PROOF:** Kurt Gödel (1931), First Incompleteness Theorem, refuting Hilbert's completeness program. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-018` — formal_logic_and_verification
- **DON'T:** NEVER rely on a consistent, effectively enumerable formal arithmetic system to prove its own consistency.
- **WHEN (Context/Regime):** Attempting internal self-certification of consistency inside any consistent formal system expressive enough for natural-number arithmetic.
- **WHY IT BREAKS:** By Gödel's second incompleteness theorem, no consistent formal system whose theorems can be listed by an algorithm can demonstrate its own consistency from within its own axioms.
- **PROOF:** Kurt Gödel (1931), Second Incompleteness Theorem. ([source](https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems))

### `COMP-019` — hardware_fpu_verification
- **DON'T:** NEVER ship hardware floating-point division units without exhaustively validating every entry in the FPU division lookup table.
- **WHEN (Context/Regime):** Designing or qualifying hardware floating-point division algorithms (such as early Intel Pentium FPUs) for high-precision binary floating-point operands.
- **WHY IT BREAKS:** Missing values in the FPU's division lookup table inject small calculation errors on specific high-precision operand pairs that can recur frequently and compound into significant deviations.
- **PROOF:** Intel Pentium FDIV bug (1994, discovered by Prof. Thomas R. Nicely), forcing Intel's first full microprocessor recall and a $475 million pretax charge. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))

### `COMP-020` — integer_arithmetic
- **DON'T:** NEVER assume binary integer arithmetic preserves mathematical ordering or bounds across the W-bit representable range without overflow checks.
- **WHEN (Context/Regime):** Arithmetic operations on W-bit binary integers whose mathematical result exceeds the maximum or falls below the minimum representable value.
- **WHY IT BREAKS:** Instead of storing the mathematical result, standard binary arithmetic stores the bit-pattern modulo 2^W, silently wrapping values across the boundary and breaking reliability and security invariants.
- **PROOF:** 32-bit unsigned [0, 4,294,967,295] and signed two's complement [-2,147,483,648, 2,147,483,647] modulo 2^W wrap-around behavior. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `COMP-021` — integer_arithmetic
- **DON'T:** DO NOT assume integer overflow wraps modulo 2^W across all processor classes when targeting GPUs or DSPs.
- **WHEN (Context/Regime):** Executing integer arithmetic that exceeds representable bounds on GPUs or DSPs using saturation arithmetic rather than modular wrap-around.
- **WHY IT BREAKS:** Saturating hardware clamps out-of-range values to the representable minimum or maximum instead of reducing modulo 2^W, breaking algorithms that depend on wrap-around bit patterns.
- **PROOF:** Saturation arithmetic on graphics processing units (GPUs) and digital signal processors (DSPs) clamping overflowed results to representable min/max bounds. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `COMP-022` — interactive_theorem_proving
- **DON'T:** Do NOT treat LLM-generated formal proofs as monolithic all-or-nothing outputs or trust them without proof-assistant verification and subgoal decomposition.
- **WHEN (Context/Regime):** When automating formal verification in proof assistants like Coq using large language models.
- **WHY IT BREAKS:** LLMs are inherently unsound and fail to synthesize complete proofs for complex theorems in one shot; accepting unverified output breaks soundness, while rejecting partially correct proofs discards valid sub-proofs that divide-and-conquer verification can salvage.
- **PROOF:** In "Cobblestone: A Divide-and-Conquer Approach for Automating Formal Verification", decomposing LLM-generated Coq proof candidates into simpler parts, automatically identifying verified parts, and iterating on remaining obligations produced guaranteed-sound proofs outperforming prior LLM and non-LLM tools at an average cost of $1.25 and 14.7 minutes (up to 58% theorems proved with external oracle hints). ([source](http://arxiv.org/abs/2410.19940v4))

### `COMP-023` — language_parsing_grammars
- **DON'T:** Do NOT build a Solidity parser assuming a clean, unambiguous context-free grammar without context-sensitive disambiguation.
- **WHEN (Context/Regime):** Implementing a custom parser or language frontend for Solidity source code.
- **WHY IT BREAKS:** Solidity's grammar is convoluted and contains context-sensitive ambiguities—specifically, the comma operator is completely ambiguous in context—causing standard context-free parsing rules to misparse or diverge from compiler behavior.
- **PROOF:** Trail of Bits speaker recounting comma-operator parsing ambiguities while implementing a Solidity parser, corroborated by a peer-reviewed academic paper detailing the extensive workarounds needed to parse Solidity rigorously. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `COMP-024` — memory_ordering
- **DON'T:** NEVER rely on program source order to synchronize multithreaded shared memory or memory-mapped I/O (MMIO) without memory barriers.
- **WHEN (Context/Regime):** Multithreaded execution or memory-mapped I/O (MMIO) accesses outside isolated single-threaded code.
- **WHY IT BREAKS:** Both the compiler and CPU only guarantee that reordering does not alter ordinary single-threaded output; another thread or MMIO hardware observes reordered loads/stores and breaks naive parallel algorithms.
- **PROOF:** Compiler compile-time instruction reordering and CPU runtime execution reordering preserving only single-threaded output equivalence. ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-025` — memory_ordering
- **DON'T:** NEVER assume x86-64's strong memory ordering guarantees store-before-load visibility across threads without a barrier.
- **WHEN (Context/Regime):** Concurrent code on x86-64 executing a memory store followed by a memory load across shared addresses without a memory barrier.
- **WHY IT BREAKS:** Despite having the strongest memory model among common architectures, x86-64 hardware may still defer store instructions until after subsequent load instructions, breaking synchronization protocols that assume strict sequential consistency.
- **PROOF:** x86-64 StoreLoad reordering rule (deferring memory store instructions until after memory load instructions). ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-026` — memory_ordering
- **DON'T:** NEVER port lock-free or concurrent code to weakly ordered architectures such as DEC Alpha without explicit memory barrier instructions.
- **WHEN (Context/Regime):** Running multithreaded algorithms relying on inter-thread memory visibility order on DEC Alpha or similar weakly ordered CPUs.
- **WHY IT BREAKS:** DEC Alpha makes practically no guarantees about cross-thread memory ordering to maximize cache and memory-bank bandwidth, causing arbitrary reordering failures unless explicit memory barrier instructions are inserted.
- **PROOF:** DEC Alpha weak memory ordering model providing practically no hardware memory-order guarantees. ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-027` — memory_safety
- **DON'T:** NEVER dereference or write through a pointer after deallocating its target object without clearing or reassigning the pointer.
- **WHEN (Context/Regime):** Manual memory management after free/delete when the pointer retains the freed address and the system reallocates or unmaps that memory.
- **WHY IT BREAKS:** Reallocated memory holds unrelated object data or allocator metadata; reads return corrupted values, writes silently corrupt unrelated structures or kernel bookkeeping, and cross-process reallocation causes segfaults or general protection faults.
- **PROOF:** Dangling pointer dereference/write triggers UNIX/Linux segmentation faults, Windows general protection faults, or kernel memory-allocator bookkeeping corruption. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-028` — memory_safety
- **DON'T:** NEVER allow a garbage-collected object's finalizer to create new incoming references to that object unless the runtime performs object resurrection.
- **WHEN (Context/Regime):** Executing a finalizer on an unreachable object immediately prior to garbage-collector destruction.
- **WHY IT BREAKS:** If the GC destroys the object after its finalizer re-attaches a reachable reference, the newly created reference becomes a dangling reference pointing to reclaimed memory.
- **PROOF:** Tracing and reference-counting GC finalizer resurrection requirement to prevent dangling references upon object reclamation. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-029` — memory_safety
- **DON'T:** NEVER read or dereference a pointer variable before explicitly initializing it to a known valid address or null sentinel.
- **WHEN (Context/Regime):** Declaring pointer variables in languages that permit uninitialized state and bypassing or ignoring compile-time uninitialized-variable warnings.
- **WHY IT BREAKS:** The uninitialized pointer interprets arbitrary pre-existing bit patterns as a memory address, causing erratic reads, silent data corruption, or access faults identical to dangling pointers.
- **PROOF:** Wild (uninitialized) pointer memory-safety violation exhibiting erratic behavior identical to dangling pointers when compiler warnings are absent or ignored. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-030` — numerical_analysis
- **DON'T:** NEVER subtract two approximate numbers of nearly equal magnitude expecting bounded relative error in the difference, even when each operand has <0.2% relative error.
- **WHEN (Context/Regime):** Computing a - b on measured or rounded inputs whose true difference |a - b| is comparable to the absolute input approximation error.
- **WHY IT BREAKS:** Leading matching digits cancel while input approximation errors do not, shrinking the true difference signal while preserving full absolute error and driving relative error toward or beyond 100%.
- **PROOF:** Catastrophic cancellation of L1=253.51 cm and L2=252.49 cm rounded to 254 cm and 252 cm (<0.2% input error) yields 2 cm vs true 1.02 cm (~100% difference error). ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-031` — numerical_analysis
- **DON'T:** DO NOT assume exact floating-point subtraction guaranteed by the Sterbenz lemma prevents catastrophic cancellation.
- **WHEN (Context/Regime):** Subtracting two nearby floating-point values whose stored bits already reflect prior rounding or measurement error.
- **WHY IT BREAKS:** Sterbenz lemma only eliminates new rounding error during the subtraction step itself; prior rounding/measurement errors embedded in the operands still dominate once leading digits cancel.
- **PROOF:** Sterbenz lemma guarantees zero rounding error in floating-point subtraction of nearby numbers, yet catastrophic cancellation still occurs when inputs carry prior approximation error. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-032` — numerical_analysis
- **DON'T:** DO NOT assume increasing operand magnitude or shifting units (e.g., cm to km) reduces subtraction cancellation error.
- **WHEN (Context/Regime):** Subtracting two large-magnitude approximate quantities separated by a small difference comparable to their input error.
- **WHY IT BREAKS:** Cancellation relative error is invariant to input scale and depends solely on the magnitude of the difference relative to the absolute input errors.
- **PROOF:** Subtracting 2.00052 km from 2.00054 km (approximating 2.0005249 km and 2.0005351 km) produces the exact same relative error explosion as 54 cm - 52 cm. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-033` — p4_packet_processing_compilers
- **DON'T:** Do not assume P4-16 compilers (P4C and target backends like Barefoot Tofino or the P4 reference software switch) preserve packet-processing semantics or reflect an unambiguous language specification solely because compilation succeeds without crashing.
- **WHEN (Context/Regime):** Compiling P4-16 packet-processing programs onto programmable switches or network interface cards via P4C and vendor/reference backends.
- **WHY IT BREAKS:** Front-end and target-specific backends contain semantic miscompilation bugs and expose ambiguities in the P4-16 specification that silently alter packet-processing instructions without triggering abnormal compiler termination.
- **PROOF:** In "Gauntlet: Finding Bugs in Compilers for Programmable Packet Processing", 8 months of domain-specific crash and semantic testing across P4C, the reference software switch backend, and the Barefoot Tofino backend uncovered 96 confirmed bugs (62 crash bugs and 34 silent semantic miscompilations) and prompted 6 P4-16 specification changes. ([source](http://arxiv.org/abs/2006.01074v2))

### `COMP-034` — rust_aliasing_model
- **DON'T:** NEVER create or pass a shared reference (`&T`) and a mutable reference (`&mut T`) that refer to overlapping memory regions (e.g., `compute(&x, &mut x)`).
- **WHEN (Context/Regime):** Coercing raw pointers or using `unsafe` Rust to supply `&T` and `&mut T` pointing to the same or overlapping addresses.
- **WHY IT BREAKS:** Rust's aliasing rules let the compiler hoist `*input` into a register across writes to `*output`; if they overlap, `*output = 1` overwrites `*input`, causing the optimized register-cached branch (`*output = 2`) to diverge from unoptimized memory reads and breaking soundness.
- **PROOF:** Rustonomicon `compute(input: &u32, output: &mut u32)` aliasing optimization proof in src/aliasing.md (`*input == *output == 20` at `0xabad1dea`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-035` — rust_aliasing_model
- **DON'T:** DO NOT assume plain Rust memory reads and writes model memory-mapped hardware or interrupt-driven mutations without explicitly informing the compiler.
- **WHEN (Context/Regime):** Accessing memory-mapped I/O (MMIO) registers or memory modified concurrently by hardware interrupts in Rust.
- **WHY IT BREAKS:** Rust's optimization and aliasing model assumes single-threaded, interrupt-free execution with no external memory mutations unless explicitly told otherwise, permitting register caching and reordering that silently drop or corrupt hardware accesses.
- **PROOF:** Rustonomicon memory-model caveats in src/aliasing.md (single-threaded, interrupt-free execution assumption ignoring memory-mapped hardware). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-036` — rust_concurrency_memory_model
- **DON'T:** NEVER allow two or more threads to concurrently access the same memory location when at least one access is a write and at least one is unsynchronized.
- **WHEN (Context/Regime):** Multithreaded Rust programs using `unsafe` code, raw pointers, or custom `Send`/`Sync` implementations around shared state.
- **WHY IT BREAKS:** Concurrent unsynchronized access with at least one write defines a data race, which is Undefined Behavior in Rust and invalidates all memory-safety guarantees.
- **PROOF:** Rustonomicon three-part Data Race Undefined Behavior definition in src/races.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-037` — rust_drop_check
- **DON'T:** NEVER assume inclusive lifetime outlives (`'a: 'b`) or container drop ordering permits adding a `Drop` destructor to a struct whose fields hold same-lifetime references to sibling fields.
- **WHEN (Context/Regime):** Adding `impl Drop` to generic or self-referential structs like `World<'a>` containing `Option<Inspector<'a>>` and `Box<u8>`, or relying on library-managed drop order like `Vec` elements.
- **WHY IT BREAKS:** `'a: 'b` is inclusive (`'a` can live exactly as long as `'b`), and the borrow checker cannot verify manual pure-library drop order (such as `Vec`); when a destructor is present, drop check must prevent the destructor from potentially reading an already-dropped sibling reference and dangling pointer.
- **PROOF:** Rustonomicon `dropck.md` `Inspector<'a>` and `World<'a>` example (compiles without a destructor, fails to compile once `Drop` is added) and `Vec` / tuple drop-order analysis (RFC 1857). ([source](https://github.com/rust-lang/nomicon/blob/master/src/dropck.md))

### `COMP-038` — rust_exception_safety
- **DON'T:** NEVER leave an array, `Vec`, or other data structure in a transiently unsound or exposed-uninitialized state while calling user-provided code that can panic and unwind.
- **WHEN (Context/Regime):** Writing `unsafe` Rust that manipulates arrays of temporarily uninitialized data while invoking caller-supplied methods (e.g., `Clone::clone`), unwraps, indexing, division, or debug-mode arithmetic.
- **WHY IT BREAKS:** Almost any safe Rust operation can panic and unwind the stack (including debug arithmetic overflow); if unwinding witnesses a transiently broken invariant or uninitialized slots without non-panicking sections or cleanup guards, destructors read uninitialized memory or corrupt state, violating minimal exception safety and causing UB.
- **PROOF:** Rustonomicon `exception-safety.md` minimal vs. maximal exception safety rules and `Vec::push_all` uninitialized-buffer hazard. ([source](https://github.com/rust-lang/nomicon/blob/master/src/exception-safety.md))

### `COMP-039` — rust_uninitialized_memory
- **DON'T:** NEVER interpret runtime-allocated, uninitialized memory as a value of *any* Rust type before explicit initialization.
- **WHEN (Context/Regime):** Working with newly allocated stack or heap memory in `unsafe` Rust prior to initialization.
- **WHY IT BREAKS:** All runtime-allocated memory in Rust begins as an indeterminate pile of bits that may not represent a valid state for the inhabited type; interpreting it as any type invokes immediate Undefined Behavior.
- **PROOF:** Rustonomicon `uninitialized.md` rule ("Attempting to interpret this memory as a value of *any* type will cause Undefined Behavior. Do Not Do This."). ([source](https://github.com/rust-lang/nomicon/blob/master/src/uninitialized.md))

### `COMP-040` — rust_unsafe_ub
- **DON'T:** NEVER dereference a dangling or unaligned raw pointer, or construct a reference or Box that is dangling, unaligned, or points to an invalid value.
- **WHEN (Context/Regime):** Inside unsafe Rust blocks when applying `*` to `*const T`/`*mut T` or creating `&T`, `&mut T`, or `Box<T>` from raw pointers.
- **WHY IT BREAKS:** Rust's core language rules classify dereferencing dangling/unaligned pointers and holding dangling, unaligned, or invalid-target references/`Box` values as Undefined Behavior, granting the compiler license to perform arbitrarily destructive optimizations.
- **PROOF:** Rustonomicon pointer and reference validity rules in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-041` — rust_unsafe_ub
- **DON'T:** NEVER call a function using a mismatched call ABI or allow unwinding across a function boundary with an incompatible unwind ABI.
- **WHEN (Context/Regime):** Calling `unsafe` functions, FFI functions, or compiler intrinsics across ABI boundaries or when panics unwind across `extern` boundaries.
- **WHY IT BREAKS:** Mismatched call or unwind ABIs violate Rust's core Undefined Behavior contract, corrupting calling-convention state or stack unwinding and enabling arbitrary compiler miscompilation.
- **PROOF:** Rustonomicon ABI Undefined Behavior specification in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-042` — rust_unsafe_ub
- **DON'T:** NEVER execute code compiled with CPU target features that the executing thread does not support.
- **WHEN (Context/Regime):** Invoking `unsafe` functions or intrinsics compiled with architecture-specific target features without verifying support on the current thread of execution.
- **WHY IT BREAKS:** Running instructions or codegen targeting unsupported CPU features triggers immediate Undefined Behavior under Rust's core language rules.
- **PROOF:** Rustonomicon target-feature Undefined Behavior rule in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-043` — rust_unsafe_ub
- **DON'T:** NEVER produce an invalid bit-pattern for any Rust type—including a `bool` not equal to 0 or 1, an invalid `enum` discriminant, a null `fn` pointer, a `char` outside `[0x0, 0xD7FF]` and `[0xE000, 0x10FFFF]`, any value of `!`, or a null `NonNull`—either standalone or as a field of a compound type.
- **WHEN (Context/Regime):** Writing raw memory, reading `union` fields, or constructing primitive, enum, or niche types via `unsafe` Rust.
- **WHY IT BREAKS:** Rust enforces type validity invariants recursively across compound types (`enum`, `struct`, array, tuple); any invalid discriminant or niche value invokes immediate Undefined Behavior.
- **PROOF:** Rustonomicon invalid-value Undefined Behavior list in src/what-unsafe-does.md (`enum`/`struct`/array/tuple fields and `NonNull` custom invalid values). ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-044` — rust_unsafe_ub
- **DON'T:** NEVER construct a wide reference, `Box`, or raw pointer whose `dyn Trait` vtable pointer does not match the pointee's actual dynamic type or whose slice length metadata is read from uninitialized memory.
- **WHEN (Context/Regime):** Assembling or transmuting fat pointers (`dyn Trait` or slice `[T]` pointers/references/`Box`) in `unsafe` Rust.
- **WHY IT BREAKS:** Invalid `dyn Trait` vtable metadata or slice length metadata not representing a valid initialized `usize` triggers immediate Undefined Behavior even before element access.
- **PROOF:** Rustonomicon wide-pointer metadata Undefined Behavior rules in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-045` — rust_unsafe_ub
- **DON'T:** DO NOT read an integer (`i*`/`u*`), floating-point value (`f*`), raw pointer, or `str` from uninitialized memory.
- **WHEN (Context/Regime):** Reading numeric primitives, pointers, or string slices out of uninitialized buffers or `union` fields in `unsafe` Rust.
- **WHY IT BREAKS:** Rust treats uninitialized bytes read into `i*`/`u*`, `f*`, raw pointers, or `str` as invalid values, causing immediate Undefined Behavior.
- **PROOF:** Rustonomicon uninitialized primitive and `str` Undefined Behavior clause in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-046` — smt_solver_fuzzing
- **DON'T:** Do NOT generate full SMT fuzzer test formulas directly via iterative, per-testcase LLM calls inside the fuzzing loop.
- **WHEN (Context/Regime):** When applying LLMs to fuzz rapidly evolving SMT solvers such as Z3 and cvc5.
- **WHY IT BREAKS:** Nearly half of directly LLM-generated SMT formulas are syntactically invalid and fail before reaching solver logic, while iterative LLM round-trips impose prohibitive computational overhead during fuzzing.
- **PROOF:** "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators" reports that direct LLM formula generation yields nearly 50% syntactically invalid formulas and substantial iterative overhead; shifting to one-time LLM synthesis of composable term generators lowered runtime cost and uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-047` — smt_solver_fuzzing
- **DON'T:** Do NOT fuzz actively evolving SMT solvers using only static, legacy theory grammars that omit solver-specific documentation extensions.
- **WHEN (Context/Regime):** When testing modern SMT solvers that continuously introduce new features and solver-specific theory extensions.
- **WHY IT BREAKS:** Prior static testing techniques cannot keep pace with rapidly evolving solver features and undocumented-in-fuzzer extensions, leaving bugs in new theory handlers unexercised.
- **PROOF:** In "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators", extracting CFGs including solver-specific extensions directly from documentation to synthesize composable term generators populated into structural skeletons uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5 that prior testing techniques missed. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-048` — smt_solver_fuzzing
- **DON'T:** Do NOT apply type-blind or ill-typed mutations to SMT seed formulas when testing core solver decision procedures.
- **WHEN (Context/Regime):** When mutating seed formulas to stress-test SMT solvers such as Z3 and CVC4 for deep core-component and soundness bugs.
- **WHY IT BREAKS:** Untyped mutations violate sort/type rules and are rejected before reaching deep reasoning engines, whereas type-aware operator mutations guarantee well-typed mutant formulas that penetrate core solver components and expose soundness defects.
- **PROOF:** In "On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers" (OpFuzz), one year of mutating operators of conforming types within seed formulas yielded 819 unique confirmed bugs (685 fixed) across Z3 and CVC4, including 184 critical soundness bugs affecting core solver components. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-049` — smt_solver_soundness
- **DON'T:** Do NOT treat mature SMT solvers as an infallible verification oracle or deploy new solver features without prior blackbox mutational fuzzing.
- **WHEN (Context/Regime):** When relying on SMT solvers in formal verification, systematic test generation, or program synthesis, or when deploying new features to mature SMT solver codebases.
- **WHY IT BREAKS:** Complex SMT solver implementations harbor latent bugs that return unsound satisfiability results, silently invalidating the soundness of downstream software verification, test generation, or program synthesis.
- **PROOF:** In "Detecting Critical Bugs in SMT Solvers Using Blackbox Mutational Fuzzing" (STORM), blackbox mutational fuzzing across seven mature SMT solvers uncovered 29 previously unknown critical soundness bugs, prompting solver developers to run STORM on new features before deployment. ([source](http://arxiv.org/abs/2004.05934v1))

### `COMP-050` — smt_solver_soundness
- **DON'T:** Do NOT assume default solver modes or historically stable SMT solvers (such as CVC4) are free of critical soundness bugs.
- **WHEN (Context/Regime):** When configuring SMT solvers in default mode or trusting mature, stable solver releases in verification workflows.
- **WHY IT BREAKS:** Core solver components active under default configurations still contain subtle logic bugs across logics and configurations, so skipping default-mode soundness testing leaves the primary production execution path exposed.
- **PROOF:** OpFuzz ("On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers") found 489 of its 819 confirmed bugs in default solver modes and exposed 27 critical soundness bugs specifically in CVC4 despite its reputation as a very stable solver. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-051` — static_analysis_and_undecidability
- **DON'T:** NEVER attempt to implement an exact general-purpose static analyzer that decides any non-trivial semantic property of arbitrary programs.
- **WHEN (Context/Regime):** Building static analysis or verification tools to decide behavioral properties (such as universal termination, correctness, or error-free execution) rather than syntactic properties (such as containing an if-then-else statement).
- **WHY IT BREAKS:** Rice's theorem proves that all non-trivial semantic properties—those neither true for all programs nor false for all programs—are undecidable, generalizing the halting problem and making an exact checker impossible.
- **PROOF:** Henry Gordon Rice (1951), Rice's theorem (Syracuse University doctoral dissertation). ([source](https://en.wikipedia.org/wiki/Rice%27s_theorem))

### `COMP-052` — static_analysis_and_undecidability
- **DON'T:** DO NOT expect or require a decidable semantic static analysis tool to eliminate both false positives and false negatives simultaneously.
- **WHEN (Context/Regime):** Implementing or configuring static analysis tools for program correctness or runtime-error checking in production toolchains.
- **WHY IT BREAKS:** Because exact decision of non-trivial semantic properties is impossible under Rice's theorem, any implementable analyzer must systematically either overestimate (accepting false positives) or underestimate (accepting missed errors).
- **PROOF:** Rice's theorem (1951) corollary forcing over-approximation vs. under-approximation in practical static analysis. ([source](https://en.wikipedia.org/wiki/Rice%27s_theorem))

### `COMP-053` — symbolic_emi_compiler_fuzzing
- **DON'T:** Do not restrict Equivalence Modulo Inputs (EMI) compiler fuzzing to fixed concrete inputs when testing compiler transformations with off-the-shelf symbolic execution engines or fuzzers.
- **WHEN (Context/Regime):** Using EMI metamorphic transformations to detect semantic miscompilations in bytecode-targeted compilers analyzed by fuzzers or symbolic execution tools.
- **WHY IT BREAKS:** Concrete-input EMI only guards equivalence under single concrete executions, missing semantic divergences triggered across symbolic input spaces unless recorded coverage is lifted to guard symbolic product-program assertions.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", generalizing EMI to symbolic input spaces (recording original computation coverage to guard mutations in the transformed computation) enabled standard bytecode fuzzers and symbolic analyzers to uncover 29 bugs (24 in solc/solx/vyper and 5 in analysis tools). ([source](http://arxiv.org/abs/2610.18165v1))

### `COMP-054` — symbolic_execution_solving
- **DON'T:** Do NOT restrict concolic execution and hybrid fuzzing engines exclusively to exact classic SMT solvers when symbolic expression queries stall path exploration.
- **WHEN (Context/Regime):** When solving symbolic path-condition queries generated by concolic execution or hybrid fuzzing engines.
- **WHY IT BREAKS:** Classic exact SMT solving (e.g., Z3) can stall on complex symbolic expressions where approximate fuzzing-based constraint checking quickly finds satisfying assignments on complementary query classes.
- **PROOF:** In "Fuzzing Symbolic Expressions", the approximate fuzzing-based solver FUZZY-SAT was demonstrated to be both competitive with and complementary to Z3 on symbolic queries generated by concolic and hybrid fuzzing engines. ([source](http://arxiv.org/abs/2102.06580v1))

### `COMP-055` — tls_implementation_security
- **DON'T:** NEVER omit input-length bounds checks on peer-supplied payload lengths in TLS extension handlers such as OpenSSL's heartbeat implementation.
- **WHEN (Context/Regime):** Implementing or running TLS heartbeat message parsing on either TLS servers or TLS clients using unpatched C cryptography libraries (OpenSSL 2012–April 2014).
- **WHY IT BREAKS:** Improper input validation without a bounds check enables a buffer over-read, letting an attacker on either side of the connection read more memory than allowed from the peer's process space.
- **PROOF:** Heartbleed vulnerability in OpenSSL (CVE-2014-0160, introduced 2012, disclosed 7 April 2014). ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `COMP-056` — tls_implementation_security
- **DON'T:** DO NOT assume a sound network protocol specification protects individual library implementations from catastrophic memory-disclosure defects.
- **WHEN (Context/Regime):** Deploying or auditing TLS-enabled infrastructure across diverse cryptographic stacks (OpenSSL vs GnuTLS, Mozilla NSS, or Windows TLS).
- **WHY IT BREAKS:** Buffer over-reads and missing bounds checks arise inside a specific codebase's implementation (OpenSSL) independently of protocol soundness, leaving compliant peer libraries (GnuTLS, NSS, Windows TLS) immune while OpenSSL leaks memory.
- **PROOF:** Heartbleed (CVE-2014-0160) affected OpenSSL specifically while GnuTLS, Mozilla NSS, and Windows TLS were unaffected. ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `COMP-057` — type_inference_and_edition_migrations
- **DON'T:** Do NOT change type-inference fallback for diverging expressions from `()` to `!` unconditionally across all language editions at once.
- **WHEN (Context/Regime):** Stabilizing the never type (`!`) and migrating unconstrained diverging expression fallback away from `()` in Rust.
- **WHY IT BREAKS:** Existing code relies on diverging expressions falling back to `()`; flipping the fallback to `!` globally without an edition transition breaks backwards compatibility and causes ecosystem regressions that forced reverting stabilization.
- **PROOF:** Rust RFC 1216 tracking issue `rust-lang/rust#35121` documents that stabilization PR `#65355` had to be reverted in PR `#67224` due to regressions `#66757` and `#67225`, leading to the FCPed plan (`#123508`) to gate the `!` fallback change behind Rust 2024 first (`#123748`) before switching globally later. ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-058` — undefined_behavior
- **DON'T:** NEVER rely on observed compiler behavior, platform ABI documentation, or hardware wrap-around for constructs classified as Undefined Behavior (UB).
- **WHEN (Context/Regime):** Executing any language construct whose specification imposes no requirements (Undefined Behavior), as distinct from implementation-defined or unspecified behavior.
- **WHY IT BREAKS:** Unlike implementation-defined behavior (which defers to ABI/platform docs), UB imposes zero requirements on the language implementation, legally permitting arbitrary miscompilation or "nasal demons" across compilers, flags, or runs.
- **PROOF:** C specification Undefined Behavior ("nasal demons", comp.std.c) contrasted with unspecified behavior and ABI/translator-governed implementation-defined behavior. ([source](https://en.wikipedia.org/wiki/Undefined_behavior))

## Tier A — Repeated Empirical Failure Modes & Postmortems (14)

### `COMP-059` — algorithms_and_invariants
- **DON'T:** DO NOT default to binary search over linear search on small arrays, or over hash tables for pure exact-match lookups.
- **WHEN (Context/Regime):** Searching small arrays below the linear-scan crossover, or pure membership lookups that do not require next-smallest/next-largest range queries.
- **WHY IT BREAKS:** Linear search executes faster than binary search on small arrays, and specialized structures like hash tables answer exact lookups more efficiently than binary search.
- **PROOF:** Complexity and empirical crossover between O(log n) binary search, linear search on small n, and hash tables. ([source](https://en.wikipedia.org/wiki/Binary_search))

### `COMP-060` — compiler_optimization
- **DON'T:** NEVER assume a variable or pointer target remains unchanged across a write through a different symbolic name without proving non-aliasing.
- **WHEN (Context/Regime):** Programs or compiler optimization passes where two distinct symbolic names or pointers can refer to the same memory location.
- **WHY IT BREAKS:** Modifying data through one symbolic name implicitly mutates the value read through every aliased name, breaking local reasoning and invalidating unverified compiler optimizations unless aliasing analysis proves disjointness.
- **PROOF:** Memory aliasing implicit mutation across multiple symbolic names referencing the same memory location. ([source](https://en.wikipedia.org/wiki/Aliasing_%28computing%29))

### `COMP-061` — cpu_microarchitecture_security
- **DON'T:** DO NOT deploy speculative-execution software patches to production or specialized workloads without capacity benchmarking and reboot-regression validation.
- **WHEN (Context/Regime):** Applying Meltdown and Spectre software workarounds across servers, specialized workloads, older CPUs, or even 8th-generation Intel Core platforms.
- **WHY IT BREAKS:** Purely software Meltdown workarounds slow specialized workloads by 5–30%, Spectre patches cut 8th-gen Core benchmarks by 2–14% (and more on older hardware), and early patches caused unwanted reboots even on newer Intel chips.
- **PROOF:** Meltdown (CVE-2017-5754) 5–30% specialized slowdown, Spectre 2–14% 8th-gen Core benchmark drops, and 18 January 2018 unwanted-reboot reports on patched Intel systems. ([source](https://en.wikipedia.org/wiki/Meltdown_%28security_vulnerability%29))

### `COMP-062` — floating_point
- **DON'T:** NEVER assume fixed-width floating-point registers preserve meaningful significant digits across massive operation counts (e.g., petaflop workloads).
- **WHEN (Context/Regime):** Large-scale numerical computations at high operation counts (petaflop scale) where significant data digits fall beyond fixed register capacity.
- **WHY IT BREAKS:** Because real numbers cannot be represented accurately in fixed register space, accumulated rounding pushes the major portion of significant digits past register capacity, leaving results meaningless or totally erroneous.
- **PROOF:** Huberto M. Sierra 1956 patent ("Floating Decimal Point Arithmetic Control Means for Calculator") and contrast between 1936 Zuse Z1 millisecond rates and modern petaflop error accumulation. ([source](https://en.wikipedia.org/wiki/Floating-point_error_mitigation))

### `COMP-063` — hardware_fpu_verification
- **DON'T:** DO NOT dismiss ultra-rare random hardware arithmetic defect rates (e.g., 1 in 9 billion random divides) as operationally negligible.
- **WHEN (Context/Regime):** Evaluating silicon FPU flaws affecting specific high-precision parameter combinations to decide on remediation or recall.
- **WHY IT BREAKS:** Although random inputs hit missing lookup-table entries only once in ~9 billion divides, structured mathematical workloads can repeatedly hit those parameter regions, turning a rare defect into systemic failure and forced chip recalls.
- **PROOF:** Pentium FDIV bug (1994): Byte magazine 1-in-9-billion random-divide estimate vs. Thomas R. Nicely's discovery and Intel's December 1994 $475 million full recall. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))

### `COMP-064` — language_design
- **DON'T:** Do not design or demand C++ to abolish all undefined behavior, implementation-defined behavior, and portability differences to emulate one fixed virtual machine (e.g., 32-bit x86 Linux) forever.
- **WHEN (Context/Regime):** When proposing C++ language semantics intended to guarantee identical low-level execution across every platform.
- **WHY IT BREAKS:** Unlike fully virtualized languages, C++ is built to expose underlying hardware rather than completely abstract it away; forcing C++ to lock into one legacy hardware model breaks its core systems-programming purpose and hardware portability.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") recounts debating Dan's demand for zero UB/implementation-defined behavior matching an old 32-bit x86 Linux machine forever, noting C++ exposes hardware rather than abstracting it completely away. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-065` — memory_management
- **DON'T:** NEVER drop or overwrite all reachable references to manually allocated memory before releasing it.
- **WHEN (Context/Regime):** Long-running programs using manual memory management where allocated objects lose all pointers from running code before deallocation.
- **WHY IT BREAKS:** Once stored memory becomes unreachable by running code without being freed, the program can no longer reclaim it, progressively exhausting available system memory and causing software aging failures.
- **PROOF:** Unreachable-memory leak mechanism causing progressive system memory exhaustion and software aging. ([source](https://en.wikipedia.org/wiki/Memory_leak))

### `COMP-066` — resource_management
- **DON'T:** NEVER rely on a garbage collector to release non-memory operating system or external handles.
- **WHEN (Context/Regime):** Allocating network sockets, database handles, windows, file descriptors, or device descriptors in a garbage-collected runtime without deterministic close/destructor mechanisms.
- **WHY IT BREAKS:** Garbage collection only tracks and reclaims unreferenced memory, leaving non-memory OS handles open until external destructors or explicit release routines run, leading to descriptor/handle exhaustion.
- **PROOF:** Garbage collection non-memory resource limitation (network sockets, database handles, windows, file descriptors, device descriptors) requiring explicit destructors. ([source](https://en.wikipedia.org/wiki/Garbage_collection_%28computer_science%29))

### `COMP-067` — rust_concurrency_memory_model
- **DON'T:** DO NOT assume Safe Rust prevents general race conditions (resource races or deadlocks), and NEVER rely on thread execution timing in `unsafe` code without controlling the scheduler/preemption.
- **WHEN (Context/Regime):** Running multithreaded Rust under a normal OS scheduler where preemption is not controlled by the program.
- **WHY IT BREAKS:** Preventing general race conditions is mathematically impossible without controlling preemption; while Safe Rust keeps resource races memory-safe, pairing an uncontrolled interleaving with `unsafe` code invariants (or omitting `Arc`/lifetime bounds) violates memory safety.
- **PROOF:** Rustonomicon `races.md` distinction between data races and general race conditions (noting RTIC preemption control vs. standard OS schedulers and `Arc<AtomicUsize>` lifetime requirements in `thread::spawn`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-068` — rust_type_casts
- **DON'T:** NEVER cast a raw slice pointer (`*const [T] as *const [U]`) expecting Rust to rescale the slice length metadata to match the byte size of the new element type.
- **WHEN (Context/Regime):** Using `as` to cast raw slice pointers between element types of different sizes (`*const [u16] as *const [u8]`).
- **WHY IT BREAKS:** Raw slice `as` casts preserve the element count metadata verbatim without adjusting for element width, silently truncating the viewed memory span when narrowing element size (or overshooting it when widening).
- **PROOF:** Rustonomicon `casts.md` raw slice cast example (`*const [u16] as *const [u8]` yields a slice covering only half the original memory). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-069` — rust_type_casts
- **DON'T:** DO NOT assume `as` casts signal runtime corner-case failures or obey transitivity (`e as U1 as U2` implies `e as U2`), or treat safe integer-to-raw-pointer casts as safe to use.
- **WHEN (Context/Regime):** Chaining `expr as Type` casts across numeric or raw-pointer types, or casting integers to raw pointers in safe Rust.
- **WHY IT BREAKS:** True `as` casts are silently infallible at runtime—giving no indication on subtle corner cases—and non-transitive at the type level (`e as U2` may be rejected or differ from `e as U1 as U2`), while integer-to-pointer casts compile in safe code and fail catastrophically once dereferenced in `unsafe`.
- **PROOF:** Rustonomicon `casts.md` "Safety of casting" and "Transitivity" rules (`7u8 as bool` rejected statically, runtime casts infallible, `e as U1 as U2` non-transitive). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-070` — security_operations_and_patching
- **DON'T:** DO NOT assume releasing an urgent cryptographic patch rapidly eliminates internet-facing exposure across servers and embedded devices.
- **WHEN (Context/Regime):** Managing public HTTPS servers (Apache httpd, Nginx), wireless infrastructure, or internet-connected devices after a critical TLS patch such as OpenSSL's 7 April 2014 fix.
- **WHY IT BREAKS:** Administrator patching delays leave huge exposed tails for years: 309,197 public web servers remained vulnerable in June 2014, ~180,000 devices in Jan 2017, 144,000 in July 2017, and 91,063 devices (81% HTTPS) in July 2019.
- **PROOF:** Shodan scans (Jan 2017–July 2019) and 2014 TLS surveys tracking unpatched CVE-2014-0160 (Heartbleed) hosts over five years post-disclosure. ([source](https://en.wikipedia.org/wiki/Heartbleed))

### `COMP-071` — undefined_behavior
- **DON'T:** Do not use hyperbolic "nasal demons" metaphors—claiming library Undefined Behavior will magically delete hard-drive files or emit arbitrary syscalls—when debating UB with developers.
- **WHEN (Context/Regime):** When educating C++ users or discussing the impact of Undefined Behavior in production libraries.
- **WHY IT BREAKS:** Compilers will not magically cause a program to make system calls it never contained; hyperbolic straw-man claims provoke defensive pushback ("when we're arguing, we're losing") and obscure practical explanations of how UB and compiler contracts actually operate.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out: Arguing about Undefined Behavior...") warns that "nasal demons" and "remove files from the hard drive" straw men derail discussions into losing Twitter arguments with game programmers. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-072` — undefined_behavior
- **DON'T:** Do not dismiss Undefined Behavior sanitizers and contract-checking tools on the assumption that platform owners can just define every hardware behavior directly.
- **WHEN (Context/Regime):** When building software on a known target platform and deciding whether to invest in sanitizers and static/dynamic UB tooling.
- **WHY IT BREAKS:** Focusing purely on low-level hardware semantics ignores programming-language contracts; without sanitizers and contract-checking tools, out-of-contract programmer mistakes remain undetected regardless of how well the hardware platform is defined.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") critiques game developer Jonathan Blow's claim that platforms do not need UB sanitizers if they define hardware behavior, explaining it loses sight of the programming language level. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))
