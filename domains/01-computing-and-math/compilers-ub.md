# Compilers, UB & Formal Verification (`154` distilled walls · `38` Diamond S3)

> Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (76)

### `COMP-009` — compiler_fuzzing_impact (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use compilation-time bug-trigger frequency or binary propagation counts of fuzzer-found miscompilation bugs as a proxy for real-world runtime divergence or test-suite failure rates in mature C/C++ compilers.
- **WHEN:** Evaluating practical impact or triaging historical fuzzer-found (or user/formal-verification) miscompilation bugs in mature compilers like Clang/LLVM across large real-world C/C++ codebases.
- **WHY:** Although nearly half of fuzzer-found bugs trigger during compilation and propagate to binaries in some packages, they mostly affect narrow corner cases, rarely alter generated assembly syntax, and seldom manifest as runtime divergences or regression test failures.
- **PROOF:** arXiv:1902.09334v3 ("A Systematic Impact Study for Fuzzer-Found Compiler Bugs") compiled >10M LOC across 309 Debian packages using 12% of historical fixed fuzzer-found Clang/LLVM bugs and 18 user/formal-verification bugs, finding almost half of fuzzer-found bugs propagate during compilation yet yield only 2 regression test failures total (1 for user/formal bugs) and no easily triggered runtime divergences. ([source](http://arxiv.org/abs/1902.09334v3))

### `COMP-057` — type_inference_and_edition_migrations (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT change type-inference fallback for diverging expressions from `()` to `!` unconditionally across all language editions at once.
- **WHEN:** Stabilizing the never type (`!`) and migrating unconstrained diverging expression fallback away from `()` in Rust.
- **WHY:** Existing code relies on diverging expressions falling back to `()`; flipping the fallback to `!` globally without an edition transition breaks backwards compatibility and causes ecosystem regressions that forced reverting stabilization.
- **PROOF:** Rust RFC 1216 tracking issue `rust-lang/rust#35121` documents that stabilization PR `#65355` had to be reverted in PR `#67224` due to regressions `#66757` and `#67225`, leading to the FCPed plan (`#123508`) to gate the `!` fallback change behind Rust 2024 first (`#123748`) before switching globally later. ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-076` — cpp_const_aliasing_optimization_myth (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on C++ const pointer parameters, const local scalars, or const member functions as guarantees of immutability during debugging or as compiler alias-analysis optimization hints.
- **WHEN:** Debugging unexpected state mutations on const objects or annotating local variables and pointer parameters with const to obtain faster generated code.
- **WHY:** Because C++ allows const_cast, mutable fields, unrestricted non-const aliases to the same address, and indirect mutation through member pointers, a const qualification does not prove non-aliasing or runtime immutability; compilers cannot optimize from the qualifier and must perform independent dataflow analysis anyway.
- **PROOF:** C++ FQA [18.4]: const Fred* p can still be mutated via const_cast, mutable class members, non-const pointer aliases, or member pointers/references, preventing compiler optimizations based on const alone. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-122` — cpp_specialization_tu_visibility (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER instantiate a C++ template in any translation unit where all relevant template specializations have not been #included and made visible.
- **WHEN:** Splitting a primary template definition and its explicit or partial specializations across separate headers in a multi-file C++ build.
- **WHY:** Translation units that miss a specialization header instantiate the generic primary version instead of the specialized layout, producing two incompatible binary representations of the same type and causing undefined behavior and crashes across call boundaries.
- **PROOF:** C++ FQA [35.7]: two incompatible kinds of vector<bool> instantiated across translation units causing undefined behavior and crash ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-172` — rust_soundness_trust_boundaries (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume safe OS filesystem APIs (`File::open`, `OpenOptions::open`) preserve memory safety or try to patch them by blocklisting `/proc` paths.
- **WHEN:** Defining or auditing safe-vs-unsafe language trust boundaries for filesystem I/O on OSes that expose process memory files like `/proc/self/mem`.
- **WHY:** Safe Rust with zero `unsafe` code can open `/proc/self/mem` for writing, seek to a stack variable's address cast from a raw pointer, and overwrite arbitrary process memory; blocklisting `/proc` path prefixes fails because symlinks created anywhere on the filesystem can resolve to `/proc/self/mem`.
- **PROOF:** rust-lang/rust#32670 (zero-`unsafe` arbitrary memory overwrite via `OpenOptions::open("/proc/self/mem")`, `seek`, and `write`) ([source](https://github.com/rust-lang/rust/issues/32670))

### `COMP-175` — const_eval_and_interning (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on the declared static Rust type structure to drive `const` result interning when `transmute` is allowed in `const` evaluation.
- **WHEN:** Interning final evaluated allocations and values in a CTFE engine that permits both `&mut` references and `transmute` inside `const` blocks.
- **WHY:** Because `const` `transmute` can reinterpret arbitrary memory representations across unrelated types, an interner that inspects the declared outer type to decide allocation mutability or equivalence misclassifies reinterpreted data and corrupts const-allocation invariants, requiring type-independent interning.
- **PROOF:** rust-lang/rust#57349 (`const` interning over-reliance on types with `const` `transmute`, fixed in PR #119044) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-215` — kernel_projection_soundness (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat Lean 4 checked kernel declarations (addDecl) as sound if they contain raw metaprogrammed Expr.proj nodes
- **WHEN:** When constructing or auditing Lean 4 kernel Expr ASTs via metaprogramming (mkProj) and submitting them through the checked addDecl path.
- **WHY:** The Lean 4 kernel accepts a checked inductive declaration containing an Expr.proj whose structure name (C) does not match the projected value's type (W), which combined with hash/approxDepth-colliding expressions permits an axiom-free proof of False without sorry, unsafeCast, FFI, or skipKernelTC.
- **PROOF:** leanprover/lean4#14576: Metaprogrammed Bug.lean submits an inductive declaration E via checked addDecl using mkProj ``C 0 (mkProj ``C 0 w) on w : W and proves False with zero axioms. ([source](https://github.com/leanprover/lean4/issues/14576))

### `COMP-236` — cpp_relaxed_atomics_oota (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on C++ memory_order_relaxed loads feeding atomic stores to prevent circular out-of-thin-air values across threads.
- **WHEN:** When designing lock-free code where two or more threads perform memory_order_relaxed loads whose results feed into stores to another thread's atomic variables.
- **WHY:** Hardware or compilers can speculatively predict a value (such as 42) for both relaxed loads, execute the dependent stores to the peer atomic variables, and then validate their initial guesses against the peer thread's speculatively written values, creating a self-justifying cycle not prohibited by the formal memory model.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') show that two threads reading x/y with memory_order_relaxed and storing 42 back can legitimately produce r1 == r2 == 42 under the C++ memory model. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-239` — cpp_relaxed_atomics_compiler_reordering (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume unexecuted fallback branches or post-load assignments after a memory_order_relaxed load cannot cause compiler store-hoisting.
- **WHEN:** When writing branches or value-normalization logic (e.g., clamping or fallback assignment) between a memory_order_relaxed load and a subsequent atomic store.
- **WHY:** Even if the fallback branch never executes at runtime, compiler dataflow analysis sees that the local variable must equal the constant after the `if`, allowing the optimizer to eliminate the dependency and hoist the atomic store ahead of the relaxed load in existing implementations.
- **PROOF:** Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') shows an example adding an unexecuted `if (r2 != 42) r2 = 42;` branch after a relaxed load, which convinces existing C++ compilers that r2 is always 42 and triggers real out-of-thin-air execution. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-260` — constant_time_compilation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on C/C++ bitwise selection masks without compiler-enforced constant-time intrinsics under -O2/-O3
- **WHEN:** Implementing branchless selection idioms such as (mask & a) | (~mask & b) in C/C++ cryptography
- **WHY:** Mid-end optimization passes recognize the algebraic equivalence to conditional choice, synthesize an IR select, and allow later passes to lower it into secret-dependent control-flow branches.
- **PROOF:** Geimer & Maurice (arXiv:2507.06112, DIMVA 2026) proved LLVM/GCC InstCombine, jump_threading, loop_unswitching, and path_splitting rewrite branchless masks into IR select and conditional branches. ([source](https://arxiv.org/html/2507.06112v1))

### `COMP-267` — protocol_prover_soundness (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT restrict construction-rule instantiations for custom associative-commutative operators in symbolic provers without proving deduction-chain completeness.
- **WHEN:** Extending Tamarin or ProVerif equational theories with custom AC operators such as multiset union or XOR.
- **WHY:** Over-aggressive heuristic pruning on AC construction rules drops valid normal-form derivations, causing the prover to terminate with a false security proof.
- **PROOF:** Dreier, Klein, and Kremer (IEEE CSF, "Tamarin Unchained: Handling User-Defined AC Operators") documented how naive construction-rule restrictions for AC symbols like XOR produce unsound proofs. ([source](https://hal.science/hal-05196126))

### `COMP-268` — compiler_constant_time_breakage (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER certify constant-time security on C, Rust, or LLVM IR source alone without verifying compiled machine code or using Post-RA constant-time intrinsics.
- **WHEN:** Compiling formally verified branchless primitives from Fiat-Crypto or HACL* with GCC or LLVM optimization passes (-O2/-O3/-Os).
- **WHY:** Passes like InstCombine, SimplifyCFG, and jump-threading optimize arithmetic bitmasks back into secret-dependent conditional jumps or variable-time instructions.
- **PROOF:** Schneider, Dutly, and Capkun ("Breaking Bad: How Compilers Break Constant-Time Implementations") tested 44,604 targets including Fiat-Crypto and HACL* and found widespread compiler-injected secret-dependent branches across x86-64, ARM, and RISC-V. ([source](https://arxiv.org/pdf/2410.13489))

### `COMP-270` — speculative_constant_time (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat sequential non-interference proofs as sufficient against Spectre transient execution without speculative load hardening or value-dependent flow typing.
- **WHEN:** Verifying cryptographic assembly in Jasmin, Vale, or CompCert targeted at out-of-order CPUs.
- **WHY:** Branch misprediction transiently executes bounds-checked paths and loads secret-indexed cache lines before architectural rollback, bypassing sequential constant-time guarantees.
- **PROOF:** Jasmin and modified-CompCert speculative constant-time frameworks demonstrated sequential CT code leaks secrets under Spectre v1/v1.1/RSB semantics unless hardened with SLH or fence insertion. ([source](https://softwarefoundations.cis.upenn.edu/secf-current/Postscript.html))

### `COMP-106` — cpp_placement_new_constructor_leak (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER throw exceptions from a constructor invoked with custom-allocator placement new without explicit deallocation handling.
- **WHEN:** When instantiating objects into custom memory pools or arenas using placement syntax such as new (pool.alloc()) Fred().
- **WHY:** While standard new T() wraps construction in an implicit try/catch that frees memory via operator delete on throw, custom placement new bypasses default cleanup and leaks the pool-allocated block unless explicitly caught and freed.
- **PROOF:** C++ FQA [16.10] (heap.html): custom allocator placement pattern new (pool.alloc()) Fred() bypassing implicit operator delete cleanup ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-140` — realloc_sensitive_heap_leak (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT call realloc() to resize heap buffers containing cryptographic keys or sensitive secrets.
- **WHEN:** When growing or shrinking C/C++ heap allocations that store sensitive material.
- **WHY:** When realloc() relocates the buffer to a new address, it copies the payload and frees the old chunk without zeroizing it, leaving plaintext secrets on the free list.
- **PROOF:** CWE-244 / CVE-2019-3733 (cryptography library failing to clear heap memory before release/realloc) ([source](https://cwe.mitre.org/data/definitions/244.html))

### `COMP-263` — pqc_arithmetic_timing (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use C/C++ division (/) or modulo (%) operators on secret-dependent integers even when dividing by a compile-time constant
- **WHEN:** Implementing Barrett/Montgomery reduction or compression in lattice cryptography in C/C++
- **WHY:** Compilers may lower constant division or remainder into hardware divide instructions or software helper routines whose cycle count varies with operand magnitude rather than multiply-shift sequences.
- **PROOF:** KyberSlash1/2 (Bernstein, Kannwischer et al., IACR TCHES 2025) broke Kyber/ML-KEM key secrecy in minutes to hours when compilers emitted variable-time division instructions on Arm Cortex-M4/A7. ([source](https://kyberslash.cr.yp.to/papers.html))

### `COMP-025` — memory_ordering (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume x86-64's strong memory ordering guarantees store-before-load visibility across threads without a barrier.
- **WHEN:** Concurrent code on x86-64 executing a memory store followed by a memory load across shared addresses without a memory barrier.
- **WHY:** Despite having the strongest memory model among common architectures, x86-64 hardware may still defer store instructions until after subsequent load instructions, breaking synchronization protocols that assume strict sequential consistency.
- **PROOF:** x86-64 StoreLoad reordering rule (deferring memory store instructions until after memory load instructions). ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-031` — numerical_analysis (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume exact floating-point subtraction guaranteed by the Sterbenz lemma prevents catastrophic cancellation.
- **WHEN:** Subtracting two nearby floating-point values whose stored bits already reflect prior rounding or measurement error.
- **WHY:** Sterbenz lemma only eliminates new rounding error during the subtraction step itself; prior rounding/measurement errors embedded in the operands still dominate once leading digits cancel.
- **PROOF:** Sterbenz lemma guarantees zero rounding error in floating-point subtraction of nearby numbers, yet catastrophic cancellation still occurs when inputs carry prior approximation error. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-006` — compiler_backend_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT rely on generic end-to-end fuzzing or unconstrained IR mutations to test compiler backend code generation and instruction selection.
- **WHEN:** When fuzzing complex compiler backends such as LLVM instruction selection across mature targets.
- **WHY:** Unconstrained mutations fail IR validity checks before reaching code generation, and end-to-end fuzzing lacks visibility into backend instruction-selection execution, failing to achieve coverage in complex backend components.
- **PROOF:** In "IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation", combining validity-constrained IR mutations (structured control flow, vector types, function definitions) with instruction-selection instrumentation across 29 mature LLVM backend targets uncovered 74 confirmed upstream LLVM bugs (49 fixed, 5 backported to LLVM 15). ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-007` — compiler_fault_localization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not isolate LLVM or GCC compiler bugs solely by mutating compilation inputs to generate passing/failing tests without analyzing the causal sequence of internal compilation steps.
- **WHEN:** Localizing root-cause compiler code elements behind failing test cases in complex multi-pass compilers such as LLVM and GCC.
- **WHY:** Input-mutation techniques lack causal attribution over internal compilation step sequences, causing imprecise suspiciousness rankings and higher isolation latency across complex compiler pipelines.
- **PROOF:** In "Isolating Compiler Bugs through Compilation Steps Analysis", CompSCAN isolated 50, 85, 100, and 123 of 185 real-world LLVM and GCC bugs within Top-1/3/5/10 ranks while running faster per bug, outperforming input-mutation baselines ETEM (by 44.51%/50.18%/36.24%/24.49%) and ODFL (by 31.58%/49.12%/44.93%/21.78%). ([source](http://arxiv.org/abs/2510.13128v1))

### `COMP-008` — compiler_fuzzing_feedback (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT guide compiler backend IR mutators using target-agnostic code coverage alone without instruction-selection matcher feedback.
- **WHEN:** When fuzzing multi-target compiler code generation backends with diverse target architectures.
- **WHY:** Standard coverage feedback does not track which backend instruction-selection matcher table entries were exercised, depriving the IR mutator of architecture-specific guidance needed to trigger target-dependent codegen bugs.
- **PROOF:** IRFuzzer ("IRFuzzer: Specialized Fuzzing for LLVM Backend Code Generation") instrumented compiler coding patterns to compute "matcher table coverage" and supply architecture-specific guidance to the mutator, finding 74 confirmed bugs across 29 mature LLVM backend targets. ([source](http://arxiv.org/abs/2402.05256v2))

### `COMP-010` — compiler_fuzzing_mutators (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT limit mutational compiler fuzzers on mature compilers (GCC, LLVM) to generic mutators while ignoring mutators mined from historical bug reports, even when seeding with the full compiler test suite.
- **WHEN:** Running mutational fuzz testing against mature compilers (GCC, LLVM) seeded with existing compiler test corpora.
- **WHY:** Generic syntax/program mutators miss the specific bug-inducing program-element combinations documented in prior compiler issue histories, leaving real compiler defects unreached even with complete test-suite seed corpora.
- **PROOF:** arXiv:2510.07834v1 ("Bug Histories as Sources of Compiler Fuzzing Mutators") mined 587 mutators from 1,760 GCC and LLVM bug reports via IssueMut and, using all compiler test inputs as seeds, found 28 new bugs in GCC and 37 in LLVM (60 confirmed or fixed) missed by a state-of-the-art mutational compiler fuzzer. ([source](http://arxiv.org/abs/2510.07834v1))

### `COMP-023` — language_parsing_grammars (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT build a Solidity parser assuming a clean, unambiguous context-free grammar without context-sensitive disambiguation.
- **WHEN:** Implementing a custom parser or language frontend for Solidity source code.
- **WHY:** Solidity's grammar is convoluted and contains context-sensitive ambiguities—specifically, the comma operator is completely ambiguous in context—causing standard context-free parsing rules to misparse or diverge from compiler behavior.
- **PROOF:** Trail of Bits speaker recounting comma-operator parsing ambiguities while implementing a Solidity parser, corroborated by a peer-reviewed academic paper detailing the extensive workarounds needed to parse Solidity rigorously. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `COMP-033` — p4_packet_processing_compilers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not assume P4-16 compilers (P4C and target backends like Barefoot Tofino or the P4 reference software switch) preserve packet-processing semantics or reflect an unambiguous language specification solely because compilation succeeds without crashing.
- **WHEN:** Compiling P4-16 packet-processing programs onto programmable switches or network interface cards via P4C and vendor/reference backends.
- **WHY:** Front-end and target-specific backends contain semantic miscompilation bugs and expose ambiguities in the P4-16 specification that silently alter packet-processing instructions without triggering abnormal compiler termination.
- **PROOF:** In "Gauntlet: Finding Bugs in Compilers for Programmable Packet Processing", 8 months of domain-specific crash and semantic testing across P4C, the reference software switch backend, and the Barefoot Tofino backend uncovered 96 confirmed bugs (62 crash bugs and 34 silent semantic miscompilations) and prompted 6 P4-16 specification changes. ([source](http://arxiv.org/abs/2006.01074v2))

### `COMP-035` — rust_aliasing_model (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume plain Rust memory reads and writes model memory-mapped hardware or interrupt-driven mutations without explicitly informing the compiler.
- **WHEN:** Accessing memory-mapped I/O (MMIO) registers or memory modified concurrently by hardware interrupts in Rust.
- **WHY:** Rust's optimization and aliasing model assumes single-threaded, interrupt-free execution with no external memory mutations unless explicitly told otherwise, permitting register caching and reordering that silently drop or corrupt hardware accesses.
- **PROOF:** Rustonomicon memory-model caveats in src/aliasing.md (single-threaded, interrupt-free execution assumption ignoring memory-mapped hardware). ([source](https://github.com/rust-lang/nomicon/blob/master/src/aliasing.md))

### `COMP-046` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT generate full SMT fuzzer test formulas directly via iterative, per-testcase LLM calls inside the fuzzing loop.
- **WHEN:** When applying LLMs to fuzz rapidly evolving SMT solvers such as Z3 and cvc5.
- **WHY:** Nearly half of directly LLM-generated SMT formulas are syntactically invalid and fail before reaching solver logic, while iterative LLM round-trips impose prohibitive computational overhead during fuzzing.
- **PROOF:** "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators" reports that direct LLM formula generation yields nearly 50% syntactically invalid formulas and substantial iterative overhead; shifting to one-time LLM synthesis of composable term generators lowered runtime cost and uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-047` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT fuzz actively evolving SMT solvers using only static, legacy theory grammars that omit solver-specific documentation extensions.
- **WHEN:** When testing modern SMT solvers that continuously introduce new features and solver-specific theory extensions.
- **WHY:** Prior static testing techniques cannot keep pace with rapidly evolving solver features and undocumented-in-fuzzer extensions, leaving bugs in new theory handlers unexercised.
- **PROOF:** In "Once4All: Skeleton-Guided SMT Solver Fuzzing with LLM-Synthesized Generators", extracting CFGs including solver-specific extensions directly from documentation to synthesize composable term generators populated into structural skeletons uncovered 43 confirmed bugs (40 fixed) in Z3 and cvc5 that prior testing techniques missed. ([source](http://arxiv.org/abs/2508.20340v4))

### `COMP-048` — smt_solver_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT apply type-blind or ill-typed mutations to SMT seed formulas when testing core solver decision procedures.
- **WHEN:** When mutating seed formulas to stress-test SMT solvers such as Z3 and CVC4 for deep core-component and soundness bugs.
- **WHY:** Untyped mutations violate sort/type rules and are rejected before reaching deep reasoning engines, whereas type-aware operator mutations guarantee well-typed mutant formulas that penetrate core solver components and expose soundness defects.
- **PROOF:** In "On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers" (OpFuzz), one year of mutating operators of conforming types within seed formulas yielded 819 unique confirmed bugs (685 fixed) across Z3 and CVC4, including 184 critical soundness bugs affecting core solver components. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-049` — smt_solver_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT treat mature SMT solvers as an infallible verification oracle or deploy new solver features without prior blackbox mutational fuzzing.
- **WHEN:** When relying on SMT solvers in formal verification, systematic test generation, or program synthesis, or when deploying new features to mature SMT solver codebases.
- **WHY:** Complex SMT solver implementations harbor latent bugs that return unsound satisfiability results, silently invalidating the soundness of downstream software verification, test generation, or program synthesis.
- **PROOF:** In "Detecting Critical Bugs in SMT Solvers Using Blackbox Mutational Fuzzing" (STORM), blackbox mutational fuzzing across seven mature SMT solvers uncovered 29 previously unknown critical soundness bugs, prompting solver developers to run STORM on new features before deployment. ([source](http://arxiv.org/abs/2004.05934v1))

### `COMP-050` — smt_solver_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume default solver modes or historically stable SMT solvers (such as CVC4) are free of critical soundness bugs.
- **WHEN:** When configuring SMT solvers in default mode or trusting mature, stable solver releases in verification workflows.
- **WHY:** Core solver components active under default configurations still contain subtle logic bugs across logics and configurations, so skipping default-mode soundness testing leaves the primary production execution path exposed.
- **PROOF:** OpFuzz ("On the Unusual Effectiveness of Type-Aware Operator Mutations for Testing SMT Solvers") found 489 of its 819 confirmed bugs in default solver modes and exposed 27 critical soundness bugs specifically in CVC4 despite its reputation as a very stable solver. ([source](http://arxiv.org/abs/2004.08799v4))

### `COMP-053` — symbolic_emi_compiler_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not restrict Equivalence Modulo Inputs (EMI) compiler fuzzing to fixed concrete inputs when testing compiler transformations with off-the-shelf symbolic execution engines or fuzzers.
- **WHEN:** Using EMI metamorphic transformations to detect semantic miscompilations in bytecode-targeted compilers analyzed by fuzzers or symbolic execution tools.
- **WHY:** Concrete-input EMI only guards equivalence under single concrete executions, missing semantic divergences triggered across symbolic input spaces unless recorded coverage is lifted to guard symbolic product-program assertions.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", generalizing EMI to symbolic input spaces (recording original computation coverage to guard mutations in the transformed computation) enabled standard bytecode fuzzers and symbolic analyzers to uncover 29 bugs (24 in solc/solx/vyper and 5 in analysis tools). ([source](http://arxiv.org/abs/2610.18165v1))

### `COMP-054` — symbolic_execution_solving (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT restrict concolic execution and hybrid fuzzing engines exclusively to exact classic SMT solvers when symbolic expression queries stall path exploration.
- **WHEN:** When solving symbolic path-condition queries generated by concolic execution or hybrid fuzzing engines.
- **WHY:** Classic exact SMT solving (e.g., Z3) can stall on complex symbolic expressions where approximate fuzzing-based constraint checking quickly finds satisfying assignments on complementary query classes.
- **PROOF:** In "Fuzzing Symbolic Expressions", the approximate fuzzing-based solver FUZZY-SAT was demonstrated to be both competitive with and complementary to Z3 on symbolic queries generated by concolic and hybrid fuzzing engines. ([source](http://arxiv.org/abs/2102.06580v1))

### `COMP-073` — cpp_const_container_invariance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER design C++ APIs expecting std::vector<T*> to pass directly to a const std::vector<const T*>& parameter, or mix const-correct and const-agnostic modules across a shared codebase.
- **WHEN:** Passing standard containers of non-const pointers to read-only interfaces, or integrating const-correct modules with code that omits const.
- **WHY:** In C++, std::vector<T*> and std::vector<const T*> are distinct unrelated template instantiations even though T* converts implicitly to const T*, forcing an extra temporary vector allocation and pointer copy; meanwhile, any boundary between const-using and non-const code cannot pass temporaries to non-const references and propagates const_cast throughout callers.
- **PROOF:** C++ FQA [18.1]: std::vector<T*> and std::vector<const T*> are unrelated types requiring a temporary copy, and mixing const and non-const code triggers an explosion of const_cast. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-077` — cpp_const_accessor_indirect_mutation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the C++ compiler will block a const member function from returning a non-const reference to logically owned state held via a member reference or pointer.
- **WHEN:** Implementing const member accessors in C++ classes that store references or pointers to subobjects and return references to that state.
- **WHY:** C++ constness is bitwise-shallow and stops at the immediate member pointer or reference stored inside the class; the compiler treats the referent as external to the object and permits returning a mutable reference from a const method, silently breaking logical encapsulation or forcing callers into const_cast if returned as const.
- **PROOF:** C++ FQA [18.11]: objects referenced by a member reference are not treated as part of the enclosing object, so the compiler fails to catch const accessors returning mutable references to them. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-085` — cpp_constructor_signature_collision (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use standard C++ constructors when a class must distinguish multiple construction modes that share identical parameter types (such as rectangular vs. polar `(float, float)`).
- **WHEN:** Designing a C++ class with two semantically distinct initialization paths or allocation policies whose input parameter types are identical.
- **WHY:** Because C++ forces every constructor of a class to carry the exact class name without a distinct method identifier, identical parameter lists produce immediate overload ambiguity that cannot be resolved by constructor syntax without static factory methods or artificial tag parameters.
- **PROOF:** C++ FQA [10.8]: rectangular and polar 2D point constructors both taking two floats share the class name and cause unresolvable overload ambiguity unless replaced by static Named Constructor functions. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-087` — cpp_linkonce_odr_flag_mismatch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER link C++ translation units compiled with differing compiler settings or preprocessor flags when sharing header templates or vtables
- **WHEN:** When building multi-file C++ binaries or libraries that instantiate identical templates or virtual tables across separate object files
- **WHY:** Compilers emit duplicate global definitions in every including object file and rely on linker deduplication (such as GNU linkonce) that discards N-1 copies and keeps one without type-safe linkage or verifying setting/preprocessor consistency, causing silent ABI corruption.
- **PROOF:** C++ FQA [10.11] — GNU linkonce deduplication discarding N-1 template/vtable copies without type-safe linkage ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-088` — cpp_destructor_error_swallowing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on C++ destructors to handle or report recoverable errors when releasing non-memory resources
- **WHEN:** When deterministic cleanup of OS handles, locks, or semaphores in a destructor can fail and requires caller error handling
- **WHY:** C++ destructors have no return value and cannot throw exceptions, forcing any resource-release error encountered during scope exit or unwinding to be silently dropped or trigger fatal termination instead of propagating to callers.
- **PROOF:** C++ FQA [11.1] — deterministic non-memory resource cleanup failure in C++ destructors lacking return values and exception propagation ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-096` — cpp_shallow_const_pointer_semantics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on C++ const qualification to enforce logical immutability of objects reachable through pointer members
- **WHEN:** When auditing or designing const methods and const object invariants on classes holding pointers to external state
- **WHY:** Because C++ treats only the pointer slot itself as part of the enclosing object, const prevents reassigning the pointer address while still allowing writes through the pointer to mutate the pointed-to object.
- **PROOF:** C++ FQA [11.11] — shallow const semantics permitting mutation of objects pointed to by class pointer members ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-102` — cpp_compaction_and_dual_heap_assumptions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER design C++ runtimes or hooks assuming automatic object compaction is sound or that replacing malloc also intercepts new
- **WHEN:** When installing custom malloc replacements or attempting relocating memory management for general C++ object graphs
- **WHY:** Proving zero external pointers remain to a moved C++ object reduces to the halting problem (preventing sound automatic compaction), and C++ implementations are legally permitted to back new/delete and malloc/free with two separate heaps, causing malloc-only replacements to miss new allocations and worsen fragmentation.
- **PROOF:** C++ FQA [16.5] — halting-problem impossibility of general C++ heap compaction and legal separate malloc/new heaps ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-104` — cpp_static_init_new_handler (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on std::set_new_handler registered in a global object's constructor to catch OOM during static initialization.
- **WHEN:** When global or static objects before main() allocate heap memory with operator new across translation units.
- **WHY:** C++ leaves the initialization order of global variables across translation units undefined, so another global's constructor can run first, exhaust memory, and call new before your handler-registering constructor ever executes.
- **PROOF:** C++ FQA [16.7] (heap.html): global variable constructors invoking new before another global constructor sets std::set_new_handler ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-112` — cpp_catch_all_seh_masking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER throw built-in types like string literals or rely on catch(...) as a general-purpose error boundary in C++.
- **WHEN:** When propagating errors across C++ subsystems or running on platforms where hardware faults map into exception unwinding.
- **WHY:** Because C++ has no mandatory common exception base class, arbitrary thrown values force callers into catch(...), which discards the thrown object, type, and origin—and on some systems intercepts illegal memory accesses, masking real crashes.
- **PROOF:** C++ FQA [17.6] (exceptions.html): throw string literal undebuggable crash and catch(...) intercepting illegal memory access on some systems ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-123` — cpp_external_template_specialization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER specialize templates owned by external code, and DO NOT design libraries that require callers to specialize library-defined templates.
- **WHEN:** Providing customization hooks in a C++ library or overriding behavior for a template instantiated inside third-party translation units.
- **WHY:** Because you cannot guarantee your specialization headers are #included in code you did not write, third-party code instantiates the unspecialized template while your code uses the specialization, triggering ODR/undefined-behavior crashes.
- **PROOF:** C++ FQA [35.7]: specializing others' templates causes invisible-specialization ABI mismatch and undefined behavior ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-127` — abi_type_width_mismatch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER link C/C++ translation units compiled with divergent off_t or ABI type widths.
- **WHEN:** When building memory-unsafe runtimes or native extensions across mixed compile flags or toolchains.
- **WHY:** Inconsistent off_t sizes across compilation units misalign struct offsets and buffer bounds checks, causing out-of-bounds reads, writes, or segmentation faults.
- **PROOF:** CWE-119 / CVE-2025-47153 (JavaScript runtime build with inconsistent off_t sizes causing CWE-119 OOB access) ([source](https://cwe.mitre.org/data/definitions/119.html))

### `COMP-139` — unzeroized_buffer_reuse_leak (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release heap blocks or emit padded network frames without zeroizing residual bytes first.
- **WHEN:** When freeing cryptographic buffers or padding short NIC/protocol frames before reuse or transmission.
- **WHY:** Reused allocators and unpadded packet trailers retain prior sensitive contents in slack bytes, exposing private keys or kernel memory to subsequent readers.
- **PROOF:** CWE-226 / CVE-2003-0001 (NIC drivers omitting null-byte padding) and CVE-2019-3733 (uncleared crypto heap) ([source](https://cwe.mitre.org/data/definitions/226.html))

### `COMP-143` — toctou_uninitialized_state_race (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a pre-use validation check or allow execution abort paths to leave partially initialized structures reachable across threads.
- **WHEN:** When verifying external artifacts before execution or initializing shared runtime structures in multi-threaded or abortable execution paths.
- **WHY:** Because validation and consumption are non-atomic, a concurrent actor can swap the verified resource or abort initialization mid-flight, causing subsequent operations to execute untrusted code or hit dangling pointers.
- **PROOF:** CWE-367; CVE-2015-1743, CVE-2003-0813, CVE-2004-0594 ([source](https://cwe.mitre.org/data/definitions/367.html))

### `COMP-147` — async_timer_null_dereference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a table entry or pointer remains non-NULL across asynchronous timer callbacks, failed I/O reads, or zero-page-mappable privileged execution.
- **WHEN:** When timers mutate shared lookup tables, I/O operations can fail silently, or privileged code runs on platforms where address 0x0 can be mapped.
- **WHY:** Timer races or unhandled read failures leave pointers NULL at dereference sites, crashing the process or—if 0x0 is mapped in privileged contexts—reading and writing attacker-controlled zero-page memory.
- **PROOF:** CWE-476; CVE-2024-41130, CVE-2005-3274, CVE-2002-1912 ([source](https://cwe.mitre.org/data/definitions/476.html))

### `COMP-150` — unbounded_recursion_stack_exhaustion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER recurse on user-controlled nesting, cyclic references, or mutable termination inputs without an explicit depth bound and cycle detection.
- **WHEN:** In parsers, serializers, or interpreters processing deeply nested arrays, self-referential pointers, or inputs mutated during recursive descent.
- **WHY:** Unbounded call frames exhaust stack or interpreter memory limits, crashing the process or triggering runtime termination errors that can leak internal paths and state.
- **PROOF:** CWE-674; CVE-2007-1285, CVE-2007-3409, CVE-2016-10707 ([source](https://cwe.mitre.org/data/definitions/674.html))

### `COMP-168` — opaque_types_and_lifetimes (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER accept return-position `impl Trait` opaque types without filtering captured lifetimes and checking for self-referential recursion and invalid nesting.
- **WHEN:** Implementing existential `impl Trait` return types in a compiler type checker with generic parameters and lifetime elision.
- **WHY:** Existential return types conceal concrete underlying types; without explicit lifetime filtering (#44725) and cycle/nesting validation, the compiler accepts unsound out-of-scope lifetimes (#46541), fails to catch infinitely recursive types (#38064), accepts invalid nested `impl Trait` (#48072), and ICEs on elision or universal/existential combinations.
- **PROOF:** rust-lang/rust#34511 (issues #46541 out-of-scope lifetimes, #38064 undetected infinitely recursive types, PR #48072 nested impl Trait, and ICEs #43396, #46685, #46464) ([source](https://github.com/rust-lang/rust/issues/34511))

### `COMP-171` — rust_memory_model_and_aliasing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use `static mut` for global mutable state when interior mutability inside a `Sync`-abstracted `static` (`UnsafeCell` / `SyncUnsafeCell`) can guard accesses.
- **WHEN:** Holding mutable global state or implementing custom synchronization wrappers for statics in Rust.
- **WHY:** Taking references to `static mut` forces the programmer to prove that every borrow anywhere in the program is globally non-reentrant—an almost impossible invariant even in mature crates like `lazy-static`—whereas `static` with `UnsafeCell`/`SyncUnsafeCell` only requires reentrancy-freedom at actual synchronized data accesses.
- **PROOF:** rust-lang/rust#53639 and lazy-static.rs#117 (reentrancy UB analysis motivating `SyncUnsafeCell` in PR #95438) ([source](https://github.com/rust-lang/rust/issues/53639))

### `COMP-173` — compiler_codegen_and_alias_analysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enable LLVM `noalias` emission on mutable references unconditionally without verifying LLVM optimizer passes against miscompilation regressions.
- **WHEN:** Lowering exclusive mutable borrow semantics (`&mut T`) to LLVM IR `noalias` pointer/argument attributes in a compiler codegen backend.
- **WHY:** Repeated LLVM bugs in handling mutable `noalias` annotations caused silent miscompilations of valid Rust programs, forcing `rustc` to disable mutable `noalias` by default via `-Zmutable-noalias=no` across multiple release cycles before re-enabling it.
- **PROOF:** rust-lang/rust#54878 (tracking re-enablement after `-Zmutable-noalias=no` default in PR #54639 and earlier LLVM noalias regression #31681) ([source](https://github.com/rust-lang/rust/issues/54878))

### `COMP-174` — const_eval_and_static_allocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER emit unnamed nested allocations to LLVM when lowering `&mut` references inside `static` or `static mut` item initializers.
- **WHEN:** Supporting `&mut T` in `const`/`static` contexts where one `static mut` item is initialized from another (`static mut BAR = FOO`).
- **WHY:** If `static mut FOO: &'static mut i32 = &mut 42` contains an unnamed inner allocation and `static mut BAR: &'static mut i32 = FOO` reuses it, LLVM duplicates the inner mutable allocation instead of aliasing the single target; nested static allocations must carry names relative to their original static item so LLVM neither duplicates nor deduplicates them.
- **PROOF:** rust-lang/rust#57349 and #79738 (LLVM duplication of inner `&mut i32` across `static mut FOO` and `static mut BAR`) ([source](https://github.com/rust-lang/rust/issues/57349))

### `COMP-178` — ffi_and_abi_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pass a `VaList` produced under one calling convention (such as `sysv64` on Linux) into an `extern` function expecting a different ABI like `extern "win64"`.
- **WHEN:** Forwarding `VaList` values across `extern` functions with explicit platform calling conventions in C-variadic FFI code.
- **WHY:** Each calling convention defines its own incompatible `VaList` memory layout and register-save-area offsets; passing a Linux `sysv64` `VaList` to an `extern "win64"` signature silently mismatches the underlying ABI representation and corrupts variadic argument extraction.
- **PROOF:** rust-lang/rust#44930 (unresolved cross-ABI `VaList` issue passing Linux `sysv64` `VaList` into `extern "win64"` `fn foo(_: VaList)`) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-179` — ffi_and_abi_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow a `VaList` created inside a C-variadic function to carry an unanchored lifetime that lets it outlive its originating function invocation.
- **WHEN:** Type-checking and lifetime-lowering `VaList<'_>` parameters or locals in C-compatible variadic functions.
- **WHY:** A `VaList` references stack slots and caller-argument save areas tied to the active variadic call frame; if the compiler fails to synthesize an internal lifetime bounding `VaList<'_>` to that function call, the `VaList` can escape via return values or closures and cause dangling stack-frame UB.
- **PROOF:** rust-lang/rust#44930 (RFC 2137 requirement that the compiler internally determine `VaList<'_>` lifetime so it cannot outlive its creating variadic function) ([source](https://github.com/rust-lang/rust/issues/44930))

### `COMP-220` — runtime_io_buffer_overflow (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pass untrusted or near-SIZE_MAX USize counts directly to IO.FS.Handle.read in Lean 4
- **WHEN:** When reading from an IO.FS.Handle in Lean 4 with a USize byte count close to USize.size - 1 (e.g., (0 : USize) - 1 on 64-bit).
- **WHY:** An integer overflow in the C runtime function lean_io_prim_handle_read computes a tiny heap allocation while forwarding the original huge count to fread, triggering a heap buffer overflow and crashing the process with bad address (error code 14).
- **PROOF:** leanprover/lean4#13388: Calling 'h.read ((0 : USize) - 1)' on Lean 4.31.0-nightly-2026-04-13 triggers Valgrind memcheck errors and crashes with 'uncaught exception: bad address (error code: 14)'. ([source](https://github.com/leanprover/lean4/issues/13388))

### `COMP-237` — cpp_relaxed_atomics_ub_speculation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER index an array or trigger potential undefined behavior using an unvalidated memory_order_relaxed load alongside concurrent atomic writes.
- **WHEN:** When a memory_order_relaxed load is used as an array index, pointer offset, or branch condition before verifying it is within valid bounds.
- **WHY:** If the compiler or CPU speculates an invalid out-of-bounds value for the relaxed load, the resulting out-of-bounds access triggers C++ undefined behavior, which formally allows corrupting the partner atomic variable with the speculated value and confirming r1 == r2 == 42 out of thin air.
- **PROOF:** Paul E. McKenney and Hans Boehm (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') demonstrate that an unchecked relaxed load r1 used in a[r1] = 42 can speculatively trigger an out-of-bounds UB write that populates y = 42 even when no valid store of 42 exists in the program. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-272` — proof_assistant_kernel_tcb (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a proof assistant kernel is immune to higher-order fixpoint non-termination without pinning patched kernel versions and auditing axioms.
- **WHEN:** Certifying cryptographic libraries such as Fiat-Crypto or CompCert inside Rocq/Coq proof pipelines.
- **WHY:** Guard-checker omissions on fixpoints passing themselves as higher-order arguments allow non-terminating terms that inhabit `False`, letting sabotaged code pass verification.
- **PROOF:** CVE-2026-72705 (fixed in Rocq 9.2.0) allowed constructing a type definitionally equal to its own negation via higher-order fixpoint self-application, proving `False` and impacting Fiat-Crypto pipelines. ([source](https://nvd.nist.gov/vuln/detail/CVE-2026-72705))

### `COMP-273` — reflection_metaprogramming_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expose unverified reflection or tactic metaprogramming round-trips inside the trusted proof-checking boundary of cryptographic verifiers.
- **WHEN:** Using F* tactics or reflection APIs to synthesize or validate HACL* or EverCrypt correctness proofs.
- **WHY:** Serialization mismatches between internal ASTs and reflected inductive signatures let metaprograms assert false invariants and derive `False` without custom axioms.
- **PROOF:** FStarLang/FStar Issue #4480 ("`inspect_pack_sigelt` is false for *every* Sg_Inductive: the reflection API proves `False`") demonstrated proof forgery via reflection round-trip inconsistency. ([source](https://github.com/FStarLang/FStar/issues/4480))

### `COMP-042` — rust_unsafe_ub (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER execute code compiled with CPU target features that the executing thread does not support.
- **WHEN:** Invoking `unsafe` functions or intrinsics compiled with architecture-specific target features without verifying support on the current thread of execution.
- **WHY:** Running instructions or codegen targeting unsupported CPU features triggers immediate Undefined Behavior under Rust's core language rules.
- **PROOF:** Rustonomicon target-feature Undefined Behavior rule in src/what-unsafe-does.md. ([source](https://github.com/rust-lang/nomicon/blob/master/src/what-unsafe-does.md))

### `COMP-074` — cpp_smart_pointer_const_propagation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER apply a top-level const qualifier to a C++ iterator or smart-pointer wrapper expecting it to make the pointed-to element immutable.
- **WHEN:** Writing or consuming C++ pointer-like wrappers, smart pointers, or container iterators where pointee immutability is intended.
- **WHY:** Unlike raw pointers, which provide separate syntactic positions for pointer vs. pointee constness, C++ has no language syntax to project a const qualifier onto the target of a user-defined pointer-like class; const applies only to the wrapper instance itself while still allowing mutation of the target object.
- **PROOF:** C++ FQA [18.2]: declaring 'const iterator' makes the iterator object itself immutable rather than the pointed-to element, forcing standard containers to maintain separate iterator and const_iterator types. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-080` — cpp_placement_new_self_delegation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER invoke placement new on the `this` pointer inside a C++ constructor to delegate initialization to another constructor of the same class.
- **WHEN:** Trying to reuse initialization logic across multiple overloaded C++ constructors without helper methods or delegating constructor support.
- **WHY:** Placement new on `this` constructs a fresh object over storage whose base subobjects, vptrs, and members have already begun initialization, violating C++ object lifetime rules and causing double construction, skipped destructors on unwind, or corrupted subobject state as class complexity grows.
- **PROOF:** C++ FQA [10.3]: calling placement new inside a constructor to run another constructor breaks C++ object rules and collapses under complex member and inheritance semantics. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-082` — cpp_placement_new_array_alignment_ub (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use placement new over a raw byte array to construct arrays of non-default-constructible C++ objects without explicit alignment guarantees and exception-rollback logic.
- **WHEN:** Preallocating uninitialized storage to construct fixed arrays of objects whose constructors take arguments while avoiding std::vector overhead.
- **WHY:** Raw buffer placement new cannot portably guarantee the target type's alignment requirements without special alignment handling, and if a constructor throws on element `k`, already-constructed elements `0..k-1` are not automatically destroyed, leaking resources or corrupting memory.
- **PROOF:** C++ FQA [10.5]: initializing arrays of non-default-constructible objects via placement new requires non-portable storage alignment and is hard to make exception-safe if construction throws partway through. ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-110` — cpp_constructor_partial_init_leak (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER hold newly acquired resources in bare pointer members inside a C++ constructor that can throw exceptions.
- **WHEN:** When a constructor allocates memory or system handles before performing operations or sub-object constructions that may throw.
- **WHY:** When a constructor exits via an exception, the class's own destructor is never invoked—only destructors of already-constructed sub-objects run—so any resource stored only in a bare pointer member leaks permanently.
- **PROOF:** C++ FQA [17.4] (exceptions.html): skipped enclosing class destructor when constructor throws versus sub-object destructor invocation ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-113` — cpp_polymorphic_throw_static_slicing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER throw an exception object through a base-class reference expecting downstream catch blocks to match its derived type.
- **WHEN:** When passing a DerivedEx instance into a helper taking BaseEx& and executing throw e; while callers write catch(DerivedEx&).
- **WHY:** Unlike virtual method dispatch, C++ throw binds solely to the static compile-time type of its operand expression (BaseEx), re-typing the thrown exception so catch(DerivedEx&) blocks fail to match and silently miss it.
- **PROOF:** C++ FQA [17.8] (exceptions.html): void f(BaseEx& e) { throw e; } failing to enter catch(DerivedEx&) due to static-type binding of throw ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-118` — cpp_naive_template_parameterization (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT parameterize an existing concrete C++ class into a template<typename T> class while assuming identical name lookup and parsing rules.
- **WHEN:** Converting non-template classes that reference dependent nested types or nondependent symbols into C++ class templates.
- **WHY:** Template definitions change name resolution via nondependent name lookup rules and require explicit typename disambiguation for dependent types, causing previously valid member declarations to fail compilation.
- **PROOF:** C++ FQA [35.2]: nondependent name lookup and mandatory typename keyword breaking naive class-to-template conversion ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-165` — multi_purpose_variable_lifetime_aliasing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER reuse a single pointer variable for multiple unrelated lifetimes or roles within the same function.
- **WHEN:** When complex control flow in C/C++ shares one local pointer across distinct allocation and cleanup paths.
- **WHY:** Overlapping lifetimes obscure whether the referenced memory was already released, causing expired pointer dereferences.
- **PROOF:** CWE-825 / CVE-2023-26463: reusing one variable for multiple purposes in a function led to expired pointer dereference. ([source](https://cwe.mitre.org/data/definitions/825.html))

### `COMP-264` — pqc_arithmetic_timing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT treat x86-64 constant-time test results as valid for embedded Arm or cross-compiled PQC targets
- **WHEN:** Validating constant-time cryptographic libraries deployed across heterogeneous CPU architectures
- **WHY:** Instruction selection for arithmetic, division, and shifts differs by ABI and target microarchitecture, introducing variable-time instructions only on specific targets.
- **PROOF:** KyberSlash (IACR TCHES 2025) bypassed x86-oriented reviews and leaked keys on Arm Cortex-M4/Cortex-A7, prompting Valgrind secret-taint checks across compiled SUPERCOP primitives. ([source](https://kannwischer.eu/papers/2024_kyberslash_preprint20240628.pdf))

### `COMP-002` — binary_representation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER hardcode two's complement bit-level assumptions as universal across all computing hardware.
- **WHEN:** Writing low-level bit-manipulation, serialization, or portable binary integer code targeting heterogeneous or mainframe hardware such as Unisys ClearPath Dorado series.
- **WHY:** Bit sequences encoding negative numbers differ fundamentally between two's complement, ones' complement (used by ClearPath Dorado), sign-magnitude, and offset binary, misinterpreting values and signs when two's complement layout is assumed.
- **PROOF:** Unisys ClearPath Dorado series mainframes using ones' complement signed integer representation alongside sign-magnitude, offset binary, and base -2 representations. ([source](https://en.wikipedia.org/wiki/Signed_number_representations))

### `COMP-005` — cache_coherency (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER co-locate thread-private or read-mostly data inside the same cache block (cache line) as data modified by another core.
- **WHEN:** Multicore or multiprocessor systems with hardware cache coherence where one participant reads immutable data sharing a cache block with data mutated by another participant.
- **WHY:** Coherence hardware tracks ownership at the smallest cache-block unit rather than per variable; mutations by one core invalidate the entire block, forcing unaffected readers to reload the full cache block and pay true-sharing coherence overhead.
- **PROOF:** False sharing across distributed coherent caches operating at fixed cache-block granularity. ([source](https://en.wikipedia.org/wiki/False_sharing))

### `COMP-015` — cpu_speculative_execution (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely on software bounds checks or branch conditions alone to isolate private memory from untrusted code or JIT-compiled scripts on speculative-execution CPUs.
- **WHEN:** Modern microprocessors with branch prediction and speculative execution, including browser JavaScript JIT engines and OS/user-mode boundaries.
- **WHY:** On branch misprediction, the CPU speculatively executes memory accesses that depend on private data; even though architectural state is rolled back, the resulting data cache state creates an observable timing side-channel that attackers probe to extract the private data.
- **PROOF:** CVE-2017-5753 (Spectre-V1 bounds check bypass) and CVE-2017-5715 (Spectre-V2 branch target injection), including JavaScript JIT engines reading cross-origin or browser process memory. ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-016` — cpu_speculative_execution (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume Intel's 2018 CPU hardware redesigns for Meltdown and Spectre-V2 eliminate Spectre-V1 bounds-check bypass vulnerabilities.
- **WHEN:** Deploying software on processors with Meltdown and Spectre-V2 hardware mitigations without software-level Spectre-V1 protections.
- **WHY:** The 2018 microarchitectural redesign specifically addressed Spectre-V2 and Meltdown, leaving Spectre-V1 bounds-check bypass speculative cache side-channels unmitigated in hardware and requiring OS/application software patches at a performance cost.
- **PROOF:** Intel's early 2018 CPU hardware mitigation announcement, which explicitly targeted Spectre variant 2 and Meltdown while excluding Spectre variant 1 (CVE-2017-5753). ([source](https://en.wikipedia.org/wiki/Spectre_%28security_vulnerability%29))

### `COMP-019` — hardware_fpu_verification (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER ship hardware floating-point division units without exhaustively validating every entry in the FPU division lookup table.
- **WHEN:** Designing or qualifying hardware floating-point division algorithms (such as early Intel Pentium FPUs) for high-precision binary floating-point operands.
- **WHY:** Missing values in the FPU's division lookup table inject small calculation errors on specific high-precision operand pairs that can recur frequently and compound into significant deviations.
- **PROOF:** Intel Pentium FDIV bug (1994, discovered by Prof. Thomas R. Nicely), forcing Intel's first full microprocessor recall and a $475 million pretax charge. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))

### `COMP-021` — integer_arithmetic (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume integer overflow wraps modulo 2^W across all processor classes when targeting GPUs or DSPs.
- **WHEN:** Executing integer arithmetic that exceeds representable bounds on GPUs or DSPs using saturation arithmetic rather than modular wrap-around.
- **WHY:** Saturating hardware clamps out-of-range values to the representable minimum or maximum instead of reducing modulo 2^W, breaking algorithms that depend on wrap-around bit patterns.
- **PROOF:** Saturation arithmetic on graphics processing units (GPUs) and digital signal processors (DSPs) clamping overflowed results to representable min/max bounds. ([source](https://en.wikipedia.org/wiki/Integer_overflow))

### `COMP-026` — memory_ordering (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER port lock-free or concurrent code to weakly ordered architectures such as DEC Alpha without explicit memory barrier instructions.
- **WHEN:** Running multithreaded algorithms relying on inter-thread memory visibility order on DEC Alpha or similar weakly ordered CPUs.
- **WHY:** DEC Alpha makes practically no guarantees about cross-thread memory ordering to maximize cache and memory-bank bandwidth, causing arbitrary reordering failures unless explicit memory barrier instructions are inserted.
- **PROOF:** DEC Alpha weak memory ordering model providing practically no hardware memory-order guarantees. ([source](https://en.wikipedia.org/wiki/Memory_ordering))

### `COMP-028` — memory_safety (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow a garbage-collected object's finalizer to create new incoming references to that object unless the runtime performs object resurrection.
- **WHEN:** Executing a finalizer on an unreachable object immediately prior to garbage-collector destruction.
- **WHY:** If the GC destroys the object after its finalizer re-attaches a reachable reference, the newly created reference becomes a dangling reference pointing to reclaimed memory.
- **PROOF:** Tracing and reference-counting GC finalizer resurrection requirement to prevent dangling references upon object reclamation. ([source](https://en.wikipedia.org/wiki/Dangling_pointer))

### `COMP-030` — numerical_analysis (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER subtract two approximate numbers of nearly equal magnitude expecting bounded relative error in the difference, even when each operand has <0.2% relative error.
- **WHEN:** Computing a - b on measured or rounded inputs whose true difference |a - b| is comparable to the absolute input approximation error.
- **WHY:** Leading matching digits cancel while input approximation errors do not, shrinking the true difference signal while preserving full absolute error and driving relative error toward or beyond 100%.
- **PROOF:** Catastrophic cancellation of L1=253.51 cm and L2=252.49 cm rounded to 254 cm and 252 cm (<0.2% input error) yields 2 cm vs true 1.02 cm (~100% difference error). ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

### `COMP-032` — numerical_analysis (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume increasing operand magnitude or shifting units (e.g., cm to km) reduces subtraction cancellation error.
- **WHEN:** Subtracting two large-magnitude approximate quantities separated by a small difference comparable to their input error.
- **WHY:** Cancellation relative error is invariant to input scale and depends solely on the magnitude of the difference relative to the absolute input errors.
- **PROOF:** Subtracting 2.00052 km from 2.00054 km (approximating 2.0005249 km and 2.0005351 km) produces the exact same relative error explosion as 54 cm - 52 cm. ([source](https://en.wikipedia.org/wiki/Catastrophic_cancellation))

## Tier A — Empirical Failure Modes & Postmortems (78)

### `COMP-093` — cpp_placement_new_mmio_hardware (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use placement new with constructing classes to bind C++ objects onto memory-mapped hardware device registers
- **WHEN:** When mapping peripheral devices (such as hardware timers) at fixed memory-mapped I/O addresses in embedded or driver code
- **WHY:** Placement new executes the class constructor against the target MMIO address, directly writing to and mutating live hardware register state instead of cleanly binding an init/access interface to pre-existing physical hardware.
- **PROOF:** C++ FQA [11.10] — placement new Timer(place) mutating memory-mapped hardware timer registers ([source](https://yosefk.com/c++fqa/dtor.html))

### `COMP-103` — cpp_oom_exception_recovery (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on C++ operator new throwing exceptions as your sole mechanism for graceful out-of-memory recovery.
- **WHEN:** When building C++ applications expected to report OOM errors cleanly or survive memory exhaustion without crashing.
- **WHY:** C++ does not throw exceptions on stack overflow so recursive code still crashes hard, recovery logic inside catch blocks itself requires memory unless pre-reserved in advance, and exception unwinding obscures the failing call stack.
- **PROOF:** C++ FQA [16.6] (heap.html): lack of stack-overflow exceptions under recursion, unreserved memory needed in OOM catch blocks, and obscured call stacks ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-167` — type_inference_and_editions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER switch unconstrained type-variable fallback for diverging expressions (!) from () to ! globally outside an edition migration.
- **WHEN:** Stabilizing the never type (!) in a type checker whose inference engine historically falls back unconstrained diverging branches to ().
- **WHY:** Existing code relies on diverging expressions defaulting to () when type inference leaves variables unconstrained; switching fallback to ! globally breaks compiling crates, forcing Rust to revert stabilization PR #65355 via #67224 over regressions #66757 and #67225 and gate the switch on Rust 2024 plus future-compatibility warnings.
- **PROOF:** rust-lang/rust#35121 (PR #65355 reverted by PR #67224 due to regressions #66757 and #67225; staged via Rust 2024 #123748 and PR #141937) ([source](https://github.com/rust-lang/rust/issues/35121))

### `COMP-169` — stdlib_synchronization_and_allocators (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allocate a standard library lock implementation's wait-queue table through the user-overridable global allocator.
- **WHEN:** Implementing std::sync::{Mutex, RwLock, Condvar} in user space (such as parking_lot's global hash table) in a language supporting custom global allocators.
- **WHY:** Custom global allocators defined by user programs routinely synchronize internally using standard library locks; if the standard library's locks call back into the global allocator to allocate their wait-queue hash table, locking requires allocating and allocating requires locking, producing a cyclic deadlock.
- **PROOF:** rust-lang/rust#93740 (cyclic dependency blocker analysis for replacing std::sync locks with parking_lot in PR #56410) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-181` — error_handling_control_flow (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER introduce a try()-style error-propagation builtin that implicitly returns zero values from the enclosing function and delegates error wrapping to defer.
- **WHEN:** Designing error-handling syntax extensions for languages with multi-value returns and explicit error values.
- **WHY:** A try() builtin hides early-return control flow inside expressions, restricts usage strictly to functions whose final return parameter is error, forces preceding return values to zero values, and pushes error augmentation into disconnected defer blocks.
- **PROOF:** golang/go#32437 ("Proposal: A built-in Go error check function, try"), closed in issuecomment-512035919 after community design review. ([source](https://github.com/golang/go/issues/32437))

### `COMP-184` — compiler_frontend_tooling (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER gate breaking language semantics (such as loop-variable scoping or build-tag parsing) behind an alternate source file extension.
- **WHEN:** Migrating a language toolchain across incompatible semantic changes in existing compilers, build tools, and editor integrations.
- **WHY:** Build systems (go/build GoFiles lists), compiler drivers (go tool compile), and editor plugins hardcode the .go suffix, while older toolchains silently ignore unrecognized extensions—causing fractured builds, silent file omission, and broken IDE support.
- **PROOF:** golang/go#59968 ("cmd/go: add .ʕ◔ϖ◔ʔ as an alternate spelling of .go in file names"), illustrating suffix-based semantic splits for #57001 and #56010. ([source](https://github.com/golang/go/issues/59968))

### `COMP-216` — code_generator_noncomputable (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Lean 4's IR generator to automatically flag or reject computable definitions that pattern-match on a noncomputable value
- **WHEN:** When defining a computable def whose body inspects a noncomputable declaration (such as one built via Classical or Nat.find using @[implemented_by] WellFounded.fix') in a match expression.
- **WHY:** The code generator can fail to propagate the noncomputable marker from the matched noncomputable helper (char) to the caller (bug), causing compilation to abort late with 'IR check failed at bug._rarg, error: unknown declaration char' instead of an elaboration-time noncomputable diagnostic.
- **PROOF:** leanprover/lean4#1785: Calling match char R inside computable def bug (where noncomputable def char uses Nat.find and @[implemented_by] WellFounded.fix') fails IR verification with unknown declaration 'char'. ([source](https://github.com/leanprover/lean4/issues/1785))

### `COMP-219` — typeclass_diamond_synthesis (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume diamond class inheritance in Lean 4 avoids generating redundant direct-parent coercion instances
- **WHEN:** When building multi-layer typeclass hierarchies where a class E extends C and non-preferred parent D, and D extends multiple classes A and B.
- **WHY:** Lean 4 generates a shortcut instance (E.toB) for the non-direct ancestor B via non-preferred parent D alongside D.toB and E.toD, injecting redundant branches into typeclass search and measurably degrading synthesis performance across large hierarchies.
- **PROOF:** leanprover/lean4#2905: 'getInstancePriority? `E.toB' returns 'some 1000', causing trace.Meta.synthInstance to try E.toB in addition to D.toB/E.toD; disabling these shortcuts sped up Mathlib4 PR #6403. ([source](https://github.com/leanprover/lean4/issues/2905))

### `COMP-222` — native_plugin_linking_macos (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enable precompileModules in Lake projects targeting macOS 15.4+ without verifying __DATA_CONST segment flags
- **WHEN:** When building a Lean 4 project with 'precompileModules' enabled on macOS Sequoia 15.4 so Lean dynamically loads compiled .dylib plugins via dlopen.
- **WHY:** macOS 15.4 dyld rejects the generated plugin shared library because its __DATA_CONST segment lacks the SG_READ_ONLY flag, causing dlopen to throw an uncaught lean::exception and abort the build with exit code 134.
- **PROOF:** leanprover/lean4#7917: Building PrecompileBugRepro on macOS 15.4 (nightly-2025-04-10) fails at dlopen of PrecompileBugRepro_Basic.dylib with '(__DATA_CONST segment missing SG_READ_ONLY flag)' and exit code 134. ([source](https://github.com/leanprover/lean4/issues/7917))

### `COMP-225` — recursive_unfold_lemma_codegen (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT nest a structural-recursion match underneath an unrelated outer match if callers must unfold the function
- **WHEN:** When writing a structurally recursive Lean 4 function that branches on an auxiliary expression (like 'match f t with') before pattern-matching on the decreasing argument.
- **WHY:** Lean 4's unfold-theorem generator fails to synthesize the equation lemma when the structural recursion match is nested inside a non-recursive outer match, causing 'unfold fn' to error even though hoisting the structural match to the outer level succeeds.
- **PROOF:** leanprover/lean4#2962: In Lean 4.3.0-rc2, 'unfold replace' (outer 'match f t', inner 'match t') fails with 'failed to generate unfold theorem for replace', while 'replace'' with swapped matches succeeds. ([source](https://github.com/leanprover/lean4/issues/2962))

### `COMP-226` — lake_package_manager (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT run `lake update` on a project with a `[[require]]` `path` dependency unless the required `name` matches the target package's actual name.
- **WHEN:** In Lean v4.13.0-rc4 when package `A` requires a local package `B` via `path = "../B"` and `B` already has a `lake-manifest.json`.
- **WHY:** When `name` in `lakefile.toml` differs from the target package name (e.g., `"X"` vs `"B"`), `lake update` prints `error: A: package 'B' was required as 'X'` yet still deletes the entire `B` directory outside `.lake`.
- **PROOF:** leanprover/lean4#5876: package A requiring `name = "X", path = "../B"` when B has `lake-manifest.json` causes `lake update` to print `error: A: package 'B' was required as 'X'` and delete directory B. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-227` — lake_package_manager (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER point a `lakefile.toml` `[[require]]` `path` to `".."` and run `lake update` without first verifying the exact dependency `name`.
- **WHEN:** When organizing nested Lean 4 packages where a subpackage requires its parent directory via `path = ".."`.
- **WHY:** A typo in the required package `name` triggers Lake's directory-removal path on `".."` before aborting, wiping the entire parent directory along with the current working directory (`cwd`) itself.
- **PROOF:** leanprover/lean4#5876: author reports a `name` typo with `path = ".."` caused `lake update` to delete the whole parent directory including `cwd`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-230` — kernel_reduction_performance (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that two definitions proven definitionally equal by `rfl` have comparable `decide` kernel-reduction latency.
- **WHEN:** When replacing an explicit list literal (`parts2`) with an `rfl`-equivalent programmatic construction (`parts` via `List.insert`) in Lean 4.
- **WHY:** Although `parts = parts2 := rfl` succeeds quickly, `decide` on `parts2` finishes rapidly whereas `decide` on `parts` repeatedly reduces nested `if`/`match` branches inside `List.insert` and `Decidable` instances, hitting heartbeat blowup.
- **PROOF:** leanprover/lean4#2564: `parts = parts2 := rfl` and `decide` on literal `parts2` are both quick, while `decide` on `parts` (nested `List.insert`) hits heartbeat blowup. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-238` — cpp_memory_model_formal_spec (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat the C++ standard's informal "no out-of-thin-air" sentence as a formal guarantee when proving relaxed atomic algorithms correct.
- **WHEN:** When auditing or formally reasoning about lock-free protocols under strict C++20 memory-model semantics without acquire/release ordering.
- **WHY:** WG21 concurrency authors acknowledge the anti-OOTA prose is too imprecise to constrain real compilers or hardware; relying on it instead of strict formal C++20 rules (such as acquire/release synchronization) leaves subtle cyclic-dependency bugs unaddressed.
- **PROOF:** Hans Boehm and Paul E. McKenney (CppCon 2020, 'A Relaxed Guide to memory_order_relaxed') state that WG21 left the post-C++11 wording ('should ensure that no out of thin air values are computed that circularly depend on their own computation') in the standard out of necessity despite knowing it is 'embarrassingly hand wavy' and insufficient. ([source](https://www.youtube.com/watch?v=cWkUqK71DZ0))

### `COMP-261` — constant_time_compilation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume LLVM IR select instructions guarantee branchless machine code without post-RA lowering protection
- **WHEN:** Authoring or auditing LLVM-compiled constant-time libraries targeting x86-64 or AArch64
- **WHY:** Standard IR select remains transparent to target-agnostic and backend optimization passes that can split paths or emit variable-latency conditional moves on tainted operands.
- **PROOF:** Trail of Bits LLVM Constant-Time Coding Support RFC documents IR select leaking via backend if-conversion/branching, motivating __builtin_ct_select expanded only post-register-allocation to CMOV/CSEL. ([source](https://blog.trailofbits.com/2025/12/02/introducing-constant-time-support-for-llvm-to-protect-cryptographic-code/))

### `COMP-269` — compiler_ir_lowering (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expand constant-time conditional-selection intrinsics into target IR prior to register allocation in LLVM backends.
- **WHEN:** Lowering branchless cryptographic selection primitives across target-independent LLVM optimization and instruction-selection pipelines.
- **WHY:** Mid-end and pre-RA machine passes treat generic `select` nodes as optimizable value choices, converting them into branches when heuristic cost models favor jumping.
- **PROOF:** Trail of Bits and LLVM developers ("Constant-Time Coding Support in LLVM") deferred `llvm.ct.select` expansion to Post-RA Expansion so `cmov`/`csel` survives optimizer lowering. ([source](https://llvm.org/devmtg/2025-10/slides/quick_talks/alexandre.pdf))

### `COMP-068` — rust_type_casts (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER cast a raw slice pointer (`*const [T] as *const [U]`) expecting Rust to rescale the slice length metadata to match the byte size of the new element type.
- **WHEN:** Using `as` to cast raw slice pointers between element types of different sizes (`*const [u16] as *const [u8]`).
- **WHY:** Raw slice `as` casts preserve the element count metadata verbatim without adjusting for element width, silently truncating the viewed memory span when narrowing element size (or overshooting it when widening).
- **PROOF:** Rustonomicon `casts.md` raw slice cast example (`*const [u16] as *const [u8]` yields a slice covering only half the original memory). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-204` — asan_stack_use_after_scope_false_positive (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER treat Clang 15 AddressSanitizer stack-use-after-scope reports inside realloc or memcpy paths as definitive stack bugs without checking pointer provenance.
- **WHEN:** Upgrading large C++ codebases such as ClickHouse to Clang 15 with AddressSanitizer enabled on custom allocator or realloc paths.
- **WHY:** Clang 15 ASan interceptor and stack-size limit changes can trigger spurious stack-use-after-scope errors inside __asan_memcpy called from realloc on heap buffers whose target addresses lie ~8 GB away from the thread's bp and sp stack registers.
- **PROOF:** llvm/llvm-project#58633: Clang 15 ASan reports stack-use-after-scope in __asan_memcpy from Allocator::realloc at 0x7f151225d980 while bp is 0x7f16fbf4f4f0. ([source](https://github.com/llvm/llvm-project/issues/58633))

### `COMP-229` — kernel_reduction_performance (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT use the kernel `decide` tactic on nested quantifiers over lists built with `List.insert` instead of constructor literals or `native_decide`.
- **WHEN:** When checking decidable propositions like `∀ x ∈ parts, ∀ y ∈ parts, x ++ y ∉ parts` with custom `Decidable` `match` instances (`decidableBex`/`decidableBall`).
- **WHY:** Kernel reduction evaluates `match` and `if a ∈ l then l else a :: l` expressions in `List.insert` slowly during `decide`, exhausting default heartbeats (requiring `set_option maxHeartbeats 600000`) even on a 7-element list where `native_decide` is fast.
- **PROOF:** leanprover/lean4#2564: `∀ (x) (_ : x ∈ parts) (y) (_ : y ∈ parts), x ++ y ∉ parts` is fast under `native_decide` but requires `set_option maxHeartbeats 600000` under `decide` on a 7-element `List.insert` list. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-231` — kernel_reduction_performance (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on `@[inline]` annotations on recursive list helpers to eliminate kernel `match`-reduction slowdowns under `decide`.
- **WHEN:** When marking functions containing `if`/`match` conditionals (like `@[inline] protected def List.insert`) that are later evaluated by `decide`.
- **WHY:** `@[inline]` optimizes compiled code used by `native_decide` (which runs fast on `parts`), but Lean's kernel reducer ignores compilation inlining during `decide`, still requiring `maxHeartbeats 600000` to reduce the unreduced `match` trees.
- **PROOF:** leanprover/lean4#2564: `@[inline] protected def List.insert` runs fast via `native_decide` on `parts`, yet `decide` on `parts` still blows past default heartbeats and needs `maxHeartbeats 600000`. ([source](https://github.com/leanprover/lean4/issues/2564))

### `COMP-064` — language_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not design or demand C++ to abolish all undefined behavior, implementation-defined behavior, and portability differences to emulate one fixed virtual machine (e.g., 32-bit x86 Linux) forever.
- **WHEN:** When proposing C++ language semantics intended to guarantee identical low-level execution across every platform.
- **WHY:** Unlike fully virtualized languages, C++ is built to expose underlying hardware rather than completely abstract it away; forcing C++ to lock into one legacy hardware model breaks its core systems-programming purpose and hardware portability.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") recounts debating Dan's demand for zero UB/implementation-defined behavior matching an old 32-bit x86 Linux machine forever, noting C++ exposes hardware rather than abstracting it completely away. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-067` — rust_concurrency_memory_model (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume Safe Rust prevents general race conditions (resource races or deadlocks), and NEVER rely on thread execution timing in `unsafe` code without controlling the scheduler/preemption.
- **WHEN:** Running multithreaded Rust under a normal OS scheduler where preemption is not controlled by the program.
- **WHY:** Preventing general race conditions is mathematically impossible without controlling preemption; while Safe Rust keeps resource races memory-safe, pairing an uncontrolled interleaving with `unsafe` code invariants (or omitting `Arc`/lifetime bounds) violates memory safety.
- **PROOF:** Rustonomicon `races.md` distinction between data races and general race conditions (noting RTIC preemption control vs. standard OS schedulers and `Arc<AtomicUsize>` lifetime requirements in `thread::spawn`). ([source](https://github.com/rust-lang/nomicon/blob/master/src/races.md))

### `COMP-069` — rust_type_casts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume `as` casts signal runtime corner-case failures or obey transitivity (`e as U1 as U2` implies `e as U2`), or treat safe integer-to-raw-pointer casts as safe to use.
- **WHEN:** Chaining `expr as Type` casts across numeric or raw-pointer types, or casting integers to raw pointers in safe Rust.
- **WHY:** True `as` casts are silently infallible at runtime—giving no indication on subtle corner cases—and non-transitive at the type level (`e as U2` may be rejected or differ from `e as U1 as U2`), while integer-to-pointer casts compile in safe code and fail catastrophically once dereferenced in `unsafe`.
- **PROOF:** Rustonomicon `casts.md` "Safety of casting" and "Transitivity" rules (`7u8 as bool` rejected statically, runtime casts infallible, `e as U1 as U2` non-transitive). ([source](https://github.com/rust-lang/nomicon/blob/master/src/casts.md))

### `COMP-072` — undefined_behavior (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not dismiss Undefined Behavior sanitizers and contract-checking tools on the assumption that platform owners can just define every hardware behavior directly.
- **WHEN:** When building software on a known target platform and deciding whether to invest in sanitizers and static/dynamic UB tooling.
- **WHY:** Focusing purely on low-level hardware semantics ignores programming-language contracts; without sanitizers and contract-checking tools, out-of-contract programmer mistakes remain undetected regardless of how well the hardware platform is defined.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out") critiques game developer Jonathan Blow's claim that platforms do not need UB sanitizers if they define hardware behavior, explaining it loses sight of the programming language level. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-075` — cpp_const_template_code_bloat (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER instantiate heavy C++ templates separately across const T* and T* (or const-qualified vs. unqualified type parameters) without checking binary size impact.
- **WHEN:** Compiling template containers and algorithms with both const-qualified and non-const type arguments in size-constrained C++ binaries.
- **WHY:** C++ treats T* and const T* as distinct types during template instantiation, causing the compiler to generate and emit duplicate copies of identical machine code under separate mangled symbols for every const variant.
- **PROOF:** C++ FQA [18.2] & [18.10]: instantiating std::vector or member templates over const and non-const pointer types emits duplicate symbol-table functions containing identical assembly code. ([source](https://yosefk.com/c++fqa/const.html))

### `COMP-097` — cpp_manual_heap_external_fragmentation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on uncompacted bare-pointer new/delete allocations across long-running production processes with mixed object sizes
- **WHEN:** When engineering C++ services intended for long or unlimited uptime under continuous dynamic heap churn
- **WHY:** Without managed pointers capable of heap compaction, freed gaps too small for subsequent allocation requests accumulate between live objects (external memory fragmentation), exhausting usable heap space despite ample aggregate free bytes.
- **PROOF:** C++ FQA [16.1] — external memory fragmentation under new/delete in long-uptime production systems ([source](https://yosefk.com/c++fqa/heap.html))

### `COMP-107` — cpp_exception_binary_bloat (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enable C++ exception support in resource-constrained systems assuming unused exceptions carry zero cost.
- **WHEN:** When targeting memory- or code-size-constrained environments, even when user code never writes try, catch, or throw.
- **WHY:** Compiler exception machinery emits large unwinding tables and implicit cleanup code that inflate executable size and add runtime overhead even if no exception is ever raised, while intermediate functions still require resource cleanup logic that can trigger secondary errors.
- **PROOF:** C++ FQA [17.1] (exceptions.html): executable code-size and runtime overhead observed with exception support enabled even when exceptions are never raised or mentioned ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-108` — cpp_fallible_constructor_zombies (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT perform complex fallible initialization inside C++ constructors expecting clean, readable error recovery.
- **WHEN:** When object creation can fail (such as opening files or acquiring external resources) or member constructors can throw.
- **WHY:** Constructors cannot return error codes, catching exceptions from member initializers requires convoluted function-try-block colon syntax, and non-throwing alternatives like std::ofstream force every caller to check a zombie validity flag.
- **PROOF:** C++ FQA [17.2] (exceptions.html): zombie std::ofstream pattern requiring validity checks and convoluted colon syntax for catching member constructor exceptions ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-115` — cpp_exception_contract_bug_masking (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT throw exceptions to handle programmer contract bugs like illegal null pointers or differentiate errors solely via data members.
- **WHEN:** When enforcing caller preconditions in C++ APIs or structuring catch blocks across subsystems.
- **WHY:** Throwing on an illegal caller invariant leaves the defective call site unfixed while disguising a bug as a runtime error, and classifying errors by exception data members forces catch blocks to intercept unhandleable errors and rethrow.
- **PROOF:** C++ FQA [17.10] (exceptions.html): confusing illegal null-pointer bugs with runtime errors and data-member exception categorization forcing catch-and-rethrow ([source](https://yosefk.com/c++fqa/exceptions.html))

### `COMP-120` — cpp_value_semantics_heavy_raii (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER retrofit heavyweight resource-owning classes with full-copy value semantics just to reuse generic algorithms like std::swap.
- **WHEN:** Defining default constructors, copy constructors, and operator= on classes managing heavy external state such as disk partitions.
- **WHY:** Generic value-based algorithms and pass-by-value call paths freely invoke copy construction and assignment, silently creating and wiping extra disk partitions or triggering exceptions across hidden temporary copies.
- **PROOF:** C++ FQA [35.3]: FileSystem class implementing partition-copying copy ctor and partition-wiping operator= to reuse std::swap ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-124` — cpp_specialization_representation_drift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT write a template specialization that alters the storage representation or access-speed contract of a generic container.
- **WHEN:** Specializing a sequence container template such as vector<bool> to pack bits instead of bytes while preserving logical container operations.
- **WHY:** Callers treat performance and direct byte-level element access as observable behavior; bit-packing silently introduces bit-manipulation overhead and breaks the user's uniform mental model of the container.
- **PROOF:** C++ FQA [35.7]: STL vector<bool> bit-packing specialization breaking performance predictability and uniform vector semantics ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-170` — stdlib_synchronization_and_movability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER wrap non-movable OS primitives like `pthread_mutex_t` inline inside movable language lock types without heap indirection.
- **WHEN:** Designing standard library `Mutex`, `RwLock`, or `Condvar` abstractions in a language with move-by-default value semantics.
- **WHY:** Primitives such as `pthread_mutex_t` cannot be relocated in memory after initialization, so embedding them directly in a movable struct violates their address-stability invariant; avoiding this forces `Box` heap allocation and pointer indirection on every lock and blocks `const` constructors for `static` locks.
- **PROOF:** rust-lang/rust#93740 (analysis of `pthread_mutex_t` non-movability forcing `Box` indirection and preventing `const` constructors in `std::sync`) ([source](https://github.com/rust-lang/rust/issues/93740))

### `COMP-176` — type_system_and_normalization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER eagerly normalize type-level constant expressions or associated-type projections everywhere during typechecking before equality or layout demands it.
- **WHEN:** Resolving associated types (`<T as Trait>::AssocType`) and unevaluated const generics (`[T; {1+1}]`) in a compiler type checker.
- **WHY:** Eager normalization forces enclosing definitions to evaluate type-level constants they contain immediately, triggering cyclic dependency errors between a constant and its parent item—so severe that a one-line fix for #43408 breaks `libcore` compilation—whereas deferring normalization until type unification or miri/codegen layout avoids the cycle.
- **PROOF:** rust-lang/rust#60471 and #72219 (eager constant normalization cycle breaking `libcore` when attempting to fix #43408) ([source](https://github.com/rust-lang/rust/issues/60471))

### `COMP-182` — generic_stdlib_equality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use slices.Equal[T comparable] to compare slices that may contain floating-point NaNs when identical NaN positions should count as equal.
- **WHEN:** Comparing two []float32 or []float64 slices using Go's generic slices.Equal function.
- **WHY:** slices.Equal compares elements sequentially with the built-in == operator under the comparable constraint; because IEEE-754 NaN != NaN, any matching NaN pair causes Equal to short-circuit and return false, requiring slices.EqualFunc with custom NaN handling instead.
- **PROOF:** golang/go#45955 ("slices: new package to provide generic slice functions") explicitly documents on Equal[T comparable] that "Floating point NaNs are not considered equal." ([source](https://github.com/golang/go/issues/45955))

### `COMP-183` — build_system_portability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT permit unrestricted Unicode characters in compiler import paths, module paths, or source file names without cross-platform filesystem normalization checks.
- **WHEN:** Designing compiler package discovery, module resolution, or source file naming rules targeting multiple operating systems.
- **WHY:** Case-insensitive filesystems and OS-specific Unicode path handling introduce subtle cross-platform resolution and collision bugs, breaking the guarantee that modules work identically across all supported systems.
- **PROOF:** golang/go#59968 (citing golang/go#45549 on Unicode in import paths, module paths, and file names across case-insensitive filesystems). ([source](https://github.com/golang/go/issues/59968))

### `COMP-185` — build_system_reproducibility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow go build or go install to execute arbitrary user code or code generators during compilation to embed static assets.
- **WHEN:** Designing build-time asset embedding or preprocessing pipelines in Go toolchains (cmd/go).
- **WHY:** Running arbitrary code during go build or go install violates Go's compilation safety policy; conversely, checking in go:generate-produced *.go asset wrappers bloats Git history with larger duplicate copies, whereas omitting them breaks go install and forces custom Makefiles.
- **PROOF:** golang/go#35950 ("cmd/go: support embedding static assets (files) in binaries") affirms "No code execution at compilation time; that is a long-standing Go policy" and details go:generate Git-history bloat vs go install breakage. ([source](https://github.com/golang/go/issues/35950))

### `COMP-187` — type_system_addressability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow taking the address of an untyped constant literal (such as &3) in Go-like expression semantics.
- **WHEN:** Extending address-of (&) rules beyond addressable lvalues and typed composite literals (&S{}) to scalar constant expressions.
- **WHY:** Unlike composite literals that carry an explicit type S, an untyped constant like 3 has no concrete runtime type, leaving storage allocation size, memory representation, and pointer type (*int vs *int64 vs *float64) ambiguous without an explicit type.
- **PROOF:** golang/go#45624 ("spec: expression to create pointer to simple types") states &3 fails because "3 does not have a type, so that just won't work" (contrasted with typed &S{} or new(int, 3)). ([source](https://github.com/golang/go/issues/45624))

### `COMP-188` — garbage_collection_runtime (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER implement parallel tri-color GC marking as an unclustered, memory-oblivious pointer graph flood on modern multi-core or NUMA systems.
- **WHEN:** Scaling tracing garbage collection where CPU clock speeds outpace DRAM latency and multiple cores contend on shared memory buses.
- **WHY:** Processing heap edges without spatial, temporal, or NUMA topology awareness causes random jumps across distant memory pages and repeated accesses spread across the GC cycle; in Go's runtime, 85% of GC time goes to the scan loop and >35% of scan-loop cycles stall solely on memory accesses.
- **PROOF:** golang/go#73581 ("runtime: green tea garbage collector") measures 85% average GC time spent in the scan loop and >35% of scan-loop CPU cycles stalled solely on memory accesses. ([source](https://github.com/golang/go/issues/73581))

### `COMP-189` — coverage_guided_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER ship or enable a -keepfuzzing (continue-past-first-crash) flag in a coverage-guided fuzzer before implementing crash deduplication.
- **WHEN:** Designing or operating an automated mutating fuzzer (such as Go's testing.F FuzzFoo engine) over long runs.
- **WHY:** Without crash deduplication across distinct mutated inputs, a single underlying bug hit by slightly different mutations repeatedly emits duplicate crash reports, drowning unique defects in noise.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") explicitly lists deduplication of similar crashes caused by different mutations as a prerequisite to implementing -keepfuzzing ("to reduce noise"). ([source](https://github.com/golang/go/issues/44551))

### `COMP-190` — coverage_guided_fuzzing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Go 1.18's initial testing.F fuzzing engine for -race/-msan sanitized runs, struct parameters, or Go 1 backward-compatibility stability.
- **WHEN:** Writing Go fuzz targets (FuzzFoo) in Go 1.18 or depending on testing.F APIs and sanitizers.
- **WHY:** Go 1.18 shipped fuzzing as an experimental feature excluded from the Go 1 compatibility promise, explicitly omitting -race and -msan support, custom dictionaries, per-package coverage scoping, and structured/non-primitive fuzz parameters.
- **PROOF:** golang/go#44551 ("testing: add fuzz test support") marks Go 1.18 fuzzing as experimental outside the Go 1 compatibility promise and lists -race/-msan, dictionaries, and struct/non-primitive fuzzing as omitted. ([source](https://github.com/golang/go/issues/44551))

### `COMP-193` — type_system_and_qualifiers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT overload Go's compile-time 'const' keyword to represent runtime immutable type qualifiers.
- **WHEN:** When adding immutable type qualifiers to Go's type system while preserving existing Go 1.x constant semantics.
- **WHY:** Overloading 'const' conflates compile-time constants with runtime read-only type qualifiers, creating semantic ambiguity and syntactic friction identified as a major flaw requiring redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-194` — type_system_and_qualifiers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT design Go immutability qualifiers with viral 'const'-poisoning semantics across function and interface signatures.
- **WHEN:** When introducing immutability into a Go 1.x-compatible type system where existing packages lack immutability annotations.
- **WHY:** Viral 'const'-poisoning forces cascading qualifier annotations and verbosity across callers and interfaces, making adoption impractical and motivating a second-revision redesign in golang/go#27975.
- **PROOF:** golang/go#27975 (proposal: spec: immutable type qualifier, Oct 7 revision update) ([source](https://github.com/golang/go/issues/27975))

### `COMP-197` — memory_model_and_addressing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a Go '[]byte' slice can allocate or address more than half of the virtual address space on 32-bit targets.
- **WHEN:** When sizing large byte buffers or slices in Go programs compiled for 32-bit architectures.
- **WHY:** Go's 'len' and slice indices use the signed platform-sized 'int' type, which on 32-bit machines caps the maximum slice length at 2^31 - 1 and restricts any single '[]byte' slice to half the address space.
- **PROOF:** golang/go#19623 (proposal: spec: change int to be arbitrary precision) ([source](https://github.com/golang/go/issues/19623))

### `COMP-217` — typeclass_transparency_leak (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use a reducible or plain def type synonym to isolate a type from existing typeclass instances
- **WHEN:** When defining a type copy via 'def my_copy (E : Type*) := E' in Lean 4 to selectively omit instances (like Norm) present on the underlying type E.
- **WHY:** Typeclass synthesis can see through the def alias during pending-synthesis and projection resolution, erroneously caching and synthesizing the underlying type's Norm instance on 'my_copy E →L[𝕜] my_copy E' even though no Norm instance was registered for my_copy.
- **PROOF:** leanprover/lean4#9077: In Lean 4.21.0-rc3 with Mathlib, '#synth Norm (my_copy E →L[𝕜] my_copy E)' succeeds despite my_copy E lacking a Norm instance, corrupting Riemannian metric formalizations. ([source](https://github.com/leanprover/lean4/issues/9077))

### `COMP-228` — build_tool_security (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER execute `lake update` on an untrusted or uninspected `lakefile.toml` that contains `[[require]]` `path` entries.
- **WHEN:** When cloning, auditing, or building third-party Lean 4 repositories on Lean v4.13.0-rc4.
- **WHY:** A malicious `lakefile.toml` can pair any target `path` outside `.lake` with a mismatched `name` field, causing `lake update` to delete arbitrary local directories on disk while reporting a package-name error.
- **PROOF:** leanprover/lean4#5876: issue confirms `lake update` can be made to delete any path outside `.lake` using a malicious `lakefile.toml` with a `name` error on a `[[require]]` `path`. ([source](https://github.com/leanprover/lean4/issues/5876))

### `COMP-235` — typeclass_synthesis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat an `abbrev TypeMax` plus a `(priority := high)` instance as a complete fix for `Type max a b` synthesis failures.
- **WHEN:** When downstream Lean 4 goals still normalize or appear syntactically as `Type max a b` rather than `TypeMax.{a, b}`.
- **WHY:** Although `inferInstance` succeeds directly on `HLOS.{a} (TypeMax.{a, b})`, contexts that expose raw `Type max a b` still trigger `max a b =?= max a ?u` unification against the base instance and fail synthesis.
- **PROOF:** leanprover/lean4#2297: despite `instance (priority := high) HLOS_max' : HLOS.{a} (TypeMax.{a, b})`, mathlib4 still hits failing syntheses of `HLOS.{a} (Type max a b)`. ([source](https://github.com/leanprover/lean4/issues/2297))

### `COMP-241` — cpp_concurrency_api_contracts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT define or evaluate C++ object "thread safety" as freedom from high-level race conditions instead of freedom from API and data races.
- **WHEN:** When documenting concurrency guarantees or reviewing class interfaces in multi-threaded C++ codebases.
- **WHY:** High-level race conditions are properties of global interleaving and cannot be prevented locally by a class or function; targeting them obscures locally enforceable contracts against data races and API races, leaving callers unsure which concurrent method calls invoke undefined behavior.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?', Google C++ Concurrency & Style Guide author) explains why 'race condition' is the wrong criterion—unlike data/API races, race conditions depend on global scheduling and are not locally avoidable. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-243` — cpp_concurrency_type_composition (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT verify concurrent safety on a shared object by auditing pairwise method docs or inspecting transitive callee implementations.
- **WHEN:** When passing a shared object into multiple unrelated functions or separate classes across different threads.
- **WHY:** Unrelated functions have no knowledge of each other's pairwise concurrency contracts, and reading transitive function bodies does not hold across future edits—any downstream refactor in a callee can silently introduce an API race at the caller site.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') shows how unrelated functions `foo(shared_widget)` and `bar(shared_widget)` create an O(N^2) documentation problem and break whenever any transitive callee changes its implementation details. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-245` — cpp_internal_mutex_overuse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT add internal mutexes to ordinary value or container classes unless their primary purpose is direct shared mutation across threads.
- **WHEN:** When designing general-purpose C++ data structures or domain types that are typically owned by one thread or wrapped inside higher-level synchronized components.
- **WHY:** Internal mutexes increase every instance's memory footprint, impose lock/unlock overhead on every operation, introduce lock-ordering deadlock risks, and become completely redundant whenever an enclosing class uses its own mutex to protect cross-member invariants.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') illustrates `JobRunner` holding an outer mutex plus two internally synchronized sets: `JobRunner` pays memory and lock/unlock overhead for three mutexes even though two of them do zero useful work. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-246` — cpp_external_mutex_encapsulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT design a C++ class that bundles data with a mutex while placing the burden of locking that mutex on the client caller.
- **WHEN:** When deciding whether synchronization should live inside a data-holding class or in the owning/coordinating layer in C++.
- **WHY:** Splitting state ownership from lock acquisition invites callers to forget locking, acquire locks inconsistently across compound operations, and suffer redundant nested locking when composed inside higher-level synchronized types.
- **PROOF:** Geoffrey Romer (CppCon 2018, 'What do you mean "thread-safe"?') explicitly critiques Herb Sutter's plenary example of a class holding data and a mutex locked by the client as problematic for composition and redundant locking. ([source](https://www.youtube.com/watch?v=s5PCh_FaMfM))

### `COMP-249` — cpp_nodiscard_compiler_qoi (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume [[nodiscard]] guarantees a compiler warning across all C++ toolchains without verifying your compiler's QoI behavior.
- **WHEN:** When relying on [[nodiscard]] annotations to enforce return-value handling across different compilers or CI toolchains.
- **WHY:** The C++ standard permits compilers to accept discarded [[nodiscard]] values without emitting a diagnostic as a quality-of-implementation choice, so unverified toolchains can silently swallow dropped error codes or query results.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) points out that standards committee members emphasize the compiler is not required to warn on ignored [[nodiscard]] return values, calling it a quality-of-implementation issue where you should switch compilers if yours ignores it. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-251` — cpp_error_code_nodiscard_types (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT design exception-free C++ APIs that return status or error-code types without marking the error type itself [[nodiscard]].
- **WHEN:** When building C++ libraries or subsystems where exceptions are disabled and failures are reported via returned error objects.
- **WHY:** Relying on per-function [[nodiscard]] annotations is error-prone as an API expands; any omitted function allows callers to ignore failure statuses and proceed with corrupted or uninitialized program state.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022), referencing Bjarne Stroustrup's CppCon opening keynote on error-code handling without exceptions, recommends defining a strong error-code type annotated directly with [[nodiscard]]. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-252` — cpp_raii_nodiscard_constructors (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT leave resource-acquiring or non-empty RAII constructors unmarked by [[nodiscard]] in C++20+ when an empty default constructor exists.
- **WHEN:** When writing C++20 or newer RAII wrappers, lock guards, or owning types whose parameterized constructors acquire a resource.
- **WHY:** If a caller forgets the variable name and writes an unnamed temporary construction statement, the object is constructed and immediately destroyed at the semicolon, silently releasing the lock or discarding the owned resource without a warning.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) highlights C++20 support for [[nodiscard]] on constructors—citing owning RAII types or a non-empty unique_ptr-style constructor—to catch immediately discarded statement temporaries while still allowing harmless default-constructed temporaries. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-253` — cpp_nodiscard_mutating_iterators (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT mark mutating functions like container::insert() [[nodiscard]] when their return value is merely an optional convenience iterator.
- **WHEN:** When deciding which mutating C++ container or builder methods should receive [[nodiscard]] annotations.
- **WHY:** Most valid callers of mutating methods like vector::insert() do not need the returned iterator; forcing [[nodiscard]] floods builds with false-positive warnings, training developers to spam (void) casts or disable [[nodiscard]] diagnostics altogether.
- **PROOF:** Jason Turner ("Back to Basics: C++ API Design", CppCon 2022) contrasts cos() (which must be [[nodiscard]]) with std::vector::insert() (which returns an iterator to the inserted element or range start) and rejects making insert() [[nodiscard]] because ignoring that iterator is normal valid usage. ([source](https://www.youtube.com/watch?v=zL-vn_pGGgY))

### `COMP-259` — fhe_compiler_inputset_overflow (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER size FHE compiler integer bit-widths solely from sample input-sets without worst-case range proofs
- **WHEN:** Compiling high-level arithmetic programs to FHE circuits (such as Concrete or HEIR) using calibration datasets
- **WHY:** FHE runtimes do not trap on integer overflow; any production input exceeding the profiled intermediate range (such as int8*int8 products) silently wraps modulo the allocated plaintext bit-width.
- **PROOF:** Zama Concrete documentation and compiler bug reports show that incomplete profiling input-sets or signed/unsigned MLIR lowering flaws cause silent integer overflow and ciphertext corruption in production. ([source](https://docs.zama.org/concrete-ml/developers/debug_support_submit_issues))

### `COMP-262` — constant_time_verification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER certify source-level constant-time C/Rust code without analyzing lowered IR and compiled target binaries
- **WHEN:** Auditing cryptographic codebases across compiler upgrades or target architecture changes
- **WHY:** Source audits miss compiler-synthesized control flow because constant-time invariants are non-compositional across optimization passes and ISA backends.
- **PROOF:** CT-LLVM (University of Waterloo) demonstrated large-scale automated detection of tainted IR select instructions and insecure machine code introduced after source-level constant-time authoring. ([source](https://uwspace.uwaterloo.ca/bitstreams/795c5a90-ec0e-4ad6-b905-e837e9189c09/download))

### `COMP-265` — speculative_constant_time (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy unhardened conditional memory loads in cryptographic boundaries without speculative load hardening or formal SCT typing
- **WHEN:** Compiling high-assurance cryptographic primitives for speculative out-of-order CPU pipelines
- **WHY:** Standard sequential constant-time type systems ignore transient control-flow paths; only data-flow poisoning (SLH) or speculative information-flow verification bounds transient leaks.
- **PROOF:** Speculative constant-time frameworks using Jasmin/Coq value-dependent information-flow types and LightSLH (USENIX Security) eliminate speculative cache leakage with verified masking. ([source](https://repository.ubn.ru.nl/bitstream/handle/2066/318170/318170.pdf?sequence=1))

### `COMP-271` — verified_extraction_tcb (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat C, Go, or Rust code extracted from Fiat-Crypto outside verified backends like Bedrock2 as end-to-end semantics-preserving.
- **WHEN:** Deploying Coq-synthesized finite-field arithmetic emitted through unverified pretty-printers and C integer-cast rules.
- **WHY:** Unverified emitters assume C/Rust integer-promotion and wrap-around semantics match Coq's mathematical integers, risking silent UB or carry-truncation mismatches.
- **PROOF:** Fiat-Crypto backend architecture notes document that code emitters outside Bedrock2 lack end-to-end Coq proofs for integer-size casts and target-language semantics. ([source](https://github.com/mit-plv/fiat-crypto))

### `COMP-274` — smt_oracle_soundness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on a single uncertified SMT solver's `unsat` verdict as ground truth for cryptographic equivalence without proof reconstruction.
- **WHEN:** Running auto-active verifiers (`Vale`, `ct-verif`, `Picus`, `QED2`) over bit-vectors, arrays, and nonlinear arithmetic.
- **WHY:** Theory-solver or preprocessor bugs in Z3/cvc5 can return false `unsat` on satisfiable attack formulas, silently certifying broken assembly or under-constrained circuits.
- **PROOF:** Studies on SMT oracle reliability in program verifiers show bit-vector and nonlinear theory bugs in Z3/cvc5 compromise end-to-end soundness unless proof-producing checkers (e.g., eDRAT) verify verdicts. ([source](https://arxiv.org/html/2611.05668))

### `COMP-071` — undefined_behavior (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do not use hyperbolic "nasal demons" metaphors—claiming library Undefined Behavior will magically delete hard-drive files or emit arbitrary syscalls—when debating UB with developers.
- **WHEN:** When educating C++ users or discussing the impact of Undefined Behavior in production libraries.
- **WHY:** Compilers will not magically cause a program to make system calls it never contained; hyperbolic straw-man claims provoke defensive pushback ("when we're arguing, we're losing") and obscure practical explanations of how UB and compiler contracts actually operate.
- **PROOF:** Chandler Carruth at CppCon 2016 ("Garbage In, Garbage Out: Arguing about Undefined Behavior...") warns that "nasal demons" and "remove files from the hard drive" straw men derail discussions into losing Twitter arguments with game programmers. ([source](https://www.youtube.com/watch?v=yG1OZ69H_-o))

### `COMP-086` — cpp_compiler_rvo_unpredictability (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely on unverified return-by-value copy elision in performance-critical C++ hot paths
- **WHEN:** When writing latency- or throughput-sensitive C++ loops where predictable machine-code size and copy counts matter
- **WHY:** C++ compiler backends primarily optimize the lowered C subset rather than C++-specific constructs, so failed copy elision silently emits large, slow copy sequences that bloat binaries and thrash instruction caches.
- **PROOF:** C++ FQA [10.9] — compiler C-subset lowering emitting large/slow return-by-value code and instruction-cache penalties ([source](https://yosefk.com/c++fqa/ctors.html))

### `COMP-121` — cpp_explicit_template_call_syntax (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT use explicit template instantiation syntax like g<long>(45) at call sites when an argument cast or literal suffix like g(45L) suffices.
- **WHEN:** Disambiguating overloaded or deduced numeric argument types at a function call site where the callee does not inherently need to be a template.
- **WHY:** Writing g<long>(45) syntactically forces the callee to be implemented as a function template, coupling every call site to that implementation choice and blocking future refactoring to a non-template function.
- **PROOF:** C++ FQA [35.4]: g<long>(45) vs g(45L) locking callers into template-only callee implementations ([source](https://yosefk.com/c++fqa/templates.html))

### `COMP-202` — clang_tidy_header_analysis_latency (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume clang-tidy skips analyzing included headers when header-filter diagnostics are suppressed in editor integrations.
- **WHEN:** Running clang-tidy interactively in an IDE or on-save linter against translation units that include large external headers such as <napi.h>.
- **WHY:** Even though clang-tidy hides diagnostics from non-matching headers by default, it still executes checks across all included headers (generating 52k+ suppressed warnings), degrading lint latency from near-instant to ~3 seconds per edit while header-filter options fail to prevent the work.
- **PROOF:** llvm/llvm-project#52959: clang-tidy suppresses output yet checks all #include files, generating 52k+ suppressed warnings and ~3s lag on <napi.h>. ([source](https://github.com/llvm/llvm-project/issues/52959))

### `COMP-203` — libcpp_header_preprocess_bloat (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES or C++17 mode to keep libc++ core header preprocessing lightweight.
- **WHEN:** Compiling C++17 or newer translation units against libc++ that include foundational containers like <vector> or <string>.
- **WHY:** Internal libc++ headers such as __compare/strong_order.h wrap their implementations in #if _LIBCPP_STD_VER >= 20 while leaving top-level #include directives unguarded, pulling <string>, <cmath>, <tuple>, <locale>, <atomic>, and <mutex> into every TU and expanding #include <vector> alone to 2,077,167 bytes (2,467,776 bytes without transitive-include removal).
- **PROOF:** llvm/llvm-project#80196: single-line #include <vector> expands to 2,077,167 bytes with -D_LIBCPP_REMOVE_TRANSITIVE_INCLUDES via __format and __compare/strong_order.h. ([source](https://github.com/llvm/llvm-project/issues/80196))

### `COMP-205` — clang_tidy_quiet_stderr_logging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT redirect stderr to /dev/null to silence clang-tidy --quiet warning count summaries in CI or build scripts.
- **WHEN:** Invoking clang-tidy --quiet across hundreds of source files where build logs must remain clean while still catching setup failures.
- **WHY:** clang-tidy --quiet still emits 'N warnings generated.' notices to stderr; discarding stderr with 2>/dev/null silently swallows fatal configuration errors such as a missing compile_commands.json.
- **PROOF:** llvm/llvm-project#47042: 'clang-tidy --quiet tmp.c >/dev/null' still prints '2 warnings generated.' to stderr alongside fatal errors. ([source](https://github.com/llvm/llvm-project/issues/47042))

### `COMP-206` — clang_format_nested_struct_indentation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER combine IndentAccessModifiers: true with nested struct declarations inside classes in Clang-Format 15 if you expect single-level member indentation.
- **WHEN:** Using .clang-format (LLVM base style, IndentWidth: 4, BreakBeforeBraces: Allman) with IndentAccessModifiers: true, even when paired with AccessModifierOffset: -4.
- **WHY:** IndentAccessModifiers: true causes Clang-Format 15.0.6 to add an extra indentation level inside a struct defined under a class access specifier, pushing nested struct fields two indents deeper than the struct braces regardless of setting AccessModifierOffset: -4.
- **PROOF:** llvm/llvm-project#61631: Clang-Format 15.0.6 indents MyStruct fields by 8 spaces past struct MyStruct braces under public: when IndentAccessModifiers: true. ([source](https://github.com/llvm/llvm-project/issues/61631))

### `COMP-207` — llvm_apt_debian_trixie_sha1_key (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT run apt.llvm.org/llvm.sh unpatched on Debian Trixie expecting apt-get update to accept the LLVM repository OpenPGP key.
- **WHEN:** Installing LLVM toolchains on Debian Trixie (where apt uses sqv enforcing the 2026-02-01 SHA1 rejection policy) via apt.llvm.org/trixie.
- **WHY:** The LLVM repository OpenPGP key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 relies on a SHA1 PositiveCertification binding signature, which sqv rejects for lacking second pre-image resistance, causing apt-get update to mark the repo unsigned and abort installation.
- **PROOF:** llvm/llvm-project#179148: ./llvm.sh 21 on Debian Trixie fails apt-get update as sqv rejects key 6084F3CF814B57C1CF12EFD515CF4D18AF4F7421 for SHA1. ([source](https://github.com/llvm/llvm-project/issues/179148))

### `COMP-209` — llvm_sh_all_ubuntu20_aarch64_packaging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER pass the 'all' meta-argument to apt.llvm.org/llvm.sh in automated Ubuntu 20.04 aarch64 container builds.
- **WHEN:** Building Docker images from ubuntu:20.04 on aarch64 that install LLVM 18 via './llvm.sh 18 all'.
- **WHY:** Expanding 'all' instructs apt-get to install every LLVM 18 subpackage simultaneously (including libclang-rt-18-dev, libpolly-18-dev, libc++-18-dev, and lldb-18), triggering unresolved dependency version mismatches on ubuntu:20.04 aarch64 that abort the build.
- **PROOF:** llvm/llvm-project#99453: Dockerfile on ubuntu:20.04 aarch64 running './llvm.sh 18 all' fails during apt-get install with unmet package dependencies. ([source](https://github.com/llvm/llvm-project/issues/99453))

### `COMP-210` — clang_format_trailing_qualifier_wrapping (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume clang-format will split function parameters across lines before orphaning trailing const, override, or final qualifiers.
- **WHEN:** Formatting C++ member function declarations near ColumnLimit that carry trailing specifiers such as const, override, or final.
- **WHY:** When a declaration slightly exceeds ColumnLimit, clang-format can keep the entire parameter list on one line and break immediately before const/override/final onto an indented continuation line, with no configuration option to discourage or forbid breaks before those specifiers.
- **PROOF:** llvm/llvm-project#90880: 'void MyFunction(const std::string& input1, const std::string& input2) const;' is formatted with 'const;' alone on the next line. ([source](https://github.com/llvm/llvm-project/issues/90880))

### `COMP-211` — clang_format_binpack_columnlimit_coupling (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER expect BinPackParameters: false or break penalties in clang-format to split multi-argument lists that fit within ColumnLimit.
- **WHEN:** Configuring .clang-format with BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, ExperimentalAutoDetectBinPacking, or PenaltyBreak* to enforce one-per-line parameters or arguments.
- **WHY:** clang-format's bin-packing and break-penalty settings only govern how lines are split once ColumnLimit is exceeded, leaving multi-parameter declarations and multi-argument calls packed onto a single line whenever they fit within ColumnLimit.
- **PROOF:** llvm/llvm-project#53190: BinPackParameters, AllowAllParametersOfDeclarationOnNextLine, and PenaltyBreak* options cannot force breaks on short multi-item lists. ([source](https://github.com/llvm/llvm-project/issues/53190))

### `COMP-212` — libcpp_macos_abi_linking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume macOS libc++ availability markups prevent __hash_memory undefined-symbol link regressions when building C++ projects with a self-built Clang.
- **WHEN:** Using a self-built Clang from LLVM trunk at or after commit 17d05695388128353662fbb80bbb7a13d172b41d on arm64 macOS 26 beta or x86_64 macOS 13 to build CMake.
- **WHY:** Starting at commit 17d05695388128353662fbb80bbb7a13d172b41d, instantiated string-hashing templates (std::__1::__do_string_hash[abi:se210000]<char const*>) emit references to std::__1::__hash_memory(void const*, unsigned long) that fail to resolve at link time into binaries such as libCMakeLib.a, even on macOS where libc++ availability markups exist (unlike Linux issue #79933).
- **PROOF:** llvm/llvm-project#155531: bisected to commit 17d05695388128353662fbb80bbb7a13d172b41d; Undefined symbols for architecture arm64: "std::__1::__hash_memory(void const*, unsigned long)" referenced from libCMakeLib.a(cmBinUtilsLinuxELFLinker.cxx.o). ([source](https://github.com/llvm/llvm-project/issues/155531))

### `COMP-213` — llvm_macos_sdk_toolchain_linking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT upgrade macOS builds using -stdlib=libc++ and Xcode's MacOSX.sdk to prebuilt LLVM 21.1.0 without verifying __hash_memory symbol resolution.
- **WHEN:** Compiling and linking C++ targets (e.g., protobuf 3.21.12.0) with /opt/llvm21.1.0/bin/clang++, -stdlib=libc++, -isysroot MacOSX.sdk, -mmacosx-version-min=15.6, and ld64.lld.
- **WHY:** LLVM 21.1.0 libc++ headers instantiate std::__1::__do_string_hash[abi:ne210100]<char const*> and std::__1::hash<T const*>::operator()[abi:ne210100] with calls to std::__1::__hash_memory(void const*, unsigned long), which ld64.lld rejects with an undefined symbol error when linking against the MacOSX.sdk target.
- **PROOF:** llvm/llvm-project#155606: linking protoc-3.21.12.0 with LLVM 21.1.0 and ld64.lld fails with "ld64.lld: error: undefined symbol: std::__1::__hash_memory(void const*, unsigned long)" from command_line_interface.cc.o and file.cc.o. ([source](https://github.com/llvm/llvm-project/issues/155606))

### `COMP-214` — llvm_windows_binary_packaging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT treat the official Windows MSVC LLVM binary tarball as self-contained for downstream CMake builds using Visual Studio 2022 Community.
- **WHEN:** Unpacking clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz and building a downstream CMake/Ninja C++ tool (such as include-what-you-use) under Visual Studio 2022 Community.
- **WHY:** The 18.1.2 Windows binary distribution retains a hardcoded build-host dependency on C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib, so Ninja aborts with a missing target rule error on machines without Visual Studio 2019 Professional installed.
- **PROOF:** llvm/llvm-project#86250: building include-what-you-use.exe against clang+llvm-18.1.2-x86_64-pc-windows-msvc.tar.xz in VS 2022 Community fails because Ninja cannot find 'C:/Program Files (x86)/Microsoft Visual Studio/2019/Professional/DIA SDK/lib/amd64/diaguids.lib'. ([source](https://github.com/llvm/llvm-project/issues/86250))

### `COMP-266` — constant_time_compilation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER disable compiler constant-time protections or rely on volatile hacks without verifying the emitted assembly across optimization levels
- **WHEN:** Configuring build flags (-O2/-O3/LTO) for C/C++ cryptographic modules without dedicated compiler intrinsics
- **WHY:** Higher optimization and link-time optimization passes apply cross-procedural constant propagation and path splitting that undo local inline obfuscations or volatile barriers.
- **PROOF:** Geimer & Maurice (arXiv:2507.06112) and LLVM constant-time RFC findings show compiler flag variations and mid-end passes silently reintroduce secret-dependent branches across optimization tiers. ([source](https://discourse.llvm.org/t/rfc-constant-time-coding-support/87781))

### `COMP-059` — algorithms_and_invariants (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT default to binary search over linear search on small arrays, or over hash tables for pure exact-match lookups.
- **WHEN:** Searching small arrays below the linear-scan crossover, or pure membership lookups that do not require next-smallest/next-largest range queries.
- **WHY:** Linear search executes faster than binary search on small arrays, and specialized structures like hash tables answer exact lookups more efficiently than binary search.
- **PROOF:** Complexity and empirical crossover between O(log n) binary search, linear search on small n, and hash tables. ([source](https://en.wikipedia.org/wiki/Binary_search))

### `COMP-060` — compiler_optimization (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume a variable or pointer target remains unchanged across a write through a different symbolic name without proving non-aliasing.
- **WHEN:** Programs or compiler optimization passes where two distinct symbolic names or pointers can refer to the same memory location.
- **WHY:** Modifying data through one symbolic name implicitly mutates the value read through every aliased name, breaking local reasoning and invalidating unverified compiler optimizations unless aliasing analysis proves disjointness.
- **PROOF:** Memory aliasing implicit mutation across multiple symbolic names referencing the same memory location. ([source](https://en.wikipedia.org/wiki/Aliasing_%28computing%29))

### `COMP-062` — floating_point (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER assume fixed-width floating-point registers preserve meaningful significant digits across massive operation counts (e.g., petaflop workloads).
- **WHEN:** Large-scale numerical computations at high operation counts (petaflop scale) where significant data digits fall beyond fixed register capacity.
- **WHY:** Because real numbers cannot be represented accurately in fixed register space, accumulated rounding pushes the major portion of significant digits past register capacity, leaving results meaningless or totally erroneous.
- **PROOF:** Huberto M. Sierra 1956 patent ("Floating Decimal Point Arithmetic Control Means for Calculator") and contrast between 1936 Zuse Z1 millisecond rates and modern petaflop error accumulation. ([source](https://en.wikipedia.org/wiki/Floating-point_error_mitigation))

### `COMP-063` — hardware_fpu_verification (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT dismiss ultra-rare random hardware arithmetic defect rates (e.g., 1 in 9 billion random divides) as operationally negligible.
- **WHEN:** Evaluating silicon FPU flaws affecting specific high-precision parameter combinations to decide on remediation or recall.
- **WHY:** Although random inputs hit missing lookup-table entries only once in ~9 billion divides, structured mathematical workloads can repeatedly hit those parameter regions, turning a rare defect into systemic failure and forced chip recalls.
- **PROOF:** Pentium FDIV bug (1994): Byte magazine 1-in-9-billion random-divide estimate vs. Thomas R. Nicely's discovery and Intel's December 1994 $475 million full recall. ([source](https://en.wikipedia.org/wiki/Pentium_FDIV_bug))
